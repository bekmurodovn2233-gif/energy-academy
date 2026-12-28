"""Verified Russian-Uzbek-English energy engineering terminology, SI units, and query expansion."""

from __future__ import annotations

import re
from dataclasses import dataclass

# Ordered longest-first at runtime for deterministic multi-word phrase matching.
# Each tuple: (russian_phrase, uzbek_translation, english_equivalent, canonical_concept_tag)
ENGINEERING_GLOSSARY: list[tuple[str, str, str, str]] = [
    # Steam Boilers & Turbines
    ("повышение кпд парового котла", "bug' qozonining foydali ish koeffitsiyentini oshirish", "steam boiler efficiency improvement", "boiler_efficiency"),
    ("коэффициент полезного действия котла", "qozonning foydali ish koeffitsiyenti (FIK)", "boiler efficiency", "boiler_efficiency"),
    ("коэффициент полезного действия", "foydali ish koeffitsiyenti — FIK", "efficiency", "efficiency"),
    ("кпд котла", "qozon FIK", "boiler efficiency", "boiler_efficiency"),
    ("кпд", "foydali ish koeffitsiyenti — FIK", "efficiency", "efficiency"),
    ("паровой котел", "bug' qozoni", "steam boiler", "steam_boiler"),
    ("парового котла", "bug' qozonining", "steam boiler", "steam_boiler"),
    ("паровых котлов", "bug' qozonlarining", "steam boilers", "steam_boiler"),
    ("паровая турбина", "bug' turbinasi", "steam turbine", "steam_turbine"),
    ("паровых турбин", "bug' turbinalarining", "steam turbines", "steam_turbine"),
    ("дымовые газы", "tutun gazlari", "flue gases", "flue_gas"),
    ("дымовых газов", "tutun gazlarining", "flue gases", "flue_gas"),
    ("уходящие газы", "chiqindi tutun gazlari", "exhaust flue gases", "flue_gas"),
    ("уходящих газов", "chiqindi tutun gazlarining", "exhaust flue gases", "flue_gas"),
    ("воздухоподогреватель", "havo qizdirgich", "air preheater", "air_preheater"),
    ("экономайзер", "qozon ekonomayzeri", "economizer", "economizer"),
    ("пароперегреватель", "bug' o'ta qizdirgich", "superheater", "superheater"),
    ("тепловые потери", "issiqlik yo'qotishlari", "heat losses", "heat_loss"),
    ("потери тепла", "issiqlik yo'qotishlari", "heat losses", "heat_loss"),
    ("обратный тепловой баланс", "teskari issiqlik balansi", "indirect heat balance", "heat_balance"),
    ("тепловой баланс", "issiqlik balansi", "heat balance", "heat_balance"),
    ("коэффициент избытка воздуха", "ortiqcha havo koeffitsiyenti", "excess air ratio", "excess_air"),
    ("химический недожог", "kimyoviy chala yonish", "chemical incomplete combustion", "combustion"),
    ("механический недожог", "mexanik chala yonish", "mechanical incomplete combustion", "combustion"),
    ("питательная вода", "ta'minlovchi suv", "feedwater", "feedwater"),
    ("перегретый пар", "o'ta qizdirilgan bug'", "superheated steam", "steam"),
    ("насыщенный пар", "to'yingan bug'", "saturated steam", "steam"),
    ("топка котла", "qozon o'txonasi", "boiler furnace", "furnace"),
    ("горелочное устройство", "yondirgich qurilmasi", "burner assembly", "burner"),
    ("конденсатор", "kondensator", "condenser", "condenser"),
    ("деаэратор", "deaerator", "deaerator", "deaerator"),
    # Thermal Power & Thermodynamics
    ("тепловая электростанция", "issiqlik elektr stansiyasi (IES)", "thermal power plant", "thermal_power"),
    ("теплоэнергетика", "issiqlik energetikasi", "thermal power engineering", "thermal_power"),
    ("парогазовая установка", "bug'-gaz qurilmasi (BGQ)", "combined cycle power plant", "combined_cycle"),
    ("техническая термодинамика", "texnik termodinamika", "engineering thermodynamics", "thermodynamics"),
    ("термодинамика", "termodinamika", "thermodynamics", "thermodynamics"),
    ("цикл ренкина", "Renkin sikli", "Rankine cycle", "rankine_cycle"),
    ("энтальпия", "entalpiya", "enthalpy", "enthalpy"),
    ("энтропия", "entropiya", "entropy", "entropy"),
    ("эксергия", "eksergiya", "exergy", "exergy"),
    ("удельный расход топлива", "solishtirma yoqilg'i sarfi", "specific fuel consumption", "fuel_consumption"),
    ("теплота сгорания", "yonish issiqligi", "calorific value", "calorific_value"),
    ("давление пара", "bug' bosimi", "steam pressure", "pressure"),
    ("температура пара", "bug' harorati", "steam temperature", "temperature"),
    ("температура", "harorat", "temperature", "temperature"),
    ("давление", "bosim", "pressure", "pressure"),
    # Heat Transfer
    ("теплообменник", "issiqlik almashtirgich", "heat exchanger", "heat_exchanger"),
    ("теплопередача", "issiqlik uzatish", "heat transfer", "heat_transfer"),
    ("теплообмен", "issiqlik almashinuvi", "heat exchange", "heat_transfer"),
    ("коэффициент теплопередачи", "issiqlik uzatish koeffitsiyenti", "heat transfer coefficient", "heat_transfer"),
    ("теплопроводность", "issiqlik o'tkazuvchanlik", "thermal conductivity", "heat_transfer"),
    ("конвекция", "konveksiya", "convection", "heat_transfer"),
    ("тепловое излучение", "issiqlik nurlanishi", "thermal radiation", "heat_transfer"),
    ("утилизация тепла", "issiqlikni utilizatsiya qilish", "waste heat recovery", "waste_heat"),
    ("когенерация", "kogeneratsiya", "cogeneration", "cogeneration"),
    # Solar PV & BESS
    ("солнечная электростанция", "quyosh elektr stansiyasi (QES)", "solar power plant", "solar_pv"),
    ("фотоэлектрический модуль", "fotoelektr modul", "photovoltaic module", "solar_pv"),
    ("фотоэлектрическая станция", "fotoelektr stansiya", "photovoltaic plant", "solar_pv"),
    ("солнечная радиация", "quyosh radiatsiyasi", "solar irradiance", "solar_pv"),
    ("инвертор", "invertor", "inverter", "solar_pv"),
    ("системы накопления энергии", "energiya saqlash tizimlari", "battery energy storage systems", "bess"),
    ("система накопления энергии", "energiya saqlash tizimi", "battery energy storage system", "bess"),
    ("литий-ионный аккумулятор", "litiy-ion akkumulyator", "lithium-ion battery", "bess"),
    ("аккумуляторная батарея", "akkumulyator batareyasi", "battery bank", "bess"),
    # Electrical Power Engineering
    ("электроэнергетика", "elektr energetikasi", "electrical power engineering", "electrical_power"),
    ("силовой трансформатор", "kuch transformatori", "power transformer", "transformer"),
    ("трансформатор", "transformator", "transformer", "transformer"),
    ("подстанция", "podstansiya", "substation", "substation"),
    ("коэффициент мощности", "quvvat koeffitsiyenti", "power factor", "power_factor"),
    ("реактивная мощность", "reaktiv quvvat", "reactive power", "electrical_power"),
    ("активная мощность", "aktiv quvvat", "active power", "electrical_power"),
    ("потери напряжения", "kuchlanish yo'qotishlari", "voltage drop", "electrical_power"),
    ("электрическая сеть", "elektr tarmog'i", "electrical grid", "electrical_power"),
    ("генератор", "generator", "generator", "generator"),
    # Energy Auditing & Efficiency & Industrial Energy
    ("энергетическое обследование", "energetik tekshiruv", "energy audit", "energy_audit"),
    ("энергоаудит", "energiya auditi", "energy audit", "energy_audit"),
    ("энергетический аудит", "energiya auditi", "energy audit", "energy_audit"),
    ("аккумулирование энергии", "energiya akkumulyatsiyasi", "energy storage", "bess"),
    ("паротурбинная установка", "bug' turbinasi qurilmasi (BTQ)", "steam turbine unit", "steam_turbine"),
    ("коэффициент использования установленной мощности", "o'rnatilgan quvvatdan foydalanish koeffitsiyenti (KIUM)", "capacity factor", "capacity_factor"),
    ("солнечный трекер", "quyosh trekeri", "solar tracker", "solar_pv"),
    ("релейная защита", "rele himoyasi", "relay protection", "electrical_power"),
    ("энергоэффективность", "energiya samaradorligi", "energy efficiency", "energy_efficiency"),
    ("энергосбережение", "energiya tejash", "energy saving", "energy_efficiency"),
    ("промышленная теплоэнергетика", "sanoat issiqlik energetikasi", "industrial thermal energy", "industrial_energy"),
    ("частотный преобразователь", "chastota o'zgartirgich (VFD)", "variable frequency drive", "energy_efficiency"),
    ("теплоизоляция", "issiqlik izolyatsiyasi", "thermal insulation", "energy_audit"),
    # Common scientific prose connectors
    ("методы повышения", "oshirish usullari", "methods of improving", "method"),
    ("снижение потерь", "yo'qotishlarni kamaytirish", "loss reduction", "efficiency"),
    ("снижение температуры", "haroratni pasaytirish", "temperature reduction", "temperature"),
    ("повышение эффективности", "samaradorlikni oshirish", "efficiency improvement", "efficiency"),
    ("увеличение", "oshirish", "increase", "general"),
    ("снижение", "kamaytirish", "reduction", "general"),
    ("исследование", "tadqiqot", "investigation", "general"),
    ("анализ", "tahlil", "analysis", "general"),
    ("расчет", "hisoblash", "calculation", "general"),
    ("формула", "formula", "formula", "general"),
    ("глава", "bob", "chapter", "general"),
    ("таблица", "jadval", "table", "general"),
    ("рисунок", "rasm", "figure", "general"),
    ("выводы", "xulosalar", "conclusions", "general"),
    ("заключение", "xulosa", "conclusion", "general"),
    ("результаты", "natijalar", "results", "general"),
    ("методика", "metodika", "methodology", "general"),
    ("установка", "qurilma", "installation", "general"),
    ("система", "tizim", "system", "general"),
    ("энергия", "energiya", "energy", "general"),
    ("мощность", "quvvat", "power", "general"),
    ("топливо", "yoqilg'i", "fuel", "general"),
    ("котел", "qozon", "boiler", "steam_boiler"),
    ("турбина", "turbina", "turbine", "steam_turbine"),
    ("насос", "nasos", "pump", "general"),
    ("пар", "bug'", "steam", "steam"),
    ("вода", "suv", "water", "general"),
    ("воздух", "havo", "air", "general"),
    ("газ", "gaz", "gas", "general"),
]

# Russian SI unit -> Uzbek/International SI unit mapping
SI_UNIT_RU_TO_UZ: dict[str, str] = {
    "кВт·ч": "kVt·soat",
    "кВтч": "kVt·soat",
    "МВт·ч": "MVt·soat",
    "г/(кВт·ч)": "g/(kVt·soat)",
    "кДж/кг": "kJ/kg",
    "МДж/кг": "MJ/kg",
    "Вт/(м·К)": "Vt/(m·K)",
    "Вт/(м2·К)": "Vt/(m²·K)",
    "Вт/(м²·К)": "Vt/(m²·K)",
    "МПа": "MPa",
    "кПа": "kPa",
    "ГПа": "GPa",
    "МВт": "MVt",
    "кВт": "kVt",
    "ГВт": "GVt",
    "кг/с": "kg/s",
    "т/ч": "t/soat",
    "м3/с": "m³/s",
    "м³/с": "m³/s",
    "°С": "°C",
}

CANONICAL_SI_UNITS: tuple[str, ...] = (
    "MPa", "kPa", "GPa", "Pa",
    "MW", "kW", "GW", "W", "MVt", "kVt", "Vt",
    "kJ/kg", "MJ/kg", "kJ", "MJ", "J",
    "kWh", "MWh", "kVt·soat", "MVt·soat", "g/(kW·h)", "g/(kVt·soat)",
    "W/(m·K)", "W/(m²·K)", "Vt/(m·K)", "Vt/(m²·K)",
    "kg/s", "t/h", "t/soat", "m³/s", "°C", "K", "%",
)

# Uzbek phrase -> (Russian query phrase, English query phrase)
UZ_QUERY_EXPANSION_MAP: list[tuple[str, str, str]] = [
    (
        "bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
        "повышение КПД парового котла",
        "steam boiler efficiency improvement",
    ),
    ("bug' qozoni", "паровой котел", "steam boiler"),
    ("bug' qozon", "паровой котел", "steam boiler"),
    ("foydali ish koeffitsiyenti", "КПД", "efficiency"),
    ("fik", "КПД", "efficiency"),
    ("oshirish usullari", "методы повышения", "improvement methods"),
    ("bug' turbinasi", "паровая турбина", "steam turbine"),
    ("issiqlik elektr stansiyasi", "тепловая электростанция ТЭС", "thermal power plant"),
    ("issiqlik energetikasi", "теплоэнергетика", "thermal power engineering"),
    ("termodinamika", "техническая термодинамика", "engineering thermodynamics"),
    ("renkin sikli", "цикл Ренкина", "Rankine cycle"),
    ("quyosh fotoelektr", "солнечная фотоэлектрическая электростанция", "solar photovoltaic power plant"),
    ("quyosh elektr", "солнечная электростанция", "solar power plant"),
    ("energiya saqlash", "системы накопления энергии литий-ионный аккумулятор", "battery energy storage system BESS"),
    ("elektr energetikasi", "электроэнергетика силовой трансформатор подстанция", "electrical power systems substation transformer"),
    ("transformator", "силовой трансформатор", "power transformer"),
    ("podstansiya", "электрическая подстанция", "electrical substation"),
    ("energetik audit", "энергоаудит энергетическое обследование ISO 50002", "energy audit building thermal loss"),
    ("energiya samaradorligi", "энергоэффективность энергосбережение", "energy efficiency specific energy consumption"),
    ("issiqlik almashinuvi", "теплообмен теплопередача теплообменник", "heat transfer heat exchanger"),
    ("sanoat energetika", "промышленная теплоэнергетика утилизация тепла когенерация", "industrial energy systems waste heat recovery"),
    ("tutun gazlari", "уходящие дымовые газы", "flue gas heat recovery"),
    ("ekonomayzer", "экономайзер котла", "boiler economizer"),
]

# Pre-sorted glossary (longest Russian term first) for accurate phrase replacement
_SORTED_GLOSSARY = sorted(ENGINEERING_GLOSSARY, key=lambda x: len(x[0]), reverse=True)
_SORTED_SI_UNITS = sorted(SI_UNIT_RU_TO_UZ.items(), key=lambda x: len(x[0]), reverse=True)


@dataclass(frozen=True)
class ExpandedQueries:
    """Multilingual query expansion result."""

    original: str
    ru_query: str
    en_query: str
    detected_lang: str


def detect_query_language(text: str) -> str:
    """Detect whether a query is Russian (Cyrillic), Uzbek (Latin), or English."""
    cyrillic = len(re.findall(r"[А-Яа-яЁё]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    if cyrillic > latin:
        return "ru"
    lower = text.lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'").replace("ʼ", "'").replace("`", "'")
    uz_markers = (
        "qozon",
        "foydali",
        "koeffitsiyent",
        "oshirish",
        "issiqlik",
        "quyosh",
        "elektr",
        "energiya",
        "usullari",
        "tizim",
        "quvvat",
        "harorat",
        "bosim",
        "o'",
        "g'",
    )
    if any(m in lower for m in uz_markers):
        return "uz"
    return "en"


def expand_query_multilingual(query: str) -> ExpandedQueries:
    """Expand an Uzbek, Russian, or English engineering query into RU and EN search queries."""
    cleaned = re.sub(r"\s+", " ", query.strip())
    lower = cleaned.lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'").replace("ʼ", "'").replace("`", "'")
    lang = detect_query_language(cleaned)

    if lang == "ru":
        en_parts: list[str] = []
        for ru_term, _uz_term, en_term, _tag in _SORTED_GLOSSARY:
            if ru_term in lower and en_term not in en_parts:
                en_parts.append(en_term)
                if len(en_parts) >= 4:
                    break
        en_q = " ".join(en_parts) if en_parts else cleaned
        return ExpandedQueries(original=cleaned, ru_query=cleaned, en_query=en_q, detected_lang="ru")

    if lang == "uz":
        # Exact/substring match against curated Uzbek query map
        for uz_phrase, ru_phrase, en_phrase in UZ_QUERY_EXPANSION_MAP:
            if uz_phrase == lower:
                return ExpandedQueries(original=cleaned, ru_query=ru_phrase, en_query=en_phrase, detected_lang="uz")

        ru_terms: list[str] = []
        en_terms: list[str] = []
        for uz_phrase, ru_phrase, en_phrase in UZ_QUERY_EXPANSION_MAP:
            if uz_phrase in lower:
                if ru_phrase not in ru_terms:
                    ru_terms.append(ru_phrase)
                if en_phrase not in en_terms:
                    en_terms.append(en_phrase)
        ru_q = " ".join(ru_terms[:4]) if ru_terms else cleaned
        en_q = " ".join(en_terms[:4]) if en_terms else cleaned
        return ExpandedQueries(original=cleaned, ru_query=ru_q, en_query=en_q, detected_lang="uz")

    # English query -> map known EN terms to Russian
    ru_parts: list[str] = []
    for ru_term, _uz_term, en_term, _tag in _SORTED_GLOSSARY:
        if en_term.lower() in lower and ru_term not in ru_parts:
            ru_parts.append(ru_term)
            if len(ru_parts) >= 4:
                break
    ru_q = " ".join(ru_parts) if ru_parts else cleaned
    return ExpandedQueries(original=cleaned, ru_query=ru_q, en_query=cleaned, detected_lang="en")


def extract_canonical_concepts(text: str) -> list[str]:
    """Extract language-independent canonical engineering concept tags for cross-lingual embeddings."""
    lower = text.lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'").replace("ʼ", "'").replace("`", "'")
    concepts: list[str] = []
    seen: set[str] = set()
    for ru_term, uz_term, en_term, tag in ENGINEERING_GLOSSARY:
        if tag == "general":
            continue
        if tag in seen:
            continue
        uz_base = uz_term.split("—")[0].split("(")[0].strip().lower()
        if ru_term in lower or en_term.lower() in lower or (uz_base and uz_base in lower):
            seen.add(tag)
            concepts.append(tag)
    return concepts


def translate_ru_to_uz_deterministic(
    text: str,
    *,
    include_bilingual: bool = True,
) -> tuple[str, list[dict[str, str]]]:
    """Deterministically translate Russian engineering text to Uzbek with bilingual terms & SI units.

    Returns (translated_text, terminology_pairs).
    """
    result = text
    terminology_pairs: list[dict[str, str]] = []
    seen_ru: set[str] = set()

    # 1. Replace Russian SI units with standard Uzbek/SI equivalents
    for ru_unit, uz_unit in _SORTED_SI_UNITS:
        result = re.sub(
            rf"(?<![А-Яа-яA-Za-z]){re.escape(ru_unit)}(?![А-Яа-яA-Za-z])",
            uz_unit,
            result,
        )

    # 2. Replace engineering glossary terms (longest-first, case-insensitive)
    # Use temporary placeholders so parenthesized Russian original terms are NEVER
    # re-matched by shorter glossary entries in subsequent iterations.
    placeholders: dict[str, str] = {}
    placeholder_idx = 0

    for ru_term, uz_term, _en_term, tag in _SORTED_GLOSSARY:
        pattern = re.compile(
            rf"(?<![А-Яа-яЁёA-Za-z]){re.escape(ru_term)}(?![А-Яа-яЁёA-Za-z])",
            flags=re.IGNORECASE,
        )
        if not pattern.search(result):
            continue

        is_domain_term = tag != "general"

        def _replacer(
            match: re.Match[str],
            _uz: str = uz_term,
            _ru: str = ru_term,
            _dom: bool = is_domain_term,
        ) -> str:
            nonlocal placeholder_idx
            matched_orig = match.group(0)
            uz_out = _uz[0].upper() + _uz[1:] if matched_orig[0].isupper() and _uz[0].islower() else _uz
            if include_bilingual and _dom and _ru not in seen_ru:
                seen_ru.add(_ru)
                terminology_pairs.append({"ru": matched_orig, "uz": _uz})
                replacement = f"{uz_out} ({matched_orig})"
            else:
                if _ru not in seen_ru and _dom:
                    seen_ru.add(_ru)
                    terminology_pairs.append({"ru": matched_orig, "uz": _uz})
                replacement = uz_out
            token = f"[[GLOSS_{placeholder_idx}]]"
            placeholder_idx += 1
            placeholders[token] = replacement
            return token

        result = pattern.sub(_replacer, result)

    for token, replacement in placeholders.items():
        result = result.replace(token, replacement)

    return result, terminology_pairs
