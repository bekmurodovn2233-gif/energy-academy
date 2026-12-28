"""Electrical Power Engineering calculator: 3-phase power, cable sizing, PF & transformer."""

import math

from app.schemas.calculators import (
    ElectricalCalcRequest,
    ElectricalCharts,
    ElectricalOutputs,
    PowerFactorCurvePoint,
    TransformerEfficiencyPoint,
)

SQRT_3 = math.sqrt(3.0)

STANDARD_TRANSFORMER_KVA: tuple[float, ...] = (
    25.0,
    40.0,
    63.0,
    100.0,
    160.0,
    250.0,
    400.0,
    630.0,
    1000.0,
    1600.0,
    2500.0,
    4000.0,
    6300.0,
    10000.0,
    16000.0,
    25000.0,
    40000.0,
    63000.0,
    100000.0,
    250000.0,
    630000.0,
)

# IEC 60364-5-52 / PUE reference ampacity (A) for 3-phase multi-core cables at 70 C
# Tuple: (cross_section_mm2, copper_ampacity_a, aluminum_ampacity_a)
IEC_CABLE_TABLE: tuple[tuple[float, float, float], ...] = (
    (1.5, 18.0, 14.0),
    (2.5, 25.0, 19.0),
    (4.0, 34.0, 26.0),
    (6.0, 44.0, 34.0),
    (10.0, 61.0, 47.0),
    (16.0, 82.0, 63.0),
    (25.0, 108.0, 83.0),
    (35.0, 135.0, 104.0),
    (50.0, 168.0, 129.0),
    (70.0, 207.0, 160.0),
    (95.0, 250.0, 194.0),
    (120.0, 292.0, 226.0),
    (150.0, 335.0, 260.0),
    (185.0, 382.0, 297.0),
    (240.0, 453.0, 352.0),
    (300.0, 523.0, 406.0),
    (400.0, 610.0, 475.0),
    (500.0, 695.0, 540.0),
    (630.0, 785.0, 610.0),
)

# Conductor resistivity at 70 C operating temperature (Ohm * mm^2 / km)
RESISTIVITY_OHM_MM2_KM: dict[str, float] = {
    "copper": 22.5,
    "aluminum": 36.0,
}


def _select_transformer_kva(apparent_power_kva: float) -> float:
    """Auto-select smallest standard IEC transformer rating targeting <= 80% load."""
    target_kva = apparent_power_kva / 0.80
    for rating in STANDARD_TRANSFORMER_KVA:
        if rating >= target_kva:
            return rating
    return STANDARD_TRANSFORMER_KVA[-1]


def _compute_voltage_drop(
    *,
    line_current_a: float,
    line_length_km: float,
    voltage_kv: float,
    cos_phi: float,
    cable_mm2: float,
    parallel_count: int,
    conductor_material: str,
) -> tuple[float, float]:
    """Compute 3-phase line voltage drop (V and %)."""
    sin_phi = math.sqrt(max(0.0, 1.0 - cos_phi**2))
    r0_single = RESISTIVITY_OHM_MM2_KM[conductor_material] / cable_mm2
    x0_single = 0.35 if voltage_kv >= 35.0 else 0.08
    r0 = r0_single / parallel_count
    x0 = x0_single / parallel_count
    delta_u_v = SQRT_3 * line_current_a * line_length_km * (r0 * cos_phi + x0 * sin_phi)
    delta_u_pct = (delta_u_v / (1000.0 * voltage_kv)) * 100.0
    return delta_u_v, delta_u_pct


def _select_cable(
    *,
    line_current_a: float,
    line_length_km: float,
    voltage_kv: float,
    cos_phi: float,
    conductor_material: str,
    max_voltage_drop_pct: float,
) -> tuple[float, int, float, float, float]:
    """Select optimal IEC cable cross-section and parallel run count meeting ampacity & voltage drop."""
    required_ampacity = line_current_a * 1.10
    is_cu = conductor_material == "copper"

    # First try single cable run across standard IEC cross-sections
    best_ampacity_candidate: tuple[float, int, float, float, float] | None = None
    for mm2, cu_amp, al_amp in IEC_CABLE_TABLE:
        amp = cu_amp if is_cu else al_amp
        if amp >= required_ampacity:
            dv, dv_pct = _compute_voltage_drop(
                line_current_a=line_current_a,
                line_length_km=line_length_km,
                voltage_kv=voltage_kv,
                cos_phi=cos_phi,
                cable_mm2=mm2,
                parallel_count=1,
                conductor_material=conductor_material,
            )
            if best_ampacity_candidate is None:
                best_ampacity_candidate = (mm2, 1, amp, dv, dv_pct)
            if dv_pct <= max_voltage_drop_pct:
                return mm2, 1, amp, dv, dv_pct

    # If single run cannot satisfy ampacity or voltage drop, scale parallel runs on largest cable
    max_mm2, max_cu_amp, max_al_amp = IEC_CABLE_TABLE[-1]
    single_max_amp = max_cu_amp if is_cu else max_al_amp
    min_parallel = max(1, math.ceil(required_ampacity / single_max_amp))

    for n_par in range(min_parallel, min_parallel + 8):
        total_amp = n_par * single_max_amp
        dv, dv_pct = _compute_voltage_drop(
            line_current_a=line_current_a,
            line_length_km=line_length_km,
            voltage_kv=voltage_kv,
            cos_phi=cos_phi,
            cable_mm2=max_mm2,
            parallel_count=n_par,
            conductor_material=conductor_material,
        )
        if dv_pct <= max_voltage_drop_pct:
            return max_mm2, n_par, total_amp, dv, dv_pct

    # Fallback: return ampacity-compliant configuration even if line is too long for max voltage drop
    if best_ampacity_candidate is not None:
        return best_ampacity_candidate

    total_amp = min_parallel * single_max_amp
    dv, dv_pct = _compute_voltage_drop(
        line_current_a=line_current_a,
        line_length_km=line_length_km,
        voltage_kv=voltage_kv,
        cos_phi=cos_phi,
        cable_mm2=max_mm2,
        parallel_count=min_parallel,
        conductor_material=conductor_material,
    )
    return max_mm2, min_parallel, total_amp, dv, dv_pct


def calculate_electrical(req: ElectricalCalcRequest) -> tuple[ElectricalOutputs, ElectricalCharts]:
    """Compute 3-phase electrical parameters, cable sizing, PF compensation, and transformer curves."""
    p_kw = req.active_power_kw
    u_kv = req.voltage_kv
    cos1 = req.power_factor
    cos2 = req.target_power_factor

    sin1 = math.sqrt(max(0.0, 1.0 - cos1**2))
    tan1 = sin1 / cos1
    sin2 = math.sqrt(max(0.0, 1.0 - cos2**2))
    tan2 = sin2 / cos2

    apparent_power_kva = p_kw / cos1
    reactive_power_kvar = p_kw * tan1
    line_current_a = p_kw / (SQRT_3 * u_kv * cos1)

    cable_mm2, parallel_count, cable_ampacity_a, delta_u_v, delta_u_pct = _select_cable(
        line_current_a=line_current_a,
        line_length_km=req.line_length_km,
        voltage_kv=u_kv,
        cos_phi=cos1,
        conductor_material=req.conductor_material,
        max_voltage_drop_pct=req.max_voltage_drop_pct,
    )
    voltage_drop_compliant = delta_u_pct <= req.max_voltage_drop_pct

    capacitor_bank_kvar = max(0.0, p_kw * (tan1 - tan2))
    effective_target_cos = max(cos1, cos2)
    compensated_current_a = p_kw / (SQRT_3 * u_kv * effective_target_cos)

    # Transformer sizing & losses
    sn_kva = (
        req.transformer_rated_kva
        if req.transformer_rated_kva is not None
        else _select_transformer_kva(apparent_power_kva)
    )
    p0_kw = (
        req.transformer_no_load_loss_kw
        if req.transformer_no_load_loss_kw is not None
        else 0.002 * sn_kva
    )
    pk_kw = (
        req.transformer_load_loss_kw
        if req.transformer_load_loss_kw is not None
        else 0.011 * sn_kva
    )

    beta = apparent_power_kva / sn_kva
    copper_loss_kw = (beta**2) * pk_kw
    total_loss_kw = p0_kw + copper_loss_kw
    transformer_eff_pct = (p_kw / (p_kw + total_loss_kw)) * 100.0

    # Chart 1: Transformer efficiency curve (12 points: beta = 0.1 .. 1.2)
    tx_curve: list[TransformerEfficiencyPoint] = []
    for step in range(1, 13):
        b = step * 0.1
        p_at_b = b * sn_kva * cos1
        cu_loss_b = (b**2) * pk_kw
        tot_loss_b = p0_kw + cu_loss_b
        eff_b = (p_at_b / (p_at_b + tot_loss_b)) * 100.0 if (p_at_b + tot_loss_b) > 0 else 0.0
        tx_curve.append(
            TransformerEfficiencyPoint(
                load_pct=round(b * 100.0, 1),
                efficiency_pct=round(eff_b, 3),
                total_loss_kw=round(tot_loss_b, 3),
                core_loss_kw=round(p0_kw, 3),
                copper_loss_kw=round(cu_loss_b, 3),
            )
        )

    # Chart 2: Power factor sensitivity curve (9 points: 0.60 .. 1.00)
    pf_curve: list[PowerFactorCurvePoint] = []
    for pf in (0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00):
        s_pf = p_kw / pf
        i_pf = p_kw / (SQRT_3 * u_kv * pf)
        _, dv_pct_pf = _compute_voltage_drop(
            line_current_a=i_pf,
            line_length_km=req.line_length_km,
            voltage_kv=u_kv,
            cos_phi=pf,
            cable_mm2=cable_mm2,
            parallel_count=parallel_count,
            conductor_material=req.conductor_material,
        )
        pf_curve.append(
            PowerFactorCurvePoint(
                power_factor=pf,
                line_current_a=round(i_pf, 2),
                apparent_power_kva=round(s_pf, 2),
                voltage_drop_pct=round(dv_pct_pf, 3),
            )
        )

    outputs = ElectricalOutputs(
        apparent_power_kva=round(apparent_power_kva, 3),
        reactive_power_kvar=round(reactive_power_kvar, 3),
        line_current_a=round(line_current_a, 2),
        recommended_cable_mm2=cable_mm2,
        parallel_cables_count=parallel_count,
        cable_ampacity_a=round(cable_ampacity_a, 1),
        voltage_drop_v=round(delta_u_v, 2),
        voltage_drop_pct=round(delta_u_pct, 3),
        voltage_drop_compliant=voltage_drop_compliant,
        capacitor_bank_kvar=round(capacitor_bank_kvar, 2),
        compensated_current_a=round(compensated_current_a, 2),
        transformer_rated_kva=round(sn_kva, 1),
        transformer_loading_pct=round(beta * 100.0, 2),
        transformer_overload_warning=beta > 0.85,
        transformer_core_loss_kw=round(p0_kw, 3),
        transformer_copper_loss_kw=round(copper_loss_kw, 3),
        transformer_total_loss_kw=round(total_loss_kw, 3),
        transformer_efficiency_pct=round(transformer_eff_pct, 3),
    )
    charts = ElectricalCharts(
        transformer_efficiency_curve=tx_curve,
        power_factor_curve=pf_curve,
    )
    return outputs, charts
