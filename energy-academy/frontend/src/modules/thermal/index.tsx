import React, { useCallback, useEffect, useState } from 'react';
import {
  Activity,
  BookOpen,
  Calculator,
  Flame,
  Fuel,
  Gauge,
  History,
  RotateCcw,
  Thermometer,
  Zap,
} from 'lucide-react';
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ComposedChart,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import {
  calculateThermal,
  type ThermalCalcRequest,
  type ThermalCalcResponse,
} from '../../api/calculators';
import { extractApiError } from '../../api/client';
import { AlertBanner } from '../../components/ui/AlertBanner';
import { EngineeringChartCard } from '../../components/ui/EngineeringChartCard';
import { EngineeringSlider } from '../../components/ui/EngineeringSlider';
import { KpiCard } from '../../components/ui/KpiCard';
import { ModuleTabs, type ModuleTabItem } from '../../components/ui/ModuleTabs';
import { useToast } from '../../components/ui/ToastProvider';
import { useAuth } from '../../context/AuthContext';
import { useI18n } from '../../i18n/I18nContext';
import type { Language } from '../../i18n/types';
import { ModuleCourseTab } from './shared/ModuleCourseTab';
import { ModuleHistoryTab } from './shared/ModuleHistoryTab';
import { SHARED_I18N } from './shared/sharedI18n';

type ThermalTab = 'courses' | 'calculator' | 'history';

const DEFAULT_THERMAL_INPUTS: ThermalCalcRequest = {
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
  save_to_history: true,
};

const BALANCE_COLORS = ['#f97316', '#38bdf8', '#f59e0b', '#a855f7'];

function approxSaturationTempC(pressureMpa: number): number {
  if (pressureMpa >= 22.064) {
    return 373.95 + 2.5 * (pressureMpa - 22.064);
  }
  const pressureKpa = pressureMpa * 1000.0;
  const tSat = 3816.44 / (18.3036 - Math.log(pressureKpa * 7.50062)) - 227.02;
  return Math.min(tSat, 373.95);
}

const THERMAL_I18N: Record<
  Language,
  {
    steamFlow: string;
    steamPressure: string;
    steamTemp: string;
    condenserPressure: string;
    turbineEff: string;
    boilerEff: string;
    mechEff: string;
    genEff: string;
    pumpEff: string;
    fuelLhv: string;
    netPower: string;
    turbinePower: string;
    rankineEff: string;
    netPlantEff: string;
    sfc: string;
    condenserLoad: string;
    stateTableTitle: string;
    pressureChartTitle: string;
    pressureChartSub: string;
    tempChartTitle: string;
    tempChartSub: string;
    balanceChartTitle: string;
    balanceChartSub: string;
    advancedParams: string;
    fuelFlow: string;
    boilerInput: string;
    condenserTemp: string;
    superheatWarn: string;
  }
> = {
  uz: {
    steamFlow: 'Bug‘ sarfi (ṁ)',
    steamPressure: 'Bug‘ bosimi (P₁)',
    steamTemp: 'Bug‘ harorati (T₁)',
    condenserPressure: 'Kondensator bosimi (P_c)',
    turbineEff: 'Turbina ichki FIK (η_oi)',
    boilerEff: 'Qozon FIK (η_b)',
    mechEff: 'Mexanik FIK (η_m)',
    genEff: 'Generator FIK (η_g)',
    pumpEff: 'Nasos FIK (η_p)',
    fuelLhv: 'Yoqilg‘i issiqlik qiymati (LHV)',
    netPower: 'Sof elektr quvvat (P_net)',
    turbinePower: 'Turbina quvvati (P_t)',
    rankineEff: 'Rankin sikli FIK (η_th)',
    netPlantEff: 'Stansiya sof FIK (η_net)',
    sfc: 'Solishtirma yoqilg‘i sarfi (b_e)',
    condenserLoad: 'Kondensator issiqlik yuklamasi',
    stateTableTitle: 'Rankin sikli termodinamik nuqtalari',
    pressureChartTitle: 'Bug‘ bosimi bo‘yicha sezgirlik egri chizig‘i',
    pressureChartSub: 'P₁ (MPa) o‘zgarishining η_th (%) va P_net (MW) ga ta’siri',
    tempChartTitle: 'Bug‘ harorati bo‘yicha sezgirlik egri chizig‘i',
    tempChartSub: 'T₁ (°C) o‘zgarishining FIK va solishtirma yoqilg‘i sarfiga ta’siri',
    balanceChartTitle: 'Issiqlik elektr stansiyasi energetik balansi',
    balanceChartSub: 'Yoqilg‘i issiqlik quvvatining taqsimlanishi (MW / %)',
    advancedParams: 'Qo‘shimcha FIK va yoqilg‘i parametrlari',
    fuelFlow: 'Yoqilg‘i sarfi',
    boilerInput: 'Qozon issiqlik quvvati',
    condenserTemp: 'Kondensatsiya harorati',
    superheatWarn: 'Diqqat: bug‘ harorati to‘yinish haroratidan kamida 15°C yuqori bo‘lishi kerak.',
  },
  ru: {
    steamFlow: 'Расход пара (ṁ)',
    steamPressure: 'Давление пара (P₁)',
    steamTemp: 'Температура пара (T₁)',
    condenserPressure: 'Давление в конденсаторе (P_c)',
    turbineEff: 'Внутренний КПД турбины (η_oi)',
    boilerEff: 'КПД котла (η_b)',
    mechEff: 'Механический КПД (η_m)',
    genEff: 'КПД генератора (η_g)',
    pumpEff: 'КПД насоса (η_p)',
    fuelLhv: 'Низшая теплота сгорания (LHV)',
    netPower: 'Полезная мощность (P_net)',
    turbinePower: 'Мощность турбины (P_t)',
    rankineEff: 'КПД цикла Ренкина (η_th)',
    netPlantEff: 'КПД станции нетто (η_net)',
    sfc: 'Удельный расход топлива (b_e)',
    condenserLoad: 'Тепловая нагрузка конденсатора',
    stateTableTitle: 'Термодинамические точки цикла Ренкина',
    pressureChartTitle: 'Чувствительность к давлению пара',
    pressureChartSub: 'Влияние P₁ (МПа) на КПД (%) и мощность нетто (МВт)',
    tempChartTitle: 'Чувствительность к температуре пара',
    tempChartSub: 'Влияние T₁ (°C) на КПД цикла и удельный расход топлива',
    balanceChartTitle: 'Энергетический баланс ТЭС',
    balanceChartSub: 'Распределение тепловой мощности топлива (МВт / %)',
    advancedParams: 'Дополнительные КПД и параметры топлива',
    fuelFlow: 'Расход топлива',
    boilerInput: 'Тепловая мощность котла',
    condenserTemp: 'Температура конденсации',
    superheatWarn: 'Внимание: температура пара должна превышать температуру насыщения минимум на 15°C.',
  },
  en: {
    steamFlow: 'Steam Mass Flow (ṁ)',
    steamPressure: 'Steam Pressure (P₁)',
    steamTemp: 'Steam Temperature (T₁)',
    condenserPressure: 'Condenser Pressure (P_c)',
    turbineEff: 'Turbine Isentropic Eff. (η_oi)',
    boilerEff: 'Boiler Efficiency (η_b)',
    mechEff: 'Mechanical Efficiency (η_m)',
    genEff: 'Generator Efficiency (η_g)',
    pumpEff: 'Pump Efficiency (η_p)',
    fuelLhv: 'Fuel Lower Heating Value (LHV)',
    netPower: 'Net Electrical Output (P_net)',
    turbinePower: 'Turbine Power (P_t)',
    rankineEff: 'Rankine Efficiency (η_th)',
    netPlantEff: 'Net Plant Efficiency (η_net)',
    sfc: 'Specific Fuel Consumption (b_e)',
    condenserLoad: 'Condenser Heat Rejection',
    stateTableTitle: 'Rankine Cycle Thermodynamic States',
    pressureChartTitle: 'Steam Pressure Sensitivity Curve',
    pressureChartSub: 'Impact of P₁ (MPa) on efficiency (%) and net power (MW)',
    tempChartTitle: 'Steam Temperature Sensitivity Curve',
    tempChartSub: 'Impact of T₁ (°C) on cycle efficiency and specific fuel consumption',
    balanceChartTitle: 'Thermal Power Plant Energy Balance',
    balanceChartSub: 'Distribution of fuel thermal input (MW / %)',
    advancedParams: 'Secondary Efficiencies & Fuel Parameters',
    fuelFlow: 'Fuel Mass Flow',
    boilerInput: 'Boiler Heat Input',
    condenserTemp: 'Condensation Temp',
    superheatWarn: 'Note: Steam temperature must exceed saturation temperature by at least 15°C.',
  },
};

export interface ThermalModulePageProps {
  initialTab?: ThermalTab;
}

const ThermalModulePage: React.FC<ThermalModulePageProps> = ({ initialTab = 'calculator' }) => {
  const { lang, t } = useI18n();
  const { isAuthenticated } = useAuth();
  const toast = useToast();
  const info = t.modules.thermal;
  const l = THERMAL_I18N[lang];
  const s = SHARED_I18N[lang];

  const [activeTab, setActiveTab] = useState<ThermalTab>(initialTab);
  const [inputs, setInputs] = useState<ThermalCalcRequest>(DEFAULT_THERMAL_INPUTS);
  const [saveToHistory, setSaveToHistory] = useState(true);
  const [calculating, setCalculating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<ThermalCalcResponse | null>(null);
  const [historyRefresh, setHistoryRefresh] = useState(0);

  const runCalculation = useCallback(
    async (payload: ThermalCalcRequest, persist: boolean, notify: boolean) => {
      setCalculating(true);
      setError(null);
      try {
        const res = await calculateThermal({
          ...payload,
          save_to_history: isAuthenticated && persist,
        });
        setResult(res);
        if (res.calculation_id) {
          setHistoryRefresh((n) => n + 1);
        }
        if (notify) {
          toast.success(res.calculation_id ? s.savedSuccessToast : s.calcSuccessToast);
        }
      } catch (err) {
        const msg = extractApiError(err, t.errors.generic);
        setError(msg);
        if (notify) toast.error(msg);
      } finally {
        setCalculating(false);
      }
    },
    [isAuthenticated, s.calcSuccessToast, s.savedSuccessToast, t.errors.generic, toast]
  );

  useEffect(() => {
    void runCalculation(DEFAULT_THERMAL_INPUTS, false, false);
    // Run initial calculation once on mount
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const updateField = <K extends keyof ThermalCalcRequest>(
    key: K,
    value: ThermalCalcRequest[K]
  ) => {
    setInputs((prev) => ({ ...prev, [key]: value }));
  };

  const handleReset = () => {
    setInputs(DEFAULT_THERMAL_INPUTS);
    void runCalculation(DEFAULT_THERMAL_INPUTS, false, false);
  };

  const handleReloadFromHistory = (rawInputs: Record<string, unknown>) => {
    const merged: ThermalCalcRequest = {
      ...DEFAULT_THERMAL_INPUTS,
      ...(rawInputs as Partial<ThermalCalcRequest>),
    };
    setInputs(merged);
    setActiveTab('calculator');
    void runCalculation(merged, false, false);
  };

  const tabs: ModuleTabItem<ThermalTab>[] = [
    { id: 'courses', label: t.calc.tabCourses, icon: <BookOpen className="h-4 w-4" /> },
    { id: 'calculator', label: t.calc.tabCalculator, icon: <Calculator className="h-4 w-4" /> },
    { id: 'history', label: t.calc.tabHistory, icon: <History className="h-4 w-4" /> },
  ];

  const out = result?.outputs;
  const pressureData = result?.charts?.pressure_sensitivity ?? [];
  const tempData = result?.charts?.temperature_sensitivity ?? [];
  const balanceData = result?.charts?.energy_balance ?? [];

  return (
    <div className="space-y-6" data-testid="thermal-module-page">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-orange-500/15 text-orange-500">
            <Flame className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{info.title}</h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">{info.description}</p>
          </div>
        </div>
        <ModuleTabs tabs={tabs} activeTab={activeTab} onChange={setActiveTab} />
      </div>

      {/* Tab 1: Courses & Quizzes */}
      {activeTab === 'courses' && <ModuleCourseTab moduleType="thermal" accentColor="orange" />}

      {/* Tab 2: Interactive Calculator & Recharts Visualizations */}
      {activeTab === 'calculator' && (
        <div className="space-y-6">
          {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}
          {inputs.steam_temp_c <= approxSaturationTempC(inputs.steam_pressure_mpa) + 15 && (
            <AlertBanner variant="warning" message={l.superheatWarn} />
          )}

          <div className="grid grid-cols-1 gap-6 xl:grid-cols-12">
            {/* Input Control Panel */}
            <section className="space-y-5 rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm xl:col-span-4 dark:border-slate-800 dark:bg-slate-900/90">
              <div className="flex items-center justify-between">
                <h2 className="text-base font-bold text-slate-900 dark:text-white">
                  {t.calc.inputsTitle}
                </h2>
                <button
                  type="button"
                  onClick={handleReset}
                  className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-xs font-medium text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-white"
                >
                  <RotateCcw className="h-3.5 w-3.5" />
                  {t.calc.resetDefaults}
                </button>
              </div>

              <div className="space-y-4">
                <EngineeringSlider
                  label={l.steamFlow}
                  value={inputs.steam_mass_flow_kg_s}
                  min={1}
                  max={1000}
                  step={5}
                  unit="kg/s"
                  onChange={(v) => updateField('steam_mass_flow_kg_s', v)}
                  testId="slider-steam-flow"
                />
                <EngineeringSlider
                  label={l.steamPressure}
                  value={inputs.steam_pressure_mpa}
                  min={0.5}
                  max={30}
                  step={0.5}
                  unit="MPa"
                  onChange={(v) => updateField('steam_pressure_mpa', v)}
                  testId="slider-steam-pressure"
                />
                <EngineeringSlider
                  label={l.steamTemp}
                  value={inputs.steam_temp_c}
                  min={220}
                  max={650}
                  step={5}
                  unit="°C"
                  onChange={(v) => updateField('steam_temp_c', v)}
                  testId="slider-steam-temp"
                />
                <EngineeringSlider
                  label={l.condenserPressure}
                  value={inputs.condenser_pressure_kpa}
                  min={2}
                  max={100}
                  step={1}
                  unit="kPa"
                  onChange={(v) => updateField('condenser_pressure_kpa', v)}
                />
                <EngineeringSlider
                  label={l.turbineEff}
                  value={inputs.turbine_isentropic_eff}
                  min={0.5}
                  max={0.95}
                  step={0.01}
                  onChange={(v) => updateField('turbine_isentropic_eff', v)}
                />
                <EngineeringSlider
                  label={l.boilerEff}
                  value={inputs.boiler_eff}
                  min={0.6}
                  max={0.96}
                  step={0.01}
                  onChange={(v) => updateField('boiler_eff', v)}
                />

                <details className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                  <summary className="cursor-pointer text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400">
                    {l.advancedParams}
                  </summary>
                  <div className="mt-3 space-y-3">
                    <EngineeringSlider
                      label={l.mechEff}
                      value={inputs.mechanical_eff}
                      min={0.8}
                      max={0.995}
                      step={0.005}
                      onChange={(v) => updateField('mechanical_eff', v)}
                    />
                    <EngineeringSlider
                      label={l.genEff}
                      value={inputs.generator_eff}
                      min={0.85}
                      max={0.995}
                      step={0.005}
                      onChange={(v) => updateField('generator_eff', v)}
                    />
                    <EngineeringSlider
                      label={l.pumpEff}
                      value={inputs.pump_eff}
                      min={0.5}
                      max={0.92}
                      step={0.01}
                      onChange={(v) => updateField('pump_eff', v)}
                    />
                    <EngineeringSlider
                      label={l.fuelLhv}
                      value={inputs.fuel_lhv_mj_kg}
                      min={10}
                      max={55}
                      step={0.5}
                      unit="MJ/kg"
                      onChange={(v) => updateField('fuel_lhv_mj_kg', v)}
                    />
                  </div>
                </details>
              </div>

              {isAuthenticated && (
                <label className="flex items-center gap-2 text-xs text-slate-600 dark:text-slate-400">
                  <input
                    type="checkbox"
                    checked={saveToHistory}
                    onChange={(e) => setSaveToHistory(e.target.checked)}
                    className="h-4 w-4 rounded accent-amber-500"
                  />
                  {t.calc.saveToHistory}
                </label>
              )}

              <button
                type="button"
                data-testid="thermal-calculate-btn"
                disabled={calculating}
                onClick={() => void runCalculation(inputs, saveToHistory, true)}
                className="flex w-full items-center justify-center gap-2 rounded-lg bg-orange-500 px-4 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-orange-400 disabled:opacity-50"
              >
                <Calculator className="h-4 w-4" />
                {calculating ? t.calc.calculating : t.calc.calculate}
              </button>
            </section>

            {/* Telemetry KPIs & Thermodynamic States */}
            <div className="space-y-6 xl:col-span-8">
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
                <KpiCard
                  label={l.netPower}
                  value={out ? out.net_power_mw.toFixed(2) : '—'}
                  unit="MW"
                  accent="orange"
                  icon={<Zap className="h-5 w-5" />}
                  subtitle={out ? `${l.turbinePower}: ${out.turbine_power_mw.toFixed(2)} MW` : undefined}
                  testId="kpi-thermal-net-power"
                />
                <KpiCard
                  label={l.rankineEff}
                  value={out ? out.rankine_efficiency_pct.toFixed(2) : '—'}
                  unit="%"
                  accent="amber"
                  icon={<Gauge className="h-5 w-5" />}
                  subtitle={
                    out?.carnot_efficiency_pct != null
                      ? `Carnot: ${out.carnot_efficiency_pct.toFixed(1)}%`
                      : undefined
                  }
                  badge={
                    out
                      ? out.rankine_efficiency_pct >= 38
                        ? t.calc.normal
                        : t.calc.warning
                      : undefined
                  }
                  badgeVariant={out && out.rankine_efficiency_pct >= 38 ? 'normal' : 'warning'}
                  testId="kpi-thermal-rankine-eff"
                />
                <KpiCard
                  label={l.netPlantEff}
                  value={out ? out.net_plant_efficiency_pct.toFixed(2) : '—'}
                  unit="%"
                  accent="emerald"
                  icon={<Activity className="h-5 w-5" />}
                  testId="kpi-thermal-net-eff"
                />
                <KpiCard
                  label={l.sfc}
                  value={out ? out.specific_fuel_consumption_g_kwh.toFixed(1) : '—'}
                  unit="g/kWh"
                  accent="sky"
                  icon={<Fuel className="h-5 w-5" />}
                  subtitle={out ? `${l.fuelFlow}: ${out.fuel_mass_flow_kg_s.toFixed(2)} kg/s` : undefined}
                  testId="kpi-thermal-sfc"
                />
                <KpiCard
                  label={l.condenserLoad}
                  value={out ? out.condenser_heat_load_mw.toFixed(2) : '—'}
                  unit="MWth"
                  accent="cyan"
                  icon={<Thermometer className="h-5 w-5" />}
                  subtitle={out ? `${l.condenserTemp}: ${out.condenser_temp_c.toFixed(1)} °C` : undefined}
                />
                <KpiCard
                  label={l.boilerInput}
                  value={out ? out.boiler_heat_input_mw.toFixed(2) : '—'}
                  unit="MWth"
                  accent="rose"
                  icon={<Flame className="h-5 w-5" />}
                  subtitle={out ? `Q_fuel: ${out.fuel_thermal_power_mw.toFixed(2)} MW` : undefined}
                />
              </div>

              {/* Thermodynamic State Points Strip */}
              {out && (
                <div className="rounded-xl border border-slate-200 bg-white/95 p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
                  <h3 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                    {l.stateTableTitle}
                  </h3>
                  <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
                    {[
                      { label: 'h₁ (Turbine Inlet)', value: `${out.h1_kj_kg.toFixed(1)} kJ/kg` },
                      { label: 'h₂ (Exhaust)', value: `${out.h2_kj_kg.toFixed(1)} kJ/kg` },
                      { label: 'h₃ (Condensate)', value: `${out.h3_kj_kg.toFixed(1)} kJ/kg` },
                      { label: 'h₄ (Feedwater)', value: `${out.h4_kj_kg.toFixed(1)} kJ/kg` },
                    ].map((pt) => (
                      <div
                        key={pt.label}
                        className="rounded-lg border border-slate-100 bg-slate-50 px-3 py-2 dark:border-slate-800 dark:bg-slate-950/70"
                      >
                        <div className="text-[11px] text-slate-500 dark:text-slate-400">
                          {pt.label}
                        </div>
                        <div className="mt-0.5 font-mono text-sm font-bold text-slate-900 tabular-nums dark:text-white">
                          {pt.value}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Charts Grid */}
              <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
                <EngineeringChartCard
                  title={l.pressureChartTitle}
                  subtitle={l.pressureChartSub}
                  heightClass="h-72"
                >
                  <ResponsiveContainer width="100%" height="100%">
                    <ComposedChart data={pressureData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="pressure_mpa" unit=" MPa" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="eff" unit="%" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="pwr" orientation="right" unit=" MW" tick={{ fontSize: 11 }} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#0f172a',
                          borderColor: '#334155',
                          color: '#f8fafc',
                          borderRadius: '0.5rem',
                          fontSize: '12px',
                        }}
                      />
                      <Legend wrapperStyle={{ fontSize: '12px' }} />
                      <Line
                        yAxisId="eff"
                        type="monotone"
                        dataKey="rankine_efficiency_pct"
                        name="η_th (%)"
                        stroke="#f97316"
                        strokeWidth={2.5}
                        dot={{ r: 3 }}
                      />
                      <Line
                        yAxisId="eff"
                        type="monotone"
                        dataKey="net_plant_efficiency_pct"
                        name="η_net (%)"
                        stroke="#10b981"
                        strokeWidth={2}
                        dot={{ r: 2.5 }}
                      />
                      <Bar
                        yAxisId="pwr"
                        dataKey="net_power_mw"
                        name="P_net (MW)"
                        fill="#38bdf8"
                        fillOpacity={0.35}
                        radius={[4, 4, 0, 0]}
                      />
                    </ComposedChart>
                  </ResponsiveContainer>
                </EngineeringChartCard>

                <EngineeringChartCard
                  title={l.tempChartTitle}
                  subtitle={l.tempChartSub}
                  heightClass="h-72"
                >
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={tempData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="temp_c" unit="°C" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="eff" unit="%" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="be" orientation="right" unit=" g" tick={{ fontSize: 11 }} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#0f172a',
                          borderColor: '#334155',
                          color: '#f8fafc',
                          borderRadius: '0.5rem',
                          fontSize: '12px',
                        }}
                      />
                      <Legend wrapperStyle={{ fontSize: '12px' }} />
                      <Line
                        yAxisId="eff"
                        type="monotone"
                        dataKey="rankine_efficiency_pct"
                        name="η_th (%)"
                        stroke="#f59e0b"
                        strokeWidth={2.5}
                        dot={{ r: 3 }}
                      />
                      <Line
                        yAxisId="be"
                        type="monotone"
                        dataKey="b_e_g_kwh"
                        name="b_e (g/kWh)"
                        stroke="#f43f5e"
                        strokeWidth={2}
                        dot={{ r: 2.5 }}
                      />
                    </LineChart>
                  </ResponsiveContainer>
                </EngineeringChartCard>
              </div>

              {/* Energy Balance Bar Chart */}
              <EngineeringChartCard
                title={l.balanceChartTitle}
                subtitle={l.balanceChartSub}
                heightClass="h-64"
              >
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={balanceData} layout="vertical" margin={{ left: 20, right: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                    <XAxis type="number" unit=" MW" tick={{ fontSize: 11 }} />
                    <YAxis type="category" dataKey="name" width={130} tick={{ fontSize: 11 }} />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: '#0f172a',
                        borderColor: '#334155',
                        color: '#f8fafc',
                        borderRadius: '0.5rem',
                        fontSize: '12px',
                      }}
                    />
                    <Bar dataKey="power_mw" name="MW" radius={[0, 6, 6, 0]}>
                      {balanceData.map((_, idx) => (
                        <Cell key={idx} fill={BALANCE_COLORS[idx % BALANCE_COLORS.length]} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </EngineeringChartCard>
            </div>
          </div>
        </div>
      )}

      {/* Tab 3: Saved Calculation History */}
      {activeTab === 'history' && (
        <ModuleHistoryTab
          moduleType="thermal"
          refreshTrigger={historyRefresh}
          onReloadInputs={handleReloadFromHistory}
          formatInputsSummary={(inp) =>
            `P₁=${inp.steam_pressure_mpa ?? '-'} MPa, T₁=${inp.steam_temp_c ?? '-'}°C, ṁ=${inp.steam_mass_flow_kg_s ?? '-'} kg/s`
          }
          formatOutputsSummary={(o) =>
            `P_net=${Number(o.net_power_mw ?? 0).toFixed(1)} MW | η_th=${Number(o.rankine_efficiency_pct ?? 0).toFixed(1)}%`
          }
        />
      )}
    </div>
  );
};

export default ThermalModulePage;
