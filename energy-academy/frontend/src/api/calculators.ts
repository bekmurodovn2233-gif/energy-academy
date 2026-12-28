import type { I18nRecord } from '../i18n/types';
import { apiClient } from './client';
import type { ModuleType } from './courses';

// ============================================================================
// Thermal Power Engineering Calculator
// ============================================================================

export interface ThermalCalcRequest {
  steam_mass_flow_kg_s: number;
  steam_pressure_mpa: number;
  steam_temp_c: number;
  condenser_pressure_kpa: number;
  turbine_isentropic_eff: number;
  mechanical_eff: number;
  generator_eff: number;
  boiler_eff: number;
  pump_eff: number;
  fuel_lhv_mj_kg: number;
  save_to_history?: boolean;
}

export interface ThermalPressurePoint {
  pressure_mpa: number;
  rankine_efficiency_pct: number;
  net_plant_efficiency_pct: number;
  net_power_mw: number;
  b_e_g_kwh: number;
}

export interface ThermalTemperaturePoint {
  temp_c: number;
  rankine_efficiency_pct: number;
  net_plant_efficiency_pct: number;
  net_power_mw: number;
  b_e_g_kwh: number;
}

export interface ThermalEnergyBalanceItem {
  name: string;
  power_mw: number;
  share_pct: number;
}

export interface ThermalCalcOutputs {
  h1_kj_kg: number;
  h2_kj_kg: number;
  h3_kj_kg: number;
  h4_kj_kg: number;
  condenser_temp_c: number;
  carnot_efficiency_pct?: number;
  turbine_power_mw: number;
  pump_power_mw: number;
  net_power_mw: number;
  boiler_heat_input_mw: number;
  fuel_thermal_power_mw: number;
  condenser_heat_load_mw: number;
  rankine_efficiency_pct: number;
  net_plant_efficiency_pct: number;
  cycle_efficiency?: number;
  net_efficiency?: number;
  specific_fuel_consumption_g_kwh: number;
  fuel_mass_flow_kg_s: number;
}

export interface ThermalCalcResponse {
  calculation_id?: string | null;
  module_type: 'thermal';
  inputs: ThermalCalcRequest;
  outputs: ThermalCalcOutputs;
  charts: {
    pressure_sensitivity: ThermalPressurePoint[];
    temperature_sensitivity: ThermalTemperaturePoint[];
    energy_balance: ThermalEnergyBalanceItem[];
  };
}

// ============================================================================
// Solar Energy Engineering Calculator
// ============================================================================

export type SolarRegionCode =
  | 'tashkent'
  | 'samarkand'
  | 'bukhara'
  | 'nukus'
  | 'fergana'
  | 'custom';

export type SolarSystemType = 'on_grid' | 'off_grid' | 'hybrid';

export interface SolarRegionInfo {
  code: SolarRegionCode;
  name_i18n: I18nRecord;
  psh: number;
  optimal_tilt_deg: number;
  latitude?: number;
}

export interface SolarRegionsResponse {
  regions: SolarRegionInfo[];
}

export interface SolarCalcRequest {
  region: SolarRegionCode;
  custom_psh?: number | null;
  daily_demand_kwh: number;
  panel_wattage_wp: number;
  panel_area_m2: number;
  performance_ratio: number;
  system_type: SolarSystemType;
  capex_per_kwp_usd: number;
  electricity_tariff_usd_kwh: number;
  lifetime_years: number;
  annual_degradation_pct: number;
  grid_emission_factor_kg_co2_kwh: number;
  save_to_history?: boolean;
}

export interface SolarMonthlyPoint {
  month_index: number;
  month_code: string;
  psh_day: number;
  generation_kwh: number;
  savings_usd: number;
}

export interface SolarCashflowPoint {
  year: number;
  generation_kwh: number;
  cumulative_cashflow_usd: number;
}

export interface SolarCalcOutputs {
  effective_psh: number;
  optimal_tilt_deg: number;
  required_kwp: number;
  panel_count: number;
  installed_kwp: number;
  net_area_m2: number;
  gross_area_m2: number;
  annual_generation_kwh: number;
  annual_co2_savings_tonnes: number;
  capex_usd: number;
  annual_opex_usd: number;
  annual_net_savings_usd: number;
  payback_years: number | null;
  lcoe_usd_kwh: number;
}

export interface SolarCalcResponse {
  calculation_id?: string | null;
  module_type: 'solar';
  inputs: SolarCalcRequest;
  outputs: SolarCalcOutputs;
  charts: {
    monthly_profile: SolarMonthlyPoint[];
    cashflow_curve: SolarCashflowPoint[];
  };
}

// ============================================================================
// Electrical Power Engineering Calculator
// ============================================================================

export type ConductorMaterial = 'copper' | 'aluminum';

export interface ElectricalCalcRequest {
  active_power_kw: number;
  voltage_kv: number;
  power_factor: number;
  target_power_factor: number;
  line_length_km: number;
  conductor_material: ConductorMaterial;
  max_voltage_drop_pct: number;
  transformer_rated_kva?: number | null;
  transformer_no_load_loss_kw?: number | null;
  transformer_load_loss_kw?: number | null;
  save_to_history?: boolean;
}

export interface TransformerEfficiencyPoint {
  load_pct: number;
  efficiency_pct: number;
  total_loss_kw: number;
  core_loss_kw: number;
  copper_loss_kw: number;
}

export interface PowerFactorCurvePoint {
  power_factor: number;
  line_current_a: number;
  apparent_power_kva: number;
  voltage_drop_pct: number;
}

export interface ElectricalCalcOutputs {
  apparent_power_kva: number;
  reactive_power_kvar: number;
  line_current_a: number;
  recommended_cable_mm2: number;
  parallel_cables_count: number;
  cable_ampacity_a: number;
  voltage_drop_v: number;
  voltage_drop_pct: number;
  voltage_drop_compliant: boolean;
  capacitor_bank_kvar: number;
  compensated_current_a: number;
  transformer_rated_kva: number;
  transformer_loading_pct: number;
  transformer_overload_warning: boolean;
  transformer_core_loss_kw: number;
  transformer_copper_loss_kw: number;
  transformer_total_loss_kw: number;
  transformer_efficiency_pct: number;
}

export interface ElectricalCalcResponse {
  calculation_id?: string | null;
  module_type: 'electrical';
  inputs: ElectricalCalcRequest;
  outputs: ElectricalCalcOutputs;
  charts: {
    transformer_efficiency_curve: TransformerEfficiencyPoint[];
    power_factor_curve: PowerFactorCurvePoint[];
  };
}

// ============================================================================
// Energy Audit (ISO 50002) Calculator
// ============================================================================

export type EcmType = 'led_lighting' | 'vfd_motors' | 'wall_insulation' | 'hvac_upgrade';

export interface EcmInputItem {
  ecm_type: EcmType;
  capex_usd?: number | null;
  savings_pct?: number | null;
}

export interface AuditCalcRequest {
  wall_area_m2: number;
  wall_u_value: number;
  window_area_m2: number;
  window_u_value: number;
  roof_area_m2: number;
  roof_u_value: number;
  floor_area_m2: number;
  floor_u_value: number;
  indoor_temp_c: number;
  outdoor_temp_c: number;
  heating_degree_days: number;
  heated_floor_area_m2: number;
  annual_electricity_kwh: number;
  annual_heating_kwh: number;
  energy_tariff_usd_kwh: number;
  emission_factor_kg_co2_kwh: number;
  ecms: EcmInputItem[];
  save_to_history?: boolean;
}

export interface HeatLossBreakdownItem {
  element: string;
  area_m2: number;
  u_value: number;
  heat_loss_kw: number;
  share_pct: number;
}

export interface EcmResultItem {
  ecm_type: EcmType | string;
  capex_usd: number;
  annual_savings_kwh: number;
  annual_savings_usd: number;
  payback_years: number | null;
  roi_pct: number;
  co2_reduction_tonnes: number;
}

export interface AuditPortfolioSummary {
  total_capex_usd: number;
  total_annual_savings_kwh: number;
  total_annual_savings_usd: number;
  portfolio_payback_years: number | null;
  portfolio_roi_pct: number;
  post_ecm_sec_kwh_m2_yr: number;
  total_co2_reduction_tonnes: number;
}

export interface AuditCalcOutputs {
  delta_t_k: number;
  total_heat_loss_kw: number;
  estimated_annual_envelope_loss_kwh: number;
  total_annual_energy_kwh: number;
  sec_kwh_m2_yr: number;
  energy_class: 'A+' | 'A' | 'B' | 'C' | 'D' | 'E' | 'F' | 'G' | string;
  heat_loss_breakdown?: HeatLossBreakdownItem[];
  ecm_results?: EcmResultItem[];
  portfolio_summary: AuditPortfolioSummary;
}

export interface AuditCalcResponse {
  calculation_id?: string | null;
  module_type: 'audit';
  inputs: AuditCalcRequest;
  outputs: AuditCalcOutputs;
  charts: {
    heat_loss_breakdown: HeatLossBreakdownItem[];
    ecm_comparison: EcmResultItem[];
  };
}

// ============================================================================
// Calculation History
// ============================================================================

export interface CalculationHistoryItem {
  id: string;
  user_id?: string;
  module_type: ModuleType;
  calculator_name: string;
  inputs: Record<string, unknown>;
  outputs: Record<string, unknown>;
  created_at: string;
}

export interface CalculationHistoryResponse {
  items: CalculationHistoryItem[];
  total: number;
  limit: number;
  offset: number;
}

export interface HistoryQueryParams {
  module_type?: ModuleType;
  limit?: number;
  offset?: number;
}

// ============================================================================
// API Functions
// ============================================================================

export async function calculateThermal(payload: ThermalCalcRequest): Promise<ThermalCalcResponse> {
  const { data } = await apiClient.post<ThermalCalcResponse>('/calculators/thermal', payload);
  return data;
}

export async function calculateSolar(payload: SolarCalcRequest): Promise<SolarCalcResponse> {
  const { data } = await apiClient.post<SolarCalcResponse>('/calculators/solar', payload);
  return data;
}

export async function getSolarRegions(): Promise<SolarRegionsResponse> {
  const { data } = await apiClient.get<SolarRegionsResponse>('/calculators/solar/regions');
  return data;
}

export async function calculateElectrical(
  payload: ElectricalCalcRequest
): Promise<ElectricalCalcResponse> {
  const { data } = await apiClient.post<ElectricalCalcResponse>('/calculators/electrical', payload);
  return data;
}

export async function calculateAudit(payload: AuditCalcRequest): Promise<AuditCalcResponse> {
  const { data } = await apiClient.post<AuditCalcResponse>('/calculators/audit', payload);
  return data;
}

export async function getCalculationHistory(
  params: HistoryQueryParams = {}
): Promise<CalculationHistoryResponse> {
  const { data } = await apiClient.get<CalculationHistoryResponse>('/calculators/history', {
    params,
  });
  return data;
}

export async function getCalculationHistoryById(calcId: string): Promise<CalculationHistoryItem> {
  const { data } = await apiClient.get<CalculationHistoryItem>(
    `/calculators/history/${encodeURIComponent(calcId)}`
  );
  return data;
}

export async function deleteCalculationHistory(calcId: string): Promise<void> {
  await apiClient.delete(`/calculators/history/${encodeURIComponent(calcId)}`);
}

export const calculatorsApi = {
  calculateThermal,
  calculateSolar,
  getSolarRegions,
  calculateElectrical,
  calculateAudit,
  getCalculationHistory,
  getCalculationHistoryById,
  deleteCalculationHistory,
};
