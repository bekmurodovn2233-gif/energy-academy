"""Solar Energy Engineering calculator with Uzbekistan regional PSH irradiance database."""

import math

from app.schemas.calculators import (
    SolarCalcRequest,
    SolarCashflowPoint,
    SolarCharts,
    SolarMonthlyPoint,
    SolarOutputs,
    SolarRegionItem,
)

UZBEKISTAN_REGIONS: dict[str, SolarRegionItem] = {
    "tashkent": SolarRegionItem(
        code="tashkent",
        name_i18n={"uz": "Toshkent", "ru": "Ташкент", "en": "Tashkent"},
        psh=4.85,
        optimal_tilt_deg=35,
        latitude=41.30,
    ),
    "samarkand": SolarRegionItem(
        code="samarkand",
        name_i18n={"uz": "Samarqand", "ru": "Самарканд", "en": "Samarkand"},
        psh=5.10,
        optimal_tilt_deg=34,
        latitude=39.65,
    ),
    "bukhara": SolarRegionItem(
        code="bukhara",
        name_i18n={"uz": "Buxoro", "ru": "Бухара", "en": "Bukhara"},
        psh=5.35,
        optimal_tilt_deg=34,
        latitude=39.77,
    ),
    "nukus": SolarRegionItem(
        code="nukus",
        name_i18n={"uz": "Nukus", "ru": "Нукус", "en": "Nukus"},
        psh=5.20,
        optimal_tilt_deg=36,
        latitude=42.46,
    ),
    "fergana": SolarRegionItem(
        code="fergana",
        name_i18n={"uz": "Farg'ona", "ru": "Фергана", "en": "Fergana"},
        psh=4.75,
        optimal_tilt_deg=34,
        latitude=40.38,
    ),
}

MONTHLY_SEASONALITY: tuple[tuple[str, int, float], ...] = (
    ("Jan", 31, 0.54),
    ("Feb", 28, 0.68),
    ("Mar", 31, 0.90),
    ("Apr", 30, 1.12),
    ("May", 31, 1.34),
    ("Jun", 30, 1.48),
    ("Jul", 31, 1.50),
    ("Aug", 31, 1.38),
    ("Sep", 30, 1.15),
    ("Oct", 31, 0.88),
    ("Nov", 30, 0.58),
    ("Dec", 31, 0.45),
)

# Normalize weighted monthly factors so sum(monthly_generation_kwh) == annual_generation_kwh
_WEIGHTED_YEAR_FACTOR = sum(days * factor for _, days, factor in MONTHLY_SEASONALITY) / 365.0

SYSTEM_TYPE_CAPEX_MULTIPLIER: dict[str, float] = {
    "on_grid": 1.00,
    "hybrid": 1.20,
    "off_grid": 1.35,
}


def list_solar_regions() -> list[SolarRegionItem]:
    """Return the Uzbekistan solar irradiance reference regions."""
    return list(UZBEKISTAN_REGIONS.values())


def calculate_solar(req: SolarCalcRequest) -> tuple[SolarOutputs, SolarCharts]:
    """Compute PV plant sizing, energy yield, CO2 offset, payback, LCOE, and chart series."""
    if req.region == "custom":
        assert req.custom_psh is not None
        effective_psh = req.custom_psh
        optimal_tilt_deg = 35
    else:
        region_info = UZBEKISTAN_REGIONS[req.region]
        effective_psh = region_info.psh
        optimal_tilt_deg = region_info.optimal_tilt_deg

    required_kwp = req.daily_demand_kwh / (effective_psh * req.performance_ratio)
    panel_count = max(1, math.ceil((required_kwp * 1000.0) / req.panel_wattage_wp))
    installed_kwp = (panel_count * req.panel_wattage_wp) / 1000.0
    net_area_m2 = panel_count * req.panel_area_m2
    gross_area_m2 = 1.25 * net_area_m2

    annual_generation_kwh = installed_kwp * effective_psh * 365.0 * req.performance_ratio
    annual_co2_savings_tonnes = (
        annual_generation_kwh * req.grid_emission_factor_kg_co2_kwh
    ) / 1000.0

    capex_multiplier = SYSTEM_TYPE_CAPEX_MULTIPLIER[req.system_type]
    capex_usd = installed_kwp * req.capex_per_kwp_usd * capex_multiplier
    annual_opex_usd = 0.015 * capex_usd
    annual_gross_savings_usd = annual_generation_kwh * req.electricity_tariff_usd_kwh
    annual_net_savings_usd = annual_gross_savings_usd - annual_opex_usd
    payback_years = (capex_usd / annual_net_savings_usd) if annual_net_savings_usd > 0 else None

    # Monthly generation profile (12 months)
    monthly_profile: list[SolarMonthlyPoint] = []
    for idx, (month_code, days, raw_factor) in enumerate(MONTHLY_SEASONALITY, start=1):
        norm_factor = raw_factor / _WEIGHTED_YEAR_FACTOR
        psh_day = effective_psh * norm_factor
        gen_kwh = installed_kwp * psh_day * days * req.performance_ratio
        savings_usd = gen_kwh * req.electricity_tariff_usd_kwh
        monthly_profile.append(
            SolarMonthlyPoint(
                month_index=idx,
                month_code=month_code,
                psh_day=round(psh_day, 2),
                generation_kwh=round(gen_kwh, 2),
                savings_usd=round(savings_usd, 2),
            )
        )

    # Lifetime cashflow curve & LCOE with annual module degradation
    cashflow_curve: list[SolarCashflowPoint] = [
        SolarCashflowPoint(
            year=0,
            generation_kwh=0.0,
            cumulative_cashflow_usd=round(-capex_usd, 2),
        )
    ]
    cumulative_cf = -capex_usd
    total_lifetime_gen_kwh = 0.0
    for year in range(1, req.lifetime_years + 1):
        deg_factor = (1.0 - req.annual_degradation_pct / 100.0) ** (year - 1)
        year_gen = annual_generation_kwh * deg_factor
        year_net = (year_gen * req.electricity_tariff_usd_kwh) - annual_opex_usd
        cumulative_cf += year_net
        total_lifetime_gen_kwh += year_gen
        cashflow_curve.append(
            SolarCashflowPoint(
                year=year,
                generation_kwh=round(year_gen, 2),
                cumulative_cashflow_usd=round(cumulative_cf, 2),
            )
        )

    total_lifetime_cost = capex_usd + (annual_opex_usd * req.lifetime_years)
    lcoe_usd_kwh = total_lifetime_cost / total_lifetime_gen_kwh

    outputs = SolarOutputs(
        effective_psh=round(effective_psh, 2),
        optimal_tilt_deg=optimal_tilt_deg,
        required_kwp=round(required_kwp, 3),
        panel_count=panel_count,
        installed_kwp=round(installed_kwp, 3),
        installed_capacity_kwp=round(installed_kwp, 3),
        net_area_m2=round(net_area_m2, 2),
        gross_area_m2=round(gross_area_m2, 2),
        annual_generation_kwh=round(annual_generation_kwh, 2),
        annual_co2_savings_tonnes=round(annual_co2_savings_tonnes, 3),
        capex_usd=round(capex_usd, 2),
        annual_opex_usd=round(annual_opex_usd, 2),
        annual_net_savings_usd=round(annual_net_savings_usd, 2),
        payback_years=round(payback_years, 2) if payback_years is not None else None,
        lcoe_usd_kwh=round(lcoe_usd_kwh, 4),
    )
    charts = SolarCharts(
        monthly_profile=monthly_profile,
        cashflow_curve=cashflow_curve,
    )
    return outputs, charts
