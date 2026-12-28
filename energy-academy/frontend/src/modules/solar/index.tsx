import React, { useCallback, useEffect, useState } from 'react';
import {
  BookOpen,
  Calculator,
  Clock,
  DollarSign,
  Grid,
  History,
  Leaf,
  MapPin,
  Maximize2,
  RotateCcw,
  Sun,
  Zap,
} from 'lucide-react';
import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Legend,
  ReferenceLine,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import {
  calculateSolar,
  getSolarRegions,
  type SolarCalcRequest,
  type SolarCalcResponse,
  type SolarRegionCode,
  type SolarRegionInfo,
  type SolarSystemType,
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

type SolarTab = 'courses' | 'calculator' | 'history';

const FALLBACK_REGIONS: SolarRegionInfo[] = [
  {
    code: 'tashkent',
    name_i18n: { uz: 'Toshkent', ru: 'Ташкент', en: 'Tashkent' },
    psh: 4.85,
    optimal_tilt_deg: 35,
  },
  {
    code: 'samarkand',
    name_i18n: { uz: 'Samarqand', ru: 'Самарканд', en: 'Samarkand' },
    psh: 5.1,
    optimal_tilt_deg: 34,
  },
  {
    code: 'bukhara',
    name_i18n: { uz: 'Buxoro', ru: 'Бухара', en: 'Bukhara' },
    psh: 5.35,
    optimal_tilt_deg: 34,
  },
  {
    code: 'nukus',
    name_i18n: { uz: 'Nukus', ru: 'Нукус', en: 'Nukus' },
    psh: 5.2,
    optimal_tilt_deg: 36,
  },
  {
    code: 'fergana',
    name_i18n: { uz: 'Farg‘ona', ru: 'Фергана', en: 'Fergana' },
    psh: 4.75,
    optimal_tilt_deg: 34,
  },
  {
    code: 'custom',
    name_i18n: { uz: 'Boshqa (Maxsus)', ru: 'Другой (Пользовательский)', en: 'Custom PSH' },
    psh: 5.0,
    optimal_tilt_deg: 35,
  },
];

const DEFAULT_SOLAR_INPUTS: SolarCalcRequest = {
  region: 'tashkent',
  custom_psh: 5.0,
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
  save_to_history: true,
};

const SOLAR_I18N: Record<
  Language,
  {
    regionLabel: string;
    customPsh: string;
    systemType: string;
    systemTypes: Record<SolarSystemType, string>;
    dailyDemand: string;
    panelWattage: string;
    panelArea: string;
    perfRatio: string;
    capexPerKwp: string;
    tariff: string;
    lifetime: string;
    degradation: string;
    installedCap: string;
    panelCount: string;
    grossArea: string;
    annualGen: string;
    co2Saved: string;
    payback: string;
    lcoe: string;
    totalCapex: string;
    monthlyChartTitle: string;
    monthlyChartSub: string;
    cashflowChartTitle: string;
    cashflowChartSub: string;
    financialParams: string;
    tiltLabel: string;
    pcsUnit: string;
    yrsUnit: string;
    noPayback: string;
  }
> = {
  uz: {
    regionLabel: 'O‘zbekiston hududi (PSH)',
    customPsh: 'Maxsus quyosh soatlari (PSH)',
    systemType: 'Tizim turi',
    systemTypes: { on_grid: 'Tarmoqqa ulangan', off_grid: 'Avtonom', hybrid: 'Gibrid' },
    dailyDemand: 'Kunlik elektr iste’moli',
    panelWattage: 'Panel quvvati',
    panelArea: 'Bitta panel maydoni',
    perfRatio: 'Samaradorlik koeffitsiyenti (PR)',
    capexPerKwp: 'Solishtirma CAPEX',
    tariff: 'Elektr energiyasi tarifi',
    lifetime: 'Xizmat muddati',
    degradation: 'Yillik degradatsiya',
    installedCap: 'O‘rnatilgan quvvat',
    panelCount: 'Panellar soni',
    grossArea: 'Umumiy maydon',
    annualGen: 'Yillik ishlab chiqarish',
    co2Saved: 'CO₂ tejalishi',
    payback: 'Qoplanish muddati',
    lcoe: 'LCOE (energiya tannarxi)',
    totalCapex: 'Umumiy investitsiya (CAPEX)',
    monthlyChartTitle: 'Oylik elektr energiyasi ishlab chiqarish',
    monthlyChartSub: 'Hududiy mavsumiy quyosh radiatsiyasi bo‘yicha (kWh)',
    cashflowChartTitle: 'Kumulyativ pul oqimi (25 yil)',
    cashflowChartSub: 'Investitsiyaning qoplanish nuqtasi va sof foyda ($)',
    financialParams: 'Iqtisodiy va degradatsiya parametrlari',
    tiltLabel: 'Optimal qiyalik',
    pcsUnit: 'dona',
    yrsUnit: 'yil',
    noPayback: 'Qoplanmaydi',
  },
  ru: {
    regionLabel: 'Регион Узбекистана (PSH)',
    customPsh: 'Пользовательские пиковые часы (PSH)',
    systemType: 'Тип системы',
    systemTypes: { on_grid: 'Сетевая', off_grid: 'Автономная', hybrid: 'Гибридная' },
    dailyDemand: 'Суточное потребление',
    panelWattage: 'Мощность панели',
    panelArea: 'Площадь панели',
    perfRatio: 'Коэффициент производительности (PR)',
    capexPerKwp: 'Удельный CAPEX',
    tariff: 'Тариф на электроэнергию',
    lifetime: 'Срок службы',
    degradation: 'Годовая деградация',
    installedCap: 'Установленная мощность',
    panelCount: 'Количество панелей',
    grossArea: 'Общая площадь',
    annualGen: 'Годовая выработка',
    co2Saved: 'Снижение CO₂',
    payback: 'Срок окупаемости',
    lcoe: 'LCOE (себестоимость)',
    totalCapex: 'Общий CAPEX',
    monthlyChartTitle: 'Помесячная выработка электроэнергии',
    monthlyChartSub: 'С учётом сезонной инсоляции региона (кВт·ч)',
    cashflowChartTitle: 'Кумулятивный денежный поток',
    cashflowChartSub: 'Точка безубыточности и чистая экономия ($)',
    financialParams: 'Экономические параметры и деградация',
    tiltLabel: 'Оптимальный наклон',
    pcsUnit: 'шт',
    yrsUnit: 'лет',
    noPayback: 'Не окупается',
  },
  en: {
    regionLabel: 'Uzbekistan Region (PSH)',
    customPsh: 'Custom Peak Sun Hours (PSH)',
    systemType: 'System Architecture',
    systemTypes: { on_grid: 'On-Grid', off_grid: 'Off-Grid', hybrid: 'Hybrid' },
    dailyDemand: 'Daily Energy Demand',
    panelWattage: 'PV Panel Wattage',
    panelArea: 'Single Panel Area',
    perfRatio: 'Performance Ratio (PR)',
    capexPerKwp: 'Unit CAPEX',
    tariff: 'Electricity Tariff',
    lifetime: 'System Lifetime',
    degradation: 'Annual Degradation',
    installedCap: 'Installed Capacity',
    panelCount: 'PV Panel Count',
    grossArea: 'Gross Footprint Area',
    annualGen: 'Annual Generation',
    co2Saved: 'CO₂ Avoided',
    payback: 'Payback Period',
    lcoe: 'LCOE',
    totalCapex: 'Total CAPEX',
    monthlyChartTitle: 'Monthly Solar PV Generation Profile',
    monthlyChartSub: 'Seasonal regional irradiance output (kWh)',
    cashflowChartTitle: 'Cumulative Cashflow Projection',
    cashflowChartSub: 'Break-even trajectory and net lifetime savings ($)',
    financialParams: 'Financial & Degradation Parameters',
    tiltLabel: 'Optimal Tilt',
    pcsUnit: 'pcs',
    yrsUnit: 'yrs',
    noPayback: 'N/A',
  },
};

export interface SolarModulePageProps {
  initialTab?: SolarTab;
}

const SolarModulePage: React.FC<SolarModulePageProps> = ({ initialTab = 'calculator' }) => {
  const { lang, t, pickI18n } = useI18n();
  const { isAuthenticated } = useAuth();
  const toast = useToast();
  const info = t.modules.solar;
  const l = SOLAR_I18N[lang];
  const s = SHARED_I18N[lang];

  const [activeTab, setActiveTab] = useState<SolarTab>(initialTab);
  const [regions, setRegions] = useState<SolarRegionInfo[]>(FALLBACK_REGIONS);
  const [inputs, setInputs] = useState<SolarCalcRequest>(DEFAULT_SOLAR_INPUTS);
  const [saveToHistory, setSaveToHistory] = useState(true);
  const [calculating, setCalculating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<SolarCalcResponse | null>(null);
  const [historyRefresh, setHistoryRefresh] = useState(0);

  const runCalculation = useCallback(
    async (payload: SolarCalcRequest, persist: boolean, notify: boolean) => {
      setCalculating(true);
      setError(null);
      try {
        const res = await calculateSolar({
          ...payload,
          custom_psh: payload.region === 'custom' ? (payload.custom_psh ?? 5.0) : undefined,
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
    let active = true;
    const init = async () => {
      try {
        const regRes = await getSolarRegions();
        if (active && Array.isArray(regRes.regions) && regRes.regions.length > 0) {
          const hasCustom = regRes.regions.some((r) => r.code === 'custom');
          setRegions(
            hasCustom
              ? regRes.regions
              : [...regRes.regions, FALLBACK_REGIONS[FALLBACK_REGIONS.length - 1]]
          );
        }
      } catch {
        // Keep built-in Uzbekistan PSH presets
      }
      if (active) {
        await runCalculation(DEFAULT_SOLAR_INPUTS, false, false);
      }
    };
    void init();
    return () => {
      active = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const updateField = <K extends keyof SolarCalcRequest>(key: K, value: SolarCalcRequest[K]) => {
    setInputs((prev) => ({ ...prev, [key]: value }));
  };

  const handleReset = () => {
    setInputs(DEFAULT_SOLAR_INPUTS);
    void runCalculation(DEFAULT_SOLAR_INPUTS, false, false);
  };

  const handleReloadFromHistory = (rawInputs: Record<string, unknown>) => {
    const merged: SolarCalcRequest = {
      ...DEFAULT_SOLAR_INPUTS,
      ...(rawInputs as Partial<SolarCalcRequest>),
    };
    setInputs(merged);
    setActiveTab('calculator');
    void runCalculation(merged, false, false);
  };

  const tabs: ModuleTabItem<SolarTab>[] = [
    { id: 'courses', label: t.calc.tabCourses, icon: <BookOpen className="h-4 w-4" /> },
    { id: 'calculator', label: t.calc.tabCalculator, icon: <Calculator className="h-4 w-4" /> },
    { id: 'history', label: t.calc.tabHistory, icon: <History className="h-4 w-4" /> },
  ];

  const out = result?.outputs;
  const monthlyData = result?.charts?.monthly_profile ?? [];
  const cashflowData = result?.charts?.cashflow_curve ?? [];

  return (
    <div className="space-y-6" data-testid="solar-module-page">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-yellow-500/15 text-yellow-500">
            <Sun className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{info.title}</h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">{info.description}</p>
          </div>
        </div>
        <ModuleTabs tabs={tabs} activeTab={activeTab} onChange={setActiveTab} />
      </div>

      {/* Tab 1: Courses & Quizzes */}
      {activeTab === 'courses' && <ModuleCourseTab moduleType="solar" accentColor="yellow" />}

      {/* Tab 2: Solar PV Calculator & Charts */}
      {activeTab === 'calculator' && (
        <div className="space-y-6">
          {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

          <div className="grid grid-cols-1 gap-6 xl:grid-cols-12">
            {/* Control Panel */}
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

              {/* Uzbekistan Regional PSH Presets */}
              <div className="space-y-2">
                <label className="flex items-center gap-1.5 text-sm font-medium text-slate-700 dark:text-slate-200">
                  <MapPin className="h-4 w-4 text-yellow-500" />
                  {l.regionLabel}
                </label>
                <div className="grid grid-cols-2 gap-2" data-testid="solar-region-selector">
                  {regions.map((reg) => {
                    const active = inputs.region === reg.code;
                    return (
                      <button
                        key={reg.code}
                        type="button"
                        data-testid={`solar-region-${reg.code}`}
                        onClick={() => updateField('region', reg.code as SolarRegionCode)}
                        className={`rounded-lg border px-2.5 py-2 text-left text-xs transition ${
                          active
                            ? 'border-yellow-500 bg-yellow-500/15 font-semibold text-slate-900 dark:text-white'
                            : 'border-slate-200 text-slate-600 hover:border-slate-300 dark:border-slate-800 dark:text-slate-300 dark:hover:border-slate-700'
                        }`}
                      >
                        <div className="truncate">{pickI18n(reg.name_i18n)}</div>
                        {reg.code !== 'custom' && (
                          <div className="mt-0.5 font-mono text-[11px] text-slate-500 tabular-nums dark:text-slate-400">
                            {reg.psh.toFixed(2)} PSH · {reg.optimal_tilt_deg}°
                          </div>
                        )}
                      </button>
                    );
                  })}
                </div>
              </div>

              {inputs.region === 'custom' && (
                <EngineeringSlider
                  label={l.customPsh}
                  value={inputs.custom_psh ?? 5.0}
                  min={1.5}
                  max={8.0}
                  step={0.05}
                  unit="h/d"
                  onChange={(v) => updateField('custom_psh', v)}
                />
              )}

              {/* System Type */}
              <div className="space-y-2">
                <label className="text-sm font-medium text-slate-700 dark:text-slate-200">
                  {l.systemType}
                </label>
                <div className="grid grid-cols-3 gap-1.5">
                  {(['on_grid', 'off_grid', 'hybrid'] as SolarSystemType[]).map((sysType) => (
                    <button
                      key={sysType}
                      type="button"
                      onClick={() => updateField('system_type', sysType)}
                      className={`rounded-lg border px-2 py-1.5 text-xs font-medium transition ${
                        inputs.system_type === sysType
                          ? 'border-yellow-500 bg-yellow-500 text-slate-950'
                          : 'border-slate-200 text-slate-600 hover:bg-slate-100 dark:border-slate-800 dark:text-slate-300 dark:hover:bg-slate-800'
                      }`}
                    >
                      {l.systemTypes[sysType]}
                    </button>
                  ))}
                </div>
              </div>

              <div className="space-y-4">
                <EngineeringSlider
                  label={l.dailyDemand}
                  value={inputs.daily_demand_kwh}
                  min={5}
                  max={5000}
                  step={5}
                  unit="kWh/d"
                  onChange={(v) => updateField('daily_demand_kwh', v)}
                  testId="slider-solar-demand"
                />
                <EngineeringSlider
                  label={l.panelWattage}
                  value={inputs.panel_wattage_wp}
                  min={100}
                  max={800}
                  step={10}
                  unit="Wp"
                  onChange={(v) => updateField('panel_wattage_wp', v)}
                />
                <EngineeringSlider
                  label={l.perfRatio}
                  value={inputs.performance_ratio}
                  min={0.5}
                  max={0.92}
                  step={0.01}
                  onChange={(v) => updateField('performance_ratio', v)}
                />

                <details className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                  <summary className="cursor-pointer text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400">
                    {l.financialParams}
                  </summary>
                  <div className="mt-3 space-y-3">
                    <EngineeringSlider
                      label={l.panelArea}
                      value={inputs.panel_area_m2}
                      min={0.5}
                      max={4.0}
                      step={0.02}
                      unit="m²"
                      onChange={(v) => updateField('panel_area_m2', v)}
                    />
                    <EngineeringSlider
                      label={l.capexPerKwp}
                      value={inputs.capex_per_kwp_usd}
                      min={300}
                      max={3000}
                      step={25}
                      unit="$/kWp"
                      onChange={(v) => updateField('capex_per_kwp_usd', v)}
                    />
                    <EngineeringSlider
                      label={l.tariff}
                      value={inputs.electricity_tariff_usd_kwh}
                      min={0.01}
                      max={0.5}
                      step={0.01}
                      unit="$/kWh"
                      onChange={(v) => updateField('electricity_tariff_usd_kwh', v)}
                    />
                    <EngineeringSlider
                      label={l.lifetime}
                      value={inputs.lifetime_years}
                      min={10}
                      max={35}
                      step={1}
                      unit={l.yrsUnit}
                      onChange={(v) => updateField('lifetime_years', v)}
                    />
                    <EngineeringSlider
                      label={l.degradation}
                      value={inputs.annual_degradation_pct}
                      min={0}
                      max={2.0}
                      step={0.1}
                      unit="%/yr"
                      onChange={(v) => updateField('annual_degradation_pct', v)}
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
                data-testid="solar-calculate-btn"
                disabled={calculating}
                onClick={() => void runCalculation(inputs, saveToHistory, true)}
                className="flex w-full items-center justify-center gap-2 rounded-lg bg-yellow-500 px-4 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition hover:bg-yellow-400 disabled:opacity-50"
              >
                <Calculator className="h-4 w-4" />
                {calculating ? t.calc.calculating : t.calc.calculate}
              </button>
            </section>

            {/* KPIs & Charts */}
            <div className="space-y-6 xl:col-span-8">
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
                <KpiCard
                  label={l.installedCap}
                  value={out ? out.installed_kwp.toFixed(2) : '—'}
                  unit="kWp"
                  accent="yellow"
                  icon={<Sun className="h-5 w-5" />}
                  subtitle={
                    out ? `${l.tiltLabel}: ${out.optimal_tilt_deg}° | PSH ${out.effective_psh.toFixed(2)}` : undefined
                  }
                  testId="kpi-solar-kwp"
                />
                <KpiCard
                  label={l.panelCount}
                  value={out ? out.panel_count : '—'}
                  unit={l.pcsUnit}
                  accent="amber"
                  icon={<Grid className="h-5 w-5" />}
                  subtitle={out ? `${l.grossArea}: ${out.gross_area_m2.toFixed(1)} m²` : undefined}
                  testId="kpi-solar-panels"
                />
                <KpiCard
                  label={l.annualGen}
                  value={out ? Math.round(out.annual_generation_kwh).toLocaleString() : '—'}
                  unit="kWh"
                  accent="sky"
                  icon={<Zap className="h-5 w-5" />}
                  testId="kpi-solar-annual-kwh"
                />
                <KpiCard
                  label={l.co2Saved}
                  value={out ? out.annual_co2_savings_tonnes.toFixed(2) : '—'}
                  unit="t/yr"
                  accent="emerald"
                  icon={<Leaf className="h-5 w-5" />}
                  testId="kpi-solar-co2"
                />
                <KpiCard
                  label={l.totalCapex}
                  value={out ? `$${Math.round(out.capex_usd).toLocaleString()}` : '—'}
                  accent="orange"
                  icon={<DollarSign className="h-5 w-5" />}
                  subtitle={
                    out ? `Net: $${Math.round(out.annual_net_savings_usd).toLocaleString()}/yr` : undefined
                  }
                />
                <KpiCard
                  label={l.payback}
                  value={
                    out
                      ? out.payback_years !== null
                        ? out.payback_years.toFixed(1)
                        : l.noPayback
                      : '—'
                  }
                  unit={out?.payback_years !== null ? l.yrsUnit : undefined}
                  accent="cyan"
                  icon={<Clock className="h-5 w-5" />}
                  testId="kpi-solar-payback"
                />
                <KpiCard
                  label={l.lcoe}
                  value={out ? `$${out.lcoe_usd_kwh.toFixed(3)}` : '—'}
                  unit="/kWh"
                  accent="indigo"
                  icon={<DollarSign className="h-5 w-5" />}
                />
                <KpiCard
                  label={l.grossArea}
                  value={out ? out.gross_area_m2.toFixed(1) : '—'}
                  unit="m²"
                  accent="amber"
                  icon={<Maximize2 className="h-5 w-5" />}
                  subtitle={out ? `Net: ${out.net_area_m2.toFixed(1)} m²` : undefined}
                />
              </div>

              {/* Monthly Generation Bar Chart */}
              <EngineeringChartCard
                title={l.monthlyChartTitle}
                subtitle={l.monthlyChartSub}
                heightClass="h-72"
              >
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={monthlyData}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                    <XAxis dataKey="month_code" tick={{ fontSize: 11 }} />
                    <YAxis unit=" kWh" tick={{ fontSize: 11 }} />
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
                      dataKey="generation_kwh"
                      name="Generation (kWh)"
                      fill="#eab308"
                      radius={[4, 4, 0, 0]}
                    />
                  </BarChart>
                </ResponsiveContainer>
              </EngineeringChartCard>

              {/* Cumulative Cashflow Area Chart */}
              <EngineeringChartCard
                title={l.cashflowChartTitle}
                subtitle={l.cashflowChartSub}
                heightClass="h-72"
              >
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={cashflowData}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                    <XAxis dataKey="year" unit="y" tick={{ fontSize: 11 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: '#0f172a',
                        borderColor: '#334155',
                        color: '#f8fafc',
                        borderRadius: '0.5rem',
                        fontSize: '12px',
                      }}
                    />
                    <ReferenceLine y={0} stroke="#f43f5e" strokeDasharray="4 4" />
                    <Legend wrapperStyle={{ fontSize: '12px' }} />
                    <Area
                      type="monotone"
                      dataKey="cumulative_cashflow_usd"
                      name="Cumulative Cashflow ($)"
                      stroke="#10b981"
                      fill="#10b981"
                      fillOpacity={0.22}
                      strokeWidth={2.5}
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </EngineeringChartCard>
            </div>
          </div>
        </div>
      )}

      {/* Tab 3: Saved Calculation History */}
      {activeTab === 'history' && (
        <ModuleHistoryTab
          moduleType="solar"
          refreshTrigger={historyRefresh}
          onReloadInputs={handleReloadFromHistory}
          formatInputsSummary={(inp) =>
            `${String(inp.region ?? '-').toUpperCase()} | ${inp.daily_demand_kwh ?? '-'} kWh/d | ${inp.panel_wattage_wp ?? '-'} Wp`
          }
          formatOutputsSummary={(o) =>
            `${Number(o.installed_kwp ?? 0).toFixed(2)} kWp (${o.panel_count ?? 0} pcs) | ${Math.round(Number(o.annual_generation_kwh ?? 0)).toLocaleString()} kWh/yr`
          }
        />
      )}
    </div>
  );
};

export default SolarModulePage;
