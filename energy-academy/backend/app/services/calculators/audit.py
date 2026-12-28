"""Energy Audit (ISO 50002) calculator: building envelope heat loss, SEC & ECM ROI."""

from typing import Literal

from app.schemas.calculators import (
    AuditCalcRequest,
    AuditCharts,
    AuditOutputs,
    AuditPortfolioSummary,
    EcmResultItem,
    HeatLossElementItem,
)

EnergyClass = Literal["A+", "A", "B", "C", "D", "E", "F", "G"]


def _classify_sec(sec_kwh_m2_yr: float) -> EnergyClass:
    """Classify Specific Energy Consumption (kWh/m2/yr) into ISO 50002 / EU energy class."""
    if sec_kwh_m2_yr <= 50.0:
        return "A+"
    if sec_kwh_m2_yr <= 90.0:
        return "A"
    if sec_kwh_m2_yr <= 140.0:
        return "B"
    if sec_kwh_m2_yr <= 200.0:
        return "C"
    if sec_kwh_m2_yr <= 270.0:
        return "D"
    if sec_kwh_m2_yr <= 350.0:
        return "E"
    if sec_kwh_m2_yr <= 450.0:
        return "F"
    return "G"


def calculate_audit(req: AuditCalcRequest) -> tuple[AuditOutputs, AuditCharts]:
    """Compute ISO 50002 building envelope heat loss, SEC, energy class, and ECM portfolio."""
    delta_t_k = req.indoor_temp_c - req.outdoor_temp_c

    envelope_specs = (
        ("walls", req.wall_area_m2, req.wall_u_value),
        ("windows", req.window_area_m2, req.window_u_value),
        ("roof", req.roof_area_m2, req.roof_u_value),
        ("floor", req.floor_area_m2, req.floor_u_value),
    )

    raw_losses = [
        (name, area, u_val, (area * u_val * delta_t_k) / 1000.0)
        for name, area, u_val in envelope_specs
    ]
    total_heat_loss_kw = sum(item[3] for item in raw_losses)
    total_ua_w_k = sum(area * u_val for _, area, u_val in envelope_specs)
    estimated_annual_envelope_loss_kwh = (total_ua_w_k * req.heating_degree_days * 24.0) / 1000.0

    heat_loss_breakdown: list[HeatLossElementItem] = []
    for name, area, u_val, loss_kw in raw_losses:
        share_pct = (loss_kw / total_heat_loss_kw) * 100.0 if total_heat_loss_kw > 0 else 0.0
        heat_loss_breakdown.append(
            HeatLossElementItem(
                element=name,
                area_m2=round(area, 2),
                u_value=round(u_val, 3),
                heat_loss_kw=round(loss_kw, 3),
                share_pct=round(share_pct, 2),
            )
        )

    heated_area_m2 = (
        req.heated_floor_area_m2
        if req.heated_floor_area_m2 is not None
        else (req.floor_area_m2 if req.floor_area_m2 >= 10.0 else 1200.0)
    )
    total_annual_energy_kwh = req.annual_electricity_kwh + req.annual_heating_kwh
    sec_kwh_m2_yr = total_annual_energy_kwh / heated_area_m2
    energy_class = _classify_sec(sec_kwh_m2_yr)

    # Calibrated ECM defaults by type
    ecm_defaults: dict[str, tuple[float, float, float]] = {
        # ecm_type -> (applicable_base_kwh, default_savings_pct, default_capex_usd)
        "led_lighting": (
            req.annual_electricity_kwh,
            15.0,
            max(1500.0, heated_area_m2 * 4.5),
        ),
        "vfd_motors": (
            req.annual_electricity_kwh,
            18.0,
            max(3000.0, req.annual_electricity_kwh * 0.04),
        ),
        "wall_insulation": (
            req.annual_heating_kwh,
            28.0,
            max(4000.0, req.wall_area_m2 * 28.0),
        ),
        "hvac_upgrade": (
            total_annual_energy_kwh,
            14.0,
            max(5000.0, heated_area_m2 * 18.0),
        ),
    }

    ecm_results: list[EcmResultItem] = []
    for ecm in req.ecms:
        base_kwh, default_sav_pct, default_capex = ecm_defaults[ecm.ecm_type]
        sav_pct = ecm.savings_pct if ecm.savings_pct is not None else default_sav_pct
        capex = ecm.capex_usd if ecm.capex_usd is not None else default_capex

        annual_sav_kwh = (
            ecm.annual_savings_kwh
            if ecm.annual_savings_kwh is not None
            else base_kwh * (sav_pct / 100.0)
        )
        annual_sav_usd = annual_sav_kwh * req.energy_tariff_usd_kwh
        payback = (capex / annual_sav_usd) if annual_sav_usd > 0 else None
        roi_pct = ((annual_sav_usd / capex) * 100.0) if capex > 0 else 0.0
        co2_tonnes = (annual_sav_kwh * req.emission_factor_kg_co2_kwh) / 1000.0

        ecm_results.append(
            EcmResultItem(
                ecm_type=ecm.ecm_type,
                capex_usd=round(capex, 2),
                annual_savings_kwh=round(annual_sav_kwh, 2),
                annual_savings_usd=round(annual_sav_usd, 2),
                payback_years=round(payback, 2) if payback is not None else None,
                roi_pct=round(roi_pct, 2),
                co2_reduction_tonnes=round(co2_tonnes, 3),
            )
        )

    total_capex_usd = sum(item.capex_usd for item in ecm_results)
    raw_total_sav_kwh = sum(item.annual_savings_kwh for item in ecm_results)
    # Physical cap: combined ECMs cannot save more than 85% of total facility energy
    total_sav_kwh = min(total_annual_energy_kwh * 0.85, raw_total_sav_kwh)
    total_sav_usd = total_sav_kwh * req.energy_tariff_usd_kwh
    portfolio_payback = (total_capex_usd / total_sav_usd) if total_sav_usd > 0 else None
    portfolio_roi_pct = ((total_sav_usd / total_capex_usd) * 100.0) if total_capex_usd > 0 else 0.0
    post_ecm_sec = (total_annual_energy_kwh - total_sav_kwh) / heated_area_m2
    total_co2_tonnes = (total_sav_kwh * req.emission_factor_kg_co2_kwh) / 1000.0

    portfolio_summary = AuditPortfolioSummary(
        total_capex_usd=round(total_capex_usd, 2),
        total_annual_savings_kwh=round(total_sav_kwh, 2),
        total_annual_savings_usd=round(total_sav_usd, 2),
        portfolio_payback_years=round(portfolio_payback, 2) if portfolio_payback is not None else None,
        portfolio_roi_pct=round(portfolio_roi_pct, 2),
        post_ecm_sec_kwh_m2_yr=round(post_ecm_sec, 2),
        total_co2_reduction_tonnes=round(total_co2_tonnes, 3),
    )

    outputs = AuditOutputs(
        delta_t_k=round(delta_t_k, 2),
        total_heat_loss_kw=round(total_heat_loss_kw, 3),
        estimated_annual_envelope_loss_kwh=round(estimated_annual_envelope_loss_kwh, 2),
        total_annual_energy_kwh=round(total_annual_energy_kwh, 2),
        sec_kwh_m2_yr=round(sec_kwh_m2_yr, 2),
        sec_kwh_m2=round(sec_kwh_m2_yr, 2),
        energy_class=energy_class,
        total_co2_reduction_tons=portfolio_summary.total_co2_reduction_tonnes,
        portfolio_payback_years=portfolio_summary.portfolio_payback_years,
        portfolio_roi_pct=portfolio_summary.portfolio_roi_pct,
        total_annual_savings_kwh=portfolio_summary.total_annual_savings_kwh,
        portfolio_summary=portfolio_summary,
    )
    charts = AuditCharts(
        heat_loss_breakdown=heat_loss_breakdown,
        ecm_comparison=ecm_results,
    )
    return outputs, charts
