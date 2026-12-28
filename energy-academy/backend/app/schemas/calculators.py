"""Pydantic v2 request and response schemas for the 4 engineering calculators and history."""

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator, model_validator

ModuleType = Literal["thermal", "solar", "electrical", "audit"]
SolarRegionCode = Literal["tashkent", "samarkand", "bukhara", "nukus", "fergana", "custom"]
SolarSystemType = Literal["on_grid", "off_grid", "hybrid"]
ConductorMaterial = Literal["copper", "aluminum"]
EcmType = Literal["led_lighting", "vfd_motors", "wall_insulation", "hvac_upgrade"]


def _approx_saturation_temp_c(pressure_mpa: float) -> float:
    """Estimate water saturation / pseudo-critical temperature (deg C) for superheat validation."""
    import math

    if pressure_mpa >= 22.064:
        return 373.95 + 2.5 * (pressure_mpa - 22.064)
    pressure_kpa = pressure_mpa * 1000.0
    t_sat = 3816.44 / (18.3036 - math.log(pressure_kpa * 7.50062)) - 227.02
    return min(t_sat, 373.95)


# ---------------------------------------------------------------------------
# Module 1: Thermal Power Engineering
# ---------------------------------------------------------------------------


class ThermalCalcRequest(BaseModel):
    """Input parameters for Rankine cycle & steam power plant calculation."""

    model_config = ConfigDict(populate_by_name=True)

    steam_mass_flow_kg_s: float = Field(
        default=120.0,
        ge=0.1,
        le=2000.0,
        validation_alias=AliasChoices("steam_mass_flow_kg_s", "steam_mass_flow_kgs"),
    )
    steam_pressure_mpa: float = Field(default=13.0, ge=0.5, le=30.0)
    steam_temp_c: float = Field(default=540.0, ge=200.0, le=650.0)
    condenser_pressure_kpa: float = Field(default=5.0, ge=2.0, le=100.0)
    turbine_isentropic_eff: float = Field(
        default=0.86,
        ge=0.50,
        le=0.95,
        validation_alias=AliasChoices("turbine_isentropic_eff", "turbine_efficiency"),
    )
    mechanical_eff: float = Field(default=0.985, ge=0.80, le=0.995)
    generator_eff: float = Field(
        default=0.985,
        ge=0.85,
        le=0.995,
        validation_alias=AliasChoices("generator_eff", "generator_efficiency"),
    )
    boiler_eff: float = Field(
        default=0.91,
        ge=0.60,
        le=0.96,
        validation_alias=AliasChoices("boiler_eff", "boiler_efficiency"),
    )
    pump_eff: float = Field(default=0.80, ge=0.50, le=0.92)
    fuel_lhv_mj_kg: float = Field(default=35.0, ge=10.0, le=55.0)
    save_to_history: bool = Field(
        default=True,
        validation_alias=AliasChoices("save_to_history", "save"),
    )

    @model_validator(mode="after")
    def validate_superheated_steam(self) -> "ThermalCalcRequest":
        t_sat = _approx_saturation_temp_c(self.steam_pressure_mpa)
        min_temp = t_sat + 15.0
        if self.steam_temp_c <= min_temp:
            raise ValueError(
                f"steam_temp_c ({self.steam_temp_c:.1f} C) must exceed saturation temperature "
                f"+ 15 C ({min_temp:.1f} C) at {self.steam_pressure_mpa:.2f} MPa for superheated steam"
            )
        return self


class ThermalOutputs(BaseModel):
    """Computed thermodynamic states, power outputs, efficiencies, and fuel metrics."""

    h1_kj_kg: float
    h2_kj_kg: float
    h3_kj_kg: float
    h4_kj_kg: float
    condenser_temp_c: float
    carnot_efficiency_pct: float
    turbine_power_mw: float
    pump_power_mw: float
    net_power_mw: float
    boiler_heat_input_mw: float
    fuel_thermal_power_mw: float
    condenser_heat_load_mw: float
    rankine_efficiency_pct: float
    net_plant_efficiency_pct: float
    cycle_efficiency: float
    net_efficiency: float
    specific_fuel_consumption_g_kwh: float
    fuel_mass_flow_kg_s: float


class ThermalPressurePoint(BaseModel):
    pressure_mpa: float
    rankine_efficiency_pct: float
    net_plant_efficiency_pct: float
    net_power_mw: float
    b_e_g_kwh: float


class ThermalTemperaturePoint(BaseModel):
    temp_c: float
    rankine_efficiency_pct: float
    net_plant_efficiency_pct: float
    net_power_mw: float
    b_e_g_kwh: float


class ThermalEnergyBalanceItem(BaseModel):
    name: str
    power_mw: float
    share_pct: float


class ThermalCharts(BaseModel):
    pressure_sensitivity: list[ThermalPressurePoint]
    temperature_sensitivity: list[ThermalTemperaturePoint]
    energy_balance: list[ThermalEnergyBalanceItem]


class ThermalCalcResponse(BaseModel):
    calculation_id: UUID | None = None
    module_type: Literal["thermal"] = "thermal"
    inputs: dict[str, Any]
    outputs: ThermalOutputs
    charts: ThermalCharts


# ---------------------------------------------------------------------------
# Module 2: Solar Energy Engineering
# ---------------------------------------------------------------------------


class SolarRegionItem(BaseModel):
    code: str
    name_i18n: dict[str, str]
    psh: float
    optimal_tilt_deg: int
    latitude: float


class SolarRegionsResponse(BaseModel):
    regions: list[SolarRegionItem]


class SolarCalcRequest(BaseModel):
    """Input parameters for solar PV plant sizing and financial analysis."""

    model_config = ConfigDict(populate_by_name=True)

    region: SolarRegionCode = "tashkent"
    custom_psh: float | None = Field(default=None, ge=1.5, le=8.0)
    daily_demand_kwh: float = Field(
        default=50.0,
        ge=1.0,
        le=1_000_000.0,
        validation_alias=AliasChoices("daily_demand_kwh", "daily_load_kwh"),
    )
    panel_wattage_wp: float = Field(
        default=550.0,
        ge=100.0,
        le=800.0,
        validation_alias=AliasChoices("panel_wattage_wp", "panel_watt_peak"),
    )
    panel_area_m2: float = Field(default=2.58, ge=0.5, le=4.0)
    performance_ratio: float = Field(default=0.80, ge=0.50, le=0.92)
    system_type: SolarSystemType = "on_grid"
    capex_per_kwp_usd: float = Field(default=850.0, ge=300.0, le=3000.0)
    electricity_tariff_usd_kwh: float = Field(
        default=0.08,
        ge=0.01,
        le=1.0,
        validation_alias=AliasChoices("electricity_tariff_usd_kwh", "electricity_tariff_usd"),
    )
    lifetime_years: int = Field(default=25, ge=10, le=35)
    annual_degradation_pct: float = Field(default=0.5, ge=0.0, le=2.0)
    grid_emission_factor_kg_co2_kwh: float = Field(default=0.48, ge=0.1, le=1.2)
    save_to_history: bool = Field(
        default=True,
        validation_alias=AliasChoices("save_to_history", "save"),
    )

    @model_validator(mode="after")
    def validate_custom_psh(self) -> "SolarCalcRequest":
        if self.region == "custom" and self.custom_psh is None:
            raise ValueError("custom_psh is required when region is 'custom'")
        return self


class SolarOutputs(BaseModel):
    effective_psh: float
    optimal_tilt_deg: int
    required_kwp: float
    panel_count: int
    installed_kwp: float
    installed_capacity_kwp: float
    net_area_m2: float
    gross_area_m2: float
    annual_generation_kwh: float
    annual_co2_savings_tonnes: float
    capex_usd: float
    annual_opex_usd: float
    annual_net_savings_usd: float
    payback_years: float | None
    lcoe_usd_kwh: float


class SolarMonthlyPoint(BaseModel):
    month_index: int
    month_code: str
    psh_day: float
    generation_kwh: float
    savings_usd: float


class SolarCashflowPoint(BaseModel):
    year: int
    generation_kwh: float
    cumulative_cashflow_usd: float


class SolarCharts(BaseModel):
    monthly_profile: list[SolarMonthlyPoint]
    cashflow_curve: list[SolarCashflowPoint]


class SolarCalcResponse(BaseModel):
    calculation_id: UUID | None = None
    module_type: Literal["solar"] = "solar"
    inputs: dict[str, Any]
    outputs: SolarOutputs
    charts: SolarCharts


# ---------------------------------------------------------------------------
# Module 3: Electrical Power Engineering
# ---------------------------------------------------------------------------


class ElectricalCalcRequest(BaseModel):
    """Input parameters for 3-phase power, cable sizing, PF compensation, and transformer analysis."""

    model_config = ConfigDict(populate_by_name=True)

    active_power_kw: float = Field(default=150.0, ge=0.1, le=500_000.0)
    voltage_kv: float = Field(default=0.4, ge=0.22, le=500.0)
    power_factor: float = Field(
        default=0.82,
        ge=0.10,
        le=1.00,
        validation_alias=AliasChoices("power_factor", "cos_phi"),
    )
    target_power_factor: float = Field(
        default=0.95,
        ge=0.80,
        le=1.00,
        validation_alias=AliasChoices("target_power_factor", "target_cos_phi"),
    )
    line_length_km: float = Field(default=0.25, ge=0.01, le=500.0)
    conductor_material: ConductorMaterial = Field(
        default="copper",
        validation_alias=AliasChoices("conductor_material", "cable_material"),
    )
    max_voltage_drop_pct: float = Field(default=5.0, ge=1.0, le=10.0)
    transformer_rated_kva: float | None = Field(default=None, ge=10.0, le=1_000_000.0)
    transformer_no_load_loss_kw: float | None = Field(default=None, ge=0.0, le=50_000.0)
    transformer_load_loss_kw: float | None = Field(default=None, ge=0.0, le=100_000.0)
    save_to_history: bool = Field(
        default=True,
        validation_alias=AliasChoices("save_to_history", "save"),
    )


class ElectricalOutputs(BaseModel):
    apparent_power_kva: float
    reactive_power_kvar: float
    line_current_a: float
    recommended_cable_mm2: float
    parallel_cables_count: int
    cable_ampacity_a: float
    voltage_drop_v: float
    voltage_drop_pct: float
    voltage_drop_compliant: bool
    capacitor_bank_kvar: float
    compensated_current_a: float
    transformer_rated_kva: float
    transformer_loading_pct: float
    transformer_overload_warning: bool
    transformer_core_loss_kw: float
    transformer_copper_loss_kw: float
    transformer_total_loss_kw: float
    transformer_efficiency_pct: float


class TransformerEfficiencyPoint(BaseModel):
    load_pct: float
    efficiency_pct: float
    total_loss_kw: float
    core_loss_kw: float
    copper_loss_kw: float


class PowerFactorCurvePoint(BaseModel):
    power_factor: float
    line_current_a: float
    apparent_power_kva: float
    voltage_drop_pct: float


class ElectricalCharts(BaseModel):
    transformer_efficiency_curve: list[TransformerEfficiencyPoint]
    power_factor_curve: list[PowerFactorCurvePoint]


class ElectricalCalcResponse(BaseModel):
    calculation_id: UUID | None = None
    module_type: Literal["electrical"] = "electrical"
    inputs: dict[str, Any]
    outputs: ElectricalOutputs
    charts: ElectricalCharts


# ---------------------------------------------------------------------------
# Module 4: Energy Audit (ISO 50002)
# ---------------------------------------------------------------------------


_ECM_CATEGORY_MAP: dict[str, str] = {
    "led": "led_lighting",
    "vfd": "vfd_motors",
    "insulation": "wall_insulation",
    "hvac": "hvac_upgrade",
}


class EcmInputItem(BaseModel):
    """Single Energy Conservation Measure (ECM) configuration."""

    model_config = ConfigDict(populate_by_name=True)

    ecm_type: EcmType = Field(..., validation_alias=AliasChoices("ecm_type", "category"))
    name: str | None = Field(default=None, max_length=200)
    capex_usd: float | None = Field(default=None, ge=0.0, le=100_000_000.0)
    savings_pct: float | None = Field(default=None, ge=0.0, le=80.0)
    annual_savings_kwh: float | None = Field(default=None, ge=0.0, le=1_000_000_000.0)

    @field_validator("ecm_type", mode="before")
    @classmethod
    def normalize_ecm_type(cls, value: Any) -> Any:
        if isinstance(value, str):
            key = value.strip().lower()
            return _ECM_CATEGORY_MAP.get(key, key)
        return value


def _default_ecms() -> list[EcmInputItem]:
    return [
        EcmInputItem(ecm_type="led_lighting"),
        EcmInputItem(ecm_type="vfd_motors"),
        EcmInputItem(ecm_type="wall_insulation"),
        EcmInputItem(ecm_type="hvac_upgrade"),
    ]


class AuditCalcRequest(BaseModel):
    """Input parameters for ISO 50002 building envelope heat loss & ECM audit."""

    model_config = ConfigDict(populate_by_name=True)

    wall_area_m2: float = Field(default=800.0, ge=0.0, le=1_000_000.0)
    wall_u_value: float = Field(default=1.2, ge=0.05, le=8.0)
    window_area_m2: float = Field(default=180.0, ge=0.0, le=1_000_000.0)
    window_u_value: float = Field(default=2.8, ge=0.05, le=8.0)
    roof_area_m2: float = Field(default=600.0, ge=0.0, le=1_000_000.0)
    roof_u_value: float = Field(default=0.9, ge=0.05, le=8.0)
    floor_area_m2: float = Field(default=600.0, ge=0.0, le=1_000_000.0)
    floor_u_value: float = Field(default=0.7, ge=0.05, le=8.0)
    indoor_temp_c: float = Field(default=20.0, ge=15.0, le=28.0)
    outdoor_temp_c: float = Field(default=-5.0, ge=-40.0, le=15.0)
    heating_degree_days: float = Field(default=2400.0, ge=500.0, le=8000.0)
    heated_floor_area_m2: float | None = Field(default=None, ge=10.0, le=1_000_000.0)
    annual_energy_kwh: float | None = Field(default=None, gt=0.0, le=1_000_000_000.0)
    annual_electricity_kwh: float = Field(default=180_000.0, ge=0.0, le=1_000_000_000.0)
    annual_heating_kwh: float = Field(default=240_000.0, ge=0.0, le=1_000_000_000.0)
    energy_tariff_usd_kwh: float = Field(
        default=0.07,
        ge=0.01,
        le=1.0,
        validation_alias=AliasChoices("energy_tariff_usd_kwh", "electricity_tariff_usd"),
    )
    emission_factor_kg_co2_kwh: float = Field(default=0.48, ge=0.1, le=1.2)
    ecms: list[EcmInputItem] = Field(default_factory=_default_ecms)
    save_to_history: bool = Field(
        default=True,
        validation_alias=AliasChoices("save_to_history", "save"),
    )

    @model_validator(mode="after")
    def validate_audit_physics(self) -> "AuditCalcRequest":
        if self.heated_floor_area_m2 is None:
            self.heated_floor_area_m2 = self.floor_area_m2 if self.floor_area_m2 >= 10.0 else 1200.0
        if (
            self.annual_energy_kwh is not None
            and "annual_electricity_kwh" not in self.model_fields_set
            and "annual_heating_kwh" not in self.model_fields_set
        ):
            self.annual_electricity_kwh = round(0.45 * self.annual_energy_kwh, 2)
            self.annual_heating_kwh = round(
                self.annual_energy_kwh - self.annual_electricity_kwh, 2
            )
        if self.indoor_temp_c <= self.outdoor_temp_c:
            raise ValueError("indoor_temp_c must be strictly greater than outdoor_temp_c")
        if self.annual_electricity_kwh + self.annual_heating_kwh <= 0.0:
            raise ValueError("annual_electricity_kwh + annual_heating_kwh must be greater than 0")
        return self


class HeatLossElementItem(BaseModel):
    element: str
    area_m2: float
    u_value: float
    heat_loss_kw: float
    share_pct: float


class EcmResultItem(BaseModel):
    ecm_type: EcmType
    capex_usd: float
    annual_savings_kwh: float
    annual_savings_usd: float
    payback_years: float | None
    roi_pct: float
    co2_reduction_tonnes: float


class AuditPortfolioSummary(BaseModel):
    total_capex_usd: float
    total_annual_savings_kwh: float
    total_annual_savings_usd: float
    portfolio_payback_years: float | None
    portfolio_roi_pct: float
    post_ecm_sec_kwh_m2_yr: float
    total_co2_reduction_tonnes: float


class AuditOutputs(BaseModel):
    delta_t_k: float
    total_heat_loss_kw: float
    estimated_annual_envelope_loss_kwh: float
    total_annual_energy_kwh: float
    sec_kwh_m2_yr: float
    sec_kwh_m2: float
    energy_class: Literal["A+", "A", "B", "C", "D", "E", "F", "G"]
    total_co2_reduction_tons: float
    portfolio_payback_years: float | None
    portfolio_roi_pct: float
    total_annual_savings_kwh: float
    portfolio_summary: AuditPortfolioSummary


class AuditCharts(BaseModel):
    heat_loss_breakdown: list[HeatLossElementItem]
    ecm_comparison: list[EcmResultItem]


class AuditCalcResponse(BaseModel):
    calculation_id: UUID | None = None
    module_type: Literal["audit"] = "audit"
    inputs: dict[str, Any]
    outputs: AuditOutputs
    charts: AuditCharts


# ---------------------------------------------------------------------------
# Calculation History
# ---------------------------------------------------------------------------


class CalculationHistoryItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    module_type: str
    calculator_name: str
    inputs: dict[str, Any]
    outputs: dict[str, Any]
    created_at: datetime


class CalculationHistoryListResponse(BaseModel):
    items: list[CalculationHistoryItem]
    total: int
    limit: int
    offset: int
