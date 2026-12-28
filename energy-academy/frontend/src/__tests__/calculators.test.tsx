import React from 'react';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import * as authApiModule from '../api/auth';
import * as calculatorsApiModule from '../api/calculators';
import { clearTokens, setTokens } from '../api/client';
import * as coursesApiModule from '../api/courses';
import { ToastProvider } from '../components/ui/ToastProvider';
import { AuthProvider } from '../context/AuthContext';
import { I18nProvider, LANG_STORAGE_KEY } from '../i18n/I18nContext';
import AuditModulePage from '../modules/audit';
import ElectricalModulePage from '../modules/electrical';
import SolarModulePage from '../modules/solar';
import ThermalModulePage from '../modules/thermal';

vi.mock('recharts', async () => {
  const actual = await vi.importActual<typeof import('recharts')>('recharts');
  return {
    ...actual,
    ResponsiveContainer: ({ children }: { children: React.ReactNode }) => (
      <div data-testid="recharts-container" style={{ width: 640, height: 300 }}>
        {children}
      </div>
    ),
  };
});

const MOCK_USER: authApiModule.User = {
  id: 'u-1',
  email: 'engineer@eea.uz',
  full_name: 'Azizbek Engineer',
  role: 'engineer',
  preferred_lang: 'en',
  created_at: '2026-01-01T00:00:00Z',
};

const MOCK_THERMAL_RESPONSE: calculatorsApiModule.ThermalCalcResponse = {
  calculation_id: 'calc-th-1',
  module_type: 'thermal',
  inputs: {
    steam_mass_flow_kg_s: 120,
    steam_pressure_mpa: 13,
    steam_temp_c: 540,
    condenser_pressure_kpa: 5,
    turbine_isentropic_eff: 0.86,
    mechanical_eff: 0.985,
    generator_eff: 0.985,
    boiler_eff: 0.91,
    pump_eff: 0.8,
    fuel_lhv_mj_kg: 35,
  },
  outputs: {
    h1_kj_kg: 3445.2,
    h2_kj_kg: 2180.4,
    h3_kj_kg: 137.8,
    h4_kj_kg: 154.1,
    condenser_temp_c: 32.9,
    carnot_efficiency_pct: 62.4,
    turbine_power_mw: 147.25,
    pump_power_mw: 1.96,
    net_power_mw: 145.29,
    boiler_heat_input_mw: 394.93,
    fuel_thermal_power_mw: 433.99,
    condenser_heat_load_mw: 245.11,
    rankine_efficiency_pct: 37.94,
    net_plant_efficiency_pct: 33.48,
    specific_fuel_consumption_g_kwh: 366.9,
    fuel_mass_flow_kg_s: 12.4,
  },
  charts: {
    pressure_sensitivity: [
      { pressure_mpa: 4, rankine_efficiency_pct: 34.1, net_plant_efficiency_pct: 30.2, net_power_mw: 128, b_e_g_kwh: 406 },
      { pressure_mpa: 13, rankine_efficiency_pct: 37.9, net_plant_efficiency_pct: 33.5, net_power_mw: 145.3, b_e_g_kwh: 367 },
    ],
    temperature_sensitivity: [
      { temp_c: 420, rankine_efficiency_pct: 35.4, net_plant_efficiency_pct: 31.3, net_power_mw: 132, b_e_g_kwh: 392 },
      { temp_c: 540, rankine_efficiency_pct: 37.9, net_plant_efficiency_pct: 33.5, net_power_mw: 145.3, b_e_g_kwh: 367 },
    ],
    energy_balance: [
      { name: 'Net Electricity', power_mw: 145.3, share_pct: 33.5 },
      { name: 'Condenser Rejection', power_mw: 245.1, share_pct: 56.5 },
    ],
  },
};

const MOCK_SOLAR_REGIONS: calculatorsApiModule.SolarRegionsResponse = {
  regions: [
    { code: 'tashkent', name_i18n: { uz: 'Toshkent', ru: 'Ташкент', en: 'Tashkent' }, psh: 4.85, optimal_tilt_deg: 35 },
    { code: 'bukhara', name_i18n: { uz: 'Buxoro', ru: 'Бухара', en: 'Bukhara' }, psh: 5.35, optimal_tilt_deg: 34 },
  ],
};

const MOCK_SOLAR_RESPONSE: calculatorsApiModule.SolarCalcResponse = {
  calculation_id: 'calc-sol-1',
  module_type: 'solar',
  inputs: {
    region: 'bukhara',
    daily_demand_kwh: 50,
    panel_wattage_wp: 550,
    panel_area_m2: 2.58,
    performance_ratio: 0.8,
    system_type: 'on_grid',
    capex_per_kwp_usd: 850,
    electricity_tariff_usd_kwh: 0.08,
    lifetime_years: 25,
    annual_degradation_pct: 0.5,
    grid_emission_factor_kg_co2_kwh: 0.48,
  },
  outputs: {
    effective_psh: 5.35,
    optimal_tilt_deg: 34,
    required_kwp: 11.68,
    panel_count: 22,
    installed_kwp: 12.1,
    net_area_m2: 56.76,
    gross_area_m2: 70.95,
    annual_generation_kwh: 18902,
    annual_co2_savings_tonnes: 9.07,
    capex_usd: 10285,
    annual_opex_usd: 154.28,
    annual_net_savings_usd: 1357.88,
    payback_years: 7.6,
    lcoe_usd_kwh: 0.032,
  },
  charts: {
    monthly_profile: [
      { month_index: 1, month_code: 'Jan', psh_day: 2.89, generation_kwh: 850, savings_usd: 68 },
      { month_index: 7, month_code: 'Jul', psh_day: 8.03, generation_kwh: 2360, savings_usd: 189 },
    ],
    cashflow_curve: [
      { year: 0, generation_kwh: 0, cumulative_cashflow_usd: -10285 },
      { year: 10, generation_kwh: 18000, cumulative_cashflow_usd: 3200 },
    ],
  },
};

const MOCK_ELECTRICAL_RESPONSE: calculatorsApiModule.ElectricalCalcResponse = {
  calculation_id: 'calc-el-1',
  module_type: 'electrical',
  inputs: {
    active_power_kw: 250,
    voltage_kv: 0.4,
    power_factor: 0.82,
    target_power_factor: 0.95,
    line_length_km: 0.25,
    conductor_material: 'copper',
    max_voltage_drop_pct: 5.0,
  },
  outputs: {
    apparent_power_kva: 304.9,
    reactive_power_kvar: 174.5,
    line_current_a: 440.1,
    recommended_cable_mm2: 240,
    parallel_cables_count: 2,
    cable_ampacity_a: 960,
    voltage_drop_v: 22.4,
    voltage_drop_pct: 5.6,
    voltage_drop_compliant: false,
    capacitor_bank_kvar: 92.3,
    compensated_current_a: 379.8,
    transformer_rated_kva: 400,
    transformer_loading_pct: 88.2,
    transformer_overload_warning: true,
    transformer_core_loss_kw: 0.8,
    transformer_copper_loss_kw: 3.42,
    transformer_total_loss_kw: 4.22,
    transformer_efficiency_pct: 98.34,
  },
  charts: {
    transformer_efficiency_curve: [
      { load_pct: 50, efficiency_pct: 98.8, total_loss_kw: 1.9, core_loss_kw: 0.8, copper_loss_kw: 1.1 },
      { load_pct: 100, efficiency_pct: 98.1, total_loss_kw: 5.2, core_loss_kw: 0.8, copper_loss_kw: 4.4 },
    ],
    power_factor_curve: [
      { power_factor: 0.7, line_current_a: 515.5, apparent_power_kva: 357.1, voltage_drop_pct: 6.4 },
      { power_factor: 0.95, line_current_a: 379.8, apparent_power_kva: 263.2, voltage_drop_pct: 4.1 },
    ],
  },
};

const MOCK_AUDIT_RESPONSE: calculatorsApiModule.AuditCalcResponse = {
  calculation_id: 'calc-au-1',
  module_type: 'audit',
  inputs: {
    wall_area_m2: 650,
    wall_u_value: 0.9,
    window_area_m2: 180,
    window_u_value: 2.6,
    roof_area_m2: 450,
    roof_u_value: 0.65,
    floor_area_m2: 450,
    floor_u_value: 0.55,
    indoor_temp_c: 20,
    outdoor_temp_c: -5,
    heating_degree_days: 2400,
    heated_floor_area_m2: 1200,
    annual_electricity_kwh: 180000,
    annual_heating_kwh: 240000,
    energy_tariff_usd_kwh: 0.07,
    emission_factor_kg_co2_kwh: 0.48,
    ecms: [{ ecm_type: 'led_lighting' }, { ecm_type: 'vfd_motors' }],
  },
  outputs: {
    delta_t_k: 25,
    total_heat_loss_kw: 39.83,
    estimated_annual_envelope_loss_kwh: 91760,
    total_annual_energy_kwh: 420000,
    sec_kwh_m2_yr: 350.0,
    energy_class: 'D',
    portfolio_summary: {
      total_capex_usd: 22000,
      total_annual_savings_kwh: 98000,
      total_annual_savings_usd: 6860,
      portfolio_payback_years: 3.2,
      portfolio_roi_pct: 31.2,
      post_ecm_sec_kwh_m2_yr: 268.3,
      total_co2_reduction_tonnes: 47.04,
    },
  },
  charts: {
    heat_loss_breakdown: [
      { element: 'Walls', area_m2: 650, u_value: 0.9, heat_loss_kw: 14.63, share_pct: 36.7 },
      { element: 'Windows', area_m2: 180, u_value: 2.6, heat_loss_kw: 11.7, share_pct: 29.4 },
    ],
    ecm_comparison: [
      { ecm_type: 'led_lighting', capex_usd: 8000, annual_savings_kwh: 42000, annual_savings_usd: 2940, payback_years: 2.7, roi_pct: 36.8, co2_reduction_tonnes: 20.16 },
      { ecm_type: 'vfd_motors', capex_usd: 14000, annual_savings_kwh: 56000, annual_savings_usd: 3920, payback_years: 3.6, roi_pct: 28.0, co2_reduction_tonnes: 26.88 },
    ],
  },
};

function renderWithProviders(ui: React.ReactElement) {
  return render(
    <I18nProvider>
      <ToastProvider>
        <AuthProvider>
          <MemoryRouter>{ui}</MemoryRouter>
        </AuthProvider>
      </ToastProvider>
    </I18nProvider>
  );
}

describe('Engineering Module Calculators & History', () => {
  beforeEach(() => {
    vi.restoreAllMocks();
    clearTokens();
    window.localStorage.setItem(LANG_STORAGE_KEY, 'en');
  });

  it('Thermal: renders KPIs with Carnot subtitle, triggers superheat warning, changes sliders, resets, handles errors & tabs', async () => {
    setTokens('valid-access-token', 'valid-refresh-token');
    vi.spyOn(authApiModule.authApi, 'getMe').mockResolvedValue(MOCK_USER);
    vi.spyOn(coursesApiModule, 'listCourses').mockResolvedValue({ items: [] });
    const calcSpy = vi
      .spyOn(calculatorsApiModule, 'calculateThermal')
      .mockResolvedValueOnce(MOCK_THERMAL_RESPONSE)
      .mockRejectedValueOnce(new Error('Thermal API error'))
      .mockResolvedValue(MOCK_THERMAL_RESPONSE);

    const { container } = renderWithProviders(<ThermalModulePage />);

    await waitFor(() => {
      expect(calcSpy).toHaveBeenCalledTimes(1);
    });

    expect(screen.getByTestId('kpi-thermal-net-power')).toHaveTextContent('145.29');
    expect(screen.getByTestId('kpi-thermal-rankine-eff')).toHaveTextContent('37.94');
    expect(screen.getByTestId('kpi-thermal-rankine-eff')).toHaveTextContent('Carnot: 62.4%');
    expect(screen.getByTestId('kpi-thermal-sfc')).toHaveTextContent('366.9');
    expect(screen.getAllByTestId('recharts-container').length).toBeGreaterThanOrEqual(3);

    // Adjust sliders (including supercritical pressure & low temp to trigger superheatWarn)
    const rangeInputs = container.querySelectorAll<HTMLInputElement>('input[type="range"]');
    for (const input of Array.from(rangeInputs)) {
      fireEvent.change(input, { target: { value: input.min } });
    }
    // Set P=24 MPa (supercritical) and T=300 C -> triggers superheat warning banner
    fireEvent.change(rangeInputs[1], { target: { value: '24' } });
    fireEvent.change(rangeInputs[2], { target: { value: '300' } });
    expect(screen.getByText(/saturation temperature/i)).toBeInTheDocument();

    const user = userEvent.setup();
    // Toggle save-to-history checkbox
    const saveCheckbox = screen.getByRole('checkbox');
    await user.click(saveCheckbox);

    // Trigger API error and dismiss alert
    await user.click(screen.getByTestId('thermal-calculate-btn'));
    await waitFor(() => {
      expect(screen.getAllByText(/Thermal API error/i).length).toBeGreaterThanOrEqual(1);
    });

    // Click Reset
    await user.click(screen.getByRole('button', { name: /reset/i }));
    await waitFor(() => {
      expect(calcSpy).toHaveBeenCalledTimes(3);
    });

    // Switch to Courses tab
    await user.click(screen.getByRole('tab', { name: /courses/i }));
    await waitFor(() => {
      expect(coursesApiModule.listCourses).toHaveBeenCalledWith('thermal');
    });
  });

  it('Solar: handles regions fallback, custom PSH, system types, sliders, null payback, error & history reload', async () => {
    setTokens('valid-access-token', 'valid-refresh-token');
    vi.spyOn(authApiModule.authApi, 'getMe').mockResolvedValue(MOCK_USER);
    vi.spyOn(calculatorsApiModule, 'getSolarRegions').mockRejectedValueOnce(new Error('Regions down'));
    const calcSpy = vi
      .spyOn(calculatorsApiModule, 'calculateSolar')
      .mockResolvedValueOnce({
        ...MOCK_SOLAR_RESPONSE,
        outputs: { ...MOCK_SOLAR_RESPONSE.outputs, payback_years: null },
      })
      .mockRejectedValueOnce(new Error('Solar error'))
      .mockResolvedValue(MOCK_SOLAR_RESPONSE);
    vi.spyOn(calculatorsApiModule, 'getCalculationHistory').mockResolvedValue({
      items: [
        {
          id: 'sol-h-1',
          module_type: 'solar',
          calculator_name: 'pv_sizing',
          inputs: { region: 'bukhara', daily_demand_kwh: 120 },
          outputs: { installed_kwp: 24.2, annual_generation_kwh: 38000 },
          created_at: '2026-06-01T10:00:00Z',
        },
      ],
      total: 1,
      limit: 20,
      offset: 0,
    });

    const { container } = renderWithProviders(<SolarModulePage />);

    await waitFor(() => {
      expect(calcSpy).toHaveBeenCalledTimes(1);
    });
    expect(screen.getByTestId('kpi-solar-payback')).toHaveTextContent('N/A');

    const user = userEvent.setup();
    // Select custom region -> renders custom PSH slider
    await user.click(screen.getByTestId('solar-region-custom'));
    await user.click(screen.getByRole('button', { name: /off-grid/i }));
    await user.click(screen.getByRole('button', { name: /hybrid/i }));

    const ranges = container.querySelectorAll<HTMLInputElement>('input[type="range"]');
    for (const input of Array.from(ranges)) {
      fireEvent.change(input, { target: { value: input.min } });
    }

    // Trigger error on calculate
    await user.click(screen.getByTestId('solar-calculate-btn'));
    await waitFor(() => {
      expect(screen.getAllByText(/Solar error/i).length).toBeGreaterThanOrEqual(1);
    });

    // Click Reset
    await user.click(screen.getByRole('button', { name: /reset/i }));
    await waitFor(() => {
      expect(screen.getByTestId('kpi-solar-payback')).toHaveTextContent('7.6');
    });

    // Switch to History and reload
    await user.click(screen.getByRole('tab', { name: /history/i }));
    await waitFor(() => {
      expect(screen.getByTestId('reload-history-sol-h-1')).toBeInTheDocument();
    });
    await user.click(screen.getByTestId('reload-history-sol-h-1'));
    await waitFor(() => {
      expect(calcSpy).toHaveBeenLastCalledWith(expect.objectContaining({ region: 'bukhara' }));
    });
  });

  it('Electrical: exercises voltage presets, conductor switch, sliders, alerts, reset, error & history reload', async () => {
    setTokens('valid-access-token', 'valid-refresh-token');
    vi.spyOn(authApiModule.authApi, 'getMe').mockResolvedValue(MOCK_USER);
    const calcSpy = vi
      .spyOn(calculatorsApiModule, 'calculateElectrical')
      .mockResolvedValueOnce(MOCK_ELECTRICAL_RESPONSE)
      .mockRejectedValueOnce(new Error('Electrical error'))
      .mockResolvedValue({
        ...MOCK_ELECTRICAL_RESPONSE,
        outputs: {
          ...MOCK_ELECTRICAL_RESPONSE.outputs,
          voltage_drop_compliant: true,
          transformer_overload_warning: false,
          parallel_cables_count: 1,
        },
      });
    vi.spyOn(calculatorsApiModule, 'getCalculationHistory').mockResolvedValue({
      items: [
        {
          id: 'el-h-1',
          module_type: 'electrical',
          calculator_name: 'three_phase',
          inputs: { active_power_kw: 500, voltage_kv: 10 },
          outputs: { apparent_power_kva: 610, line_current_a: 35.2 },
          created_at: '2026-06-01T10:00:00Z',
        },
      ],
      total: 1,
      limit: 20,
      offset: 0,
    });

    const { container } = renderWithProviders(<ElectricalModulePage />);

    await waitFor(() => {
      expect(calcSpy).toHaveBeenCalledTimes(1);
    });

    expect(screen.getByTestId('kpi-electrical-apparent')).toHaveTextContent('304.9');
    expect(screen.getByTestId('kpi-electrical-current')).toHaveTextContent('440.1');
    expect(screen.getByTestId('kpi-electrical-cable')).toHaveTextContent('240');
    expect(screen.getAllByRole('alert').length).toBeGreaterThanOrEqual(2);

    const user = userEvent.setup();
    await user.click(screen.getByRole('button', { name: '10' }));
    await user.click(screen.getByRole('button', { name: /aluminum/i }));

    const ranges = container.querySelectorAll<HTMLInputElement>('input[type="range"]');
    for (const input of Array.from(ranges)) {
      fireEvent.change(input, { target: { value: input.min } });
    }

    await user.click(screen.getByTestId('electrical-calculate-btn'));
    await waitFor(() => {
      expect(screen.getAllByText(/Electrical error/i).length).toBeGreaterThanOrEqual(1);
    });

    await user.click(screen.getByRole('button', { name: /reset/i }));
    await waitFor(() => {
      expect(calcSpy).toHaveBeenCalledTimes(3);
    });

    await user.click(screen.getByRole('tab', { name: /history/i }));
    await waitFor(() => {
      expect(screen.getByTestId('reload-history-el-h-1')).toBeInTheDocument();
    });
    await user.click(screen.getByTestId('reload-history-el-h-1'));
    await waitFor(() => {
      expect(calcSpy).toHaveBeenLastCalledWith(expect.objectContaining({ voltage_kv: 10 }));
    });
  });

  it('Audit: exercises ECM toggles, envelope sliders, energy classes, reset, error & history reload', async () => {
    setTokens('valid-access-token', 'valid-refresh-token');
    vi.spyOn(authApiModule.authApi, 'getMe').mockResolvedValue(MOCK_USER);
    const calcSpy = vi
      .spyOn(calculatorsApiModule, 'calculateAudit')
      .mockResolvedValueOnce(MOCK_AUDIT_RESPONSE)
      .mockRejectedValueOnce(new Error('Audit error'))
      .mockResolvedValue({
        ...MOCK_AUDIT_RESPONSE,
        outputs: { ...MOCK_AUDIT_RESPONSE.outputs, energy_class: 'A' },
      });
    vi.spyOn(calculatorsApiModule, 'getCalculationHistory').mockResolvedValue({
      items: [
        {
          id: 'au-h-1',
          module_type: 'audit',
          calculator_name: 'iso_50002',
          inputs: { heated_floor_area_m2: 2000 },
          outputs: { sec_kwh_m2_yr: 180, energy_class: 'C' },
          created_at: '2026-06-01T10:00:00Z',
        },
      ],
      total: 1,
      limit: 20,
      offset: 0,
    });

    const { container } = renderWithProviders(<AuditModulePage />);

    await waitFor(() => {
      expect(calcSpy).toHaveBeenCalledTimes(1);
    });

    expect(screen.getByTestId('kpi-audit-heat-loss')).toHaveTextContent('39.83');
    expect(screen.getByTestId('kpi-audit-sec')).toHaveTextContent('350.0');
    expect(screen.getByTestId('kpi-audit-class')).toHaveTextContent('D');
    expect(screen.getByTestId('kpi-audit-roi')).toHaveTextContent('31.2');

    const user = userEvent.setup();
    // Toggle ECM checkboxes off and back on
    const checkboxes = screen.getAllByRole('checkbox');
    await user.click(checkboxes[0]);
    await user.click(checkboxes[0]);

    const ranges = container.querySelectorAll<HTMLInputElement>('input[type="range"]');
    for (const input of Array.from(ranges)) {
      fireEvent.change(input, { target: { value: input.min } });
    }

    await user.click(screen.getByTestId('audit-calculate-btn'));
    await waitFor(() => {
      expect(screen.getAllByText(/Audit error/i).length).toBeGreaterThanOrEqual(1);
    });

    await user.click(screen.getByRole('button', { name: /reset/i }));
    await waitFor(() => {
      expect(screen.getByTestId('kpi-audit-class')).toHaveTextContent('A');
    });

    await user.click(screen.getByRole('tab', { name: /history/i }));
    await waitFor(() => {
      expect(screen.getByTestId('reload-history-au-h-1')).toBeInTheDocument();
    });
    await user.click(screen.getByTestId('reload-history-au-h-1'));
    await waitFor(() => {
      expect(calcSpy).toHaveBeenLastCalledWith(
        expect.objectContaining({ heated_floor_area_m2: 2000 })
      );
    });
  });

  it('History tab: shows login prompt when unauthenticated and handles load/delete/reload/error states', async () => {
    vi.spyOn(calculatorsApiModule, 'calculateThermal').mockResolvedValue(MOCK_THERMAL_RESPONSE);

    const { unmount } = renderWithProviders(<ThermalModulePage initialTab="history" />);

    await waitFor(() => {
      expect(screen.getByTestId('history-unauth-thermal')).toBeInTheDocument();
    });
    expect(screen.getByRole('link', { name: /sign in/i })).toHaveAttribute('href', '/login');
    unmount();

    // Authenticated load failure -> refresh -> delete failure -> delete success
    setTokens('valid-access-token', 'valid-refresh-token');
    vi.spyOn(authApiModule.authApi, 'getMe').mockResolvedValue(MOCK_USER);
    vi.spyOn(calculatorsApiModule, 'getCalculationHistory')
      .mockRejectedValueOnce(new Error('History load failed'))
      .mockResolvedValueOnce({
        items: [
          {
            id: 'hist-1',
            module_type: 'thermal',
            calculator_name: 'rankine',
            inputs: { steam_pressure_mpa: 18, steam_temp_c: 560, steam_mass_flow_kg_s: 150 },
            outputs: { net_power_mw: 182.4, rankine_efficiency_pct: 40.2 },
            created_at: '2026-06-01T10:00:00Z',
          },
        ],
        total: 1,
        limit: 20,
        offset: 0,
      });
    const deleteSpy = vi
      .spyOn(calculatorsApiModule, 'deleteCalculationHistory')
      .mockRejectedValueOnce(new Error('Delete failed'))
      .mockResolvedValueOnce(undefined);

    renderWithProviders(<ThermalModulePage initialTab="history" />);

    await waitFor(() => {
      expect(screen.getByText(/History load failed/i)).toBeInTheDocument();
    });

    const user = userEvent.setup();
    await user.click(screen.getByRole('button', { name: /refresh/i }));
    await waitFor(() => {
      expect(screen.getByTestId('delete-history-hist-1')).toBeInTheDocument();
    });

    await user.click(screen.getByTestId('delete-history-hist-1'));
    await waitFor(() => {
      expect(deleteSpy).toHaveBeenCalledTimes(1);
    });

    await user.click(screen.getByTestId('delete-history-hist-1'));
    await waitFor(() => {
      expect(deleteSpy).toHaveBeenCalledTimes(2);
    });
  });
});
