/**
 * Pure TypeScript engineering physics kernel for the 3 Interactive 3D Laboratories.
 * Zero React/Three.js/DOM imports so every physical formula and invariant is 100% unit-testable.
 */

export type ThermalStatus = 'normal' | 'warning' | 'critical';
export type SubstationStatus = 'normal' | 'warning' | 'overload';

export interface ThermalLabParams {
  boilerPressureMpa: number; // 4.0 .. 24.0 MPa
  steamTempC: number; // 400 .. 600 °C
  fuelFlowKgS: number; // 4.0 .. 25.0 kg/s (natural gas equivalent LHV = 35 MJ/kg)
  ambientTempC: number; // -10 .. 45 °C
}

export interface ThermalLabTelemetry {
  turbineRpm: number;
  shaftPowerMw: number;
  thermalEfficiencyPct: number;
  boilerHeatRateMw: number;
  condenserLoadMw: number;
  specificFuelGPerKwh: number;
  thermalGlowIntensity: number; // clamped [0..1]
  status: ThermalStatus;
}

export const DEFAULT_THERMAL_PARAMS: ThermalLabParams = {
  boilerPressureMpa: 13.0,
  steamTempC: 540,
  fuelFlowKgS: 12.0,
  ambientTempC: 20,
};

export interface SolarLabParams {
  sunHour: number; // 6.0 .. 18.0 h
  panelTiltDeg: number; // 0 .. 60 deg
  irradianceWm2: number; // 100 .. 1100 W/m²
  ambientTempC: number; // -10 .. 50 °C
  trackingEnabled: boolean;
}

export interface SolarLabTelemetry {
  sunElevationDeg: number;
  effectiveTiltDeg: number;
  incidenceAngleDeg: number;
  effectiveIrradianceWm2: number;
  cellTempC: number;
  dcPowerKw: number;
  acPowerKw: number;
  inverterEfficiencyPct: number;
  dailyYieldKwh: number;
  sunPosition: [number, number, number];
}

export const DEFAULT_SOLAR_PARAMS: SolarLabParams = {
  sunHour: 12.0,
  panelTiltDeg: 35,
  irradianceWm2: 920,
  ambientTempC: 25,
  trackingEnabled: true,
};

export interface SubstationLabParams {
  loadFactorPct: number; // 0 .. 125 % of 40 MVA rated
  ambientTempC: number; // -10 .. 50 °C
  tapPosition: number; // -4 .. +4 steps (1.25% per step)
  coolingFansEnabled: boolean;
  breakerClosed: boolean;
}

export interface SubstationLabTelemetry {
  apparentPowerMva: number;
  activePowerMw: number;
  reactivePowerMvar: number;
  ironLossKw: number;
  copperLossKw: number;
  totalLossKw: number;
  efficiencyPct: number;
  oilTempC: number;
  hotSpotTempC: number;
  secondaryVoltageKv: number;
  coolingFanRpm: number;
  status: SubstationStatus;
}

export const DEFAULT_SUBSTATION_PARAMS: SubstationLabParams = {
  loadFactorPct: 75,
  ambientTempC: 25,
  tapPosition: 0,
  coolingFansEnabled: true,
  breakerClosed: true,
};

function clamp(value: number, min: number, max: number): number {
  if (Number.isNaN(value)) {
    return min;
  }
  return Math.min(max, Math.max(min, value));
}

function round(value: number, digits = 2): number {
  const factor = 10 ** digits;
  return Math.round(value * factor) / factor;
}

/**
 * Lab 1: Thermal Power Plant (Steam Boiler + Rankine Turbine + Condenser)
 */
export function computeThermalLab(params: ThermalLabParams): ThermalLabTelemetry {
  const pressure = clamp(params.boilerPressureMpa, 4.0, 24.0);
  const steamTemp = clamp(params.steamTempC, 400, 600);
  const fuelFlow = clamp(params.fuelFlowKgS, 4.0, 25.0);
  const ambient = clamp(params.ambientTempC, -10, 45);

  const lhvMjKg = 35.0;
  const boilerEff = 0.91;
  const fuelPowerMw = fuelFlow * lhvMjKg;
  const boilerHeatRateMw = fuelPowerMw * boilerEff;

  // Condenser temperature tracks cooling water / ambient temperature
  const condenserTempC = clamp(24.0 + ambient * 0.45, 22.0, 50.0);
  const tHotK = steamTemp + 273.15;
  const tColdK = condenserTempC + 273.15;
  const carnotEff = 1.0 - tColdK / tHotK;

  // Pressure gain factor calibrated to real subcritical/supercritical Rankine cycles
  const pressureFactor = 0.72 + 0.085 * Math.log(pressure + 1.0);
  const thermalEff = clamp(carnotEff * 0.68 * pressureFactor, 0.25, 0.48);

  // Separate Rankine cycle mechanical work from electrical generator losses
  const cycleWorkMw = boilerHeatRateMw * thermalEff;
  const mechGenEff = 0.965;
  const shaftPowerMw = cycleWorkMw * mechGenEff;
  // Condenser rejects only thermal cycle waste heat (Q_boiler - W_cycle), not generator electrical losses
  const condenserLoadMw = Math.max(0, boilerHeatRateMw - cycleWorkMw);

  const netPlantEff = shaftPowerMw / fuelPowerMw;
  const specificFuelGPerKwh = 122.833 / Math.max(0.1, netPlantEff);

  // 50 Hz 2-pole grid-synchronized steam turbine runs at nominal 3000 RPM (+/- 15 RPM governor droop)
  const loadRatio = clamp(shaftPowerMw / 160.0, 0.2, 1.35);
  const turbineRpm = clamp(3000 + (loadRatio - 1.0) * 18, 2985, 3015);

  // Normalized furnace thermal glow intensity [0..1]
  const tempNorm = (steamTemp - 400) / 200;
  const fuelNorm = (fuelFlow - 4) / 21;
  const thermalGlowIntensity = clamp(0.15 + 0.55 * tempNorm + 0.30 * fuelNorm, 0, 1);

  let status: ThermalStatus = 'normal';
  if (steamTemp >= 585 || pressure >= 22.0) {
    status = 'critical';
  } else if (steamTemp >= 560 || pressure >= 19.0) {
    status = 'warning';
  }

  return {
    turbineRpm: Math.round(turbineRpm),
    shaftPowerMw: round(shaftPowerMw, 2),
    thermalEfficiencyPct: round(thermalEff * 100, 2),
    boilerHeatRateMw: round(boilerHeatRateMw, 2),
    condenserLoadMw: round(condenserLoadMw, 2),
    specificFuelGPerKwh: round(specificFuelGPerKwh, 1),
    thermalGlowIntensity: round(thermalGlowIntensity, 3),
    status,
  };
}

/**
 * Lab 2: Solar PV Power Plant with 3D Single-Axis Solar Tracker
 */
export function computeSolarLab(params: SolarLabParams): SolarLabTelemetry {
  const sunHour = clamp(params.sunHour, 6.0, 18.0);
  const manualTilt = clamp(params.panelTiltDeg, 0, 60);
  const baseIrradiance = clamp(params.irradianceWm2, 100, 1100);
  const ambient = clamp(params.ambientTempC, -10, 50);

  // Hour angle: -90 deg at 06:00, 0 deg at 12:00, +90 deg at 18:00
  const hourFraction = (sunHour - 6.0) / 12.0; // 0..1
  const sunArcRad = hourFraction * Math.PI;
  const sunElevationDeg = clamp(Math.sin(sunArcRad) * 72.0, 2.0, 72.0);

  // Optimal panel tilt facing the sun; clamped to mechanical tracker limits [5..60 deg]
  const optimalTiltForSun = clamp(90.0 - sunElevationDeg, 5.0, 60.0);
  const effectiveTiltDeg = params.trackingEnabled ? optimalTiltForSun : manualTilt;

  // Incidence angle between sun rays and panel normal
  const sunZenithDeg = 90.0 - sunElevationDeg;
  const incidenceAngleDeg = params.trackingEnabled
    ? Math.abs(sunZenithDeg - effectiveTiltDeg) * 0.35
    : Math.abs(sunZenithDeg - effectiveTiltDeg);

  const cosIncidence = Math.max(0.05, Math.cos((incidenceAngleDeg * Math.PI) / 180));
  const airMassAttenuation = clamp(Math.sin((sunElevationDeg * Math.PI) / 180) * 1.15, 0.12, 1.0);
  const effectiveIrradianceWm2 = baseIrradiance * airMassAttenuation * cosIncidence;

  // NOCT cell temperature model
  const cellTempC = ambient + (effectiveIrradianceWm2 / 800.0) * (45.0 - 20.0);
  const tempCoeffPerC = -0.0038;
  const tempDerating = clamp(1.0 + tempCoeffPerC * (cellTempC - 25.0), 0.72, 1.12);

  // 60 kWp reference array (3 rows x 4 tables)
  const arrayRatedKwp = 60.0;
  const dcPowerKw = Math.max(0, arrayRatedKwp * (effectiveIrradianceWm2 / 1000.0) * tempDerating);

  // Inverter efficiency curve peaks around 97.6%
  const loadFrac = clamp(dcPowerKw / arrayRatedKwp, 0.0, 1.1);
  const inverterEff = loadFrac < 0.05 ? 0.90 : clamp(0.955 + 0.023 * Math.sin(loadFrac * Math.PI * 0.85), 0.92, 0.98);
  const acPowerKw = dcPowerKw * inverterEff;

  // Estimated daily yield (tracking adds ~22% daily energy)
  const trackingBoost = params.trackingEnabled ? 1.22 : 1.0;
  const dailyYieldKwh = arrayRatedKwp * (baseIrradiance / 1000.0) * 5.1 * 0.81 * trackingBoost;

  // Sun 3D position on sky semicircle (radius = 14)
  const radius = 14.0;
  const sunX = -Math.cos(sunArcRad) * radius;
  const sunY = Math.max(1.2, Math.sin(sunArcRad) * radius * 0.85);
  const sunZ = -4.0;

  return {
    sunElevationDeg: round(sunElevationDeg, 1),
    effectiveTiltDeg: round(effectiveTiltDeg, 1),
    incidenceAngleDeg: round(incidenceAngleDeg, 1),
    effectiveIrradianceWm2: round(effectiveIrradianceWm2, 1),
    cellTempC: round(cellTempC, 1),
    dcPowerKw: round(dcPowerKw, 2),
    acPowerKw: round(acPowerKw, 2),
    inverterEfficiencyPct: round(inverterEff * 100, 2),
    dailyYieldKwh: round(dailyYieldKwh, 1),
    sunPosition: [round(sunX, 2), round(sunY, 2), sunZ],
  };
}

/**
 * Lab 3: 110/10 kV Electrical Power Substation (40 MVA Oil-Immersed Transformer)
 */
export function computeSubstationLab(params: SubstationLabParams): SubstationLabTelemetry {
  const loadPct = clamp(params.loadFactorPct, 0, 125);
  const ambient = clamp(params.ambientTempC, -10, 50);
  const tap = Math.round(clamp(params.tapPosition, -4, 4));
  const ratedMva = 40.0;
  const powerFactor = 0.90;

  // Secondary voltage regulated by OLTC tap changer (1.25% per step) minus load drop
  const tapAdjustment = 1.0 + tap * 0.0125;

  if (!params.breakerClosed) {
    return {
      apparentPowerMva: 0,
      activePowerMw: 0,
      reactivePowerMvar: 0,
      ironLossKw: 0,
      copperLossKw: 0,
      totalLossKw: 0,
      efficiencyPct: 0,
      oilTempC: round(ambient + 2.0, 1),
      hotSpotTempC: round(ambient + 3.0, 1),
      secondaryVoltageKv: 0,
      coolingFanRpm: 0,
      status: 'normal',
    };
  }

  const beta = loadPct / 100.0;
  const apparentPowerMva = ratedMva * beta;
  const activePowerMw = apparentPowerMva * powerFactor;
  const reactivePowerMvar = apparentPowerMva * Math.sqrt(1.0 - powerFactor * powerFactor);

  // Typical 40 MVA 110/10 kV transformer losses: P0 = 36 kW, Pk = 195 kW
  const ironLossKw = 36.0;
  const copperLossKw = 195.0 * beta * beta;
  const totalLossKw = ironLossKw + copperLossKw;

  const activeKw = activePowerMw * 1000.0;
  const efficiencyPct = activeKw > 0 ? (activeKw / (activeKw + totalLossKw)) * 100.0 : 0;

  // IEC 60076-7 thermal rise model:
  // Top-oil exponent x = 0.85, winding hot-spot gradient exponent y = 1.35 (ONAF/ONAN)
  const lossRatioR = 195.0 / 36.0;
  const ratedTopOilRise = params.coolingFansEnabled ? 42.0 : 58.0;
  const topOilRise = ratedTopOilRise * Math.pow((1.0 + lossRatioR * beta * beta) / (1.0 + lossRatioR), 0.85);
  const oilTempC = ambient + topOilRise;
  const ratedHotSpotGradient = params.coolingFansEnabled ? 18.0 : 24.0;
  const hotSpotTempC = oilTempC + ratedHotSpotGradient * Math.pow(beta, 1.35);

  // Secondary bus voltage with small impedance drop under load
  const voltageDropFactor = 1.0 - 0.025 * beta;
  const secondaryVoltageKv = 10.0 * tapAdjustment * voltageDropFactor;

  const coolingFanRpm = params.coolingFansEnabled
    ? Math.round(clamp(500 + (oilTempC - 30) * 18, 500, 1800))
    : 0;

  let status: SubstationStatus = 'normal';
  if (loadPct > 95 || hotSpotTempC >= 105 || oilTempC >= 88) {
    status = 'overload';
  } else if (loadPct >= 80 || hotSpotTempC >= 88 || oilTempC >= 72) {
    status = 'warning';
  }

  return {
    apparentPowerMva: round(apparentPowerMva, 2),
    activePowerMw: round(activePowerMw, 2),
    reactivePowerMvar: round(reactivePowerMvar, 2),
    ironLossKw: round(ironLossKw, 1),
    copperLossKw: round(copperLossKw, 1),
    totalLossKw: round(totalLossKw, 1),
    efficiencyPct: round(efficiencyPct, 2),
    oilTempC: round(oilTempC, 1),
    hotSpotTempC: round(hotSpotTempC, 1),
    secondaryVoltageKv: round(secondaryVoltageKv, 2),
    coolingFanRpm,
    status,
  };
}
