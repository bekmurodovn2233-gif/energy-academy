"""Comprehensive unit tests for all 4 scientific engineering calculators and schemas."""

import math

import pytest
from pydantic import ValidationError

from app.schemas.calculators import (
    AuditCalcRequest,
    EcmInputItem,
    ElectricalCalcRequest,
    SolarCalcRequest,
    ThermalCalcRequest,
)
from app.services.calculators.audit import calculate_audit
from app.services.calculators.electrical import calculate_electrical
from app.services.calculators.solar import (
    UZBEKISTAN_REGIONS,
    calculate_solar,
    list_solar_regions,
)
from app.services.calculators.thermal import (
    TUT_CONSTANT_G_KWH,
    _superheated_steam_enthalpy_kj_kg,
    _superheated_steam_entropy_kj_kg_k,
    calculate_thermal,
    saturation_temp_c,
)


# ---------------------------------------------------------------------------
# 1. Thermal Power Engineering (Rankine Cycle & IAPWS-95 Anchors)
# ---------------------------------------------------------------------------


class TestThermalCalculator:
    """Scientific verification of Rankine cycle thermodynamics & IAPWS-95 anchors."""

    @pytest.mark.parametrize(
        ("pressure_mpa", "temp_c", "ref_h1", "ref_s1"),
        [
            (4.0, 450.0, 3330.3, 6.936),
            (9.0, 500.0, 3386.1, 6.658),
            (13.0, 540.0, 3445.0, 6.578),
            (24.0, 565.0, 3388.5, 6.265),
        ],
    )
    def test_iapws95_superheated_steam_anchors(
        self, pressure_mpa: float, temp_c: float, ref_h1: float, ref_s1: float
    ) -> None:
        h1 = _superheated_steam_enthalpy_kj_kg(pressure_mpa, temp_c)
        s1 = _superheated_steam_entropy_kj_kg_k(pressure_mpa, temp_c)
        assert abs(h1 - ref_h1) / ref_h1 < 0.02
        assert abs(s1 - ref_s1) / ref_s1 < 0.02

    def test_saturation_temperature_anchors(self) -> None:
        assert abs(saturation_temp_c(5.0) - 32.88) < 0.5
        assert abs(saturation_temp_c(4000.0) - 250.35) < 1.0
        # Supercritical pseudo-critical reference
        assert saturation_temp_c(24000.0) > 373.95

    def test_first_and_second_law_invariants(self) -> None:
        req = ThermalCalcRequest(
            steam_mass_flow_kg_s=120.0,
            steam_pressure_mpa=13.0,
            steam_temp_c=540.0,
            condenser_pressure_kpa=5.0,
            turbine_isentropic_eff=0.86,
            boiler_eff=0.92,
            generator_eff=0.985,
        )
        outputs, charts = calculate_thermal(req)

        # Second Law: 0 < eta_net < eta_rankine < eta_carnot
        assert 0.0 < outputs.net_plant_efficiency_pct < outputs.rankine_efficiency_pct
        assert outputs.rankine_efficiency_pct < outputs.carnot_efficiency_pct

        # E2E alias response fields match canonical fields
        assert outputs.cycle_efficiency == outputs.rankine_efficiency_pct
        assert outputs.net_efficiency == outputs.net_plant_efficiency_pct

        # Standard coal equivalent b_e = 122.833 / (eta_net / 100)
        expected_be = TUT_CONSTANT_G_KWH / (outputs.net_plant_efficiency_pct / 100.0)
        assert abs(outputs.specific_fuel_consumption_g_kwh - expected_be) < 0.1

        # First Law: energy balance shares sum to 100%
        total_share = sum(item.share_pct for item in charts.energy_balance)
        assert abs(total_share - 100.0) <= 0.1

        # Sensitivity curves have 8 points each
        assert len(charts.pressure_sensitivity) == 8
        assert len(charts.temperature_sensitivity) == 8

    def test_monotonicity_with_pressure_temperature_and_condenser(self) -> None:
        base_out, _ = calculate_thermal(
            ThermalCalcRequest(
                steam_pressure_mpa=9.0, steam_temp_c=500.0, condenser_pressure_kpa=5.0
            )
        )
        higher_p_out, _ = calculate_thermal(
            ThermalCalcRequest(
                steam_pressure_mpa=13.0, steam_temp_c=500.0, condenser_pressure_kpa=5.0
            )
        )
        higher_t_out, _ = calculate_thermal(
            ThermalCalcRequest(
                steam_pressure_mpa=13.0, steam_temp_c=540.0, condenser_pressure_kpa=5.0
            )
        )
        higher_pc_out, _ = calculate_thermal(
            ThermalCalcRequest(
                steam_pressure_mpa=13.0, steam_temp_c=540.0, condenser_pressure_kpa=15.0
            )
        )

        assert higher_p_out.rankine_efficiency_pct > base_out.rankine_efficiency_pct
        assert higher_t_out.rankine_efficiency_pct > higher_p_out.rankine_efficiency_pct
        assert higher_t_out.specific_fuel_consumption_g_kwh < base_out.specific_fuel_consumption_g_kwh
        assert higher_pc_out.rankine_efficiency_pct < higher_t_out.rankine_efficiency_pct

    def test_superheated_exhaust_branch_low_pressure_high_temp(self) -> None:
        # Very low pressure + very high temperature yields s1 > s_g at condenser
        req = ThermalCalcRequest(
            steam_pressure_mpa=0.5,
            steam_temp_c=620.0,
            condenser_pressure_kpa=50.0,
        )
        outputs, _ = calculate_thermal(req)
        assert outputs.net_power_mw > 0
        assert outputs.rankine_efficiency_pct < outputs.carnot_efficiency_pct

    def test_e2e_request_aliases_and_physical_bounds(self) -> None:
        req = ThermalCalcRequest.model_validate(
            {
                "steam_pressure_mpa": 13.0,
                "steam_temp_c": 540.0,
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
                "turbine_efficiency": 0.86,
                "boiler_efficiency": 0.92,
                "generator_efficiency": 0.98,
                "fuel_lhv_mj_kg": 35.0,
                "save": False,
            }
        )
        assert req.steam_mass_flow_kg_s == 100.0
        assert req.turbine_isentropic_eff == 0.86
        assert req.boiler_eff == 0.92
        assert req.generator_eff == 0.98
        assert req.save_to_history is False

        # Wet / sub-saturated steam rejected
        with pytest.raises(ValidationError):
            ThermalCalcRequest(steam_pressure_mpa=13.0, steam_temp_c=335.0)

        # Negative pressure rejected
        with pytest.raises(ValidationError):
            ThermalCalcRequest(steam_pressure_mpa=-5.0)

        # Invalid turbine_efficiency via E2E alias rejected
        with pytest.raises(ValidationError):
            ThermalCalcRequest.model_validate({"turbine_efficiency": 1.25})


# ---------------------------------------------------------------------------
# 2. Solar Energy Engineering (Uzbekistan PSH Database)
# ---------------------------------------------------------------------------


class TestSolarCalculator:
    """Verification of Uzbekistan PSH regions, PV sizing, degradation, and LCOE."""

    def test_all_five_uzbekistan_regions(self) -> None:
        regions = list_solar_regions()
        codes = {r.code for r in regions}
        assert codes == {"tashkent", "samarkand", "bukhara", "nukus", "fergana"}
        for r in regions:
            assert set(r.name_i18n.keys()) == {"uz", "ru", "en"}
            out, charts = calculate_solar(SolarCalcRequest(region=r.code, daily_demand_kwh=50.0))  # type: ignore[arg-type]
            assert out.effective_psh == r.psh
            assert out.installed_capacity_kwp == out.installed_kwp
            assert out.installed_kwp >= out.required_kwp
            assert len(charts.monthly_profile) == 12
            monthly_sum = sum(m.generation_kwh for m in charts.monthly_profile)
            assert abs(monthly_sum - out.annual_generation_kwh) < 1.0

    def test_custom_region_and_validation(self) -> None:
        with pytest.raises(ValidationError):
            SolarCalcRequest(region="custom", custom_psh=None)

        out, charts = calculate_solar(
            SolarCalcRequest(region="custom", custom_psh=6.2, lifetime_years=20)
        )
        assert out.effective_psh == 6.2
        assert len(charts.cashflow_curve) == 21
        assert charts.cashflow_curve[0].year == 0
        assert charts.cashflow_curve[0].cumulative_cashflow_usd == -out.capex_usd
        # Degradation lowers generation monotonically from year 1 to 20
        assert charts.cashflow_curve[1].generation_kwh > charts.cashflow_curve[20].generation_kwh

    def test_system_type_capex_multipliers_and_negative_net_savings(self) -> None:
        on_grid, _ = calculate_solar(SolarCalcRequest(system_type="on_grid"))
        hybrid, _ = calculate_solar(SolarCalcRequest(system_type="hybrid"))
        off_grid, _ = calculate_solar(SolarCalcRequest(system_type="off_grid"))
        assert on_grid.capex_usd < hybrid.capex_usd < off_grid.capex_usd

        # Extremely high CAPEX + tiny tariff -> annual_net_savings_usd <= 0 -> payback_years is None
        no_payback, _ = calculate_solar(
            SolarCalcRequest(
                capex_per_kwp_usd=3000.0,
                electricity_tariff_usd_kwh=0.01,
                system_type="off_grid",
            )
        )
        assert no_payback.annual_net_savings_usd <= 0
        assert no_payback.payback_years is None

    def test_e2e_aliases_and_bounds(self) -> None:
        req = SolarCalcRequest.model_validate(
            {
                "region": "tashkent",
                "daily_load_kwh": 50.0,
                "panel_watt_peak": 550.0,
                "performance_ratio": 0.78,
                "electricity_tariff_usd": 0.06,
                "capex_per_kwp_usd": 850.0,
                "save": False,
            }
        )
        assert req.daily_demand_kwh == 50.0
        assert req.panel_wattage_wp == 550.0
        assert req.electricity_tariff_usd_kwh == 0.06
        assert req.save_to_history is False

        out, _ = calculate_solar(req)
        assert 5.0 <= out.installed_capacity_kwp <= 40.0
        assert out.lcoe_usd_kwh > 0

        with pytest.raises(ValidationError):
            SolarCalcRequest.model_validate({"daily_load_kwh": -20.0})
        with pytest.raises(ValidationError):
            SolarCalcRequest.model_validate({"performance_ratio": 1.35})


# ---------------------------------------------------------------------------
# 3. Electrical Power Engineering (3-Phase, IEC 60364, Transformer)
# ---------------------------------------------------------------------------


class TestElectricalCalculator:
    """Verification of 3-phase power triangle, IEC cable sizing, PF bank & transformer."""

    def test_exact_three_phase_power_triangle(self) -> None:
        req = ElectricalCalcRequest(
            active_power_kw=1200.0,
            voltage_kv=10.0,
            power_factor=0.80,
            target_power_factor=0.95,
            line_length_km=3.0,
            conductor_material="copper",
            transformer_rated_kva=2500.0,
        )
        out, charts = calculate_electrical(req)

        assert out.apparent_power_kva == pytest.approx(1500.0, abs=0.1)
        assert out.reactive_power_kvar == pytest.approx(900.0, abs=0.2)
        assert math.hypot(1200.0, out.reactive_power_kvar) == pytest.approx(
            out.apparent_power_kva, abs=0.5
        )
        expected_i = 1200.0 / (math.sqrt(3.0) * 10.0 * 0.80)
        assert out.line_current_a == pytest.approx(expected_i, abs=0.1)
        assert out.cable_ampacity_a >= 1.10 * out.line_current_a
        assert out.compensated_current_a < out.line_current_a
        assert out.capacitor_bank_kvar > 0
        assert len(charts.transformer_efficiency_curve) == 12
        assert len(charts.power_factor_curve) == 9

    def test_copper_vs_aluminum_and_capacitor_zero_when_already_above_target(self) -> None:
        cu_out, _ = calculate_electrical(
            ElectricalCalcRequest(
                active_power_kw=150.0,
                voltage_kv=0.4,
                power_factor=0.96,
                target_power_factor=0.95,
                conductor_material="copper",
            )
        )
        al_out, _ = calculate_electrical(
            ElectricalCalcRequest(
                active_power_kw=150.0,
                voltage_kv=0.4,
                power_factor=0.96,
                target_power_factor=0.95,
                conductor_material="aluminum",
            )
        )
        assert cu_out.capacitor_bank_kvar == 0.0
        assert al_out.recommended_cable_mm2 >= cu_out.recommended_cable_mm2

    def test_parallel_cables_non_compliant_fallback_and_transformer_overload(self) -> None:
        # Very high load at low voltage over long distance triggers parallel cables & overload
        req = ElectricalCalcRequest(
            active_power_kw=5000.0,
            voltage_kv=0.4,
            power_factor=0.80,
            line_length_km=5.0,
            max_voltage_drop_pct=2.0,
            transformer_rated_kva=5000.0,
        )
        out, _ = calculate_electrical(req)
        assert out.parallel_cables_count > 1
        assert out.transformer_overload_warning is True
        assert out.transformer_loading_pct > 85.0

    def test_high_voltage_reactance_and_e2e_aliases(self) -> None:
        req = ElectricalCalcRequest.model_validate(
            {
                "active_power_kw": 25000.0,
                "voltage_kv": 110.0,
                "cos_phi": 0.85,
                "target_cos_phi": 0.95,
                "line_length_km": 40.0,
                "cable_material": "aluminum",
                "save": False,
            }
        )
        assert req.power_factor == 0.85
        assert req.target_power_factor == 0.95
        assert req.conductor_material == "aluminum"
        assert req.save_to_history is False

        out, _ = calculate_electrical(req)
        assert out.transformer_rated_kva >= out.apparent_power_kva

        with pytest.raises(ValidationError):
            ElectricalCalcRequest.model_validate({"cos_phi": 1.15})
        with pytest.raises(ValidationError):
            ElectricalCalcRequest.model_validate({"cos_phi": 0.0})
        with pytest.raises(ValidationError):
            ElectricalCalcRequest.model_validate({"active_power_kw": -100.0})


# ---------------------------------------------------------------------------
# 4. Energy Audit (ISO 50002)
# ---------------------------------------------------------------------------


class TestAuditCalculator:
    """Verification of ISO 50002 envelope heat loss, SEC classes, and ECM economics."""

    def test_envelope_heat_loss_and_share_sum(self) -> None:
        req = AuditCalcRequest(
            wall_area_m2=1000.0,
            wall_u_value=1.0,
            window_area_m2=200.0,
            window_u_value=2.5,
            roof_area_m2=500.0,
            roof_u_value=0.8,
            floor_area_m2=500.0,
            floor_u_value=0.6,
            indoor_temp_c=20.0,
            outdoor_temp_c=-10.0,
            heating_degree_days=2500.0,
            heated_floor_area_m2=1000.0,
            annual_electricity_kwh=100_000.0,
            annual_heating_kwh=150_000.0,
        )
        out, charts = calculate_audit(req)

        # UA = 1000*1.0 + 200*2.5 + 500*0.8 + 500*0.6 = 1000 + 500 + 400 + 300 = 2200 W/K
        # Q = 2200 * 30 / 1000 = 66.0 kW
        assert out.delta_t_k == 30.0
        assert out.total_heat_loss_kw == pytest.approx(66.0, abs=0.01)
        assert out.estimated_annual_envelope_loss_kwh == pytest.approx(
            2200.0 * 2500.0 * 24.0 / 1000.0, abs=1.0
        )
        assert sum(item.share_pct for item in charts.heat_loss_breakdown) == pytest.approx(
            100.0, abs=0.05
        )
        assert out.sec_kwh_m2_yr == 250.0
        assert out.sec_kwh_m2 == 250.0
        assert out.energy_class == "D"

    @pytest.mark.parametrize(
        ("total_kwh", "expected_class"),
        [
            (40_000.0, "A+"),
            (80_000.0, "A"),
            (120_000.0, "B"),
            (180_000.0, "C"),
            (250_000.0, "D"),
            (320_000.0, "E"),
            (420_000.0, "F"),
            (500_000.0, "G"),
        ],
    )
    def test_all_eight_sec_energy_classes(
        self, total_kwh: float, expected_class: str
    ) -> None:
        req = AuditCalcRequest(
            heated_floor_area_m2=1000.0,
            annual_electricity_kwh=total_kwh * 0.4,
            annual_heating_kwh=total_kwh * 0.6,
        )
        out, _ = calculate_audit(req)
        assert out.energy_class == expected_class

    def test_e2e_aliases_ecm_short_categories_and_85_pct_cap(self) -> None:
        req = AuditCalcRequest.model_validate(
            {
                "floor_area_m2": 5000.0,
                "indoor_temp_c": 20.0,
                "outdoor_temp_c": -8.0,
                "annual_energy_kwh": 950_000.0,
                "electricity_tariff_usd": 0.08,
                "ecms": [
                    {
                        "name": "Factory LED Retrofit",
                        "category": "led",
                        "capex_usd": 25_000.0,
                        "annual_savings_kwh": 120_000.0,
                    },
                    {
                        "name": "Pump VFD",
                        "category": "vfd",
                        "capex_usd": 35_000.0,
                        "annual_savings_kwh": 165_000.0,
                    },
                    {
                        "name": "Roof Insulation",
                        "category": "insulation",
                        "capex_usd": 45_000.0,
                        "annual_savings_kwh": 140_000.0,
                    },
                    {
                        "name": "HVAC Upgrade",
                        "category": "hvac",
                        "capex_usd": 30_000.0,
                        "annual_savings_kwh": 80_000.0,
                    },
                ],
                "save": False,
            }
        )
        assert req.heated_floor_area_m2 == 5000.0
        assert req.energy_tariff_usd_kwh == 0.08
        assert req.save_to_history is False

        out, charts = calculate_audit(req)
        assert out.total_annual_energy_kwh == pytest.approx(950_000.0, abs=1.0)
        assert out.sec_kwh_m2 == pytest.approx(190.0, abs=0.1)
        assert out.total_annual_savings_kwh == pytest.approx(505_000.0, abs=1.0)
        assert out.total_co2_reduction_tons == out.portfolio_summary.total_co2_reduction_tonnes
        assert out.portfolio_payback_years == out.portfolio_summary.portfolio_payback_years
        assert out.portfolio_roi_pct == out.portfolio_summary.portfolio_roi_pct
        assert len(charts.ecm_comparison) == 4

        # Verify 85% physical savings cap
        capped_req = AuditCalcRequest(
            heated_floor_area_m2=1000.0,
            annual_electricity_kwh=50_000.0,
            annual_heating_kwh=50_000.0,
            ecms=[
                EcmInputItem(ecm_type="led_lighting", capex_usd=1000.0, annual_savings_kwh=60_000.0),
                EcmInputItem(ecm_type="vfd_motors", capex_usd=1000.0, annual_savings_kwh=60_000.0),
            ],
        )
        capped_out, _ = calculate_audit(capped_req)
        assert capped_out.total_annual_savings_kwh == pytest.approx(85_000.0, abs=0.1)

    def test_audit_validation_errors(self) -> None:
        with pytest.raises(ValidationError):
            AuditCalcRequest(indoor_temp_c=15.0, outdoor_temp_c=15.0)
        with pytest.raises(ValidationError):
            AuditCalcRequest(annual_electricity_kwh=0.0, annual_heating_kwh=0.0)
        with pytest.raises(ValidationError):
            AuditCalcRequest(floor_area_m2=-500.0)
