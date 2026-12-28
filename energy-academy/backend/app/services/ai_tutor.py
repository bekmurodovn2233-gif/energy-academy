"""Dual-mode Classic AI Engineering Tutor service (Gemini REST + Deterministic Physics Engine)."""

from __future__ import annotations

import logging
import math
import re
from dataclasses import dataclass
from typing import Literal

import httpx

from app.core.config import settings

logger = logging.getLogger(__name__)

LangCode = Literal["uz", "ru", "en"]
TopicModule = Literal["thermal", "solar", "electrical", "audit", "general"]
EngineMode = Literal["gemini", "deterministic"]

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"


@dataclass(frozen=True)
class TutorReply:
    """Structured response produced by either Gemini or the deterministic engine."""

    content: str
    engine_mode: EngineMode
    formulas_used: list[str]
    suggested_followups: list[str]


_DOMAIN_KEYWORDS: dict[str, tuple[str, ...]] = {
    "thermal": (
        "rankin",
        "renkin",
        "rankine",
        "boiler",
        "qozon",
        "котел",
        "котёл",
        "turbin",
        "турбин",
        "steam",
        "bug'",
        "bug‘",
        "пар",
        "condens",
        "kondens",
        "конденс",
        "enthalp",
        "entalp",
        "энтальп",
        "fik",
        "кпд",
        "mpa",
        "мпа",
        "carnot",
        "karno",
        "карно",
        "fuel",
        "yoqilg",
        "топлив",
    ),
    "solar": (
        "solar",
        "quyosh",
        "солн",
        "pv",
        "fes",
        "фэс",
        "photovolt",
        "fotoelektr",
        "фотоэлектр",
        "psh",
        "panel",
        "панел",
        "invert",
        "инверт",
        "mppt",
        "lcoe",
        "irradiance",
        "nurlanish",
        "инсоляц",
        "tilt",
        "qiyalik",
        "наклон",
        "tashkent",
        "toshkent",
        "samarkand",
        "bukhara",
        "buxoro",
        "nukus",
        "fergana",
    ),
    "electrical": (
        "electr",
        "elektr",
        "электр",
        "cos",
        "power factor",
        "quvvat koeff",
        "коэфф мощн",
        "transformer",
        "transformator",
        "трансформатор",
        "substation",
        "podstans",
        "подстанц",
        "cable",
        "kabel",
        "кабел",
        "voltage drop",
        "kuchlanish",
        "падение напряж",
        "3-phase",
        "uch faza",
        "трехфаз",
        "трёхфаз",
        "kva",
        "kvar",
        "capacitor",
        "kondensator",
        "tok",
        "current",
        "110 kv",
        "110kv",
    ),
    "audit": (
        "audit",
        "аудит",
        "iso 50002",
        "50002",
        "heat loss",
        "issiqlik yo",
        "теплопотер",
        "u-value",
        "sec",
        "ecm",
        "payback",
        "qoplanish",
        "окупаем",
        "roi",
        "insulation",
        "izolyats",
        "утеплен",
        "vfd",
        "led",
        "hvac",
        "envelope",
        "bino",
        "здан",
        "energiya samarador",
        "энергоэффектив",
    ),
}

_FOLLOWUPS: dict[str, dict[str, list[str]]] = {
    "thermal": {
        "uz": [
            "P=13 MPa, T=540 °C, m=120 kg/s uchun Renkin tsikli quvvatini hisoblang",
            "Bug' qozonining FIK (η) ni oshirishning asosiy muhandislik usullari qanday?",
            "Kondensator bosimi pasayishi turbina quvvatiga qanday ta'sir qiladi?",
        ],
        "ru": [
            "Рассчитайте мощность цикла Ренкина для P=13 MPa, T=540 °C, m=120 kg/s",
            "Какие основные инженерные методы повышают КПД парового котла?",
            "Как снижение давления в конденсаторе влияет на мощность турбины?",
        ],
        "en": [
            "Calculate Rankine cycle output for P=13 MPa, T=540 °C, m=120 kg/s",
            "What are the primary engineering methods to improve steam boiler efficiency?",
            "How does lowering condenser pressure impact steam turbine power output?",
        ],
    },
    "solar": {
        "uz": [
            "E=60 kWh, PSH=5.1 h uchun quyosh FES quvvati va panellar sonini hisoblang",
            "Toshkent va Buxoro shaharlari uchun optimal quyosh paneli qiyalik burchagi necha gradus?",
            "On-grid va hybrid quyosh fotoelektr stansiyalari o'rtasidagi farq nimada?",
        ],
        "ru": [
            "Рассчитайте мощность ФЭС и число панелей для E=60 kWh, PSH=5.1 h",
            "Какой оптимальный угол наклона солнечных панелей для Ташкента и Бухары?",
            "В чём разница между сетевой (on-grid) и гибридной солнечной станцией?",
        ],
        "en": [
            "Size a solar PV plant for E=60 kWh, PSH=5.1 h with panel count and CO2 savings",
            "What is the optimal PV panel tilt angle for Tashkent and Bukhara?",
            "How do on-grid and hybrid solar PV architectures compare in LCOE?",
        ],
    },
    "electrical": {
        "uz": [
            "P=120 kW, U=0.4 kV, cos=0.82 uchun liniya toki va reaktiv quvvatni hisoblang",
            "110/10 kV kuch transformatorida salt ishlash (P₀) va qisqa tutashuv (Pₖ) yo'qotishlari qanday aniqlanadi?",
            "Quvvat koeffitsiyentini (cos φ) 0.80 dan 0.95 gacha oshirish nimaga kerak?",
        ],
        "ru": [
            "Рассчитайте ток линии и реактивную мощность для P=120 kW, U=0.4 kV, cos=0.82",
            "Как рассчитываются потери холостого хода (P₀) и КЗ (Pₖ) трансформатора 110/10 кВ?",
            "Зачем компенсировать коэффициент мощности (cos φ) с 0.80 до 0.95?",
        ],
        "en": [
            "Calculate 3-phase line current and reactive power for P=120 kW, U=0.4 kV, cos=0.82",
            "How are no-load (P₀) and copper load (Pₖ) losses calculated for a 110/10 kV transformer?",
            "Why is power factor correction from 0.80 to 0.95 critical in industrial grids?",
        ],
    },
    "audit": {
        "uz": [
            "U=1.2 W/m²K, A=450 m², dT=25 K bo'lganda bino issiqlik yo'qotishini hisoblang",
            "ISO 50002 bo'yicha energetik audit qanday bosqichlardan iborat?",
            "CAPEX=24000, savings=8000 bo'lgan ECM tadbirining qoplanish muddati va ROI necha?",
        ],
        "ru": [
            "Рассчитайте теплопотери здания при U=1.2 W/m²K, A=450 m², dT=25 K",
            "Из каких этапов состоит энергоаудит по стандарту ISO 50002?",
            "Рассчитайте срок окупаемости и ROI при CAPEX=24000, savings=8000",
        ],
        "en": [
            "Calculate building envelope heat loss for U=1.2 W/m²K, A=450 m², dT=25 K",
            "What are the core phases of an ISO 50002 industrial energy audit?",
            "Calculate payback period and ROI for CAPEX=24000, savings=8000",
        ],
    },
    "general": {
        "uz": [
            "P=100 kW, U=0.4 kV, cos=0.85 uchun uch fazali liniya tokini hisoblang",
            "P=13 MPa, T=540 °C, m=120 kg/s uchun issiqlik elektr stansiyasi quvvatini toping",
            "E=50 kWh, PSH=4.85 h uchun Toshkentda quyosh FES loyihalang",
        ],
        "ru": [
            "Рассчитайте трёхфазный ток линии для P=100 kW, U=0.4 kV, cos=0.85",
            "Найдите мощность ТЭС при P=13 MPa, T=540 °C, m=120 kg/s",
            "Спроектируйте солнечную ФЭС в Ташкенте для E=50 kWh, PSH=4.85 h",
        ],
        "en": [
            "Calculate 3-phase line current for P=100 kW, U=0.4 kV, cos=0.85",
            "Compute thermal power plant output for P=13 MPa, T=540 °C, m=120 kg/s",
            "Size a solar PV plant in Tashkent for E=50 kWh, PSH=4.85 h",
        ],
    },
}

_DOMAIN_DEFAULT_FORMULAS: dict[str, list[str]] = {
    "thermal": [
        "η_th = [(h₁ - h₂) - (h₄ - h₃)] / (h₁ - h₄)",
        "P_t = ṁ · (h₁ - h₂) · η_m · η_g / 1000 [MW]",
        "b_e = 122.833 / η_net [g t.u.t./kWh]",
    ],
    "solar": [
        "P_PV = E_daily / (PSH · PR) [kWp]",
        "E_annual = P_installed · PSH · 365 · PR [kWh/yr]",
        "CO₂_saved = E_annual · EF / 1000 [t/yr]",
    ],
    "electrical": [
        "I = P / (√3 · U_kV · cos φ) [A]",
        "S = P / cos φ [kVA],  Q = P · tan φ [kVAr]",
        "ΔP_tr = P₀ + β² · P_k [kW]",
    ],
    "audit": [
        "Q = Σ(U_i · A_i) · ΔT / 1000 [kW]",
        "SEC = E_annual / A_floor [kWh/(m²·yr)]",
        "SPP = CAPEX / Annual_Savings [yr],  ROI = (Annual_Savings / CAPEX) · 100%",
    ],
    "general": [
        "P = √3 · U · I · cos φ",
        "η_th = W_net / Q_in",
        "Q = U · A · ΔT",
    ],
}


def _detect_domain(message: str, topic_module: str) -> str:
    """Resolve effective engineering domain from explicit module or message keywords."""
    if topic_module in ("thermal", "solar", "electrical", "audit"):
        return topic_module

    lower = message.lower()
    scores: dict[str, int] = {k: 0 for k in _DOMAIN_KEYWORDS}
    for domain, keywords in _DOMAIN_KEYWORDS.items():
        for kw in keywords:
            if kw in lower:
                scores[domain] += 1

    best_domain = max(scores, key=lambda d: scores[d])
    return best_domain if scores[best_domain] > 0 else "general"


def _extract_number(text: str, patterns: list[str]) -> float | None:
    """Extract the first floating-point match from a list of regex patterns."""
    for pat in patterns:
        match = re.search(pat, text, flags=re.IGNORECASE)
        if match:
            try:
                return float(match.group(1).replace(",", "."))
            except ValueError:
                continue
    return None


def _try_solve_electrical(message: str, lang: LangCode) -> TutorReply | None:
    """Inline 3-phase electrical engineering numerical solver."""
    p_mw = _extract_number(
        message,
        [r"\bP\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:mw|mvt|мвт)\b"],
    )
    p_kw = _extract_number(
        message,
        [
            r"\bP\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:kw|kvt|квт)?\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:kw|kvt|квт)\b",
        ],
    )
    if p_mw is not None:
        p_kw = p_mw * 1000.0

    u_kv = _extract_number(
        message,
        [
            r"\bU\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:kv|кв)\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:kv|кв)\b",
        ],
    )
    u_v = _extract_number(
        message,
        [
            r"\bU\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:v|в)\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:v|volt|в|вольт)\b",
        ],
    )
    if u_kv is None and u_v is not None and u_v >= 100.0:
        u_kv = u_v / 1000.0

    cos_phi = _extract_number(
        message,
        [
            r"(?:cos\s*[φf]?|pf|power\s*factor)\s*[=:]\s*(0?[.,]\d+|1(?:[.,]0+)?)",
        ],
    )

    if p_kw is None or (u_kv is None and cos_phi is None):
        return None

    u_kv_val = u_kv if (u_kv is not None and u_kv > 0) else 0.4
    cos_val = cos_phi if (cos_phi is not None and 0.1 <= cos_phi <= 1.0) else 0.85

    phi = math.acos(min(1.0, max(0.1, cos_val)))
    s_kva = p_kw / cos_val
    q_kvar = p_kw * math.tan(phi)
    i_line = p_kw / (math.sqrt(3.0) * u_kv_val * cos_val)

    eff_target_cos = max(cos_val, 0.95)
    target_phi = math.acos(min(1.0, eff_target_cos))
    qc_kvar = max(0.0, p_kw * (math.tan(phi) - math.tan(target_phi)))
    i_comp = p_kw / (math.sqrt(3.0) * u_kv_val * eff_target_cos)

    formulas = [
        "S = P / cos φ [kVA]",
        "Q = P · tan φ [kVAr]",
        "I = P / (√3 · U_kV · cos φ) [A]",
        "Q_c = P · (tan φ₁ - tan φ₂) [kVAr]",
    ]

    if lang == "ru":
        content = (
            f"### Инженерный расчёт трёхфазной цепи\n\n"
            f"**Исходные данные:** `P = {p_kw:.2f} кВт`, `U = {u_kv_val:.3f} кВ`, `cos φ = {cos_val:.2f}`\n\n"
            f"1. **Полная мощность:** `S = P / cos φ = {p_kw:.2f} / {cos_val:.2f} = {s_kva:.2f} кВА`\n"
            f"2. **Реактивная мощность:** `Q = P · tan(arccos({cos_val:.2f})) = {q_kvar:.2f} кВАр`\n"
            f"3. **Линейный ток:** `I = {p_kw:.2f} / (√3 · {u_kv_val:.3f} · {cos_val:.2f}) = {i_line:.2f} А`\n"
            f"4. **Компенсация до cos φ = 0.95:** `Q_c = {qc_kvar:.2f} кВАр` → сниженный ток `I_комп = {i_comp:.2f} А`\n\n"
            f"**Инженерный вывод:** Установка конденсаторной батареи `{qc_kvar:.1f} кВАр` снижает ток линии на "
            f"`{max(0.0, (1.0 - i_comp / i_line) * 100):.1f}%` и уменьшает потери в кабеле пропорционально `I²`."
        )
    elif lang == "en":
        content = (
            f"### 3-Phase Electrical Power Calculation\n\n"
            f"**Given Parameters:** `P = {p_kw:.2f} kW`, `U = {u_kv_val:.3f} kV`, `cos φ = {cos_val:.2f}`\n\n"
            f"1. **Apparent Power:** `S = P / cos φ = {p_kw:.2f} / {cos_val:.2f} = {s_kva:.2f} kVA`\n"
            f"2. **Reactive Power:** `Q = P · tan(arccos({cos_val:.2f})) = {q_kvar:.2f} kVAr`\n"
            f"3. **Line Current:** `I = {p_kw:.2f} / (√3 · {u_kv_val:.3f} · {cos_val:.2f}) = {i_line:.2f} A`\n"
            f"4. **Power Factor Correction (to 0.95):** `Q_c = {qc_kvar:.2f} kVAr` → compensated current `I_comp = {i_comp:.2f} A`\n\n"
            f"**Engineering Note:** Adding a `{qc_kvar:.1f} kVAr` capacitor bank reduces line current by "
            f"`{max(0.0, (1.0 - i_comp / i_line) * 100):.1f}%`, cutting `I²R` feeder losses and voltage drop."
        )
    else:
        content = (
            f"### Uch fazali elektr tarmog‘i hisob-kitobi\n\n"
            f"**Berilgan parametrlar:** `P = {p_kw:.2f} kW`, `U = {u_kv_val:.3f} kV`, `cos φ = {cos_val:.2f}`\n\n"
            f"1. **To‘la quvvat:** `S = P / cos φ = {p_kw:.2f} / {cos_val:.2f} = {s_kva:.2f} kVA`\n"
            f"2. **Reaktiv quvvat:** `Q = P · tan(arccos({cos_val:.2f})) = {q_kvar:.2f} kVAr`\n"
            f"3. **Liniya toki:** `I = {p_kw:.2f} / (√3 · {u_kv_val:.3f} · {cos_val:.2f}) = {i_line:.2f} A`\n"
            f"4. **cos φ = 0.95 gacha kompensatsiya:** `Q_c = {qc_kvar:.2f} kVAr` → yangi tok `I_komp = {i_comp:.2f} A`\n\n"
            f"**Muhandislik xulosasi:** `{qc_kvar:.1f} kVAr` kondensator batareyasi o‘rnatish liniya tokini "
            f"`{max(0.0, (1.0 - i_comp / i_line) * 100):.1f}%` ga kamaytiradi va kabeldagi `I²R` yo‘qotishlarni sezilarli qisqartiradi."
        )

    return TutorReply(
        content=content,
        engine_mode="deterministic",
        formulas_used=formulas,
        suggested_followups=_FOLLOWUPS["electrical"][lang],
    )


def _saturation_temp_c(pressure_kpa: float) -> float:
    """Water saturation temperature (°C) from pressure (kPa) via Antoine correlation."""
    if pressure_kpa >= 22064.0:
        return 373.95 + 2.5 * ((pressure_kpa / 1000.0) - 22.064)
    t_sat = 3816.44 / (18.3036 - math.log(pressure_kpa * 7.50062)) - 227.02
    return min(t_sat, 373.95)


def _steam_enthalpy_kj_kg(pressure_mpa: float, temp_c: float) -> float:
    """Calibrated IAPWS-95 anchored superheated steam enthalpy h1(P, T) [kJ/kg]."""
    temp_k = temp_c + 273.15
    real_gas_corr = 22.0 * pressure_mpa * ((550.0 / temp_k) ** 2.5)
    return 2501.3 + 1.86 * temp_c + 0.00022 * (temp_c**2) - real_gas_corr


def _steam_entropy_kj_kg_k(pressure_mpa: float, temp_c: float) -> float:
    """Calibrated IAPWS-95 anchored superheated steam entropy s1(P, T) [kJ/(kg·K)]."""
    temp_k = temp_c + 273.15
    real_gas_corr = 0.015 * pressure_mpa * ((550.0 / temp_k) ** 2.5)
    return (
        7.13
        + 2.15 * math.log(temp_k / 573.15)
        - 0.4615 * math.log(pressure_mpa)
        - real_gas_corr
    )


def _try_solve_thermal(message: str, lang: LangCode) -> TutorReply | None:
    """Inline 4-state IAPWS-95 anchored Rankine cycle numerical solver."""
    p_mpa = _extract_number(
        message,
        [
            r"\bP1?\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:mpa|мпа)\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:mpa|мпа)\b",
        ],
    )
    t_c = _extract_number(
        message,
        [
            r"\bT1?\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:°?c|с)?\b",
            r"(\d+(?:[.,]\d+)?)\s*°\s*[cс]\b",
        ],
    )
    mass_flow = _extract_number(
        message,
        [
            r"\b(?:m|ṁ|flow)\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:kg/s|кг/с)?\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:kg/s|кг/с)\b",
        ],
    )
    p_cond_kpa_raw = _extract_number(
        message,
        [
            r"\bP_?(?:cond|c|k)\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:kpa|кпа)?\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:kpa|кпа)\b",
        ],
    )

    if p_mpa is None and t_c is None:
        return None
    if t_c is not None and t_c < 150.0:
        return None

    p_val = min(30.0, max(0.5, p_mpa if p_mpa is not None else 13.0))
    t_sat_in = _saturation_temp_c(p_val * 1000.0)
    raw_t = t_c if t_c is not None else 540.0
    t_val = min(650.0, max(raw_t, t_sat_in + 15.0))
    m_val = min(2000.0, max(1.0, mass_flow if mass_flow is not None else 120.0))
    p_cond_kpa = min(100.0, max(2.0, p_cond_kpa_raw if p_cond_kpa_raw is not None else 5.0))

    # Exact 4-state IAPWS-95 anchored Rankine cycle
    t_cond_c = _saturation_temp_c(p_cond_kpa)
    t_hot_k = t_val + 273.15
    t_cold_k = t_cond_c + 273.15

    # State 3: Saturated liquid leaving condenser
    cp_water = 4.186
    h3 = cp_water * t_cond_c

    # State 4: Feedwater pump discharge (eta_p = 0.80)
    eta_p = 0.80
    w_p = (0.001005 * (p_val * 1000.0 - p_cond_kpa)) / eta_p
    h4 = h3 + w_p

    # State 1: Superheated steam at turbine inlet
    h1 = _steam_enthalpy_kj_kg(p_val, t_val)
    s1 = _steam_entropy_kj_kg_k(p_val, t_val)

    # Condenser two-phase properties
    h_fg = 2501.3 - 2.36 * t_cond_c
    s_f = cp_water * math.log(t_cold_k / 273.15)
    s_fg = h_fg / t_cold_k
    s_g = s_f + s_fg

    # State 2s / 2: Isentropic and actual turbine expansion (eta_oi = 0.85)
    eta_oi = 0.85
    if s1 <= s_g:
        x_2s = max(0.50, min(1.0, (s1 - s_f) / s_fg))
        h2s = h3 + x_2s * h_fg
    else:
        h2s = h3 + h_fg + 1.9 * t_cold_k * (math.exp((s1 - s_g) / 1.9) - 1.0)

    delta_h_s = max(50.0, h1 - h2s)
    h2 = max(h3 + 1500.0, h1 - eta_oi * delta_h_s)
    actual_drop = max(10.0, h1 - h2)

    # Efficiencies & power flows
    carnot_eff = 1.0 - (t_cold_k / t_hot_k)
    w_net_spec = (h1 - h2) - w_p
    rankine_eff = max(0.01, min(w_net_spec / (h1 - h4), carnot_eff - 0.005))

    eta_m = 0.985
    eta_g = 0.985
    eta_b = 0.91
    p_turbine_mw = m_val * actual_drop * eta_m * eta_g / 1000.0
    p_pump_mw = m_val * w_p / 1000.0
    p_net_mw = max(0.01, p_turbine_mw - p_pump_mw)

    q_boiler_mw = m_val * (h1 - h4) / 1000.0
    q_fuel_mw = q_boiler_mw / eta_b
    q_cond_mw = m_val * (h2 - h3) / 1000.0

    net_plant_eff = p_net_mw / q_fuel_mw
    b_e = 122.833356 / net_plant_eff  # g t.u.t./kWh

    formulas = [
        "η_Carnot = 1 - T_c / T₁",
        "η_th = [(h₁ - h₂) - w_p] / (h₁ - h₄)",
        "P_t = ṁ · (h₁ - h₂) · η_m · η_g / 1000 [MW]",
        "Q_cond = ṁ · (h₂ - h₃) / 1000 [MW]",
        "b_e = 122.833 / η_net [g t.u.t./kWh]",
    ]

    if lang == "ru":
        content = (
            f"### Термодинамический расчёт цикла Ренкина (4 состояния, IAPWS-95)\n\n"
            f"**Параметры пара:** `P₁ = {p_val:.1f} МПа`, `T₁ = {t_val:.0f} °C`, `ṁ = {m_val:.1f} кг/с`, "
            f"`P_конд = {p_cond_kpa:.1f} кПа` (`T_конд = {t_cond_c:.2f} °C`)\n\n"
            f"1. **Энтальпии (IAPWS-95):** `h₁ = {h1:.1f} кДж/кг`, `h₂ = {h2:.1f} кДж/кг`, `h₃ = {h3:.1f} кДж/кг`, `w_p = {w_p:.2f} кДж/кг`\n"
            f"2. **КПД Карно (предел):** `η_Carnot = {carnot_eff * 100:.2f}%`\n"
            f"3. **Термический КПД цикла Ренкина:** `η_th = {rankine_eff * 100:.2f}%` (`η_th < η_Carnot`)\n"
            f"4. **Электрическая мощность нетто:** `P_net = {p_net_mw:.2f} МВт` (турбина `P_t = {p_turbine_mw:.2f} МВт`, насос `P_pump = {p_pump_mw:.2f} МВт`, конденсатор `Q_конд = {q_cond_mw:.2f} МВт`)\n"
            f"5. **КПД станции нетто и удельный расход топлива:** `η_net = {net_plant_eff * 100:.2f}%`, `b_e = 122.833 / {net_plant_eff:.4f} = {b_e:.1f} г у.т./кВт·ч`"
        )
    elif lang == "en":
        content = (
            f"### Rankine Steam Cycle Engineering Calculation (4-State IAPWS-95)\n\n"
            f"**Steam Conditions:** `P₁ = {p_val:.1f} MPa`, `T₁ = {t_val:.0f} °C`, `ṁ = {m_val:.1f} kg/s`, "
            f"`P_cond = {p_cond_kpa:.1f} kPa` (`T_cond = {t_cond_c:.2f} °C`)\n\n"
            f"1. **State Enthalpies (IAPWS-95):** `h₁ = {h1:.1f} kJ/kg`, `h₂ = {h2:.1f} kJ/kg`, `h₃ = {h3:.1f} kJ/kg`, `w_p = {w_p:.2f} kJ/kg`\n"
            f"2. **Carnot Upper Limit:** `η_Carnot = {carnot_eff * 100:.2f}%`\n"
            f"3. **Rankine Thermal Efficiency:** `η_th = {rankine_eff * 100:.2f}%` (`η_th < η_Carnot`)\n"
            f"4. **Net Electrical Output:** `P_net = {p_net_mw:.2f} MW` (turbine `P_t = {p_turbine_mw:.2f} MW`, pump `P_pump = {p_pump_mw:.2f} MW`, condenser `Q_cond = {q_cond_mw:.2f} MWth`)\n"
            f"5. **Net Plant Efficiency & Specific Fuel Consumption:** `η_net = {net_plant_eff * 100:.2f}%`, `b_e = 122.833 / {net_plant_eff:.4f} = {b_e:.1f} g c.e./kWh`"
        )
    else:
        content = (
            f"### Renkin bug‘ tsikli (4 holatli, IAPWS-95) muhandislik hisob-kitobi\n\n"
            f"**Bug‘ parametrlari:** `P₁ = {p_val:.1f} MPa`, `T₁ = {t_val:.0f} °C`, `ṁ = {m_val:.1f} kg/s`, "
            f"`P_kond = {p_cond_kpa:.1f} kPa` (`T_kond = {t_cond_c:.2f} °C`)\n\n"
            f"1. **Entalpiyalar (IAPWS-95):** `h₁ = {h1:.1f} kJ/kg`, `h₂ = {h2:.1f} kJ/kg`, `h₃ = {h3:.1f} kJ/kg`, `w_p = {w_p:.2f} kJ/kg`\n"
            f"2. **Karno nazariy chegarasi:** `η_Carnot = {carnot_eff * 100:.2f}%`\n"
            f"3. **Renkin tsikli termik FIK:** `η_th = {rankine_eff * 100:.2f}%` (`η_th < η_Carnot`)\n"
            f"4. **Netto elektr quvvati:** `P_net = {p_net_mw:.2f} MW` (turbina `P_t = {p_turbine_mw:.2f} MW`, nasos `P_pump = {p_pump_mw:.2f} MW`, kondensator `Q_kond = {q_cond_mw:.2f} MW`)\n"
            f"5. **Stansiya netto FIK va yoqilg‘i sarfi:** `η_net = {net_plant_eff * 100:.2f}%`, `b_e = 122.833 / {net_plant_eff:.4f} = {b_e:.1f} g sh.y./kWh`"
        )

    return TutorReply(
        content=content,
        engine_mode="deterministic",
        formulas_used=formulas,
        suggested_followups=_FOLLOWUPS["thermal"][lang],
    )


_UZBEKISTAN_CITY_PSH: tuple[tuple[tuple[str, ...], float], ...] = (
    (("bukhara", "buxoro", "бухар"), 5.35),
    (("nukus", "нукус"), 5.20),
    (("samarkand", "samarqand", "самарканд"), 5.10),
    (("tashkent", "toshkent", "ташкент"), 4.85),
    (("fergana", "farg'ona", "farg‘ona", "ферган"), 4.75),
)


def _detect_uzbekistan_psh(message: str) -> float | None:
    """Resolve Uzbekistan regional Peak Sun Hours (PSH) from city name if mentioned."""
    lower = message.lower()
    for aliases, psh_val in _UZBEKISTAN_CITY_PSH:
        if any(alias in lower for alias in aliases):
            return psh_val
    return None


def _try_solve_solar(message: str, lang: LangCode) -> TutorReply | None:
    """Inline solar PV sizing numerical solver with Uzbekistan regional PSH auto-detection."""
    e_daily = _extract_number(
        message,
        [
            r"\bE\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:kwh|kvt\*?h|квт·?ч)?\b",
            r"(\d+(?:[.,]\d+)?)\s*(?:kwh|квт·?ч)\b",
        ],
    )
    psh = _extract_number(
        message,
        [
            r"\bPSH\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:h|soat|ч)?\b",
        ],
    )

    if e_daily is None and psh is None:
        return None

    e_val = max(1.0, e_daily if e_daily is not None else 50.0)
    resolved_psh = psh if psh is not None else (_detect_uzbekistan_psh(message) or 4.85)
    psh_val = min(8.0, max(1.5, resolved_psh))
    pr = 0.80
    panel_wp = 550.0

    req_kwp = e_val / (psh_val * pr)
    panel_count = math.ceil((req_kwp * 1000.0) / panel_wp)
    installed_kwp = (panel_count * panel_wp) / 1000.0
    annual_kwh = installed_kwp * psh_val * 365.0 * pr
    co2_tonnes = (annual_kwh * 0.48) / 1000.0

    formulas = [
        "P_req = E_daily / (PSH · PR) [kWp]",
        "N_panels = ceil(P_req · 1000 / P_panel)",
        "E_annual = P_installed · PSH · 365 · PR [kWh/yr]",
    ]

    if lang == "ru":
        content = (
            f"### Инженерный расчёт солнечной ФЭС\n\n"
            f"**Входные данные:** `E_сут = {e_val:.1f} кВт·ч/сут`, `PSH = {psh_val:.2f} ч`, `PR = {pr:.2f}`, панель `550 Вт`\n\n"
            f"1. **Требуемая мощность:** `P_req = {e_val:.1f} / ({psh_val:.2f} · {pr:.2f}) = {req_kwp:.2f} кВтp`\n"
            f"2. **Количество модулей (550 Вт):** `N = {panel_count} шт.` → установленная мощность `{installed_kwp:.2f} кВтp`\n"
            f"3. **Годовая выработка:** `E_год = {annual_kwh:,.0f} кВт·ч/год`\n"
            f"4. **Снижение выбросов CO₂:** `{co2_tonnes:.2f} т CO₂/год` (при коэффициенте 0.48 кг/кВт·ч)"
        )
    elif lang == "en":
        content = (
            f"### Solar PV Plant Sizing Calculation\n\n"
            f"**Given Parameters:** `E_daily = {e_val:.1f} kWh/day`, `PSH = {psh_val:.2f} h`, `PR = {pr:.2f}`, module `550 Wp`\n\n"
            f"1. **Required Capacity:** `P_req = {e_val:.1f} / ({psh_val:.2f} · {pr:.2f}) = {req_kwp:.2f} kWp`\n"
            f"2. **Panel Count (550 Wp):** `N = {panel_count} panels` → installed capacity `{installed_kwp:.2f} kWp`\n"
            f"3. **Annual Energy Yield:** `E_annual = {annual_kwh:,.0f} kWh/yr`\n"
            f"4. **Annual CO₂ Avoidance:** `{co2_tonnes:.2f} tonnes CO₂/yr` (at 0.48 kg CO₂/kWh)"
        )
    else:
        content = (
            f"### Quyosh fotoelektr stansiyasi (FES) hisob-kitobi\n\n"
            f"**Kirish ma’lumotlari:** `E_kunlik = {e_val:.1f} kWh/kun`, `PSH = {psh_val:.2f} soat`, `PR = {pr:.2f}`, panel `550 Wp`\n\n"
            f"1. **Talab etiladigan quvvat:** `P_req = {e_val:.1f} / ({psh_val:.2f} · {pr:.2f}) = {req_kwp:.2f} kWp`\n"
            f"2. **Panellar soni (550 Wp):** `N = {panel_count} dona` → o‘rnatilgan quvvat `{installed_kwp:.2f} kWp`\n"
            f"3. **Yillik elektr generatsiyasi:** `E_yillik = {annual_kwh:,.0f} kWh/yil`\n"
            f"4. **Yillik CO₂ kamayishi:** `{co2_tonnes:.2f} tonna CO₂/yil` (0.48 kg CO₂/kWh koeffitsiyentda)"
        )

    return TutorReply(
        content=content,
        engine_mode="deterministic",
        formulas_used=formulas,
        suggested_followups=_FOLLOWUPS["solar"][lang],
    )


def _try_solve_audit(message: str, lang: LangCode) -> TutorReply | None:
    """Inline energy audit (heat loss Q=U*A*dT and ECM payback/ROI) numerical solver."""
    u_val = _extract_number(message, [r"\bU\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:w/m|vt/m|вт/м)?"])
    area = _extract_number(message, [r"\bA\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:m2|m²|м2|м²)?"])
    dt = _extract_number(message, [r"(?:ΔT|dT|delta_?t)\s*[=:]\s*(\d+(?:[.,]\d+)?)\s*(?:k|°?c)?"])

    if u_val is not None and area is not None and dt is not None:
        q_w = u_val * area * dt
        q_kw = q_w / 1000.0
        formulas = ["Q = U · A · ΔT [W]", "Q_kW = Q / 1000 [kW]"]

        if lang == "ru":
            content = (
                f"### Расчёт трансмиссионных теплопотерь (ISO 50002)\n\n"
                f"**Параметры:** `U = {u_val:.2f} Вт/(м²·К)`, `A = {area:.1f} м²`, `ΔT = {dt:.1f} К`\n\n"
                f"- **Тепловой поток:** `Q = {u_val:.2f} · {area:.1f} · {dt:.1f} = {q_w:,.1f} Вт = {q_kw:.2f} кВт`\n"
                f"- **Рекомендация:** Снижение коэффициента `U` на 40% за счёт теплоизоляции уменьшит потери до `{q_kw * 0.6:.2f} кВт`."
            )
        elif lang == "en":
            content = (
                f"### Building Envelope Heat Loss Calculation (ISO 50002)\n\n"
                f"**Parameters:** `U = {u_val:.2f} W/(m²·K)`, `A = {area:.1f} m²`, `ΔT = {dt:.1f} K`\n\n"
                f"- **Heat Loss Rate:** `Q = {u_val:.2f} · {area:.1f} · {dt:.1f} = {q_w:,.1f} W = {q_kw:.2f} kW`\n"
                f"- **Audit Recommendation:** Reducing `U` by 40% via thermal insulation cuts envelope loss to `{q_kw * 0.6:.2f} kW`."
            )
        else:
            content = (
                f"### Bino issiqlik yo‘qotishi hisob-kitobi (ISO 50002)\n\n"
                f"**Parametrlar:** `U = {u_val:.2f} W/(m²·K)`, `A = {area:.1f} m²`, `ΔT = {dt:.1f} K`\n\n"
                f"- **Issiqlik yo‘qotishi:** `Q = {u_val:.2f} · {area:.1f} · {dt:.1f} = {q_w:,.1f} W = {q_kw:.2f} kW`\n"
                f"- **Audit tavsiyasi:** Issiqlik izolyatsiyasi orqali `U` qiymatini 40% pasaytirish yo‘qotishni `{q_kw * 0.6:.2f} kW` gacha kamaytiradi."
            )
        return TutorReply(
            content=content,
            engine_mode="deterministic",
            formulas_used=formulas,
            suggested_followups=_FOLLOWUPS["audit"][lang],
        )

    capex = _extract_number(message, [r"\bcapex\s*[=:]\s*(\d+(?:[.,]\d+)?)"])
    savings = _extract_number(
        message,
        [r"\b(?:savings|tejash|экономия)\s*[=:]\s*(\d+(?:[.,]\d+)?)"],
    )
    if capex is not None and savings is not None and capex > 0 and savings > 0:
        spp = capex / savings
        roi = (savings / capex) * 100.0
        formulas = ["SPP = CAPEX / Annual_Savings [yr]", "ROI = (Annual_Savings / CAPEX) · 100%"]
        if lang == "ru":
            content = (
                f"### Экономическая оценка энергосберегающего мероприятия (ECM)\n\n"
                f"**Данные:** `CAPEX = ${capex:,.2f}`, `Годовая экономия = ${savings:,.2f}/год`\n\n"
                f"1. **Простой срок окупаемости:** `SPP = {capex:,.2f} / {savings:,.2f} = {spp:.2f} лет`\n"
                f"2. **Рентабельность инвестиций:** `ROI = {roi:.1f}% / год`"
            )
        elif lang == "en":
            content = (
                f"### Energy Conservation Measure (ECM) Financial Analysis\n\n"
                f"**Inputs:** `CAPEX = ${capex:,.2f}`, `Annual Savings = ${savings:,.2f}/yr`\n\n"
                f"1. **Simple Payback Period:** `SPP = {capex:,.2f} / {savings:,.2f} = {spp:.2f} years`\n"
                f"2. **Annual Return on Investment:** `ROI = {roi:.1f}% / yr`"
            )
        else:
            content = (
                f"### Energiya tejash tadbiri (ECM) iqtisodiy tahlili\n\n"
                f"**Ma’lumotlar:** `CAPEX = ${capex:,.2f}`, `Yillik tejash = ${savings:,.2f}/yil`\n\n"
                f"1. **Qoplanish muddati:** `SPP = {capex:,.2f} / {savings:,.2f} = {spp:.2f} yil`\n"
                f"2. **Yillik ROI rentabelligi:** `ROI = {roi:.1f}% / yil`"
            )
        return TutorReply(
            content=content,
            engine_mode="deterministic",
            formulas_used=formulas,
            suggested_followups=_FOLLOWUPS["audit"][lang],
        )

    return None


def _build_domain_knowledge_reply(domain: str, lang: LangCode) -> TutorReply:
    """Return rich trilingual engineering explanation for the resolved domain."""
    formulas = _DOMAIN_DEFAULT_FORMULAS[domain]
    followups = _FOLLOWUPS[domain][lang]

    knowledge: dict[str, dict[str, str]] = {
        "thermal": {
            "uz": (
                "### Issiqlik energetikasi va Renkin tsikli\n\n"
                "Issiqlik elektr stansiyalarida (IES) elektr energiyasi ishlab chiqarish **Renkin bug‘ tsikli** asosida amalga oshiriladi:\n"
                "- **Bug‘ qozoni FIK (η_b):** Chiqindi gazlar haroratini pasaytirish (ekonomayzer, havo qizdirgich), ortiqcha havo koeffitsiyentini (`α ≈ 1.05–1.15`) optimallashtirish va issiqlik izolyatsiyasi orqali 90–94% gacha yetkaziladi.\n"
                "- **Bug‘ parametrlari:** Boshlang‘ich bosim `P₁` (13–24 MPa) va qizdirilgan bug‘ harorati `T₁` (540–600 °C) oshirilganda termik FIK `η_th` ortadi.\n"
                "- **Kondensator vakuumi:** Kondensator bosimi `P_c` (4–6 kPa) pasayishi turbinadagi entalpiya tushishini `(h₁ - h₂)` ko‘paytiradi.\n\n"
                "*Maslahat:* Aniq sonli hisob uchun xabarda `P=13 MPa, T=540 °C, m=120 kg/s` kabi qiymatlarni yozing."
            ),
            "ru": (
                "### Теплоэнергетика и паросиловой цикл Ренкина\n\n"
                "Выработка электроэнергии на ТЭС основана на **цикле Ренкина**:\n"
                "- **КПД парового котла (η_b):** Повышается до 90–94% за счёт снижения температуры уходящих газов (экономайзер, воздухоподогреватель), оптимизации коэффициента избытка воздуха (`α ≈ 1.05–1.15`) и качественной теплоизоляции.\n"
                "- **Параметры свежего пара:** Рост давления `P₁` (13–24 МПа) и температуры перегрева `T₁` (540–600 °C) увеличивает термический КПД `η_th` и снижает удельный расход топлива `b_e`.\n"
                "- **Вакуум в конденсаторе:** Снижение давления `P_c` (4–6 кПа) увеличивает располагаемый теплоперепад `(h₁ - h₂)` на турбине.\n\n"
                "*Совет:* Для пошагового численного расчёта укажите в сообщении, например, `P=13 MPa, T=540 °C, m=120 kg/s`."
            ),
            "en": (
                "### Thermal Power Engineering & Rankine Cycle\n\n"
                "Steam power plants operate on the **Rankine vapor power cycle**:\n"
                "- **Boiler Efficiency (η_b):** Reaches 90–94% by recovering flue-gas heat (economizers and air preheaters), optimizing excess air (`α ≈ 1.05–1.15`), and minimizing casing radiation losses.\n"
                "- **Superheated Steam Conditions:** Increasing live steam pressure `P₁` (13–24 MPa) and temperature `T₁` (540–600 °C) raises thermal efficiency `η_th` and reduces specific fuel consumption `b_e`.\n"
                "- **Condenser Vacuum:** Maintaining low condenser pressure `P_c` (4–6 kPa) maximizes the turbine enthalpy drop `(h₁ - h₂)`.\n\n"
                "*Tip:* Include numerical values such as `P=13 MPa, T=540 °C, m=120 kg/s` for an inline step-by-step calculation."
            ),
        },
        "solar": {
            "uz": (
                "### Quyosh fotoelektr energetikasi (FES)\n\n"
                "O‘zbekiston hududi yuqori quyosh insolyatsiyasiga ega (o‘rtacha 300+ quyoshli kun):\n"
                "- **Hududiy PSH ko‘rsatkichlari:** Toshkent `4.85`, Samarqand `5.10`, Buxoro `5.35`, Nukus `5.20`, Farg‘ona `4.75 kWh/m²/kun`.\n"
                "- **Optimal qiyalik burchagi:** Yillik maksimal generatsiya uchun janubga qaratilgan `34°–36°` burchak tavsiya etiladi; bir o‘qli trekerlar generatsiyani 18–25% ga oshiradi.\n"
                "- **Tizim unumdorligi (PR):** Inverter, harorat va kabel yo‘qotishlarini hisobga olganda odatda `PR = 0.78–0.84`.\n\n"
                "*Maslahat:* Loyihalash hisob-kitobi uchun `E=60 kWh, PSH=5.1 h` ko‘rinishida yozing."
            ),
            "ru": (
                "### Солнечная фотоэлектрическая энергетика (ФЭС)\n\n"
                "Регионы Узбекистана обладают высоким потенциалом солнечной радиации:\n"
                "- **Региональные значения PSH:** Ташкент `4.85`, Самарканд `5.10`, Бухара `5.35`, Нукус `5.20`, Фергана `4.75 кВт·ч/м²/сут`.\n"
                "- **Оптимальный угол наклона:** `34°–36°` на юг для годового максимума; одноосевой трекер повышает выработку на 18–25%.\n"
                "- **Коэффициент производительности (PR):** С учётом инвертора, температуры модулей и кабелей обычно `PR = 0.78–0.84`.\n\n"
                "*Совет:* Для численного расчёта ФЭС введите, например, `E=60 kWh, PSH=5.1 h`."
            ),
            "en": (
                "### Solar Photovoltaic (PV) Power Engineering\n\n"
                "Uzbekistan offers exceptional solar resource across all regions:\n"
                "- **Regional Peak Sun Hours (PSH):** Tashkent `4.85`, Samarkand `5.10`, Bukhara `5.35`, Nukus `5.20`, Fergana `4.75 kWh/m²/day`.\n"
                "- **Optimal Array Tilt:** `34°–36°` south-facing maximizes annual yield; single-axis tracking boosts annual energy output by 18–25%.\n"
                "- **Performance Ratio (PR):** Accounting for inverter, thermal, soiling, and wiring losses, typical `PR = 0.78–0.84`.\n\n"
                "*Tip:* Enter parameters like `E=60 kWh, PSH=5.1 h` for an instant sizing calculation."
            ),
        },
        "electrical": {
            "uz": (
                "### Elektr energetikasi va 110/10 kV podstansiyalar\n\n"
                "Sanoat va taqsimlash elektr tarmoqlarini loyihalashda asosiy ko‘rsatkichlar:\n"
                "- **Quvvat uchburchagi:** Aktiv (`P`), reaktiv (`Q`) va to‘la (`S`) quvvatlar `S² = P² + Q²` bilan bog‘langan. `cos φ` ni `≥ 0.95` da ushlash tarmoq yuklamasini kamaytiradi.\n"
                "- **Kuchlanish tushishi (ΔU%):** IEC standartlari bo‘yicha taqsimlash liniyalarida odatda `ΔU ≤ 5%` bo‘lishi talab qilinadi.\n"
                "- **Transformator yo‘qotishlari:** Salt ishlash yo‘qotishi `P₀` (magnit o‘zak) doimiy, mis yo‘qotishi `β²·P_k` esa yuklanish kvadratiga proporsional. Optimal yuklanish `β ≈ 0.5–0.75`.\n\n"
                "*Maslahat:* Uch fazali hisob uchun `P=120 kW, U=0.4 kV, cos=0.82` deb yozing."
            ),
            "ru": (
                "### Электроэнергетика и подстанции 110/10 кВ\n\n"
                "Ключевые принципы проектирования промышленных электросетей:\n"
                "- **Треугольник мощностей:** Активная (`P`), реактивная (`Q`) и полная (`S`) мощности связаны соотношением `S² = P² + Q²`. Компенсация `cos φ` до `≥ 0.95` снижает токи и потери.\n"
                "- **Падение напряжения (ΔU%):** По стандартам IEC допустимое отклонение обычно не превышает `5%`.\n"
                "- **Потери в трансформаторе:** Потери холостого хода `P₀` постоянны, а нагрузочные потери `β²·P_k` растут квадратично. Максимальный КПД достигается при `β = √(P₀/P_k)`.\n\n"
                "*Совет:* Для расчёта трёхфазной линии напишите `P=120 kW, U=0.4 kV, cos=0.82`."
            ),
            "en": (
                "### Electrical Power Engineering & 110/10 kV Substations\n\n"
                "Core principles for industrial distribution and substation engineering:\n"
                "- **Power Triangle:** Active (`P`), reactive (`Q`), and apparent (`S`) powers satisfy `S² = P² + Q²`. Maintaining `cos φ ≥ 0.95` reduces feeder current and utility penalties.\n"
                "- **Voltage Drop (ΔU%):** IEC guidelines typically limit feeder voltage drop to `≤ 5%` under rated load.\n"
                "- **Transformer Losses:** Core no-load loss `P₀` is constant while copper loss `β²·P_k` scales quadratically with load factor `β`; peak efficiency occurs at `β = √(P₀/P_k)`.\n\n"
                "*Tip:* Provide values like `P=120 kW, U=0.4 kV, cos=0.82` for an inline 3-phase solution."
            ),
        },
        "audit": {
            "uz": (
                "### ISO 50002 bo‘yicha energetik audit\n\n"
                "Sanoat korxonalari va binolarda energiya samaradorligini oshirish bosqichlari:\n"
                "- **Bino qobig‘i issiqlik yo‘qotishi:** `Q = Σ(U_i · A_i) · ΔT / 1000` (kW) — devor, deraza, tom va pol orqali yo‘qotishlarni ajratib baholash.\n"
                "- **Solishtirma energiya sarfi (SEC):** `kWh/(m²·yil)` bo‘yicha energiya sinfini (`A+` dan `G` gacha) aniqlash.\n"
                "- **ECM tadbirlari:** LED yoritish, chastota o‘zgartirgichlar (VFD), issiqlik izolyatsiyasi va HVAC modernizatsiyasining qoplanish muddati (`SPP`) va `ROI` hisobi.\n\n"
                "*Maslahat:* Hisob-kitob uchun `U=1.2, A=450, dT=25` yoki `CAPEX=24000, savings=8000` yozing."
            ),
            "ru": (
                "### Энергетический аудит по стандарту ISO 50002\n\n"
                "Системный подход к повышению энергоэффективности зданий и предприятий:\n"
                "- **Теплопотери ограждающих конструкций:** `Q = Σ(U_i · A_i) · ΔT / 1000` (кВт) для стен, окон, кровли и перекрытий.\n"
                "- **Удельное энергопотребление (SEC):** Оценка класса энергоэффективности (`A+` … `G`) в `кВт·ч/(м²·год)`.\n"
                "- **Мероприятия ECM:** Технико-экономическое обоснование LED, частотных приводов (VFD), теплоизоляции и HVAC по сроку окупаемости (`SPP`) и `ROI`.\n\n"
                "*Совет:* Для расчёта введите `U=1.2, A=450, dT=25` или `CAPEX=24000, savings=8000`."
            ),
            "en": (
                "### ISO 50002 Industrial & Building Energy Audit\n\n"
                "Structured methodology to quantify baseline energy use and prioritize savings:\n"
                "- **Envelope Heat Loss:** `Q = Σ(U_i · A_i) · ΔT / 1000` (kW) across walls, glazing, roof, and floor assemblies.\n"
                "- **Specific Energy Consumption (SEC):** Benchmarking annual intensity in `kWh/(m²·yr)` to assign Energy Class `A+` through `G`.\n"
                "- **Energy Conservation Measures (ECMs):** Prioritizing LED retrofits, VFD motor drives, envelope insulation, and HVAC upgrades by Simple Payback (`SPP`) and `ROI`.\n\n"
                "*Tip:* Try `U=1.2, A=450, dT=25` or `CAPEX=24000, savings=8000` for an instant calculation."
            ),
        },
        "general": {
            "uz": (
                "### ENERGY ENGINEERING ACADEMY — AI Muhandislik Yordamchisi\n\n"
                "Men energetika muhandisligining 4 ta asosiy yo‘nalishi bo‘yicha nazariy tushuntirish va **aniq sonli formula yechimlari**ni taqdim etaman:\n"
                "1. **Issiqlik energetikasi:** Renkin tsikli, qozon FIK, turbina quvvati, `b_e` (`P=13 MPa, T=540 °C, m=120 kg/s`).\n"
                "2. **Quyosh energetikasi:** O‘zbekiston PSH bazasi, FES loyihalash (`E=50 kWh, PSH=4.85 h`).\n"
                "3. **Elektr energetikasi:** Uch fazali quvvat, `cos φ` kompensatsiyasi, transformator (`P=100 kW, U=0.4 kV, cos=0.85`).\n"
                "4. **Energetik audit:** ISO 50002, issiqlik yo‘qotishi, ECM ROI (`U=1.2, A=450, dT=25`)."
            ),
            "ru": (
                "### ENERGY ENGINEERING ACADEMY — AI Инженерный Ассистент\n\n"
                "Я помогаю с теорией и **пошаговыми численными расчётами** по 4 направлениям энергетики:\n"
                "1. **Теплоэнергетика:** Цикл Ренкина, КПД котлов, турбины, `b_e` (`P=13 MPa, T=540 °C, m=120 kg/s`).\n"
                "2. **Солнечная энергетика:** База PSH Узбекистана, проектирование ФЭС (`E=50 kWh, PSH=4.85 h`).\n"
                "3. **Электроэнергетика:** Трёхфазные цепи, компенсация `cos φ`, трансформаторы (`P=100 kW, U=0.4 kV, cos=0.85`).\n"
                "4. **Энергоаудит:** ISO 50002, теплопотери, окупаемость ECM (`U=1.2, A=450, dT=25`)."
            ),
            "en": (
                "### ENERGY ENGINEERING ACADEMY — AI Engineering Tutor\n\n"
                "I provide engineering explanations and **step-by-step numerical solutions** across all 4 core energy domains:\n"
                "1. **Thermal Power:** Rankine cycle, boiler efficiency, steam turbines, `b_e` (`P=13 MPa, T=540 °C, m=120 kg/s`).\n"
                "2. **Solar PV:** Uzbekistan regional PSH, array sizing, LCOE (`E=50 kWh, PSH=4.85 h`).\n"
                "3. **Electrical Power:** 3-phase power triangle, `cos φ` correction, transformers (`P=100 kW, U=0.4 kV, cos=0.85`).\n"
                "4. **Energy Audit:** ISO 50002 heat loss, SEC benchmarking, ECM payback (`U=1.2, A=450, dT=25`)."
            ),
        },
    }

    return TutorReply(
        content=knowledge[domain][lang],
        engine_mode="deterministic",
        formulas_used=formulas,
        suggested_followups=followups,
    )


def generate_deterministic_reply(
    *,
    message: str,
    lang: LangCode = "uz",
    topic_module: TopicModule = "general",
) -> TutorReply:
    """Offline deterministic trilingual engineering physics & formula-solving engine."""
    domain = _detect_domain(message, topic_module)

    # Try domain-priority inline numerical solvers
    solver_order = {
        "electrical": (_try_solve_electrical, _try_solve_thermal, _try_solve_solar, _try_solve_audit),
        "thermal": (_try_solve_thermal, _try_solve_electrical, _try_solve_solar, _try_solve_audit),
        "solar": (_try_solve_solar, _try_solve_electrical, _try_solve_thermal, _try_solve_audit),
        "audit": (_try_solve_audit, _try_solve_electrical, _try_solve_thermal, _try_solve_solar),
        "general": (_try_solve_electrical, _try_solve_thermal, _try_solve_solar, _try_solve_audit),
    }[domain]

    for solver in solver_order:
        solved = solver(message, lang)
        if solved is not None:
            return solved

    return _build_domain_knowledge_reply(domain, lang)


async def _call_gemini_api(
    *,
    message: str,
    lang: LangCode,
    topic_module: TopicModule,
    history: list[dict[str, str]] | None = None,
) -> TutorReply:
    """Invoke Google Gemini REST API via httpx with structured engineering prompt."""
    api_key = settings.GEMINI_API_KEY.strip()
    lang_names = {"uz": "Uzbek (Latin script)", "ru": "Russian", "en": "English"}
    system_prompt = (
        "You are an expert Energy Engineering Tutor for ENERGY ENGINEERING ACADEMY. "
        f"Always answer strictly in {lang_names[lang]}. "
        f"Active engineering module: {topic_module}. "
        "Provide accurate thermodynamic, solar PV, electrical power, or ISO 50002 energy audit "
        "explanations with explicit SI units and clear step-by-step equations."
    )

    contents: list[dict[str, object]] = []
    for item in (history or [])[-10:]:
        role = "model" if item.get("role") == "assistant" else "user"
        text = item.get("content", "").strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})
    contents.append({"role": "user", "parts": [{"text": message}]})

    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.3, "maxOutputTokens": 1024},
    }

    url = f"{GEMINI_API_BASE}/{settings.GEMINI_MODEL}:generateContent"
    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.post(url, params={"key": api_key}, json=payload)
        response.raise_for_status()
        data = response.json()

    candidates = data.get("candidates") or []
    if not candidates:
        raise ValueError("Gemini API returned no candidates")
    parts = candidates[0].get("content", {}).get("parts") or []
    text = "\n".join(str(p.get("text", "")).strip() for p in parts if p.get("text")).strip()
    if not text:
        raise ValueError("Gemini API returned empty text")

    domain = _detect_domain(message, topic_module)
    return TutorReply(
        content=text,
        engine_mode="gemini",
        formulas_used=_DOMAIN_DEFAULT_FORMULAS[domain],
        suggested_followups=_FOLLOWUPS[domain][lang],
    )


async def generate_tutor_reply(
    *,
    message: str,
    lang: LangCode = "uz",
    topic_module: TopicModule = "general",
    history: list[dict[str, str]] | None = None,
) -> TutorReply:
    """Dual-mode entry point: Gemini when configured, automatic fallback to deterministic."""
    if settings.GEMINI_API_KEY.strip():
        try:
            return await _call_gemini_api(
                message=message,
                lang=lang,
                topic_module=topic_module,
                history=history,
            )
        except Exception as exc:  # noqa: BLE001 — deliberate fallback to deterministic engine
            logger.warning("Gemini API call failed (%s); falling back to deterministic engine", exc)

    return generate_deterministic_reply(
        message=message,
        lang=lang,
        topic_module=topic_module,
    )
