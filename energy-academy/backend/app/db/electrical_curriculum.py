"""Module 3 — Elektr energetikasi (Electrical Power Engineering) authoritative 10-lesson curriculum.

Directly grounded in the user-uploaded handbook:
`Elektr_Energetikasi_10_Dars_Qollanma.pdf` (27 pages, 10 lessons + Appendix).
Sources: NavDKTU «Elektr tarmoqlari va tizimlari» (A. O. Norqulov, F. M. Raximov,
I. B. Tog‘ayev, B. Ramazonov — 2026), Uzbekistan PUE, GOST 32144-2013, IEC 60364 / IEC 61850.

Structure:
- 10 structured lessons (trilingual UZ/RU/EN titles & rich Markdown content).
- 5 multiple-choice quiz questions per lesson (50 topic questions total).
- 15-question comprehensive final exam tagged with `lesson_order` (1..10) for AI weak-topic guidance.
"""

from __future__ import annotations

from typing import Any


def _q(
    qid: str,
    q_uz: str,
    q_ru: str,
    q_en: str,
    opts_uz: list[str],
    opts_ru: list[str],
    opts_en: list[str],
    correct_index: int,
    exp_uz: str,
    exp_ru: str,
    exp_en: str,
    lesson_order: int | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "id": qid,
        "question_i18n": {"uz": q_uz, "ru": q_ru, "en": q_en},
        "options_i18n": {"uz": opts_uz, "ru": opts_ru, "en": opts_en},
        "correct_index": correct_index,
        "explanation_i18n": {"uz": exp_uz, "ru": exp_ru, "en": exp_en},
    }
    if lesson_order is not None:
        item["lesson_order"] = lesson_order
    return item


ELECTRICAL_LESSONS: list[dict[str, Any]] = [
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 1
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 1,
        "title_i18n": {
            "uz": "1-dars. Elektr energetikasi nima? Tizim tuzilmasi va kuchlanish pog‘onalari",
            "ru": "Урок 1. Что такое электроэнергетика? Структура системы и классы напряжения",
            "en": "Lesson 1. Electrical Power Systems: Structure, Voltage Levels, and Reliability",
        },
        "content_i18n": {
            "uz": """## 1.1. Elektr energetika tizimining 4 ta bo‘g‘ini
Elektr energiyasini katta hajmda omborda saqlab bo‘lmaydi: har soniyada ishlab chiqarilayotgan quvvat iste’mol qilinayotgan quvvatga teng bo‘lishi shart (O‘zbekistonda standart chastota — **50 Hz**). Tizim 4 bo‘g‘indan iborat:
1. **Generatsiya**: IES, GES, QES, ShES (`6–24 kV → 220/500 kV`).
2. **Magistral uzatish**: Yuqori kuchlanishli EUL (`110 / 220 / 500 kV`).
3. **Taqsimlash**: Nimstansiya va TP (`35 / 10 / 6 / 0,4 kV`).
4. **Iste’molchi**: Zavod, bino, xonadon (`220/230 V` va `380/400 V`).

## 1.2. Nega elektr energiyasi yuqori kuchlanishda uzatiladi?
Bir xil quvvatni ($P = U \\cdot I$) uzatishda kuchlanishni **10 baravar** oshirsak, tok **10 baravar** kamayadi; simdagi qizish isrofi ($\\Delta P = I^2 \\cdot R$) tok kvadratiga proporsional bo‘lgani uchun **100 baravar** kamayadi!

| Kuchlanish pog‘onasi | Tarmoq turi | O‘zbekistonda qo‘llanilishi |
|---|---|---|
| **0,23 / 0,4 kV** | Past kuchlanishli | Xonadonlar, ko‘p qavatli uylar, ofislar |
| **6 kV va 10 kV** | O‘rta taqsimlash | Shahar/qishloq tarmoqlari, zavod sexlari, kichik FES |
| **35 kV** | Tuman taqsimlash | Tuman nimstansiyalari, yirik nasos stansiyalari, 1–20 MVt FES |
| **110 kV** | Hududiy uzatish | Shaharlararo va viloyat halqa tarmoqlari |
| **220 kV va 500 kV** | Magistral (tizim) | Yirik IES/GES/QES larni respublika va qo‘shni davlatlar bilan bog‘lash |

## 1.3. Iste’molchilarning 3 ta ishonchlilik toifasi (PUE)
- **I toifa**: Inson hayotiga xavf yoki yirik avariya (shifoxona jarrohlik, metro, yong‘in nasosi) — kamida **2 ta mustaqil manba + AVR** (alohida guruhga 3-manba UPS/dizel).
- **II toifa**: Ommaviy mahsulot yo‘qotilishi yoki ko‘p aholi (zavod, 9 qavatli liftli uy, universitet) — **2 ta mustaqil manba** (navbatchi xodim o‘tkazguncha qisqa uzilish mumkin).
- **III toifa**: Qolgan barcha iste’molchilar — **1 ta manba**, ta’mirlash uzilishi **1 sutkadan (24 soatdan)** oshmasligi shart.
""",
            "ru": """## 1.1. Структура энергосистемы и классы напряжения
Электроэнергетическая система (50 Гц) включает 4 звена: Генерация → Магистральная передача (110/220/500 кВ) → Распределение (35/10/6/0,4 кВ) → Потребитель. Повышение напряжения в 10 раз снижает ток в 10 раз, а потери ($\\Delta P = I^2 R$) — в **100 раз**.
Категории надёжности по ПУЭ: **I категория** — 2 независимых источника + АВР (+ 3-й ИБП/ДГУ для особой группы); **II категория** — 2 независимых источника; **III категория** — 1 источник (перерыв ремонта ≤ 24 ч).""",
            "en": """## 1.1. Power System Structure and Voltage Levels
A 50 Hz electrical grid comprises 4 links: Generation → Transmission (110/220/500 kV) → Distribution (35/10/6/0.4 kV) → End-Users. Raising voltage 10× cuts current 10× and line resistive loss ($\\Delta P = I^2 R$) by **100×**.
PUE reliability categories: **Category I** (2 independent sources + ATS + 3rd UPS/diesel for critical loads), **Category II** (2 independent sources), **Category III** (1 source, repair outage ≤ 24 h).""",
        },
        "quiz_data": [
            _q(
                "e1_q1",
                "Bir xil quvvatni uzatishda tarmoq kuchlanishini 10 baravar oshirsak, liniyadagi qizish isrofi (ΔP = I²·R) necha baravar kamayadi?",
                "Во сколько раз снизятся потери нагрева в линии (ΔP = I²·R) при повышении напряжения в 10 раз для той же мощности?",
                "By what factor do resistive line losses (ΔP = I²·R) drop if transmission voltage is increased 10× for the same power?",
                ["10 baravar", "20 baravar", "50 baravar", "100 baravar"],
                ["В 10 раз", "В 20 раз", "В 50 раз", "В 100 раз"],
                ["10×", "20×", "50×", "100×"],
                3,
                "Tok 10 baravar kamayadi, isrof esa tok kvadratiga proporsional bo‘lgani uchun 10² = 100 baravar kamayadi.",
                "Ток уменьшается в 10 раз, а потери пропорциональны квадрату тока — снижение в 10² = 100 раз.",
                "Current drops 10×, and since losses scale with I², losses fall by 10² = 100×.",
            ),
            _q(
                "e1_q2",
                "O‘zbekistonda magistral (tizimlararo) elektr tarmoqlari qaysi kuchlanish pog‘onalarida ishlaydi?",
                "На каких классах напряжения работают магистральные (системообразующие) сети Узбекистана?",
                "Which voltage levels are used for backbone transmission grids in Uzbekistan?",
                ["0,4 kV va 6 kV", "10 kV va 35 kV", "220 kV va 500 kV", "Faqat 35 kV"],
                ["0,4 кВ и 6 кВ", "10 кВ и 35 кВ", "220 кВ и 500 кВ", "Только 35 кВ"],
                ["0.4 kV and 6 kV", "10 kV and 35 kV", "220 kV and 500 kV", "35 kV only"],
                2,
                "220 kV va 500 kV magistral tarmoqlar yirik IES/GES/QES larni respublika va qo‘shni davlatlar bilan bog‘laydi.",
                "Магистральные сети 220 кВ и 500 кВ связывают крупные электростанции и энергосистемы.",
                "220 kV and 500 kV form Uzbekistan's backbone transmission network.",
            ),
            _q(
                "e1_q3",
                "PUE bo‘yicha shifoxona jarrohlik/reanimatsiya bo‘limi qaysi ishonchlilik toifasiga kiradi?",
                "К какой категории надёжности по ПУЭ относится хирургическое/реанимационное отделение больницы?",
                "Which PUE reliability category applies to a hospital operating room / ICU?",
                ["I toifa (2 mustaqil manba + AVR + 3-manba UPS/dizel)", "II toifa", "III toifa", "Toifalanmaydi"],
                ["I категория (2 независимых источника + АВР + 3-й ИБП/ДГУ)", "II категория", "III категория", "Не категорируется"],
                ["Category I (2 independent sources + ATS + 3rd UPS/diesel)", "Category II", "Category III", "Uncategorized"],
                0,
                "Inson hayotiga bevosita bog‘liq obyektlar I toifa alohida guruhiga kiradi.",
                "Объекты, связанные с безопасностью жизни людей, относятся к особой группе I категории.",
                "Life-safety loads require Category I with ATS and a 3rd backup source (UPS/diesel).",
            ),
            _q(
                "e1_q4",
                "III toifa iste’molchilarda ta’mirlash uchun ruxsat etilgan uzilish muddati qanchadan oshmasligi kerak?",
                "Какова максимальная допустимая длительность ремонтного перерыва для потребителей III категории?",
                "What is the maximum allowable repair outage duration for Category III consumers?",
                ["1 soat", "6 soat", "1 sutka (24 soat)", "7 sutka"],
                ["1 час", "6 часов", "1 сутки (24 часа)", "7 суток"],
                ["1 hour", "6 hours", "1 day (24 hours)", "7 days"],
                2,
                "PUE bo‘yicha III toifa iste’molchilar 1 manbadan ta’minlanadi va uzilish 24 soatdan oshmasligi shart.",
                "По ПУЭ для III категории перерыв на ремонт не должен превышать 1 суток (24 часа).",
                "Under PUE, Category III outages for repair must not exceed 24 hours.",
            ),
            _q(
                "e1_q5",
                "10 MVt quvvatni 35 kV o‘rniga 110 kV da uzatsak, quvvat isrofi taxminan necha baravar kamayadi?",
                "Во сколько раз снизятся потери мощности при передаче 10 МВт на 110 кВ вместо 35 кВ?",
                "Roughly by what factor do power losses drop when transmitting 10 MW at 110 kV instead of 35 kV?",
                ["3,14 baravar", "9,88 baravar (~10 baravar)", "25 baravar", "O‘zgarmaydi"],
                ["В 3,14 раза", "В 9,88 раза (~10 раз)", "В 25 раз", "Не изменится"],
                ["3.14×", "9.88× (~10×)", "25×", "Unchanged"],
                1,
                "(110 / 35)² = (3,14)² = 9,88 baravar kam isrof!",
                "(110 / 35)² = 9,88 — потери снижаются почти в 10 раз.",
                "(110 / 35)² = 9.88× lower resistive losses.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 2
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 2,
        "title_i18n": {
            "uz": "2-dars. Elektr zanjirlari asoslari: DC, AC va uch fazali tizim (Y / Δ)",
            "ru": "Урок 2. Основы электрических цепей: DC, AC и трёхфазная система (Y / Δ)",
            "en": "Lesson 2. Electrical Circuit Fundamentals: DC, AC, and Three-Phase Systems (Y / Δ)",
        },
        "content_i18n": {
            "uz": """## 2.1. Om qonuni va o‘tkazgich qarshiligi
$$I = \\frac{U}{R}, \\qquad P = U \\cdot I = I^2 \\cdot R, \\qquad R = \\rho \\cdot \\frac{l}{S}$$
bu yerda solishtirma qarshilik $\\rho$: **mis** uchun $0{,}018\\text{–}0{,}020\\;\\Omega\\cdot\\text{mm}^2/\\text{m}$, **alyuminiy** uchun $0{,}029\\text{–}0{,}031\\;\\Omega\\cdot\\text{mm}^2/\\text{m}$ (~1,6 barobar katta).

## 2.2. Nega butun dunyo tarmoqlari AC (50 Hz) da ishlaydi?
Faqat o‘zgaruvchan tok (AC) kuchlanishini **transformator** yordamida osongina oshirish va pasaytirish mumkin.

## 2.3. Uch fazali tizim: «Yulduz» (Y) va «Uchburchak» (Δ)
Fazasi bir-biridan **120°** ga siljigan 3 ta faza (`L1/A, L2/B, L3/C`) motorlar uchun aylanuvchi magnit maydon yaratadi va sim sarfini **~25%** tejaydi:
- **Yulduz (Y)**: $U_{\\text{lin}} = \\sqrt{3} \\cdot U_f$ (**380/220 V** yoki **400/230 V**), $I_{\\text{lin}} = I_f$.
- **Uchburchak (Δ)**: $U_{\\text{lin}} = U_f$, $I_{\\text{lin}} = \\sqrt{3} \\cdot I_f$.

$$I_{1f} = \\frac{P}{U_f \\cdot \\cos\\varphi}, \\qquad I_{3f} = \\frac{P}{\\sqrt{3} \\cdot U_{\\text{lin}} \\cdot \\cos\\varphi}$$

### Amaliy masala
15 kVt uch fazali motor ($U_{\\text{lin}} = 380\\text{ V}$, $\\cos\\varphi = 0{,}85$, $\\eta = 0{,}90$): tarmoqdan olinadigan quvvat $P_{\\text{el}} = 15 / 0{,}90 = 16{,}67\\text{ kVt}$; liniya toki $I_{3f} = 16{,}67 / (1{,}732 \\times 0{,}38 \\times 0{,}85) = \\mathbf{29{,}8\\text{ A}}$ → 32 A yoki 40 A uch fazali avtomat.
""",
            "ru": """## 2.1. Закон Ома, DC/AC и трёхфазная система (Y / Δ)
$I = U/R$, $R = \\rho l / S$ (медь $0{,}018\\text{–}0{,}020$, алюминий $0{,}029\\text{–}0{,}031\\;\\Omega\\cdot\\text{мм}^2/\\text{м}$). Переменный ток (50 Гц) используется в сетях благодаря лёгкой трансформации напряжения.
При соединении «звезда» (Y): $U_{\\text{лин}} = \\sqrt{3}\\cdot U_{\\text{ф}}$ (380/220 В или 400/230 В), $I_{\\text{лин}} = I_{\\text{ф}}$. При «треугольнике» (Δ): $U_{\\text{лин}} = U_{\\text{ф}}$, $I_{\\text{лин}} = \\sqrt{3}\\cdot I_{\\text{ф}}$. Ток трёхфазной нагрузки: $I_{3f} = P / (\\sqrt{3}\\cdot U_{\\text{лин}}\\cdot \\cos\\varphi)$.""",
            "en": """## 2.1. Ohm's Law, AC vs DC, and Three-Phase (Y / Δ)
$I = U/R$, $R = \\rho l / S$ (Cu $0.018\\text{–}0.020$, Al $0.029\\text{–}0.031\\;\\Omega\\cdot\\text{mm}^2/\\text{m}$). AC (50 Hz) dominates grids because transformers easily step voltages up and down.
In **Wye (Y)**: $U_{\\text{line}} = \\sqrt{3}\\,U_{\\text{ph}}$ (380/220 V or 400/230 V), $I_{\\text{line}} = I_{\\text{ph}}$. In **Delta (Δ)**: $U_{\\text{line}} = U_{\\text{ph}}$, $I_{\\text{line}} = \\sqrt{3}\\,I_{\\text{ph}}$. Three-phase current: $I_{3f} = P / (\\sqrt{3}\\,U_{\\text{line}}\\cos\\varphi)$.""",
        },
        "quiz_data": [
            _q(
                "e2_q1",
                "Uch fazali «yulduz» (Y) ulanishda liniya kuchlanishi faza kuchlanishidan necha marta katta bo‘ladi?",
                "Во сколько раз линейное напряжение больше фазного при соединении «звезда» (Y)?",
                "In a 3-phase Wye (Y) connection, how many times larger is line voltage than phase voltage?",
                ["2 marta", "√2 ≈ 1,414 marta", "√3 ≈ 1,732 marta", "Teng bo‘ladi"],
                ["В 2 раза", "В √2 ≈ 1,414 раза", "В √3 ≈ 1,732 раза", "Равны"],
                ["2×", "√2 ≈ 1.414×", "√3 ≈ 1.732×", "Equal"],
                2,
                "Yulduz (Y) ulanishda U_lin = √3 · U_f (220 × 1,732 ≈ 380 V; 230 × 1,732 ≈ 400 V).",
                "При соединении «звезда» U_лин = √3 · U_ф (380/220 В или 400/230 В).",
                "In Wye (Y), U_line = √3 × U_phase (e.g., 380/220 V or 400/230 V).",
            ),
            _q(
                "e2_q2",
                "Nima uchun butun dunyo elektr tarmoqlari doimiy tok (DC) emas, asosan o‘zgaruvchan tok (AC) da qurilgan?",
                "Почему мировые электросети построены преимущественно на переменном токе (AC), а не на DC?",
                "Why are global electrical grids predominantly built on AC rather than DC?",
                ["AC tok xavfsizroq bo‘lgani uchun", "Faqat AC kuchlanishini transformator yordamida osongina oshirish va pasaytirish mumkin", "DC tok simdan oqmaydi", "Quyosh panellari AC beradi"],
                ["AC безопаснее", "Напряжение AC можно легко повышать и понижать с помощью трансформатора", "DC не течёт по проводам", "Солнечные панели дают AC"],
                ["AC is safer", "Only AC voltage can be easily stepped up and down using transformers", "DC cannot flow in wires", "Solar panels output AC"],
                1,
                "Transformator elektromagnit induksiya bilan faqat o‘zgaruvchan tokda ishlaydi.",
                "Трансформатор работает на основе электромагнитной индукции только в цепях переменного тока.",
                "Transformers operate via electromagnetic induction and only work with alternating current.",
            ),
            _q(
                "e2_q3",
                "15 kVt uch fazali motor (380 V, cos φ = 0,85, FIK η = 0,90) tarmoqdan taxminan qancha liniya toki oladi?",
                "Какой линейный ток потребляет трёхфазный двигатель 15 кВт (380 В, cos φ = 0,85, КПД 0,90)?",
                "What line current does a 15 kW 3-phase motor (380 V, cos φ = 0.85, η = 0.90) draw?",
                ["15,0 A", "29,8 A", "45,5 A", "68,2 A"],
                ["15,0 А", "29,8 А", "45,5 А", "68,2 А"],
                ["15.0 A", "29.8 A", "45.5 A", "68.2 A"],
                1,
                "P_el = 15 / 0,90 = 16,67 kVt; I_3f = 16,67 / (1,732 × 0,38 × 0,85) = 29,8 A.",
                "P_эл = 16,67 кВт; I_3f = 16,67 / (1,732 × 0,38 × 0,85) = 29,8 А.",
                "P_in = 16.67 kW; I_3f = 16.67 / (1.732 × 0.38 × 0.85) = 29.8 A.",
            ),
            _q(
                "e2_q4",
                "230 V rozetkaga ulangan 4,6 kVt elektr plita (cos φ = 1) qancha tok oladi?",
                "Какой ток потребляет электроплита 4,6 кВт (cos φ = 1), подключённая к сети 230 В?",
                "What current does a 4.6 kW electric stove (cos φ = 1) draw on a 230 V single-phase circuit?",
                ["10,0 A", "16,0 A", "20,0 A", "32,0 A"],
                ["10,0 А", "16,0 А", "20,0 А", "32,0 А"],
                ["10.0 A", "16.0 A", "20.0 A", "32.0 A"],
                2,
                "I = 4 600 / 230 = 20,0 A (25 A avtomat tanlanadi).",
                "I = 4 600 / 230 = 20,0 А (требуется автомат 25 А).",
                "I = 4,600 / 230 = 20.0 A (requires a 25 A breaker).",
            ),
            _q(
                "e2_q5",
                "Uch fazali «uchburchak» (Δ) ulanishda tok va kuchlanish munosabati qanday?",
                "Каковы соотношения токов и напряжений при соединении «треугольник» (Δ)?",
                "What are the line-to-phase voltage and current relations in a Delta (Δ) connection?",
                ["U_lin = U_f; I_lin = √3 · I_f", "U_lin = √3 · U_f; I_lin = I_f", "U_lin = 2 · U_f; I_lin = 2 · I_f", "Ikkalasi ham nolga teng"],
                ["U_лин = U_ф; I_лин = √3 · I_ф", "U_лин = √3 · U_ф; I_лин = I_ф", "U_лин = 2 · U_ф; I_лин = 2 · I_ф", "Оба равны нулю"],
                ["U_line = U_ph; I_line = √3 · I_ph", "U_line = √3 · U_ph; I_line = I_ph", "U_line = 2 · U_ph; I_line = 2 · I_ph", "Both zero"],
                0,
                "Uchburchak (Δ) ulanishda chulg‘amga to‘liq liniya kuchlanishi tushadi, liniya toki esa √3 baravar katta.",
                "В «треугольнике» U_лин = U_ф, а линейный ток больше фазного в √3 раз.",
                "In Delta (Δ), U_line = U_phase and I_line = √3 × I_phase.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 3
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 3,
        "title_i18n": {
            "uz": "3-dars. Aktiv, reaktiv va to‘la quvvat: quvvat uchburchagi va reaktiv balans",
            "ru": "Урок 3. Активная, реактивная и полная мощность: треугольник мощностей и реактивный баланс",
            "en": "Lesson 3. Active, Reactive, and Apparent Power: Power Triangle & Reactive Balance",
        },
        "content_i18n": {
            "uz": """## 3.1. O‘zgaruvchan tokda quvvatning 3 turi
- **Aktiv quvvat ($P$, kVt / MVt)**: Haqiqiy foydali ish bajaradi (hisoblagich kVt·soat da o‘lchaydi).
- **Reaktiv quvvat ($Q$, kVAr / MVAr)**: Motor va transformatorlarda magnit maydon yaratadi; foydali ish qilmaydi, lekin sim va transformatorni qo‘shimcha tok bilan yuklaydi.
- **To‘la quvvat ($S$, kVA / MVA)**: Aktiv va reaktiv quvvat vektor yig‘indisi — **transformator va generatorlar aynan kVA/MVA bo‘yicha tanlanadi!**

$$S = \\sqrt{P^2 + Q^2}, \\qquad Q = P \\cdot \\tan\\varphi, \\qquad Q_k = P \\cdot (\\tan\\varphi_1 - \\tan\\varphi_2)$$

## 3.2. Tarmoqning reaktiv quvvat balansi (NavDKTU ETT, 2026)
$$\\sum Q_G + \\sum Q_{\\text{kq}} \\ge \\sum Q_{\\text{yuk}} + \\sum \\Delta Q_{\\text{tr}} + \\sum \\Delta Q_{\\text{lin}} + Q_{\\text{zax}}$$
Yetishmagan reaktiv quvvat nimstansiyalarda kondensator batareyalari (**UKRM / BSK**) o‘rnatish orqali qoplanadi.

### Amaliy masala
Zavod yuklamasi $P = 400\\text{ kVt}$, $\\cos\\varphi_1 = 0{,}75$ ($\\tan\\varphi_1 = 0{,}882$) dan $\\cos\\varphi_2 = 0{,}95$ ($\\tan\\varphi_2 = 0{,}329$) ga ko‘tarish:
$Q_k = 400 \\times (0{,}882 - 0{,}329) = \\mathbf{221{,}2\\text{ kVAr}}$ (standart 225/250 kVAr UKRM). To‘la quvvat $S_1 = 533{,}3\\text{ kVA}$ dan $S_2 = 421{,}1\\text{ kVA}$ ga tushadi — transformator **112 kVA ga yengillashadi**!
""",
            "ru": """## 3.1. Треугольник мощностей и компенсация реактивной мощности
Активная мощность $P$ (кВт) совершает работу, реактивная $Q$ (кВАр) создаёт магнитное поле, полная $S = \\sqrt{P^2+Q^2}$ (кВА) определяет выбор трансформаторов.
Необходимая мощность конденсаторной установки (УКРМ): $Q_k = P(\\tan\\varphi_1 - \\tan\\varphi_2)$. Повышение $\\cos\\varphi$ с 0,75 до 0,95 разгружает трансформатор и снижает потери в сети.""",
            "en": """## 3.1. Power Triangle and Reactive Power Compensation
Active power $P$ (kW) does useful work, reactive power $Q$ (kVAr) sustains magnetic fields, and apparent power $S = \\sqrt{P^2+Q^2}$ (kVA) sizes transformers and generators.
Capacitor bank sizing: $Q_k = P(\\tan\\varphi_1 - \\tan\\varphi_2)$. Raising $\\cos\\varphi$ from 0.75 to 0.95 reduces apparent power by ~21%, freeing transformer capacity and cutting line losses.""",
        },
        "quiz_data": [
            _q(
                "e3_q1",
                "Transformator va generatorlarning nominal quvvati nima uchun kVt da emas, balki kVA (MVA) da belgilanadi?",
                "Почему номинальная мощность трансформаторов и генераторов указывается в кВА (МВА), а не в кВт?",
                "Why are transformers and generators rated in kVA (MVA) rather than kW?",
                ["Faqat an’ana bo‘lgani uchun", "Chunki ularning qizishi aktiv va reaktiv toklarning yig‘indisi — to‘la quvvat S ga bog‘liq", "kVA birligi arzonroq", "Reaktiv quvvat nolga teng bo‘lgani uchun"],
                ["Только по традиции", "Потому что их нагрев определяется полным током (полной мощностью S = √(P²+Q²))", "кВА дешевле", "Реактивная мощность равна нулю"],
                ["Tradition only", "Because their heating depends on total current (apparent power S = √(P²+Q²))", "kVA is cheaper", "Reactive power is zero"],
                1,
                "Transformator chulg‘amlaridan ham aktiv, ham reaktiv tok oqadi, shuning uchun u to‘la quvvat S (kVA/MVA) bilan chegaralanadi.",
                "Через обмотки протекает полный ток (активный + реактивный), поэтому номинал задаётся в кВА.",
                "Windings carry total current from both P and Q, so thermal limits depend on apparent power S (kVA).",
            ),
            _q(
                "e3_q2",
                "Zavodning aktiv yuklamasi P = 400 kVt; cos φ ni 0,75 (tan φ = 0,882) dan 0,95 (tan φ = 0,329) ga ko‘tarish uchun qancha kondensator (Q_k) kerak?",
                "Какая мощность конденсаторов (Q_k) нужна заводу 400 кВт для повышения cos φ с 0,75 (tan φ = 0,882) до 0,95 (tan φ = 0,329)?",
                "What capacitor bank (Q_k) raises a 400 kW plant from cos φ = 0.75 (tan φ = 0.882) to 0.95 (tan φ = 0.329)?",
                ["112,0 kVAr", "221,2 kVAr", "352,8 kVAr", "400,0 kVAr"],
                ["112,0 кВАр", "221,2 кВАр", "352,8 кВАр", "400,0 кВАр"],
                ["112.0 kVAr", "221.2 kVAr", "352.8 kVAr", "400.0 kVAr"],
                1,
                "Q_k = 400 × (0,882 − 0,329) = 400 × 0,553 = 221,2 kVAr (standart 225/250 kVAr UKRM).",
                "Q_k = 400 × (0,882 − 0,329) = 221,2 кВАр.",
                "Q_k = 400 × (0.882 − 0.329) = 221.2 kVAr.",
            ),
            _q(
                "e3_q3",
                "Tarmoqda reaktiv quvvat yetishmovchiligi yuzaga kelsa, birinchi navbatda qanday salbiy holat sodir bo‘ladi?",
                "Какое негативное явление возникает в сети в первую очередь при дефиците реактивной мощности?",
                "What is the primary negative consequence of a reactive power deficit in a power grid?",
                ["Chastota 60 Hz ga chiqadi", "Tarmoqda kuchlanish keskin pasayib ketadi", "Kuchlanish 2 baravar oshadi", "Hech narsa o‘zgarmaydi"],
                ["Частота вырастет до 60 Гц", "В сети резко снижается напряжение", "Напряжение удваивается", "Ничего не меняется"],
                ["Frequency rises to 60 Hz", "Grid voltage drops sharply", "Voltage doubles", "No effect"],
                1,
                "Reaktiv quvvat yetishmovchiligi tarmoq kuchlanishining keskin pasayishiga (hatto kuchlanish lavinasiga) olib keladi.",
                "Дефицит реактивной мощности ведёт к резкому снижению напряжения в сети.",
                "Reactive power deficit directly causes severe voltage drops across the grid.",
            ),
            _q(
                "e3_q4",
                "Sof aktiv yuklama (masalan, elektr isitkich — TEN) uchun reaktiv quvvat Q nechaga teng?",
                "Чему равна реактивная мощность Q для чисто активной нагрузки (например, ТЭН)?",
                "What is the reactive power Q of a purely resistive load (e.g., electric heater)?",
                ["Q = 0 kVAr (cos φ = 1)", "Q = P", "Q = 0,5 · P", "Q = S"],
                ["Q = 0 кВАр (cos φ = 1)", "Q = P", "Q = 0,5 · P", "Q = S"],
                ["Q = 0 kVAr (cos φ = 1)", "Q = P", "Q = 0.5 · P", "Q = S"],
                0,
                "Isitkichda magnit maydon hosil qiluvchi induktivlik yo‘q, shuning uchun cos φ = 1 va Q = 0.",
                "У нагревателя нет индуктивности, поэтому cos φ = 1 и Q = 0.",
                "Pure resistive heaters have cos φ = 1 and draw zero reactive power (Q = 0).",
            ),
            _q(
                "e3_q5",
                "3 ta nimstansiya yig‘indisi ΣP = 30 MVt va ΣQ = 18,81 MVAr bo‘lsa, umumiy to‘la quvvat ΣS taxminan qancha?",
                "Если сумма по 3 подстанциям ΣP = 30 МВт и ΣQ = 18,81 МВАр, чему равна полная мощность ΣS?",
                "If 3 substations total ΣP = 30 MW and ΣQ = 18.81 MVAr, what is total apparent power ΣS?",
                ["30,0 MVA", "35,41 MVA", "48,81 MVA", "18,81 MVA"],
                ["30,0 МВА", "35,41 МВА", "48,81 МВА", "18,81 МВА"],
                ["30.0 MVA", "35.41 MVA", "48.81 MVA", "18.81 MVA"],
                1,
                "ΣS = √(30² + 18,81²) = √(900 + 353,8) = 35,41 MVA.",
                "ΣS = √(30² + 18,81²) = 35,41 МВА.",
                "ΣS = √(30² + 18.81²) = 35.41 MVA.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 4
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 4,
        "title_i18n": {
            "uz": "4-dars. Elektr stansiyalari va elektr tarmoqlari konfiguratsiyalari",
            "ru": "Урок 4. Электростанции, графики нагрузки и конфигурации электрических сетей",
            "en": "Lesson 4. Power Plants, Load Curves, and Grid Topologies",
        },
        "content_i18n": {
            "uz": """## 4.1. Elektr stansiyalari va sutkalik yuklama grafigi
- **IES / BGQ** (55–60% FIK): Tizimning **bazaviy** yuklamasini ko‘taradi.
- **GES**: **1–2 daqiqada** ishga tushib, kechki **pik (18:00–21:00)** yuklamani qoplaydi.
- **QES / ShES + BESS**: Kunduzgi/shamolli ekologik generatsiya va BESS bilan barqarorlashtirish.

$$k_{\\text{to‘l}} = \\frac{P_{\\text{o‘rt}}}{P_{\\max}}, \\qquad T_{\\max} = \\frac{W_{\\text{yil}}}{P_{\\max}}, \\qquad U_{\\text{nom}} = 4{,}34 \\cdot \\sqrt{L + 16 \\cdot P}$$

## 4.2. Elektr tarmoqlari konfiguratsiyalari
- **Radial (nursimon)**: Har nimstansiyaga alohida liniya — oddiy, rele himoyasi oson (I/II toifa uchun 2 zanjir kerak).
- **Magistral**: Bitta liniyaga ketma-ket ulanish — arzon, lekin bosh qismda avariya bo‘lsa barcha keyingi iste’molchilar o‘chadi.
- **Halqasimon (yopiq)**: Ikki tomondan yopiq halqa — **yuqori ishonchlilik va kam isrof**, lekin rele himoyasi murakkabroq va QT toki yuqoriroq.

### Amaliy masala (Still formulasi)
$P = 25\\text{ MVt}$ quvvatni $L = 45\\text{ km}$ ga uzatish: $U_{\\text{nom}} = 4{,}34 \\times \\sqrt{45 + 16 \\times 25} = 4{,}34 \\times 21{,}1 = \\mathbf{91{,}6\\text{ kV}}$ → eng yaqin standart **110 kV** tanlanadi!
""",
            "ru": """## 4.1. Электростанции, графики нагрузки и схемы сетей
ТЭС/ПГУ несут базовую нагрузку, ГЭС за 1–2 минуты покрывают вечерний пик (18:00–21:00), СЭС/ВЭС + BESS — чистая генерация. Формула Стилла для выбора напряжения: $U_{\\text{ном}} = 4{,}34\\sqrt{L + 16P}$.
Схемы сетей: **радиальная** (простая, для I/II категории — двухцепная), **магистральная** (дешевле, но ниже надёжность), **кольцевая** (высокая надёжность и меньше потерь, сложнее РЗА).""",
            "en": """## 4.1. Power Plants, Load Curves & Network Topologies
Thermal/CCGT plants carry baseload, hydro plants ramp in 1–2 min for evening peaks (18:00–21:00), and Solar/Wind + BESS provide clean generation. Still's empirical formula: $U_{\\text{nom}} = 4.34\\sqrt{L + 16P}$.
Grid topologies: **Radial** (simple protection; double-circuit for Cat I/II), **Main/Trunk** (low capex, lower reliability), and **Ring/Loop** (high reliability and lower losses, more complex protection).""",
        },
        "quiz_data": [
            _q(
                "e4_q1",
                "Kechki pik (18:00–21:00) yuklamani 1–2 daqiqada tez ishga tushib qoplashda qaysi stansiya turi eng qulay?",
                "Какой тип электростанций наиболее удобен для покрытия вечернего пика за 1–2 минуты?",
                "Which power plant type is best suited to ramp up in 1–2 minutes for evening peak loads?",
                ["Ko‘mirli IES", "Gidroelektr stansiyasi (GES)", "Atom stansiyasi", "Faqat quyosh stansiyasi"],
                ["Угольная ТЭС", "Гидроэлектростанция (ГЭС)", "АЭС", "Только солнечная станция"],
                ["Coal thermal plant", "Hydroelectric power plant (HPP)", "Nuclear plant", "Solar PV only"],
                1,
                "GES turbinalari 1–2 daqiqada to‘liq quvvatga chiqadi, IES qozonlarini qizdirishga esa soatlar ketadi.",
                "Гидроагрегаты ГЭС набирают полную мощность за 1–2 минуты.",
                "Hydro turbines reach full output in 1–2 minutes, ideal for evening peak shaving.",
            ),
            _q(
                "e4_q2",
                "Still formulasi U_nom = 4,34 · √(L + 16·P) yordamida P = 25 MVt quvvatni L = 45 km ga uzatish uchun qaysi standart kuchlanish tanlanadi?",
                "Какое стандартное напряжение выбирается по формуле Стилла для P = 25 МВт и L = 45 км?",
                "Using Still's formula for P = 25 MW over L = 45 km, which standard voltage is selected?",
                ["10 kV", "35 kV", "110 kV", "500 kV"],
                ["10 кВ", "35 кВ", "110 кВ", "500 кВ"],
                ["10 kV", "35 kV", "110 kV", "500 kV"],
                2,
                "4,34 × √(45 + 400) = 91,6 kV → eng yaqin standart kuchlanish pog‘onasi 110 kV.",
                "4,34 × √445 = 91,6 кВ → ближайший стандарт 110 кВ.",
                "4.34 × √445 = 91.6 kV → nearest standard voltage level is 110 kV.",
            ),
            _q(
                "e4_q3",
                "Qaysi tarmoq konfiguratsiyasi har qanday uchastka uzilganda ham zaxira ta’minotni saqlaydi va kam isrof beradi?",
                "Какая конфигурация сети сохраняет резервное питание при обрыве любого участка и даёт меньшие потери?",
                "Which network topology maintains backup supply if any single segment fails and reduces losses?",
                ["Bir zanjirli radial", "Magistral", "Halqasimon (yopiq)", "Yakka shoxobcha"],
                ["Одноцепная радиальная", "Магистральная", "Кольцевая (замкнутая)", "Тупиковая"],
                ["Single-circuit radial", "Trunk/main", "Ring (closed-loop)", "Stub feeder"],
                2,
                "Halqasimon tarmoqda iste’molchilar ikki tomondan ta’minlanadi, ishonchlilik yuqori va isrof kam.",
                "В кольцевой сети питание двустороннее, что повышает надёжность и снижает потери.",
                "A closed ring feeds substations from both sides, boosting reliability and lowering losses.",
            ),
            _q(
                "e4_q4",
                "Nimstansiyada P_max = 27,5 MVt va sutkalik o‘rtacha yuklama P_o‘rt = 19,2 MVt bo‘lsa, to‘ldirish koeffitsiyenti k_to‘l qancha?",
                "При P_max = 27,5 МВт и P_ср = 19,2 МВт чему равен коэффициент заполнения графика нагрузки?",
                "If P_max = 27.5 MW and daily average P_avg = 19.2 MW, what is the load factor?",
                ["0,50 (50%)", "0,698 (69,8%)", "0,85 (85%)", "1,43 (143%)"],
                ["0,50 (50%)", "0,698 (69,8%)", "0,85 (85%)", "1,43 (143%)"],
                ["0.50 (50%)", "0.698 (69.8%)", "0.85 (85%)", "1.43 (143%)"],
                1,
                "k_to‘l = 19,2 / 27,5 = 0,698 (69,8%).",
                "k_зап = 19,2 / 27,5 = 0,698 (69,8%).",
                "Load factor = 19.2 / 27.5 = 0.698 (69.8%).",
            ),
            _q(
                "e4_q5",
                "Yuklama grafigi to‘ldirish koeffitsiyentining 1,0 ga yaqinlashishi nimani anglatadi?",
                "Что означает приближение коэффициента заполнения графика нагрузки к 1,0?",
                "What does a load factor approaching 1.0 signify?",
                ["Tarmoq deyarli ishlamayapti", "Yuklama sutka davomida tekis va uskunalar maksimal samaradorlik bilan ishlatilmoqda", "Qisqa tutashuv sodir bo‘lgan", "Kuchlanish pasaygan"],
                ["Сеть почти не работает", "Нагрузка равномерна в течение суток, оборудование используется максимально эффективно", "Произошло КЗ", "Упало напряжение"],
                ["Grid is mostly idle", "Load is steady throughout the day and assets are utilized efficiently", "Short circuit occurred", "Voltage sag"],
                1,
                "k_to‘l → 1 bo‘lganda o‘rtacha yuklama maksimalga yaqinlashadi va quvvatlardan samarali foydalaniladi.",
                "При k_зап → 1 график выравнивается, а генерирующие и сетевые мощности используются оптимально.",
                "Load factor near 1.0 means flat demand and optimal utilization of grid capacity.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 5
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 5,
        "title_i18n": {
            "uz": "5-dars. Kuch transformatorlari va nimstansiyalarni tanlash",
            "ru": "Урок 5. Силовые трансформаторы и выбор подстанций",
            "en": "Lesson 5. Power Transformers and Substation Sizing",
        },
        "content_i18n": {
            "uz": """## 5.1. Transformator ishlashi va 4 ta pasport ko‘rsatkichi
Kuch transformatori elektromagnit induksiya asosida 50 Hz chastotani saqlagan holda kuchlanishni o‘zgartiradi (FIK **98,5–99,5%**).
$$k_{\\text{tr}} = \\frac{U_1}{U_2} = \\frac{W_1}{W_2} = \\frac{I_2}{I_1}, \\qquad S_{\\text{nom}} \\ge \\frac{S_{\\max}}{k_{\\text{av}}} \\quad (k_{\\text{av}} = 1{,}4)$$

1. **$S_{\\text{nom}}$ (kVA / MVA)**: Standart qator 100–2500 kVA; 35–110 kV da `6,3; 10; 16; 25; 40; 63 MVA`.
2. **Salt yurish isrofi ($\\Delta P_0$, kVt)**: Po‘lat o‘zakdagi **doimiy** isrof (yuklama nol bo‘lsa ham yil bo‘yi 8 760 soat davom etadi).
3. **Qisqa tutashuv isrofi ($\\Delta P_q$, kVt)**: Chulg‘amlardagi yuklamaga (kvadratik) bog‘liq isrof.
4. **Qisqa tutashuv kuchlanishi ($u_k\\%$)**: 0,4 kV da `4,5–6%`, 110 kV da `10,5%` — QT tokini cheklaydi.

## 5.2. 1 ta yoki 2 ta transformator?
PUE va NavDKTU ETT (2026) bo‘yicha **I va II toifa** nimstansiyalarda albatta **2 ta bir xil** transformator o‘rnatiladi: normal rejimda **50–70%** yuklanish, bittasi ishdan chiqqanda esa ikkinchisi avariya rejimida **40% o‘ta yuklanish ($k_{\\text{av}} = 1{,}4$)** bilan sutkasiga 6 soatgacha butun yuklamani ko‘tara olishi shart!

### Amaliy masala
II toifa nimstansiya $S_{\\max} = 21{,}5\\text{ MVA}$: $S_{\\text{nom}} \\ge 21{,}5 / 1{,}4 = 15{,}36\\text{ MVA}$ → **2 × TDN-16000/110 (2 × 16 MVA)** ($k_{\\text{norm}} = 67\\%$, $k_{\\text{av}} = 1{,}34 \\le 1{,}40$).
""",
            "ru": """## 5.1. Выбор силовых трансформаторов
КПД масляных трансформаторов — **98,5–99,5%**. Паспортные параметры: $S_{\\text{ном}}$, постоянные потери холостого хода $\\Delta P_0$, нагрузочные потери $\\Delta P_q$ и $u_k\\%$ (4,5–6% на 0,4 кВ, 10,5% на 110 кВ).
Для подстанций I и II категорий ставят **2 трансформатора** по аварийному условию: $S_{\\text{ном}} \\ge S_{\\max} / 1{,}4$ (допустимая перегрузка 40% до 6 часов в сутки).""",
            "en": """## 5.1. Power Transformer Sizing
Oil-immersed power transformers achieve **98.5–99.5% efficiency**. Key ratings: $S_{\\text{nom}}$, constant core no-load loss $\\Delta P_0$, quadratic winding load loss $\\Delta P_q$, and impedance voltage $u_k\\%$ (4.5–6% at 0.4 kV, 10.5% at 110 kV).
Category I & II substations require **2 identical transformers** sized for N-1 contingency: $S_{\\text{nom}} \\ge S_{\\max} / 1.4$ (40% emergency overload up to 6 h/day).""",
        },
        "quiz_data": [
            _q(
                "e5_q1",
                "II toifa nimstansiyada maksimal yuklama S_max = 21,5 MVA. 2 ta transformator uchun avariya shartidan (k_av = 1,4) qaysi standart quvvat tanlanadi?",
                "Для подстанции II категории (S_max = 21,5 МВА) какую стандартную мощность 2 трансформаторов выбрать при k_ав = 1,4?",
                "For a Category II substation (S_max = 21.5 MVA) with 2 transformers and k_em = 1.4, which standard rating is chosen?",
                ["2 × 10 MVA", "2 × 16 MVA (TDN-16000/110)", "2 × 6,3 MVA", "1 × 25 MVA"],
                ["2 × 10 МВА", "2 × 16 МВА (ТДН-16000/110)", "2 × 6,3 МВА", "1 × 25 МВА"],
                ["2 × 10 MVA", "2 × 16 MVA (TDN-16000/110)", "2 × 6.3 MVA", "1 × 25 MVA"],
                1,
                "S_nom ≥ 21,5 / 1,4 = 15,36 MVA → standart qatordan 2 × 16 MVA tanlanadi (k_av = 1,34 ≤ 1,40).",
                "S_ном ≥ 21,5 / 1,4 = 15,36 МВА → ближайший стандарт 2 × 16 МВА.",
                "S_nom ≥ 21.5 / 1.4 = 15.36 MVA → next standard rating is 2 × 16 MVA.",
            ),
            _q(
                "e5_q2",
                "Transformatorning salt yurish isrofi (ΔP_0) qayerda hosil bo‘ladi va yuklama o‘zgarganda u qanday o‘zgaradi?",
                "Где возникают потери холостого хода трансформатора (ΔP_0) и как они зависят от нагрузки?",
                "Where do transformer no-load losses (ΔP_0) occur, and how do they vary with load?",
                ["Chulg‘amlarda, yuklama kvadratiga proporsional", "Po‘lat o‘zakda, yuklamaga bog‘liq emas (doimiy)", "Faqat moyda", "Yuklama nol bo‘lganda nolga teng"],
                ["В обмотках, пропорционально квадрату нагрузки", "В стальном сердечнике, постоянны и не зависят от нагрузки", "Только в масле", "Равны нулю без нагрузки"],
                ["In windings, quadratic with load", "In the steel core, constant regardless of load", "In cooling oil only", "Zero at no load"],
                1,
                "ΔP_0 po‘lat o‘zakni magnitlashga sarflanadi va transformator tarmoqda turgan barcha 8 760 soatda doimiy bo‘ladi.",
                "ΔP_0 — постоянные потери в стали сердечника, действующие все 8 760 часов работы под напряжением.",
                "ΔP_0 represents constant core magnetization losses present all 8,760 hours the transformer is energized.",
            ),
            _q(
                "e5_q3",
                "2 × 10 MVA transformatorli nimstansiya bitta transformator o‘chganda (k_av = 1,4) maksimal qancha MVA yuklamani ko‘tara oladi?",
                "Какую максимальную нагрузку (МВА) выдержит подстанция 2 × 10 МВА в аварийном режиме (k_ав = 1,4)?",
                "What maximum emergency load (MVA) can a 2 × 10 MVA substation carry with one unit out (k_em = 1.4)?",
                ["10 MVA", "14 MVA", "20 MVA", "28 MVA"],
                ["10 МВА", "14 МВА", "20 МВА", "28 МВА"],
                ["10 MVA", "14 MVA", "20 MVA", "28 MVA"],
                1,
                "10 MVA × 1,4 = 14 MVA (sutkasiga 6 soatgacha 40% o‘ta yuklanishga ruxsat etiladi).",
                "10 МВА × 1,4 = 14 МВА (допускается 40% перегрузка до 6 часов в сутки).",
                "10 MVA × 1.4 = 14 MVA (40% emergency overload for up to 6 h/day).",
            ),
            _q(
                "e5_q4",
                "TMG-1000/10 (1 000 kVA, 10/0,4 kV) transformatorining 0,4 kV past tomon nominal toki taxminan qancha?",
                "Чему равен номинальный ток на стороне 0,4 кВ трансформатора ТМГ-1000/10 (1 000 кВА)?",
                "What is the rated current on the 0.4 kV secondary side of a 1,000 kVA (10/0.4 kV) transformer?",
                ["57,7 A", "400 A", "1 443,4 A", "2 500 A"],
                ["57,7 А", "400 А", "1 443,4 А", "2 500 А"],
                ["57.7 A", "400 A", "1,443.4 A", "2,500 A"],
                2,
                "I_2 = 1 000 / (1,732 × 0,4) = 1 443,4 A (10 kV tomonidagi 57,7 A dan 25 baravar katta!).",
                "I_2 = 1 000 / (1,732 × 0,4) = 1 443,4 А.",
                "I_2 = 1,000 / (1.732 × 0.4) = 1,443.4 A (25× higher than the 10 kV primary current).",
            ),
            _q(
                "e5_q5",
                "Transformatorni doimiy tok (DC) manbaiga ulab bo‘lmasligining fizik sababi nima?",
                "В чём физическая причина невозможности работы трансформатора на постоянном токе (DC)?",
                "What is the physical reason a power transformer cannot operate on DC?",
                ["DC da magnit oqimi o‘zgarmagani uchun induksiya EYuK hosil bo‘lmaydi va birlamchi chulg‘am qizib yonadi", "DC kuchlanish yetmaydi", "Po‘lat o‘zak tok o‘tkazmaydi", "Chastota juda yuqori bo‘ladi"],
                ["При DC магнитный поток не меняется, ЭДС индукции не возникает и первичная обмотка сгорает", "Не хватает напряжения", "Сталь не проводит ток", "Слишком высокая частота"],
                ["DC produces no changing magnetic flux (no induced EMF), causing high current that burns the primary winding", "Voltage is too low", "Steel blocks flux", "Frequency is too high"],
                0,
                "Elektromagnit induksiya uchun o‘zgaruvchan magnit oqimi kerak; DC da induktiv qarshilik nol bo‘lib, chulg‘am qisqa tutashuvdek yonadi.",
                "Без переменного магнитного потока нет индуктивного сопротивления, и обмотка сгорит от большого тока.",
                "Without alternating flux, inductive reactance is zero and DC burns out the primary winding.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 6
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 6,
        "title_i18n": {
            "uz": "6-dars. Elektr uzatish liniyalari (havo va kabel) va sim kesimini tanlash",
            "ru": "Урок 6. Воздушные и кабельные линии электропередачи и выбор сечения проводов",
            "en": "Lesson 6. Overhead & Underground Power Lines and Conductor Sizing",
        },
        "content_i18n": {
            "uz": """## 6.1. Havo (EUL) va kabel (KL) liniyalari
- **EUL**: Tayanch, izolyator va po‘lat-alyuminiy (**AS** — alyuminiy tok o‘tkazadi, po‘lat o‘zak mexanik mustahkamlik beradi) simlar; arzon va ta’mirlash oson.
- **KL**: Yer osti **XLPE** (tikilgan polietilen) kabellar; EUL dan 2–4 baravar qimmat, lekin shahar/zavodlarda ob-havodan himoyalangan.

## 6.2. Sim kesimini tanlashning 4 ta oltin sharti (PUE)
1. **Iqtisodiy tok zichligi ($F_{\\text{iqt}}$)**: $I_{\\text{norm}} = \\frac{S_{\\max}}{n \\cdot \\sqrt{3} \\cdot U_{\\text{nom}}}$, $F_{\\text{iqt}} = \\frac{I_{\\text{norm}}}{j_{\\text{iqt}}}$ (AS simlarda $T_{\\max} = 3000\\text{–}5000\\text{ soat}$ da $j_{\\text{iqt}} = \\mathbf{1{,}1\\text{ A/mm}^2}$, $>5000\\text{ soat}$ da **1,0 A/mm²**).
2. **Avariya qizish toki ($I_{\\text{av}} \\le I_{\\text{rux}}$)**: AS simlarda $+70\\,^\\circ\\text{C}$ dan oshmasligi shart.
3. **Tojlanish (korona) sharti**: PUE minimal kesimlari — **110 kV $\\ge$ AS-70**, **220 kV $\\ge$ AS-240**.
4. **Kuchlanish yo‘qotilishi ($\\Delta U\\%$)**: 7-darsda tekshiriladi.

### Amaliy masala
110 kV ikki zanjirli ($n = 2$) liniya, $S_{\\max} = 38\\text{ MVA}$, $j_{\\text{iqt}} = 1{,}1\\text{ A/mm}^2$:
$I_{\\text{norm}} = 38\\,000 / (2 \\times 1{,}732 \\times 110) = 99{,}7\\text{ A}$; $F_{\\text{iqt}} = 99{,}7 / 1{,}1 = 90{,}6\\text{ mm}^2$ → **2 × AS-95/16** ($I_{\\text{av}} = 199{,}4\\text{ A} \\le 330\\text{ A}$, $95 \\ge 70\\text{ mm}^2$ — barcha shartlardan o‘tdi!).
""",
            "ru": """## 6.1. Линии электропередачи и выбор сечения проводов
В ВЛ используют сталеалюминиевые провода **АС** (алюминий проводит ток, сталь даёт прочность); в городах — кабели с изоляцией из сшитого полиэтилена (**XLPE**).
Выбор сечения по ПУЭ: 1) экономическая плотность тока $F_{\\text{эк}} = I_{\\text{норм}}/j_{\\text{эк}}$ (для АС $j_{\\text{эк}} = 1{,}0\\text{–}1{,}1\\text{ А/мм}^2$); 2) нагрев в аварийном режиме $I_{\\text{ав}} \\le I_{\\text{доп}}$; 3) условие короны (**110 кВ ≥ АС-70, 220 кВ ≥ АС-240**); 4) потеря напряжения $\\Delta U\\%$.""",
            "en": """## 6.1. Overhead Lines, Underground Cables, and Conductor Sizing
Overhead lines use steel-reinforced aluminum (**AS/ACSR**); urban networks use **XLPE** underground cables (2–4× costlier, weatherproof).
Four PUE sizing criteria: (1) Economic current density $F_{\\text{ec}} = I_{\\text{norm}}/j_{\\text{ec}}$ ($1.0\\text{–}1.1\\text{ A/mm}^2$ for AS); (2) Emergency thermal limit $I_{\\text{em}} \\le I_{\\text{allow}}$ (+70 °C); (3) Corona minimum (**110 kV ≥ AS-70, 220 kV ≥ AS-240**); (4) Voltage drop $\\Delta U\\%$.""",
        },
        "quiz_data": [
            _q(
                "e6_q1",
                "AS-120/19 havo liniyasi simi markasidagi 120 va 19 raqamlari nimani anglatadi?",
                "Что означают числа 120 и 19 в марке провода АС-120/19?",
                "What do the numbers 120 and 19 represent in an AS-120/19 overhead conductor designation?",
                ["120 m uzunlik, 19 kV kuchlanish", "120 mm² alyuminiy kesimi, 19 mm² po‘lat o‘zak kesimi", "120 A tok, 19 Ω qarshilik", "120 ta sim, 19 ta izolyator"],
                ["120 м длина, 19 кВ", "120 мм² сечение алюминия, 19 мм² сечение стального сердечника", "120 А, 19 Ом", "120 жил, 19 изоляторов"],
                ["120 m length, 19 kV", "120 mm² aluminum cross-section, 19 mm² steel core cross-section", "120 A, 19 Ω", "120 strands, 19 insulators"],
                1,
                "AS simda birinchi son tok o‘tkazuvchi alyuminiy kesimi (mm²), ikkinchisi mexanik mustahkamlik beruvchi po‘lat o‘zak kesimi (mm²).",
                "Первое число — сечение алюминиевой части (мм²), второе — сечение стального сердечника (мм²).",
                "120 mm² is the aluminum conductive area; 19 mm² is the steel core for mechanical tensile strength.",
            ),
            _q(
                "e6_q2",
                "PUE bo‘yicha tojlanish (korona) shartiga ko‘ra 110 kV va 220 kV havo liniyalari uchun minimal AS sim kesimi qancha?",
                "Каковы минимальные сечения провода АС по условию короны для ВЛ 110 кВ и 220 кВ по ПУЭ?",
                "What are the minimum AS conductor sizes for 110 kV and 220 kV lines under the PUE corona criterion?",
                ["110 kV ≥ AS-35, 220 kV ≥ AS-95", "110 kV ≥ AS-70, 220 kV ≥ AS-240", "110 kV ≥ AS-150, 220 kV ≥ AS-400", "Chegara yo‘q"],
                ["110 кВ ≥ АС-35, 220 кВ ≥ АС-95", "110 кВ ≥ АС-70, 220 кВ ≥ АС-240", "110 кВ ≥ АС-150, 220 кВ ≥ АС-400", "Ограничений нет"],
                ["110 kV ≥ AS-35, 220 kV ≥ AS-95", "110 kV ≥ AS-70, 220 kV ≥ AS-240", "110 kV ≥ AS-150, 220 kV ≥ AS-400", "No limit"],
                1,
                "Tojlanish (korona) isrofi oldini olish uchun 110 kV da kamida AS-70, 220 kV da kamida AS-240 olinadi.",
                "По условию короны: 110 кВ ≥ АС-70, 220 кВ ≥ АС-240.",
                "To prevent corona discharge losses: 110 kV ≥ AS-70 and 220 kV ≥ AS-240.",
            ),
            _q(
                "e6_q3",
                "Ikki zanjirli havo liniyasining bitta zanjiri avariya tufayli uzilsa, qolgan zanjirdagi tok necha baravar ortadi?",
                "Во сколько раз возрастает ток в оставшейся цепи двухцепной ВЛ при отключении одной цепи?",
                "If one circuit of a double-circuit overhead line trips, by what factor does current rise in the remaining circuit?",
                ["1,4 baravar", "2 baravar", "3 baravar", "O‘zgarmaydi"],
                ["В 1,4 раза", "В 2 раза", "В 3 раза", "Не меняется"],
                ["1.4×", "2×", "3×", "Unchanged"],
                1,
                "Butun quvvat bitta zanjirdan oqishga majbur bo‘ladi: I_av = 2 · I_norm (shuning uchun I_av ≤ I_rux tekshiriladi).",
                "Вся нагрузка переходит на одну цепь: I_ав = 2 · I_норм.",
                "The remaining circuit carries the full load: I_em = 2 × I_norm.",
            ),
            _q(
                "e6_q4",
                "40 km uzunlikdagi bir zanjirli AS-120/19 (r_0 = 0,244 Ω/km, x_0 = 0,415 Ω/km) liniyaning aktiv qarshiligi R qancha?",
                "Чему равно активное сопротивление R одноцепной линии АС-120/19 длиной 40 км (r_0 = 0,244 Ом/км)?",
                "What is the active resistance R of a 40 km single-circuit AS-120/19 line (r_0 = 0.244 Ω/km)?",
                ["4,88 Ω", "9,76 Ω", "16,60 Ω", "24,40 Ω"],
                ["4,88 Ом", "9,76 Ом", "16,60 Ом", "24,40 Ом"],
                ["4.88 Ω", "9.76 Ω", "16.60 Ω", "24.40 Ω"],
                1,
                "R = r_0 · L = 0,244 × 40 = 9,76 Ω (X = 0,415 × 40 = 16,60 Ω).",
                "R = 0,244 × 40 = 9,76 Ом.",
                "R = 0.244 × 40 = 9.76 Ω.",
            ),
            _q(
                "e6_q5",
                "AS simlar uchun T_max = 3 000–5 000 soat/yil bo‘lganda PUE iqtisodiy tok zichligi j_iqt nechaga teng?",
                "Чему равна экономическая плотность тока j_эк по ПУЭ для проводов АС при T_max = 3 000–5 000 ч/год?",
                "What is the PUE economic current density j_ec for AS conductors when T_max = 3,000–5,000 h/yr?",
                ["0,5 A/mm²", "1,1 A/mm²", "2,5 A/mm²", "5,0 A/mm²"],
                ["0,5 А/мм²", "1,1 А/мм²", "2,5 А/мм²", "5,0 А/мм²"],
                ["0.5 A/mm²", "1.1 A/mm²", "2.5 A/mm²", "5.0 A/mm²"],
                1,
                "PUE jadvaliga ko‘ra AS simlarda T_max = 3000–5000 soatda 1,1 A/mm², >5000 soatda 1,0 A/mm².",
                "По ПУЭ для АС: 1,1 А/мм² (3000–5000 ч) и 1,0 А/мм² (>5000 ч).",
                "PUE specifies 1.1 A/mm² for 3,000–5,000 h/yr and 1.0 A/mm² above 5,000 h/yr.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 7
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 7,
        "title_i18n": {
            "uz": "7-dars. Kuchlanish yo‘qotilishi, elektr sifati va kuchlanishni rostlash",
            "ru": "Урок 7. Потери напряжения, качество электроэнергии и регулирование напряжения",
            "en": "Lesson 7. Voltage Drop, Power Quality (GOST 32144-2013), and Voltage Regulation",
        },
        "content_i18n": {
            "uz": """## 7.1. Uch fazali liniyada kuchlanish yo‘qotilishi
$$\\Delta U = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{nom}}}, \\qquad \\Delta U\\% = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{nom}}^2} \\cdot 100\\%$$

## 7.2. Elektr energiyasi sifati me’yorlari (GOST 32144-2013)
- **0,4 kV kuchlanish og‘ishi**: Normal **$\\pm 5\\%$** (220 V da `209–231 V`), cheklangan/avariya **$\\pm 10\\%$** (`198–242 V`).
- **110 kV yo‘qotish**: Normal rejimda **$\\le 5\\text{–}10\\%$**, avariya rejimida **$\\le 15\\%$**.
- **Chastota (50 Hz)**: Normal **$\\pm 0{,}2\\text{ Hz}$** (95% vaqt), cheklangan **$\\pm 0{,}4\\text{ Hz}$** (100% vaqt).

## 7.3. Kuchlanishni rostlashning 3 asosiy usuli
1. **RPN (Yuklama ostida rostlash)**: 35–110 kV transformatorlarda elektrni o‘chirmasdan avtomatik ravishda **$\\pm 9 \\times 1{,}78\\%$ (jami $\\pm 16\\%$)** rostlaydi.
2. **PBV (Qo‘zg‘atishsiz almashtirish)**: 10/0,4 kV transformatorlarda faqat **tarmoqdan o‘chirgandan keyin** qo‘lda **$\\pm 2 \\times 2{,}5\\%$ ($\\pm 5\\%$)** sozlanadi.
3. **UKRM (Reaktiv kompensatsiya)**: $Q$ ni kamaytirib $Q \\cdot X$ yo‘qotishini qisqartiradi va liniya oxirida kuchlanishni ko‘taradi.
""",
            "ru": """## 7.1. Потери напряжения, ГОСТ 32144-2013 и регулирование
$\\Delta U = (PR + QX)/U_{\\text{ном}}$. Нормы **ГОСТ 32144-2013**: отклонение напряжения на 0,4 кВ — **±5%** (предельно **±10%**), частота 50 Гц — **±0,2 Гц** (95% времени) / **±0,4 Гц** (100%).
Средства регулирования: **РПН** (автоматически под нагрузкой ±9×1,78% = ±16% на 35–110 кВ), **ПБВ** (вручную после отключения ±2×2,5% = ±5% на 10/0,4 кВ) и **УКРМ** (снижение $Q\\cdot X$).""",
            "en": """## 7.1. Voltage Drop, GOST 32144-2013, and Tap Changers
$\\Delta U = (PR + QX)/U_{\\text{nom}}$. **GOST 32144-2013** power quality limits: 0.4 kV voltage **±5%** normal (**±10%** max), frequency 50 Hz **±0.2 Hz** (95% time) / **±0.4 Hz** (100%).
Regulation methods: **OLTC/RPN** (automatic under load ±9×1.78% = ±16% on 35–110 kV), **DETC/PBV** (manual off-circuit ±2×2.5% = ±5% on 10/0.4 kV), and **UKRM** capacitor banks.""",
        },
        "quiz_data": [
            _q(
                "e7_q1",
                "GOST 32144-2013 bo‘yicha 0,4 kV tarmoqda kuchlanish og‘ishining normal va cheklangan chegaralari qancha?",
                "Каковы нормальные и предельно допустимые отклонения напряжения в сети 0,4 кВ по ГОСТ 32144-2013?",
                "What are the normal and maximum voltage deviation limits at 0.4 kV per GOST 32144-2013?",
                ["Normal ±1%, cheklangan ±2%", "Normal ±5%, cheklangan ±10%", "Normal ±10%, cheklangan ±20%", "Normal ±15%, cheklangan ±25%"],
                ["Норма ±1%, предел ±2%", "Норма ±5%, предел ±10%", "Норма ±10%, предел ±20%", "Норма ±15%, предел ±25%"],
                ["Normal ±1%, max ±2%", "Normal ±5%, max ±10%", "Normal ±10%, max ±20%", "Normal ±15%, max ±25%"],
                1,
                "GOST 32144-2013 bo‘yicha normal ±5% (209–231 V), cheklangan ±10% (198–242 V).",
                "По ГОСТ 32144-2013: ±5% в норме и ±10% предельно.",
                "GOST 32144-2013 sets ±5% normal and ±10% maximum limits.",
            ),
            _q(
                "e7_q2",
                "RPN va PBV kuchlanish rostlash qurilmalarining asosiy farqi nimada?",
                "В чём главное отличие устройств регулирования напряжения РПН и ПБВ?",
                "What is the key difference between RPN (OLTC) and PBV (DETC) transformer tap changers?",
                ["Farqi yo‘q", "RPN transformatorni o‘chirmasdan yuklama ostida avtomatik rostlaydi, PBV esa faqat o‘chirib qo‘lda sozlanadi", "PBV faqat 500 kV da bo‘ladi", "RPN faqat doimiy tokda ishlaydi"],
                ["Разницы нет", "РПН регулирует автоматически под нагрузкой без отключения, а ПБВ — только вручную после отключения", "ПБВ только на 500 кВ", "РПН работает на DC"],
                ["No difference", "RPN adjusts automatically under load; PBV requires de-energizing the transformer for manual adjustment", "PBV is 500 kV only", "RPN is DC only"],
                1,
                "RPN 35–110 kV da yuklama ostida ±16%, PBV esa 10/0,4 kV da tarmoqdan uzib ±5% rostlaydi.",
                "РПН работает под нагрузкой (±16% на 35–110 кВ), ПБВ — без возбуждения (±5% на 10/0,4 кВ).",
                "RPN operates live under load (±16%); PBV requires switching off the transformer (±5%).",
            ),
            _q(
                "e7_q3",
                "110 kV liniya (R = 9,76 Ω, X = 16,60 Ω) orqali P = 25 MVt va Q = 15 MVAr uzatilmoqda. Kuchlanish yo‘qotilishi ΔU% qancha?",
                "По линии 110 кВ (R = 9,76 Ом, X = 16,60 Ом) передаётся P = 25 МВт и Q = 15 МВАр. Чему равно ΔU%?",
                "A 110 kV line (R = 9.76 Ω, X = 16.60 Ω) carries P = 25 MW and Q = 15 MVAr. What is ΔU%?",
                ["1,50%", "4,07%", "8,90%", "14,2%"],
                ["1,50%", "4,07%", "8,90%", "14,2%"],
                ["1.50%", "4.07%", "8.90%", "14.2%"],
                1,
                "ΔU = (25×9,76 + 15×16,60) / 110 = 493 / 110 = 4,48 kV → (4,48 / 110)×100% = 4,07%.",
                "ΔU = 4,48 кВ; ΔU% = 4,07% (норма).",
                "ΔU = 4.48 kV → ΔU% = 4.07% (well within limits).",
            ),
            _q(
                "e7_q4",
                "GOST 32144-2013 bo‘yicha 50 Hz chastota og‘ishining normal (95% vaqt) chegarasi qancha?",
                "Каков нормальный допуск отклонения частоты 50 Гц (95% времени) по ГОСТ 32144-2013?",
                "What is the normal frequency deviation limit (95% of time) at 50 Hz under GOST 32144-2013?",
                ["±0,2 Hz", "±1,0 Hz", "±2,5 Hz", "±5,0 Hz"],
                ["±0,2 Гц", "±1,0 Гц", "±2,5 Гц", "±5,0 Гц"],
                ["±0.2 Hz", "±1.0 Hz", "±2.5 Hz", "±5.0 Hz"],
                0,
                "Normal chegara ±0,2 Hz (95% vaqt), cheklangan chegara ±0,4 Hz (100% vaqt).",
                "Норма ±0,2 Гц (95% времени), предел ±0,4 Гц (100% времени).",
                "±0.2 Hz for 95% of the time and ±0.4 Hz for 100% of the time.",
            ),
            _q(
                "e7_q5",
                "Kondensator batareyasi (UKRM) o‘rnatish liniya oxiridagi kuchlanishni qaysi mexanizm orqali ko‘taradi?",
                "За счёт какого механизма установка конденсаторов (УКРМ) повышает напряжение в конце линии?",
                "By what mechanism does installing a capacitor bank (UKRM) raise end-of-line voltage?",
                ["Aktiv quvvat P ni nolga tushiradi", "Reaktiv quvvat Q ni kamaytirib Q·X kuchlanish yo‘qotishini qisqartiradi", "Chastotani oshiradi", "Liniya uzunligini qisqartiradi"],
                ["Обнуляет P", "Снижает реактивную мощность Q и сокращает составляющую потерь Q·X", "Повышает частоту", "Укорачивает линию"],
                ["Zeroes active power P", "Reduces reactive power Q, shrinking the Q·X voltage drop term", "Raises frequency", "Shortens line length"],
                1,
                "ΔU = (P·R + Q·X)/U_nom formulasida Q kamayishi Q·X qo‘shiluvchisini bevosita qisqartiradi.",
                "Уменьшение Q снижает падение напряжения Q·X / U_ном.",
                "Lowering Q directly shrinks the inductive voltage drop term Q·X / U_nom.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 8
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 8,
        "title_i18n": {
            "uz": "8-dars. Elektr tarmoqlarida quvvat va energiya isroflarini hisoblash",
            "ru": "Урок 8. Расчёт потерь мощности и электроэнергии в электрических сетях",
            "en": "Lesson 8. Power and Annual Energy Loss Calculations in Electrical Grids",
        },
        "content_i18n": {
            "uz": """## 8.1. Liniya va transformatorlardagi quvvat isroflari
O‘zbekiston elektr tarmoqlarida texnik isroflar o‘rtacha **10–13%** ni tashkil etadi:

$$\\Delta P_{\\text{lin}} = \\frac{P^2 + Q^2}{U_{\\text{nom}}^2} \\cdot R, \\qquad \\Delta P_{\\text{tr}} = n \\cdot \\Delta P_0 + \\frac{1}{n} \\cdot \\Delta P_q \\cdot \\left(\\frac{S_{\\max}}{S_{\\text{nom}}}\\right)^2$$

## 8.2. Maksimal isroflar vaqti ($\\tau$) va yillik energiya isrofi ($\\Delta W$)
Yil davomida yuklama o‘zgarib turgani uchun yuklama isroflari 8 760 soatga emas, balki **maksimal isroflar vaqti ($\\tau$)** ga ko‘paytiriladi; transformatorning salt yurish isrofi ($\\Delta P_0$) esa yil bo‘yi **8 760 soat** davom etadi!

$$\\tau = \\left(0{,}124 + \\frac{T_{\\max}}{10\\,000}\\right)^2 \\cdot 8760, \\qquad \\Delta W_{\\text{yil}} = \\Delta P_{\\text{lin}} \\cdot \\tau + n \\cdot \\Delta P_0 \\cdot 8760 + \\Delta P_{\\text{yuk,tr}} \\cdot \\tau$$

### Amaliy masala
40 km 110 kV liniya ($R = 9{,}76\\;\\Omega$, $P = 25\\text{ MVt}$, $Q = 15\\text{ MVAr}$, $T_{\\max} = 5\\,000\\text{ soat/yil}$):
$\\Delta P_{\\text{lin}} = (25^2 + 15^2)/110^2 \\times 9{,}76 = \\mathbf{0{,}686\\text{ MVt}}$; $\\tau = (0{,}124 + 0{,}500)^2 \\times 8760 = \\mathbf{3\\,411\\text{ soat/yil}}$; $\\Delta W_{\\text{lin}} = 0{,}686 \\times 3411 = \\mathbf{2\\,340\\text{ MVt}\\cdot\\text{soat/yil}}$.
""",
            "ru": """## 8.1. Расчёт потерь мощности и энергии
Потери в линии: $\\Delta P_{\\text{лин}} = (P^2+Q^2)/U_{\\text{ном}}^2 \\cdot R$. Потери в $n$ трансформаторах: $\\Delta P_{\\text{тр}} = n\\Delta P_0 + (1/n)\\Delta P_q(S_{\\max}/S_{\\text{ном}})^2$.
Годовые потери энергии рассчитываются через время максимальных потерь $\\tau = (0{,}124 + T_{\\max}/10000)^2 \\cdot 8760$: постоянные потери $\\Delta P_0$ умножаются на **8 760 ч**, а нагрузочные — на **$\\tau$**.""",
            "en": """## 8.1. Power and Annual Energy Loss Calculations
Line loss: $\\Delta P_{\\text{line}} = (P^2+Q^2)/U_{\\text{nom}}^2 \\cdot R$. Transformer loss ($n$ parallel units): $\\Delta P_{\\text{tr}} = n\\Delta P_0 + (1/n)\\Delta P_q(S_{\\max}/S_{\\text{nom}})^2$.
Annual energy loss uses maximum loss hours $\\tau = (0.124 + T_{\\max}/10000)^2 \\cdot 8760$: constant core loss $\\Delta P_0$ runs **8,760 h/yr**, while load losses multiply by **$\\tau$**.""",
        },
        "quiz_data": [
            _q(
                "e8_q1",
                "Liniyadagi yuklama (P va Q) 2 baravar kamaysa, liniyadagi aktiv quvvat isrofi necha baravar kamayadi?",
                "Во сколько раз снизятся активные потери мощности в линии при уменьшении нагрузки в 2 раза?",
                "If line load drops by half (2×), by what factor do active line power losses decrease?",
                ["2 baravar", "4 baravar", "8 baravar", "O‘zgarmaydi"],
                ["В 2 раза", "В 4 раза", "В 8 раз", "Не изменятся"],
                ["2×", "4×", "8×", "Unchanged"],
                1,
                "ΔP_lin = (P² + Q²)/U² · R — yuklama kvadratiga bog‘liq bo‘lgani uchun 2² = 4 baravar kamayadi.",
                "Потери пропорциональны квадрату нагрузки — снижение в 2² = 4 раза.",
                "Losses scale quadratically with load, so halving load reduces losses by 2² = 4×.",
            ),
            _q(
                "e8_q2",
                "Yillik elektr energiyasi isrofini hisoblashda transformatorning salt yurish isrofi (ΔP_0) necha soatga ko‘paytiriladi?",
                "На сколько часов в год умножаются потери холостого хода трансформатора (ΔP_0) при расчёте ΔW?",
                "How many hours per year are transformer no-load losses (ΔP_0) multiplied by in annual loss calculations?",
                ["τ soatga", "T_max soatga", "8 760 soatga", "4 380 soatga"],
                ["На τ часов", "На T_max часов", "На 8 760 часов", "На 4 380 часов"],
                ["τ hours", "T_max hours", "8,760 hours", "4,380 hours"],
                2,
                "Salt yurish isrofi transformator tarmoqda turgan barcha 8 760 soatda uzluksiz davom etadi; faqat yuklama isroflari τ ga ko‘paytiriladi.",
                "Холостой ход действует непрерывно 8 760 ч/год, а нагрузочные потери умножаются на τ.",
                "No-load core loss is continuous for all 8,760 hours/year; only load losses multiply by τ.",
            ),
            _q(
                "e8_q3",
                "T_max = 5 000 soat/yil bo‘lganda maksimal isroflar vaqti τ = (0,124 + T_max/10000)² · 8760 nechaga teng?",
                "Чему равно время максимальных потерь τ при T_max = 5 000 ч/год?",
                "What is the maximum loss time τ when T_max = 5,000 h/yr?",
                ["1 500 soat/yil", "3 411 soat/yil", "5 000 soat/yil", "8 760 soat/yil"],
                ["1 500 ч/год", "3 411 ч/год", "5 000 ч/год", "8 760 ч/год"],
                ["1,500 h/yr", "3,411 h/yr", "5,000 h/yr", "8,760 h/yr"],
                1,
                "(0,124 + 0,500)² × 8760 = 0,3894 × 8760 = 3 411 soat/yil.",
                "(0,124 + 0,500)² × 8760 = 3 411 ч/год.",
                "(0.124 + 0.500)² × 8,760 = 3,411 h/yr.",
            ),
            _q(
                "e8_q4",
                "Tungi kam yuklamada 2 transformatorli nimstansiyada bitta transformatorni vaqtincha o‘chirish qaysi isrofni tejaydi?",
                "Какие потери экономит временное отключение одного из двух трансформаторов при малой ночной нагрузке?",
                "Temporarily switching off one transformer at a 2-transformer substation during light night load saves which loss?",
                ["Salt yurish (po‘lat) isrofi ΔP_0 ni", "Liniya korona isrofini", "Kabel qizishini", "Chastota og‘ishini"],
                ["Потери холостого хода (в стали) ΔP_0", "Потери на корону", "Нагрев кабеля", "Отклонение частоты"],
                ["No-load core losses ΔP_0", "Line corona losses", "Cable heating", "Frequency drift"],
                0,
                "Kam yuklamada bitta transformatorni o‘chirish uning doimiy salt yurish isrofi ΔP_0 ni butunlay yo‘qotadi.",
                "Отключение второго трансформатора на малой нагрузке устраняет его постоянные потери ΔP_0.",
                "De-energizing the second unit eliminates its continuous core no-load loss ΔP_0.",
            ),
            _q(
                "e8_q5",
                "20 MVt quvvatni 50 km ga uzatishda kuchlanishni 35 kV dan 110 kV ga oshirish aktiv isrofni taxminan qanchadan qanchagacha tushiradi?",
                "Примерно с какого до какого уровня снижаются потери при передаче 20 МВт на 50 км при переходе с 35 кВ на 110 кВ?",
                "Roughly how much does active power loss drop when shifting 20 MW over 50 km from 35 kV to 110 kV?",
                ["19,9% dan 2,0% gacha", "50% dan 45% gacha", "5% dan 4% gacha", "O‘zgarmaydi"],
                ["С 19,9% до 2,0%", "С 50% до 45%", "С 5% до 4%", "Не меняется"],
                ["From ~19.9% down to ~2.0%", "From 50% to 45%", "From 5% to 4%", "Unchanged"],
                0,
                "ΔP ~ 1/U² qonuniyatiga ko‘ra 35 kV dagi ~19,92% isrof 110 kV da 2,02% gacha (qariyb 10 barobar) tushadi.",
                "По закону ΔP ~ 1/U² потери падают почти в 10 раз: с 19,92% до 2,02%.",
                "Per ΔP ∝ 1/U², losses drop nearly 10× from ~19.92% at 35 kV to ~2.02% at 110 kV.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 9
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 9,
        "title_i18n": {
            "uz": "9-dars. Qisqa tutashuv toklari, rele himoyasi (RZA) va elektr xavfsizligi",
            "ru": "Урок 9. Токи короткого замыкания, релейная защита (РЗА) и электробезопасность",
            "en": "Lesson 9. Short-Circuit Currents, Relay Protection (RZA), and Electrical Safety",
        },
        "content_i18n": {
            "uz": """## 9.1. Qisqa tutashuv (QT) va zarba toki
QT paytida tok normal tokdan **10–50 baravar** oshadi va **0,1–0,5 soniya** ichida uzilishi shart. Turlari: uch fazali ($K^{(3)}$ — eng og‘ir), ikki fazali ($K^{(2)}$), bir fazali yerga/nolga ($K^{(1)}$ — 70–80% holatda).

$$I_q^{(3)} = \\frac{U_{\\text{o‘rt}}}{\\sqrt{3} \\cdot \\sqrt{R_\\Sigma^2 + X_\\Sigma^2}}, \\qquad i_{\\text{zarb}} = \\sqrt{2} \\cdot k_{\\text{zarb}} \\cdot I_q^{(3)} \\quad (k_{\\text{zarb}} = 1{,}3\\text{–}1{,}8)$$

## 9.2. Rele himoyasi (RZA) 4 ta talabi va himoya qurilmalari
1. **Selektivlik** (faqat nosoz uchastkani uzish), 2. **Tezkorlik**, 3. **Sezgirlik**, 4. **Ishonchlilik**.
- **MCB / MCCB (0,23/0,4 kV)**: O‘ta yuklanish (issiq) + QT (magnit) himoya.
- **UZO / RCD (30 mA, 0,04 s)**: Insonni tok urishidan himoya (**50 mA** dan yuqori AC tok hayotga o‘ta xavfli!).
- **Vakuumli / Elegaz ($\\text{SF}_6$) o‘chirgich (6–500 kV)**: Katta QT tokini yoyi bilan uzish.
- **PUE yerga ulash**: $R_{\\text{PE}} \\le 4\\;\\Omega$; TN-S / TN-C-S tizimi (alohida N va PE).
- **PTB 5 oltin qoidasi**: (1) Barcha tomondan o‘chirish va ko‘rinadigan uzilish; (2) Bloklash va plakat ilish; (3) Indikator bilan kuchlanish yo‘qligini tekshirish; (4) Ko‘chma yerga ulagich qo‘yish; (5) Ish joyini to‘sish.
""",
            "ru": """## 9.1. Токи КЗ, РЗА и электробезопасность
Трёхфазное КЗ: $I_q^{(3)} = U_{\\text{ср}} / (\\sqrt{3}\\cdot Z_\\Sigma)$, ударный ток $i_{\\text{уд}} = \\sqrt{2}\\,k_{\\text{уд}}\\,I_q^{(3)}$. 4 требования к РЗА: **селективность, быстродействие, чувствительность, надёжность**.
Для человека опасен переменный ток > **50 мА**; защита — УЗО **30 мА** (0,04 с) и заземление PE **$R_{\\text{PE}} \\le 4\\;\\Omega$**. Соблюдаются 5 золотых правил ПТБ.""",
            "en": """## 9.1. Short-Circuit Currents, Protection (RZA), and Safety
Three-phase fault: $I_q^{(3)} = U_{\\text{avg}} / (\\sqrt{3}\\,Z_\\Sigma)$, peak impulse $i_{\\text{pk}} = \\sqrt{2}\\,k_{\\text{pk}}\\,I_q^{(3)}$. Four RZA requirements: **Selectivity, Speed, Sensitivity, Reliability**.
AC current > **50 mA** is lethal; protection requires **30 mA RCD** (0.04 s) and earthing **$R_{\\text{PE}} \\le 4\\;\\Omega$**, plus the 5 golden electrical maintenance safety rules.""",
        },
        "quiz_data": [
            _q(
                "e9_q1",
                "Rele himoyasi va avtomatikasining (RZA) «selektivlik» talabi nimani anglatadi?",
                "Что означает требование «селективности» релейной защиты и автоматики (РЗА)?",
                "What does the 'selectivity' requirement of relay protection (RZA) mean?",
                ["Butun shaharni birdan o‘chirish", "Faqat avariya sodir bo‘lgan uchastkani uzib, qolgan sog‘lom qismlarni elektr bilan qoldirish", "Faqat kunduzi ishlash", "Kuchlanishni 2 baravar oshirish"],
                ["Отключить весь город сразу", "Отключить только повреждённый участок, оставив исправную часть сети в работе", "Работать только днём", "Удвоить напряжение"],
                ["Shut down the entire city", "Isolate only the faulted section while keeping healthy parts energized", "Operate only in daytime", "Double the voltage"],
                1,
                "Selektivlik — tarmoqning faqat shikastlangan qismini aniq uzish tamoyilidir.",
                "Селективность обеспечивает отключение исключительно повреждённого элемента сети.",
                "Selectivity ensures only the faulted circuit trips, preserving supply to all healthy feeders.",
            ),
            _q(
                "e9_q2",
                "Oddiy avtomatik o‘chirgich (MCB) va UZO (RCD) o‘rtasidagi asosiy vazifa farqi nimada?",
                "В чём основное отличие назначения обычного автомата (MCB) и УЗО (RCD)?",
                "What is the core functional difference between an MCB and an RCD (UZO)?",
                ["MCB simni o‘ta yuklanish va QT dan, UZO (30 mA) esa insonni sizish tokidan (tok urishidan) himoya qiladi", "Ikkalasi bir xil", "UZO faqat 110 kV da ishlaydi", "MCB faqat yerga ulaydi"],
                ["MCB защищает кабель от перегрузки и КЗ, а УЗО (30 мА) — человека от поражения током утечки", "Они одинаковы", "УЗО только на 110 кВ", "MCB только заземляет"],
                ["MCB protects cables from overload/short-circuit; RCD (30 mA) protects humans from earth leakage shock", "They are identical", "RCD is 110 kV only", "MCB only grounds"],
                0,
                "MCB o‘ta yuklanish/QT dan simni, UZO (30 mA, 0,04 s) esa inson hayotini himoya qiladi.",
                "MCB защищает проводку от перегрузки и КЗ, а УЗО 30 мА спасает жизнь человека при утечке.",
                "MCB protects wiring against overcurrent; 30 mA RCD trips in 0.04 s to prevent electrocution.",
            ),
            _q(
                "e9_q3",
                "Inson tanasi uchun necha milliamperdan (mA) yuqori o‘zgaruvchan tok hayot uchun o‘ta xavfli hisoblanadi?",
                "Какой переменный ток (в мА) считается смертельно опасным для человека?",
                "Above what AC current (mA) is electrical shock considered life-threatening to humans?",
                ["5 mA", "10 mA", "50 mA (0,05 A)", "500 mA"],
                ["5 мА", "10 мА", "50 мА (0,05 А)", "500 мА"],
                ["5 mA", "10 mA", "50 mA (0.05 A)", "500 mA"],
                2,
                "50 mA dan yuqori AC tok yurak fibrillyatsiyasini chaqiradi; shuning uchun inson himoyasiga 30 mA UZO qo‘yiladi.",
                "Ток выше 50 мА смертельно опасен, поэтому для защиты людей применяют УЗО на 30 мА.",
                "AC current above 50 mA can cause fatal ventricular fibrillation, hence 30 mA RCD protection.",
            ),
            _q(
                "e9_q4",
                "10 kV shinalarda (U_o‘rt = 10,5 kV, Z_Σ = 1,16 Ω) uch fazali qisqa tutashuv toki I_q^(3) taxminan qancha?",
                "Чему равен ток трёхфазного КЗ на шинах 10 кВ (U_ср = 10,5 кВ, Z_Σ = 1,16 Ом)?",
                "What is the 3-phase short-circuit current on 10 kV busbars (U_avg = 10.5 kV, Z_Σ = 1.16 Ω)?",
                ["1,25 kA", "5,23 kA", "13,3 kA", "25,0 kA"],
                ["1,25 кА", "5,23 кА", "13,3 кА", "25,0 кА"],
                ["1.25 kA", "5.23 kA", "13.3 kA", "25.0 kA"],
                1,
                "I_q^(3) = 10,5 / (1,732 × 1,16) = 5,23 kA (zarba toki i_zarb = 13,3 kA → 20 kA vakuumli o‘chirgich).",
                "I_q^(3) = 10,5 / (1,732 × 1,16) = 5,23 кА.",
                "I_q^(3) = 10.5 / (1.732 × 1.16) = 5.23 kA (impulse peak 13.3 kA).",
            ),
            _q(
                "e9_q5",
                "Amaliyotda elektr tarmoqlarida qaysi qisqa tutashuv turi eng ko‘p (70–80% holatda) uchraydi?",
                "Какой вид короткого замыкания встречается в сетях чаще всего (70–80% случаев)?",
                "Which type of short-circuit fault occurs most frequently (70–80% of cases) in power networks?",
                ["Uch fazali K^(3)", "Ikki fazali K^(2)", "Bir fazali yerga/nolga tutashuv K^(1)", "To‘rt fazali"],
                ["Трёхфазное K^(3)", "Двухфазное K^(2)", "Однофазное на землю/ноль K^(1)", "Четырёхфазное"],
                ["Three-phase K^(3)", "Two-phase K^(2)", "Single-phase to ground/neutral K^(1)", "Four-phase"],
                2,
                "70–80% holatda bir fazali K^(1) uchraydi, lekin uskunalarni tanlashda eng og‘ir uch fazali K^(3) hisoblanadi.",
                "В 70–80% случаев происходит однофазное КЗ K^(1), но аппаратуру выбирают по самому тяжёлому K^(3).",
                "Single-line-to-ground faults K^(1) account for 70–80% of faults, while K^(3) governs equipment sizing.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 10
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 10,
        "title_i18n": {
            "uz": "10-dars. Tarmoqni texnik-iqtisodiy taqqoslash, ASKUE va Smart Grid",
            "ru": "Урок 10. Технико-экономическое сравнение сетей, АСКУЭ и Smart Grid",
            "en": "Lesson 10. Techno-Economic Grid Comparison, AMI (ASKUE), and Smart Grids",
        },
        "content_i18n": {
            "uz": """## 10.1. Keltirilgan yillik xarajatlar ($Z$) mezoni (NavDKTU ETT, 2026)
Eng arzon quriladigan tarmoq varianti ko‘pincha katta isrof berib 10 yilda qimmatga tushadi. Shuning uchun variantlar **keltirilgan yillik xarajatlar ($Z$)** minimumi bo‘yicha taqqoslanadi:

$$Z = E_n \\cdot K + C_{\\text{eksp}}, \\qquad C_{\\text{eksp}} = C_{\\text{am}} + C_{\\text{isrof}} \\quad (C_{\\text{isrof}} = \\Delta W_{\\text{yil}} \\cdot \\beta)$$
bu yerda $E_n = \\mathbf{0{,}12}$ (me’yoriy samaradorlik koeffitsiyenti), $C_{\\text{am}} \\approx 6\\text{–}8\\%\\,K$, $\\beta$ — 1 kVt·soat narxi. **Eng kichik $Z$ g‘olib!**

## 10.2. Raqamli energetika: ASKUE, SCADA va Smart Grid
- **ASKUE (Aqlli hisoblagichlar)**: Masofadan real vaqtda o‘lchash, tijorat isroflarini (o‘g‘irlikni) yo‘qotish va quyosh FES dan tarmoqqa sotilgan elektrni **ikki tomonlama** hisoblash.
- **SCADA / EMS**: Dispetcher markazidan barcha nimstansiyalarni real vaqtda nazorat va masofadan boshqarish.
- **Taqsimlangan generatsiya + BESS**: Prosumerlar tomidagi FES va yirik BESS orqali pik yuklamani yumshatish.
- **Raqamli nimstansiya (IEC 61850)**: Mis kabellar o‘rniga optik tolali aloqa va millisoniyali raqamli rele himoyasi.

### Amaliy masala
1-variant (radial): $K_1 = 40\\text{ mlrd}$, $C_{\\text{am},1} = 2{,}8\\text{ mlrd}$, $\\Delta W_1 = 3{,}5\\text{ mln kVt}\\cdot\\text{soat}$ → $Z_1 = 4{,}8 + 2{,}8 + 3{,}85 = \\mathbf{11{,}45\\text{ mlrd/yil}}$.
2-variant (halqa): $K_2 = 44\\text{ mlrd}$, $C_{\\text{am},2} = 3{,}08\\text{ mlrd}$, $\\Delta W_2 = 2{,}1\\text{ mln kVt}\\cdot\\text{soat}$ → $Z_2 = 5{,}28 + 3{,}08 + 2{,}31 = \\mathbf{10{,}67\\text{ mlrd/yil}}$ → **2-variant g‘olib** (yiliga 0,78 mlrd so‘m arzon!).
""",
            "ru": """## 10.1. Приведённые затраты (Z), АСКУЭ и Smart Grid
Варианты сетей сравнивают по минимуму приведённых годовых затрат: $Z = 0{,}12\\,K + C_{\\text{ам}} + \\Delta W_{\\text{год}}\\cdot \\beta$.
Цифровая энергетика опирается на 4 технологии: **АСКУЭ** (дистанционный и двусторонний учёт для ФЭС), **SCADA/EMS**, распределённую генерацию с **BESS** и цифровые подстанции (**IEC 61850**).""",
            "en": """## 10.1. Annualized Cost Criterion (Z), AMI (ASKUE), and Smart Grid
Grid alternatives are selected by minimizing annualized total cost: $Z = 0.12\\,K + C_{\\text{am}} + \\Delta W_{\\text{yr}}\\cdot \\beta$.
Modern Smart Grids rest on four pillars: **ASKUE/AMI** (smart bidirectional metering for prosumers), **SCADA/EMS**, distributed PV + **BESS**, and digital substations (**IEC 61850**).""",
        },
        "quiz_data": [
            _q(
                "e10_q1",
                "Elektr tarmog‘i variantlarini texnik-iqtisodiy taqqoslashda qaysi mezon bo‘yicha g‘olib aniqlanadi?",
                "По какому критерию выбирается лучший вариант электрической сети при технико-экономическом сравнении?",
                "Which criterion selects the optimal grid design in techno-economic comparisons?",
                ["Faqat eng arzon qurilish narxi (K)", "Keltirilgan yillik xarajatlar (Z = 0,12·K + C_am + C_isrof) minimumi", "Eng uzun liniya", "Eng katta transformator"],
                ["Только минимальная стоимость строительства K", "Минимум приведённых годовых затрат (Z = 0,12·K + C_ам + C_пот)", "Самая длинная линия", "Самый большой трансформатор"],
                ["Lowest initial capex K only", "Minimum annualized total cost (Z = 0.12·K + C_am + C_loss)", "Longest line", "Largest transformer"],
                1,
                "Qurilish narxi (K), amortizatsiya va yillik energiya isrofi qiymatini birga hisobga oluvchi eng kichik Z g‘olib bo‘ladi.",
                "Выигрывает вариант с минимальными приведёнными затратами Z, учитывающими и капвложения, и потери.",
                "The lowest annualized cost Z balances capital investment, maintenance, and annual energy loss cost.",
            ),
            _q(
                "e10_q2",
                "Raqamli nimstansiyalarda optik tolali aloqa va raqamli rele himoyasi qaysi xalqaro standartga asoslanadi?",
                "На каком международном стандарте основаны цифровые подстанции с оптоволоконной связью и цифровой РЗА?",
                "Which international standard underpins digital substations with fiber-optic communication and digital protection?",
                ["ISO 9001", "IEC 61850", "EN 1434", "GOST 12.0"],
                ["ISO 9001", "IEC 61850", "EN 1434", "ГОСТ 12.0"],
                ["ISO 9001", "IEC 61850", "EN 1434", "GOST 12.0"],
                1,
                "IEC 61850 — raqamli nimstansiyalar va Smart Grid aloqa protokollari bo‘yicha bosh xalqaro standart.",
                "IEC 61850 — базовый международный стандарт цифровых подстанций и Smart Grid.",
                "IEC 61850 is the global standard for digital substation automation and Smart Grid communications.",
            ),
            _q(
                "e10_q3",
                "ASKUE (aqlli hisoblagichlar) tizimi quyosh paneli o‘rnatgan xonadon uchun nima sababdan zarur?",
                "Зачем система АСКУЭ (умные счётчики) необходима домохозяйству с солнечной электростанцией?",
                "Why is an ASKUE (smart AMI meter) essential for a household with rooftop solar PV?",
                ["Faqat Wi-Fi tarqatish uchun", "Tarmoqdan olingan va tarmoqqa sotilgan elektrni ikki tomonlama aniq hisoblash uchun", "Kuchlanishni 110 kV ga ko‘tarish uchun", "Akkumulyator vazifasini bajaradi"],
                ["Только для раздачи Wi-Fi", "Для двустороннего учёта потреблённой и отданной в сеть электроэнергии", "Для повышения до 110 кВ", "Заменяет аккумулятор"],
                ["For Wi-Fi only", "For bidirectional metering of grid consumption and exported solar electricity", "To boost voltage to 110 kV", "Acts as a battery"],
                1,
                "ASKUE ikki tomonlama hisoblagich orqali «Quyoshli xonadon» subsidiyasi va tijorat hisobini avtomatik yuritadi.",
                "АСКУЭ обеспечивает двусторонний коммерческий учёт для выплаты субсидий за экспорт в сеть.",
                "Bidirectional ASKUE meters track both imported power and exported solar surplus automatically.",
            ),
            _q(
                "e10_q4",
                "Yiliga 200 mln kVt·soat uzatuvchi tuman tarmog‘ida isroflarni 12% dan 10% ga tushirish yiliga qancha elektr tejaydi?",
                "Сколько электроэнергии в год сэкономит снижение потерь с 12% до 10% в сети с передачей 200 млн кВт·ч/год?",
                "How much electricity is saved annually by reducing losses from 12% to 10% on a 200M kWh/yr district grid?",
                ["1,0 mln kVt·soat", "2,0 mln kVt·soat", "4,0 mln kVt·soat", "20,0 mln kVt·soat"],
                ["1,0 млн кВт·ч", "2,0 млн кВт·ч", "4,0 млн кВт·ч", "20,0 млн кВт·ч"],
                ["1.0M kWh", "2.0M kWh", "4.0M kWh", "20.0M kWh"],
                2,
                "200 mln × 0,02 = 4,0 mln kVt·soat/yil (1 100 so‘mdan 4,4 mlrd so‘m/yil tejam!).",
                "200 млн × 0,02 = 4,0 млн кВт·ч/год (экономия 4,4 млрд сум/год).",
                "200M × 0.02 = 4.0M kWh/yr (saving 4.4 billion UZS/yr at 1,100 UZS/kWh).",
            ),
            _q(
                "e10_q5",
                "SCADA / EMS tizimining elektr energetikasidagi asosiy vazifasi nima?",
                "Какова основная функция систем SCADA / EMS в электроэнергетике?",
                "What is the primary role of SCADA / EMS in electrical power systems?",
                ["Faqat kabel ishlab chiqarish", "Dispetcher markazidan nimstansiyalar kuchlanishi, quvvati va o‘chirgichlarini real vaqtda nazorat va boshqarish", "Faqat soliq hisoblash", "Transformator moyini almashtirish"],
                ["Только производство кабелей", "Контроль в реальном времени и дистанционное управление подстанциями из диспетчерского центра", "Только расчёт налогов", "Замена масла"],
                ["Cable manufacturing", "Real-time monitoring and remote control of substations, voltages, power flows, and breakers from dispatch", "Tax filing only", "Transformer oil change"],
                1,
                "SCADA/EMS dispetcherga butun tarmoq holatini jonli ko‘rish va o‘chirgichlarni masofadan boshqarish imkonini beradi.",
                "SCADA/EMS обеспечивает диспетчеру телеизмерения и дистанционное управление коммутационной аппаратурой.",
                "SCADA/EMS provides real-time telemetry and remote switching control across all substations.",
            ),
        ],
    },
]


# ──────────────────────────────────────────────────────────────────────────────
# 15-QUESTION COMPREHENSIVE FINAL EXAM (covering all 10 lessons)
# ──────────────────────────────────────────────────────────────────────────────
ELECTRICAL_FINAL_EXAM: list[dict[str, Any]] = [
    _q(
        "ef_01",
        "10 MVt quvvatni 35 kV o‘rniga 110 kV da uzatishda liniya isrofi taxminan necha baravar kamayadi?",
        "Во сколько раз примерно снижаются потери в линии при передаче 10 МВт на 110 кВ вместо 35 кВ?",
        "By roughly what factor do line losses drop when transmitting 10 MW at 110 kV instead of 35 kV?",
        ["3,14 baravar", "9,88 baravar (~10 baravar)", "20 baravar", "50 baravar"],
        ["В 3,14 раза", "В 9,88 раза (~10 раз)", "В 20 раз", "В 50 раз"],
        ["3.14×", "9.88× (~10×)", "20×", "50×"],
        1,
        "(110 / 35)² = 9,88 baravar kam isrof.",
        "(110 / 35)² = 9,88 — почти в 10 раз меньше потерь.",
        "(110 / 35)² = 9.88× lower losses.",
        lesson_order=1,
    ),
    _q(
        "ef_02",
        "PUE bo‘yicha 9 qavatli liftli turar joy binosi qaysi elektr ta’minoti ishonchlilik toifasiga kiradi?",
        "К какой категории надёжности электроснабжения по ПУЭ относится 9-этажный жилой дом с лифтами?",
        "Which PUE reliability category applies to a 9-story residential building with elevators?",
        ["I toifa", "II toifa (2 ta mustaqil manba; yong‘in nasosi I toifa)", "III toifa (1 manba)", "Toifalanmaydi"],
        ["I категория", "II категория (2 независимых источника; пожарный насос — I категория)", "III категория", "Не категорируется"],
        ["Category I", "Category II (2 independent sources; fire pump is Cat I)", "Category III", "Uncategorized"],
        1,
        "Ko‘p qavatli liftli uylar II toifa (2 transformatorli TP), yong‘in nasoslari esa I toifa hisoblanadi.",
        "Многоэтажные дома с лифтами — II категория (пожарные насосы — I категория).",
        "Multi-story buildings with elevators are Category II (fire pumps are Category I).",
        lesson_order=1,
    ),
    _q(
        "ef_03",
        "Faza kuchlanishi 230 V bo‘lgan «yulduz» (Y) tarmoqda ikki faza orasidagi liniya kuchlanishi taxminan necha Volt bo‘ladi?",
        "Чему равно линейное напряжение между фазами в сети «звезда» (Y) с фазным напряжением 230 В?",
        "In a Wye (Y) network with 230 V phase voltage, what is the line-to-line voltage?",
        ["230 V", "325 V", "400 V (√3 × 230)", "460 V"],
        ["230 В", "325 В", "400 В (√3 × 230)", "460 В"],
        ["230 V", "325 V", "400 V (√3 × 230)", "460 V"],
        2,
        "U_lin = √3 · 230 ≈ 398,4 V ≈ 400 V.",
        "U_лин = √3 · 230 ≈ 400 В.",
        "U_line = √3 × 230 ≈ 400 V.",
        lesson_order=2,
    ),
    _q(
        "ef_04",
        "400 kVt zavodda cos φ ni 0,75 dan 0,95 ga ko‘tarish natijasida transformatorning to‘la yuklamasi S qanchaga kamayadi?",
        "На сколько кВА разгрузится трансформатор завода 400 кВт при повышении cos φ с 0,75 до 0,95?",
        "By how many kVA is a 400 kW plant's transformer relieved when cos φ rises from 0.75 to 0.95?",
        ["40 kVA", "112 kVA (533,3 → 421,1 kVA)", "221 kVA", "O‘zgarmaydi"],
        ["40 кВА", "112 кВА (533,3 → 421,1 кВА)", "221 кВА", "Не изменится"],
        ["40 kVA", "112 kVA (533.3 → 421.1 kVA)", "221 kVA", "Unchanged"],
        1,
        "S_1 = 400/0,75 = 533,3 kVA; S_2 = 400/0,95 = 421,1 kVA; farq = 112,2 kVA.",
        "S_1 = 533,3 кВА; S_2 = 421,1 кВА; разгрузка на 112 кВА.",
        "S_1 = 533.3 kVA; S_2 = 421.1 kVA → 112 kVA capacity freed.",
        lesson_order=3,
    ),
    _q(
        "ef_05",
        "Sutkalik yuklama grafigida P_o‘rt = 19,2 MVt bo‘lsa, bir sutkada uzatiladigan elektr energiyasi W_sut qancha?",
        "Если среднесуточная нагрузка P_ср = 19,2 МВт, сколько электроэнергии передаётся за сутки?",
        "If average daily load is P_avg = 19.2 MW, how much electrical energy is delivered in 24 hours?",
        ["240,0 MVt·soat", "460,8 MVt·soat", "660,0 MVt·soat", "876,0 MVt·soat"],
        ["240,0 МВт·ч", "460,8 МВт·ч", "660,0 МВт·ч", "876,0 МВт·ч"],
        ["240.0 MWh", "460.8 MWh", "660.0 MWh", "876.0 MWh"],
        1,
        "W_sut = 19,2 MVt × 24 soat = 460,8 MVt·soat/sutka.",
        "W_сут = 19,2 × 24 = 460,8 МВт·ч/сутки.",
        "W_day = 19.2 MW × 24 h = 460.8 MWh/day.",
        lesson_order=4,
    ),
    _q(
        "ef_06",
        "110/10 kV nimstansiya (2 × TDN-16000/110) S_max = 21,5 MVA yuklamada normal va avariya rejimlarida qanday yuklanish koeffitsiyentiga ega?",
        "Каковы коэффициенты загрузки подстанции 2 × 16 МВА при S_max = 21,5 МВА в нормальном и аварийном режимах?",
        "For a 2 × 16 MVA substation at S_max = 21.5 MVA, what are the normal and emergency loading factors?",
        ["Normal 0,67 (67%), avariya 1,34 (≤ 1,40)", "Normal 1,34, avariya 0,67", "Normal 0,50, avariya 1,00", "Normal 0,95, avariya 1,90"],
        ["Норма 0,67 (67%), авария 1,34 (≤ 1,40)", "Норма 1,34, авария 0,67", "Норма 0,50, авария 1,00", "Норма 0,95, авария 1,90"],
        ["Normal 0.67 (67%), emergency 1.34 (≤ 1.40)", "Normal 1.34, emergency 0.67", "Normal 0.50, emergency 1.00", "Normal 0.95, emergency 1.90"],
        0,
        "k_norm = 21,5 / 32 = 0,67; k_av = 21,5 / 16 = 1,34 ≤ 1,40.",
        "k_норм = 21,5 / 32 = 0,67; k_ав = 21,5 / 16 = 1,34 ≤ 1,40.",
        "k_norm = 21.5 / 32 = 0.67; k_em = 21.5 / 16 = 1.34 ≤ 1.40.",
        lesson_order=5,
    ),
    _q(
        "ef_07",
        "110 kV ikki zanjirli liniyadan S_max = 38 MVA (j_iqt = 1,1 A/mm²) uzatishda qaysi standart AS sim markasi tanlanadi?",
        "Какая марка провода АС выбирается для двухцепной ВЛ 110 кВ при S_max = 38 МВА (j_эк = 1,1 А/мм²)?",
        "Which AS conductor is selected for a 110 kV double-circuit line carrying 38 MVA (j_ec = 1.1 A/mm²)?",
        ["2 × AS-50", "2 × AS-95/16", "2 × AS-240/32", "1 × AS-70/11"],
        ["2 × АС-50", "2 × АС-95/16", "2 × АС-240/32", "1 × АС-70/11"],
        ["2 × AS-50", "2 × AS-95/16", "2 × AS-240/32", "1 × AS-70/11"],
        1,
        "I_norm = 99,7 A → F_iqt = 90,6 mm² → 2 × AS-95/16 (avariya 199,4 A ≤ 330 A va 95 ≥ 70 mm²).",
        "I_норм = 99,7 А → F_эк = 90,6 мм² → 2 × АС-95/16.",
        "I_norm = 99.7 A → F_ec = 90.6 mm² → 2 × AS-95/16.",
        lesson_order=6,
    ),
    _q(
        "ef_08",
        "110/10 kV transformator kirishiga 110,5 kV kelmoqda (nominal 115 kV, RPN pog‘onasi 1,78% ≈ 2,05 kV). 10,5 kV ni ushlash uchun RPN qaysi pog‘onaga o‘tkaziladi?",
        "На вход трансформатора 110/10 кВ приходит 110,5 кВ (номинал 115 кВ, ступень РПН 2,05 кВ). Какая ступень РПН нужна?",
        "A 110/10 kV transformer receives 110.5 kV (nominal 115 kV, OLTC step 2.05 kV). Which tap step restores 10.5 kV?",
        ["+2 pog‘ona", "0 pog‘ona", "−2 pog‘ona", "−6 pog‘ona"],
        ["+2 ступень", "0 ступень", "−2 ступень", "−6 ступень"],
        ["Tap +2", "Tap 0", "Tap −2", "Tap −6"],
        2,
        "(110,5 − 115,0) / 2,05 = −2,2 → eng yaqin butun pog‘ona −2 (o‘ramlar kamaytirilib ikkilamchi kuchlanish 3,56% ko‘tariladi).",
        "(110,5 − 115,0) / 2,05 = −2,2 → ступень −2.",
        "(110.5 − 115.0) / 2.05 = −2.2 → nearest integer tap −2.",
        lesson_order=7,
    ),
    _q(
        "ef_09",
        "40 km 110 kV liniya (R = 9,76 Ω) orqali P = 25 MVt va Q = 15 MVAr uzatilganda pik aktiv quvvat isrofi ΔP_lin qancha?",
        "Чему равны пиковые потери активной мощности ΔP_лин в линии 110 кВ (R = 9,76 Ом) при P = 25 МВт и Q = 15 МВАр?",
        "What is the peak active power loss ΔP_line on a 110 kV line (R = 9.76 Ω) carrying 25 MW and 15 MVAr?",
        ["0,150 MVt", "0,686 MVt (686 kVt)", "2,340 MVt", "4,480 MVt"],
        ["0,150 МВт", "0,686 МВт (686 кВт)", "2,340 МВт", "4,480 МВт"],
        ["0.150 MW", "0.686 MW (686 kW)", "2.340 MW", "4.480 MW"],
        1,
        "ΔP_lin = (25² + 15²) / 110² × 9,76 = (850 / 12 100) × 9,76 = 0,686 MVt.",
        "ΔP_лин = (850 / 12 100) × 9,76 = 0,686 МВт.",
        "ΔP_line = (625 + 225) / 12,100 × 9.76 = 0.686 MW.",
        lesson_order=8,
    ),
    _q(
        "ef_10",
        "2 × 16 MVA (ΔP_0 = 19 kVt) transformatorlarning bir yillik (8 760 soat) salt yurish energiya isrofi qancha?",
        "Чему равны годовые (8 760 ч) потери энергии холостого хода двух трансформаторов по 16 МВА (ΔP_0 = 19 кВт)?",
        "What is the annual (8,760 h) no-load energy loss of two 16 MVA transformers (ΔP_0 = 19 kW each)?",
        ["166 440 kVt·soat", "332 880 kVt·soat", "594 500 kVt·soat", "876 000 kVt·soat"],
        ["166 440 кВт·ч", "332 880 кВт·ч", "594 500 кВт·ч", "876 000 кВт·ч"],
        ["166,440 kWh", "332,880 kWh", "594,500 kWh", "876,000 kWh"],
        1,
        "2 × 19 kVt × 8 760 soat = 332 880 kVt·soat/yil.",
        "2 × 19 × 8 760 = 332 880 кВт·ч/год.",
        "2 × 19 kW × 8,760 h = 332,880 kWh/yr.",
        lesson_order=8,
    ),
    _q(
        "ef_11",
        "Hammomdagi 2,2 kVt elektr suv isitkich (230 V) uchun qaysi himoya to‘plami to‘g‘ri tanlangan?",
        "Какой комплект защиты выбран правильно для водонагревателя 2,2 кВт (230 В) в ванной комнате?",
        "Which protection set is properly sized for a 2.2 kW (230 V) bathroom water heater?",
        ["C16 avtomat + 30 mA (yoki 10 mA) UZO + 3×2,5 mm² mis kabel (PE bilan)", "C40 avtomat, UZO siz", "Faqat 2 simli 1,0 mm² kabel", "100 A rubilnik"],
        ["Автомат C16 + УЗО 30 мА (или 10 мА) + кабель 3×2,5 мм² с PE", "Автомат C40 без УЗО", "2-жильный кабель 1,0 мм²", "Рубильник 100 А"],
        ["C16 MCB + 30 mA (or 10 mA) RCD + 3×2.5 mm² copper cable with PE", "C40 MCB without RCD", "2-core 1.0 mm² wire", "100 A knife switch"],
        0,
        "I = 2200/230 = 9,57 A → C16 avtomat, nam xonada majburiy 30/10 mA UZO va PE simli 3×2,5 mm² mis kabel.",
        "I = 9,57 А → C16 + УЗО 30/10 мА + медный кабель 3×2,5 мм² с жилой PE.",
        "I = 9.57 A → C16 MCB, mandatory 30/10 mA RCD for wet areas, and 3×2.5 mm² copper with PE.",
        lesson_order=9,
    ),
    _q(
        "ef_12",
        "Ta’mirlash ishlarida elektr xavfsizligining 5 oltin qoidasidan (PTB) 3-qadam nima?",
        "Каков 3-й шаг из 5 золотых правил электробезопасности (ПТБ) при ремонтных работах?",
        "What is Step 3 of the 5 golden electrical maintenance safety rules (PTB)?",
        ["Ko‘chma yerga ulagich qo‘yish", "Maxsus indikator bilan kuchlanish yo‘qligini tekshirish", "Tarmoqni yoqish", "Plakatni olib tashlash"],
        ["Установить переносное заземление", "Проверить отсутствие напряжения специальным указателем", "Включить сеть", "Снять плакат"],
        ["Apply portable grounding", "Verify absence of voltage using a rated voltage tester", "Re-energize grid", "Remove warning signs"],
        1,
        "PTB 5 qoidasi: (1) o‘chirish → (2) bloklash/plakat → (3) kuchlanish yo‘qligini tekshirish → (4) yerga ulash → (5) to‘sish.",
        "Порядок: 1) отключить → 2) заблокировать/плакат → 3) проверить отсутствие напряжения → 4) заземлить → 5) оградить.",
        "Sequence: (1) isolate → (2) lock/tag → (3) test for absence of voltage → (4) earth → (5) barrier.",
        lesson_order=9,
    ),
    _q(
        "ef_13",
        "1-variant (radial) Z_1 = 11,45 mlrd/yil, 2-variant (halqa, qurilishi 4 mlrd qimmatroq) Z_2 = 10,67 mlrd/yil. Qaysi variant tanlanadi?",
        "1-й вариант Z_1 = 11,45 млрд/год, 2-й вариант (дороже на 4 млрд) Z_2 = 10,67 млрд/год. Какой вариант выбрать?",
        "Option 1 (radial) has Z_1 = 11.45B/yr; Option 2 (ring, 4B higher capex) has Z_2 = 10.67B/yr. Which wins?",
        ["1-variant (qurilishi arzon)", "2-variant (halqa) — yiliga 0,78 mlrd so‘m arzon va ishonchliroq", "Ikkalasi teng", "Hech biri"],
        ["1-й вариант", "2-й вариант (кольцо) — дешевле на 0,78 млрд/год и надёжнее", "Оба равны", "Ни один"],
        ["Option 1", "Option 2 (ring) — saves 0.78B/yr and has higher reliability", "Equal", "Neither"],
        1,
        "Keltirilgan yillik xarajat Z minimumi bo‘yicha 2-variant yiliga 0,78 mlrd so‘m tejam beradi va g‘olib bo‘ladi.",
        "По минимуму приведённых затрат Z выигрывает 2-й вариант (экономия 0,78 млрд сум/год).",
        "By minimum annualized cost Z, Option 2 wins by 0.78B UZS/year with higher reliability.",
        lesson_order=10,
    ),
    _q(
        "ef_14",
        "Smart Grid (Aqlli tarmoq) ning an’anaviy elektr tarmog‘idan eng asosiy farqi nimada?",
        "В чём главное отличие умной сети (Smart Grid) от традиционной электрической сети?",
        "What is the fundamental difference between a Smart Grid and a traditional electrical grid?",
        ["Faqat yuqori kuchlanish ishlatadi", "Bir tomonlama uzatishdan ikki tomonlama energiya va axborot almashinuviga (prosumer, ASKUE, BESS, SCADA) o‘tish", "Transformatorlar bo‘lmaydi", "Faqat tunda ishlaydi"],
        ["Только высокое напряжение", "Переход от односторонней передачи к двустороннему обмену энергией и данными (prosumer, АСКУЭ, BESS, SCADA)", "Нет трансформаторов", "Работает только ночью"],
        ["High voltage only", "Shifts from one-way delivery to bidirectional energy and data flow (prosumers, AMI, BESS, SCADA)", "No transformers", "Night operation only"],
        1,
        "Smart Grid an’anaviy stansiyalarni quyosh FES, BESS, ASKUE va SCADA bilan yagona ikki tomonlama tizimga birlashtiradi.",
        "Smart Grid объединяет генерацию, СЭС, BESS, АСКУЭ и SCADA в единую двустороннюю цифровую сеть.",
        "Smart Grids integrate traditional plants, rooftop PV, BESS, AMI, and SCADA into a bidirectional digital system.",
        lesson_order=10,
    ),
    _q(
        "ef_15",
        "0,4 kV tarmoqlarda PUE bo‘yicha himoya yerga ulash (PE) qarshiligi R_PE qanchadan oshmasligi shart?",
        "Какое максимальное сопротивление защитного заземления (R_PE) допускается в сетях 0,4 кВ по ПУЭ?",
        "What is the maximum allowable protective earthing resistance (R_PE) in 0.4 kV grids per PUE?",
        ["R_PE ≤ 4 Ω", "R_PE ≤ 15 Ω", "R_PE ≤ 30 Ω", "R_PE ≤ 100 Ω"],
        ["R_PE ≤ 4 Ом", "R_PE ≤ 15 Ом", "R_PE ≤ 30 Ом", "R_PE ≤ 100 Ом"],
        ["R_PE ≤ 4 Ω", "R_PE ≤ 15 Ω", "R_PE ≤ 30 Ω", "R_PE ≤ 100 Ω"],
        0,
        "PUE bo‘yicha 0,4 kV tarmoqlarda yerga ulash konturi qarshiligi R_PE ≤ 4 Ω bo‘lishi majburiy.",
        "По ПУЭ сопротивление контура заземления в сетях 0,4 кВ должно быть R_PE ≤ 4 Ом.",
        "PUE mandates R_PE ≤ 4 Ω for 0.4 kV protective grounding.",
        lesson_order=9,
    ),
]
