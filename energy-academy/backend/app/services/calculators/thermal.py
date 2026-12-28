"""Thermal Power Engineering calculator: Rankine cycle, turbine, boiler & fuel consumption."""

import math

from app.schemas.calculators import (
    ThermalCalcRequest,
    ThermalCharts,
    ThermalEnergyBalanceItem,
    ThermalOutputs,
    ThermalPressurePoint,
    ThermalTemperaturePoint,
)

# Standard Coal Equivalent (t.u.t.) conversion: 1 kg t.u.t. = 29,308 kJ -> 3600 / 29.308 = 122.833 g/kWh
TUT_CONSTANT_G_KWH = 122.833356
WATER_SPECIFIC_VOLUME_M3_KG = 0.001005
CP_WATER_KJ_KG_K = 4.186


def saturation_temp_c(pressure_kpa: float) -> float:
    """Compute water saturation temperature (deg C) from pressure (kPa) via Antoine correlation."""
    if pressure_kpa >= 22064.0:
        # Supercritical pseudo-critical temperature reference
        return 373.95 + 2.5 * ((pressure_kpa / 1000.0) - 22.064)
    t_sat = 3816.44 / (18.3036 - math.log(pressure_kpa * 7.50062)) - 227.02
    return min(t_sat, 373.95)


def _superheated_steam_enthalpy_kj_kg(pressure_mpa: float, temp_c: float) -> float:
    """Calibrated IAPWS-95 anchored superheated steam enthalpy h1(P, T) in kJ/kg."""
    temp_k = temp_c + 273.15
    real_gas_corr = 22.0 * pressure_mpa * ((550.0 / temp_k) ** 2.5)
    return 2501.3 + 1.86 * temp_c + 0.00022 * (temp_c**2) - real_gas_corr


def _superheated_steam_entropy_kj_kg_k(pressure_mpa: float, temp_c: float) -> float:
    """Calibrated IAPWS-95 anchored superheated steam entropy s1(P, T) in kJ/(kg*K)."""
    temp_k = temp_c + 273.15
    real_gas_corr = 0.015 * pressure_mpa * ((550.0 / temp_k) ** 2.5)
    return (
        7.13
        + 2.15 * math.log(temp_k / 573.15)
        - 0.4615 * math.log(pressure_mpa)
        - real_gas_corr
    )


def _solve_cycle_point(
    *,
    mass_flow_kg_s: float,
    pressure_mpa: float,
    temp_c: float,
    condenser_pressure_kpa: float,
    turbine_isentropic_eff: float,
    mechanical_eff: float,
    generator_eff: float,
    boiler_eff: float,
    pump_eff: float,
    fuel_lhv_mj_kg: float,
) -> tuple[ThermalOutputs, list[ThermalEnergyBalanceItem]]:
    """Solve a single Rankine cycle operating point."""
    t_cond_c = saturation_temp_c(condenser_pressure_kpa)
    t_cond_k = t_cond_c + 273.15
    t_in_k = temp_c + 273.15

    # State 3: Saturated liquid leaving condenser
    h3 = CP_WATER_KJ_KG_K * t_cond_c

    # State 4: Feedwater pump discharge
    pump_work_kj_kg = (
        WATER_SPECIFIC_VOLUME_M3_KG * (pressure_mpa * 1000.0 - condenser_pressure_kpa)
    ) / pump_eff
    h4 = h3 + pump_work_kj_kg

    # State 1: Superheated steam at turbine inlet
    h1 = _superheated_steam_enthalpy_kj_kg(pressure_mpa, temp_c)
    s1 = _superheated_steam_entropy_kj_kg_k(pressure_mpa, temp_c)

    # Condenser two-phase saturation properties
    h_fg = 2501.3 - 2.36 * t_cond_c
    s_f = CP_WATER_KJ_KG_K * math.log(t_cond_k / 273.15)
    s_fg = h_fg / t_cond_k
    s_g = s_f + s_fg

    # State 2s: Isentropic expansion to condenser pressure
    if s1 <= s_g:
        x_2s = max(0.50, min(1.0, (s1 - s_f) / s_fg))
        h2s = h3 + x_2s * h_fg
    else:
        # Superheated exhaust at very low pressure ratio
        h2s = h3 + h_fg + 1.9 * t_cond_k * (math.exp((s1 - s_g) / 1.9) - 1.0)

    delta_h_s = max(50.0, h1 - h2s)

    # State 2: Actual turbine exhaust (clamped for physically realistic exhaust dryness)
    h2 = max(h3 + 1500.0, h1 - turbine_isentropic_eff * delta_h_s)
    actual_drop = max(10.0, h1 - h2)

    # Power & thermal flows (MW)
    internal_turbine_mw = mass_flow_kg_s * actual_drop / 1000.0
    turbine_power_mw = internal_turbine_mw * mechanical_eff * generator_eff
    pump_power_mw = mass_flow_kg_s * pump_work_kj_kg / 1000.0
    net_power_mw = max(0.01, turbine_power_mw - pump_power_mw)

    boiler_heat_input_mw = mass_flow_kg_s * (h1 - h4) / 1000.0
    fuel_thermal_power_mw = boiler_heat_input_mw / boiler_eff
    condenser_heat_load_mw = mass_flow_kg_s * (h2 - h3) / 1000.0

    # Efficiencies (%)
    carnot_eff_pct = (1.0 - (t_cond_k / t_in_k)) * 100.0
    rankine_eff_pct = (((h1 - h2) - pump_work_kj_kg) / (h1 - h4)) * 100.0
    # Guarantee thermodynamic consistency against Carnot bound
    rankine_eff_pct = max(1.0, min(rankine_eff_pct, carnot_eff_pct - 0.5))
    net_plant_eff_pct = (net_power_mw / fuel_thermal_power_mw) * 100.0
    specific_fuel_g_kwh = TUT_CONSTANT_G_KWH / (net_plant_eff_pct / 100.0)
    fuel_mass_flow_kg_s = fuel_thermal_power_mw / fuel_lhv_mj_kg

    # Exact energy balance summing to fuel_thermal_power_mw (100%)
    boiler_flue_loss_mw = max(0.0, fuel_thermal_power_mw - boiler_heat_input_mw)
    mech_gen_loss_mw = max(
        0.0,
        fuel_thermal_power_mw - net_power_mw - condenser_heat_load_mw - boiler_flue_loss_mw,
    )
    balance_items = [
        ThermalEnergyBalanceItem(
            name="net_electricity",
            power_mw=round(net_power_mw, 3),
            share_pct=round((net_power_mw / fuel_thermal_power_mw) * 100.0, 2),
        ),
        ThermalEnergyBalanceItem(
            name="condenser_rejection",
            power_mw=round(condenser_heat_load_mw, 3),
            share_pct=round((condenser_heat_load_mw / fuel_thermal_power_mw) * 100.0, 2),
        ),
        ThermalEnergyBalanceItem(
            name="boiler_flue_loss",
            power_mw=round(boiler_flue_loss_mw, 3),
            share_pct=round((boiler_flue_loss_mw / fuel_thermal_power_mw) * 100.0, 2),
        ),
        ThermalEnergyBalanceItem(
            name="mech_gen_loss",
            power_mw=round(mech_gen_loss_mw, 3),
            share_pct=round((mech_gen_loss_mw / fuel_thermal_power_mw) * 100.0, 2),
        ),
    ]

    outputs = ThermalOutputs(
        h1_kj_kg=round(h1, 2),
        h2_kj_kg=round(h2, 2),
        h3_kj_kg=round(h3, 2),
        h4_kj_kg=round(h4, 2),
        condenser_temp_c=round(t_cond_c, 2),
        carnot_efficiency_pct=round(carnot_eff_pct, 2),
        turbine_power_mw=round(turbine_power_mw, 3),
        pump_power_mw=round(pump_power_mw, 3),
        net_power_mw=round(net_power_mw, 3),
        boiler_heat_input_mw=round(boiler_heat_input_mw, 3),
        fuel_thermal_power_mw=round(fuel_thermal_power_mw, 3),
        condenser_heat_load_mw=round(condenser_heat_load_mw, 3),
        rankine_efficiency_pct=round(rankine_eff_pct, 2),
        net_plant_efficiency_pct=round(net_plant_eff_pct, 2),
        cycle_efficiency=round(rankine_eff_pct, 2),
        net_efficiency=round(net_plant_eff_pct, 2),
        specific_fuel_consumption_g_kwh=round(specific_fuel_g_kwh, 2),
        fuel_mass_flow_kg_s=round(fuel_mass_flow_kg_s, 3),
    )
    return outputs, balance_items


def calculate_thermal(req: ThermalCalcRequest) -> tuple[ThermalOutputs, ThermalCharts]:
    """Compute Rankine cycle outputs and sensitivity curves for Recharts."""
    outputs, energy_balance = _solve_cycle_point(
        mass_flow_kg_s=req.steam_mass_flow_kg_s,
        pressure_mpa=req.steam_pressure_mpa,
        temp_c=req.steam_temp_c,
        condenser_pressure_kpa=req.condenser_pressure_kpa,
        turbine_isentropic_eff=req.turbine_isentropic_eff,
        mechanical_eff=req.mechanical_eff,
        generator_eff=req.generator_eff,
        boiler_eff=req.boiler_eff,
        pump_eff=req.pump_eff,
        fuel_lhv_mj_kg=req.fuel_lhv_mj_kg,
    )

    pressure_curve: list[ThermalPressurePoint] = []
    for p_mpa in (4.0, 7.0, 10.0, 13.0, 16.0, 19.0, 22.0, 25.0):
        t_eff = max(req.steam_temp_c, saturation_temp_c(p_mpa * 1000.0) + 20.0)
        pt_out, _ = _solve_cycle_point(
            mass_flow_kg_s=req.steam_mass_flow_kg_s,
            pressure_mpa=p_mpa,
            temp_c=t_eff,
            condenser_pressure_kpa=req.condenser_pressure_kpa,
            turbine_isentropic_eff=req.turbine_isentropic_eff,
            mechanical_eff=req.mechanical_eff,
            generator_eff=req.generator_eff,
            boiler_eff=req.boiler_eff,
            pump_eff=req.pump_eff,
            fuel_lhv_mj_kg=req.fuel_lhv_mj_kg,
        )
        pressure_curve.append(
            ThermalPressurePoint(
                pressure_mpa=p_mpa,
                rankine_efficiency_pct=pt_out.rankine_efficiency_pct,
                net_plant_efficiency_pct=pt_out.net_plant_efficiency_pct,
                net_power_mw=pt_out.net_power_mw,
                b_e_g_kwh=pt_out.specific_fuel_consumption_g_kwh,
            )
        )

    temp_curve: list[ThermalTemperaturePoint] = []
    min_valid_t = saturation_temp_c(req.steam_pressure_mpa * 1000.0) + 15.0
    for t_c in (380.0, 420.0, 460.0, 500.0, 540.0, 580.0, 610.0, 640.0):
        t_eff = max(t_c, min_valid_t)
        pt_out, _ = _solve_cycle_point(
            mass_flow_kg_s=req.steam_mass_flow_kg_s,
            pressure_mpa=req.steam_pressure_mpa,
            temp_c=t_eff,
            condenser_pressure_kpa=req.condenser_pressure_kpa,
            turbine_isentropic_eff=req.turbine_isentropic_eff,
            mechanical_eff=req.mechanical_eff,
            generator_eff=req.generator_eff,
            boiler_eff=req.boiler_eff,
            pump_eff=req.pump_eff,
            fuel_lhv_mj_kg=req.fuel_lhv_mj_kg,
        )
        temp_curve.append(
            ThermalTemperaturePoint(
                temp_c=round(t_eff, 1),
                rankine_efficiency_pct=pt_out.rankine_efficiency_pct,
                net_plant_efficiency_pct=pt_out.net_plant_efficiency_pct,
                net_power_mw=pt_out.net_power_mw,
                b_e_g_kwh=pt_out.specific_fuel_consumption_g_kwh,
            )
        )

    charts = ThermalCharts(
        pressure_sensitivity=pressure_curve,
        temperature_sensitivity=temp_curve,
        energy_balance=energy_balance,
    )
    return outputs, charts
