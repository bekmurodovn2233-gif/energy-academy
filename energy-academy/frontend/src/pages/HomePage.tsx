import React, { useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight,
  Bot,
  Box,
  ClipboardCheck,
  Cpu,
  Flame,
  Gauge,
  Globe2,
  Leaf,
  Microscope,
  Sun,
  Zap,
} from 'lucide-react';
import { EngineeringSlider } from '../components/ui/EngineeringSlider';
import { KpiCard } from '../components/ui/KpiCard';
import { useAuth } from '../context/AuthContext';
import { useI18n } from '../i18n/I18nContext';

type SimulatorMode = 'thermal' | 'solar';

export const HomePage: React.FC = () => {
  const { t } = useI18n();
  const { isAuthenticated } = useAuth();

  const [simMode, setSimMode] = useState<SimulatorMode>('thermal');
  // Thermal quick-sim state
  const [steamPressure, setSteamPressure] = useState<number>(13);
  const [steamTemp, setSteamTemp] = useState<number>(540);
  // Solar quick-sim state
  const [solarCapacity, setSolarCapacity] = useState<number>(100);
  const [sunHours, setSunHours] = useState<number>(5.2);

  const simMetrics = useMemo(() => {
    if (simMode === 'thermal') {
      // Rankine-cycle engineering approximation for 150 kg/s steam flow
      const efficiencyPct = Math.min(
        47.5,
        Math.max(28.0, 29.5 + (steamPressure - 4) * 0.48 + (steamTemp - 400) * 0.032)
      );
      const thermalInputMw = 150 * (2.65 + (steamTemp - 400) * 0.0022);
      const electricalMw = thermalInputMw * (efficiencyPct / 100);
      const annualGwh = (electricalMw * 7200) / 1000; // 7200 operating hours/yr
      // CO2 avoided vs 31% older subcritical plant baseline (t/yr)
      const efficiencyGainRatio = Math.max(0, (efficiencyPct - 31) / efficiencyPct);
      const co2SavedTonnes = annualGwh * 1000 * 0.42 * efficiencyGainRatio;

      return {
        powerValue: electricalMw.toFixed(1),
        powerUnit: 'MW',
        efficiencyValue: efficiencyPct.toFixed(1),
        efficiencyUnit: '%',
        annualValue: annualGwh.toFixed(1),
        annualUnit: 'GWh/yr',
        co2Value: Math.round(co2SavedTonnes).toLocaleString(),
        co2Unit: 't CO₂/yr',
        targetRoute: '/modules/thermal',
      };
    }

    // Solar PV plant quick-sim (PR = 0.80, CO2 factor = 0.48 kg/kWh)
    const performanceRatio = 0.8;
    const peakOutputKw = solarCapacity * performanceRatio;
    const annualMwh = (solarCapacity * sunHours * 365 * performanceRatio) / 1000;
    const co2SavedTonnes = annualMwh * 0.48;

    return {
      powerValue: peakOutputKw.toFixed(1),
      powerUnit: 'kW',
      efficiencyValue: (20.8 * (sunHours / 5.2)).toFixed(1),
      efficiencyUnit: '%',
      annualValue: annualMwh.toFixed(1),
      annualUnit: 'MWh/yr',
      co2Value: co2SavedTonnes.toFixed(1),
      co2Unit: 't CO₂/yr',
      targetRoute: '/modules/solar',
    };
  }, [simMode, steamPressure, steamTemp, solarCapacity, sunHours]);

  const moduleCards = [
    {
      key: 'thermal',
      to: '/modules/thermal',
      info: t.modules.thermal,
      icon: <Flame className="h-5 w-5" />,
      accent: 'text-orange-500 bg-orange-500/15 border-orange-500/30',
    },
    {
      key: 'solar',
      to: '/modules/solar',
      info: t.modules.solar,
      icon: <Sun className="h-5 w-5" />,
      accent: 'text-yellow-500 bg-yellow-500/15 border-yellow-500/30',
    },
    {
      key: 'electrical',
      to: '/modules/electrical',
      info: t.modules.electrical,
      icon: <Zap className="h-5 w-5" />,
      accent: 'text-sky-500 bg-sky-500/15 border-sky-500/30',
    },
    {
      key: 'audit',
      to: '/modules/audit',
      info: t.modules.audit,
      icon: <ClipboardCheck className="h-5 w-5" />,
      accent: 'text-emerald-500 bg-emerald-500/15 border-emerald-500/30',
    },
    {
      key: 'lab3d',
      to: '/lab3d',
      info: t.modules.lab3d,
      icon: <Box className="h-5 w-5" />,
      accent: 'text-cyan-500 bg-cyan-500/15 border-cyan-500/30',
    },
    {
      key: 'aiTutor',
      to: '/ai-tutor',
      info: t.modules.aiTutor,
      icon: <Bot className="h-5 w-5" />,
      accent: 'text-indigo-500 bg-indigo-500/15 border-indigo-500/30',
    },
    {
      key: 'researchCenter',
      to: '/research-center',
      info: t.modules.researchCenter,
      icon: <Microscope className="h-5 w-5" />,
      accent: 'text-amber-500 bg-amber-500/15 border-amber-500/30',
    },
  ];

  const archItems = [
    {
      icon: <Gauge className="h-5 w-5 text-amber-500" />,
      title: t.home.archItem1Title,
      desc: t.home.archItem1Desc,
    },
    {
      icon: <Box className="h-5 w-5 text-cyan-500" />,
      title: t.home.archItem2Title,
      desc: t.home.archItem2Desc,
    },
    {
      icon: <Cpu className="h-5 w-5 text-indigo-500" />,
      title: t.home.archItem3Title,
      desc: t.home.archItem3Desc,
    },
    {
      icon: <Globe2 className="h-5 w-5 text-emerald-500" />,
      title: t.home.archItem4Title,
      desc: t.home.archItem4Desc,
    },
  ];

  return (
    <div className="space-y-10 pb-8">
      {/* Interactive Hero + Live Engineering Mini-Simulator */}
      <section className="grid gap-6 lg:grid-cols-12 lg:items-stretch">
        <div className="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm lg:col-span-7 lg:p-8 dark:border-slate-800 dark:bg-slate-900/90">
          <div>
            <span className="inline-flex items-center gap-2 rounded-full border border-amber-500/30 bg-amber-500/10 px-3 py-1 text-xs font-semibold text-amber-700 dark:text-amber-300">
              <Zap className="h-3.5 w-3.5" />
              {t.home.heroBadge}
            </span>
            <h1 className="mt-4 text-3xl font-extrabold tracking-tight text-slate-900 sm:text-4xl dark:text-white">
              {t.home.heroTitle}
            </h1>
            <p className="mt-4 text-base leading-relaxed text-slate-600 dark:text-slate-300">
              {t.home.heroSubtitle}
            </p>
          </div>

          <div className="mt-8 flex flex-wrap items-center gap-3">
            {isAuthenticated ? (
              <Link
                to="/dashboard"
                className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition-colors hover:bg-amber-400"
              >
                <span>{t.home.ctaDashboard}</span>
                <ArrowRight className="h-4 w-4" />
              </Link>
            ) : (
              <Link
                to="/register"
                className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition-colors hover:bg-amber-400"
              >
                <span>{t.home.ctaRegister}</span>
                <ArrowRight className="h-4 w-4" />
              </Link>
            )}

            <Link
              to="/lab3d"
              className="inline-flex items-center gap-2 rounded-xl border border-cyan-500/40 bg-cyan-500/10 px-4 py-2.5 text-sm font-semibold text-cyan-700 transition-colors hover:bg-cyan-500/20 dark:text-cyan-300"
            >
              <Box className="h-4 w-4" />
              <span>{t.home.ctaLab3d}</span>
            </Link>

            <Link
              to="/ai-tutor"
              className="inline-flex items-center gap-2 rounded-xl border border-indigo-500/40 bg-indigo-500/10 px-4 py-2.5 text-sm font-semibold text-indigo-700 transition-colors hover:bg-indigo-500/20 dark:text-indigo-300"
            >
              <Bot className="h-4 w-4" />
              <span>{t.home.ctaAiTutor}</span>
            </Link>

            <Link
              to="/research-center"
              className="inline-flex items-center gap-2 rounded-xl border border-slate-300 bg-slate-100 px-4 py-2.5 text-sm font-semibold text-slate-800 transition-colors hover:border-amber-500/50 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-100"
            >
              <Microscope className="h-4 w-4 text-amber-500" />
              <span>{t.home.ctaResearch}</span>
            </Link>
          </div>
        </div>

        {/* Live Mini-Calculator Widget */}
        <div
          data-testid="home-quick-simulator"
          className="flex flex-col justify-between rounded-2xl border border-amber-500/30 bg-white/95 p-6 shadow-sm lg:col-span-5 dark:bg-slate-900/95"
        >
          <div>
            <div className="flex items-start justify-between gap-2">
              <div>
                <h2 className="text-base font-bold text-slate-900 dark:text-white">
                  {t.home.simulatorTitle}
                </h2>
                <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                  {t.home.simulatorSubtitle}
                </p>
              </div>
            </div>

            {/* Mode Switcher */}
            <div className="mt-4 grid grid-cols-2 gap-1.5 rounded-xl bg-slate-100 p-1 dark:bg-slate-800/80">
              <button
                type="button"
                onClick={() => setSimMode('thermal')}
                data-testid="sim-mode-thermal"
                className={`flex items-center justify-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors ${
                  simMode === 'thermal'
                    ? 'bg-amber-500 text-slate-950'
                    : 'text-slate-600 hover:text-slate-900 dark:text-slate-300 dark:hover:text-white'
                }`}
              >
                <Flame className="h-3.5 w-3.5" />
                <span>{t.home.simModeThermal}</span>
              </button>
              <button
                type="button"
                onClick={() => setSimMode('solar')}
                data-testid="sim-mode-solar"
                className={`flex items-center justify-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors ${
                  simMode === 'solar'
                    ? 'bg-amber-500 text-slate-950'
                    : 'text-slate-600 hover:text-slate-900 dark:text-slate-300 dark:hover:text-white'
                }`}
              >
                <Sun className="h-3.5 w-3.5" />
                <span>{t.home.simModeSolar}</span>
              </button>
            </div>

            {/* Interactive Sliders */}
            <div className="mt-5 space-y-4">
              {simMode === 'thermal' ? (
                <>
                  <EngineeringSlider
                    label={t.home.simSteamPressure}
                    value={steamPressure}
                    min={4}
                    max={24}
                    step={0.5}
                    unit="MPa"
                    onChange={setSteamPressure}
                    testId="sim-slider-pressure"
                  />
                  <EngineeringSlider
                    label={t.home.simSteamTemp}
                    value={steamTemp}
                    min={400}
                    max={600}
                    step={5}
                    unit="°C"
                    onChange={setSteamTemp}
                    testId="sim-slider-temp"
                  />
                </>
              ) : (
                <>
                  <EngineeringSlider
                    label={t.home.simSolarCapacity}
                    value={solarCapacity}
                    min={10}
                    max={500}
                    step={10}
                    unit="kWp"
                    onChange={setSolarCapacity}
                    testId="sim-slider-capacity"
                  />
                  <EngineeringSlider
                    label={t.home.simSunHours}
                    value={sunHours}
                    min={3.5}
                    max={6.2}
                    step={0.1}
                    unit="h/d"
                    onChange={setSunHours}
                    testId="sim-slider-psh"
                  />
                </>
              )}
            </div>

            {/* Live Computed KPIs */}
            <div className="mt-5 grid grid-cols-2 gap-3">
              <KpiCard
                label={t.home.simElectricalOutput}
                value={simMetrics.powerValue}
                unit={simMetrics.powerUnit}
                accent={simMode === 'thermal' ? 'orange' : 'yellow'}
                testId="sim-kpi-power"
              />
              <KpiCard
                label={t.home.simThermalEfficiency}
                value={simMetrics.efficiencyValue}
                unit={simMetrics.efficiencyUnit}
                accent="sky"
                testId="sim-kpi-efficiency"
              />
              <KpiCard
                label={t.home.simAnnualGeneration}
                value={simMetrics.annualValue}
                unit={simMetrics.annualUnit}
                accent="amber"
                testId="sim-kpi-annual"
              />
              <KpiCard
                label={t.home.simCo2Saved}
                value={simMetrics.co2Value}
                unit={simMetrics.co2Unit}
                accent="emerald"
                icon={<Leaf className="h-4 w-4" />}
                testId="sim-kpi-co2"
              />
            </div>
          </div>

          <Link
            to={simMetrics.targetRoute}
            className="mt-4 inline-flex items-center justify-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 text-xs font-semibold text-slate-700 transition-colors hover:border-amber-500/50 hover:text-amber-600 dark:border-slate-800 dark:bg-slate-800/60 dark:text-slate-200 dark:hover:text-amber-400"
          >
            <span>{t.home.simFullModuleLink}</span>
            <ArrowRight className="h-3.5 w-3.5" />
          </Link>
        </div>
      </section>

      {/* All 6 Engineering Modules + AI Research Center */}
      <section className="space-y-4">
        <div>
          <h2 className="text-xl font-bold text-slate-900 dark:text-white">
            {t.home.modulesSectionTitle}
          </h2>
          <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
            {t.home.modulesSectionSubtitle}
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
          {moduleCards.map((card) => (
            <Link
              key={card.key}
              to={card.to}
              data-testid={`module-card-${card.key}`}
              className="group flex flex-col justify-between rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm transition-all hover:-translate-y-0.5 hover:border-amber-500/50 hover:shadow-md dark:border-slate-800 dark:bg-slate-900/90"
            >
              <div>
                <div className="flex items-center justify-between gap-2">
                  <div
                    className={`flex h-10 w-10 items-center justify-center rounded-lg border ${card.accent}`}
                  >
                    {card.icon}
                  </div>
                  <span className="rounded-full bg-slate-100 px-2.5 py-0.5 font-mono text-[11px] font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-300">
                    {card.info.badge}
                  </span>
                </div>
                <h3 className="mt-4 text-base font-bold text-slate-900 group-hover:text-amber-600 dark:text-white dark:group-hover:text-amber-400">
                  {card.info.title}
                </h3>
                <p className="mt-1.5 text-xs leading-relaxed text-slate-600 dark:text-slate-400">
                  {card.info.description}
                </p>
              </div>

              <div className="mt-4 flex items-center gap-1 text-xs font-semibold text-amber-600 dark:text-amber-400">
                <span>{t.common.open}</span>
                <ArrowRight className="h-3.5 w-3.5 transition-transform group-hover:translate-x-0.5" />
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* Platform Architecture Highlights */}
      <section className="rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <h2 className="text-lg font-bold text-slate-900 dark:text-white">
          {t.home.architectureTitle}
        </h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          {t.home.architectureSubtitle}
        </p>

        <div className="mt-5 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {archItems.map((item, idx) => (
            <div
              key={idx}
              className="rounded-xl border border-slate-200 bg-slate-50/80 p-4 dark:border-slate-800 dark:bg-slate-950/60"
            >
              <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-white shadow-xs dark:bg-slate-900">
                {item.icon}
              </div>
              <h3 className="mt-3 text-sm font-semibold text-slate-900 dark:text-white">
                {item.title}
              </h3>
              <p className="mt-1 text-xs leading-relaxed text-slate-600 dark:text-slate-400">
                {item.desc}
              </p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
};
