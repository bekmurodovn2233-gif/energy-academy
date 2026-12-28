import React, { useCallback, useEffect, useState } from 'react';
import {
  Award,
  BookOpen,
  Building2,
  Calculator,
  ClipboardCheck,
  Clock,
  DollarSign,
  Flame,
  History,
  Leaf,
  RotateCcw,
  TrendingUp,
} from 'lucide-react';
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ComposedChart,
  Legend,
  Line,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import {
  calculateAudit,
  type AuditCalcRequest,
  type AuditCalcResponse,
  type EcmType,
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

type AuditTab = 'courses' | 'calculator' | 'history';

const ALL_ECM_TYPES: EcmType[] = ['led_lighting', 'vfd_motors', 'wall_insulation', 'hvac_upgrade'];
const ENVELOPE_COLORS = ['#10b981', '#0ea5e9', '#f59e0b', '#a855f7'];

const DEFAULT_AUDIT_INPUTS: AuditCalcRequest = {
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
  ecms: [
    { ecm_type: 'led_lighting' },
    { ecm_type: 'vfd_motors' },
    { ecm_type: 'wall_insulation' },
    { ecm_type: 'hvac_upgrade' },
  ],
  save_to_history: true,
};

const AUDIT_I18N: Record<
  Language,
  {
    envelopeSection: string;
    wallArea: string;
    wallU: string;
    windowArea: string;
    windowU: string;
    roofArea: string;
    roofU: string;
    floorArea: string;
    floorU: string;
    indoorTemp: string;
    outdoorTemp: string;
    heatedArea: string;
    annualElec: string;
    annualHeat: string;
    tariff: string;
    ecmsSection: string;
    ecmLabels: Record<EcmType, string>;
    totalHeatLoss: string;
    secLabel: string;
    energyClass: string;
    annualSavings: string;
    payback: string;
    roi: string;
    co2Reduction: string;
    postEcmSec: string;
    heatLossChartTitle: string;
    heatLossChartSub: string;
    ecmChartTitle: string;
    ecmChartSub: string;
    yrsUnit: string;
  }
> = {
  uz: {
    envelopeSection: 'Bino konstruksiyasi (Q = Σ U·A·ΔT)',
    wallArea: 'Devor maydoni',
    wallU: 'Devor U-qiymati',
    windowArea: 'Oyna maydoni',
    windowU: 'Oyna U-qiymati',
    roofArea: 'Tom maydoni',
    roofU: 'Tom U-qiymati',
    floorArea: 'Pol maydoni',
    floorU: 'Pol U-qiymati',
    indoorTemp: 'Ichki harorat (T_in)',
    outdoorTemp: 'Tashqi harorat (T_out)',
    heatedArea: 'Isitiladigan maydon',
    annualElec: 'Yillik elektr iste’moli',
    annualHeat: 'Yillik issiqlik iste’moli',
    tariff: 'Energiya tarifi',
    ecmsSection: 'Energiya tejash tadbirlari (ECM)',
    ecmLabels: {
      led_lighting: 'LED yoritishga o‘tish',
      vfd_motors: 'Chastota o‘zgartirgichlar (VFD)',
      wall_insulation: 'Devorlarni issiqlik izolyatsiyalash',
      hvac_upgrade: 'HVAC tizimini modernizatsiya',
    },
    totalHeatLoss: 'Umumiy issiqlik yo‘qotish (Q)',
    secLabel: 'Solishtirma sarf (SEC)',
    energyClass: 'Energiya sinfi',
    annualSavings: 'Yillik moliyaviy tejamkorlik',
    payback: 'Portfel qoplanish muddati',
    roi: 'Portfel ROI',
    co2Reduction: 'CO₂ qisqarishi',
    postEcmSec: 'ECM dan keyingi SEC',
    heatLossChartTitle: 'Bino qobiq elementlari bo‘yicha issiqlik yo‘qotish',
    heatLossChartSub: 'Devor, oyna, tom va pol orqali yo‘qotishlar (kW)',
    ecmChartTitle: 'ECM tadbirlari: Yillik tejamkorlik va qoplanish',
    ecmChartSub: 'Har bir tadbir bo‘yicha yillik foyda ($) va qoplanish muddati (yil)',
    yrsUnit: 'yil',
  },
  ru: {
    envelopeSection: 'Ограждающие конструкции (Q = Σ U·A·ΔT)',
    wallArea: 'Площадь стен',
    wallU: 'Коэфф. U стен',
    windowArea: 'Площадь окон',
    windowU: 'Коэфф. U окон',
    roofArea: 'Площадь кровли',
    roofU: 'Коэфф. U кровли',
    floorArea: 'Площадь пола',
    floorU: 'Коэфф. U пола',
    indoorTemp: 'Внутренняя температура',
    outdoorTemp: 'Наружная температура',
    heatedArea: 'Отапливаемая площадь',
    annualElec: 'Годовое электропотребление',
    annualHeat: 'Годовое теплопотребление',
    tariff: 'Тариф на энергию',
    ecmsSection: 'Энергосберегающие мероприятия (ECM)',
    ecmLabels: {
      led_lighting: 'Переход на LED-освещение',
      vfd_motors: 'Частотные преобразователи (VFD)',
      wall_insulation: 'Теплоизоляция стен',
      hvac_upgrade: 'Модернизация HVAC',
    },
    totalHeatLoss: 'Общие теплопотери (Q)',
    secLabel: 'Удельный расход (SEC)',
    energyClass: 'Класс энергоэффективности',
    annualSavings: 'Годовая экономия',
    payback: 'Окупаемость портфеля',
    roi: 'ROI портфеля',
    co2Reduction: 'Снижение CO₂',
    postEcmSec: 'SEC после ECM',
    heatLossChartTitle: 'Структура теплопотерь ограждающих конструкций',
    heatLossChartSub: 'Распределение потерь тепла по элементам здания (кВт)',
    ecmChartTitle: 'Сравнение ECM: экономия и окупаемость',
    ecmChartSub: 'Годовая экономия ($) и срок окупаемости (лет) по мероприятиям',
    yrsUnit: 'лет',
  },
  en: {
    envelopeSection: 'Building Envelope (Q = Σ U·A·ΔT)',
    wallArea: 'Wall Area',
    wallU: 'Wall U-Value',
    windowArea: 'Window Area',
    windowU: 'Window U-Value',
    roofArea: 'Roof Area',
    roofU: 'Roof U-Value',
    floorArea: 'Floor Area',
    floorU: 'Floor U-Value',
    indoorTemp: 'Indoor Temp (T_in)',
    outdoorTemp: 'Outdoor Temp (T_out)',
    heatedArea: 'Heated Floor Area',
    annualElec: 'Annual Electricity Use',
    annualHeat: 'Annual Heating Use',
    tariff: 'Blended Energy Tariff',
    ecmsSection: 'Energy Conservation Measures (ECMs)',
    ecmLabels: {
      led_lighting: 'LED Lighting Retrofit',
      vfd_motors: 'Variable Frequency Drives (VFD)',
      wall_insulation: 'Thermal Wall Insulation',
      hvac_upgrade: 'HVAC Modernization',
    },
    totalHeatLoss: 'Envelope Heat Loss (Q)',
    secLabel: 'Specific Energy (SEC)',
    energyClass: 'Energy Class',
    annualSavings: 'Annual Cost Savings',
    payback: 'Portfolio Payback',
    roi: 'Portfolio ROI',
    co2Reduction: 'CO₂ Reduction',
    postEcmSec: 'Post-ECM SEC',
    heatLossChartTitle: 'Building Envelope Heat-Loss Breakdown',
    heatLossChartSub: 'Transmission heat loss by envelope component (kW)',
    ecmChartTitle: 'ECM Savings & Payback Comparison',
    ecmChartSub: 'Annual savings ($) and simple payback (years) per measure',
    yrsUnit: 'yrs',
  },
};

export interface AuditModulePageProps {
  initialTab?: AuditTab;
}

const AuditModulePage: React.FC<AuditModulePageProps> = ({ initialTab = 'calculator' }) => {
  const { lang, t } = useI18n();
  const { isAuthenticated } = useAuth();
  const toast = useToast();
  const info = t.modules.audit;
  const l = AUDIT_I18N[lang];
  const s = SHARED_I18N[lang];

  const [activeTab, setActiveTab] = useState<AuditTab>(initialTab);
  const [inputs, setInputs] = useState<AuditCalcRequest>(DEFAULT_AUDIT_INPUTS);
  const [saveToHistory, setSaveToHistory] = useState(true);
  const [calculating, setCalculating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AuditCalcResponse | null>(null);
  const [historyRefresh, setHistoryRefresh] = useState(0);

  const runCalculation = useCallback(
    async (payload: AuditCalcRequest, persist: boolean, notify: boolean) => {
      setCalculating(true);
      setError(null);
      try {
        const res = await calculateAudit({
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
    void runCalculation(DEFAULT_AUDIT_INPUTS, false, false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const updateField = <K extends keyof AuditCalcRequest>(key: K, value: AuditCalcRequest[K]) => {
    setInputs((prev) => ({ ...prev, [key]: value }));
  };

  const toggleEcm = (ecmType: EcmType) => {
    setInputs((prev) => {
      const exists = prev.ecms.some((item) => item.ecm_type === ecmType);
      const nextEcms = exists
        ? prev.ecms.filter((item) => item.ecm_type !== ecmType)
        : [...prev.ecms, { ecm_type: ecmType }];
      return { ...prev, ecms: nextEcms };
    });
  };

  const handleReset = () => {
    setInputs(DEFAULT_AUDIT_INPUTS);
    void runCalculation(DEFAULT_AUDIT_INPUTS, false, false);
  };

  const handleReloadFromHistory = (rawInputs: Record<string, unknown>) => {
    const merged: AuditCalcRequest = {
      ...DEFAULT_AUDIT_INPUTS,
      ...(rawInputs as Partial<AuditCalcRequest>),
    };
    setInputs(merged);
    setActiveTab('calculator');
    void runCalculation(merged, false, false);
  };

  const tabs: ModuleTabItem<AuditTab>[] = [
    { id: 'courses', label: t.calc.tabCourses, icon: <BookOpen className="h-4 w-4" /> },
    { id: 'calculator', label: t.calc.tabCalculator, icon: <Calculator className="h-4 w-4" /> },
    { id: 'history', label: t.calc.tabHistory, icon: <History className="h-4 w-4" /> },
  ];

  const out = result?.outputs;
  const portfolio = out?.portfolio_summary;
  const heatLossData = result?.charts?.heat_loss_breakdown ?? out?.heat_loss_breakdown ?? [];
  const ecmData = result?.charts?.ecm_comparison ?? out?.ecm_results ?? [];

  const classBadgeVariant =
    out && ['A+', 'A', 'B'].includes(out.energy_class)
      ? 'normal'
      : out && ['C', 'D'].includes(out.energy_class)
        ? 'warning'
        : 'overload';

  return (
    <div className="space-y-6" data-testid="audit-module-page">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-emerald-500/15 text-emerald-500">
            <ClipboardCheck className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{info.title}</h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">{info.description}</p>
          </div>
        </div>
        <ModuleTabs tabs={tabs} activeTab={activeTab} onChange={setActiveTab} />
      </div>

      {/* Tab 1: Courses & Quizzes */}
      {activeTab === 'courses' && <ModuleCourseTab moduleType="audit" accentColor="emerald" />}

      {/* Tab 2: Energy Audit Calculator & Charts */}
      {activeTab === 'calculator' && (
        <div className="space-y-6">
          {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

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
                  label={l.heatedArea}
                  value={inputs.heated_floor_area_m2}
                  min={50}
                  max={25000}
                  step={50}
                  unit="m²"
                  onChange={(v) => updateField('heated_floor_area_m2', v)}
                  testId="slider-audit-area"
                />
                <EngineeringSlider
                  label={l.indoorTemp}
                  value={inputs.indoor_temp_c}
                  min={15}
                  max={28}
                  step={0.5}
                  unit="°C"
                  onChange={(v) => updateField('indoor_temp_c', v)}
                />
                <EngineeringSlider
                  label={l.outdoorTemp}
                  value={inputs.outdoor_temp_c}
                  min={-40}
                  max={14}
                  step={1}
                  unit="°C"
                  onChange={(v) => updateField('outdoor_temp_c', v)}
                />
                <EngineeringSlider
                  label={l.annualElec}
                  value={inputs.annual_electricity_kwh}
                  min={1000}
                  max={5000000}
                  step={5000}
                  unit="kWh"
                  onChange={(v) => updateField('annual_electricity_kwh', v)}
                />
                <EngineeringSlider
                  label={l.annualHeat}
                  value={inputs.annual_heating_kwh}
                  min={1000}
                  max={5000000}
                  step={5000}
                  unit="kWh"
                  onChange={(v) => updateField('annual_heating_kwh', v)}
                />
                <EngineeringSlider
                  label={l.tariff}
                  value={inputs.energy_tariff_usd_kwh}
                  min={0.01}
                  max={0.5}
                  step={0.01}
                  unit="$/kWh"
                  onChange={(v) => updateField('energy_tariff_usd_kwh', v)}
                />

                {/* Envelope U-values & Areas */}
                <details className="rounded-lg border border-slate-200 p-3 dark:border-slate-800">
                  <summary className="cursor-pointer text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400">
                    {l.envelopeSection}
                  </summary>
                  <div className="mt-3 space-y-3">
                    <EngineeringSlider
                      label={l.wallArea}
                      value={inputs.wall_area_m2}
                      min={10}
                      max={10000}
                      step={10}
                      unit="m²"
                      onChange={(v) => updateField('wall_area_m2', v)}
                    />
                    <EngineeringSlider
                      label={l.wallU}
                      value={inputs.wall_u_value}
                      min={0.1}
                      max={3.5}
                      step={0.05}
                      unit="W/m²K"
                      onChange={(v) => updateField('wall_u_value', v)}
                    />
                    <EngineeringSlider
                      label={l.windowArea}
                      value={inputs.window_area_m2}
                      min={5}
                      max={3000}
                      step={5}
                      unit="m²"
                      onChange={(v) => updateField('window_area_m2', v)}
                    />
                    <EngineeringSlider
                      label={l.windowU}
                      value={inputs.window_u_value}
                      min={0.6}
                      max={6.0}
                      step={0.1}
                      unit="W/m²K"
                      onChange={(v) => updateField('window_u_value', v)}
                    />
                    <EngineeringSlider
                      label={l.roofArea}
                      value={inputs.roof_area_m2}
                      min={10}
                      max={10000}
                      step={10}
                      unit="m²"
                      onChange={(v) => updateField('roof_area_m2', v)}
                    />
                    <EngineeringSlider
                      label={l.roofU}
                      value={inputs.roof_u_value}
                      min={0.1}
                      max={3.0}
                      step={0.05}
                      unit="W/m²K"
                      onChange={(v) => updateField('roof_u_value', v)}
                    />
                    <EngineeringSlider
                      label={l.floorArea}
                      value={inputs.floor_area_m2}
                      min={10}
                      max={10000}
                      step={10}
                      unit="m²"
                      onChange={(v) => updateField('floor_area_m2', v)}
                    />
                    <EngineeringSlider
                      label={l.floorU}
                      value={inputs.floor_u_value}
                      min={0.1}
                      max={3.0}
                      step={0.05}
                      unit="W/m²K"
                      onChange={(v) => updateField('floor_u_value', v)}
                    />
                  </div>
                </details>

                {/* ECM Portfolio Selection */}
                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-200">
                    {l.ecmsSection}
                  </label>
                  <div className="space-y-1.5">
                    {ALL_ECM_TYPES.map((ecmType) => {
                      const active = inputs.ecms.some((e) => e.ecm_type === ecmType);
                      return (
                        <label
                          key={ecmType}
                          className={`flex cursor-pointer items-center gap-2.5 rounded-lg border px-3 py-2 text-xs font-medium transition ${
                            active
                              ? 'border-emerald-500/60 bg-emerald-500/10 text-slate-900 dark:text-white'
                              : 'border-slate-200 text-slate-600 dark:border-slate-800 dark:text-slate-400'
                          }`}
                        >
                          <input
                            type="checkbox"
                            checked={active}
                            onChange={() => toggleEcm(ecmType)}
                            className="h-4 w-4 rounded accent-emerald-500"
                          />
                          <span>{l.ecmLabels[ecmType]}</span>
                        </label>
                      );
                    })}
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
                data-testid="audit-calculate-btn"
                disabled={calculating}
                onClick={() => void runCalculation(inputs, saveToHistory, true)}
                className="flex w-full items-center justify-center gap-2 rounded-lg bg-emerald-500 px-4 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition hover:bg-emerald-400 disabled:opacity-50"
              >
                <Calculator className="h-4 w-4" />
                {calculating ? t.calc.calculating : t.calc.calculate}
              </button>
            </section>

            {/* KPIs & Charts */}
            <div className="space-y-6 xl:col-span-8">
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
                <KpiCard
                  label={l.totalHeatLoss}
                  value={out ? out.total_heat_loss_kw.toFixed(2) : '—'}
                  unit="kW"
                  accent="orange"
                  icon={<Flame className="h-5 w-5" />}
                  subtitle={out ? `ΔT = ${out.delta_t_k.toFixed(1)} K` : undefined}
                  testId="kpi-audit-heat-loss"
                />
                <KpiCard
                  label={l.secLabel}
                  value={out ? out.sec_kwh_m2_yr.toFixed(1) : '—'}
                  unit="kWh/m²"
                  accent="sky"
                  icon={<Building2 className="h-5 w-5" />}
                  subtitle={
                    portfolio
                      ? `${l.postEcmSec}: ${portfolio.post_ecm_sec_kwh_m2_yr.toFixed(1)}`
                      : undefined
                  }
                  testId="kpi-audit-sec"
                />
                <KpiCard
                  label={l.energyClass}
                  value={out ? out.energy_class : '—'}
                  accent="emerald"
                  icon={<Award className="h-5 w-5" />}
                  badge={out ? `ISO 50002` : undefined}
                  badgeVariant={classBadgeVariant}
                  testId="kpi-audit-class"
                />
                <KpiCard
                  label={l.annualSavings}
                  value={
                    portfolio ? `$${Math.round(portfolio.total_annual_savings_usd).toLocaleString()}` : '—'
                  }
                  unit="/yr"
                  accent="emerald"
                  icon={<DollarSign className="h-5 w-5" />}
                  testId="kpi-audit-savings"
                />
                <KpiCard
                  label={l.payback}
                  value={
                    portfolio && portfolio.portfolio_payback_years !== null
                      ? portfolio.portfolio_payback_years.toFixed(1)
                      : '—'
                  }
                  unit={l.yrsUnit}
                  accent="cyan"
                  icon={<Clock className="h-5 w-5" />}
                />
                <KpiCard
                  label={l.roi}
                  value={portfolio ? portfolio.portfolio_roi_pct.toFixed(1) : '—'}
                  unit="%"
                  accent="amber"
                  icon={<TrendingUp className="h-5 w-5" />}
                  testId="kpi-audit-roi"
                />
                <KpiCard
                  label={l.co2Reduction}
                  value={portfolio ? portfolio.total_co2_reduction_tonnes.toFixed(1) : '—'}
                  unit="t/yr"
                  accent="emerald"
                  icon={<Leaf className="h-5 w-5" />}
                />
                <KpiCard
                  label={l.postEcmSec}
                  value={portfolio ? portfolio.post_ecm_sec_kwh_m2_yr.toFixed(1) : '—'}
                  unit="kWh/m²"
                  accent="indigo"
                  icon={<ClipboardCheck className="h-5 w-5" />}
                />
              </div>

              {/* Charts */}
              <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
                <EngineeringChartCard
                  title={l.heatLossChartTitle}
                  subtitle={l.heatLossChartSub}
                  heightClass="h-72"
                >
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={heatLossData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="element" tick={{ fontSize: 11 }} />
                      <YAxis unit=" kW" tick={{ fontSize: 11 }} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#0f172a',
                          borderColor: '#334155',
                          color: '#f8fafc',
                          borderRadius: '0.5rem',
                          fontSize: '12px',
                        }}
                      />
                      <Bar dataKey="heat_loss_kw" name="Heat Loss (kW)" radius={[6, 6, 0, 0]}>
                        {heatLossData.map((_, idx) => (
                          <Cell key={idx} fill={ENVELOPE_COLORS[idx % ENVELOPE_COLORS.length]} />
                        ))}
                      </Bar>
                    </BarChart>
                  </ResponsiveContainer>
                </EngineeringChartCard>

                <EngineeringChartCard
                  title={l.ecmChartTitle}
                  subtitle={l.ecmChartSub}
                  heightClass="h-72"
                >
                  <ResponsiveContainer width="100%" height="100%">
                    <ComposedChart data={ecmData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="ecm_type" tick={{ fontSize: 10 }} />
                      <YAxis yAxisId="usd" tick={{ fontSize: 11 }} />
                      <YAxis yAxisId="yrs" orientation="right" unit=" y" tick={{ fontSize: 11 }} />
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
                        yAxisId="usd"
                        dataKey="annual_savings_usd"
                        name="Savings ($/yr)"
                        fill="#10b981"
                        radius={[4, 4, 0, 0]}
                      />
                      <Line
                        yAxisId="yrs"
                        type="monotone"
                        dataKey="payback_years"
                        name="Payback (yrs)"
                        stroke="#f59e0b"
                        strokeWidth={2.5}
                        dot={{ r: 4 }}
                      />
                    </ComposedChart>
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
          moduleType="audit"
          refreshTrigger={historyRefresh}
          onReloadInputs={handleReloadFromHistory}
          formatInputsSummary={(inp) =>
            `${inp.heated_floor_area_m2 ?? '-'} m² | ΔT=${Number(inp.indoor_temp_c ?? 20) - Number(inp.outdoor_temp_c ?? -5)}K`
          }
          formatOutputsSummary={(o) =>
            `Q=${Number(o.total_heat_loss_kw ?? 0).toFixed(1)} kW | SEC=${Number(o.sec_kwh_m2_yr ?? 0).toFixed(1)} | Class ${String(o.energy_class ?? '-')}`
          }
        />
      )}
    </div>
  );
};

export default AuditModulePage;
