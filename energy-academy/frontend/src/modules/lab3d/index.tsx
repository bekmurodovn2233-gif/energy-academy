import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Activity,
  Box,
  Camera,
  ChevronLeft,
  ChevronRight,
  Cpu,
  Flame,
  FolderOpen,
  Gauge,
  Info,
  RotateCcw,
  Save,
  Sun,
  Thermometer,
  Trash2,
  X,
  Zap,
  ZoomIn,
} from 'lucide-react';
import { labsApi, type LabSession, type LabType } from '../../api/labs';
import { extractApiError } from '../../api/client';
import { AlertBanner } from '../../components/ui/AlertBanner';
import { EngineeringSlider } from '../../components/ui/EngineeringSlider';
import { KpiCard } from '../../components/ui/KpiCard';
import { ModuleTabs } from '../../components/ui/ModuleTabs';
import { useToast } from '../../components/ui/ToastProvider';
import { useAuth } from '../../context/AuthContext';
import { useI18n } from '../../i18n/I18nContext';
import { GALLERY_UI_COPY, LAB_GALLERY_ITEMS } from './galleryData';
import { LAB3D_COPY } from './i18n';
import { LabCanvasShell } from './LabCanvasShell';
import {
  computeSolarLab,
  computeSubstationLab,
  computeThermalLab,
  DEFAULT_SOLAR_PARAMS,
  DEFAULT_SUBSTATION_PARAMS,
  DEFAULT_THERMAL_PARAMS,
  type SolarLabParams,
  type SubstationLabParams,
  type ThermalLabParams,
} from './physics';
import { SolarTrackerScene } from './SolarTrackerScene';
import { SubstationScene } from './SubstationScene';
import { ThermalTurbineScene } from './ThermalTurbineScene';

const LAB_COMPONENTS: Record<LabType, string[]> = {
  thermal_turbine: ['boiler', 'steam_turbine', 'generator', 'condenser'],
  solar_tracker: ['sun_source', 'pv_array', 'inverter'],
  substation_110kv: ['power_transformer', 'cooling_radiators', 'circuit_breaker', 'hv_busbars'],
};

/**
 * Safely merges saved session parameters onto defaults, validating every numeric/boolean
 * field so external or partial API payloads can never introduce NaN into sliders or physics.
 */
function mergeTypedParams<T extends object>(defaults: T, incoming: Record<string, unknown>): T {
  const defaultsRecord = defaults as Record<string, unknown>;
  const result: Record<string, unknown> = { ...defaultsRecord };
  for (const key of Object.keys(defaultsRecord)) {
    const defaultVal = defaultsRecord[key];
    const candidate = incoming[key];
    if (typeof defaultVal === 'number' && typeof candidate === 'number' && Number.isFinite(candidate)) {
      result[key] = candidate;
    } else if (typeof defaultVal === 'boolean' && typeof candidate === 'boolean') {
      result[key] = candidate;
    }
  }
  return result as T;
}

const Lab3DPage: React.FC = () => {
  const { lang, t } = useI18n();
  const { isAuthenticated, isLoading: authLoading } = useAuth();
  const toast = useToast();
  const copy = LAB3D_COPY[lang];

  const [activeLab, setActiveLab] = useState<LabType>('thermal_turbine');
  const [thermalParams, setThermalParams] = useState<ThermalLabParams>(DEFAULT_THERMAL_PARAMS);
  const [solarParams, setSolarParams] = useState<SolarLabParams>(DEFAULT_SOLAR_PARAMS);
  const [substationParams, setSubstationParams] = useState<SubstationLabParams>(
    DEFAULT_SUBSTATION_PARAMS
  );
  const [selectedComponent, setSelectedComponent] = useState<string | null>(null);
  const [lightboxIndex, setLightboxIndex] = useState<number | null>(null);

  const [sessionTitle, setSessionTitle] = useState('');
  const [sessions, setSessions] = useState<LabSession[]>([]);
  const [loadingSessions, setLoadingSessions] = useState(false);
  const [saving, setSaving] = useState(false);
  const [deletingId, setDeletingId] = useState<string | null>(null);
  const [sessionError, setSessionError] = useState<string | null>(null);

  const galleryItems = LAB_GALLERY_ITEMS[activeLab];
  const galleryUi = GALLERY_UI_COPY[lang] ?? GALLERY_UI_COPY.uz;

  useEffect(() => {
    if (lightboxIndex === null) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setLightboxIndex(null);
      } else if (e.key === 'ArrowRight') {
        setLightboxIndex((idx) => (idx === null ? null : (idx + 1) % galleryItems.length));
      } else if (e.key === 'ArrowLeft') {
        setLightboxIndex((idx) =>
          idx === null ? null : (idx - 1 + galleryItems.length) % galleryItems.length
        );
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [lightboxIndex, galleryItems.length]);

  const thermalTelemetry = useMemo(() => computeThermalLab(thermalParams), [thermalParams]);
  const solarTelemetry = useMemo(() => computeSolarLab(solarParams), [solarParams]);
  const substationTelemetry = useMemo(
    () => computeSubstationLab(substationParams),
    [substationParams]
  );

  const loadSessions = useCallback(
    async (lab: LabType) => {
      if (!isAuthenticated) {
        setSessions([]);
        return;
      }
      setLoadingSessions(true);
      setSessionError(null);
      try {
        const res = await labsApi.listSessions({ lab_type: lab, limit: 20 });
        setSessions(res.items);
      } catch (err) {
        setSessionError(extractApiError(err, t.errors.generic));
      } finally {
        setLoadingSessions(false);
      }
    },
    [isAuthenticated, t.errors.generic]
  );

  useEffect(() => {
    if (!authLoading && isAuthenticated) {
      void loadSessions(activeLab);
    } else if (!authLoading && !isAuthenticated) {
      setSessions([]);
    }
  }, [activeLab, authLoading, isAuthenticated, loadSessions]);

  const handleLabChange = (nextLab: LabType) => {
    setActiveLab(nextLab);
    setSelectedComponent(null);
    setLightboxIndex(null);
  };

  const handleResetParams = () => {
    if (activeLab === 'thermal_turbine') {
      setThermalParams(DEFAULT_THERMAL_PARAMS);
    } else if (activeLab === 'solar_tracker') {
      setSolarParams(DEFAULT_SOLAR_PARAMS);
    } else {
      setSubstationParams(DEFAULT_SUBSTATION_PARAMS);
    }
  };

  const handleSaveSession = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAuthenticated || saving) return;

    const parameters: Record<string, unknown> =
      activeLab === 'thermal_turbine'
        ? { ...thermalParams }
        : activeLab === 'solar_tracker'
          ? { ...solarParams }
          : { ...substationParams };

    const telemetry: Record<string, unknown> =
      activeLab === 'thermal_turbine'
        ? { ...thermalTelemetry }
        : activeLab === 'solar_tracker'
          ? { ...solarTelemetry }
          : { ...substationTelemetry };

    setSaving(true);
    setSessionError(null);
    try {
      const created = await labsApi.createSession({
        lab_type: activeLab,
        title: sessionTitle.trim() || copy.tabs[activeLab],
        parameters,
        telemetry,
      });
      setSessions((prev) => [created, ...prev]);
      setSessionTitle('');
      toast.success(copy.savedSuccess);
    } catch (err) {
      const msg = extractApiError(err, t.errors.generic);
      setSessionError(msg);
      toast.error(msg);
    } finally {
      setSaving(false);
    }
  };

  const handleLoadSession = (session: LabSession) => {
    const raw = session.parameters || {};
    if (session.lab_type === 'thermal_turbine') {
      setThermalParams(mergeTypedParams(DEFAULT_THERMAL_PARAMS, raw));
    } else if (session.lab_type === 'solar_tracker') {
      setSolarParams(mergeTypedParams(DEFAULT_SOLAR_PARAMS, raw));
    } else if (session.lab_type === 'substation_110kv') {
      setSubstationParams(mergeTypedParams(DEFAULT_SUBSTATION_PARAMS, raw));
    }
    toast.info(copy.loadedSuccess);
  };

  const handleDeleteSession = async (sessionId: string) => {
    if (deletingId) return;
    setDeletingId(sessionId);
    setSessionError(null);
    try {
      await labsApi.deleteSession(sessionId);
      setSessions((prev) => prev.filter((s) => s.id !== sessionId));
      toast.success(copy.deletedSuccess);
    } catch (err) {
      const msg = extractApiError(err, t.errors.generic);
      setSessionError(msg);
      toast.error(msg);
    } finally {
      setDeletingId(null);
    }
  };

  const statusBadge = (() => {
    if (activeLab === 'thermal_turbine') {
      if (thermalTelemetry.status === 'critical') {
        return { label: copy.statusCritical, variant: 'overload' as const };
      }
      if (thermalTelemetry.status === 'warning') {
        return { label: copy.statusWarning, variant: 'warning' as const };
      }
      return { label: copy.statusNormal, variant: 'normal' as const };
    }
    if (activeLab === 'substation_110kv') {
      if (substationTelemetry.status === 'overload') {
        return { label: copy.statusOverload, variant: 'overload' as const };
      }
      if (substationTelemetry.status === 'warning') {
        return { label: copy.statusWarning, variant: 'warning' as const };
      }
      return { label: copy.statusNormal, variant: 'normal' as const };
    }
    return { label: copy.statusNormal, variant: 'normal' as const };
  })();

  const telemetryCards = (
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-3" data-testid="lab3d-telemetry-grid">
      {activeLab === 'thermal_turbine' && (
        <>
          <KpiCard
            label={copy.thermal.turbineRpm}
            value={thermalTelemetry.turbineRpm}
            unit="RPM"
            accent="amber"
            icon={<Gauge className="h-4 w-4" />}
            badge={statusBadge.label}
            badgeVariant={statusBadge.variant}
            testId="kpi-thermal-rpm"
          />
          <KpiCard
            label={copy.thermal.shaftPower}
            value={thermalTelemetry.shaftPowerMw.toFixed(2)}
            unit="MW"
            accent="orange"
            icon={<Zap className="h-4 w-4" />}
            testId="kpi-thermal-power"
          />
          <KpiCard
            label={copy.thermal.thermalEff}
            value={thermalTelemetry.thermalEfficiencyPct.toFixed(2)}
            unit="%"
            accent="emerald"
            icon={<Activity className="h-4 w-4" />}
            testId="kpi-thermal-eff"
          />
          <KpiCard
            label={copy.thermal.boilerHeat}
            value={thermalTelemetry.boilerHeatRateMw.toFixed(1)}
            unit="MWth"
            accent="rose"
            icon={<Flame className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.thermal.condenserLoad}
            value={thermalTelemetry.condenserLoadMw.toFixed(1)}
            unit="MWth"
            accent="sky"
            icon={<Thermometer className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.thermal.specificFuel}
            value={thermalTelemetry.specificFuelGPerKwh.toFixed(1)}
            unit="g/kWh"
            accent="cyan"
            icon={<Cpu className="h-4 w-4" />}
          />
        </>
      )}

      {activeLab === 'solar_tracker' && (
        <>
          <KpiCard
            label={copy.solar.acPower}
            value={solarTelemetry.acPowerKw.toFixed(2)}
            unit="kW"
            accent="yellow"
            icon={<Zap className="h-4 w-4" />}
            testId="kpi-solar-ac"
          />
          <KpiCard
            label={copy.solar.dcPower}
            value={solarTelemetry.dcPowerKw.toFixed(2)}
            unit="kW"
            accent="amber"
            icon={<Sun className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.solar.effectiveIrradiance}
            value={solarTelemetry.effectiveIrradianceWm2.toFixed(1)}
            unit="W/m²"
            accent="orange"
            icon={<Activity className="h-4 w-4" />}
            testId="kpi-solar-irradiance"
          />
          <KpiCard
            label={copy.solar.sunElevation}
            value={solarTelemetry.sunElevationDeg.toFixed(1)}
            unit="°"
            accent="sky"
            icon={<Gauge className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.solar.cellTemp}
            value={solarTelemetry.cellTempC.toFixed(1)}
            unit="°C"
            accent="rose"
            icon={<Thermometer className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.solar.dailyYield}
            value={solarTelemetry.dailyYieldKwh.toFixed(1)}
            unit="kWh"
            accent="emerald"
            icon={<Cpu className="h-4 w-4" />}
          />
        </>
      )}

      {activeLab === 'substation_110kv' && (
        <>
          <KpiCard
            label={copy.substation.apparentPower}
            value={substationTelemetry.apparentPowerMva.toFixed(2)}
            unit="MVA"
            accent="indigo"
            icon={<Zap className="h-4 w-4" />}
            badge={statusBadge.label}
            badgeVariant={statusBadge.variant}
            testId="kpi-substation-mva"
          />
          <KpiCard
            label={copy.substation.activePower}
            value={substationTelemetry.activePowerMw.toFixed(2)}
            unit="MW"
            accent="cyan"
            icon={<Activity className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.substation.totalLosses}
            value={substationTelemetry.totalLossKw.toFixed(1)}
            unit="kW"
            accent="amber"
            icon={<Flame className="h-4 w-4" />}
          />
          <KpiCard
            label={copy.substation.oilTemp}
            value={substationTelemetry.oilTempC.toFixed(1)}
            unit="°C"
            accent="orange"
            icon={<Thermometer className="h-4 w-4" />}
            testId="kpi-substation-oil"
          />
          <KpiCard
            label={copy.substation.secondaryVoltage}
            value={substationTelemetry.secondaryVoltageKv.toFixed(2)}
            unit="kV"
            accent="emerald"
            icon={<Gauge className="h-4 w-4" />}
            testId="kpi-substation-voltage"
          />
          <KpiCard
            label={copy.substation.fanRpm}
            value={substationTelemetry.coolingFanRpm}
            unit="RPM"
            accent="sky"
            icon={<Cpu className="h-4 w-4" />}
          />
        </>
      )}
    </div>
  );

  const activeComponentIds = LAB_COMPONENTS[activeLab];
  const inspectedCopy = selectedComponent ? copy.components[selectedComponent] : null;

  return (
    <div className="space-y-6" data-testid="lab3d-page">
      {/* Page Header */}
      <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div className="flex items-start gap-3">
          <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-cyan-500 to-indigo-600 text-white shadow-lg shadow-cyan-500/20">
            <Box className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">
              {t.modules.lab3d.title}
            </h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">
              {t.modules.lab3d.description}
            </p>
          </div>
        </div>
        <span className="inline-flex items-center self-start rounded-full border border-cyan-500/30 bg-cyan-500/10 px-3 py-1 text-xs font-semibold text-cyan-700 dark:text-cyan-300">
          {t.modules.lab3d.badge}
        </span>
      </div>

      {/* 3-Lab Switcher */}
      <ModuleTabs<LabType>
        activeTab={activeLab}
        onChange={handleLabChange}
        tabs={[
          { id: 'thermal_turbine', label: copy.tabs.thermal_turbine, icon: <Flame className="h-4 w-4" /> },
          { id: 'solar_tracker', label: copy.tabs.solar_tracker, icon: <Sun className="h-4 w-4" /> },
          { id: 'substation_110kv', label: copy.tabs.substation_110kv, icon: <Zap className="h-4 w-4" /> },
        ]}
      />

      {activeLab === 'substation_110kv' && !substationParams.breakerClosed && (
        <AlertBanner variant="warning" message={copy.substation.breakerOpenBanner} />
      )}

      {/* Main Responsive Workspace */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* Left/Center: 3D Viewport + Live Telemetry + Component Inspector */}
        <div className="space-y-5 lg:col-span-8">
          <LabCanvasShell resetCameraLabel={copy.resetCamera} telemetryFallback={telemetryCards}>
            {activeLab === 'thermal_turbine' && (
              <ThermalTurbineScene
                telemetry={thermalTelemetry}
                selectedComponent={selectedComponent}
                onSelectComponent={setSelectedComponent}
              />
            )}
            {activeLab === 'solar_tracker' && (
              <SolarTrackerScene
                params={solarParams}
                telemetry={solarTelemetry}
                selectedComponent={selectedComponent}
                onSelectComponent={setSelectedComponent}
              />
            )}
            {activeLab === 'substation_110kv' && (
              <SubstationScene
                params={substationParams}
                telemetry={substationTelemetry}
                selectedComponent={selectedComponent}
                onSelectComponent={setSelectedComponent}
              />
            )}
          </LabCanvasShell>

          {/* Live SCADA Telemetry */}
          <section className="space-y-3">
            <h2 className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              <Activity className="h-4 w-4 text-cyan-500" />
              {copy.telemetryTitle}
            </h2>
            {telemetryCards}
          </section>

          {/* 3D Component Inspector with Accessible Quick-Select Pills */}
          <section
            className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/70"
            data-testid="lab3d-inspector"
          >
            <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
              <h2 className="flex items-center gap-2 text-sm font-semibold text-slate-900 dark:text-white">
                <Info className="h-4 w-4 text-cyan-500" />
                {copy.inspectorTitle}
              </h2>
              <div className="flex flex-wrap gap-1.5">
                {activeComponentIds.map((compId) => {
                  const compSpec = copy.components[compId];
                  const isActive = selectedComponent === compId;
                  return (
                    <button
                      key={compId}
                      type="button"
                      data-testid={`inspect-btn-${compId}`}
                      onClick={() => setSelectedComponent(compId)}
                      className={`rounded-lg border px-2.5 py-1 text-xs font-medium transition-colors ${
                        isActive
                          ? 'border-cyan-500 bg-cyan-500/15 text-cyan-700 dark:text-cyan-300'
                          : 'border-slate-200 bg-slate-50 text-slate-600 hover:border-slate-300 dark:border-slate-700 dark:bg-slate-800/70 dark:text-slate-300'
                      }`}
                    >
                      {compSpec?.name ?? compId}
                    </button>
                  );
                })}
              </div>
            </div>

            {inspectedCopy ? (
              <div className="space-y-2.5" data-testid="inspector-detail">
                <h3 className="text-base font-semibold text-slate-900 dark:text-white">
                  {inspectedCopy.name}
                </h3>
                <p className="text-sm text-slate-600 dark:text-slate-300">{inspectedCopy.role}</p>
                <div className="rounded-lg border border-cyan-500/20 bg-slate-950 px-3.5 py-2 font-mono text-xs text-cyan-300">
                  {inspectedCopy.equation}
                </div>
              </div>
            ) : (
              <p className="text-sm text-slate-500 dark:text-slate-400">{copy.inspectorHint}</p>
            )}
          </section>
        </div>

        {/* Right Sidebar: Controls + Session Persistence */}
        <div className="space-y-5 lg:col-span-4">
          {/* Simulation Controls Card */}
          <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/70">
            <div className="mb-4 flex items-center justify-between">
              <h2 className="text-sm font-semibold text-slate-900 dark:text-white">
                {copy.controlsTitle}
              </h2>
              <button
                type="button"
                onClick={handleResetParams}
                data-testid="reset-params-btn"
                className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1 text-xs font-medium text-slate-600 transition-colors hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
              >
                <RotateCcw className="h-3.5 w-3.5" />
                {copy.resetParams}
              </button>
            </div>

            <div className="space-y-4">
              {activeLab === 'thermal_turbine' && (
                <>
                  <EngineeringSlider
                    label={copy.thermal.boilerPressure}
                    value={thermalParams.boilerPressureMpa}
                    min={4}
                    max={24}
                    step={0.5}
                    unit="MPa"
                    testId="slider-boiler-pressure"
                    onChange={(v) => setThermalParams((p) => ({ ...p, boilerPressureMpa: v }))}
                  />
                  <EngineeringSlider
                    label={copy.thermal.steamTemp}
                    value={thermalParams.steamTempC}
                    min={400}
                    max={600}
                    step={5}
                    unit="°C"
                    testId="slider-steam-temp"
                    onChange={(v) => setThermalParams((p) => ({ ...p, steamTempC: v }))}
                  />
                  <EngineeringSlider
                    label={copy.thermal.fuelFlow}
                    value={thermalParams.fuelFlowKgS}
                    min={4}
                    max={25}
                    step={0.5}
                    unit="kg/s"
                    testId="slider-fuel-flow"
                    onChange={(v) => setThermalParams((p) => ({ ...p, fuelFlowKgS: v }))}
                  />
                  <EngineeringSlider
                    label={copy.thermal.ambientTemp}
                    value={thermalParams.ambientTempC}
                    min={-10}
                    max={45}
                    step={1}
                    unit="°C"
                    onChange={(v) => setThermalParams((p) => ({ ...p, ambientTempC: v }))}
                  />
                </>
              )}

              {activeLab === 'solar_tracker' && (
                <>
                  <EngineeringSlider
                    label={copy.solar.sunHour}
                    value={solarParams.sunHour}
                    min={6}
                    max={18}
                    step={0.5}
                    unit="h"
                    testId="slider-sun-hour"
                    onChange={(v) => setSolarParams((p) => ({ ...p, sunHour: v }))}
                  />
                  <EngineeringSlider
                    label={copy.solar.panelTilt}
                    value={solarParams.panelTiltDeg}
                    min={0}
                    max={60}
                    step={1}
                    unit="°"
                    disabled={solarParams.trackingEnabled}
                    onChange={(v) => setSolarParams((p) => ({ ...p, panelTiltDeg: v }))}
                  />
                  <EngineeringSlider
                    label={copy.solar.irradiance}
                    value={solarParams.irradianceWm2}
                    min={100}
                    max={1100}
                    step={10}
                    unit="W/m²"
                    onChange={(v) => setSolarParams((p) => ({ ...p, irradianceWm2: v }))}
                  />
                  <EngineeringSlider
                    label={copy.solar.ambientTemp}
                    value={solarParams.ambientTempC}
                    min={-10}
                    max={50}
                    step={1}
                    unit="°C"
                    onChange={(v) => setSolarParams((p) => ({ ...p, ambientTempC: v }))}
                  />
                  <label className="flex cursor-pointer items-center justify-between rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2.5 text-sm font-medium text-slate-700 dark:border-slate-800 dark:bg-slate-800/50 dark:text-slate-200">
                    <span>{copy.solar.autoTracker}</span>
                    <input
                      type="checkbox"
                      checked={solarParams.trackingEnabled}
                      onChange={(e) =>
                        setSolarParams((p) => ({ ...p, trackingEnabled: e.target.checked }))
                      }
                      className="h-4 w-4 accent-cyan-500"
                    />
                  </label>
                </>
              )}

              {activeLab === 'substation_110kv' && (
                <>
                  <EngineeringSlider
                    label={copy.substation.loadFactor}
                    value={substationParams.loadFactorPct}
                    min={0}
                    max={125}
                    step={5}
                    unit="%"
                    testId="slider-load-factor"
                    onChange={(v) => setSubstationParams((p) => ({ ...p, loadFactorPct: v }))}
                  />
                  <EngineeringSlider
                    label={copy.substation.ambientTemp}
                    value={substationParams.ambientTempC}
                    min={-10}
                    max={50}
                    step={1}
                    unit="°C"
                    onChange={(v) => setSubstationParams((p) => ({ ...p, ambientTempC: v }))}
                  />
                  <EngineeringSlider
                    label={copy.substation.tapPosition}
                    value={substationParams.tapPosition}
                    min={-4}
                    max={4}
                    step={1}
                    unit="step"
                    onChange={(v) => setSubstationParams((p) => ({ ...p, tapPosition: v }))}
                  />
                  <label className="flex cursor-pointer items-center justify-between rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2.5 text-sm font-medium text-slate-700 dark:border-slate-800 dark:bg-slate-800/50 dark:text-slate-200">
                    <span>{copy.substation.coolingFans}</span>
                    <input
                      type="checkbox"
                      checked={substationParams.coolingFansEnabled}
                      onChange={(e) =>
                        setSubstationParams((p) => ({ ...p, coolingFansEnabled: e.target.checked }))
                      }
                      className="h-4 w-4 accent-cyan-500"
                    />
                  </label>
                  <label className="flex cursor-pointer items-center justify-between rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2.5 text-sm font-medium text-slate-700 dark:border-slate-800 dark:bg-slate-800/50 dark:text-slate-200">
                    <span>{copy.substation.breakerClosed}</span>
                    <input
                      type="checkbox"
                      data-testid="toggle-breaker-closed"
                      checked={substationParams.breakerClosed}
                      onChange={(e) =>
                        setSubstationParams((p) => ({ ...p, breakerClosed: e.target.checked }))
                      }
                      className="h-4 w-4 accent-emerald-500"
                    />
                  </label>
                </>
              )}
            </div>
          </section>

          {/* Session Persistence Card */}
          <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/70">
            <h2 className="mb-3 flex items-center gap-2 text-sm font-semibold text-slate-900 dark:text-white">
              <FolderOpen className="h-4 w-4 text-cyan-500" />
              {copy.saveSessionTitle}
            </h2>

            {!isAuthenticated ? (
              <div className="space-y-3" data-testid="lab3d-guest-prompt">
                <AlertBanner variant="info" message={copy.loginPrompt} />
                <Link
                  to="/login"
                  className="inline-flex w-full items-center justify-center rounded-xl bg-cyan-600 px-4 py-2 text-sm font-semibold text-white transition-colors hover:bg-cyan-500"
                >
                  {t.nav.login}
                </Link>
              </div>
            ) : (
              <div className="space-y-4">
                <form onSubmit={handleSaveSession} className="space-y-2.5">
                  <input
                    type="text"
                    value={sessionTitle}
                    onChange={(e) => setSessionTitle(e.target.value)}
                    placeholder={copy.sessionNamePlaceholder}
                    data-testid="session-title-input"
                    className="w-full rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-cyan-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                  />
                  <button
                    type="submit"
                    disabled={saving}
                    data-testid="save-session-btn"
                    className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-cyan-600 to-indigo-600 px-4 py-2 text-sm font-semibold text-white shadow-sm transition-opacity hover:opacity-95 disabled:opacity-60"
                  >
                    <Save className="h-4 w-4" />
                    {saving ? copy.savingButton : copy.saveButton}
                  </button>
                </form>

                {sessionError && (
                  <AlertBanner
                    variant="error"
                    message={sessionError}
                    onDismiss={() => setSessionError(null)}
                  />
                )}

                <div className="border-t border-slate-200 pt-3 dark:border-slate-800">
                  <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                    {copy.savedSessionsTitle}
                  </h3>
                  {loadingSessions ? (
                    <p className="text-xs text-slate-500">{t.common.loading}</p>
                  ) : sessions.length === 0 ? (
                    <p className="text-xs text-slate-500 dark:text-slate-400">
                      {copy.noSavedSessions}
                    </p>
                  ) : (
                    <ul className="space-y-2" data-testid="saved-sessions-list">
                      {sessions.map((s) => (
                        <li
                          key={s.id}
                          className="flex items-center justify-between gap-2 rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-xs dark:border-slate-800 dark:bg-slate-950/60"
                        >
                          <div className="min-w-0">
                            <p className="truncate font-medium text-slate-800 dark:text-slate-200">
                              {s.title || s.notes || copy.tabs[s.lab_type]}
                            </p>
                            <p className="text-[11px] text-slate-500">
                              {new Date(s.created_at).toLocaleDateString()}
                            </p>
                          </div>
                          <div className="flex shrink-0 items-center gap-1.5">
                            <button
                              type="button"
                              onClick={() => handleLoadSession(s)}
                              data-testid={`load-session-${s.id}`}
                              className="rounded-lg border border-cyan-500/30 bg-cyan-500/10 px-2 py-1 font-medium text-cyan-700 hover:bg-cyan-500/20 dark:text-cyan-300"
                            >
                              {copy.loadButton}
                            </button>
                            <button
                              type="button"
                              onClick={() => void handleDeleteSession(s.id)}
                              disabled={deletingId === s.id}
                              data-testid={`delete-session-${s.id}`}
                              aria-label={t.common.delete}
                              className="rounded-lg p-1 text-slate-400 hover:bg-rose-500/10 hover:text-rose-500 disabled:opacity-50"
                            >
                              <Trash2 className="h-3.5 w-3.5" />
                            </button>
                          </div>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              </div>
            )}
          </section>
        </div>
      </div>

      {/* Real Plant & Equipment Photo Gallery */}
      <section
        className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/70 sm:p-6"
        data-testid="lab3d-photo-gallery"
      >
        <div className="mb-4 flex flex-col gap-1 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
              <Camera className="h-4.5 w-4.5 text-cyan-500" />
              {galleryUi.sectionTitle}
            </h2>
            <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
              {galleryUi.sectionSubtitle}
            </p>
          </div>
          <span className="inline-flex items-center self-start rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 font-mono text-[11px] font-semibold text-slate-600 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
            {galleryItems.length} HD
          </span>
        </div>

        <div
          className={`grid grid-cols-1 gap-4 sm:grid-cols-2 ${
            galleryItems.length === 4 ? 'xl:grid-cols-4' : 'lg:grid-cols-3'
          }`}
        >
          {galleryItems.map((item, idx) => (
            <button
              key={item.id}
              type="button"
              onClick={() => setLightboxIndex(idx)}
              className="group flex flex-col overflow-hidden rounded-xl border border-slate-200 bg-slate-50 text-left transition-all hover:-translate-y-0.5 hover:border-cyan-500/60 hover:shadow-md dark:border-slate-800 dark:bg-slate-950/60 dark:hover:border-cyan-500/50"
            >
              <div className="relative aspect-[16/10] w-full overflow-hidden bg-slate-200 dark:bg-slate-800">
                <img
                  src={item.src}
                  alt={item.title[lang] ?? item.title.uz}
                  loading="lazy"
                  className="h-full w-full object-cover transition-transform duration-300 group-hover:scale-105"
                />
                <span className="absolute left-2.5 top-2.5 rounded-md bg-slate-950/75 px-2 py-0.5 font-mono text-[10px] font-semibold text-cyan-300 backdrop-blur-xs">
                  {item.specBadge}
                </span>
                <span className="absolute right-2.5 bottom-2.5 inline-flex items-center gap-1 rounded-md bg-slate-950/75 px-2 py-1 text-[11px] font-medium text-white opacity-0 backdrop-blur-xs transition-opacity group-hover:opacity-100">
                  <ZoomIn className="h-3.5 w-3.5" />
                  {galleryUi.zoomHint}
                </span>
              </div>
              <div className="flex flex-1 flex-col p-3.5">
                <h3 className="text-sm font-semibold text-slate-900 dark:text-white">
                  {item.title[lang] ?? item.title.uz}
                </h3>
                <p className="mt-1 line-clamp-3 text-xs leading-relaxed text-slate-600 dark:text-slate-400">
                  {item.description[lang] ?? item.description.uz}
                </p>
              </div>
            </button>
          ))}
        </div>
      </section>

      {/* Full-Screen Gallery Lightbox */}
      {lightboxIndex !== null && galleryItems[lightboxIndex] && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/92 p-4 backdrop-blur-md sm:p-6"
          onClick={() => setLightboxIndex(null)}
          role="dialog"
          aria-modal="true"
          aria-label={galleryItems[lightboxIndex].title[lang] ?? galleryItems[lightboxIndex].title.uz}
        >
          <div
            className="relative flex max-h-[94vh] w-full max-w-5xl flex-col overflow-hidden rounded-2xl border border-slate-700/80 bg-slate-900 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Top bar */}
            <div className="flex items-center justify-between gap-3 border-b border-slate-800 px-4 py-3 sm:px-5">
              <div className="flex min-w-0 items-center gap-2.5">
                <span className="shrink-0 rounded-md bg-cyan-500/15 px-2 py-0.5 font-mono text-xs font-semibold text-cyan-300">
                  {galleryItems[lightboxIndex].specBadge}
                </span>
                <h3 className="truncate text-sm font-semibold text-white sm:text-base">
                  {galleryItems[lightboxIndex].title[lang] ?? galleryItems[lightboxIndex].title.uz}
                </h3>
              </div>
              <button
                type="button"
                onClick={() => setLightboxIndex(null)}
                aria-label={galleryUi.closeLabel}
                className="shrink-0 rounded-lg border border-slate-700 bg-slate-800 p-1.5 text-slate-300 transition hover:border-cyan-500 hover:text-white"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            {/* Image viewport with Prev/Next controls */}
            <div className="relative flex items-center justify-center bg-slate-950 px-2 py-3 sm:px-12">
              <button
                type="button"
                onClick={() =>
                  setLightboxIndex((idx) =>
                    idx === null ? null : (idx - 1 + galleryItems.length) % galleryItems.length
                  )
                }
                aria-label={galleryUi.prevLabel}
                className="absolute left-2 z-10 rounded-full border border-slate-700 bg-slate-900/85 p-2 text-slate-200 backdrop-blur transition hover:border-cyan-400 hover:text-white sm:left-3"
              >
                <ChevronLeft className="h-5 w-5" />
              </button>

              <img
                src={galleryItems[lightboxIndex].src}
                alt={galleryItems[lightboxIndex].title[lang] ?? galleryItems[lightboxIndex].title.uz}
                className="max-h-[70vh] w-auto max-w-full rounded-lg object-contain"
              />

              <button
                type="button"
                onClick={() =>
                  setLightboxIndex((idx) => (idx === null ? null : (idx + 1) % galleryItems.length))
                }
                aria-label={galleryUi.nextLabel}
                className="absolute right-2 z-10 rounded-full border border-slate-700 bg-slate-900/85 p-2 text-slate-200 backdrop-blur transition hover:border-cyan-400 hover:text-white sm:right-3"
              >
                <ChevronRight className="h-5 w-5" />
              </button>
            </div>

            {/* Caption footer */}
            <div className="flex flex-col gap-1 border-t border-slate-800 px-4 py-3 text-xs text-slate-300 sm:flex-row sm:items-center sm:justify-between sm:px-5 sm:text-sm">
              <p className="leading-relaxed">
                {galleryItems[lightboxIndex].description[lang] ??
                  galleryItems[lightboxIndex].description.uz}
              </p>
              <span className="shrink-0 font-mono text-xs text-slate-400">
                {lightboxIndex + 1} / {galleryItems.length}
              </span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Lab3DPage;
