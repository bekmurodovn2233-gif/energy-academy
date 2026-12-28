"""Official 10-lesson curriculum, 50 topic quiz questions, and 15-question final exam
for Module 4: Energiya auditi (Energy Audit).

Strictly grounded in `Energiya_Auditi_10_Dars_Qollanma.pdf` (34 pages, Tashkent 2026):
O'RQ-940, VMQ-690, VMQ-673, VMQ-277, SHNQ 2.01.04-18/25, SHNQ 2.01.18-24, SHNQ 2.01.01-22,
N. V. Pilipenko (ITMO, 2016), Ye. G. Malyavina (AVOK, 2007), ISO 50002-1, DIN EN 16247, ISO 50001.
"""

from __future__ import annotations

from typing import Any


def _q(
    qid: str,
    uz_q: str,
    ru_q: str,
    en_q: str,
    uz_opts: list[str],
    ru_opts: list[str],
    en_opts: list[str],
    correct: int,
    uz_exp: str,
    ru_exp: str,
    en_exp: str,
    lesson_order: int | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "id": qid,
        "question_i18n": {"uz": uz_q, "ru": ru_q, "en": en_q},
        "options_i18n": {"uz": uz_opts, "ru": ru_opts, "en": en_opts},
        "correct_index": correct,
        "explanation_i18n": {"uz": uz_exp, "ru": ru_exp, "en": en_exp},
    }
    if lesson_order is not None:
        item["lesson_order"] = lesson_order
    return item


def _f(symbol: str, expression: str, unit: str, desc_uz: str, desc_ru: str, desc_en: str) -> dict[str, Any]:
    return {
        "symbol": symbol,
        "expression": expression,
        "unit": unit,
        "description_i18n": {"uz": desc_uz, "ru": desc_ru, "en": desc_en},
    }


AUDIT_LESSONS: list[dict[str, Any]] = [
    {
        "order_index": 1,
        "title_i18n": {
            "uz": "1-dars. Energiya auditi nima? Maqsadi, turlari va O‘zbekiston qonunchiligi",
            "ru": "Урок 1. Что такое энергоаудит? Цели, виды и законодательство Узбекистана",
            "en": "Lesson 1. What Is an Energy Audit? Purpose, Types & Uzbekistan Legislation",
        },
        "content_i18n": {
            "uz": (
                "### 1.1. Energiya auditi mohiyati\n"
                "**Energiya auditi (energetika tekshiruvi)** — bino, inshoot yoki sanoat korxonasida elektr energiyasi, tabiiy gaz, issiqlik energiyasi va suv kabi yoqilg‘i-energetika resurslari (YoER) qanday sarflanayotganini, qayerda isrof bo‘layotganini aniqlash hamda iqtisodiy asoslangan tejash tadbirlarini (ECM) ishlab chiqish jarayonidir.\n\n"
                "N. V. Pilipenko (ITMO, 2016) va ISO 50002 bo‘yicha sifatli audit **3 ta natija** beradi: (1) haqiqiy iste’mol va isrof xaritasi; (2) ECM texnik-iqtisodiy ro‘yxati; (3) rasmiy **energetika pasporti** va A–G toifasi.\n\n"
                "### 1.2. VMQ-690 bo‘yicha 4 ta audit turi\n"
                "- **Dastlabki audit**: obyektda ilk bor o‘tkaziladi, ilk energetika pasporti va 5 yillik reja tuziladi.\n"
                "- **Davriy audit**: odatda 3–5 yilda bir marta tavsiyalar bajarilishini tekshirish uchun.\n"
                "- **Navbatdan tashqari audit**: O‘zenergoinspeksiya talabi bilan yoki sarf keskin oshganda, rekonstruksiyadan so‘ng.\n"
                "- **Ekspress audit**: faqat bitta resurs yoki alohida agregat bo‘yicha 2 oygacha qisqa tekshiruv (dastlabki/davriy audit o‘rnini bosmaydi).\n\n"
                "### 1.3. O‘zbekiston qonunchilik bazasi (2024–2026) va ESKO\n"
                "- **O‘RQ-940 (07.08.2024, 30.12.2025 tahr.)**: majburiy audit, **ESKO** (12-modda — xizmat haqini tejalgan energiya puli hisobidan 3–5 yilda qaytarish) va soliq imtiyozlari (22-modda).\n"
                "- **VMQ-690 (19.10.2024)**: 1-ilova — yillik iste’moli **≥ 500 t.sh.yo.** yoki **≥ 250 t motor yoqilg‘isi** bo‘lgan korxonalar (Davlat energetika reyestri) uchun majburiy audit; 2-ilova — maydoni **> 200 m²** bino va inshootlar uchun energiya auditi va A–G toifalash (2024-yil 1-noyabrdan).\n"
                "- **VMQ-673 (24.10.2025) va VMQ-277 (03.06.2026)**: aholi uy-joylari energiya auditiga **100% subsidiya** (15 kun ichida), quyosh paneli/geliokollektor/qozonga **20%**, issiqlik nasosiga **40%** (50 BHM gacha) subsidiya."
            ),
            "ru": (
                "### 1.1. Суть энергоаудита\n"
                "Энергоаудит — системное обследование потребления ТЭР (электроэнергия, газ, тепло, вода), выявление потерь и разработка экономически обоснованных мер (ECM) с выдачей энергопаспорта и класса A–G.\n\n"
                "### 1.2. Виды аудита (ПКМ-690)\n"
                "Первичный, периодический (раз в 3–5 лет), внеочередной и экспресс-аудит (до 2 мес., не заменяет первичный/периодический).\n\n"
                "### 1.3. Законодательство РУз и ЭСКО\n"
                "ЗРУ-940 (ст. 12 — ЭСКО, ст. 22 — льготы), ПКМ-690 (обязательный порог: ≥ 500 т.у.т. или ≥ 250 т моторного топлива для предприятий; > 200 м² для зданий), ПКМ-673/277 (100% субсидия на аудит жилья, 20% на ФЭС/котлы, 40% до 50 БРВ на тепловые насосы)."
            ),
            "en": (
                "### 1.1. Essence of Energy Auditing\n"
                "An energy audit diagnoses electricity, natural gas, heat, and water consumption to locate waste, build an economically justified ECM plan, and issue an official Energy Passport with an A–G rating.\n\n"
                "### 1.2. Four Audit Types (CM Resolution 690)\n"
                "Initial, Periodic (every 3–5 years), Extraordinary, and Express (up to 2 months; does not replace mandatory initial/periodic audits).\n\n"
                "### 1.3. Uzbekistan Legal Framework & ESCO\n"
                "Law O‘RQ-940 (Art. 12 ESCO, Art. 22 tax incentives), VMQ-690 (mandatory threshold: ≥ 500 tce or ≥ 250 t motor fuel for enterprises; > 200 m² for buildings), and VMQ-673/277 (100% subsidy for residential audits, 20% for PV/boilers, 40% up to 50 BHM for heat pumps)."
            ),
        },
        "formulas": [
            _f("E_chegara", "E_yil ≥ 500 t.sh.yo. (yoki ≥ 250 t motor yoqilg‘isi)", "t.sh.yo./yil", "VMQ-690 bo‘yicha korxonalar uchun majburiy audit chegarasi", "Порог обязательного аудита предприятий (ПКМ-690)", "Mandatory enterprise audit threshold (VMQ-690)"),
            _f("A_chegara", "A_bino > 200 m²", "m²", "VMQ-690 2-ilovasi bo‘yicha A–G toifalash maydon chegarasi", "Порог площади зданий для класса A–G (ПКМ-690)", "Building area threshold for A–G rating (VMQ-690)"),
        ],
        "quiz_data": [
            _q(
                "aud-1-1",
                "VMQ-690 (1-ilova) ga ko‘ra qaysi korxonalar Davlat energetika reyestriga kiritilib, majburiy energiya auditidan o‘tishi shart?",
                "Какие предприятия подлежат обязательному энергоаудиту по ПКМ-690 (Прил. 1)?",
                "Which enterprises must undergo mandatory energy audits under VMQ-690 (Annex 1)?",
                [
                    "Yillik iste’moli ≥ 500 t.sh.yo. yoki ≥ 250 t motor yoqilg‘isi bo‘lgan yuridik shaxslar",
                    "Yillik iste’moli ≥ 50 t.sh.yo. bo‘lgan barcha do‘konlar",
                    "Faqat davlat ulushi 100% bo‘lgan zavodlar",
                    "Faqat tabiiy gaz iste’mol qilmaydigan korxonalar",
                ],
                [
                    "Юрлица с годовым потреблением ≥ 500 т.у.т. или ≥ 250 т моторного топлива",
                    "Все магазины с потреблением ≥ 50 т.у.т.",
                    "Только заводы со 100% госдолей",
                    "Только предприятия без газа",
                ],
                [
                    "Legal entities consuming ≥ 500 tce/yr or ≥ 250 t/yr of motor fuel",
                    "All shops consuming ≥ 50 tce/yr",
                    "Only 100% state-owned factories",
                    "Only non-gas enterprises",
                ],
                0,
                "VMQ-690 1-ilovasida majburiy chegara 500 t.sh.yo. yoki 250 tonna motor yoqilg‘isi etib belgilangan.",
                "ПКМ-690 устанавливает порог ≥ 500 т.у.т. или ≥ 250 т моторного топлива.",
                "VMQ-690 sets the mandatory enterprise threshold at ≥ 500 tce or ≥ 250 t motor fuel.",
            ),
            _q(
                "aud-1-2",
                "VMQ-690 (2-ilova) bo‘yicha A–G energiya samaradorligi toifalash tizimi qaysi maydondan boshlab bino va inshootlarga joriy etilgan?",
                "С какой площади зданий применяется классификация A–G по ПКМ-690 (Прил. 2)?",
                "From what building floor area does the A–G energy rating apply under VMQ-690?",
                ["200 m² dan ortiq", "50 m² dan ortiq", "1 000 m² dan ortiq", "5 000 m² dan ortiq"],
                ["Более 200 м²", "Более 50 м²", "Более 1 000 м²", "Более 5 000 м²"],
                ["Over 200 m²", "Over 50 m²", "Over 1,000 m²", "Over 5,000 m²"],
                0,
                "2024-yil 1-noyabrdan foydalanish maydoni 200 m² dan ortiq bino va inshootlar uchun A–G toifalash joriy etilgan.",
                "С 1 ноября 2024 г. шкала A–G применяется для зданий площадью более 200 м².",
                "Since Nov 1, 2024, A–G rating applies to buildings exceeding 200 m².",
            ),
            _q(
                "aud-1-3",
                "Ekspress energiya auditining asosiy cheklovi nimada?",
                "В чём главное ограничение экспресс-энергоаудита?",
                "What is the key limitation of an express energy audit?",
                [
                    "2 oygacha bajariladi va dastlabki yoki davriy audit o‘rnini bosmaydi",
                    "Faqat yoz oylarida o‘tkaziladi",
                    "Unda o‘lchov asboblaridan foydalanish taqiqlanadi",
                    "U faqat turar joy uylarida qo‘llaniladi",
                ],
                [
                    "Выполняется до 2 месяцев и не заменяет первичный или периодический аудит",
                    "Проводится только летом",
                    "Запрещено использовать приборы",
                    "Применяется только для жилых домов",
                ],
                [
                    "Takes up to 2 months and does not replace an initial or periodic audit",
                    "Conducted only in summer",
                    "Instruments are forbidden",
                    "Applies only to residential houses",
                ],
                0,
                "VMQ-690 bo‘yicha ekspress audit bitta resurs/agregat uchun qisqa (≤ 2 oy) tekshiruv bo‘lib, to‘liq audit o‘rnini bosmaydi.",
                "Экспресс-аудит (до 2 мес.) проверяет один ресурс/агрегат и не заменяет полный аудит.",
                "An express audit (≤ 2 months) checks one resource/unit and does not replace a full audit.",
            ),
            _q(
                "aud-1-4",
                "O‘RQ-940 qonunining 12-moddasida belgilangan ESKO modeli qanday ishlaydi?",
                "Как работает модель ЭСКО согласно ст. 12 Закона ЗРУ-940?",
                "How does the ESCO model under Article 12 of Law O‘RQ-940 operate?",
                [
                    "ESKO uskunalarni o‘z hisobidan o‘rnatadi va xizmat haqini kelajakda tejalgan energiya pulidan qaytarib oladi",
                    "Buyurtmachi 100% oldindan naqd pul to‘laydi",
                    "Davlat barcha zavodlarga bepul qozon tarqatadi",
                    "Faqat elektr hisoblagichni almashtirish bilan cheklanadi",
                ],
                [
                    "ЭСКО устанавливает оборудование за свой счёт и возвращает затраты из будущей экономии энергии",
                    "Заказчик оплачивает 100% авансом",
                    "Государство бесплатно раздаёт котлы",
                    "Ограничивается заменой электросчётчика",
                ],
                [
                    "The ESCO finances equipment upfront and recovers payment from future energy savings",
                    "The client pays 100% upfront",
                    "The state distributes free boilers",
                    "Limited to replacing electricity meters",
                ],
                0,
                "ESKO modeli buyurtmachiga katta boshlang‘ich mablag‘siz energiya tejovchi modernizatsiya o‘tkazish imkonini beradi.",
                "Модель ЭСКО позволяет провести модернизацию без крупных начальных вложений заказчика.",
                "ESCO enables energy upgrades without large upfront capital from the client.",
            ),
            _q(
                "aud-1-5",
                "VMQ-673 qaroriga muvofiq aholi uy-joylari energiya auditi xarajati davlat tomonidan necha foiz subsidiya qilinadi?",
                "Какую долю стоимости энергоаудита жилья субсидирует государство по ПКМ-673?",
                "What percentage of residential energy audit cost is subsidized by the state under VMQ-673?",
                ["100%", "50%", "20%", "10%"],
                ["100%", "50%", "20%", "10%"],
                ["100%", "50%", "20%", "10%"],
                0,
                "VMQ-673 bo‘yicha aholi uy-joylari energiya auditi 100% davlat tomonidan subsidiya qilinadi (15 kun ichida bajariladi).",
                "По ПКМ-673 энергоаудит жилья населения субсидируется на 100% (выполняется за 15 дней).",
                "Under VMQ-673, residential energy audits receive a 100% state subsidy (completed within 15 days).",
            ),
        ],
    },
    {
        "order_index": 2,
        "title_i18n": {
            "uz": "2-dars. Energiya resurslari, o‘lchov birliklari va CO₂ emissiya hisobi",
            "ru": "Урок 2. Энергоресурсы, единицы измерения и расчёт выбросов CO₂",
            "en": "Lesson 2. Energy Resources, Unit Conversions & CO₂ Emissions",
        },
        "content_i18n": {
            "uz": (
                "### 2.1. Quvvat (kVt) va Energiya (kVt·soat)\n"
                "**Quvvat ($P$, kVt)** — oniy ish bajarish tezligi; **Energiya ($E = P \\cdot t$, kVt·soat)** — vaqt davomida sarflangan jami hajm. Yillik sarf: $E_{\\text{yil}} = P \\cdot k_{\\text{yuk}} \\cdot t_{\\text{yil}}$.\n\n"
                "### 2.2. Yagona birliklarga o‘tkazish jadvali\n"
                "- **1 kVt·soat** = 0,0036 GJ (3,6 MJ) = **0,0001228 t.sh.yo.**\n"
                "- **1 Gkal** = **1 163,0 kVt·soat** = 4,1868 GJ = **0,14286 t.sh.yo.**\n"
                "- **1 m³ tabiiy gaz (O‘zbekiston)** = **9,239 kVt·soat** (33,26 MJ) = **0,001135 t.sh.yo.**\n"
                "- **1 t.sh.yo.** = **8 141,0 kVt·soat** = **29,308 GJ** (7 000 kkal/kg etalon yoqilg‘i).\n\n"
                "### 2.3. Birlamchi energiya, EUI va CO₂ emissiyasi\n"
                "Rozetkadagi 1 kVt·soat elektr (yakuniy energiya) uchun IES da ~2,5–2,8 kVt·soat gaz yoqiladi (birlamchi koeffitsiyent). Binolarni taqqoslash mezoni: **EUI** = $E_{\\text{jami}} / A$ (kVt·soat/(m²·yil)).\n"
                "O‘zbekiston tarmog‘i bo‘yicha (IGES 2024): elektr **0,577 kg CO₂/kVt·soat**, tabiiy gaz **1,96 kg CO₂/m³**:\n"
                "$$M_{\\text{CO}_2} = \\frac{E_{\\text{el}} \\cdot 0{,}577 + V_{\\text{gaz}} \\cdot 1{,}96}{1000}\\quad (\\text{tonna CO}_2/\\text{yil})$$"
            ),
            "ru": (
                "### 2.1. Мощность и энергия\n"
                "$E = P \\cdot t$, годовое потребление $E_{\\text{год}} = P \\cdot k_{\\text{загр}} \\cdot t_{\\text{год}}$.\n\n"
                "### 2.2. Перевод в единые единицы\n"
                "1 Гкал = 1 163 кВт·ч = 4,1868 ГДж = 0,14286 т.у.т.; 1 т.у.т. = 8 141 кВт·ч = 29,308 ГДж; 1 м³ газа РУз = 9,239 кВт·ч (33,26 МДж).\n\n"
                "### 2.3. EUI и выбросы CO₂\n"
                "Фактор выбросов энергосети Узбекистана (IGES 2024): 0,577 кг CO₂/кВт·ч; природный газ: 1,96 кг CO₂/м³."
            ),
            "en": (
                "### 2.1. Power vs. Energy\n"
                "Power ($P$, kW) is instantaneous rate; energy ($E = P \\cdot t$, kWh) is total consumption over time.\n\n"
                "### 2.2. Standard Conversions\n"
                "1 Gcal = 1,163 kWh = 4.1868 GJ = 0.14286 tce; 1 tce = 8,141 kWh = 29.308 GJ; 1 m³ Uzbekistan natural gas = 9.239 kWh (33.26 MJ).\n\n"
                "### 2.3. EUI & CO₂ Emissions\n"
                "Uzbekistan grid emission factor (IGES 2024): 0.577 kg CO₂/kWh; natural gas: 1.96 kg CO₂/m³."
            ),
        },
        "formulas": [
            _f("E", "E = P · t ; E_yil = P · k_yuk · t_yil", "kVt·soat", "Quvvat va ishlash vaqti bo‘yicha energiya sarfi", "Потребление энергии по мощности и времени", "Energy consumption from power and operating hours"),
            _f("M_CO2", "M_CO2 = (E_el · 0,577 + V_gaz · 1,96) / 1000", "t CO₂/yil", "O‘zbekiston tarmog‘i bo‘yicha yillik CO₂ tashlamasi (IGES 2024)", "Годовые выбросы CO₂ для сети РУз (IGES 2024)", "Annual CO₂ emissions for Uzbekistan grid (IGES 2024)"),
        ],
        "quiz_data": [
            _q(
                "aud-2-1",
                "1 tonna shartli yoqilg‘i (t.sh.yo.) necha kVt·soat va necha GJ ga teng?",
                "Чему равна 1 тонна условного топлива (т.у.т.) в кВт·ч и ГДж?",
                "How many kWh and GJ equal 1 tonne of coal equivalent (tce)?",
                ["8 141 kVt·soat va 29,308 GJ", "1 163 kVt·soat va 4,1868 GJ", "1 000 kVt·soat va 3,6 GJ", "9 239 kVt·soat va 33,26 GJ"],
                ["8 141 кВт·ч и 29,308 ГДж", "1 163 кВт·ч и 4,1868 ГДж", "1 000 кВт·ч и 3,6 ГДж", "9 239 кВт·ч и 33,26 ГДж"],
                ["8,141 kWh and 29.308 GJ", "1,163 kWh and 4.1868 GJ", "1,000 kWh and 3.6 GJ", "9,239 kWh and 33.26 GJ"],
                0,
                "Etalon shartli yoqilg‘i (7 000 kkal/kg) 29,308 GJ yoki 8 141 kVt·soat ga teng.",
                "Эталонное условное топливо (7 000 ккал/кг) равно 29,308 ГДж или 8 141 кВт·ч.",
                "1 tce (7,000 kcal/kg) equals 29.308 GJ or 8,141 kWh.",
            ),
            _q(
                "aud-2-2",
                "O‘zbekiston turar joy binolari energiya balansida 1 m³ tabiiy gazning yagona issiqlik ekvivalenti qancha olinadi?",
                "Какой единый тепловой эквивалент 1 м³ природного газа принят для баланса зданий в РУз?",
                "What unified thermal equivalent is adopted for 1 m³ of natural gas in Uzbekistan building audits?",
                ["9,239 kVt·soat (33,26 MJ)", "1,163 kVt·soat (4,18 MJ)", "3,600 kVt·soat (12,96 MJ)", "15,500 kVt·soat (55,8 MJ)"],
                ["9,239 кВт·ч (33,26 МДж)", "1,163 кВт·ч (4,18 МДж)", "3,600 кВт·ч (12,96 МДж)", "15,500 кВт·ч (55,8 МДж)"],
                ["9.239 kWh (33.26 MJ)", "1.163 kWh (4.18 MJ)", "3.600 kWh (12.96 MJ)", "15.500 kWh (55.8 MJ)"],
                0,
                "Barcha boblararo jadval uyg‘unligi uchun 1 m³ tabiiy gaz = 9,239 kVt·soat (33,26 MJ) qabul qilinadi.",
                "Для согласованности расчётов принято 1 м³ газа = 9,239 кВт·ч (33,26 МДж).",
                "For consistent calculations across audit tables, 1 m³ natural gas = 9.239 kWh (33.26 MJ).",
            ),
            _q(
                "aud-2-3",
                "IGES 2024 ma’lumotlariga ko‘ra O‘zbekiston elektr tarmog‘i uchun CO₂ emissiya omili qancha?",
                "Каков фактор выбросов CO₂ для электросети Узбекистана по данным IGES 2024?",
                "What is Uzbekistan's grid electricity CO₂ emission factor according to IGES 2024?",
                ["0,577 kg CO₂/kVt·soat", "0,120 kg CO₂/kVt·soat", "1,960 kg CO₂/kVt·soat", "0,050 kg CO₂/kVt·soat"],
                ["0,577 кг CO₂/кВт·ч", "0,120 кг CO₂/кВт·ч", "1,960 кг CO₂/кВт·ч", "0,050 кг CO₂/кВт·ч"],
                ["0.577 kg CO₂/kWh", "0.120 kg CO₂/kWh", "1.960 kg CO₂/kWh", "0.050 kg CO₂/kWh"],
                0,
                "O‘zbekiston elektr tarmog‘i asosan gazli IESlarga tayanganligi sababli omil 0,577 kg CO₂/kVt·soat.",
                "Поскольку генерация РУз основана на газовых ТЭС, фактор равен 0,577 кг CO₂/кВт·ч.",
                "Because Uzbekistan relies primarily on gas-fired TPPs, the grid factor is 0.577 kg CO₂/kWh.",
            ),
            _q(
                "aud-2-4",
                "100 Gkal issiqlik energiyasi necha kVt·soat ga teng?",
                "Сколько кВт·ч составляет 100 Гкал тепловой энергии?",
                "How many kWh is 100 Gcal of thermal energy?",
                ["116 300 kVt·soat", "11 630 kVt·soat", "81 410 kVt·soat", "92 390 kVt·soat"],
                ["116 300 кВт·ч", "11 630 кВт·ч", "81 410 кВт·ч", "92 390 кВт·ч"],
                ["116,300 kWh", "11,630 kWh", "81,410 kWh", "92,390 kWh"],
                0,
                "1 Gkal = 1 163 kVt·soat bo‘lgani uchun 100 × 1 163 = 116 300 kVt·soat.",
                "Поскольку 1 Гкал = 1 163 кВт·ч, 100 × 1 163 = 116 300 кВт·ч.",
                "Since 1 Gcal = 1,163 kWh, 100 × 1,163 = 116,300 kWh.",
            ),
            _q(
                "aud-2-5",
                "2 kVt quvvatli elektr isitkich kuniga 5 soat ishlasa, 30 kunda qancha energiya sarflaydi?",
                "Сколько энергии потребит обогреватель 2 кВт за 30 дней при работе 5 ч/день?",
                "How much energy does a 2 kW heater consume in 30 days running 5 hours/day?",
                ["300 kVt·soat", "60 kVt·soat", "150 kVt·soat", "600 kVt·soat"],
                ["300 кВт·ч", "60 кВт·ч", "150 кВт·ч", "600 кВт·ч"],
                ["300 kWh", "60 kWh", "150 kWh", "600 kWh"],
                0,
                "E = P · t = 2 kVt × (5 soat × 30 kun) = 2 × 150 = 300 kVt·soat.",
                "E = P · t = 2 кВт × 150 ч = 300 кВт·ч.",
                "E = P · t = 2 kW × 150 h = 300 kWh.",
            ),
        ],
    },
    {
        "order_index": 3,
        "title_i18n": {
            "uz": "3-dars. Energiya auditi bosqichlari va bazaviy ma’lumotlarni yig‘ish",
            "ru": "Урок 3. Этапы энергоаудита и сбор базовых данных",
            "en": "Lesson 3. Energy Audit Stages & Baseline Data Collection",
        },
        "content_i18n": {
            "uz": (
                "### 3.1. VMQ-690 va ISO 50002-1 bo‘yicha 6 bosqichli sikl\n"
                "1) Shartnoma va audit dasturi → 2) Hujjat va 3–5 yillik statistika yig‘ish → 3) Vizual ko‘rik va instrumental o‘lchovlar → 4) Energiya balansi va tahlil → 5) ECM reja va iqtisodiy baho → 6) Yakuniy hisobot va A–G energetika pasporti.\n\n"
                "### 3.2. Dastlabki hujjatlar paketi va javobgarlik\n"
                "VMQ-690 ga ko‘ra hujjatlarning haqqoniyligiga **buyurtmachi**, tahlil va xulosaning to‘g‘riligiga **energiya auditori** javobgardir. Binolar uchun kamida **oxirgi 3 yil**, sanoat korxonalari uchun **oxirgi 5 yil** oylik fakturalari, kadastr, uskunalar ro‘yxati va foydalanuvchilar so‘rovnomasi (VMQ-690, 27-band) yig‘iladi.\n\n"
                "### 3.3. Bazaviy chiziq (Baseline), anomaliyalar va HDD normalizatsiyasi\n"
                "Oylik iste’mol **bazaviy yuklama (baseload)** (yoritish, server, issiq suv) va **mavsumiy yuklama** (qishki isitish, yozgi sovutish) ga ajratiladi. Hisoblagichda bir oy «0,000 Gkal» chiqib qolsa, taxmin bilan to‘ldirilmaydi — aktda qayd etilib asbob bilan tekshiriladi.\n"
                "Yillararo taqqoslash uchun ob-havo (**HDD**) bo‘yicha normalizatsiya qilinadi:\n"
                "$$\\text{EnPI} = \\frac{E_{\\text{davr}}}{X}, \\qquad E_{\\text{norm}} = E_{\\text{fakt}} \\cdot \\frac{\\text{HDD}_{\\text{me’yor}}}{\\text{HDD}_{\\text{fakt}}}$$"
            ),
            "ru": (
                "### 3.1. 6 этапов энергоаудита (ПКМ-690, ISO 50002-1)\n"
                "Договор → Сбор статистики за 3 года (здания) / 5 лет (предприятия) → Инструментальное обследование → Энергобаланс → План ECM → Отчёт и энергопаспорт A–G.\n\n"
                "### 3.2. Базовая линия и нормализация\n"
                "Разделение на базовую (baseload) и сезонную нагрузки; аномалии («0,000 Гкал») фиксируются в акте, а не додумываются. Нормализация по градусо-суткам (HDD): $E_{\\text{норм}} = E_{\\text{факт}} \\cdot \\text{HDD}_{\\text{норм}} / \\text{HDD}_{\\text{факт}}$."
            ),
            "en": (
                "### 3.1. 6-Stage Audit Cycle (VMQ-690, ISO 50002-1)\n"
                "Contract & plan → 3-yr (buildings) / 5-yr (industry) data collection → Field measurements → Energy balance → ECM & economics → Final report & A–G Passport.\n\n"
                "### 3.2. Energy Baseline & Normalization\n"
                "Separate baseload from seasonal load; document meter anomalies (e.g., 0.000 Gcal) rather than guessing. Normalize across years by heating degree-days (HDD): $E_{\\text{norm}} = E_{\\text{actual}} \\cdot \\text{HDD}_{\\text{std}} / \\text{HDD}_{\\text{actual}}$."
            ),
        },
        "formulas": [
            _f("EnPI", "EnPI = E_davr / X", "kVt·soat/birlik", "Solishtirma energiya samaradorligi ko‘rsatkichi", "Удельный показатель энергоэффективности", "Energy Performance Indicator"),
            _f("E_norm", "E_norm = E_fakt · (HDD_me’yor / HDD_fakt)", "kVt·soat/yil", "Ob-havo (HDD) bo‘yicha normalizatsiya qilingan iste’mol", "Потребление, нормализованное по HDD", "Weather-normalized energy consumption"),
        ],
        "quiz_data": [
            _q(
                "aud-3-1",
                "Energiya auditida binolar va sanoat korxonalari uchun kamida necha yillik oylik fakturalar yig‘iladi?",
                "За сколько лет собираются ежемесячные счета при аудите зданий и предприятий?",
                "How many years of monthly utility bills are collected for buildings vs. industrial facilities?",
                ["Binolar — 3 yil, sanoat — 5 yil", "Binolar — 1 oy, sanoat — 6 oy", "Har ikkisida faqat 1 yil", "Binolar — 10 yil, sanoat — 1 yil"],
                ["Здания — 3 года, предприятия — 5 лет", "Здания — 1 мес., предприятия — 6 мес.", "Для обоих только 1 год", "Здания — 10 лет, предприятия — 1 год"],
                ["Buildings — 3 years, industry — 5 years", "Buildings — 1 month, industry — 6 months", "Only 1 year for both", "Buildings — 10 years, industry — 1 year"],
                0,
                "Bino auditida kamida oxirgi 3 yil, sanoat auditida esa 5 yillik statistika yig‘iladi.",
                "Для зданий требуется статистика минимум за 3 года, для предприятий — за 5 лет.",
                "Building audits require at least 3 years of data; industrial audits require 5 years.",
            ),
            _q(
                "aud-3-2",
                "VMQ-690 ga ko‘ra taqdim etilgan hujjatlarning haqqoniyligiga kim javobgar?",
                "Кто отвечает за достоверность исходных документов по ПКМ-690?",
                "Who is legally responsible for the accuracy of provided source documents under VMQ-690?",
                ["Buyurtmachi (tahlil va xulosaga — energiya auditori)", "Faqat energiya auditori", "Faqat kadastr xizmati", "Hech kim javobgar emas"],
                ["Заказчик (за анализ и выводы — энергоаудитор)", "Только энергоаудитор", "Только кадастровая служба", "Никто не отвечает"],
                ["The client (while the energy auditor is responsible for analysis and conclusions)", "Only the energy auditor", "Only the cadastre office", "Nobody"],
                0,
                "Hujjatlarning haqqoniyligiga buyurtmachi, muhandislik tahlili va xulosaga auditor javobgar.",
                "За достоверность данных отвечает заказчик, за расчёты и заключение — аудитор.",
                "The client is responsible for source data accuracy; the auditor for analysis and conclusions.",
            ),
            _q(
                "aud-3-3",
                "Hisoblagich ma’lumotida bir oy «0,000 Gkal» chiqib qolsa, auditor qanday yo‘l tutishi shart?",
                "Как должен поступить аудитор, если за один месяц в показаниях стоит «0,000 Гкал»?",
                "What must an auditor do if a monthly meter reading shows '0.000 Gcal'?",
                [
                    "Taxmin bilan to‘ldirmaydi, balki aktda ochiq qayd etadi va o‘lchov asbobi bilan tekshiradi",
                    "O‘rtacha qiymatni yashirincha yozib qo‘yadi",
                    "O‘sha oyni hisobotdan butunlay o‘chiradi",
                    "Bino isitilmagan deb hisoblaydi",
                ],
                [
                    "Не додумывает, а фиксирует в акте и проверяет приборами",
                    "Тайно подставляет среднее значение",
                    "Удаляет этот месяц из отчёта",
                    "Считает, что здание не отапливалось",
                ],
                [
                    "Never guess—document the anomaly openly in the protocol and verify with instruments",
                    "Silently fill in an average value",
                    "Delete that month from the report",
                    "Assume the building had no heating",
                ],
                0,
                "Anomaliyalarni taxmin bilan to‘ldirish qat’iyan man etiladi — aktda qayd etib instrumental tekshirish shart.",
                "Запрещено заполнять пробелы догадками — требуется фиксация в акте и проверка.",
                "Anomalies must never be guessed; they must be logged and verified instrumentally.",
            ),
            _q(
                "aud-3-4",
                "Iliq qishda (HDD_fakt = 2 100) bino 63 000 kVt·soat sarfladi. Me’yoriy qishda (HDD_me’yor = 2 400) normalizatsiyalangan sarf qancha?",
                "В тёплую зиму (HDD=2100) расход составил 63 000 кВт·ч. Каков нормализованный расход при HDD=2400?",
                "In a mild winter (HDD=2,100) heating used 63,000 kWh. What is the normalized demand at standard HDD=2,400?",
                ["72 000 kVt·soat/yil", "55 125 kVt·soat/yil", "63 000 kVt·soat/yil", "84 000 kVt·soat/yil"],
                ["72 000 кВт·ч/год", "55 125 кВт·ч/год", "63 000 кВт·ч/год", "84 000 кВт·ч/год"],
                ["72,000 kWh/yr", "55,125 kWh/yr", "63,000 kWh/yr", "84,000 kWh/yr"],
                0,
                "E_norm = 63 000 × (2 400 / 2 100) = 72 000 kVt·soat/yil.",
                "E_норм = 63 000 × (2 400 / 2 100) = 72 000 кВт·ч/год.",
                "E_norm = 63,000 × (2,400 / 2,100) = 72,000 kWh/yr.",
            ),
            _q(
                "aud-3-5",
                "Yozgi (isitishsiz) oylarda oylik gaz sarfi 450 m³/oy, yillik jami gaz esa 18 400 m³ bo‘lsa, isitishga necha m³ gaz ketgan?",
                "Летом расход газа 450 м³/мес., за год 18 400 м³. Сколько газа ушло на отопление?",
                "If non-heating summer gas use is 450 m³/month and annual total is 18,400 m³, how much gas went to heating?",
                ["13 000 m³/yil (70,7%)", "5 400 m³/yil (29,3%)", "17 950 m³/yil", "9 200 m³/yil"],
                ["13 000 м³/год (70,7%)", "5 400 м³/год (29,3%)", "17 950 м³/год", "9 200 м³/год"],
                ["13,000 m³/yr (70.7%)", "5,400 m³/yr (29.3%)", "17,950 m³/yr", "9,200 m³/yr"],
                0,
                "Yillik bazaviy (issiq suv) sarf: 450 × 12 = 5 400 m³; isitish: 18 400 − 5 400 = 13 000 m³/yil.",
                "Базовый расход ГВС: 450 × 12 = 5 400 м³; отопление: 18 400 − 5 400 = 13 000 м³/год.",
                "Annual baseload DHW: 450 × 12 = 5,400 m³; space heating: 18,400 − 5,400 = 13,000 m³/yr.",
            ),
        ],
    },
    {
        "order_index": 4,
        "title_i18n": {
            "uz": "4-dars. Instrumental tekshiruv va zamonaviy o‘lchov asboblari",
            "ru": "Урок 4. Инструментальное обследование и современные приборы",
            "en": "Lesson 4. Instrumental Inspection & Modern Measurement Tools",
        },
        "content_i18n": {
            "uz": (
                "### 4.1. Energiya auditorining 7 ta asosiy asbobi\n"
                "VMQ-690 talabiga ko‘ra barcha asboblar **davlat metrologik qiyoslovidan (kalibrovkadan)** o‘tgan bo‘lishi shart:\n"
                "1. **Teplovizor (IR kamera)** — sirt harorati termogrammasi (issiqlik ko‘priklari, izolyatsiya uzilishi, qizigan kontaktlar).\n"
                "2. **Elektr sifat analizatori** — $U, I, P, Q, S, \\cos\\varphi$, garmonikalar (THD), fazalar nomutanosibligi.\n"
                "3. **Tutun gazi analizatori** — $\\text{O}_2, \\text{CO}, \\text{CO}_2, \\text{NO}_x$ va tutun harorati (qozon FIK va chala yonish).\n"
                "4. **Ultratovushli sarf o‘lchagich** — quvurni kesmasdan suv/issiqlik tashuvchi tezligi (m³/soat).\n"
                "5. **Pirometr** — nuqtaviy kontaktsiz sirt harorati.\n"
                "6. **Lyuksmetr** — yoritilganlik darajasi (Lyuks, lk).\n"
                "7. **Termoanemometr va gigrometr** — havo tezligi (m/s), harorat va namlik (%).\n\n"
                "### 4.2. Teplovizion tekshiruvning 4 oltin qoidasi (Pilipenko)\n"
                "1) Ichki va tashqi harorat farqi **$\\Delta T \\ge 10\\text{–}15\\ ^\\circ\\text{C}$** (O‘zbekistonda noyabr–fevral); 2) To‘g‘ridan-to‘g‘ri quyosh nuri tushmasligi (ertalab yoki bulutli kun); 3) Shamol **$< 5\\ \\text{m/s}$** va quruq devor; 4) Nurlanish koeffitsiyenti ($\\varepsilon$): g‘isht/suvoq $0{,}92\\text{–}0{,}95$, yaltiroq metall $0{,}10\\text{–}0{,}25$ (mat lenta yopishtirib o‘lchanadi).\n\n"
                "### 4.3. Havo sarfi va nisbiy xatolik\n"
                "$$\\delta = \\frac{|X_{\\text{o‘lch}} - X_{\\text{haq}}|}{X_{\\text{haq}}} \\cdot 100\\%, \\qquad L_{\\text{havo}} = 3600 \\cdot F \\cdot v\\ (\\text{m}^3/\\text{soat})$$"
            ),
            "ru": (
                "### 4.1. 7 основных приборов энергоаудитора\n"
                "Все приборы должны иметь госповерку: тепловизор, анализатор качества электроэнергии, газоанализатор дымовых газов, ультразвуковой расходомер (без врезки в трубу), пирометр, люксметр, термоанемометр/гигрометр.\n\n"
                "### 4.2. 4 правила тепловизионной съёмки\n"
                "$\\Delta T \\ge 10\\text{–}15\\ ^\\circ\\text{C}$, без прямого солнца, ветер $< 5$ м/с, корректный коэффициент излучения $\\varepsilon$ (кирпич 0,92–0,95; блестящий металл — через матовую ленту)."
            ),
            "en": (
                "### 4.1. Seven Core Audit Instruments\n"
                "All tools require state metrological calibration: thermal imaging camera, power quality analyzer, flue gas analyzer, clamp-on ultrasonic flowmeter, IR pyrometer, lux meter, and thermo-anemometer/hygrometer.\n\n"
                "### 4.2. Four Golden Rules of Thermography\n"
                "Indoor-outdoor $\\Delta T \\ge 10\\text{–}15\\ ^\\circ\\text{C}$, no direct sunlight, wind $< 5\\ \\text{m/s}$ and dry surfaces, and accurate emissivity $\\varepsilon$ (brick 0.92–0.95; shiny metal requires matte tape)."
            ),
        },
        "formulas": [
            _f("δ", "δ = |X_o‘lch − X_haq| / X_haq · 100%", "%", "Nisbiy o‘lchov xatoligi (Pilipenko usuli)", "Относительная погрешность измерения", "Relative measurement error"),
            _f("L_havo", "L_havo = 3600 · F · v", "m³/soat", "Ventilyatsiya kanali havo sarfi", "Расход воздуха в вентканале", "Ventilation duct airflow rate"),
        ],
        "quiz_data": [
            _q(
                "aud-4-1",
                "Binoni teplovizorda to‘g‘ri tekshirish uchun ichki va tashqi havo harorati farqi kamida qancha bo‘lishi shart?",
                "Какова минимальная разница температур ΔT для корректной тепловизионной съёмки здания?",
                "What minimum indoor-outdoor temperature difference ΔT is required for valid building thermography?",
                ["ΔT ≥ 10–15 °C", "ΔT ≥ 1–2 °C", "ΔT ≥ 40 °C", "Harorat farqining ahamiyati yo‘q"],
                ["ΔT ≥ 10–15 °C", "ΔT ≥ 1–2 °C", "ΔT ≥ 40 °C", "Разница не важна"],
                ["ΔT ≥ 10–15 °C", "ΔT ≥ 1–2 °C", "ΔT ≥ 40 °C", "Temperature difference does not matter"],
                0,
                "Issiqlik ko‘priklari aniq ko‘rinishi uchun ΔT ≥ 10–15 °C, shamol < 5 m/s va quyosh nuri tushmasligi kerak.",
                "Для чёткой термограммы нужны ΔT ≥ 10–15 °C, ветер < 5 м/с и отсутствие солнца.",
                "Clear thermal anomalies require ΔT ≥ 10–15 °C, wind < 5 m/s, and no direct sun.",
            ),
            _q(
                "aud-4-2",
                "Yaltiroq bo‘yalmagan metall (alyuminiy/po‘lat) quvurni pirometr yoki teplovizorda o‘lchashda nima uchun mat lenta yopishtiriladi?",
                "Зачем на блестящую металлическую трубу клеят матовую ленту перед измерением пирометром?",
                "Why is matte tape applied to a shiny metal pipe before measuring with a pyrometer or thermal camera?",
                [
                    "Yaltiroq metallning nurlanish koeffitsiyenti juda past (ε ≈ 0,10–0,25) bo‘lib, asbob aks etgan nurni o‘lchab xato ko‘rsatadi",
                    "Quvurni sovutish uchun",
                    "Metallni zangdan himoyalash uchun",
                    "Asbob batareyasini tejash uchun",
                ],
                [
                    "У блестящего металла низкий ε ≈ 0,10–0,25, прибор отражает фон и ошибается",
                    "Для охлаждения трубы",
                    "Для защиты от ржавчины",
                    "Для экономии батареи прибора",
                ],
                [
                    "Shiny metal has very low emissivity (ε ≈ 0.10–0.25), causing reflections and false readings",
                    "To cool the pipe down",
                    "To prevent corrosion",
                    "To save instrument battery",
                ],
                0,
                "Mat lenta ε ≈ 0,95 berib, aniq haqiqiy sirt haroratini o‘lchash imkonini beradi.",
                "Матовая лента даёт ε ≈ 0,95 и позволяет измерить истинную температуру.",
                "Matte tape provides ε ≈ 0.95 for accurate surface temperature measurement.",
            ),
            _q(
                "aud-4-3",
                "Quvurni kesmasdan turib ichidagi issiq suv sarfini (m³/soat) qaysi asbob bilan o‘lchash mumkin?",
                "Каким прибором измеряют расход воды в трубе без её разрезания?",
                "Which instrument measures water flow rate in a pipe without cutting into it?",
                ["Ultratovushli sarf o‘lchagich", "Lyuksmetr", "Tutun gazi analizatori", "Gigrometr"],
                ["Ультразвуковой расходомер", "Люксметр", "Газоанализатор", "Гигрометр"],
                ["Clamp-on ultrasonic flowmeter", "Lux meter", "Flue gas analyzer", "Hygrometer"],
                0,
                "Qisqichli ultratovushli sarf o‘lchagich quvur ustidan o‘rnatilib nasos unumdorligini tekshiradi.",
                "Накладной ультразвуковой расходомер измеряет поток без врезки в трубопровод.",
                "A clamp-on ultrasonic flowmeter measures flow externally without pipe modification.",
            ),
            _q(
                "aud-4-4",
                "0,4 m × 0,5 m o‘lchamli ventilyatsiya kanalida havo tezligi v = 3,5 m/s bo‘lsa, soatlik havo sarfi qancha?",
                "В вентканале 0,4 × 0,5 м скорость воздуха 3,5 м/с. Каков часовой расход?",
                "In a 0.4 m × 0.5 m duct with air velocity v = 3.5 m/s, what is the hourly airflow?",
                ["2 520 m³/soat", "700 m³/soat", "1 260 m³/soat", "3 500 m³/soat"],
                ["2 520 м³/ч", "700 м³/ч", "1 260 м³/ч", "3 500 м³/ч"],
                ["2,520 m³/h", "700 m³/h", "1,260 m³/h", "3,500 m³/h"],
                0,
                "F = 0,4 × 0,5 = 0,20 m²; L = 3 600 × 0,20 × 3,5 = 2 520 m³/soat.",
                "F = 0,20 м²; L = 3 600 × 0,20 × 3,5 = 2 520 м³/ч.",
                "F = 0.20 m²; L = 3,600 × 0.20 × 3.5 = 2,520 m³/h.",
            ),
            _q(
                "aud-4-5",
                "Qozonxonada O₂, CO, CO₂, NOₓ va tutun gazi haroratini o‘lchab chala yonishni aniqlaydigan asbob qaysi?",
                "Какой прибор измеряет O₂, CO, CO₂, NOₓ и температуру дымовых газов котла?",
                "Which instrument measures O₂, CO, CO₂, NOₓ, and flue gas temperature to diagnose boiler efficiency?",
                ["Tutun gazi analizatori", "Elektr sifat analizatori", "Lyuksmetr", "Termoanemometr"],
                ["Газоанализатор дымовых газов", "Анализатор качества электроэнергии", "Люксметр", "Термоанемометр"],
                ["Flue gas analyzer", "Power quality analyzer", "Lux meter", "Thermo-anemometer"],
                0,
                "Tutun gazi analizatori yoqilg‘i/havo nisbatini va qozonning haqiqiy FIKini aniqlaydi.",
                "Газоанализатор определяет избыток воздуха, неполное сгорание и КПД котла.",
                "A flue gas analyzer determines excess air, incomplete combustion, and boiler efficiency.",
            ),
        ],
    },
    {
        "order_index": 5,
        "title_i18n": {
            "uz": "5-dars. Bino to‘suvchi konstruksiyalarining issiqlik fizikasi (SHNQ 2.01.04)",
            "ru": "Урок 5. Теплофизика ограждающих конструкций (ШНК 2.01.04)",
            "en": "Lesson 5. Building Envelope Thermal Physics (ShNQ 2.01.04)",
        },
        "content_i18n": {
            "uz": (
                "### 5.1. Uchta asosiy kattalik: $\\lambda$, $R_0$ va $U$\n"
                "- **$\\lambda$ (Vt/(m·K))** — issiqlik o‘tkazuvchanlik (qancha kichik bo‘lsa, shuncha yaxshi: bazalt paxta/XPS $0{,}035\\text{–}0{,}042$; g‘isht $0{,}58\\text{–}0{,}70$; temir-beton $1{,}70$).\n"
                "- **$R_0$ (m²·K/Vt)** — issiqlik uzatishga qarshilik (qancha katta bo‘lsa, bino shuncha issiq):\n"
                "$$R_0 = \\frac{1}{\\alpha_{\\text{ich}}} + \\sum_{i=1}^{n} \\frac{\\delta_i}{\\lambda_i} + \\frac{1}{\\alpha_{\\text{tash}}}, \\qquad U = \\frac{1}{R_0}$$\n"
                "Bu yerda $\\alpha_{\\text{ich}} = 8{,}7$, $\\alpha_{\\text{tash}} = 23\\ \\text{Vt/(m}^2\\cdot\\text{K)}$.\n\n"
                "### 5.2. SHNQ 2.01.04-18 / SHNQ 2.01.04-25 (Toshkent me’yorlari)\n"
                "Zamonaviy izolyatsiya uchun $\\lambda \\le 0{,}06\\ \\text{Vt/(m·K)}$ talab etiladi. Toshkent uchun tavsiya etilgan $R_0^{\\text{tal}}$: tashqi devor **2,20–2,60** (eski g‘isht 0,70–0,85), tom **3,20–3,60**, deraza **0,55–0,70** (2 kamerali Low-E + argon), pol **2,00–2,40 m²·K/Vt**.\n\n"
                "### 5.3. Issiqlik ko‘priklari va tashqi izolyatsiya ustunligi\n"
                "Temir-beton ustunlar, balkon plitalari va deraza atrofi issiqlik ko‘prigi hosil qiladi; sirt harorati shudring nuqtasidan ($+20\\ ^\\circ\\text{C}$, 55% namlikda $\\approx 10{,}7\\ ^\\circ\\text{C}$) tushsa mog‘or bosadi. **Tashqi izolyatsiya** asosiy devorni iliq zonada saqlab, shudring nuqtasini tashqi qatlamga chiqaradi. 10 sm bazalt paxta ($R=2{,}50$) 40 sm g‘isht devor yo‘qotishini **4,1 baravar (75%)** kamaytiradi."
            ),
            "ru": (
                "### 5.1. λ, R₀ и U\n"
                "$R_0 = 1/8{,}7 + \\sum(\\delta_i/\\lambda_i) + 1/23$, $U = 1/R_0$. Базальтовая вата/XPS ($\\lambda \\approx 0{,}035\\text{–}0{,}042$) против кирпича (0,58–0,70).\n\n"
                "### 5.2. Нормы ШНК 2.01.04-18/25 (Ташкент)\n"
                "Стены $R_0 = 2{,}20\\text{–}2{,}60$, кровля $3{,}20\\text{–}3{,}60$, окна Low-E $0{,}55\\text{–}0{,}70$, пол $2{,}00\\text{–}2{,}40\\ \\text{м}^2\\cdot\\text{К/Вт}$. Наружное утепление держит стену в тёплой зоне и выносит точку росы наружу."
            ),
            "en": (
                "### 5.1. Thermal Conductivity (λ), Resistance (R₀) & U-Value\n"
                "$R_0 = 1/8.7 + \\sum(\\delta_i/\\lambda_i) + 1/23$, $U = 1/R_0$. Mineral wool/XPS ($\\lambda \\approx 0.035\\text{–}0.042$) vastly outperforms brick (0.58–0.70).\n\n"
                "### 5.2. ShNQ 2.01.04-18/25 & Exterior Insulation\n"
                "Tashkent target $R_0$: walls 2.20–2.60, roof 3.20–3.60, Low-E windows 0.55–0.70, floor 2.00–2.40 m²·K/W. Exterior insulation keeps masonry warm and pushes the dew point outward, preventing mold."
            ),
        },
        "formulas": [
            _f("R_0", "R_0 = 1/8,7 + Σ(δ_i / λ_i) + 1/23", "m²·K/Vt", "Ko‘p qatlamli to‘suvchi konstruksiyaning issiqlik qarshiligi", "Сопротивление теплопередаче многослойной стены", "Multi-layer thermal resistance"),
            _f("U", "U = 1 / R_0", "Vt/(m²·K)", "Issiqlik uzatish koeffitsiyenti", "Коэффициент теплопередачи", "Thermal transmittance (U-value)"),
        ],
        "quiz_data": [
            _q(
                "aud-5-1",
                "SHNQ 2.01.04 bo‘yicha ko‘p qatlamli devor R₀ hisobida ichki va tashqi sirt issiqlik berish koeffitsiyentlari (α_ich va α_tash) nechaga teng?",
                "Чему равны α_в и α_н в расчёте R₀ по ШНК 2.01.04?",
                "What are the standard indoor (α_in) and outdoor (α_out) surface heat transfer coefficients in ShNQ 2.01.04?",
                ["α_ich = 8,7 va α_tash = 23 Vt/(m²·K)", "α_ich = 23 va α_tash = 8,7 Vt/(m²·K)", "α_ich = 1,0 va α_tash = 5,0 Vt/(m²·K)", "α_ich = 50 va α_tash = 100 Vt/(m²·K)"],
                ["α_в = 8,7 и α_н = 23 Вт/(м²·К)", "α_в = 23 и α_н = 8,7 Вт/(м²·К)", "α_в = 1,0 и α_н = 5,0 Вт/(м²·К)", "α_в = 50 и α_н = 100 Вт/(м²·К)"],
                ["α_in = 8.7 and α_out = 23 W/(m²·K)", "α_in = 23 and α_out = 8.7 W/(m²·K)", "α_in = 1.0 and α_out = 5.0 W/(m²·K)", "α_in = 50 and α_out = 100 W/(m²·K)"],
                0,
                "Tashqi tomonda shamol sababli issiqlik berish yuqori (23), ichkarida tinch havo (8,7 Vt/(m²·K)).",
                "Снаружи ветер усиливает теплоотдачу (23), внутри спокойный воздух (8,7 Вт/(м²·К)).",
                "Outdoor wind gives higher convection (23) than calm indoor air (8.7 W/(m²·K)).",
            ),
            _q(
                "aud-5-2",
                "40 sm g‘isht devorga (R₀ = 0,808 m²·K/Vt) tashqaridan 10 sm bazalt paxta (λ = 0,040) qo‘yilsa, issiqlik yo‘qotilishi taxminan necha baravar kamayadi?",
                "Во сколько раз снизятся теплопотери кирпичной стены 40 см (R₀=0,808) после утепления 10 см базальтовой ваты (λ=0,040)?",
                "By roughly what factor does 10 cm of basalt wool (λ=0.040) reduce heat loss through a 40 cm brick wall (R₀=0.808)?",
                ["4,1 baravar (75% kamayish)", "1,2 baravar (15% kamayish)", "10 baravar (90% kamayish)", "O‘zgarmaydi"],
                ["В 4,1 раза (снижение на 75%)", "В 1,2 раза (15%)", "В 10 раз (90%)", "Не изменится"],
                ["4.1× (75% reduction)", "1.2× (15% reduction)", "10× (90% reduction)", "No change"],
                0,
                "R_iz = 0,10/0,040 = 2,50 → R₀,2 = 0,808 + 2,50 = 3,308; 3,308 / 0,808 = 4,1 baravar.",
                "R_ут = 2,50 → R₀,2 = 3,308; 3,308 / 0,808 = 4,1 раза.",
                "R_ins = 2.50 → R₀,2 = 3.308; 3.308 / 0.808 = 4.1×.",
            ),
            _q(
                "aud-5-3",
                "Nima uchun bino devorini ichkaridan emas, tashqi tomondan izolyatsiya qilish afzal?",
                "Почему наружное утепление стены предпочтительнее внутреннего?",
                "Why is exterior wall insulation superior to interior insulation?",
                [
                    "Asosiy g‘isht/beton devor iliq zonada qoladi, muzlamaydi va shudring nuqtasi tashqi qatlamda joylashadi",
                    "Ichkaridan yopishtirish qimmatroq bo‘lgani uchun",
                    "Tashqi izolyatsiya deraza maydonini kattalashtiradi",
                    "Ichki izolyatsiya issiqlikni umuman ushlamaydi",
                ],
                [
                    "Несущая стена остаётся в тёплой зоне, не промерзает, точка росы выносится наружу",
                    "Внутреннее утепление дороже",
                    "Наружное увеличивает площадь окон",
                    "Внутреннее вообще не удерживает тепло",
                ],
                [
                    "The structural masonry stays warm, avoids freeze-thaw damage, and keeps the dew point outside",
                    "Interior insulation is more expensive",
                    "Exterior insulation enlarges windows",
                    "Interior insulation blocks zero heat",
                ],
                0,
                "Ichki izolyatsiya devorni sovuqda qoldirib, ichki yuzada kondensat va mog‘or xavfini oshiradi.",
                "Внутреннее утепление оставляет стену на морозе и повышает риск плесени.",
                "Interior insulation leaves the wall cold, increasing condensation and mold risk.",
            ),
            _q(
                "aud-5-4",
                "30,72 m² eski deraza (R₀ = 0,38) yangi Low-E derazaga (R₀ = 0,65) almashtirilsa, ΔT = 25 K da soatlik quvvat tejami qancha?",
                "Замена 30,72 м² окон с R₀=0,38 на Low-E R₀=0,65 при ΔT=25 К. Какова экономия мощности?",
                "Replacing 30.72 m² of windows (R₀=0.38) with Low-E (R₀=0.65) at ΔT=25 K saves how much heat power?",
                ["839 Vt (41,5% kamayish)", "2 021 Vt", "1 182 Vt", "250 Vt"],
                ["839 Вт (снижение на 41,5%)", "2 021 Вт", "1 182 Вт", "250 Вт"],
                ["839 W (41.5% reduction)", "2,021 W", "1,182 W", "250 W"],
                0,
                "Q₁ = 30,72×25/0,38 = 2 021 Vt; Q₂ = 30,72×25/0,65 = 1 182 Vt; tejam = 839 Vt.",
                "Q₁ = 2 021 Вт; Q₂ = 1 182 Вт; экономия = 839 Вт.",
                "Q₁ = 2,021 W; Q₂ = 1,182 W; savings = 839 W.",
            ),
            _q(
                "aud-5-5",
                "Xona +20 °C va 55% nisbiy namlikda bo‘lganda devor ichki sirti shudring nuqtasidan (~10,7 °C) pastga tushsa nima sodir bo‘ladi?",
                "Что произойдёт, если при +20 °C и влажности 55% поверхность стены охладится ниже точки росы (~10,7 °C)?",
                "What happens if an interior wall surface drops below the dew point (~10.7 °C at 20 °C, 55% RH)?",
                ["Devor sirtida namlik kondensatsiyalanib mog‘or bosadi", "Devor avtomatik quriydi", "Xona harorati ko‘tariladi", "Havo namligi 0% ga tushadi"],
                ["На стене выпадает конденсат и образуется плесень", "Стена автоматически сохнет", "Температура комнаты растёт", "Влажность падает до 0%"],
                ["Moisture condenses on the wall surface, causing mold growth", "The wall dries automatically", "Room temperature rises", "Humidity drops to 0%"],
                0,
                "Issiqlik ko‘priklarida sirt harorati shudring nuqtasidan tushib, kondensat va mog‘or hosil bo‘ladi.",
                "На мостиках холода температура падает ниже точки росы, вызывая конденсат и плесень.",
                "Thermal bridges drop surface temperature below dew point, causing condensation and mold.",
            ),
        ],
    },
    {
        "order_index": 6,
        "title_i18n": {
            "uz": "6-dars. Binoning issiqlik balansi va issiqlik yo‘qotishlarini hisoblash",
            "ru": "Урок 6. Тепловой баланс здания и расчёт теплопотерь",
            "en": "Lesson 6. Building Heat Balance & Heat Loss Calculations",
        },
        "content_i18n": {
            "uz": (
                "### 6.1. Issiqlik yo‘qotish tarkibi\n"
                "Izolyatsiyalanmagan tipik turar joyda issiqlik ikki kanalda ketadi: **transmissiya ($Q_{\\text{tr}}$)** — devor (35%), deraza/eshik (22%), tom (18%), pol/ko‘priklar (10%); hamda **ventilyatsiya/infiltratsiya ($Q_{\\text{vent}}$, 15%)**.\n\n"
                "### 6.2. Isitish davri daraja-sutkalari (GSOP / HDD) va SHNQ 2.01.01-22\n"
                "$$\\text{GSOP} = (t_{\\text{ich}} - t_{\\text{is}}) \\cdot z_{\\text{is}}, \\qquad Q_{\\text{yil}} = 0{,}024 \\cdot \\text{GSOP} \\cdot (H_{\\text{tr}} + H_{\\text{vent}}) - Q_{\\text{tush}}$$\n"
                "Bu yerda $H_{\\text{tr}} = \\sum(A_i / R_{0,i})$ (Vt/K), $H_{\\text{vent}} \\approx 0{,}34 \\cdot n \\cdot V$ (Vt/K), $Q_{\\text{tush}}$ — ichki (odamlar ~80–100 Vt/kishi, jihozlar) va quyosh tushumlari.\n\n"
                "O‘zbekiston shaharlari GSOP ($t_{\\text{ich}} = 20\\ ^\\circ\\text{C}$): **Nukus 3 334** (158 kun, −1,1 °C), **Samarqand 2 421** (136 kun), **Toshkent 2 341** (133 kun, +2,4 °C), **Buxoro 2 180** (126 kun), **Termiz 1 459** (96 kun, +4,8 °C). Zarur gaz hajmi: $V_{\\text{gaz}} = Q_{\\text{is}} / (9{,}239 \\cdot \\eta_{\\text{qoz}})$."
            ),
            "ru": (
                "### 6.1. Структура теплопотерь и ГСОП (ШНК 2.01.01-22)\n"
                "Типовые потери неутеплённого дома: стены 35%, окна/двери 22%, кровля 18%, вентиляция/инфильтрация 15%, пол/мостики 10%.\n"
                "$\\text{ГСОП} = (t_{\\text{в}} - t_{\\text{от}}) \\cdot z_{\\text{от}}$: Нукус 3 334, Самарканд 2 421, Ташкент 2 341, Бухара 2 180, Термез 1 459 °С·сут.\n"
                "$Q_{\\text{год}} = 0{,}024 \\cdot \\text{ГСОП} \\cdot (H_{\\text{тр}} + H_{\\text{вент}}) - Q_{\\text{пост}}$, где $H_{\\text{вент}} \\approx 0{,}34 \\cdot n \\cdot V$."
            ),
            "en": (
                "### 6.1. Heat Loss Breakdown & Degree-Days (GSOP / HDD)\n"
                "Typical uninsulated house losses: walls 35%, windows/doors 22%, roof 18%, ventilation/infiltration 15%, floor/bridges 10%.\n"
                "$\\text{GSOP} = (t_{\\text{in}} - t_{\\text{ht}}) \\cdot z_{\\text{ht}}$: Nukus 3,334, Samarkand 2,421, Tashkent 2,341, Bukhara 2,180, Termez 1,459 °C·days.\n"
                "$Q_{\\text{yr}} = 0.024 \\cdot \\text{GSOP} \\cdot (H_{\\text{tr}} + H_{\\text{vent}}) - Q_{\\text{gains}}$, with $H_{\\text{vent}} \\approx 0.34 \\cdot n \\cdot V$."
            ),
        },
        "formulas": [
            _f("GSOP", "GSOP = (t_ich − t_is) · z_is", "°C·sutka", "Isitish davri daraja-sutkalari (SHNQ 2.01.01-22)", "Градусо-сутки отопительного периода (ГСОП)", "Heating degree-days (GSOP / HDD)"),
            _f("Q_yil", "Q_yil = 0,024 · GSOP · (H_tr + H_vent) − Q_tush", "kVt·soat/yil", "Binoning yillik sof isitish energiyasi ehtiyoji", "Годовая потребность в тепле на отопление", "Annual net space heating demand"),
        ],
        "quiz_data": [
            _q(
                "aud-6-1",
                "SHNQ 2.01.01-22 bo‘yicha Toshkent va Nukus shaharlari uchun GSOP (t_ich = 20 °C) qiymatlari nechaga teng?",
                "Чему равен ГСОП для Ташкента и Нукуса по ШНК 2.01.01-22?",
                "What are the GSOP (heating degree-day) values for Tashkent and Nukus under ShNQ 2.01.01-22?",
                ["Toshkent: 2 341; Nukus: 3 334 °C·sutka", "Toshkent: 1 459; Nukus: 2 180 °C·sutka", "Toshkent: 5 000; Nukus: 1 000 °C·sutka", "Har ikkisi 2 000 °C·sutka"],
                ["Ташкент: 2 341; Нукус: 3 334 °С·сут", "Ташкент: 1 459; Нукус: 2 180 °С·сут", "Ташкент: 5 000; Нукус: 1 000 °С·сут", "Оба по 2 000 °С·сут"],
                ["Tashkent: 2,341; Nukus: 3,334 °C·days", "Tashkent: 1,459; Nukus: 2,180 °C·days", "Tashkent: 5,000; Nukus: 1,000 °C·days", "Both 2,000 °C·days"],
                0,
                "Toshkentda 133 kun (+2,4 °C) → 2 341; Nukusda 158 kun (−1,1 °C) → 3 334 °C·sutka.",
                "В Ташкенте 2 341, в Нукусе 3 334 °С·сут.",
                "Tashkent is 2,341 and Nukus is 3,334 °C·days.",
            ),
            _q(
                "aud-6-2",
                "Izolyatsiyalanmagan tipik turar joy binosida eng katta issiqlik yo‘qotish ulushi qaysi elementga to‘g‘ri keladi?",
                "На какой элемент приходится наибольшая доля теплопотерь неутеплённого жилого дома?",
                "Which envelope element accounts for the largest share of heat loss in an uninsulated house?",
                ["Tashqi devorlar (~35%)", "Pol va poydevor (~10%)", "Ventilyatsiya (~15%)", "Tom (~18%)"],
                ["Наружные стены (~35%)", "Пол и фундамент (~10%)", "Вентиляция (~15%)", "Кровля (~18%)"],
                ["Exterior walls (~35%)", "Floor and foundation (~10%)", "Ventilation (~15%)", "Roof (~18%)"],
                0,
                "Tipik taqsimot: devorlar 35%, deraza/eshik 22%, tom 18%, ventilyatsiya 15%, pol 10%.",
                "Типовая структура: стены 35%, окна/двери 22%, кровля 18%, вентиляция 15%, пол 10%.",
                "Typical breakdown: walls 35%, windows/doors 22%, roof 18%, ventilation 15%, floor 10%.",
            ),
            _q(
                "aud-6-3",
                "Q_yil = 0,024 · GSOP · (H_tr + H_vent) formulasidagi 0,024 koeffitsiyenti nimani bildiradi?",
                "Что означает коэффициент 0,024 в формуле годового теплового баланса?",
                "What does the factor 0.024 represent in the annual heating energy formula?",
                ["24 soat / 1 000 — Vt·sutka dan kVt·soat ga o‘tkazish koeffitsiyenti", "Qozon FIKi", "Havoning zichligi", "Tabiiy gaz narxi"],
                ["24 ч / 1 000 — перевод из Вт·сут в кВт·ч", "КПД котла", "Плотность воздуха", "Цена газа"],
                ["24 hours / 1,000 — unit conversion from W·days to kWh", "Boiler efficiency", "Air density", "Natural gas price"],
                0,
                "24 soat/sutka ni 1 000 Vt/kVt ga bo‘lish 0,024 ni beradi.",
                "Деление 24 ч/сут на 1 000 Вт/кВт даёт 0,024.",
                "Dividing 24 h/day by 1,000 W/kW yields 0.024.",
            ),
            _q(
                "aud-6-4",
                "Hajmi V = 726 m³ va havo almashinuv karraligi n = 0,5 soat⁻¹ bo‘lgan uyning ventilyatsiya o‘tkazuvchanligi H_vent qancha?",
                "Чему равна вентиляционная теплопроводность H_vent для дома V=726 м³ и n=0,5 ч⁻¹?",
                "What is the ventilation heat transfer coefficient H_vent for a 726 m³ house with n = 0.5 h⁻¹?",
                ["123,4 Vt/K", "363,0 Vt/K", "529,8 Vt/K", "45,0 Vt/K"],
                ["123,4 Вт/К", "363,0 Вт/К", "529,8 Вт/К", "45,0 Вт/К"],
                ["123.4 W/K", "363.0 W/K", "529.8 W/K", "45.0 W/K"],
                0,
                "H_vent = 0,34 × 0,5 × 726 = 123,4 Vt/K.",
                "H_vent = 0,34 × 0,5 × 726 = 123,4 Вт/К.",
                "H_vent = 0.34 × 0.5 × 726 = 123.4 W/K.",
            ),
            _q(
                "aud-6-5",
                "Sof isitish ehtiyoji 29 899 kVt·soat/yil, qozon FIKi 0,90 bo‘lsa, yiliga qancha tabiiy gaz kerak (1 m³ = 9,239 kVt·soat)?",
                "Потребность в отоплении 29 899 кВт·ч/год, КПД котла 0,90. Сколько нужно газа (9,239 кВт·ч/м³)?",
                "With 29,899 kWh/yr net heating demand and boiler efficiency 0.90, how much gas is needed (9.239 kWh/m³)?",
                ["3 596 m³/yil", "2 912 m³/yil", "3 236 m³/yil", "4 500 m³/yil"],
                ["3 596 м³/год", "2 912 м³/год", "3 236 м³/год", "4 500 м³/год"],
                ["3,596 m³/yr", "2,912 m³/yr", "3,236 m³/yr", "4,500 m³/yr"],
                0,
                "V_gaz = 29 899 / (9,239 × 0,90) = 3 596 m³/yil.",
                "V_газ = 29 899 / (9,239 × 0,90) = 3 596 м³/год.",
                "V_gas = 29,899 / (9.239 × 0.90) = 3,596 m³/yr.",
            ),
        ],
    },
    {
        "order_index": 7,
        "title_i18n": {
            "uz": "7-dars. Elektr ta’minoti, yoritish, elektr motorlar va reaktiv quvvat auditi",
            "ru": "Урок 7. Аудит электроснабжения, освещения, двигателей и реактивной мощности",
            "en": "Lesson 7. Electrical Systems, Lighting, Motors & Reactive Power Audit",
        },
        "content_i18n": {
            "uz": (
                "### 7.1. Elektr isrofi va LED modernizatsiyasi\n"
                "Sanoatda elektrning **60–70%** i elektr yuritmalarga (nasos, ventilyator, kompressor), jamoat binolarida **25–40%** i yoritishga ketadi.\n"
                "Yorug‘lik unumi: cho‘g‘lanma lampa **10–15 lm/Vt** (1 000 soat), lyuminessent LBC/T8 **55–75 lm/Vt** (ballast yo‘qotishi bilan 36 Vt lampa 42 Vt oladi), zamonaviy **LED 100–140 lm/Vt** (35 000–50 000 soat, qoplanish 1–1,5 yil).\n\n"
                "### 7.2. Nasos va ventilyatorlarda kubik qonun (VFD / ChO‘)\n"
                "$$\\frac{P_2}{P_1} = \\left(\\frac{n_2}{n_1}\\right)^3$$\n"
                "Aylanish tezligini chastota o‘zgartirgich (VFD) bilan atigi **20% ga kamaytirish** ($0{,}80^3 = 0{,}512$) elektr quvvatini **~49% ga qisqartiradi** (15 kVt nasosda yiliga 24 150 kVt·soat tejam).\n\n"
                "### 7.3. Reaktiv quvvat va $\\cos\\varphi$ kompensatsiyasi (UKRM)\n"
                "$$\\cos\\varphi = \\frac{P}{S} = \\frac{P}{\\sqrt{P^2 + Q^2}}$$\n"
                "$\\cos\\varphi < 0{,}92$ bo‘lsa tarmoq qiziydi va reaktiv energiya jarimasi qo‘llanadi. Avtomatik kondensator qurilmasi (**UKRM**) $\\cos\\varphi \\ge 0{,}95$ ga ko‘tarib, 1–1,5 yilda qoplanadi."
            ),
            "ru": (
                "### 7.1. Освещение и LED\n"
                "Лампа накаливания 10–15 лм/Вт, люминесцентная T8 55–75 лм/Вт (с балластом 42 Вт), LED 100–140 лм/Вт (окупаемость 1–1,5 года).\n\n"
                "### 7.2. Кубический закон (ЧРП / VFD) и cos φ\n"
                "$P_2/P_1 = (n_2/n_1)^3$: снижение скорости на 20% уменьшает мощность на ~49%. При $\\cos\\varphi < 0{,}92$ устанавливают УКРМ до $\\cos\\varphi \\ge 0{,}95$."
            ),
            "en": (
                "### 7.1. Lighting Audit & LED Upgrade\n"
                "Incandescent lamps yield 10–15 lm/W, T8 fluorescent 55–75 lm/W (42 W with ballast), and modern LED 100–140 lm/W (1–1.5 yr payback).\n\n"
                "### 7.2. Cubic Affinity Law (VFD) & Reactive Power\n"
                "$P_2/P_1 = (n_2/n_1)^3$: reducing pump/fan speed by 20% cuts power draw by ~49%. Below $\\cos\\varphi < 0.92$, automatic capacitor banks (UKRM) restore $\\cos\\varphi \\ge 0.95$."
            ),
        },
        "formulas": [
            _f("P_2/P_1", "P_2 / P_1 = (n_2 / n_1)³", "—", "Nasos va ventilyatorlarning kubik qonuni (VFD)", "Кубический закон насосов и вентиляторов (ЧРП)", "Cubic affinity law for pumps and fans (VFD)"),
            _f("cos φ", "cos φ = P / S = P / √(P² + Q²)", "—", "Quvvat koeffitsiyenti", "Коэффициент мощности", "Power factor"),
        ],
        "quiz_data": [
            _q(
                "aud-7-1",
                "Kubik qonunga ko‘ra nasos aylanish tezligini VFD orqali 20% ga kamaytirsak (80% tezlik), uning nazariy elektr quvvati taxminan necha foizga kamayadi?",
                "По кубическому закону, на сколько процентов снизится мощность насоса при снижении скорости на 20%?",
                "By the cubic affinity law, reducing a pump's speed by 20% (to 80% speed) reduces its theoretical power by roughly what percent?",
                ["~49% (0,8³ = 0,512)", "20%", "80%", "10%"],
                ["~49% (0,8³ = 0,512)", "20%", "80%", "10%"],
                ["~49% (0.8³ = 0.512)", "20%", "80%", "10%"],
                0,
                "(0,80)³ = 0,512 bo‘lgani uchun quvvat 48,8% ga kamayadi.",
                "(0,80)³ = 0,512 — мощность падает почти на 49%.",
                "(0.80)³ = 0.512, cutting power draw by 48.8%.",
            ),
            _q(
                "aud-7-2",
                "Zamonaviy sifatli LED chiroqlarning yorug‘lik unumi (lm/Vt) va xizmat muddati odatda qancha?",
                "Какова световая отдача (лм/Вт) и срок службы современных качественных LED-светильников?",
                "What are the typical luminous efficacy (lm/W) and lifetime of modern quality LED fixtures?",
                ["100–140 lm/Vt va 35 000–50 000 soat", "10–15 lm/Vt va 1 000 soat", "55–75 lm/Vt va 8 000 soat", "300 lm/Vt va 5 000 soat"],
                ["100–140 лм/Вт и 35 000–50 000 ч", "10–15 лм/Вт и 1 000 ч", "55–75 лм/Вт и 8 000 ч", "300 лм/Вт и 5 000 ч"],
                ["100–140 lm/W and 35,000–50,000 hours", "10–15 lm/W and 1,000 hours", "55–75 lm/W and 8,000 hours", "300 lm/W and 5,000 hours"],
                0,
                "LED chiroqlar 100–140 lm/Vt va 35 000–50 000 soat xizmat muddatiga ega.",
                "LED обеспечивают 100–140 лм/Вт и служат 35 000–50 000 часов.",
                "Quality LEDs deliver 100–140 lm/W and last 35,000–50,000 hours.",
            ),
            _q(
                "aud-7-3",
                "Korxonada 200 ta 42 Vt (ballast bilan) lyuminessent chiroq 18 Vt LED ga almashtirilsa, umumiy quvvat qanchaga kamayadi?",
                "На сколько снизится мощность при замене 200 ламп 42 Вт (с балластом) на LED 18 Вт?",
                "How much total power is saved by replacing 200 fluorescent fixtures (42 W with ballast) with 18 W LEDs?",
                ["4,8 kVt", "3,6 kVt", "8,4 kVt", "2,4 kVt"],
                ["4,8 кВт", "3,6 кВт", "8,4 кВт", "2,4 кВт"],
                ["4.8 kW", "3.6 kW", "8.4 kW", "2.4 kW"],
                0,
                "ΔP = 200 × (42 − 18) = 4 800 Vt = 4,8 kVt.",
                "ΔP = 200 × (42 − 18) = 4 800 Вт = 4,8 кВт.",
                "ΔP = 200 × (42 − 18) = 4,800 W = 4.8 kW.",
            ),
            _q(
                "aud-7-4",
                "Quvvat koeffitsiyenti cos φ qaysi chegaradan pastga tushganda reaktiv energiya uchun jarima (ustama) xavfi yuzaga keladi?",
                "Ниже какого значения cos φ возникает риск штрафов за реактивную энергию?",
                "Below what power factor (cos φ) do utility reactive power penalties typically apply?",
                ["cos φ < 0,92", "cos φ < 0,99", "cos φ < 0,50", "cos φ > 0,95"],
                ["cos φ < 0,92", "cos φ < 0,99", "cos φ < 0,50", "cos φ > 0,95"],
                ["cos φ < 0.92", "cos φ < 0.99", "cos φ < 0.50", "cos φ > 0.95"],
                0,
                "cos φ < 0,92 bo‘lganda tarmoqda qo‘shimcha isrof va jarimalar yuzaga keladi; UKRM orqali ≥ 0,95 ga ko‘tariladi.",
                "При cos φ < 0,92 растут потери и штрафы; УКРМ поднимает его до ≥ 0,95.",
                "Below 0.92, losses and penalties apply; UKRM restores cos φ to ≥ 0.95.",
            ),
            _q(
                "aud-7-5",
                "Sanoat korxonalarida elektr energiyasining eng katta ulushi (60–70%) qaysi yo‘nalishga sarflanadi?",
                "На что приходится наибольшая доля (60–70%) электроэнергии в промышленности?",
                "What end-use consumes the largest share (60–70%) of electricity in industrial plants?",
                ["Elektr yuritmalar (nasos, ventilyator, kompressor)", "Ofis yoritishi", "Choynak va maishiy jihozlar", "Qo‘riqlash kameralari"],
                ["Электроприводы (насосы, вентиляторы, компрессоры)", "Офисное освещение", "Бытовые приборы", "Камеры охраны"],
                ["Electric motor drives (pumps, fans, compressors)", "Office lighting", "Household appliances", "Security cameras"],
                0,
                "Sanoatda elektrning 60–70% i elektr yuritmalarga, jamoat binolarida 25–40% i yoritishga ketadi.",
                "В промышленности 60–70% потребляют электроприводы.",
                "Motor-driven systems account for 60–70% of industrial electricity use.",
            ),
        ],
    },
    {
        "order_index": 8,
        "title_i18n": {
            "uz": "8-dars. Isitish, shamollatish, konditsiyalash (HVAC) va qozonxona auditi",
            "ru": "Урок 8. Аудит систем ОВК (HVAC) и котельных",
            "en": "Lesson 8. HVAC & Boiler Plant Energy Audit",
        },
        "content_i18n": {
            "uz": (
                "### 8.1. Qozonxona auditi va FIK\n"
                "Ko‘pgina binolarda energiya xarajatining **60–75%** i qozonxonaga to‘g‘ri keladi. Asosiy yo‘qotish — tutun gazlari ($q_2$). **Oltin qoida**: tutun haroratini har **20 °C** pasaytirish qozon FIKini **~1%** oshiradi; atigi **1 mm quyqa (nakip)** yoqilg‘i sarfini **3–5%** oshiradi.\n"
                "- Eski cho‘yan/po‘lat qozon: FIK **72–80%**, tutun 200–280 °C ($\\text{O}_2 > 7\\%$).\n"
                "- Zamonaviy an’anaviy gaz qozoni: FIK **88–92%**, tutun 120–160 °C ($\\text{O}_2 = 2\\text{–}4\\%$).\n"
                "- **Kondensatsion gaz qozoni**: FIK **95–98%** (yuqori yonish issiqligi bo‘yicha), tutun 45–65 °C, kondensatsiya rejimi uchun qaytish suvi **$< 55\\ ^\\circ\\text{C}$** bo‘lishi shart.\n\n"
                "### 8.2. Eng arzon isitish tejash choralari\n"
                "Ob-havoga bog‘liq avtomatika (**10–15%** gaz tejami), gidravlik balanslash va radiator termostatlari, quvur izolyatsiyasi (30–50 mm, 1–2 yilda qoplanadi), quyqadan tozalash.\n\n"
                "### 8.3. Issiqlik nasoslari (COP / EER) va O‘zbekiston tariflari\n"
                "$$\\text{COP} = \\frac{Q_{\\text{issiq}}}{E_{\\text{elektr}}}, \\qquad C_{1\\ \\text{kVt}\\cdot\\text{s}} = \\frac{T_{\\text{elektr}}}{\\text{COP}}$$\n"
                "SCOP = 3,0 bo‘lgan issiqlik nasosi oddiy elektr qozondan **3 baravar** kam elektr oladi. O‘zbekistonda aholi progressiv elektr tarifi (1 600–2 200 so‘m) tufayli issiqlik nasosini **quyosh FES** va **VMQ-673 (40% subsidiya)** bilan qo‘llash eng optimaldir."
            ),
            "ru": (
                "### 8.1. Аудит котельной\n"
                "Снижение температуры дыма на 20 °C повышает КПД на ~1%; 1 мм накипи даёт перерасход газа 3–5%. Конденсационный котёл (КПД 95–98%) требует обратку $< 55\\ ^\\circ\\text{C}$.\n\n"
                "### 8.2. Тепловые насосы (COP)\n"
                "$\\text{COP} = Q_{\\text{тепл}} / E_{\\text{эл}}$: при SCOP=3,0 расход электроэнергии в 3 раза ниже электрокотла. В Узбекистане рекомендуется сочетать с ФЭС и 40% субсидией ПКМ-673."
            ),
            "en": (
                "### 8.1. Boiler Plant Audit\n"
                "Every 20 °C drop in flue gas temperature raises efficiency by ~1%; 1 mm of scale wastes 3–5% fuel. Condensing boilers (95–98% HHV efficiency) require return water $< 55\\ ^\\circ\\text{C}$.\n\n"
                "### 8.2. Heat Pumps (COP / EER)\n"
                "$\\text{COP} = Q_{\\text{heat}} / E_{\\text{elec}}$: SCOP 3.0 uses 3× less electricity than resistance heating. Under Uzbekistan's tiered tariffs, pair heat pumps with solar PV and VMQ-673's 40% subsidy."
            ),
        },
        "formulas": [
            _f("COP", "COP = Q_issiq / E_elektr", "—", "Issiqlik nasosining isitish samaradorlik koeffitsiyenti", "Коэффициент преобразования теплового насоса", "Heat pump Coefficient of Performance"),
            _f("C_1kWh", "C_1kVt·s = T_elektr / COP", "so‘m/kVt·soat", "Issiqlik nasosida 1 kVt·soat issiqlik tannarxi", "Себестоимость 1 кВт·ч тепла от теплового насоса", "Unit heat cost from a heat pump"),
        ],
        "quiz_data": [
            _q(
                "aud-8-1",
                "Kondensatsion gaz qozoni yuqori FIK (95–98%) bilan ishlashi uchun qaytish suvi harorati necha gradusdan past bo‘lishi shart?",
                "Ниже какой температуры должна быть обратная вода для конденсационного режима котла?",
                "Below what return water temperature must a condensing gas boiler operate to achieve 95–98% efficiency?",
                ["< 55 °C", "< 95 °C", "> 80 °C", "Haroratning ahamiyati yo‘q"],
                ["< 55 °C", "< 95 °C", "> 80 °C", "Температура не важна"],
                ["< 55 °C", "< 95 °C", "> 80 °C", "Return temperature does not matter"],
                0,
                "Suv bug‘i kondensatsiyalanishi uchun qaytish suvi harorati 55 °C dan past bo‘lishi kerak.",
                "Для конденсации паров в дымовых газах обратка должна быть ниже 55 °C.",
                "Flue gas water vapor condenses effectively only when return water is below 55 °C.",
            ),
            _q(
                "aud-8-2",
                "Qozon tutun gazi haroratini 20 °C ga pasaytirish uning FIKini taxminan qanchaga oshiradi?",
                "На сколько повышается КПД котла при снижении температуры дымовых газов на 20 °C?",
                "Lowering boiler flue gas temperature by 20 °C increases boiler efficiency by roughly how much?",
                ["~1% ga", "~15% ga", "~0,01% ga", "Kamaytiradi"],
                ["На ~1%", "На ~15%", "На ~0,01%", "Снижает"],
                ["By ~1%", "By ~15%", "By ~0.01%", "It lowers efficiency"],
                0,
                "Amaliy muhandislik qoidasi: har 20 °C pasayish ≈ +1% qozon FIKi.",
                "Инженерное правило: каждые −20 °C дымовых газов дают ≈ +1% КПД.",
                "Rule of thumb: every 20 °C drop in flue temperature yields ~1% higher efficiency.",
            ),
            _q(
                "aud-8-3",
                "Qozon ichki yuzasidagi atigi 1 mm quyqa (nakip) qatlami yoqilg‘i sarfini necha foizga oshirib yuboradi?",
                "На сколько процентов увеличивает расход топлива слой накипи толщиной всего 1 мм?",
                "Just 1 mm of mineral scale inside a boiler increases fuel consumption by what percentage?",
                ["3–5%", "0,1%", "40–50%", "Ta’sir qilmaydi"],
                ["3–5%", "0,1%", "40–50%", "Не влияет"],
                ["3–5%", "0.1%", "40–50%", "No impact"],
                0,
                "Quyqa issiqlik o‘tkazuvchanligi juda past bo‘lib, 1 mm qatlam 3–5% ortiqcha gaz sarflatadi.",
                "1 мм накипи резко ухудшает теплопередачу, давая 3–5% перерасхода топлива.",
                "1 mm of scale impedes heat transfer and wastes 3–5% extra fuel.",
            ),
            _q(
                "aud-8-4",
                "Issiqlik nasosining COP = 3,5 degani fizik jihatdan nimani anglatadi?",
                "Что физически означает COP = 3,5 теплового насоса?",
                "What does a heat pump COP of 3.5 physically mean?",
                [
                    "1 kVt·soat elektr energiyasi sarflab binoga 3,5 kVt·soat issiqlik olib kiradi",
                    "Elektrning 35% ini issiqlikka aylantiradi",
                    "3,5 kVt elektr sarflab 1 kVt issiqlik beradi",
                    "Qozon FIKi 350% degani (energiya yaratadi)",
                ],
                [
                    "Затрачивая 1 кВт·ч электроэнергии, переносит в дом 3,5 кВт·ч тепла",
                    "Превращает 35% электричества в тепло",
                    "Тратит 3,5 кВт на 1 кВт тепла",
                    "Создаёт энергию из ничего",
                ],
                [
                    "Consuming 1 kWh of electricity, it transfers 3.5 kWh of heat into the building",
                    "Converts 35% of electricity to heat",
                    "Uses 3.5 kW to make 1 kW of heat",
                    "Creates energy from nothing",
                ],
                0,
                "Issiqlik nasosi issiqlikni yaratmaydi, balki tashqi muhitdan ichkariga ko‘chiradi.",
                "Тепловой насос переносит тепло из окружающей среды, а не создаёт его.",
                "A heat pump moves ambient heat indoors rather than generating it directly.",
            ),
            _q(
                "aud-8-5",
                "30 000 kVt·soat/yil issiqlik ehtiyojida havo-suv issiqlik nasosi (SCOP = 3,0) oddiy elektr qozonga (FIK = 0,98) nisbatan yiliga qancha elektr tejaydi?",
                "Сколько электроэнергии экономит тепловой насос (SCOP=3,0) против электрокотла (КПД 0,98) при потребности 30 000 кВт·ч/год?",
                "For 30,000 kWh/yr heating demand, how much electricity does a heat pump (SCOP=3.0) save vs. an electric boiler (η=0.98)?",
                ["20 612 kVt·soat/yil", "10 000 kVt·soat/yil", "30 612 kVt·soat/yil", "5 000 kVt·soat/yil"],
                ["20 612 кВт·ч/год", "10 000 кВт·ч/год", "30 612 кВт·ч/год", "5 000 кВт·ч/год"],
                ["20,612 kWh/yr", "10,000 kWh/yr", "30,612 kWh/yr", "5,000 kWh/yr"],
                0,
                "Elektr qozon: 30 000/0,98 = 30 612; issiqlik nasosi: 30 000/3,0 = 10 000; tejam = 20 612 kVt·soat/yil.",
                "Электрокотёл 30 612 кВт·ч, ТН 10 000 кВт·ч; экономия 20 612 кВт·ч/год.",
                "Electric boiler 30,612 kWh vs. heat pump 10,000 kWh; savings = 20,612 kWh/yr.",
            ),
        ],
    },
    {
        "order_index": 9,
        "title_i18n": {
            "uz": "9-dars. Energiya tejash tadbirlari (ECM), iqtisodiy tahlil va VMQ-673 subsidiyalari",
            "ru": "Урок 9. Энергосберегающие мероприятия (ECM), экономика и субсидии ПКМ-673",
            "en": "Lesson 9. Energy Conservation Measures (ECM), Economics & VMQ-673 Subsidies",
        },
        "content_i18n": {
            "uz": (
                "### 9.1. ECM tadbirlarining 3 toifasi\n"
                "1. **Xarajatsiz/tashkiliy (0–6 oy, 5–10% tejam)**: harorat rejimi, tungi o‘chirish, eshik prujinasi, qozon sozlashi.\n"
                "2. **Kam xarajatli, tez qoplanadigan (1–3 yil, 10–25% tejam)**: LED (SPP ~1,2 yil), quvur izolyatsiyasi (~1,5 yil), VFD (~2,4 yil), UKRM.\n"
                "3. **Kapital/investitsion (4–10+ yil, 25–50% tejam)**: kondensatsion qozon (~4,2 yil), quyosh FES (~4,8 yil), tashqi devor izolyatsiyasi (~9,5 yil), Low-E deraza.\n\n"
                "### 9.2. SPP, NPV va tadbirlarning o‘zaro ta’siri\n"
                "$$\\text{SPP} = \\frac{I_0}{S_{\\text{yil}}}, \\qquad \\text{NPV} = \\sum_{t=1}^{N} \\frac{\\text{CF}_t}{(1+r)^t} - I_0$$\n"
                "**Muhim qoida (o‘zaro ta’sir)**: 30% tejaydigan izolyatsiya + 18% tejaydigan qozon birga 48% emas, balki ketma-ket **$30\\% + 0{,}70 \\times 18\\% = 42{,}6\\%$** tejam beradi!\n\n"
                "### 9.3. VMQ-673 (24.10.2025) va VMQ-277 (03.06.2026) subsidiyalari\n"
                "- Uy-joy energiya auditi: **100%** (15 kun, xulosa 3 yil amal qiladi, $T = t_0 \\cdot (A/100)^{0{,}8}$).\n"
                "- Quyosh paneli, geliokollektor, qozon: **20%**.\n"
                "- Issiqlik nasosi: **40%** (50 BHM gacha; uskuna **1 yil ichida yechib olinsa subsidiya 100% qaytariladi**).\n"
                "- «Yashil ta’mir» krediti: foiz kompensatsiyasi."
            ),
            "ru": (
                "### 9.1. 3 группы ECM и экономика (SPP, NPV)\n"
                "Беззатратные (0–6 мес.), малозатратные (1–3 года: LED, изоляция, ЧРП) и капитальные (4–10+ лет). Взаимодействие мер считается последовательно: 30% + 18% от оставшихся 70% = 42,6%.\n\n"
                "### 9.2. Субсидии ПКМ-673 / ПКМ-277\n"
                "Аудит жилья 100%, ФЭС/котёл 20%, тепловой насос 40% (до 50 БРВ; при демонтаже в течение 1 года возврат 100%)."
            ),
            "en": (
                "### 9.1. Three ECM Tiers & Financial Metrics (SPP, NPV)\n"
                "No-cost (0–6 mo), low-cost (1–3 yr: LED, insulation, VFD), and capital (4–10+ yr). Interactive savings are calculated sequentially: 30% + 18% of remaining 70% = 42.6%.\n\n"
                "### 9.2. VMQ-673 / VMQ-277 Subsidies\n"
                "Residential audit 100%, PV/solar thermal/boiler 20%, heat pump 40% (up to 50 BHM; 100% clawback if removed within 1 year)."
            ),
        },
        "formulas": [
            _f("SPP", "SPP = I_0 / S_yil", "yil", "Oddiy qoplanish muddati", "Простой срок окупаемости", "Simple Payback Period"),
            _f("NPV", "NPV = Σ[CF_t / (1 + r)^t] − I_0", "so‘m", "Sof joriy qiymat (NPV > 0 → foydali)", "Чистая приведённая стоимость", "Net Present Value"),
        ],
        "quiz_data": [
            _q(
                "aud-9-1",
                "Binoni izolyatsiya qilish (30% tejam) va eski qozonni almashtirish (18% tejam) bir vaqtda amalga oshirilsa, umumiy ketma-ket tejam necha foiz bo‘ladi?",
                "Какова суммарная экономия при одновременном утеплении (30%) и замене котла (18%) с учётом взаимного влияния?",
                "When combining wall insulation (30% savings) and boiler replacement (18% savings), what is the true interactive total savings?",
                ["42,6%", "48,0%", "30,0%", "12,6%"],
                ["42,6%", "48,0%", "30,0%", "12,6%"],
                ["42.6%", "48.0%", "30.0%", "12.6%"],
                0,
                "30% tejalganidan keyin qolgan 70% ning 18% i = 12,6%; jami 30% + 12,6% = 42,6%.",
                "После 30% экономии 18% берётся от оставшихся 70% (12,6%); итого 42,6%.",
                "After 30% savings, 18% applies to the remaining 70% (12.6%), totaling 42.6%.",
            ),
            _q(
                "aud-9-2",
                "VMQ-673 bo‘yicha issiqlik nasosiga beriladigan davlat subsidiyasi miqdori va chegarasi qancha?",
                "Каков размер и предел субсидии на тепловой насос по ПКМ-673?",
                "What is the state subsidy rate and cap for a residential heat pump under VMQ-673?",
                ["40% (50 BHM gacha)", "20% (chegarasiz)", "100% (100 BHM gacha)", "10% (5 BHM gacha)"],
                ["40% (до 50 БРВ)", "20% (без лимита)", "100% (до 100 БРВ)", "10% (до 5 БРВ)"],
                ["40% (up to 50 BHM)", "20% (uncapped)", "100% (up to 100 BHM)", "10% (up to 5 BHM)"],
                0,
                "Issiqlik nasosiga 40% (50 BHM gacha), quyosh paneli/qozonga 20%, auditga 100% subsidiya beriladi.",
                "Тепловой насос — 40% (до 50 БРВ), ФЭС/котёл — 20%, аудит — 100%.",
                "Heat pumps receive 40% (capped at 50 BHM), PV/boilers 20%, and audits 100%.",
            ),
            _q(
                "aud-9-3",
                "VMQ-673 subsidiyasi bilan o‘rnatilgan uskuna 1 yil ichida yechib olinsa qanday chora ko‘riladi?",
                "Что происходит, если оборудование, установленное по субсидии ПКМ-673, демонтировать в течение 1 года?",
                "What happens if equipment installed with a VMQ-673 subsidy is removed within 1 year?",
                ["Subsidiya 100% davlatga qaytariladi", "Hech qanday chora ko‘rilmaydi", "Faqat 10% jarima to‘lanadi", "Subsidiya 2 baravar oshiriladi"],
                ["Субсидия возвращается государству на 100%", "Никаких мер нет", "Штраф 10%", "Субсидия удваивается"],
                ["100% of the subsidy must be repaid to the state", "No penalty applies", "Only a 10% fine applies", "The subsidy doubles"],
                0,
                "VMQ-673 shartiga ko‘ra uskuna 1 yil ichida yechib olinsa subsidiya to‘liq (100%) qaytariladi.",
                "По условиям ПКМ-673 при демонтаже в течение года субсидия возвращается на 100%.",
                "Under VMQ-673, removing subsidized equipment within 1 year triggers a 100% clawback.",
            ),
            _q(
                "aud-9-4",
                "32,5 mln so‘mlik 5 kVt FES yiliga 6,75 mln so‘m foyda bersa, VMQ-673 (20% subsidiya) bilan oddiy qoplanish muddati (SPP) qancha?",
                "ФЭС 5 кВт стоит 32,5 млн сум и даёт 6,75 млн/год. Каков SPP с 20% субсидией ПКМ-673?",
                "A 32.5M UZS 5 kW PV system saves 6.75M UZS/yr. What is its SPP with the 20% VMQ-673 subsidy?",
                ["3,85 yil", "4,81 yil", "2,10 yil", "6,50 yil"],
                ["3,85 года", "4,81 года", "2,10 года", "6,50 года"],
                ["3.85 years", "4.81 years", "2.10 years", "6.50 years"],
                0,
                "Sof xarajat: 32,5 × 0,80 = 26,0 mln; SPP = 26,0 / 6,75 = 3,85 yil (subsidiyasiz 4,81 yil).",
                "Затраты с субсидией 26,0 млн; SPP = 26,0 / 6,75 = 3,85 года.",
                "Net cost is 26.0M UZS; SPP = 26.0 / 6.75 = 3.85 years.",
            ),
            _q(
                "aud-9-5",
                "Loyihaning Sof joriy qiymati (NPV) qanday shartda iqtisodiy jihatdan foydali hisoblanadi?",
                "При каком условии проект считается экономически выгодным по NPV?",
                "Under what condition is a project considered financially viable based on NPV?",
                ["NPV > 0", "NPV < 0", "SPP > 20 yil", "Diskont stavkasi 100% bo‘lsa"],
                ["NPV > 0", "NPV < 0", "SPP > 20 лет", "При ставке дисконтирования 100%"],
                ["NPV > 0", "NPV < 0", "SPP > 20 years", "When discount rate is 100%"],
                0,
                "NPV > 0 diskontlangan pul oqimlari boshlang‘ich investitsiyadan ortiq ekanini bildiradi.",
                "NPV > 0 означает, что дисконтированный доход превышает инвестиции.",
                "NPV > 0 means discounted cash inflows exceed the initial investment.",
            ),
        ],
    },
    {
        "order_index": 10,
        "title_i18n": {
            "uz": "10-dars. Bino energiya toifasi (A–G), energetika pasporti va hisobot tayyorlash",
            "ru": "Урок 10. Класс энергоэффективности (A–G), энергопаспорт и отчёт",
            "en": "Lesson 10. Building Energy Rating (A–G), Energy Passport & Reporting",
        },
        "content_i18n": {
            "uz": (
                "### 10.1. VMQ-690 (2-ilova) bo‘yicha A–G toifalash shkalasi\n"
                "Maydoni $> 200\\ \\text{m}^2$ binolarda haqiqiy iste’mol ($E_{\\text{fakt}}$) SHNQ 2.01.18-24 etalonidan ($E_{\\text{etalon}}$) og‘ish foizi bo‘yicha baholanadi:\n"
                "$$\\delta = \\frac{E_{\\text{fakt}} - E_{\\text{etalon}}}{E_{\\text{etalon}}} \\cdot 100\\%$$\n"
                "- **A**: $<-40\\%$ (eng samarador, iqtisodiy rag‘batlantirish);\n"
                "- **B**: $-40\\%$ dan $-26\\%$ gacha;\n"
                "- **C**: $-25\\%$ dan $-11\\%$ gacha;\n"
                "- **D**: $-10\\%$ dan $+4\\%$ gacha (normal iste’mol);\n"
                "- **E**: $+5\\%$ dan $+14\\%$ gacha (yo‘qotishni kamaytirish zarur);\n"
                "- **F**: $+15\\%$ dan $+25\\%$ gacha (past samaradorlik);\n"
                "- **G**: $>+25\\%$ (mukammal ta’mir yoki rekonstruksiya talab etiladi).\n\n"
                "### 10.2. Yakuniy hisobot (6 bo‘lim) va elektron ro‘yxatga olish\n"
                "VMQ-690 58-bandiga ko‘ra hisobot va energetika pasporti **Maxsus elektron platformada** (korxonalar uchun «Energonazorat» da) ro‘yxatdan o‘tkazilmaguncha audit yakunlangan hisoblanmaydi. 6 bo‘lim: Boshqaruv xulosasi → Obyekt va bazaviy iste’mol → Instrumental o‘lchovlar → Tizimlar tahlili → ECM jadvali → Energetika pasporti.\n\n"
                "### 10.3. ISO 50001 energiya menejmentiga o‘tish\n"
                "Audit — bir martalik diagnostika; natijani saqlab qolish uchun **ISO 50001** (PDCA sikli: *Rejalashtir → Bajar → Tekshir → Takomillashtir*) joriy etiladi."
            ),
            "ru": (
                "### 10.1. Шкала классов A–G (ПКМ-690, Прил. 2)\n"
                "$\\delta = (E_{\\text{факт}} - E_{\\text{эталон}}) / E_{\\text{эталон}} \\cdot 100\\%$: A ($<-40\\%$), B ($-40\\dots -26\\%$), C ($-25\\dots -11\\%$), D ($-10\\dots +4\\%$), E ($+5\\dots +14\\%$), F ($+15\\dots +25\\%$), G ($>+25\\%$, требуется капремонт).\n\n"
                "### 10.2. Регистрация и ISO 50001\n"
                "По п. 58 ПКМ-690 аудит завершается только после регистрации отчёта и энергопаспорта на спецплатформе. Для постоянного контроля внедряют ISO 50001 (цикл PDCA)."
            ),
            "en": (
                "### 10.1. A–G Building Rating Scale (VMQ-690, Annex 2)\n"
                "$\\delta = (E_{\\text{actual}} - E_{\\text{ref}}) / E_{\\text{ref}} \\cdot 100\\%$: A ($<-40\\%$), B ($-40$ to $-26\\%$), C ($-25$ to $-11\\%$), D ($-10$ to $+4\\%$), E ($+5$ to $+14\\%$), F ($+15$ to $+25\\%$), G ($>+25\\%$, major retrofit required).\n\n"
                "### 10.2. Platform Registration & ISO 50001\n"
                "Under Clause 58 of VMQ-690, an audit is complete only upon registration in the official electronic platform. Sustained savings require transitioning to ISO 50001 (PDCA cycle)."
            ),
        },
        "formulas": [
            _f("δ", "δ = (E_fakt − E_etalon) / E_etalon · 100%", "%", "VMQ-690 bo‘yicha bino energiya iste’moli og‘ish indeksi (A–G)", "Отклонение удельного потребления здания (A–G)", "Building energy deviation index (A–G)"),
        ],
        "quiz_data": [
            _q(
                "aud-10-1",
                "TTJ binosida E_fakt = 212 va SHNQ etaloni E_etalon = 160 kVt·soat/(m²·yil) bo‘lsa, og‘ish (δ) va VMQ-690 toifasi qaysi?",
                "При E_факт=212 и E_эталон=160 кВт·ч/(м²·год), каково отклонение δ и класс по ПКМ-690?",
                "If E_actual = 212 and E_ref = 160 kWh/(m²·yr), what are δ and the VMQ-690 rating class?",
                ["δ = +32,5% → «G» toifa (mukammal ta’mir zarur)", "δ = −17,5% → «C» toifa", "δ = +2,0% → «D» toifa", "δ = −45% → «A» toifa"],
                ["δ = +32,5% → класс «G» (нужен капремонт)", "δ = −17,5% → класс «C»", "δ = +2,0% → класс «D»", "δ = −45% → класс «A»"],
                ["δ = +32.5% → Class 'G' (major retrofit required)", "δ = −17.5% → Class 'C'", "δ = +2.0% → Class 'D'", "δ = −45% → Class 'A'"],
                0,
                "(212 − 160)/160 × 100% = +32,5% > +25% → «G» toifa.",
                "(212 − 160)/160 × 100% = +32,5% > +25% → класс G.",
                "(212 − 160)/160 × 100% = +32.5% > +25% → Class G.",
            ),
            _q(
                "aud-10-2",
                "Og‘ish kattaligi δ = −15% bo‘lgan bino VMQ-690 (2-ilova) bo‘yicha qaysi energiya toifasiga kiradi?",
                "К какому классу ПКМ-690 относится здание с отклонением δ = −15%?",
                "Which VMQ-690 energy class corresponds to a deviation of δ = −15%?",
                ["«C» toifa (−25% dan −11% gacha)", "«A» toifa (−40% dan ko‘proq)", "«D» toifa (−10% dan +4% gacha)", "«E» toifa (+5% dan +14% gacha)"],
                ["Класс «C» (от −25% до −11%)", "Класс «A» (менее −40%)", "Класс «D» (от −10% до +4%)", "Класс «E» (от +5% до +14%)"],
                ["Class 'C' (−25% to −11%)", "Class 'A' (below −40%)", "Class 'D' (−10% to +4%)", "Class 'E' (+5% to +14%)"],
                0,
                "−15% ko‘rsatkichi −25% dan −11% gacha bo‘lgan «C» toifaga tushadi.",
                "−15% попадает в диапазон класса C (от −25% до −11%).",
                "−15% falls within Class C (−25% to −11%).",
            ),
            _q(
                "aud-10-3",
                "VMQ-690 ning 58-bandiga ko‘ra energiya auditi qachon rasman yakunlangan hisoblanadi?",
                "Когда энергоаудит считается официально завершённым согласно п. 58 ПКМ-690?",
                "Under Clause 58 of VMQ-690, when is an energy audit officially considered complete?",
                [
                    "Hisobot va energetika pasporti Maxsus elektron platformada («Energonazorat») ro‘yxatdan o‘tkazilgach",
                    "Teplovizor suratlari olingan zahoti",
                    "Shartnoma imzolangan kuni",
                    "Qog‘ozda chop etilgach, platformasiz",
                ],
                [
                    "После регистрации отчёта и энергопаспорта на Специальной электронной платформе",
                    "Сразу после тепловизионной съёмки",
                    "В день подписания договора",
                    "После распечатки на бумаге без регистрации",
                ],
                [
                    "Once the report and Energy Passport are registered on the official electronic platform",
                    "Immediately after thermal imaging",
                    "On the day the contract is signed",
                    "Once printed on paper without registration",
                ],
                0,
                "Elektron platformada ro‘yxatdan o‘tkazilmaguncha energiya auditi yakunlangan hisoblanmaydi.",
                "Без регистрации на электронной платформе аудит не считается завершённым.",
                "Without registration on the electronic platform, the audit is not legally complete.",
            ),
            _q(
                "aud-10-4",
                "Energiya auditi bilan ISO 50001 energiya menejmenti tizimi o‘rtasidagi asosiy farq nimada?",
                "В чём главное отличие энергоаудита от системы энергоменеджмента ISO 50001?",
                "What is the primary difference between an energy audit and an ISO 50001 energy management system?",
                [
                    "Audit bir martalik diagnostika, ISO 50001 esa PDCA sikli asosida doimiy boshqaruv tizimidir",
                    "ISO 50001 faqat xususiy uylar uchun",
                    "Auditda o‘lchov qilinmaydi, ISO 50001 da qilinadi",
                    "Ularning farqi yo‘q",
                ],
                [
                    "Аудит — разовая диагностика, а ISO 50001 — непрерывная система управления по циклу PDCA",
                    "ISO 50001 только для частных домов",
                    "При аудите нет измерений",
                    "Разницы нет",
                ],
                [
                    "An audit is a one-time diagnostic snapshot, whereas ISO 50001 is continuous PDCA management",
                    "ISO 50001 applies only to houses",
                    "Audits involve no measurements",
                    "There is no difference",
                ],
                0,
                "Audit bazaviy chiziq va EnPI beradi, ISO 50001 esa natijani yillar davomida PDCA orqali saqlaydi.",
                "Аудит даёт базовую линию, а ISO 50001 поддерживает улучшения через PDCA.",
                "The audit establishes baseline/EnPIs, while ISO 50001 sustains gains via PDCA.",
            ),
            _q(
                "aud-10-5",
                "Yakuniy ECM paketida jami investitsiya 50 mln so‘m, jami yillik tejam 35 mln so‘m/yil bo‘lsa, paketning umumiy SPP muddati qancha?",
                "Инвестиции в пакет ECM — 50 млн сум, годовая экономия — 35 млн сум/год. Каков общий SPP?",
                "If a combined ECM package costs 50M UZS and saves 35M UZS/yr, what is the package SPP?",
                ["1,43 yil (17 oy)", "0,70 yil (8 oy)", "3,50 yil", "5,00 yil"],
                ["1,43 года (17 мес.)", "0,70 года (8 мес.)", "3,50 года", "5,00 лет"],
                ["1.43 years (17 months)", "0.70 years (8 months)", "3.50 years", "5.00 years"],
                0,
                "SPP = 50 / 35 = 1,43 yil (taxminan 17 oy).",
                "SPP = 50 / 35 = 1,43 года (17 месяцев).",
                "SPP = 50 / 35 = 1.43 years (~17 months).",
            ),
        ],
    },
]


AUDIT_FINAL_EXAM: list[dict[str, Any]] = [
    _q(
        "aud-ex-1",
        "Yiliga 2 400 000 kVt·soat elektr (×0,1228 t.sh.yo./ming kVt·soat) va 180 000 m³ gaz (×1,15 t.sh.yo./ming m³) sarflaydigan korxona VMQ-690 bo‘yicha majburiy auditga tushadimi?",
        "Попадает ли предприятие (2,4 млн кВт·ч и 180 тыс. м³ газа) под обязательный аудит ПКМ-690?",
        "Does a plant using 2,400,000 kWh electricity and 180,000 m³ gas fall under mandatory VMQ-690 auditing?",
        ["Ha, jami 501,7 t.sh.yo. ≥ 500 t.sh.yo. chegarasidan oshgan", "Yo‘q, 294,7 t.sh.yo. < 500", "Yo‘q, faqat gaz hisoblanadi", "Faqat maydoni 200 m² dan katta bo‘lsa"],
        ["Да, итого 501,7 т.у.т. ≥ 500 т.у.т.", "Нет, 294,7 т.у.т. < 500", "Нет, учитывается только газ", "Только если площадь > 200 м²"],
        ["Yes, total is 501.7 tce ≥ 500 tce threshold", "No, 294.7 tce < 500", "No, only gas counts", "Only if floor area > 200 m²"],
        0,
        "294,7 + 207,0 = 501,7 t.sh.yo. > 500 t.sh.yo. — majburiy audit shart.",
        "294,7 + 207,0 = 501,7 т.у.т. > 500 т.у.т.",
        "294.7 + 207.0 = 501.7 tce > 500 tce mandatory threshold.",
        lesson_order=1,
    ),
    _q(
        "aud-ex-2",
        "VMQ-690 va VMQ-673 bo‘yicha 242 m² yakka tartibdagi uy va 1 850 m² yangi MKD uchun audit tartibi qanday farqlanadi?",
        "Чем отличается порядок аудита для частного дома 242 м² и нового МКД 1 850 м² по ПКМ-690 и ПКМ-673?",
        "How do audit rules differ for a 242 m² private house vs. a 1,850 m² new apartment block under VMQ-690/673?",
        [
            "Yakka uy ixtiyoriy (VMQ-673 bilan 100% subsidiya); 1 850 m² MKD uchun A–G pasport majburiy",
            "Har ikkisi ham majburiy va subsidiyasiz",
            "Har ikkisi ham faqat ixtiyoriy",
            "MKD ga 100% subsidiya beriladi, yakka uyga yo‘q",
        ],
        [
            "Частный дом — добровольно (100% субсидия ПКМ-673); МКД 1 850 м² — обязательно",
            "Оба обязательны без субсидий",
            "Оба только добровольны",
            "Субсидия только для МКД",
        ],
        [
            "Private house is voluntary (100% VMQ-673 subsidy); 1,850 m² apartment block requires mandatory A–G Passport",
            "Both mandatory with no subsidy",
            "Both voluntary only",
            "Subsidy applies only to apartment blocks",
        ],
        0,
        "Yakka tartibdagi uy ixtiyoriy va 100% subsidiyali; 200 m² dan katta MKD uchun A–G toifalash majburiy.",
        "Частный дом — добровольно с субсидией 100%; новый МКД >200 м² — обязательно.",
        "Private houses are voluntary with 100% subsidy; new >200 m² apartment buildings are mandatory.",
        lesson_order=1,
    ),
    _q(
        "aud-ex-3",
        "242 m² uy yiliga 8 878 kVt·soat elektr va 4 200 m³ tabiiy gaz (9,239 kVt·soat/m³) sarflasa, uning EUI ko‘rsatkichi qancha?",
        "Дом 242 м² потребляет 8 878 кВт·ч и 4 200 м³ газа. Каков его удельный расход EUI?",
        "A 242 m² home uses 8,878 kWh electricity and 4,200 m³ gas (9.239 kWh/m³). What is its EUI?",
        ["197,0 kVt·soat/(m²·yil)", "36,7 kVt·soat/(m²·yil)", "160,3 kVt·soat/(m²·yil)", "310,5 kVt·soat/(m²·yil)"],
        ["197,0 кВт·ч/(м²·год)", "36,7 кВт·ч/(м²·год)", "160,3 кВт·ч/(м²·год)", "310,5 кВт·ч/(м²·год)"],
        ["197.0 kWh/(m²·yr)", "36.7 kWh/(m²·yr)", "160.3 kWh/(m²·yr)", "310.5 kWh/(m²·yr)"],
        0,
        "E_jami = 8 878 + 4 200×9,239 = 47 682 kVt·soat; EUI = 47 682 / 242 = 197,0 kVt·soat/(m²·yil).",
        "E_общ = 47 682 кВт·ч; EUI = 47 682 / 242 = 197,0 кВт·ч/(м²·год).",
        "Total = 47,682 kWh; EUI = 47,682 / 242 = 197.0 kWh/(m²·yr).",
        lesson_order=2,
    ),
    _q(
        "aud-ex-4",
        "8 878 kVt·soat elektr (0,577 kg/kVt·s) va 4 200 m³ gaz (1,96 kg/m³) iste’mol qiluvchi uyning yillik CO₂ tashlamasi qancha?",
        "Каковы годовые выбросы CO₂ дома с потреблением 8 878 кВт·ч и 4 200 м³ газа?",
        "What are the annual CO₂ emissions of a house using 8,878 kWh electricity and 4,200 m³ gas?",
        ["13,35 tonna CO₂/yil", "5,12 tonna CO₂/yil", "8,23 tonna CO₂/yil", "26,70 tonna CO₂/yil"],
        ["13,35 т CO₂/год", "5,12 т CO₂/год", "8,23 т CO₂/год", "26,70 т CO₂/год"],
        ["13.35 t CO₂/yr", "5.12 t CO₂/yr", "8.23 t CO₂/yr", "26.70 t CO₂/yr"],
        0,
        "Elektr: 5,12 t + Gaz: 8,23 t = 13,35 tonna CO₂/yil.",
        "Электричество 5,12 т + газ 8,23 т = 13,35 т CO₂/год.",
        "Electricity 5.12 t + gas 8.23 t = 13.35 t CO₂/yr.",
        lesson_order=2,
    ),
    _q(
        "aud-ex-5",
        "Energiya auditida ikki xil yilning isitish sarfini adolatli taqqoslash uchun qaysi normalizatsiya usuli qo‘llaniladi?",
        "Какой метод нормализации применяется для корректного сравнения расхода на отопление разных лет?",
        "Which normalization method enables fair year-to-year comparison of space heating consumption?",
        ["Isitish davri daraja-sutkalari (HDD / GSOP) nisbati bo‘yicha", "Faqat elektr tarifiga bo‘lish", "Oylar soniga ko‘paytirish", "Normalizatsiya shart emas"],
        ["По отношению градусо-суток отопительного периода (HDD / ГСОП)", "Деление на тариф", "Умножение на число месяцев", "Нормализация не нужна"],
        ["Scaling by the ratio of standard to actual heating degree-days (HDD / GSOP)", "Dividing by electricity tariff", "Multiplying by months", "No normalization needed"],
        0,
        "E_norm = E_fakt × (HDD_me’yor / HDD_fakt) ob-havo farqini yo‘qotadi.",
        "E_норм = E_факт × (HDD_норм / HDD_факт) устраняет влияние погоды.",
        "E_norm = E_actual × (HDD_std / HDD_actual) removes weather bias.",
        lesson_order=3,
    ),
    _q(
        "aud-ex-6",
        "Qozonxonada izolyatsiyasiz 12 m² po‘lat quvur sirti 78 °C (xona 18 °C, α = 11 Vt/(m²·K)). Izolyatsiyadan keyin sirt 28 °C ga tushsa, soatiga qancha quvvat tejaladi?",
        "Поверхность трубы 12 м² (78 °C, комната 18 °C, α=11) после изоляции остыла до 28 °C. Какова экономия мощности?",
        "A bare 12 m² boiler pipe at 78 °C (room 18 °C, α=11 W/m²K) drops to 28 °C after insulation. How much heat power is saved?",
        ["6,60 kVt", "7,92 kVt", "1,32 kVt", "3,30 kVt"],
        ["6,60 кВт", "7,92 кВт", "1,32 кВт", "3,30 кВт"],
        ["6.60 kW", "7.92 kW", "1.32 kW", "3.30 kW"],
        0,
        "Q₁ = 11×12×60 = 7,92 kVt; Q₂ = 11×12×10 = 1,32 kVt; tejam = 6,60 kVt.",
        "Q₁ = 7,92 кВт; Q₂ = 1,32 кВт; экономия = 6,60 кВт.",
        "Q₁ = 7.92 kW; Q₂ = 1.32 kW; savings = 6.60 kW.",
        lesson_order=4,
    ),
    _q(
        "aud-ex-7",
        "Quyosh nuri tushib turgan tashqi devorni yozda tush paytida teplovizorda tekshirish nima uchun xato natija beradi?",
        "Почему тепловизионная съёмка освещённой солнцем стены летом днём даёт ложный результат?",
        "Why does daytime summer thermography of a sunlit exterior wall produce false results?",
        [
            "ΔT < 10 °C va quyosh devorni qizdirib, haqiqiy issiqlik oqimini yashirib yuboradi",
            "Teplovizor faqat qorong‘ida ishlaydi",
            "Yozda g‘isht λ si 0 ga tushadi",
            "Shamol tezligi doim 0 bo‘ladi",
        ],
        [
            "ΔT < 10 °C, а солнце нагревает стену и маскирует реальные теплопотери",
            "Тепловизор работает только в темноте",
            "Летом λ кирпича равна 0",
            "Ветер всегда равен 0",
        ],
        [
            "ΔT < 10 °C and solar heating masks true conductive heat flow",
            "Thermal cameras only work in darkness",
            "Brick λ drops to 0 in summer",
            "Wind is always zero",
        ],
        0,
        "Teplovizion tekshiruv ΔT ≥ 10–15 °C da, quyosh tushmagan va shamolsiz (<5 m/s) sharoitda o‘tkaziladi.",
        "Для съёмки нужны ΔT ≥ 10–15 °C, отсутствие солнца и слабый ветер.",
        "Valid thermography requires ΔT ≥ 10–15 °C, no direct sun, and low wind.",
        lesson_order=4,
    ),
    _q(
        "aud-ex-8",
        "SHNQ 2.01.04-18/25 bo‘yicha zamonaviy issiqlik izolyatsiya materiallari uchun λ chegarasi qancha?",
        "Каково требование к теплопроводности λ современных утеплителей по ШНК 2.01.04-18/25?",
        "What maximum thermal conductivity λ is required for modern insulation under ShNQ 2.01.04-18/25?",
        ["λ ≤ 0,06 Vt/(m·K)", "λ ≥ 1,70 Vt/(m·K)", "λ ≤ 0,70 Vt/(m·K)", "λ ≥ 0,50 Vt/(m·K)"],
        ["λ ≤ 0,06 Вт/(м·К)", "λ ≥ 1,70 Вт/(м·К)", "λ ≤ 0,70 Вт/(м·К)", "λ ≥ 0,50 Вт/(м·К)"],
        ["λ ≤ 0.06 W/(m·K)", "λ ≥ 1.70 W/(m·K)", "λ ≤ 0.70 W/(m·K)", "λ ≥ 0.50 W/(m·K)"],
        0,
        "SHNQ 2.01.04 bo‘yicha zamonaviy izolyatsiya materiallari λ ≤ 0,06 Vt/(m·K) bo‘lishi talab etiladi.",
        "ШНК 2.01.04 требует λ ≤ 0,06 Вт/(м·К) для современных утеплителей.",
        "ShNQ 2.01.04 specifies λ ≤ 0.06 W/(m·K) for modern thermal insulation.",
        lesson_order=5,
    ),
    _q(
        "aud-ex-9",
        "Nima uchun bir xil loyihadagi bino Nukusda Termizga qaraganda 2 baravardan ko‘proq isitish energiyasi sarflaydi?",
        "Почему одинаковое здание в Нукусе тратит на отопление более чем в 2 раза больше энергии, чем в Термезе?",
        "Why does an identical building consume over twice as much heating energy in Nukus as in Termez?",
        [
            "Nukusda GSOP = 3 334, Termizda esa 1 459 °C·sutka (2,28 baravar farq)",
            "Nukusda elektr tarifi qimmatroq",
            "Termizda derazalar yo‘q",
            "Nukusda qozon FIKi 20%",
        ],
        [
            "В Нукусе ГСОП = 3 334, а в Термезе 1 459 °С·сут (разница в 2,28 раза)",
            "В Нукусе дороже электроэнергия",
            "В Термезе нет окон",
            "В Нукусе КПД котлов 20%",
        ],
        [
            "Nukus has GSOP = 3,334 vs. Termez's 1,459 °C·days (a 2.28× climate difference)",
            "Electricity is pricier in Nukus",
            "Termez buildings have no windows",
            "Nukus boilers have 20% efficiency",
        ],
        0,
        "Yillik isitish sarfi GSOP ga to‘g‘ri proporsional: 3 334 / 1 459 ≈ 2,28 baravar.",
        "Годовые теплопотери прямо пропорциональны ГСОП: 3 334 / 1 459 ≈ 2,28 раза.",
        "Annual heating load scales with GSOP: 3,334 / 1,459 ≈ 2.28×.",
        lesson_order=6,
    ),
    _q(
        "aud-ex-10",
        "15 kVt li nasos yiliga 3 500 soat ishlaydi. VFD bilan tezlik 80% ga tushirilib quvvat ~8,1 kVt bo‘lsa, yillik elektr tejami qancha?",
        "Насос 15 кВт работает 3 500 ч/год. С ЧРП на 80% скорости мощность ~8,1 кВт. Какова годовая экономия?",
        "A 15 kW pump runs 3,500 h/yr. With a VFD at 80% speed (~8.1 kW), what is the annual electricity savings?",
        ["24 150 kVt·soat/yil", "52 500 kVt·soat/yil", "10 500 kVt·soat/yil", "6 900 kVt·soat/yil"],
        ["24 150 кВт·ч/год", "52 500 кВт·ч/год", "10 500 кВт·ч/год", "6 900 кВт·ч/год"],
        ["24,150 kWh/yr", "52,500 kWh/yr", "10,500 kWh/yr", "6,900 kWh/yr"],
        0,
        "(15 − 8,1) × 3 500 = 6,9 × 3 500 = 24 150 kVt·soat/yil.",
        "(15 − 8,1) × 3 500 = 24 150 кВт·ч/год.",
        "(15 − 8.1) × 3,500 = 24,150 kWh/yr.",
        lesson_order=7,
    ),
    _q(
        "aud-ex-11",
        "Bino isitish ehtiyoji 120 000 kVt·soat/yil. Eski qozon (FIK 0,78) kondensatsion qozonga (FIK 0,95) almashtirilsa, yiliga qancha gaz tejaladi?",
        "Потребность в тепле 120 000 кВт·ч/год. Замена котла с КПД 0,78 на 0,95. Сколько газа сэкономится?",
        "For 120,000 kWh/yr heating demand, upgrading from a 78% boiler to a 95% condensing boiler saves how much gas?",
        ["2 980 m³/yil (17,9%)", "13 672 m³/yil", "16 652 m³/yil", "850 m³/yil"],
        ["2 980 м³/год (17,9%)", "13 672 м³/год", "16 652 м³/год", "850 м³/год"],
        ["2,980 m³/yr (17.9%)", "13,672 m³/yr", "16,652 m³/yr", "850 m³/yr"],
        0,
        "V₁ = 16 652 m³, V₂ = 13 672 m³ → tejam 2 980 m³/yil (17,9%).",
        "V₁ = 16 652 м³, V₂ = 13 672 м³ → экономия 2 980 м³/год.",
        "V₁ = 16,652 m³, V₂ = 13,672 m³ → savings = 2,980 m³/yr.",
        lesson_order=8,
    ),
    _q(
        "aud-ex-12",
        "Isitish tizimida ob-havoga bog‘liq avtomatika (pogodozavisimiy regulyator) o‘rnatish odatda necha foiz gaz tejaydi?",
        "Сколько процентов газа обычно экономит погодозависимая автоматика отопления?",
        "How much gas does weather-compensated heating control typically save?",
        ["10–15%", "1–2%", "50–60%", "Tejam bermaydi"],
        ["10–15%", "1–2%", "50–60%", "Не экономит"],
        ["10–15%", "1–2%", "50–60%", "No savings"],
        0,
        "Iliq kunlarda suv haroratini avtomatik pasaytirish ortiqcha qizib ketishni yo‘qotib 10–15% gaz tejaydi.",
        "Снижение температуры подачи в тёплые дни экономит 10–15% газа.",
        "Lowering supply water temperature on mild days prevents overheating and saves 10–15% gas.",
        lesson_order=8,
    ),
    _q(
        "aud-ex-13",
        "I₀ = 12 mln so‘m, 3 yil davomida har yili CF = 6 mln so‘m tejam va r = 15% diskont stavkasida loyihaning NPV qiymati qancha?",
        "При I₀=12 млн, CF=6 млн/год за 3 года и ставке r=15%, чему равен NPV проекта?",
        "With I₀ = 12M UZS, annual savings CF = 6M UZS for 3 years, and r = 15%, what is the project NPV?",
        ["+1,71 mln so‘m (> 0, foydali)", "−1,71 mln so‘m (zararli)", "+6,00 mln so‘m", "0 so‘m"],
        ["+1,71 млн сум (> 0, выгодно)", "−1,71 млн сум (убыточно)", "+6,00 млн сум", "0 сум"],
        ["+1.71M UZS (> 0, viable)", "−1.71M UZS (unviable)", "+6.00M UZS", "0 UZS"],
        0,
        "5,22 + 4,54 + 3,95 − 12,0 = +1,71 mln so‘m (> 0).",
        "5,22 + 4,54 + 3,95 − 12,0 = +1,71 млн сум (> 0).",
        "5.22 + 4.54 + 3.95 − 12.0 = +1.71M UZS (> 0).",
        lesson_order=9,
    ),
    _q(
        "aud-ex-14",
        "Nega auditor avval binoni izolyatsiya qilib, so‘ngra yangi qozon quvvatini tanlashni tavsiya etadi?",
        "Почему аудитор рекомендует сначала утеплить здание, а затем подбирать мощность нового котла?",
        "Why does an auditor recommend insulating the building envelope before sizing a new boiler?",
        [
            "Izolyatsiyadan keyin issiqlik yuki pasayadi, kichikroq va arzonroq qozon optimal rejimda ishlaydi",
            "Qozonni o‘rnatish qiyinroq bo‘lgani uchun",
            "Izolyatsiya qozon FIKini tushiradi",
            "Tartibning ahamiyati yo‘q",
        ],
        [
            "После утепления тепловая нагрузка снижается, и можно купить меньший и более дешёвый котёл",
            "Котёл сложнее монтировать",
            "Утепление снижает КПД котла",
            "Порядок не важен",
        ],
        [
            "Insulation lowers peak heat load, allowing a smaller, cheaper boiler running at higher efficiency",
            "Boilers are harder to install",
            "Insulation lowers boiler efficiency",
            "Order does not matter",
        ],
        0,
        "Tadbirlarning o‘zaro ta’siri tufayli avval yuklama kamaytiriladi, keyin qozon quvvati to‘g‘ri tanlanadi.",
        "Сначала снижают теплопотери, чтобы не переплачивать за избыточную мощность котла.",
        "Reducing envelope losses first prevents oversizing and overpaying for the boiler.",
        lesson_order=9,
    ),
    _q(
        "aud-ex-15",
        "VMQ-690 (2-ilova) bo‘yicha «A» (eng samarador) toifasini olish uchun bino iste’moli SHNQ 2.01.18-24 etalonidan qancha og‘ishi kerak?",
        "Какое отклонение от эталона ШНК 2.01.18-24 требуется для получения класса «A» по ПКМ-690?",
        "What deviation from the ShNQ 2.01.18-24 reference is required for Class 'A' under VMQ-690?",
        ["−40% dan ko‘proq (ya’ni me’yordan kamida 40% tejamkor)", "−10% dan +4% gacha", "+25% dan ko‘proq", "−5% dan −10% gacha"],
        ["Более −40% (экономичнее нормы минимум на 40%)", "От −10% до +4%", "Более +25%", "От −5% до −10%"],
        ["More than −40% (at least 40% below the reference norm)", "−10% to +4%", "Over +25%", "−5% to −10%"],
        0,
        "VMQ-690 shkalasida «A» toifa δ < −40% bo‘lgan eng energiya samarador binolarga beriladi.",
        "Класс «A» присваивается зданиям с δ < −40% от эталона.",
        "Class 'A' is awarded to buildings achieving δ < −40% relative to the reference norm.",
        lesson_order=10,
    ),
]
