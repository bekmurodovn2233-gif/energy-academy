import React from 'react';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { AppProviders } from '../App';
import { aiTutorApi, type TutorChatResponse, type TutorConversation } from '../api/aiTutor';
import { authApi, type User } from '../api/auth';
import { clearTokens, setTokens } from '../api/client';
import { labsApi, type LabSession } from '../api/labs';
import { LANG_STORAGE_KEY } from '../i18n/I18nContext';
import AiTutorPage from '../modules/ai_tutor';
import { MessageRenderer } from '../modules/ai_tutor/MessageRenderer';
import Lab3DPage from '../modules/lab3d';
import {
  computeSolarLab,
  computeSubstationLab,
  computeThermalLab,
  DEFAULT_SOLAR_PARAMS,
  DEFAULT_SUBSTATION_PARAMS,
  DEFAULT_THERMAL_PARAMS,
} from '../modules/lab3d/physics';

let shouldThrowCanvasError = false;

vi.mock('@react-three/fiber', () => ({
  Canvas: ({ children }: { children: React.ReactNode }) => {
    if (shouldThrowCanvasError) {
      throw new Error('WebGL context creation failed');
    }
    return <div data-testid="mock-r3f-canvas">{children}</div>;
  },
  useFrame: vi.fn(),
}));

vi.mock('@react-three/drei', () => ({
  OrbitControls: React.forwardRef((_props, _ref) => <div data-testid="mock-orbit-controls" />),
  Grid: () => <div data-testid="mock-drei-grid" />,
}));

const MOCK_USER: User = {
  id: '22222222-2222-2222-2222-222222222222',
  username: 'azizbek_karimov',
  email: 'student@energyacademy.uz',
  full_name: 'Azizbek Karimov',
  role: 'student',
  preferred_lang: 'en',
  created_at: '2026-01-15T10:00:00Z',
};

function renderWithProviders(ui: React.ReactElement) {
  return render(
    <AppProviders>
      <MemoryRouter>{ui}</MemoryRouter>
    </AppProviders>
  );
}

describe('Suite A: 3D Lab Pure-TS Physics Kernels', () => {
  it('computeThermalLab satisfies Rankine thermodynamics, First Law balance, and status thresholds', () => {
    const nominal = computeThermalLab(DEFAULT_THERMAL_PARAMS);
    expect(nominal.thermalEfficiencyPct).toBeGreaterThanOrEqual(25);
    expect(nominal.thermalEfficiencyPct).toBeLessThanOrEqual(48);
    expect(nominal.shaftPowerMw).toBeGreaterThan(0);
    expect(nominal.condenserLoadMw).toBeGreaterThan(0);
    expect(nominal.specificFuelGPerKwh).toBeGreaterThan(200);
    expect(nominal.thermalGlowIntensity).toBeGreaterThanOrEqual(0);
    expect(nominal.thermalGlowIntensity).toBeLessThanOrEqual(1);
    expect(nominal.status).toBe('normal');

    // First Law energy balance: Q_boiler = W_cycle + Q_cond (with mechGenEff = 0.965)
    expect(nominal.shaftPowerMw / 0.965 + nominal.condenserLoadMw).toBeCloseTo(
      nominal.boilerHeatRateMw,
      1
    );

    // Higher pressure and steam temperature strictly increase efficiency & power, lower b_e
    const low = computeThermalLab({
      boilerPressureMpa: 8,
      steamTempC: 440,
      fuelFlowKgS: 12,
      ambientTempC: 20,
    });
    const high = computeThermalLab({
      boilerPressureMpa: 18,
      steamTempC: 560,
      fuelFlowKgS: 12,
      ambientTempC: 20,
    });
    expect(high.thermalEfficiencyPct).toBeGreaterThan(low.thermalEfficiencyPct);
    expect(high.shaftPowerMw).toBeGreaterThan(low.shaftPowerMw);
    expect(high.specificFuelGPerKwh).toBeLessThan(low.specificFuelGPerKwh);

    // Higher ambient temperature degrades condenser vacuum & lowers efficiency
    const hotAmbient = computeThermalLab({ ...DEFAULT_THERMAL_PARAMS, ambientTempC: 42 });
    expect(hotAmbient.thermalEfficiencyPct).toBeLessThan(nominal.thermalEfficiencyPct);

    // Warning & critical operating thresholds
    const warn = computeThermalLab({ ...DEFAULT_THERMAL_PARAMS, steamTempC: 565 });
    expect(warn.status).toBe('warning');
    const crit = computeThermalLab({ ...DEFAULT_THERMAL_PARAMS, steamTempC: 590 });
    expect(crit.status).toBe('critical');
  });

  it('computeSolarLab satisfies solar geometry, tracker gain, NOCT derating, and inverter efficiency bounds', () => {
    const noon = computeSolarLab({ ...DEFAULT_SOLAR_PARAMS, sunHour: 12 });
    const morning = computeSolarLab({ ...DEFAULT_SOLAR_PARAMS, sunHour: 7 });
    expect(noon.sunElevationDeg).toBeCloseTo(72.0, 1);
    expect(noon.acPowerKw).toBeGreaterThan(morning.acPowerKw);
    expect(noon.acPowerKw).toBeLessThanOrEqual(noon.dcPowerKw);
    expect(noon.inverterEfficiencyPct).toBeGreaterThanOrEqual(90);
    expect(noon.inverterEfficiencyPct).toBeLessThanOrEqual(98);

    // Sun moves from east (-x) at 06:00 to west (+x) at 18:00
    const dawn = computeSolarLab({ ...DEFAULT_SOLAR_PARAMS, sunHour: 6 });
    const dusk = computeSolarLab({ ...DEFAULT_SOLAR_PARAMS, sunHour: 18 });
    expect(dawn.sunPosition[0]).toBeLessThan(0);
    expect(dusk.sunPosition[0]).toBeGreaterThan(0);

    // Auto-tracking at 09:00 reduces incidence angle and boosts AC power & daily yield
    const tracked = computeSolarLab({
      ...DEFAULT_SOLAR_PARAMS,
      sunHour: 9,
      panelTiltDeg: 10,
      trackingEnabled: true,
    });
    const fixed = computeSolarLab({
      ...DEFAULT_SOLAR_PARAMS,
      sunHour: 9,
      panelTiltDeg: 10,
      trackingEnabled: false,
    });
    expect(tracked.incidenceAngleDeg).toBeLessThan(fixed.incidenceAngleDeg);
    expect(tracked.effectiveIrradianceWm2).toBeGreaterThan(fixed.effectiveIrradianceWm2);
    expect(tracked.acPowerKw).toBeGreaterThan(fixed.acPowerKw);
    expect(tracked.dailyYieldKwh).toBeGreaterThan(fixed.dailyYieldKwh);

    // Higher ambient temp increases cellTempC and derates dcPowerKw
    const cool = computeSolarLab({ ...DEFAULT_SOLAR_PARAMS, ambientTempC: 10 });
    const hot = computeSolarLab({ ...DEFAULT_SOLAR_PARAMS, ambientTempC: 45 });
    expect(hot.cellTempC).toBeGreaterThan(cool.cellTempC);
    expect(hot.dcPowerKw).toBeLessThan(cool.dcPowerKw);
  });

  it('computeSubstationLab satisfies IEC 60076 transformer losses, thermal rise, OLTC taps, and de-energized breaker', () => {
    const nominal = computeSubstationLab(DEFAULT_SUBSTATION_PARAMS);
    // S^2 = P^2 + Q^2
    const sCheck = Math.hypot(nominal.activePowerMw, nominal.reactivePowerMvar);
    expect(sCheck).toBeCloseTo(nominal.apparentPowerMva, 1);

    // Quadratic copper losses: Pk * beta^2
    const beta = 0.75;
    expect(nominal.ironLossKw).toBe(36.0);
    expect(nominal.copperLossKw).toBeCloseTo(195.0 * beta * beta, 1);
    expect(nominal.totalLossKw).toBeCloseTo(nominal.ironLossKw + nominal.copperLossKw, 1);

    // ONAF cooling fans OFF strictly raises oil & hot-spot temperatures and stops fans
    const onan = computeSubstationLab({ ...DEFAULT_SUBSTATION_PARAMS, coolingFansEnabled: false });
    expect(onan.coolingFanRpm).toBe(0);
    expect(onan.oilTempC).toBeGreaterThan(nominal.oilTempC);
    expect(onan.hotSpotTempC).toBeGreaterThan(nominal.hotSpotTempC);

    // OLTC tap position increases secondary voltage monotonically
    const tapLow = computeSubstationLab({ ...DEFAULT_SUBSTATION_PARAMS, tapPosition: -4 });
    const tapHigh = computeSubstationLab({ ...DEFAULT_SUBSTATION_PARAMS, tapPosition: 4 });
    expect(tapHigh.secondaryVoltageKv).toBeGreaterThan(tapLow.secondaryVoltageKv);

    // Open 110 kV circuit breaker physically de-energizes transformer (secondaryVoltageKv === 0)
    const openBreaker = computeSubstationLab({ ...DEFAULT_SUBSTATION_PARAMS, breakerClosed: false });
    expect(openBreaker.apparentPowerMva).toBe(0);
    expect(openBreaker.activePowerMw).toBe(0);
    expect(openBreaker.totalLossKw).toBe(0);
    expect(openBreaker.secondaryVoltageKv).toBe(0);
    expect(openBreaker.coolingFanRpm).toBe(0);
    expect(openBreaker.status).toBe('normal');

    // Warning and overload thresholds
    expect(computeSubstationLab({ ...DEFAULT_SUBSTATION_PARAMS, loadFactorPct: 85 }).status).toBe(
      'warning'
    );
    expect(computeSubstationLab({ ...DEFAULT_SUBSTATION_PARAMS, loadFactorPct: 110 }).status).toBe(
      'overload'
    );
  });

  it('guards raw NaN inputs in clamp() across all three 3D physics kernels', () => {
    const thermal = computeThermalLab({
      boilerPressureMpa: Number.NaN,
      steamTempC: Number.NaN,
      fuelFlowKgS: Number.NaN,
      ambientTempC: Number.NaN,
    });
    expect(Number.isFinite(thermal.turbineRpm)).toBe(true);
    expect(Number.isFinite(thermal.shaftPowerMw)).toBe(true);
    expect(Number.isFinite(thermal.thermalEfficiencyPct)).toBe(true);
    expect(Number.isFinite(thermal.condenserLoadMw)).toBe(true);
    expect(Number.isFinite(thermal.specificFuelGPerKwh)).toBe(true);

    const solar = computeSolarLab({
      sunHour: Number.NaN,
      panelTiltDeg: Number.NaN,
      irradianceWm2: Number.NaN,
      ambientTempC: Number.NaN,
      trackingEnabled: false,
    });
    expect(Number.isFinite(solar.sunElevationDeg)).toBe(true);
    expect(Number.isFinite(solar.effectiveIrradianceWm2)).toBe(true);
    expect(Number.isFinite(solar.dcPowerKw)).toBe(true);
    expect(Number.isFinite(solar.acPowerKw)).toBe(true);
    expect(solar.sunPosition.every((coord) => Number.isFinite(coord))).toBe(true);

    const substation = computeSubstationLab({
      loadFactorPct: Number.NaN,
      ambientTempC: Number.NaN,
      tapPosition: Number.NaN,
      coolingFansEnabled: true,
      breakerClosed: true,
    });
    expect(Number.isFinite(substation.apparentPowerMva)).toBe(true);
    expect(Number.isFinite(substation.totalLossKw)).toBe(true);
    expect(Number.isFinite(substation.oilTempC)).toBe(true);
    expect(Number.isFinite(substation.secondaryVoltageKv)).toBe(true);
    expect(Number.isFinite(substation.coolingFanRpm)).toBe(true);
  });
});

describe('Suite B: Interactive 3D Laboratory UI, WebGL Fallback & Session CRUD', () => {
  beforeEach(() => {
    shouldThrowCanvasError = false;
    window.localStorage.clear();
    window.localStorage.setItem(LANG_STORAGE_KEY, 'en');
    clearTokens();
    vi.restoreAllMocks();
  });

  afterEach(() => {
    shouldThrowCanvasError = false;
    vi.restoreAllMocks();
  });

  it('switches labs, updates live KPIs on slider change, inspects components, and shows guest login prompt', async () => {
    const user = userEvent.setup();
    const listSpy = vi.spyOn(labsApi, 'listSessions');

    renderWithProviders(<Lab3DPage />);

    expect(screen.getByTestId('mock-r3f-canvas')).toBeInTheDocument();
    expect(screen.getByTestId('lab3d-guest-prompt')).toBeInTheDocument();
    expect(listSpy).not.toHaveBeenCalled();

    // Update fuel flow slider and verify shaft power updates
    const powerBefore = screen.getByTestId('kpi-thermal-power').textContent;
    const fuelSliderContainer = screen.getByTestId('slider-fuel-flow');
    const fuelRange = fuelSliderContainer.querySelector('input[type="range"]') as HTMLInputElement;
    fireEvent.change(fuelRange, { target: { value: '22' } });
    expect(screen.getByTestId('kpi-thermal-power').textContent).not.toBe(powerBefore);

    // Click Reset Params and Reset Camera buttons
    await user.click(screen.getByTestId('reset-params-btn'));
    await user.click(screen.getByRole('button', { name: /Reset Camera/i }));

    // Click Component Inspector pill and verify physics equation renders
    await user.click(screen.getByTestId('inspect-btn-boiler'));
    expect(screen.getByTestId('inspector-detail')).toHaveTextContent('Q_boiler = ṁ_fuel · LHV · η_b');

    // Switch to Solar Tracker lab and toggle auto-tracker
    await user.click(screen.getByRole('tab', { name: /Solar PV/i }));
    expect(screen.getByTestId('kpi-solar-ac')).toBeInTheDocument();
    await user.click(screen.getByRole('checkbox', { name: /Auto-Tracker/i }));
    await user.click(screen.getByTestId('reset-params-btn'));

    // Switch to 110/10 kV Substation lab, toggle cooling fans, and open circuit breaker
    await user.click(screen.getByRole('tab', { name: /110\/10 kV Substation/i }));
    expect(screen.getByTestId('kpi-substation-voltage')).toBeInTheDocument();
    await user.click(screen.getByRole('checkbox', { name: /Cooling Fans/i }));
    await user.click(screen.getByTestId('toggle-breaker-closed'));
    expect(screen.getByTestId('kpi-substation-voltage')).toHaveTextContent('0.00');
    await user.click(screen.getByTestId('reset-params-btn'));
  });

  it('catches WebGL initialization errors via WebGLErrorBoundary and renders 2D telemetry fallback', () => {
    shouldThrowCanvasError = true;
    const consoleErrorSpy = vi.spyOn(console, 'error').mockImplementation(() => {});

    renderWithProviders(<Lab3DPage />);

    expect(screen.getByTestId('webgl-fallback')).toBeInTheDocument();
    // 2D telemetry fallback inside boundary remains accessible
    expect(screen.getAllByTestId('kpi-thermal-power').length).toBeGreaterThanOrEqual(1);

    consoleErrorSpy.mockRestore();
  });

  it('allows authenticated users to list, save, load, and delete 3D lab sessions', async () => {
    const user = userEvent.setup();
    setTokens('valid-access', 'valid-refresh');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(MOCK_USER);

    const existingSession: LabSession = {
      id: 'sess-1',
      user_id: MOCK_USER.id,
      lab_type: 'thermal_turbine',
      title: '18 MPa High Load',
      notes: '18 MPa High Load',
      parameters: { boilerPressureMpa: 18, steamTempC: 560, fuelFlowKgS: 20, ambientTempC: 20 },
      metrics: { shaftPowerMw: 245.0 },
      telemetry: { shaftPowerMw: 245.0 },
      created_at: '2026-02-01T12:00:00Z',
    };

    const createdSession: LabSession = {
      id: 'sess-2',
      user_id: MOCK_USER.id,
      lab_type: 'thermal_turbine',
      title: 'Custom Rankine Snapshot',
      notes: 'Custom Rankine Snapshot',
      parameters: { ...DEFAULT_THERMAL_PARAMS },
      metrics: {},
      telemetry: {},
      created_at: '2026-02-02T12:00:00Z',
    };

    const listSpy = vi.spyOn(labsApi, 'listSessions').mockResolvedValue({
      items: [existingSession],
      total: 1,
      limit: 20,
      offset: 0,
    });
    const createSpy = vi.spyOn(labsApi, 'createSession').mockResolvedValue(createdSession);
    const deleteSpy = vi.spyOn(labsApi, 'deleteSession').mockResolvedValue();

    renderWithProviders(<Lab3DPage />);

    await waitFor(() => {
      expect(listSpy).toHaveBeenCalledWith({ lab_type: 'thermal_turbine', limit: 20 });
      expect(screen.getByText('18 MPa High Load')).toBeInTheDocument();
    });

    // Save new session
    await user.type(screen.getByTestId('session-title-input'), 'Custom Rankine Snapshot');
    await user.click(screen.getByTestId('save-session-btn'));

    await waitFor(() => {
      expect(createSpy).toHaveBeenCalledTimes(1);
      expect(screen.getByText('Custom Rankine Snapshot')).toBeInTheDocument();
    });

    // Load saved session
    await user.click(screen.getByTestId('load-session-sess-1'));
    expect(screen.getByTestId('kpi-thermal-power')).toBeInTheDocument();

    // Delete session
    await user.click(screen.getByTestId('delete-session-sess-1'));
    await waitFor(() => {
      expect(deleteSpy).toHaveBeenCalledWith('sess-1');
      expect(screen.queryByText('18 MPa High Load')).not.toBeInTheDocument();
    });
  });

  it('restores defaults on Reset Defaults, loads solar/substation sessions, and handles createSession failure', async () => {
    const user = userEvent.setup();
    setTokens('valid-access', 'valid-refresh');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(MOCK_USER);

    const solarSession: LabSession = {
      id: 'sess-solar',
      user_id: MOCK_USER.id,
      lab_type: 'solar_tracker',
      title: 'Samarkand Noon Fixed',
      notes: 'Samarkand Noon Fixed',
      parameters: {
        sunHour: 9,
        panelTiltDeg: 25,
        irradianceWm2: 750,
        ambientTempC: 30,
        trackingEnabled: false,
      },
      metrics: {},
      telemetry: {},
      created_at: '2026-02-03T12:00:00Z',
    };
    const subSession: LabSession = {
      id: 'sess-sub',
      user_id: MOCK_USER.id,
      lab_type: 'substation_110kv',
      title: 'Peak Overload Case',
      notes: 'Peak Overload Case',
      parameters: {
        loadFactorPct: 115,
        ambientTempC: 38,
        tapPosition: 2,
        coolingFansEnabled: false,
        breakerClosed: true,
      },
      metrics: {},
      telemetry: {},
      created_at: '2026-02-04T12:00:00Z',
    };

    vi.spyOn(labsApi, 'listSessions').mockImplementation(async (params) => {
      if (params?.lab_type === 'solar_tracker') {
        return { items: [solarSession], total: 1, limit: 20, offset: 0 };
      }
      if (params?.lab_type === 'substation_110kv') {
        return { items: [subSession], total: 1, limit: 20, offset: 0 };
      }
      return { items: [], total: 0, limit: 20, offset: 0 };
    });
    vi.spyOn(labsApi, 'createSession').mockRejectedValue(new Error('Failed to save lab session'));

    renderWithProviders(<Lab3DPage />);

    // Adjust boiler pressure & steam temp into critical range, then verify Reset Defaults restores initial KPI
    const initialPower = screen.getByTestId('kpi-thermal-power').textContent;
    const pressureRange = screen
      .getByTestId('slider-boiler-pressure')
      .querySelector('input[type="range"]') as HTMLInputElement;
    const steamRange = screen
      .getByTestId('slider-steam-temp')
      .querySelector('input[type="range"]') as HTMLInputElement;
    fireEvent.change(pressureRange, { target: { value: '23' } });
    fireEvent.change(steamRange, { target: { value: '595' } });
    expect(screen.getByTestId('kpi-thermal-power').textContent).not.toBe(initialPower);

    await user.click(screen.getByTestId('reset-params-btn'));
    expect(screen.getByTestId('kpi-thermal-power').textContent).toBe(initialPower);

    // Attempt saving a session when createSession rejects -> error banner appears and can be dismissed
    await waitFor(() => {
      expect(screen.getByTestId('save-session-btn')).not.toBeDisabled();
    });
    await user.type(screen.getByTestId('session-title-input'), 'Failing Snapshot');
    await user.click(screen.getByTestId('save-session-btn'));
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Failed to save lab session');
    });

    // Switch to Solar PV tab and load a saved solar session
    await user.click(screen.getByRole('tab', { name: /Solar PV/i }));
    await waitFor(() => {
      expect(screen.getByTestId('load-session-sess-solar')).toBeInTheDocument();
    });
    const solarBefore = screen.getByTestId('kpi-solar-ac').textContent;
    await user.click(screen.getByTestId('load-session-sess-solar'));
    expect(screen.getByTestId('kpi-solar-ac').textContent).not.toBe(solarBefore);

    // Switch to Substation tab and load a saved overload session
    await user.click(screen.getByRole('tab', { name: /110\/10 kV Substation/i }));
    await waitFor(() => {
      expect(screen.getByTestId('load-session-sess-sub')).toBeInTheDocument();
    });
    const subBefore = screen.getByTestId('kpi-substation-mva').textContent;
    await user.click(screen.getByTestId('load-session-sess-sub'));
    expect(screen.getByTestId('kpi-substation-mva').textContent).not.toBe(subBefore);
  });
});

describe('Suite C: Classic AI Engineering Tutor UI, Conversations & Chat', () => {
  beforeEach(() => {
    window.localStorage.clear();
    window.localStorage.setItem(LANG_STORAGE_KEY, 'en');
    clearTokens();
    vi.restoreAllMocks();
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('MessageRenderer safely renders headings, numbered steps, bullets, bold, and formula code spans', () => {
    const md = [
      '### Rankine Steam Cycle',
      '**Given:** `P₁ = 13.0 MPa`',
      '1. **Efficiency:** `η_th = 39.2%`',
      '- Condenser vacuum improves output',
    ].join('\n');

    render(<MessageRenderer content={md} />);
    expect(screen.getByText('Rankine Steam Cycle')).toBeInTheDocument();
    expect(screen.getByText('P₁ = 13.0 MPa')).toBeInTheDocument();
    expect(screen.getByText('η_th = 39.2%')).toBeInTheDocument();
    expect(screen.getByText(/Condenser vacuum improves output/)).toBeInTheDocument();
  });

  it('displays guest auth banner without calling listConversations when unauthenticated', () => {
    const listSpy = vi.spyOn(aiTutorApi, 'listConversations');

    renderWithProviders(<AiTutorPage />);

    expect(screen.getByTestId('ai-tutor-auth-banner')).toBeInTheDocument();
    expect(screen.getByTestId('tutor-send-btn')).toBeDisabled();
    expect(listSpy).not.toHaveBeenCalled();
  });

  it('supports conversation list, switch, create, delete, chat formulas, engine badge, and follow-ups', async () => {
    const user = userEvent.setup();
    setTokens('valid-access', 'valid-refresh');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(MOCK_USER);

    const conv1: TutorConversation = {
      id: 'conv-1',
      user_id: MOCK_USER.id,
      topic_module: 'thermal',
      title: 'Rankine Efficiency Study',
      created_at: '2026-02-01T10:00:00Z',
      updated_at: '2026-02-01T10:05:00Z',
    };
    const conv2: TutorConversation = {
      id: 'conv-2',
      user_id: MOCK_USER.id,
      topic_module: 'electrical',
      title: 'Electrical Power Engineering Session',
      created_at: '2026-02-02T10:00:00Z',
      updated_at: '2026-02-02T10:05:00Z',
    };

    vi.spyOn(aiTutorApi, 'listConversations').mockResolvedValue({
      items: [conv1],
      total: 1,
      limit: 50,
      offset: 0,
    });
    vi.spyOn(aiTutorApi, 'getConversation').mockResolvedValue({
      ...conv1,
      messages: [
        {
          id: 'm-1',
          conversation_id: 'conv-1',
          role: 'user',
          content: 'P=13 MPa, T=540 °C',
          engine_mode: null,
          created_at: '2026-02-01T10:01:00Z',
        },
        {
          id: 'm-2',
          conversation_id: 'conv-1',
          role: 'assistant',
          content: '### Rankine Cycle\n1. **Output:** `P_net = 135.4 MW`',
          engine_mode: 'deterministic',
          created_at: '2026-02-01T10:01:02Z',
        },
      ],
    });
    const createSpy = vi.spyOn(aiTutorApi, 'createConversation').mockResolvedValue(conv2);
    const deleteSpy = vi.spyOn(aiTutorApi, 'deleteConversation').mockResolvedValue();

    const chatReply: TutorChatResponse = {
      conversation_id: 'conv-2',
      reply: '### 3-Phase Calculation\n1. **Line Current:** `I = 169.80 A`',
      user_message: {
        id: 'm-3',
        conversation_id: 'conv-2',
        role: 'user',
        content: 'P=100 kW, U=0.4 kV, cos=0.85',
        engine_mode: null,
        created_at: '2026-02-02T10:06:00Z',
      },
      assistant_message: {
        id: 'm-4',
        conversation_id: 'conv-2',
        role: 'assistant',
        content: '### 3-Phase Calculation\n1. **Line Current:** `I = 169.80 A`',
        engine_mode: 'gemini',
        created_at: '2026-02-02T10:06:02Z',
      },
      engine_mode: 'gemini',
      formulas_used: ['I = P / (√3 · U_kV · cos φ) [A]'],
      suggested_followups: ['How to size a capacitor bank for cos=0.95?'],
    };
    const followupReply: TutorChatResponse = {
      conversation_id: 'conv-2',
      reply: '### Capacitor Bank Sizing\n1. **Q_c:** `Q_c = 29.1 kVAr`',
      user_message: {
        id: 'm-5',
        conversation_id: 'conv-2',
        role: 'user',
        content: 'How to size a capacitor bank for cos=0.95?',
        engine_mode: null,
        created_at: '2026-02-02T10:07:00Z',
      },
      assistant_message: {
        id: 'm-6',
        conversation_id: 'conv-2',
        role: 'assistant',
        content: '### Capacitor Bank Sizing\n1. **Q_c:** `Q_c = 29.1 kVAr`',
        engine_mode: 'deterministic',
        created_at: '2026-02-02T10:07:02Z',
      },
      engine_mode: 'deterministic',
      formulas_used: ['Q_c = P · (tan φ₁ - tan φ₂) [kVAr]'],
      suggested_followups: [],
    };
    const sendSpy = vi
      .spyOn(aiTutorApi, 'sendMessage')
      .mockResolvedValueOnce(chatReply)
      .mockResolvedValueOnce(followupReply);

    renderWithProviders(<AiTutorPage />);

    // Conversation list loads and switching loads historical messages
    await waitFor(() => {
      expect(screen.getByText('Rankine Efficiency Study')).toBeInTheDocument();
    });
    await user.click(screen.getByTestId('conversation-item-conv-1'));
    await waitFor(() => {
      expect(screen.getByText('P_net = 135.4 MW')).toBeInTheDocument();
    });

    // Select electrical topic and create new conversation
    await user.click(screen.getByTestId('topic-btn-electrical'));
    await user.click(screen.getByTestId('new-conversation-btn'));
    await waitFor(() => {
      expect(createSpy).toHaveBeenCalledWith({ topic_module: 'electrical' });
      expect(screen.getByText('Electrical Power Engineering Session')).toBeInTheDocument();
    });

    // Send engineering prompt
    await user.type(screen.getByTestId('tutor-message-input'), 'P=100 kW, U=0.4 kV, cos=0.85');
    await user.click(screen.getByTestId('tutor-send-btn'));

    await waitFor(() => {
      expect(sendSpy).toHaveBeenCalledWith({
        conversation_id: 'conv-2',
        message: 'P=100 kW, U=0.4 kV, cos=0.85',
        lang: 'en',
        topic_module: 'electrical',
      });
      expect(screen.getByText('I = 169.80 A')).toBeInTheDocument();
      expect(screen.getByTestId('formulas-used-panel')).toHaveTextContent(
        'I = P / (√3 · U_kV · cos φ) [A]'
      );
      expect(screen.getByTestId('engine-mode-badge')).toHaveTextContent('Gemini AI');
    });

    // Clicking suggested follow-up triggers another sendMessage call
    await user.click(screen.getByText('How to size a capacitor bank for cos=0.95?'));
    await waitFor(() => {
      expect(sendSpy).toHaveBeenCalledTimes(2);
    });

    // Delete conversation
    await user.click(screen.getByTestId('delete-conversation-conv-1'));
    await waitFor(() => {
      expect(deleteSpy).toHaveBeenCalledWith('conv-1');
      expect(screen.queryByText('Rankine Efficiency Study')).not.toBeInTheDocument();
    });
  });

  it('shows error alert cleanly when sendMessage fails', async () => {
    const user = userEvent.setup();
    setTokens('valid-access', 'valid-refresh');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(MOCK_USER);
    vi.spyOn(aiTutorApi, 'listConversations').mockResolvedValue({
      items: [],
      total: 0,
      limit: 50,
      offset: 0,
    });
    vi.spyOn(aiTutorApi, 'sendMessage').mockRejectedValue(new Error('Tutor backend unavailable'));

    renderWithProviders(<AiTutorPage />);

    await waitFor(() => {
      expect(screen.getByTestId('tutor-message-input')).not.toBeDisabled();
    });

    await user.type(screen.getByTestId('tutor-message-input'), 'Test error handling');
    await user.click(screen.getByTestId('tutor-send-btn'));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Tutor backend unavailable');
    });
  });
});
