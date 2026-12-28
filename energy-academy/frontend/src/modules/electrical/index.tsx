import React, { useCallback, useEffect, useState } from 'react';
import {
  Activity,
  BookOpen,
  Cable,
  Calculator,
  Cpu,
  Gauge,
  History,
  RotateCcw,
  ShieldAlert,
  Zap,
} from 'lucide-react';
import {
  Bar,
  CartesianGrid,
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
  calculateElectrical,
  type ConductorMaterial,
  type ElectricalCalcRequest,
  type ElectricalCalcResponse,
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
import { ModuleCourseTab } from '../thermal/shared/ModuleCourseTab';
import { ModuleHistoryTab } from '../thermal/shared/ModuleHistoryTab';
import { SHARED_I18N } from '../thermal/shared/sharedI18n';

type ElectricalTab = 'courses' | 'calculator' | 'history';

const VOLTAGE_PRESETS = [0.4, 6, 10, 35, 110];

const DEFAULT_ELECTRICAL_INPUTS: ElectricalCalcRequest = {
  active_power_kw: 250,
  voltage_kv: 0.4,
  power_factor: 0.82,
  target_power_factor: 0.95,
  line_length_km: 0.25,
  conductor_material: 'copper',
  max_voltage_drop_pct: 5.0,
  transformer_rated_kva: null,
  save_to_history: true,
};

const ELECTRICAL_I18N: Record<
  Language,
  {
    activePower: string;
    voltage: string;
    powerFactor: string;
    targetPf: string;
    lineLength: string;
    conductor: string;
    copper: string;
    aluminum: string;
    maxDrop: string;
    apparentPower: string;
    reactivePower: string;
    lineCurrent: string;
    voltageDrop: string;
    recommendedCable: string;
    capacitorBank: string;
    transformerLoad: string;
    transformerEff: string;
    transformerChartTitle: string;
    transformerChartSub: string;
    pfChartTitle: string;
    pfChartSub: string;
    dropWarningTitle: string;
    dropWarningMsg: string;
    overloadWarningTitle: string;
    overloadWarningMsg: string;
    ampacityLabel: string;
    compensatedLabel: string;
    lossesLabel: string;
  }
> = {
  uz: {
    activePower: 'Aktiv quvvat (P)',
    voltage: 'Nominal kuchlanish (U)',
    powerFactor: 'Quvvat koeffitsiyenti (cos φ₁)',
    targetPf: 'Maqsadli cos φ₂',
    lineLength: 'Liniya uzunligi (L)',
    conductor: 'O‘tkazgich materiali',
    copper: 'Mis (Cu)',
    aluminum: 'Alyuminiy (Al)',
    maxDrop: 'Ruxsat etilgan ΔU%',
    apparentPower: 'To‘la quvvat (S)',
    reactivePower: 'Reaktiv quvvat (Q)',
    lineCurrent: 'Liniya toki (I)',
    voltageDrop: 'Kuchlanish pasayishi (ΔU%)',
    recommendedCable: 'Tavsiya etilgan kabel',
    capacitorBank: 'Kondensator batareyasi (Q_c)',
    transformerLoad: 'Transformator yuklanishi',
    transformerEff: 'Transformator FIK',
    transformerChartTitle: 'Transformator FIK va isroflari yuklanishga bog‘liqligi',
    transformerChartSub: '10%–120% yuklanish oralig‘ida η (%) va P₀ / P_cu (kW)',
    pfChartTitle: 'cos φ ning tok va kuchlanish pasayishiga ta’siri',
    pfChartSub: 'Quvvat koeffitsiyenti 0.60 dan 1.00 gacha o‘zgarganda',
    dropWarningTitle: 'Kuchlanish pasayishi me’yordan yuqori',
    dropWarningMsg: 'Hisoblangan ΔU% ruxsat etilgan chegaradan oshdi. Kesimni oshiring yoki kuchlanish sinfini ko‘taring.',
    overloadWarningTitle: 'Transformator ortiqcha yuklanish xavfi',
    overloadWarningMsg: 'Transformator yuklanishi 85% dan yuqori. Yuqoriroq quvvatli transformator tanlang.',
    ampacityLabel: 'Ruxsat etilgan tok',
    compensatedLabel: 'Kompensatsiyadan so‘ng I',
    lossesLabel: 'Jami isroflar',
  },
  ru: {
    activePower: 'Активная мощность (P)',
    voltage: 'Номинальное напряжение (U)',
    powerFactor: 'Коэффициент мощности (cos φ₁)',
    targetPf: 'Целевой cos φ₂',
    lineLength: 'Длина линии (L)',
    conductor: 'Материал проводника',
    copper: 'Медь (Cu)',
    aluminum: 'Алюминий (Al)',
    maxDrop: 'Допустимое ΔU%',
    apparentPower: 'Полная мощность (S)',
    reactivePower: 'Реактивная мощность (Q)',
    lineCurrent: 'Ток линии (I)',
    voltageDrop: 'Падение напряжения (ΔU%)',
    recommendedCable: 'Рекомендуемый кабель',
    capacitorBank: 'Конденсаторная установка (Q_c)',
    transformerLoad: 'Загрузка трансформатора',
    transformerEff: 'КПД трансформатора',
    transformerChartTitle: 'КПД и потери трансформатора от загрузки',
    transformerChartSub: 'Зависимость η (%) и потерь P₀ / P_cu (кВт) при загрузке 10%–120%',
    pfChartTitle: 'Влияние cos φ на ток линии и ΔU%',
    pfChartSub: 'Изменение тока (А) и потерь напряжения (%) при cos φ = 0.60–1.00',
    dropWarningTitle: 'Превышение допустимого падения напряжения',
    dropWarningMsg: 'Расчётное ΔU% превышает норматив. Увеличьте сечение кабеля или уровень напряжения.',
    overloadWarningTitle: 'Предупреждение о перегрузке трансформатора',
    overloadWarningMsg: 'Загрузка трансформатора превышает 85%. Рекомендуется выбор следующей ступени мощности.',
    ampacityLabel: 'Допустимый ток',
    compensatedLabel: 'Ток после компенсации',
    lossesLabel: 'Суммарные потери',
  },
  en: {
    activePower: 'Active Power (P)',
    voltage: 'Line Voltage (U)',
    powerFactor: 'Power Factor (cos φ₁)',
    targetPf: 'Target cos φ₂',
    lineLength: 'Line Length (L)',
    conductor: 'Conductor Material',
    copper: 'Copper (Cu)',
    aluminum: 'Aluminum (Al)',
    maxDrop: 'Max Voltage Drop (ΔU%)',
    apparentPower: 'Apparent Power (S)',
    reactivePower: 'Reactive Power (Q)',
    lineCurrent: 'Line Current (I)',
    voltageDrop: 'Voltage Drop (ΔU%)',
    recommendedCable: 'Recommended IEC Cable',
    capacitorBank: 'Capacitor Bank (Q_c)',
    transformerLoad: 'Transformer Loading',
    transformerEff: 'Transformer Efficiency',
    transformerChartTitle: 'Transformer Efficiency & Losses vs Load',
    transformerChartSub: 'Efficiency (%) and core/copper losses (kW) across 10%–120% load',
    pfChartTitle: 'Power Factor Impact on Current & Voltage Drop',
    pfChartSub: 'Line current (A) and voltage drop (%) across cos φ = 0.60–1.00',
    dropWarningTitle: 'Voltage Drop Limit Exceeded',
    dropWarningMsg: 'Computed ΔU% exceeds the configured limit. Consider larger cable cross-section or higher voltage level.',
    overloadWarningTitle: 'Transformer Overload Warning',
    overloadWarningMsg: 'Transformer loading exceeds 85%. Consider stepping up to the next IEC kVA rating.',
    ampacityLabel: 'Ampacity',
    compensatedLabel: 'Compensated I',
    lossesLabel: 'Total losses',
  },
};

export interface ElectricalModulePageProps {
  initialTab?: ElectricalTab;
}

const ElectricalModulePage: React.FC<ElectricalModulePageProps> = ({
  initialTab = 'calculator',
}) => {
  const { lang, t } = useI18n();
  const { isAuthenticated } = useAuth();
  const toast = useToast();
  const info = t.modules.electrical;
  const l = ELECTRICAL_I18N[lang];
  const s = SHARED_I18N[lang];

  const [activeTab, setActiveTab] = useState<ElectricalTab>(initialTab);
  const [inputs, setInputs] = useState<ElectricalCalcRequest>(DEFAULT_ELECTRICAL_INPUTS);
  const [saveToHistory, setSaveToHistory] = useState(true);
  const [calculating, setCalculating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<ElectricalCalcResponse | null>(null);
  const [historyRefresh, setHistoryRefresh] = useState(0);

  const runCalculation = useCallback(
    async (payload: ElectricalCalcRequest, persist: boolean, notify: boolean) => {
      setCalculating(true);
      setError(null);
      try {
        const res = await calculateElectrical({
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
    void runCalculation(DEFAULT_ELECTRICAL_INPUTS, false, false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const updateField = <K extends keyof ElectricalCalcRequest>(
    key: K,
    value: ElectricalCalcRequest[K]
  ) => {
    setInputs((prev) => ({ ...prev, [key]: value }));
  };

  const handleReset = () => {
    setInputs(DEFAULT_ELECTRICAL_INPUTS);
    void runCalculation(DEFAULT_ELECTRICAL_INPUTS, false, false);
  };

  const handleReloadFromHistory = (rawInputs: Record<string, unknown>) => {
    const merged: ElectricalCalcRequest = {
      ...DEFAULT_ELECTRICAL_INPUTS,
      ...(rawInputs as Partial<ElectricalCalcRequest>),
    };
    setInputs(merged);
    setActiveTab('calculator');
    void runCalculation(merged, false, false);
  };

  const tabs: ModuleTabItem<ElectricalTab>[] = [
    { id: 'courses', label: t.calc.tabCourses, icon: <BookOpen className="h-4 w-4" /> },
    { id: 'calculator', label: t.calc.tabCalculator, icon: <Calculator className="h-4 w-4" /> },
    { id: 'history', label: t.calc.tabHistory, icon: <History className="h-4 w-4" /> },
  ];

  const out = result?.outputs;
  const txCurve = result?.charts?.transformer_efficiency_curve ?? [];
  const pfCurve = result?.charts?.power_factor_curve ?? [];

  return (
    <div className="space-y-6" data-testid="electrical-module-page">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-sky-500/15 text-sky-500">
            <Zap className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{info.title}</h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">{info.description}</p>
          </div>
        </div>
        <ModuleTabs tabs={tabs} activeTab={activeTab} onChange={setActiveTab} />
      </div>

      {/* Tab 1: Courses & Quizzes */}
      {activeTab === 'courses' && <ModuleCourseTab moduleType="electrical" accentColor="sky" />}

      {/* Tab 2: Electrical Calculator & Charts */}
      {activeTab === 'calculator' && (
        <div className="space-y-6">
          {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

          {out && !out.voltage_drop_compliant && (
            <AlertBanner variant="warning" title={l.dropWarningTitle} message={l.dropWarningMsg} />
          )}

          {out?.transformer_overload_warning && (
            <AlertBanner
              variant="error"
              title={l.overloadWarningTitle}
              message={l.overloadWarningMsg}
            />
          )}

          <div className="grid grid-cols-1 gap-6 xl:grid-cols-12">
            {/* Input Panel */}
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
                  label={l.activePower}
                  value={inputs.active_power_kw}
                  min={1}
                  max={50000}
                  step={10}
                  unit="kW"
                  onChange={(v) => updateField('active_power_kw', v)}
                  testId="slider-electrical-power"
                />

                {/* Voltage Class Presets + Slider */}
                <div className="space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium text-slate-700 dark:text-slate-200">
                      {l.voltage}
                    </span>
                    <span className="font-mono text-xs font-semibold text-sky-600 tabular-nums dark:text-sky-400">
                      {inputs.voltage_kv} kV
                    </span>
                  </div>
                  <div className="grid grid-cols-5 gap-1.5">
                    {VOLTAGE_PRESETS.map((v) => (
                      <button
                        key={v}
                        type="button"
                        onClick={() => updateField('voltage_kv', v)}
                        className={`rounded-md border py-1 font-mono text-xs font-semibold transition ${
                          inputs.voltage_kv === v
                            ? 'border-sky-500 bg-sky-500 text-slate-950'
                            : 'border-slate-200 text-slate-600 hover:bg-slate-100 dark:border-slate-800 dark:text-slate-300 dark:hover:bg-slate-800'
                        }`}
                      >
                        {v}
                      </button>
                    ))}
                  </div>
                </div>

                <EngineeringSlider
                  label={l.powerFactor}
                  value={inputs.power_factor}
                  min={0.5}
                  max={1.0}
                  step={0.01}
                  onChange={(v) => updateField('power_factor', v)}
                />
                <EngineeringSlider
                  label={l.targetPf}
                  value={inputs.target_power_factor}
                  min={0.8}
                  max={1.0}
                  step={0.01}
                  onChange={(v) => updateField('target_power_factor', v)}
                />
                <EngineeringSlider
                  label={l.lineLength}
                  value={inputs.line_length_km}
                  min={0.01}
                  max={50}
                  step={0.05}
                  unit="km"
                  onChange={(v) => updateField('line_length_km', v)}
                />
                <EngineeringSlider
                  label={l.maxDrop}
                  value={inputs.max_voltage_drop_pct}
                  min={1}
                  max={10}
                  step={0.5}
                  unit="%"
                  onChange={(v) => updateField('max_voltage_drop_pct', v)}
                />

                {/* Conductor Material */}
                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-200">
                    {l.conductor}
                  </label>
                  <div className="grid grid-cols-2 gap-2">
                    {(['copper', 'aluminum'] as ConductorMaterial[]).map((mat) => (
                      <button
                        key={mat}
                        type="button"
                        onClick={() => updateField('conductor_material', mat)}
                        className={`rounded-lg border px-3 py-2 text-xs font-semibold transition ${
                          inputs.conductor_material === mat
                            ? 'border-sky-500 bg-sky-500 text-slate-950'
                            : 'border-slate-200 text-slate-600 hover:bg-slate-100 dark:border-slate-800 dark:text-slate-300 dark:hover:bg-slate-800'
                        }`}
                      >
                        {mat === 'copper' ? l.copper : l.aluminum}
                      </button>
                    ))}
                  </div>
                </div>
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
                data-testid="electrical-calculate-btn"
                disabled={calculating}
                onClick={() => void runCalculation(inputs, saveToHistory, true)}
                className="flex w-full items-center justify-center gap-2 rounded-lg bg-sky-500 px-4 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition hover:bg-sky-400 disabled:opacity-50"
              >
                <Calculator className="h-4 w-4" />
                {calculating ? t.calc.calculating : t.calc.calculate}
              </button>
            </section>

            {/* KPIs & Charts */}
            <div className="space-y-6 xl:col-span-8">
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
                <KpiCard
                  label={l.apparentPower}
                  value={out ? out.apparent_power_kva.toFixed(1) : '—'}
                  unit="kVA"
                  accent="sky"
                  icon={<Zap className="h-5 w-5" />}
                  subtitle={out ? `${l.reactivePower}: ${out.reactive_power_kvar.toFixed(1)} kVAr` : undefined}
                  testId="kpi-electrical-apparent"
                />
                <KpiCard
                  label={l.lineCurrent}
                  value={out ? out.line_current_a.toFixed(1) : '—'}
                  unit="A"
                  accent="cyan"
                  icon={<Activity className="h-5 w-5" />}
                  subtitle={
                    out ? `${l.compensatedLabel}: ${out.compensated_current_a.toFixed(1)} A` : undefined
                  }
                  testId="kpi-electrical-current"
                />
                <KpiCard
                  label={l.voltageDrop}
                  value={out ? out.voltage_drop_pct.toFixed(2) : '—'}
                  unit="%"
                  accent={out && !out.voltage_drop_compliant ? 'rose' : 'emerald'}
                  icon={<ShieldAlert className="h-5 w-5" />}
                  badge={
                    out ? (out.voltage_drop_compliant ? t.calc.normal : t.calc.overload) : undefined
                  }
                  badgeVariant={out && !out.voltage_drop_compliant ? 'overload' : 'normal'}
                  testId="kpi-electrical-vdrop"
                />
                <KpiCard
                  label={l.recommendedCable}
                  value={
                    out
                      ? `${out.parallel_cables_count > 1 ? `${out.parallel_cables_count}×` : ''}${out.recommended_cable_mm2}`
                      : '—'
                  }
                  unit="mm²"
                  accent="amber"
                  icon={<Cable className="h-5 w-5" />}
                  subtitle={out ? `${l.ampacityLabel}: ${out.cable_ampacity_a.toFixed(0)} A` : undefined}
                  testId="kpi-electrical-cable"
                />
                <KpiCard
                  label={l.capacitorBank}
                  value={out ? out.capacitor_bank_kvar.toFixed(1) : '—'}
                  unit="kVAr"
                  accent="indigo"
                  icon={<Cpu className="h-5 w-5" />}
                />
                <KpiCard
                  label={l.transformerLoad}
                  value={out ? out.transformer_loading_pct.toFixed(1) : '—'}
                  unit="%"
                  accent={out?.transformer_overload_warning ? 'rose' : 'sky'}
                  icon={<Gauge className="h-5 w-5" />}
                  subtitle={out ? `IEC ${out.transformer_rated_kva} kVA` : undefined}
                  badge={
                    out
                      ? out.transformer_overload_warning
                        ? t.calc.overload
                        : t.calc.normal
                      : undefined
                  }
                  badgeVariant={out?.transformer_overload_warning ? 'overload' : 'normal'}
                  testId="kpi-electrical-tx-load"
                />
                <KpiCard
                  label={l.transformerEff}
                  value={out ? out.transformer_efficiency_pct.toFixed(2) : '—'}
                  unit="%"
                  accent="emerald"
                  icon={<Activity className="h-5 w-5" />}
                  subtitle={
                    out ? `${l.lossesLabel}: ${out.transformer_total_loss_kw.toFixed(2)} kW` : undefined
                  }
                />
                <KpiCard
                  label={l.reactivePower}
                  value={out ? out.reactive_power_kvar.toFixed(1) : '—'}
                  unit="kVAr"
                  accent="orange"
                  icon={<Zap className="h-5 w-5" />}
                  subtitle={out ? `ΔU: ${out.voltage_drop_v.toFixed(1)} V` : undefined}
                />
              </div>

              {/* Charts */}
              <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
                <EngineeringChartCard
                  title={l.transformerChartTitle}
                  subtitle={l.transformerChartSub}
                  heightClass="h-72"
                >
                  <ResponsiveContainer width="100%" height="100%">
                    <ComposedChart data={txCurve}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="load_pct" unit="%" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="eff" domain={['auto', 100]} unit="%" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="loss" orientation="right" unit=" kW" tick={{ fontSize: 11 }} />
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
                      <Bar
                        yAxisId="loss"
                        dataKey="core_loss_kw"
                        stackId="loss"
                        name="P₀ Core (kW)"
                        fill="#38bdf8"
                      />
                      <Bar
                        yAxisId="loss"
                        dataKey="copper_loss_kw"
                        stackId="loss"
                        name="P_cu Copper (kW)"
                        fill="#f59e0b"
                        radius={[4, 4, 0, 0]}
                      />
                      <Line
                        yAxisId="eff"
                        type="monotone"
                        dataKey="efficiency_pct"
                        name="η (%)"
                        stroke="#10b981"
                        strokeWidth={2.5}
                        dot={{ r: 3 }}
                      />
                    </ComposedChart>
                  </ResponsiveContainer>
                </EngineeringChartCard>

                <EngineeringChartCard
                  title={l.pfChartTitle}
                  subtitle={l.pfChartSub}
                  heightClass="h-72"
                >
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={pfCurve}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="power_factor" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="curr" unit=" A" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="drop" orientation="right" unit="%" tick={{ fontSize: 11 }} />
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
                        yAxisId="curr"
                        type="monotone"
                        dataKey="line_current_a"
                        name="I (A)"
                        stroke="#0ea5e9"
                        strokeWidth={2.5}
                        dot={{ r: 3 }}
                      />
                      <Line
                        yAxisId="drop"
                        type="monotone"
                        dataKey="voltage_drop_pct"
                        name="ΔU (%)"
                        stroke="#f43f5e"
                        strokeWidth={2}
                        dot={{ r: 2.5 }}
                      />
                    </LineChart>
                  </ResponsiveContainer>
                </EngineeringChartCard>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Tab 3: Saved Calculation History */}
      {activeTab === 'history' && (
        <ModuleHistoryTab
          moduleType="electrical"
          refreshTrigger={historyRefresh}
          onReloadInputs={handleReloadFromHistory}
          formatInputsSummary={(inp) =>
            `P=${inp.active_power_kw ?? '-'} kW, U=${inp.voltage_kv ?? '-'} kV, cosφ=${inp.power_factor ?? '-'}`
          }
          formatOutputsSummary={(o) =>
            `I=${Number(o.line_current_a ?? 0).toFixed(1)} A | ΔU=${Number(o.voltage_drop_pct ?? 0).toFixed(2)}% | ${o.recommended_cable_mm2 ?? '-'} mm²`
          }
        />
      )}
    </div>
  );
};

export default ElectricalModulePage;
