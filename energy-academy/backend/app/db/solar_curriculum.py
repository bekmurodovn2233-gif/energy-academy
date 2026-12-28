"""Module 2 — Quyosh energetikasi (Solar Energy Engineering) authoritative 10-lesson curriculum.

Directly grounded in the user-uploaded handbook:
`Quyosh_Energetikasi_10_Dars_Qollanma.pdf` (33 pages, 10 lessons + Appendix).
Sources: PhD Z. T. Kenjayev (ToshDTU REM / «Eltech-malaka», 2026), Delft TU (2014),
I. Moukhtar et al. (Springer, 2021), A. I. Anarbayev (2015), PVsyst 8, PQ-57, O‘RQ-1014,
VMQ-243/247/555/610, ShNQ 2.04.15-23, O‘z DSt/IEC 62446-1:2021, IEC 60364-7-712, PUE.

Structure:
- 10 structured lessons (trilingual UZ/RU/EN titles & summaries, rich Markdown content).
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


SOLAR_LESSONS: list[dict[str, Any]] = [
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 1
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 1,
        "title_i18n": {
            "uz": "1-dars. Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati",
            "ru": "Урок 1. Что такое солнечная энергетика? Солнечная радиация и потенциал Узбекистана",
            "en": "Lesson 1. What is Solar Energy? Solar Radiation and Uzbekistan's Potential",
        },
        "content_i18n": {
            "uz": """## 1.1. Quyosh energetikasining asosiy yo‘nalishlari
Quyosh — Yer yuzidagi eng ulkan qayta tiklanuvchi energiya manbaidir. Delft Texnologiya Universiteti (2014) va I. Moukhtar (Springer, 2021) darsliklarida ko‘rsatilganidek, quyosh nuridan foydalanish ikki yirik yo‘nalishga bo‘linadi:
- **Fotoelektrik energetika (PV / FES — eng ommabop)**: Yarimo‘tkazgichli quyosh panellari yorug‘lik energiyasini harakatlanuvchi qismlarsiz, shovqinsiz va yoqilg‘isiz to‘g‘ridan-to‘g‘ri elektr energiyasiga aylantiradi (xonadon tomida 3–15 kW, sanoat stansiyalarida 5–500 MW).
- **Quyosh issiqlik energetikasi (Kollektorlar va CSP)**: Quyosh nuri suvni isitish yoki ko‘zgular yordamida bir nuqtaga jamlab bug‘ hosil qilish va bug‘ turbinasini aylantirish uchun ishlatiladi.

## 1.2. Quyosh nurlanishi va uning tarkibiy qismlari
Yer atmosferasi chegarasiga yetib keladigan quyosh nurlanishi o‘rtacha **1361 W/m²** (*quyosh doimiysi*) ni tashkil etadi. Ochiq kunda Yer yuzasiga maksimal **~1000 W/m²** quvvat yetib keladi. Aynan shu qiymat (**1000 W/m², havo massasi AM 1,5, harorat 25 °C**) butun dunyoda quyosh panellarini sinashning standart sharoiti (**STC**) qilib olingan.

Muhandislik hisoblarida va *PVsyst* dasturida ikkita tushuncha ajratiladi:
- **Nurlanish quvvati (Irradiance, W/m²)** — ayni lahzadagi quvvat zichligi.
- **Insolyatsiya / nurlanish energiyasi (Irradiation, kVt·soat/m²)** — ma’lum vaqt (kun yoki yil) davomida to‘plangan jami energiya.

| Belgi | To‘liq nomi | Oddiy tushuntirish va qo‘llanilishi |
|---|---|---|
| **GHI** | Global Horizontal Irradiation | Gorizontal (tekis yer) yuzaga tushadigan umumiy quyosh energiyasi (to‘g‘ri + sochilgan). Hududning umumiy iqlim pasporti. |
| **DNI** | Direct Normal Irradiation | Quyosh diskidan to‘g‘ri keladigan tik nur. Trekkerli FES va CSP stansiyalari uchun asosiy ko‘rsatkich. |
| **DHI** | Diffuse Horizontal Irradiation | Osmon va bulutlardan sochilib keladigan yorug‘lik. Bulutli kunlarda panel faqat DHI hisobiga ishlaydi. |
| **POA ($H_{\\text{POA}}$)** | Plane of Array Irradiation | Qiya o‘rnatilgan panel tekisligiga tushadigan real jami nurlanish (to‘g‘ri + sochilgan + yerdan qaytgan *albedo*). FES hisobida aynan POA ishlatiladi! |

## 1.3. O‘zbekistonning quyosh salohiyati va «Pik quyosh soatlari» (PSH)
O‘zbekiston yiliga **300 dan ortiq quyoshli kunga** ega. Z. T. Kenjayev (ToshDTU REM, 2026) va Global Solar Atlas ma’lumotlariga ko‘ra, 1 kWp o‘rnatilgan FES yiliga o‘rtacha **1 360 – 1 666 kVt·soat** elektr beradi:
- Farg‘ona vodiysi: ~1 465 kVt·soat/kWp·yil
- **Toshkent (33° qiyalik, 180° janub)**: **1 542 kVt·soat/kWp·yil**
- Samarqand: ~1 585 kVt·soat/kWp·yil
- Buxoro: ~1 615 kVt·soat/kWp·yil
- Navoiy: ~1 630 kVt·soat/kWp·yil
- Qashqadaryo / Surxondaryo: ~1 660 kVt·soat/kWp·yil

**Pik quyosh soatlari (PSH — Peak Sun Hours)**: $\\text{PSH (soat/kun)} = H_{\\text{POA}} \\text{ (kVt}\\cdot\\text{soat/m}^2\\cdot\\text{kun)}$.

$$E_{\\text{kun}} = P_{\\text{nom}} \\cdot \\text{PSH} \\cdot \\text{PR}, \\qquad E_{\\text{yil}} = P_{\\text{nom}} \\cdot Y_{\\text{sol}}$$
bu yerda $\\text{PR}$ — tizim unumdorlik koeffitsiyenti (O‘zbekiston issiq iqlimida odatda **0,78–0,82**).

### Amaliy masala
Toshkentdagi $P_{\\text{nom}} = 10\\text{ kWp}$ xonadon FES uchun yillik generatsiya: $E_{\\text{yil}} = 10 \\cdot 1542 = \\mathbf{15\\,420\\text{ kVt}\\cdot\\text{soat/yil}}$. Yozgi kunda $\\text{PSH} = 6{,}8\\text{ soat}$ va $\\text{PR} = 0{,}78$ bo‘lsa: $E_{\\text{kun}} = 10 \\cdot 6{,}8 \\cdot 0{,}78 = \\mathbf{53{,}0\\text{ kVt}\\cdot\\text{soat/kun}}$.
""",
            "ru": """## 1.1. Основные направления солнечной энергетики
Фотоэлектрическая энергетика (ФЭС/PV) напрямую преобразует свет в электричество без движущихся частей, а гелиотермальная (коллекторы и CSP) использует тепло. Солнечная постоянная на границе атмосферы — **1361 Вт/м²**, стандарт STC — **1000 Вт/м², AM 1.5, 25 °C**.

## 1.2. Виды радиации и потенциал Узбекистана
- **GHI** — суммарная горизонтальная, **DNI** — прямая нормальная, **DHI** — рассеянная, **POA ($H_{\\text{POA}}$)** — реальная суммарная радиация в плоскости наклонной панели.
- В Узбекистане >300 солнечных дней в году; удельная выработка 1 кВтp ФЭС составляет **1 360–1 666 кВт·ч/год** (Ташкент при 33°/180° — **1 542 кВт·ч/кВтp·год**).
- Формулы: $E_{\\text{сут}} = P_{\\text{ном}} \\cdot \\text{PSH} \\cdot \\text{PR}$, $E_{\\text{год}} = P_{\\text{ном}} \\cdot Y_{\\text{уд}}$ ($\\text{PR} = 0{,}78\\text{–}0{,}82$).""",
            "en": """## 1.1. Solar Energy Basics and Radiation Components
Solar PV directly converts photons into DC electricity; solar thermal (collectors & CSP) captures heat. The solar constant outside Earth's atmosphere is **1361 W/m²**, while Standard Test Conditions (**STC**) are **1000 W/m², AM 1.5, 25 °C**.
- **GHI** (horizontal total), **DNI** (direct normal), **DHI** (diffuse), and **POA ($H_{\\text{POA}}$)** (Plane of Array — used in real PV design).
- Uzbekistan enjoys **300+ sunny days/year**, yielding **1,360–1,666 kWh/kWp·yr** (**Tashkent 33°/180°: 1,542 kWh/kWp·yr**).
- Generation formulas: $E_{\\text{day}} = P_{\\text{nom}} \\cdot \\text{PSH} \\cdot \\text{PR}$ ($\\text{PR} \\approx 0.78\\text{–}0.82$), $E_{\\text{yr}} = P_{\\text{nom}} \\cdot Y_{\\text{spec}}$.""",
        },
        "quiz_data": [
            _q(
                "s1_q1",
                "Quyosh panellarini sinashning standart sharoiti (STC) qaysi parametrlardan iborat?",
                "Какие параметры определяют стандартные условия испытаний (STC) солнечных панелей?",
                "Which parameters define Standard Test Conditions (STC) for solar panels?",
                ["800 W/m², AM 1,0, 20 °C", "1000 W/m², AM 1,5, 25 °C", "1361 W/m², AM 1,5, 25 °C", "1000 W/m², AM 2,0, 45 °C"],
                ["800 Вт/м², AM 1.0, 20 °C", "1000 Вт/м², AM 1.5, 25 °C", "1361 Вт/м², AM 1.5, 25 °C", "1000 Вт/м², AM 2.0, 45 °C"],
                ["800 W/m², AM 1.0, 20 °C", "1000 W/m², AM 1.5, 25 °C", "1361 W/m², AM 1.5, 25 °C", "1000 W/m², AM 2.0, 45 °C"],
                1,
                "STC — 1000 W/m² nurlanish, AM 1,5 havo massasi va 25 °C element harorati.",
                "STC соответствует 1000 Вт/м², AM 1.5 и температуре элемента 25 °C.",
                "STC is defined as 1000 W/m² irradiance, AM 1.5 spectrum, and 25 °C cell temperature.",
            ),
            _q(
                "s1_q2",
                "Qiya o‘rnatilgan quyosh paneli tekisligiga tushadigan real jami nurlanish qaysi belgi bilan ifodalanadi?",
                "Каким обозначением выражается реальная суммарная радиация на наклонную плоскость панели?",
                "Which metric represents total real solar irradiation incident on the tilted panel plane?",
                ["GHI", "DNI", "DHI", "POA (H_POA)"],
                ["GHI", "DNI", "DHI", "POA (H_POA)"],
                ["GHI", "DNI", "DHI", "POA (H_POA)"],
                3,
                "POA (Plane of Array) to‘g‘ri, sochilgan va yerdan qaytgan (albedo) nurlanish yig‘indisidir.",
                "POA (Plane of Array) учитывает прямую, рассеянную и отражённую (альбедо) радиацию.",
                "POA (Plane of Array) combines direct, diffuse, and ground-reflected (albedo) irradiation on the tilted surface.",
            ),
            _q(
                "s1_q3",
                "Toshkent shahrida optimal 33° qiyalik va 180° janubiy yo‘nalishda 1 kWp FES yiliga o‘rtacha qancha elektr beradi?",
                "Сколько электроэнергии в год в среднем вырабатывает 1 кВтp ФЭС в Ташкенте (33°, юг 180°)?",
                "What is the average annual specific yield of 1 kWp PV in Tashkent (33° tilt, 180° south)?",
                ["950 kVt·soat", "1 200 kVt·soat", "1 542 kVt·soat", "2 300 kVt·soat"],
                ["950 кВт·ч", "1 200 кВт·ч", "1 542 кВт·ч", "2 300 кВт·ч"],
                ["950 kWh", "1,200 kWh", "1,542 kWh", "2,300 kWh"],
                2,
                "Toshkentda 33°/180° optimal holatda 1 kWp FES yiliga ~1 542 kVt·soat ishlab chiqaradi.",
                "В Ташкенте при оптимальном угле 33° на юг удельная выработка составляет ~1 542 кВт·ч/кВтp·год.",
                "In Tashkent at optimal 33° south tilt, specific yield is ~1,542 kWh/kWp·yr.",
            ),
            _q(
                "s1_q4",
                "10 kWp stansiya yozgi kunda PSH = 6,8 soat va PR = 0,78 bo‘lsa, taxminan qancha elektr ishlab chiqaradi?",
                "Сколько электроэнергии выработает ФЭС 10 кВтp за летний день при PSH = 6,8 ч и PR = 0,78?",
                "How much energy does a 10 kWp PV system produce on a summer day with PSH = 6.8 h and PR = 0.78?",
                ["68,0 kVt·soat", "53,0 kVt·soat", "41,2 kVt·soat", "78,0 kVt·soat"],
                ["68,0 кВт·ч", "53,0 кВт·ч", "41,2 кВт·ч", "78,0 кВт·ч"],
                ["68.0 kWh", "53.0 kWh", "41.2 kWh", "78.0 kWh"],
                1,
                "E_kun = P_nom · PSH · PR = 10 · 6,8 · 0,78 = 53,0 kVt·soat.",
                "E_сут = 10 · 6,8 · 0,78 = 53,0 кВт·ч.",
                "E_day = 10 × 6.8 × 0.78 = 53.0 kWh.",
            ),
            _q(
                "s1_q5",
                "Nurlanish quvvati (Irradiance) va insolyatsiya (Irradiation) o‘lchov birliklari qaysi qatorda to‘g‘ri berilgan?",
                "В какой строке правильно указаны единицы измерения мощности излучения (Irradiance) и инсоляции (Irradiation)?",
                "Which row correctly pairs the units of Irradiance and Irradiation?",
                ["kVt·soat/m² va W/m²", "W/m² va kVt·soat/m²", "V/m² va A/m²", "J/kg va W/m"],
                ["кВт·ч/м² и Вт/м²", "Вт/м² и кВт·ч/м²", "В/м² и А/м²", "Дж/кг и Вт/м"],
                ["kWh/m² and W/m²", "W/m² and kWh/m²", "V/m² and A/m²", "J/kg and W/m"],
                1,
                "Nurlanish quvvati (oniy) W/m², insolyatsiya (vaqt bo‘yicha energiya) esa kVt·soat/m² bilan o‘lchanadi.",
                "Irradiance измеряется в Вт/м², а Irradiation (накопленная энергия) — в кВт·ч/м².",
                "Instantaneous irradiance is measured in W/m², while accumulated irradiation is in kWh/m².",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 2
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 2,
        "title_i18n": {
            "uz": "2-dars. Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika",
            "ru": "Урок 2. Работа солнечного элемента: фотоэффект, p-n переход и ВАХ (I–V)",
            "en": "Lesson 2. Solar Cell Physics: Photoelectric Effect, p-n Junction, and I–V Curve",
        },
        "content_i18n": {
            "uz": """## 2.1. Quyosh nuri qanday qilib elektr tokiga aylanadi?
Zamonaviy quyosh panellarining 95 foizdan ortig‘i **kremniy (Si)** yarimo‘tkazgichidan tayyorlanadi. Bitta quyosh elementi ikki yupqa qatlam — **p–n o‘tish**dan iborat: yuqori qatlam ortiqcha elektronli (*n-tur*, fosfor qo‘shilgan), pastki qatlam esa kovakli (*p-tur*, bor qo‘shilgan).
Quyosh fotonlari kremniyga urilganda elektronlarni atomdan uzib chiqaradi (**ichki fotoeffekt**). Ichki elektr maydon zaryadlarni ajratib, tashqi zanjirda **doimiy elektr toki (DC)** hosil qiladi. Bitta kremniy elementi atigi **0,55–0,68 V** kuchlanish beradi, shuning uchun 60, 72 yoki 144 ta element ketma-ket ulanib 40–50 V li quyosh panelini tashkil etadi.

## 2.2. I–V va P–V xarakteristika: 4 ta asosiy nuqta
- **Salt yurish kuchlanishi ($V_{oc}$, V)**: Ochiq zanjir ($I = 0$) holatidagi eng katta kuchlanish — invertor maksimal DC kirish kuchlanishini tekshirishda ishlatiladi.
- **Qisqa tutashuv toki ($I_{sc}$, A)**: Plyus va minus bevosita tutashtirilgandagi ($V = 0$) eng katta tok — saqlagich va kabellarni tanlashda ishlatiladi.
- **Maksimal quvvat nuqtasi (MPP — $V_{mp}, I_{mp}$)**: Eng yuqori quvvat ($P_{\\max} = V_{mp} \\cdot I_{mp}$) nuqtasi; invertorning MPPT kontrolleri panelni doim shu nuqtada ushlaydi.
- **To‘ldirish koeffitsiyenti ($\\text{FF}$) va FIK ($\\eta$)**: Sifatli kremniy panellarda $\\text{FF} = 0{,}76\\text{–}0{,}83$, $\\eta = 21\\text{–}23{,}5\\%$.

$$\\text{FF} = \\frac{V_{mp} \\cdot I_{mp}}{V_{oc} \\cdot I_{sc}}, \\qquad \\eta = \\frac{P_{\\max}}{S \\cdot E} \\cdot 100\\%, \\qquad V_{oc}(T) = V_{oc} \\left[1 + \\frac{(T - 25)\\beta_T}{100}\\right]$$

## 2.3. Nega yozda issiq havoda quyosh paneli quvvati pasayadi?
Quyosh paneliga issiqlik emas, **yorug‘lik** kerak! Harorat 25 °C dan har $+1\\,^\\circ\\text{C}$ ga oshganda kuchlanish $V_{oc}$ taxminan **0,26–0,30%**, quvvat $P_{\\max}$ esa **0,30–0,36%** ga pasayadi. O‘zbekiston yozida ($+42\\,^\\circ\\text{C}$ havo) panel **65–70 °C** gacha qiziydi va quvvati pasportdagidan **12–16%** kamayadi. Aksincha, qishki sovuqda ($-15\\,^\\circ\\text{C}$) $V_{oc}$ keskin ko‘tariladi: masalan, $49{,}83\\text{ V}$ panel ($\\beta_T = -0{,}28\\%/^\\circ\\text{C}$) $-15\\,^\\circ\\text{C}$ da **$55{,}41\\text{ V}$** (+11,2%) ga chiqadi — buni hisobga olmaslik qishda invertorni kuydirib yuborishi mumkin!
""",
            "ru": """## 2.1. Физика p–n перехода и ВАХ (I–V)
Более 95% панелей изготавливаются из кремния (Si). Один элемент даёт **0,55–0,68 В** постоянного тока (DC). Основные параметры: $V_{oc}$ (холостой ход), $I_{sc}$ (КЗ), точка максимальной мощности MPP ($V_{mp}, I_{mp}$), коэффициент заполнения $\\text{FF} = (V_{mp} I_{mp})/(V_{oc} I_{sc}) \\approx 0{,}76\\text{–}0{,}83$ и КПД $\\eta = P_{\\max}/(S\\cdot E)\\cdot 100\\% \\approx 21\\text{–}23{,}5\\%$.

## 2.2. Влияние температуры
С ростом температуры напряжение и мощность падают ($\\beta_T \\approx -0{,}28\\%/^\\circ\\text{C}$): летом в Узбекистане при нагреве панели до 65–70 °C мощность снижается на 12–16%, а зимой при $-15\\,^\\circ\\text{C}$ напряжение $V_{oc}$ резко возрастает (+11,2%), что критично для защиты инвертора.""",
            "en": """## 2.1. p-n Junction Physics and I–V Curve
Over 95% of PV modules use silicon (Si). One cell produces **0.55–0.68 V DC** via the internal photoelectric effect. Key curve points: open-circuit voltage $V_{oc}$, short-circuit current $I_{sc}$, maximum power point MPP ($V_{mp}, I_{mp}$), fill factor $\\text{FF} = (V_{mp} I_{mp})/(V_{oc} I_{sc}) \\approx 0.76\\text{–}0.83$, and efficiency $\\eta = 21\\text{–}23.5\\%$.

## 2.2. Temperature Impact
Panels need light, not heat. Above 25 °C, $V_{oc}$ drops ~0.26–0.30%/°C and $P_{\\max}$ drops ~0.30–0.36%/°C (losing 12–16% in Uzbek summer heat at 65–70 °C). Conversely, at $-15\\,^\\circ\\text{C}$ winter mornings, $V_{oc}$ rises sharply (+11.2%), which must be accounted for in string sizing.""",
        },
        "quiz_data": [
            _q(
                "s2_q1",
                "Bitta kremniy (Si) quyosh elementi taxminan qancha kuchlanish hosil qiladi?",
                "Какое напряжение примерно создаёт один кремниевый (Si) солнечный элемент?",
                "Approximately what voltage does a single silicon (Si) solar cell generate?",
                ["0,55–0,68 V", "3,2–3,7 V", "12,0 V", "40–50 V"],
                ["0,55–0,68 В", "3,2–3,7 В", "12,0 В", "40–50 В"],
                ["0.55–0.68 V", "3.2–3.7 V", "12.0 V", "40–50 V"],
                0,
                "Bitta kremniy elementi 0,55–0,68 V beradi; 60–144 ta element ketma-ket ulanib panel (40–50 V) hosil qiladi.",
                "Один кремниевый элемент даёт 0,55–0,68 В; 60–144 элемента соединяются последовательно в панель.",
                "A single silicon cell generates ~0.55–0.68 V; 60–144 cells in series form a 40–50 V module.",
            ),
            _q(
                "s2_q2",
                "Yozda panel harorati 25 °C dan 65 °C ga ko‘tarilganda uning quvvati va kuchlanishi qanday o‘zgaradi?",
                "Как изменяются мощность и напряжение панели при нагреве с 25 °C до 65 °C летом?",
                "How do panel voltage and power change when cell temperature rises from 25 °C to 65 °C?",
                ["Ikkalasi ham ortadi", "Kuchlanish ortadi, quvvat kamayadi", "Kuchlanish ham, quvvat ham pasayadi", "O‘zgarmaydi"],
                ["Оба возрастают", "Напряжение растёт, мощность падает", "Снижаются и напряжение, и мощность", "Не изменяются"],
                ["Both increase", "Voltage rises, power drops", "Both voltage and power decrease", "Remain unchanged"],
                2,
                "Harorat koeffitsiyenti manfiy bo‘lgani uchun issiqda Voc ham, Pmax ham 12–16% gacha pasayadi.",
                "Из-за отрицательного температурного коэффициента при нагреве снижаются и Voc, и Pmax (на 12–16%).",
                "Because temperature coefficients are negative, both Voc and Pmax drop (by ~12–16% in summer).",
            ),
            _q(
                "s2_q3",
                "550 Wp panelda Voc = 49,83 V (25 °C) va β_T = −0,28 %/°C. Qishda −15 °C da Voc nechaga yetadi?",
                "Для панели 550 Втp (Voc = 49,83 В при 25 °C, β_T = −0,28 %/°C) чему равно Voc при −15 °C?",
                "For a 550 Wp panel (Voc = 49.83 V at 25 °C, β_T = −0.28 %/°C), what is Voc at −15 °C?",
                ["44,25 V", "49,83 V", "55,41 V", "61,20 V"],
                ["44,25 В", "49,83 В", "55,41 В", "61,20 В"],
                ["44.25 V", "49.83 V", "55.41 V", "61.20 V"],
                2,
                "ΔT = −40 °C; Voc(−15) = 49,83 · [1 + (−40 · −0,28)/100] = 49,83 · 1,112 = 55,41 V.",
                "ΔT = −40 °C; Voc(−15) = 49,83 · 1,112 = 55,41 В.",
                "ΔT = −40 °C; Voc(−15) = 49.83 × (1 + 0.112) = 55.41 V.",
            ),
            _q(
                "s2_q4",
                "To‘ldirish koeffitsiyenti (FF) qaysi formula bilan hisoblanadi?",
                "По какой формуле рассчитывается коэффициент заполнения (FF)?",
                "Which formula calculates the Fill Factor (FF) of a PV module?",
                ["FF = (Voc · Isc) / (Vmp · Imp)", "FF = (Vmp · Imp) / (Voc · Isc)", "FF = Pmax / (S · E)", "FF = Vmp / Voc"],
                ["FF = (Voc · Isc) / (Vmp · Imp)", "FF = (Vmp · Imp) / (Voc · Isc)", "FF = Pmax / (S · E)", "FF = Vmp / Voc"],
                ["FF = (Voc · Isc) / (Vmp · Imp)", "FF = (Vmp · Imp) / (Voc · Isc)", "FF = Pmax / (S · E)", "FF = Vmp / Voc"],
                1,
                "FF = (Vmp · Imp) / (Voc · Isc); sifatli kremniy panellarda 0,76–0,83 atrofida bo‘ladi.",
                "FF = (Vmp · Imp) / (Voc · Isc); у качественных панелей составляет 0,76–0,83.",
                "FF = (Vmp × Imp) / (Voc × Isc), typically 0.76–0.83 for high-quality silicon modules.",
            ),
            _q(
                "s2_q5",
                "Invertor ichidagi MPPT kontrollerining asosiy vazifasi nima?",
                "Какова основная задача MPPT-контроллера внутри инвертора?",
                "What is the primary role of the MPPT controller inside a solar inverter?",
                ["Panelni qizishdan sovutish", "Panelni doim maksimal quvvat nuqtasida (Vmp, Imp) ushlab turish", "Chastotani 60 Hz ga oshirish", "Faqat akkumulyatorni o‘chirish"],
                ["Охлаждать панели", "Удерживать панель в точке максимальной мощности (Vmp, Imp)", "Повышать частоту до 60 Гц", "Только отключать аккумулятор"],
                ["Cool the solar panels", "Continuously track and hold the maximum power point (Vmp, Imp)", "Raise frequency to 60 Hz", "Only disconnect batteries"],
                1,
                "MPPT (Maximum Power Point Tracking) har soniyada Pmax = Vmp · Imp oltin nuqtasini ushlab turadi.",
                "MPPT каждую секунду отслеживает точку максимальной мощности Pmax = Vmp · Imp.",
                "MPPT continuously tracks the optimal operating point where Pmax = Vmp × Imp.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 3
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 3,
        "title_i18n": {
            "uz": "3-dars. Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish",
            "ru": "Урок 3. Типы солнечных панелей и чтение технического паспорта (datasheet)",
            "en": "Lesson 3. Solar Panel Technologies and Reading Module Datasheets",
        },
        "content_i18n": {
            "uz": """## 3.1. Zamonaviy quyosh panellari texnologiyalari
Bugungi kunda O‘zbekiston bozorida asosan yuqori samarali monokristall panellar (550–710 Wp) ishlatiladi:

| Texnologiya | FIK ($\\eta$) | Harorat ($\\gamma_P$) | Degradatsiya | O‘zbekiston sharoitida tavsiya |
|---|---|---|---|---|
| Polikristall (eski) | 16–18% | −0,40 %/°C | 0,70 %/yil | Yangi loyihalarda qo‘llanilmaydi |
| Mono PERC (P-type) | 20,5–21,5% | −0,35 %/°C | 0,55 %/yil | Byudjet loyihalar uchun maqbul (1-yil LID −2%) |
| **N-type TOPCon** | **22,0–23,2%** | **−0,29 %/°C** | **0,40 %/yil** | **Eng optimal tanlov** (1-yil −1%, 30 yil kafolat, +3–5% yillik energiya) |
| **Bifacial TOPCon** | **22,5–23,5%** | **−0,29 %/°C** | **0,40 %/yil** | Ochiq yer, tekis oq tom va naveslar (+5–15% albedo) |
| HJT (Getero-o‘tish) | 23–24% | −0,24 %/°C | 0,35 %/yil | Eng past harorat yo‘qotishi, narxi qimmatroq |

- **Half-Cut (yarim kesilgan)**: Har bir yacheyka ikkiga bo‘linadi — ichki qarshilik va qizish **4 barobar kamayadi**, soya tushganda panelning faqat yarmi o‘chadi.
- **Bifacial ogohlantirish**: Qora shifer/profnastil tomga 5–10 sm balandda yopishtirib o‘rnatilsa, bifacial effekti 0–1% ga tushib qoladi; u faqat yerdan kamida **0,8–1,2 m** balandda o‘zini oqlaydi.

## 3.2. STC va NOCT (NMOT) farqi
- **STC**: Laboratoriya sharoiti — **1000 W/m², element 25 °C, AM 1,5** (panel nomi shu ustundan olinadi: 585 Wp, 600 Wp).
- **NOCT / NMOT**: Real tabiat sharoitiga yaqin — **800 W/m², havo 20 °C, shamol 1 m/s** (600 Wp panel bu ustunda ~450–455 W beradi).

## 3.3. Pasportdagi 4 ta muhim xavfsizlik parametri (IEC 61215 / 61730)
1. **Maksimal tizim kuchlanishi ($V_{\\text{sys}}$)**: Zamonaviy panellarda **1500 V DC**.
2. **Maksimal saqlagich nominali ($I_{\\text{max\\_fuse}}$)**: Odatda **25 A yoki 30 A** (parallel stringlar >3 bo‘lganda gPV saqlagich qo‘yiladi).
3. **Baypas diodlar**: Standart **3 ta** (ulash qutisida) — soya tushgan qismni chetlab o‘tib *hot-spot* kuyishini oldini oladi.
4. **Mexanik yuklama va IP**: Old yuza (qor) **5400 Pa**, orqa yuza (shamol) **2400 Pa**, ulash qutisi **IP68**.
""",
            "ru": """## 3.1. Технологии панелей и чтение datasheet
- **N-type TOPCon** (КПД 22,0–23,2%, $\\gamma_P = -0{,}29\\%/^\\circ\\text{C}$, деградация 1%/1-й год и 0,40%/год далее) — оптимальный выбор для жаркого климата Узбекистана.
- **Half-Cut** снижает внутренние потери в 4 раза; **Bifacial** даёт +5–15% только при высоте монтажа ≥0,8–1,2 м.
- **STC** (1000 Вт/м², 25 °C) vs **NOCT/NMOT** (800 Вт/м², 20 °C, ветер 1 м/с).
- Паспортные пределы (IEC 61215/61730): $V_{\\text{sys}} = 1500\\text{ В DC}$, $I_{\\text{max\\_fuse}} = 25\\text{–}30\\text{ А}$, 3 байпасных диода, 5400/2400 Па, IP68.""",
            "en": """## 3.1. PV Module Technologies and Datasheet Parameters
- **N-type TOPCon** (22.0–23.2% efficiency, $\\gamma_P = -0.29\\%/^\\circ\\text{C}$, 1% Year-1 / 0.40%/yr degradation) is the optimal choice for Uzbekistan's hot climate.
- **Half-Cut** cells cut resistive heating by 4×; **Bifacial** adds +5–15% only when mounted ≥0.8–1.2 m above reflective surfaces.
- **STC** (1000 W/m², 25 °C cell) vs **NOCT/NMOT** (800 W/m², 20 °C ambient, 1 m/s wind).
- Key datasheet safety ratings (IEC 61215/61730): $V_{\\text{sys}} = 1500\\text{ V DC}$, $I_{\\text{max\\_fuse}} = 25\\text{–}30\\text{ A}$, 3 bypass diodes, 5400 Pa snow / 2400 Pa wind, IP68.""",
        },
        "quiz_data": [
            _q(
                "s3_q1",
                "O‘zbekistonning issiq iqlimida narx/sifat nisbati bo‘yicha eng maqbul zamonaviy panel texnologiyasi qaysi?",
                "Какая современная технология панелей наиболее оптимальна по цене/качеству для жаркого климата Узбекистана?",
                "Which modern PV technology offers the best price-to-performance ratio for Uzbekistan's hot climate?",
                ["Polikristall", "N-type TOPCon Half-Cut", "Amorf kremniy", "Eski 1000 V P-type"],
                ["Поликристалл", "N-type TOPCon Half-Cut", "Аморфный кремний", "Старый 1000 В P-type"],
                ["Polycrystalline", "N-type TOPCon Half-Cut", "Amorphous silicon", "Legacy 1000 V P-type"],
                1,
                "N-type TOPCon FIK 22–23,2%, harorat koeffitsiyenti −0,29%/°C va 0,40%/yil past degradatsiyaga ega.",
                "N-type TOPCon имеет КПД 22–23,2%, низкий температурный коэффициент (−0,29%/°C) и деградацию 0,40%/год.",
                "N-type TOPCon delivers 22–23.2% efficiency, −0.29%/°C temp coefficient, and 0.40%/yr degradation.",
            ),
            _q(
                "s3_q2",
                "Half-Cut (yarim kesilgan) texnologiyasi yacheykadagi ichki qarshilik va qizish yo‘qotishini necha barobar kamaytiradi?",
                "Во сколько раз технология Half-Cut снижает внутренние резистивные потери и нагрев?",
                "By what factor does Half-Cut cell technology reduce internal resistive losses and heating?",
                ["2 barobar", "4 barobar", "8 barobar", "O‘zgartirmaydi"],
                ["В 2 раза", "В 4 раза", "В 8 раз", "Не изменяет"],
                ["2 times", "4 times", "8 times", "No change"],
                1,
                "Tok ikki barobar kamaygani uchun P = I²R yo‘qotishi 4 barobar qisqaradi.",
                "Поскольку ток уменьшается вдвое, потери P = I²R снижаются в 4 раза.",
                "Halving cell current reduces I²R resistive power loss by a factor of 4.",
            ),
            _q(
                "s3_q3",
                "NOCT / NMOT ustunida sinov qaysi sharoitlarda o‘tkaziladi?",
                "При каких условиях проводятся испытания для столбца NOCT / NMOT?",
                "Under what conditions are NOCT / NMOT datasheet ratings measured?",
                ["1000 W/m², 25 °C", "800 W/m², havo 20 °C, shamol 1 m/s", "500 W/m², 40 °C", "1361 W/m², 0 °C"],
                ["1000 Вт/м², 25 °C", "800 Вт/м², воздух 20 °C, ветер 1 м/с", "500 Вт/м², 40 °C", "1361 Вт/м², 0 °C"],
                ["1000 W/m², 25 °C", "800 W/m², 20 °C ambient, 1 m/s wind", "500 W/m², 40 °C", "1361 W/m², 0 °C"],
                1,
                "NOCT real ishlashga yaqin sharoit: 800 W/m², havo 20 °C, shamol 1 m/s.",
                "NOCT имитирует реальные условия: 800 Вт/м², воздух 20 °C, ветер 1 м/с.",
                "NOCT approximates real field operation at 800 W/m², 20 °C ambient air, and 1 m/s wind.",
            ),
            _q(
                "s3_q4",
                "Standart quyosh panelining ulash qutisida (junction box) nechta baypas diod bo‘ladi va ularning vazifasi nima?",
                "Сколько байпасных диодов в стандартной клеммной коробке панели и какова их функция?",
                "How many bypass diodes are in a standard PV junction box, and what is their purpose?",
                ["1 ta — kuchlanishni oshirish", "3 ta — soya tushgan qismni chetlab o‘tib hot-spot oldini olish", "6 ta — AC tokka aylantirish", "Baypas diod bo‘lmaydi"],
                ["1 — повышение напряжения", "3 — обход затенённого участка и защита от hot-spot", "6 — преобразование в AC", "Диодов нет"],
                ["1 — boost voltage", "3 — bypass shaded sub-strings and prevent hot-spots", "6 — convert to AC", "None"],
                1,
                "3 ta baypas diod soya tushgan qatorni chetlab o‘tib panelning qizib kuyishini (hot-spot) oldini oladi.",
                "3 байпасных диода обходят затенённую секцию, предотвращая перегрев (hot-spot).",
                "3 bypass diodes route current around shaded sub-strings to prevent destructive hot-spot heating.",
            ),
            _q(
                "s3_q5",
                "Bifacial (ikki tomonlama) panel qaysi holda o‘zini to‘liq oqlaydi?",
                "В каком случае двусторонняя (Bifacial) панель полностью себя оправдывает?",
                "When does a Bifacial solar panel fully justify its rear-side energy gain?",
                ["Qora shifer tomga 5 sm balandlikda yopishtirilsa", "Yerdan kamida 0,8–1,2 m balandda (ochiq maydon, naves, oq tom) o‘rnatilsa", "Shimolga qaratib o‘rnatilsa", "Faqat yopiq xonada"],
                ["При монтаже вплотную (5 см) на чёрный шифер", "При установке на высоте ≥0,8–1,2 м (навес, белая кровля, земля)", "При ориентации на север", "Только в помещении"],
                ["Flush-mounted 5 cm above dark metal roof", "Mounted ≥0.8–1.2 m high over open ground, carports, or white roofs", "Facing north", "Indoors only"],
                1,
                "Orqa tomonga albedo nuri yetib borishi uchun kamida 0,8–1,2 m balandlik zarur (+5–15% qo‘shimcha energiya).",
                "Для попадания отражённого света (альбедо) на тыльную сторону требуется высота не менее 0,8–1,2 м.",
                "Mounting ≥0.8–1.2 m above reflective ground/white membranes enables +5–15% rear-side albedo gain.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 4
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 4,
        "title_i18n": {
            "uz": "4-dars. Panel joylashuvi: qiyalik burchagi, azimut va soya hisobi",
            "ru": "Урок 4. Размещение панелей: угол наклона, азимут и расчёт затенения",
            "en": "Lesson 4. Array Geometry: Tilt Angle, Azimuth, and Inter-Row Shading",
        },
        "content_i18n": {
            "uz": """## 4.1. Azimut va optimal qiyalik burchagi ($\\beta_{\\text{opt}}$)
- **Azimut**: O‘zbekiston Shimoliy yarimsharda joylashgani uchun panellar qat’iy **janubga (180°)** qaratiladi. Janubdan $\\pm 20^\\circ\\text{–}30^\\circ$ chetga chiqish yillik energiyani bor-yo‘g‘i **2–4%** kamaytiradi, shimolga (0°) o‘rnatish esa **35–45%** yo‘qotish beradi.
- **Qiyalik burchagi ($\\beta$)**: O‘zbekiston kengliklari ($\\varphi = 37^\\circ\\text{–}44^\\circ$) uchun Z. T. Kenjayev kursidagi empirik formula:

$$\\beta_{\\text{opt}} = 0{,}568 \\cdot \\varphi + 14{,}5^\\circ, \\qquad d = \\frac{h}{\\tan \\alpha} + L \\cdot \\cos \\beta$$

bu yerda $h = L \\cdot \\sin \\beta$, $\\alpha$ — **21-dekabr** soat 09:00 yoki 15:00 dagi quyosh balandlik burchagi.
- Yillik maksimal energiya (On-Grid): **30°–35°** (Toshkentda amalda **33°**, nazariy 38°).
- Faqat yozgi yuklama: **15°–20°**; avtonom qishki Off-Grid: **55°–60°**.
- 10° dan yassi o‘rnatish O‘zbekiston changli iqlimida yomg‘irda o‘z-o‘zini yuvishni to‘xtatadi (changga qarshi $\\ge 20^\\circ$ tavsiya etiladi).

## 4.2. Qatorlararo masofa (21-dekabr qoidasi) va soya ta’siri
Eng uzun soya **21-dekabrda** tushadi — standart bo‘yicha 21-dekabr **09:00 dan 15:00 gacha** qatorlar bir-biriga soya solmasligi kerak.
**Soyaning halokatli ta’siri**: Panellar ketma-ket (*string*) ulangani uchun bitta soyaga tushgan element butun string tokini bo‘g‘ib, uning quvvatini **30–60%** ga tushiradi va *hot-spot* shikastlanishiga olib keladi!

### Amaliy masala
Toshkentda $L = 2{,}28\\text{ m}$ panel $\\beta = 30^\\circ$ da o‘rnatildi; 21-dekabr $\\alpha = 20^\\circ$ ($\\tan 20^\\circ = 0{,}364$). $h = 2{,}28 \\cdot 0{,}50 = 1{,}14\\text{ m}$; soya uzunligi $1{,}14 / 0{,}364 = 3{,}13\\text{ m}$; gorizontal proyeksiya $2{,}28 \\cdot 0{,}866 = 1{,}97\\text{ m}$; umumiy qator qadami $d = 1{,}97 + 3{,}13 = \\mathbf{5{,}10\\text{ m}}$.
""",
            "ru": """## 4.1. Азимут, наклон и расчёт затенения
В Узбекистане панели ориентируют строго на **юг (180°)**. Эмпирический оптимальный угол: $\\beta_{\\text{opt}} = 0{,}568\\varphi + 14{,}5^\\circ$ (на практике 30°–35°, Ташкент 33°). Межрядный шаг рассчитывается на **21 декабря (09:00–15:00)**: $d = h/\\tan\\alpha + L\\cos\\beta$. Даже небольшое затенение одного элемента в последовательном стринге снижает его мощность на **30–60%** и вызывает *hot-spot*.""",
            "en": """## 4.1. Azimuth, Tilt, and Shading Calculations
In Uzbekistan (Northern Hemisphere), panels face **true south (180°)**. Optimal tilt: $\\beta_{\\text{opt}} = 0.568\\varphi + 14.5^\\circ$ (practically 30°–35°; Tashkent 33°). Inter-row pitch follows the **December 21 (09:00–15:00)** no-shading rule: $d = h/\\tan\\alpha + L\\cos\\beta$. Because modules are wired in series, even small partial shading can cut string power by **30–60%** and cause hot-spots.""",
        },
        "quiz_data": [
            _q(
                "s4_q1",
                "O‘zbekistonda quyosh panellari qaysi azimutga qaratib o‘rnatilishi kerak?",
                "На какой азимут следует ориентировать солнечные панели в Узбекистане?",
                "Which azimuth direction should solar panels face in Uzbekistan?",
                ["Shimol (0°)", "Sharq (90°)", "Janub (180°)", "G‘arb (270°)"],
                ["Север (0°)", "Восток (90°)", "Юг (180°)", "Запад (270°)"],
                ["North (0°)", "East (90°)", "South (180°)", "West (270°)"],
                2,
                "O‘zbekiston Shimoliy yarimsharda joylashgani uchun panellar qat’iy janubga (180°) qaratiladi.",
                "Узбекистан расположен в Северном полушарии, поэтому панели ориентируются строго на юг (180°).",
                "Uzbekistan is in the Northern Hemisphere, so fixed arrays must face true south (180°).",
            ),
            _q(
                "s4_q2",
                "Qatorlararo soya tushmaslik masofasi hisobida qaysi sana va vaqt oralig‘i standart mezon sifatida olinadi?",
                "Какая дата и интервал времени приняты стандартом при расчёте межрядного затенения?",
                "Which date and time window are used as the standard design criterion for inter-row shading?",
                ["21-iyun, 12:00–14:00", "21-mart, 08:00–16:00", "21-dekabr, 09:00–15:00", "1-yanvar, 10:00–12:00"],
                ["21 июня, 12:00–14:00", "21 марта, 08:00–16:00", "21 декабря, 09:00–15:00", "1 января, 10:00–12:00"],
                ["June 21, 12:00–14:00", "March 21, 08:00–16:00", "December 21, 09:00–15:00", "January 1, 10:00–12:00"],
                2,
                "Yilning eng qisqa kuni — 21-dekabrda soya eng uzun bo‘ladi (09:00–15:00 oralig‘ida soyasiz).",
                "Самые длинные тени бывают 21 декабря (расчёт ведётся для окна 09:00–15:00).",
                "Shadows are longest on the winter solstice, December 21 (no mutual shading between 09:00 and 15:00).",
            ),
            _q(
                "s4_q3",
                "Toshkent (φ = 41,3°) uchun β_opt = 0,568·φ + 14,5° formulasidan nazariy optimal qiyalik nechaga teng?",
                "Чему равен теоретический оптимальный угол для Ташкента (φ = 41,3°) по формуле β_opt = 0,568·φ + 14,5°?",
                "What is the theoretical optimal tilt for Tashkent (φ = 41.3°) using β_opt = 0.568·φ + 14.5°?",
                ["25°", "38°", "48°", "55°"],
                ["25°", "38°", "48°", "55°"],
                ["25°", "38°", "48°", "55°"],
                1,
                "0,568 · 41,3 + 14,5 = 23,46 + 14,5 = 37,96° ≈ 38° (amalda 30°–33° olinadi).",
                "0,568 · 41,3 + 14,5 ≈ 38° (на практике берут 30°–33°).",
                "0.568 × 41.3 + 14.5 = 37.96° ≈ 38° (30°–33° in practice).",
            ),
            _q(
                "s4_q4",
                "Bitta daraxt yoki mo‘ri soyasi ketma-ket ulangan string quvvatini taxminan necha foizga tushirib yuborishi mumkin?",
                "На сколько процентов тень от дерева или трубы может снизить мощность всего последовательного стринга?",
                "By roughly how much can a single tree or chimney shadow reduce an entire series string's power?",
                ["Faqat 1–2%", "5–8%", "30–60%", "Soya ta’sir qilmaydi"],
                ["Только 1–2%", "5–8%", "30–60%", "Тень не влияет"],
                ["Only 1–2%", "5–8%", "30–60%", "No impact"],
                2,
                "Ketma-ket zanjirda bitta soyali element butun string tokini bo‘g‘adi va quvvatni 30–60% ga tushiradi.",
                "В последовательной цепи один затенённый элемент ограничивает ток всего стринга, снижая мощность на 30–60%.",
                "In a series string, one shaded cell bottlenecks the entire string current, cutting power by 30–60%.",
            ),
            _q(
                "s4_q5",
                "Avtonom qishki yuklamali Off-Grid tizimlar uchun qiyalik burchagi odatda qanday tanlanadi?",
                "Какой угол наклона обычно выбирают для автономных Off-Grid систем с зимней нагрузкой?",
                "What tilt angle is typically chosen for winter-critical Off-Grid PV systems?",
                ["5°–10°", "15°–20°", "30°–33°", "φ + 15° ≈ 55°–60°"],
                ["5°–10°", "15°–20°", "30°–33°", "φ + 15° ≈ 55°–60°"],
                ["5°–10°", "15°–20°", "30°–33°", "φ + 15° ≈ 55°–60°"],
                3,
                "Qishda quyosh past bo‘lgani va qor tez sirpanib tushishi uchun β ≈ φ + 15° ≈ 55°–60° olinadi.",
                "Зимой солнце низко, и для схода снега выбирают крутой угол β ≈ φ + 15° ≈ 55°–60°.",
                "Steep tilt β ≈ φ + 15° ≈ 55°–60° maximizes low winter sun capture and sheds snow.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 5
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 5,
        "title_i18n": {
            "uz": "5-dars. Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string hisobi",
            "ru": "Урок 5. Инверторы и типы ФЭС: On-Grid, Off-Grid, Гибрид и расчёт стрингов",
            "en": "Lesson 5. Inverters and PV Architectures: On-Grid, Off-Grid, Hybrid, and String Sizing",
        },
        "content_i18n": {
            "uz": """## 5.1. Invertorning 4 ta asosiy vazifasi
Zamonaviy invertorlar (FIK **97–98,8%**) panellardan kelgan DC tokni 220/380 V, 50 Hz AC tokka aylantiradi va 4 vazifani bajaradi:
1. **DC → AC o‘zgartirish va tarmoq bilan sinxronlash** (kuchlanish, 50 Hz, faza).
2. **MPPT**: Har soniyada maksimal quvvat nuqtasini topish (2–12 ta mustaqil MPPT kirishi).
3. **Xavfsizlik**: *Anti-islanding* (tarmoqda elektr o‘chganda tarmoqqa tok bermaslik), izolyatsiya nazorati va himoya.
4. **Monitoring**: Wi-Fi / 4G orqali (FusionSolar, Solarman, iSolarCloud).

## 5.2. FES tizimlarining uchta turi
- **On-Grid (Tarmoqqa ulangan)**: Eng arzon va tez o‘zini oqlaydi (akkumulyator yo‘q; tarmoq o‘chganda xavfsizlik uchun o‘chadi).
- **Off-Grid (Avtonom)**: Tarmoqqa ulanmaydi, doim akkumulyatordan ishlaydi (cho‘l, ferma, dala hovli).
- **Gibrid (Hybrid)**: Panellar + Gibrid invertor + LiFePO4 BESS + Tarmoq; elektr o‘chganda **10–20 millisekundda** avtomatik UPS kabi akkumulyatorga o‘tadi.

## 5.3. Stringdagi panellar soni va DC/AC nisbati
String loyihalashning 3 oltin qoidasi:
1. **Maksimal panellar soni ($N_{\\max}$)** eng sovuq qishki tong ($T_{\\min} = -15\\,^\\circ\\text{C}$) bo‘yicha pastga yaxlitlanadi; **minimal soni ($N_{\\min}$)** eng issiq yoz ($+65\\,^\\circ\\text{C}$) bo‘yicha yuqoriga yaxlitlanadi:

$$N_{\\max} = \\left\\lfloor \\frac{V_{\\max\\_\\text{inv}}}{V_{oc}(T_{\\min})} \\right\\rfloor, \\qquad N_{\\min} = \\left\\lceil \\frac{V_{\\text{MPPT}\\_\\min}}{V_{mp}(T_{\\max})} \\right\\rceil$$

2. **DC/AC nisbati (Overloading)**: O‘zbekistonda optimal **115–130%** (maksimal 150%).
3. **MPPT muvozanati**: Bitta MPPT kirishidagi parallel stringlarda panellar soni va qiyaligi bir xil bo‘lishi shart (farq $\\le 5\\%$).

### Amaliy masala
50 kW invertor ($V_{\\max\\_\\text{inv}} = 1100\\text{ V}$, MPPT 200–1000 V), 550 Wp panel ($V_{oc}(-15\\,^\\circ\\text{C}) = 55{,}41\\text{ V}$, $V_{mp}(+65\\,^\\circ\\text{C}) = 37{,}1\\text{ V}$):
$N_{\\max} = \\lfloor 1100 / 55{,}41 \\rfloor = \\mathbf{19\\text{ ta}}$, $N_{\\min} = \\lceil 200 / 37{,}1 \\rceil = \\mathbf{6\\text{ ta}}$ (optimal 15–16 ta panel).
""",
            "ru": """## 5.1. Инверторы и расчёт стрингов
Инвертор (КПД **97–98,8%**) выполняет преобразование DC→AC (50 Гц), MPPT, защиту *anti-islanding* и мониторинг. Типы систем: **On-Grid** (самая окупаемая, отключается при пропадании сети), **Off-Grid** (автономная) и **Гибрид** (переключение на BESS за 10–20 мс).
Формулы стринга: $N_{\\max} = \\lfloor V_{\\max\\_\\text{inv}} / V_{oc}(T_{\\min}) \\rfloor$, $N_{\\min} = \\lceil V_{\\text{MPPT}\\_\\min} / V_{mp}(T_{\\max}) \\rceil$. Оптимальное соотношение DC/AC — **115–130%**.""",
            "en": """## 5.1. Inverters and String Sizing
Modern inverters (**97–98.8% efficiency**) perform DC→AC conversion (50 Hz), MPPT tracking, *anti-islanding* safety, and cloud monitoring. Architectures: **On-Grid** (lowest cost, shuts down on grid outage), **Off-Grid** (standalone), and **Hybrid** (10–20 ms UPS switchover with LiFePO4 BESS).
String sizing: $N_{\\max} = \\lfloor V_{\\max\\_\\text{inv}} / V_{oc}(T_{\\min}) \\rfloor$, $N_{\\min} = \\lceil V_{\\text{MPPT}\\_\\min} / V_{mp}(T_{\\max}) \\rceil$. Optimal DC/AC overloading in Uzbekistan is **115–130%**.""",
        },
        "quiz_data": [
            _q(
                "s5_q1",
                "On-Grid (tarmoqqa ulangan) invertor shahar tarmog‘ida elektr o‘chganda nima uchun avtomatik to‘xtaydi?",
                "Почему сетевой инвертор On-Grid автоматически отключается при пропадании электричества в сети?",
                "Why does an On-Grid inverter automatically shut down during a grid power outage?",
                ["Akkumulyator qizib ketgani uchun", "Tarmoqda ishlayotgan elektrchilarni tok urmasligi uchun (anti-islanding himoyasi)", "Panellar quyoshni ko‘rmay qolgani uchun", "Chastota 100 Hz ga chiqqani uchun"],
                ["Из-за перегрева аккумулятора", "Для безопасности ремонтного персонала в сети (защита anti-islanding)", "Панели не видят солнце", "Частота растёт до 100 Гц"],
                ["Battery overheating", "To protect utility lineworkers from backfeeding (anti-islanding protection)", "Panels stop seeing sunlight", "Frequency jumps to 100 Hz"],
                1,
                "Anti-islanding himoyasi tarmoqda ta’mirlash olib borayotgan xodimlarni tok urishidan himoya qiladi.",
                "Защита anti-islanding предотвращает подачу напряжения в обесточенную сеть, защищая персонал.",
                "Anti-islanding stops exporting power to a dead grid so utility workers are not electrocuted.",
            ),
            _q(
                "s5_q2",
                "Stringdagi maksimal panellar soni (N_max) qaysi harorat sharoiti bo‘yicha hisoblanadi?",
                "Для какого температурного режима рассчитывается максимальное число панелей в стринге (N_max)?",
                "At which temperature condition must the maximum number of panels per string (N_max) be calculated?",
                ["Yozgi issiq (+65 °C)", "Standart (25 °C)", "Eng sovuq qishki tong (T_min, masalan −15 °C)", "Harorat hisobga olinmaydi"],
                ["Летняя жара (+65 °C)", "Стандарт (25 °C)", "Самое холодное зимнее утро (T_min, например −15 °C)", "Температура не учитывается"],
                ["Summer peak (+65 °C)", "Standard (25 °C)", "Coldest winter morning (T_min, e.g. −15 °C)", "Temperature is ignored"],
                2,
                "Qishki sovuqda Voc eng yuqori qiymatga chiqadi, shuning uchun N_max doim T_min bo‘yicha pastga yaxlitlanadi.",
                "На морозе напряжение Voc максимально, поэтому N_max всегда считают при T_min с округлением вниз.",
                "Cold temperatures raise Voc to its highest value, so N_max is always floored at T_min.",
            ),
            _q(
                "s5_q3",
                "V_max_inv = 1100 V bo‘lgan invertorga qishda Voc(−15 °C) = 55,41 V beruvchi panellardan bitta stringga maksimal nechta ulash mumkin?",
                "Сколько панелей (Voc(−15 °C) = 55,41 В) максимум можно соединить в один стринг для инвертора 1100 В?",
                "For a 1100 V max DC inverter and panels with Voc(−15 °C) = 55.41 V, what is N_max per string?",
                ["18 ta", "19 ta", "20 ta", "22 ta"],
                ["18 шт", "19 шт", "20 шт", "22 шт"],
                ["18", "19", "20", "22"],
                1,
                "1100 / 55,41 = 19,85 → pastga yaxlitlanganda maksimal 19 ta panel (20 ta bo‘lsa 1108 V > 1100 V).",
                "1100 / 55,41 = 19,85 → округляем вниз: максимум 19 панелей.",
                "1100 / 55.41 = 19.85 → floored to 19 panels (20 would exceed 1100 V).",
            ),
            _q(
                "s5_q4",
                "O‘zbekiston iqlimida FES loyihalashda optimal DC/AC nisbati (overloading) odatda necha foiz olinadi?",
                "Какое соотношение DC/AC (перегрузка инвертора) считается оптимальным в условиях Узбекистана?",
                "What DC/AC overloading ratio is typically optimal for PV systems in Uzbekistan?",
                ["70–80%", "90–100%", "115–130%", "180–200%"],
                ["70–80%", "90–100%", "115–130%", "180–200%"],
                ["70–80%", "90–100%", "115–130%", "180–200%"],
                2,
                "Issiq iqlimda panellar kamdan-kam 100% STC quvvatga chiqqani uchun DC/AC = 115–130% optimal hisoblanadi.",
                "В жарком климате панели редко достигают 100% STC, поэтому оптимально DC/AC = 115–130%.",
                "Because hot climates rarely reach 100% STC output, a 115–130% DC/AC ratio maximizes inverter utilization.",
            ),
            _q(
                "s5_q5",
                "Gibrid invertor tarmoqda elektr o‘chganda akkumulyatorga (UPS rejimi) qancha vaqtda avtomatik o‘tadi?",
                "За какое время гибридный инвертор автоматически переключается на аккумулятор (режим UPS) при отключении сети?",
                "How fast does a hybrid inverter automatically switch to battery backup (UPS mode) during a grid outage?",
                ["10–20 millisekundda", "5–10 soniyada", "1 daqiqada", "Faqat qo‘lda o‘tkaziladi"],
                ["За 10–20 миллисекунд", "За 5–10 секунд", "За 1 минуту", "Только вручную"],
                ["10–20 milliseconds", "5–10 seconds", "1 minute", "Manual switchover only"],
                0,
                "Gibrid invertor 10–20 ms ichida akkumulyatorga o‘tib, kompyuter va tibbiy jihozlarni uzluksiz ta’minlaydi.",
                "Гибридный инвертор переключается за 10–20 мс, обеспечивая бесперебойное питание как ИБП.",
                "Hybrid inverters switch in 10–20 ms, keeping sensitive loads running seamlessly like a UPS.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 6
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 6,
        "title_i18n": {
            "uz": "6-dars. Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari",
            "ru": "Урок 6. Аккумуляторы и основы систем накопления энергии (BESS)",
            "en": "Lesson 6. Batteries and BESS (Battery Energy Storage Systems) Fundamentals",
        },
        "content_i18n": {
            "uz": """## 6.1. Nega BESS kerak va LiFePO4 ustunligi
Quyosh faqat kunduzi (08:00–17:00) elektr beradi, asosiy iste’mol esa kechqurun (18:00–23:00) yuz beradi. O‘zbekistonda **O‘RQ-1014** qonuniga ko‘ra, FES quvvatining kamida **25%** iga teng BESS o‘rnatgan korxonalarga **10 yilgacha** mol-mulk va yer solig‘idan imtiyoz beriladi!

| Parametr | GEL / AGM (qo‘rg‘oshinli) | LiFePO4 (LFP — zamonaviy BESS) |
|---|---|---|
| Xizmat sikllari | 500 – 1 200 sikl (2–4 yil) | **5 000 – 6 500+ sikl (10–15 yil)** |
| Razryad chuqurligi (DOD) | 50–60% | **80–90%** |
| Zaryad-razryad FIK ($\\eta$) | 80–85% | **95%** |
| Zaryad tezligi (C-rate) | Sekin (0,1C–0,2C; 6–10 soat) | **Tez (0,5C–1C; 1–2 soat)** |
| Boshqaruv va xavfsizlik | BMS yo‘q | **Ichki BMS (CAN/RS485), yong‘inga eng chidamli** |

## 6.2. LV vs HV va 4S arxitektura
- **LV (Past kuchlanishli — 48 V / 51,2 V)**: Uy-joy gibrid tizimlari (5–15 kW).
- **HV (Yuqori kuchlanishli — 160–800 V / 1500 V)**: Sanoat va konteynerli BESS (100 kWh – 10 MWh); kabel kesimi va issiqlik yo‘qotishini kamaytirish uchun **4S arxitektura** (`BMU/BCU → PCS → EMSU → EMS/Cloud`) qo‘llaniladi.
- **Muhim qoida**: LiFePO4 ni gibrid invertorga ulaganda **BMS aloqa kabeli (CAN/RS485)** ulanishi va qo‘rg‘oshin batareyalariga xos **Float Charge / Equalization** rejimlari o‘chirilishi shart!

## 6.3. Sig‘im va DC avtomat hisobi
$$C_{\\text{kerakli}} = \\frac{E_{\\text{tungi}}}{U \\cdot \\text{DOD} \\cdot \\eta}, \\qquad I_{\\text{avt}} = 1{,}25 \\cdot \\frac{P_{\\max}}{U}$$

### Amaliy masala
Xonadon tungi iste’moli $E_{\\text{tungi}} = 12\\text{ kVt}\\cdot\\text{soat}$ ($U = 51{,}2\\text{ V}$, $\\text{DOD} = 0{,}85$, $\\eta = 0{,}92$):
$C = 12\\,000 / (51{,}2 \\cdot 0{,}85 \\cdot 0{,}92) \\approx \\mathbf{300\\text{ Ah}}$ ($15{,}36\\text{ kVt}\\cdot\\text{soat}$, ya’ni 3 ta standart 5,12 kVt·soat / 100 Ah modul).
5 kW invertor 48 V bankda: $I_{\\max} = 5000/48 = 104{,}2\\text{ A}$, $I_{\\text{avt}} = 1{,}25 \\cdot 104{,}2 = 130{,}2\\text{ A}$ → standart **125 A yoki 160 A DC MCCB** (kabel kamida 35 mm² mis).
""",
            "ru": """## 6.1. LiFePO4 (LFP) vs GEL/AGM и расчёт BESS
Батареи **LiFePO4** обеспечивают **5 000–6 500+ циклов**, **DOD 80–90%**, КПД **95%**, встроенную **BMS (CAN/RS485)** и максимальную пожаробезопасность. В промышленных BESS применяется высоковольтная (HV) **4S-архитектура** (`BMU/BCU → PCS → EMSU → EMS`). При настройке LFP обязательно отключают режимы *Float Charge / Equalization*.
Формулы: $C = E_{\\text{ноч}} / (U \\cdot \\text{DOD} \\cdot \\eta)$, $I_{\\text{авт}} = 1{,}25 \\cdot P_{\\max}/U$. По закону **ЗРУ-1014** установка BESS ≥25% от мощности ФЭС даёт 10-летнюю льготу по налогу на имущество и землю.""",
            "en": """## 6.1. LiFePO4 (LFP) BESS vs GEL/AGM and Sizing
**LiFePO4** batteries deliver **5,000–6,500+ cycles**, **80–90% DOD**, **95% round-trip efficiency**, integrated **BMS (CAN/RS485)**, and superior thermal safety. Utility-scale BESS uses high-voltage (HV) **4S architecture** (`BMU/BCU → PCS → EMSU → EMS`). Always disable lead-acid *Float Charge / Equalization* on LFP.
Sizing: $C = E_{\\text{night}} / (U \\cdot \\text{DOD} \\cdot \\eta)$, $I_{\\text{breaker}} = 1.25 \\cdot P_{\\max}/U$. Under Uzbekistan Law **O‘RQ-1014**, pairing PV with ≥25% BESS grants up to 10-year property & land tax exemption.""",
        },
        "quiz_data": [
            _q(
                "s6_q1",
                "Zamonaviy LiFePO4 (LFP) akkumulyatorlarining tavsiya etilgan razryad chuqurligi (DOD) va xizmat sikllari qancha?",
                "Каковы рекомендуемая глубина разряда (DOD) и ресурс циклов современных батарей LiFePO4?",
                "What are the typical recommended DOD and cycle life of modern LiFePO4 (LFP) batteries?",
                ["DOD 50%, 500 sikl", "DOD 60%, 1 000 sikl", "DOD 80–90%, 5 000–6 500+ sikl", "DOD 100%, 200 sikl"],
                ["DOD 50%, 500 циклов", "DOD 60%, 1 000 циклов", "DOD 80–90%, 5 000–6 500+ циклов", "DOD 100%, 200 циклов"],
                ["50% DOD, 500 cycles", "60% DOD, 1,000 cycles", "80–90% DOD, 5,000–6,500+ cycles", "100% DOD, 200 cycles"],
                2,
                "LiFePO4 80–90% DOD, 95% FIK va 5 000–6 500+ sikl (10–15 yil) xizmat muddatiga ega.",
                "LiFePO4 обеспечивает 80–90% DOD, КПД 95% и 5 000–6 500+ циклов (10–15 лет).",
                "LiFePO4 offers 80–90% DOD, 95% efficiency, and 5,000–6,500+ cycles (10–15 years).",
            ),
            _q(
                "s6_q2",
                "100 Ah batareya uchun 0,5C zaryad tezligi qancha tokni va to‘lish vaqtini bildiradi?",
                "Какому току и времени заряда соответствует скорость 0,5C для батареи 100 А·ч?",
                "For a 100 Ah battery, what current and charge time does a 0.5C rate represent?",
                ["50 A, 2 soat", "100 A, 1 soat", "10 A, 10 soat", "200 A, 0,5 soat"],
                ["50 А, 2 часа", "100 А, 1 час", "10 А, 10 часов", "200 А, 0,5 часа"],
                ["50 A, 2 hours", "100 A, 1 hour", "10 A, 10 hours", "200 A, 0.5 hours"],
                0,
                "0,5C = 0,5 · 100 Ah = 50 A (2 soatda to‘ladi yoki bo‘shaydi).",
                "0,5C = 0,5 · 100 А·ч = 50 А (полный заряд/разряд за 2 часа).",
                "0.5C × 100 Ah = 50 A, taking 2 hours to fully charge or discharge.",
            ),
            _q(
                "s6_q3",
                "Gibrid invertorni LiFePO4 batareyaga ulaganda qaysi eski rejimlar qat’iyan o‘chirilishi kerak?",
                "Какие режимы старых свинцовых батарей необходимо отключить при подключении LiFePO4 к гибридному инвертору?",
                "Which legacy lead-acid charging modes must be disabled when connecting LiFePO4 to a hybrid inverter?",
                ["MPPT va Wi-Fi", "Float Charge va Equalization", "UPS va Anti-islanding", "BMS CAN aloqasi"],
                ["MPPT и Wi-Fi", "Float Charge и Equalization", "UPS и Anti-islanding", "Связь BMS CAN"],
                ["MPPT and Wi-Fi", "Float Charge and Equalization", "UPS and Anti-islanding", "BMS CAN communication"],
                1,
                "Float Charge va Equalization qo‘rg‘oshin batareyalariga xos bo‘lib, LiFePO4 yacheykalarini tez ishdan chiqaradi.",
                "Float Charge и Equalization предназначены для свинцовых АКБ и сокращают срок службы LiFePO4.",
                "Float Charge and Equalization are for lead-acid batteries and degrade LiFePO4 cells.",
            ),
            _q(
                "s6_q4",
                "5 kW gibrid invertor 48 V akkumulyatorga ulangan. 1,25 zaxira koeffitsiyenti bilan DC himoya avtomati hisobiy toki qancha?",
                "Гибридный инвертор 5 кВт подключён к батарее 48 В. Чему равен расчётный ток DC-автомата с коэффициентом 1,25?",
                "A 5 kW hybrid inverter connects to a 48 V battery bank. What is the calculated DC breaker current (1.25 factor)?",
                ["62,5 A", "104,2 A", "130,2 A", "250,0 A"],
                ["62,5 А", "104,2 А", "130,2 А", "250,0 А"],
                ["62.5 A", "104.2 A", "130.2 A", "250.0 A"],
                2,
                "I_max = 5000 / 48 = 104,2 A; I_avt = 1,25 · 104,2 = 130,2 A (standart 125 A yoki 160 A DC MCCB).",
                "I_max = 5000 / 48 = 104,2 А; I_авт = 1,25 · 104,2 = 130,2 А.",
                "I_max = 5000 / 48 = 104.2 A; I_breaker = 1.25 × 104.2 = 130.2 A.",
            ),
            _q(
                "s6_q5",
                "Yirik sanoat BESS (100 kWh – 10 MWh) tizimlarida nima uchun 48 V (LV) emas, balki HV (800–1500 V) kuchlanish qo‘llaniladi?",
                "Почему в промышленных BESS (100 кВт·ч – 10 МВт·ч) используют высокое напряжение HV (800–1500 В), а не 48 В?",
                "Why do utility-scale BESS (100 kWh–10 MWh) use HV (800–1500 V) instead of 48 V?",
                ["Faqat arzonroq bo‘lgani uchun", "Tok kuchini, kabel kesimini va I²R issiqlik yo‘qotishini keskin kamaytirish uchun", "48 V da LiFePO4 ishlamaydi", "BMS faqat HV da mavjud"],
                ["Только ради экономии", "Чтобы резко снизить ток, сечение кабелей и тепловые потери I²R", "LiFePO4 не работает на 48 В", "BMS бывает только на HV"],
                ["Purely for lower battery cost", "To drastically reduce current, cable cross-section, and I²R thermal losses", "LiFePO4 cannot run at 48 V", "BMS only exists for HV"],
                1,
                "Yuqori kuchlanish tokni o‘nlab marta kamaytirib, kabel kesimi va issiqlik yo‘qotishini minimal qiladi.",
                "Высокое напряжение снижает ток в десятки раз, уменьшая сечение кабелей и потери энергии.",
                "Higher voltage slashes current, minimizing copper cable cross-sections and I²R losses.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 7
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 7,
        "title_i18n": {
            "uz": "7-dars. Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712)",
            "ru": "Урок 7. Кабели, электрозащита и заземление (ПУЭ и IEC 60364-7-712)",
            "en": "Lesson 7. Solar Cabling, Electrical Protection, and Grounding (PUE & IEC 60364-7-712)",
        },
        "content_i18n": {
            "uz": """## 7.1. Quyosh kabeli (PV1-F / H1Z2Z2-K) va kuchlanish tushishi
DC liniyasida oddiy maishiy sim ishlatish qat’iyan man etiladi! Faqat **IEC 62930 / EN 50618** standartidagi ikki qavatli, UV ga, $-40\\,^\\circ\\text{C}\\dots +90\\,^\\circ\\text{C}$ va **1500 V DC** ga chidamli qalaylangan mis quyosh kabeli (**4 mm² yoki 6 mm²**) ishlatiladi.
- Me’yoriy kuchlanish tushishi: **DC qismda $\\le 2\\%$** (eng yaxshisi $\\le 1\\%$), **AC qismda $\\le 3\\%$**, jami $\\le 5\\%$.

$$\\Delta U = \\frac{2 \\cdot L \\cdot I \\cdot \\rho}{S}, \\qquad \\Delta U\\% = \\frac{\\Delta U}{U_{\\text{DC}}} \\cdot 100\\%$$
bu yerda $L$ — bir tomonlama masofa (m), $\\rho_{\\text{Cu}} \\approx 0{,}020\\;\\Omega\\cdot\\text{mm}^2/\\text{m}$ (60 °C ishchi haroratda).

## 7.2. DC va AC himoya apparatlari va yerga ulash (PUE)
Doimiy tok (DC) nol nuqtadan o‘tmaydi, shuning uchun DC zanjirda elektr yoyi (duga) o‘chmay yonib turadi va yong‘in chiqaradi — **DC tomonda hech qachon oddiy AC avtomat ishlatib bo‘lmaydi!**

| Himoya qurilmasi | Standart | Tanlash qoidasi |
|---|---|---|
| **gPV saqlagich** | IEC 60269-6 | $1{,}5 \\cdot I_{sc} \\le I_n \\le I_{\\text{max\\_fuse}}$ (odatda 20 A / 25 A, 1000–1500 V DC) |
| **DC SPD (chaqmoq)** | IEC 61643-31 | $U_c \\ge 1{,}15 \\cdot V_{oc}(T_{\\min})$ (masalan, 1000 V yoki 1200 V DC, Type II) |
| **AC avtomat** | IEC 60947-2 | $I_n = 1{,}25 \\cdot I_{\\max\\_\\text{AC}}$ |
| **Yerga ulash (PE)** | PUE / IEC 60364-5-54 | **$R \\le 4\\;\\Omega$**; panellar ramasi va metall konstruksiya 6–16 mm² PE sim bilan ulanadi |

### Amaliy masala
15 panelli string ($U_{\\text{DC}} = 627\\text{ V}$, $I_{mp} = 13{,}16\\text{ A}$), $L = 45\\text{ m}$, $S = 4\\text{ mm}^2$:
$\\Delta U = (2 \\cdot 45 \\cdot 13{,}16 \\cdot 0{,}020)/4 = 5{,}92\\text{ V} \\Rightarrow \\Delta U\\% = \\mathbf{0{,}94\\%} < 2\\%$ (a’lo!).
""",
            "ru": """## 7.1. Солнечный кабель, защита и заземление
На стороне DC применяется только кабель **H1Z2Z2-K / PV1-F (IEC 62930, 1500 В DC, UV)** сечением 4–6 мм². Допустимое падение напряжения: **DC ≤ 2%**, **AC ≤ 3%**, суммарно ≤ 5%: $\\Delta U = 2 L I \\rho / S$ ($\\rho_{\\text{Cu}} \\approx 0{,}020$).
На DC нельзя ставить обычный AC-автомат (дуга не гаснет). Используют предохранители **gPV** ($1{,}5 I_{sc} \\le I_n \\le I_{\\text{max\\_fuse}}$), **DC SPD** ($U_c \\ge 1{,}15 V_{oc}(T_{\\min})$) и контур заземления PE с сопротивлением **$R \\le 4\\;\\Omega$**.""",
            "en": """## 7.1. PV Cables, Protection, and Grounding
DC wiring requires double-insulated UV-resistant **H1Z2Z2-K / PV1-F (IEC 62930, 1500 V DC)** tinned copper cable (4–6 mm²). Voltage drop limits: **DC ≤ 2%**, **AC ≤ 3%**, total ≤ 5%: $\\Delta U = 2 L I \\rho / S$ ($\\rho_{\\text{Cu}} \\approx 0.020$).
Never use standard AC breakers on DC circuits (DC arcs do not self-extinguish). Use **gPV fuses** ($1.5 I_{sc} \\le I_n \\le I_{\\text{max\\_fuse}}$), **DC SPD Type II** ($U_c \\ge 1.15 V_{oc}(T_{\\min})$), and protective earthing **$R \\le 4\\;\\Omega$**.""",
        },
        "quiz_data": [
            _q(
                "s7_q1",
                "Nima uchun quyosh stansiyasining DC qismiga oddiy maishiy AC avtomat qo‘yish qat’iyan taqiqlanadi?",
                "Почему категорически запрещено ставить обычный бытовой AC-автомат в DC-цепь солнечной станции?",
                "Why is it strictly forbidden to install a standard AC breaker in a PV DC circuit?",
                ["AC avtomat qimmatroq bo‘lgani uchun", "Doimiy tok (DC) nol nuqtadan o‘tmagani uchun elektr yoyi o‘chmay yonib yong‘in chiqaradi", "AC avtomat tokni o‘tkazmaydi", "Faqat dizayn sababli"],
                ["AC-автомат дороже", "Постоянный ток не проходит через ноль, дуга не гаснет и вызывает пожар", "AC-автомат не пропускает ток", "Только по эстетике"],
                ["AC breakers cost more", "DC never crosses zero, so the electric arc sustains and causes fire", "AC breakers block DC current", "Cosmetic reasons only"],
                1,
                "DC tokda nol nuqta bo‘lmagani uchun yoy o‘chmaydi — maxsus yoy o‘chiruvchi DC uzgich va gPV saqlagich shart.",
                "У DC нет перехода через ноль, поэтому дуга не гаснет — нужны специальные DC-выключатели и gPV предохранители.",
                "DC has no zero-crossing to extinguish an arc, requiring DC-rated switches and gPV fuses.",
            ),
            _q(
                "s7_q2",
                "PUE va IEC 60364-7-712 bo‘yicha DC va AC qismlarda ruxsat etilgan maksimal kuchlanish tushishi qancha?",
                "Каково предельно допустимое падение напряжения на участках DC и AC по ПУЭ и IEC 60364-7-712?",
                "What are the maximum allowable voltage drops on the DC and AC sides per PUE and IEC 60364-7-712?",
                ["DC ≤ 5%, AC ≤ 5%", "DC ≤ 2%, AC ≤ 3% (jami ≤ 5%)", "DC ≤ 10%, AC ≤ 10%", "DC ≤ 0,1%, AC ≤ 0,5%"],
                ["DC ≤ 5%, AC ≤ 5%", "DC ≤ 2%, AC ≤ 3% (всего ≤ 5%)", "DC ≤ 10%, AC ≤ 10%", "DC ≤ 0,1%, AC ≤ 0,5%"],
                ["DC ≤ 5%, AC ≤ 5%", "DC ≤ 2%, AC ≤ 3% (total ≤ 5%)", "DC ≤ 10%, AC ≤ 10%", "DC ≤ 0.1%, AC ≤ 0.5%"],
                1,
                "Me’yor: DC qismda ≤ 2% (eng yaxshisi ≤ 1%), AC qismda ≤ 3%, jami tizimda ≤ 5%.",
                "Норма: DC ≤ 2% (оптимально ≤ 1%), AC ≤ 3%, суммарно ≤ 5%.",
                "Limits: DC ≤ 2% (ideally ≤ 1%), AC ≤ 3%, combined ≤ 5%.",
            ),
            _q(
                "s7_q3",
                "DC SPD (chaqmoqdan himoya) ishchi kuchlanishi U_c qishki maksimal kuchlanishga nisbatan qanday tanlanadi?",
                "Как выбирается рабочее напряжение U_c для DC SPD (УЗИП) относительно зимнего Voc(T_min)?",
                "How is the DC SPD maximum continuous voltage U_c sized relative to winter Voc(T_min)?",
                ["U_c ≥ 0,8 · Voc(T_min)", "U_c ≥ 1,15 · Voc(T_min)", "U_c = Vmp(25 °C)", "U_c = 220 V"],
                ["U_c ≥ 0,8 · Voc(T_min)", "U_c ≥ 1,15 · Voc(T_min)", "U_c = Vmp(25 °C)", "U_c = 220 В"],
                ["U_c ≥ 0.8 × Voc(T_min)", "U_c ≥ 1.15 × Voc(T_min)", "U_c = Vmp(25 °C)", "U_c = 220 V"],
                1,
                "IEC 61643-31 bo‘yicha DC SPD kuchlanishi U_c ≥ 1,15 · Voc(T_min) bo‘lishi shart.",
                "По IEC 61643-31 требуется U_c ≥ 1,15 · Voc(T_min).",
                "Per IEC 61643-31, DC SPD voltage must satisfy U_c ≥ 1.15 × Voc(T_min).",
            ),
            _q(
                "s7_q4",
                "O‘zbekiston PUE talabiga ko‘ra FES yerga ulash konturi qarshiligi (R_PE) necha Omdan oshmasligi kerak?",
                "Какое максимальное сопротивление контура заземления (R_PE) допускается для ФЭС по ПУЭ?",
                "What is the maximum allowable earthing resistance (R_PE) for a PV plant under PUE?",
                ["R ≤ 4 Ω", "R ≤ 15 Ω", "R ≤ 30 Ω", "R ≤ 100 Ω"],
                ["R ≤ 4 Ом", "R ≤ 15 Ом", "R ≤ 30 Ом", "R ≤ 100 Ом"],
                ["R ≤ 4 Ω", "R ≤ 15 Ω", "R ≤ 30 Ω", "R ≤ 100 Ω"],
                0,
                "PUE bo‘yicha yerga ulash qarshiligi R ≤ 4 Ω bo‘lishi majburiy.",
                "По требованиям ПУЭ сопротивление заземления должно быть R ≤ 4 Ом.",
                "PUE mandates protective grounding resistance R ≤ 4 Ω.",
            ),
            _q(
                "s7_q5",
                "16 panelli stringda qishki Voc(−15 °C) = 886,6 V. Qaysi DC SPD kuchlanishi to‘g‘ri tanlangan?",
                "Для стринга из 16 панелей зимнее Voc(−15 °C) = 886,6 В. Какой DC SPD выбран правильно?",
                "A 16-panel string has winter Voc(−15 °C) = 886.6 V. Which DC SPD rating is compliant?",
                ["600 V DC SPD", "800 V DC SPD", "1000 V DC SPD", "1100 V yoki 1200 V DC Type II SPD"],
                ["600 В DC SPD", "800 В DC SPD", "1000 В DC SPD", "1100 В или 1200 В DC Type II SPD"],
                ["600 V DC SPD", "800 V DC SPD", "1000 V DC SPD", "1100 V or 1200 V DC Type II SPD"],
                3,
                "1,15 · 886,6 = 1 019,6 V → 1000 V yetmaydi, 1100 V yoki 1200 V DC Type II SPD shart!",
                "1,15 · 886,6 = 1 019,6 В → 1000 В недостаточно, нужен 1100 В или 1200 В DC Type II.",
                "1.15 × 886.6 = 1,019.6 V → 1000 V is insufficient; 1100 V or 1200 V DC Type II SPD is required.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 8
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 8,
        "title_i18n": {
            "uz": "8-dars. O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa ulash",
            "ru": "Урок 8. Законодательство Узбекистана по ФЭС, тарифы, налоговые льготы и подключение к сети",
            "en": "Lesson 8. Uzbekistan PV Legislation, Tariffs, Tax Incentives, and Grid Connection",
        },
        "content_i18n": {
            "uz": """## 8.1. «Quyoshli xonadon» va elektr sotish qoidalari (PQ-57, VMQ-247, VMQ-243)
- **Jismoniy shaxslar («Quyoshli xonadon», VMQ-247)**: O‘z ehtiyojidan ortiqcha HET tarmog‘iga uzatilgan har **1 kVt·soat** uchun davlat byudjetidan **1 000 so‘m** subsidiya to‘lanadi (Soliq ilovasi orqali karta hisobiga, daromad solig‘idan ozod).
- **Yuridik shaxslar**: Ortiqcha elektrni tarmoqqa sotganda II tarif guruhining **80%** ini oladi. **VMQ-243 (01.06.2026)** bo‘yicha II guruh tarifi **1 100 so‘m/kVt·soat** bo‘lgani uchun sotish narxi **880 so‘m/kVt·soat** (shartnoma kamida 10 yil).
- **Aholi (III guruh) tabaqalangan tariflari**: 650 / 900 / 1 100 / 1 600 / 1 900 / 2 200 so‘m/kVt·soat.

## 8.2. Soliq imtiyozlari (O‘RQ-1014 qonuni)
- **3 yil** mol-mulk va yer solig‘idan ozod etish (100 kW gacha bo‘lgan qurilmalar uchun — o‘rnatilgan qismiga).
- **10 yil** mol-mulk va yer solig‘idan ozod etish — agar FES quvvatining kamida **25%** iga teng BESS bilan birga o‘rnatilsa!

## 8.3. Tarmoqqa ulash va 40% transformator chegarasi (VMQ-610 / VMQ-555)
- **$\\le 20\\text{ kW}$**: Soddalashtirilgan tartib (loyiha va «O‘zenergoinspeksiya» xulosasi talab etilmaydi).
- **$> 20\\text{ kW}$**: Loyiha, texnik shart va sinov protokoli; **$\\ge 300\\text{ kW}$** Energetika vazirligi ro‘yxatiga kiradi.
- **Transformator chegarasi (40% qoida)**:

$$P_{\\text{FES}\\_\\max} \\le S_{\\text{tr}} \\cdot \\cos\\varphi \\cdot 0{,}40$$

Masalan, $S_{\\text{tr}} = 630\\text{ kVA}$ ($\\cos\\varphi = 0{,}92$) transformatorga jami maksimal $630 \\cdot 0{,}92 \\cdot 0{,}40 = \\mathbf{231{,}8\\text{ kW}}$ FES ulanishi mumkin (aks holda tarmoq kuchlanishi 253 V dan oshib invertorlar o‘chib qoladi).
""",
            "ru": """## 8.1. Законодательство Узбекистана по ФЭС
- **«Солнечный дом» (ПП-57, ПКМ-247)**: физлица получают **1 000 сум/кВт·ч** (без НДФЛ через приложение Soliq) за излишки, отданные в сеть.
- **Юридические лица (ПКМ-243 от 01.06.2026)**: тариф II группы — **1 100 сум/кВт·ч**, продажа излишков — 80% (**880 сум/кВт·ч**, договор от 10 лет).
- **Налоговые льготы (ЗРУ-1014)**: 3 года освобождения от налога на имущество и землю (до 100 кВт), и **10 лет** — при установке с BESS ≥ 25% от мощности ФЭС.
- **Подключение (ПКМ-610/555)**: до 20 кВт — упрощённо; предел на трансформатор 6–10/0,4 кВ: $P_{\\text{ФЭС}\\_\\max} \\le S_{\\text{тр}} \\cdot \\cos\\varphi \\cdot 0{,}40$.""",
            "en": """## 8.1. Uzbekistan Solar Policy, Tariffs & Grid Connection
- **«Quyoshli xonadon» (PQ-57, VMQ-247)**: Residential excess exported to the grid earns **1,000 UZS/kWh** tax-free via the Soliq app.
- **Commercial entities (VMQ-243, June 1, 2026)**: Group II tariff is **1,100 UZS/kWh**; excess grid export pays 80% (**880 UZS/kWh**, ≥10-year contract).
- **Tax exemptions (O‘RQ-1014)**: 3-year property & land tax exemption (up to 100 kW), extended to **10 years** when paired with BESS ≥ 25% of PV capacity.
- **Grid limits (VMQ-610/555)**: Simplified connection for ≤20 kW; distribution transformer cap: $P_{\\text{PV}\\_\\max} \\le S_{\\text{tr}} \\cdot \\cos\\varphi \\cdot 0.40$.""",
        },
        "quiz_data": [
            _q(
                "s8_q1",
                "«Quyoshli xonadon» dasturi (VMQ-247) bo‘yicha aholi tarmoqqa uzatgan har 1 kVt·soat ortiqcha elektr uchun qancha subsidiya oladi?",
                "Какую субсидию получают физлица за каждый 1 кВт·ч излишков по программе «Солнечный дом» (ПКМ-247)?",
                "How much subsidy do households receive per kWh exported under the «Quyoshli xonadon» program (VMQ-247)?",
                ["450 so‘m", "880 so‘m", "1 000 so‘m (soliqsiz)", "1 500 so‘m"],
                ["450 сум", "880 сум", "1 000 сум (без налога)", "1 500 сум"],
                ["450 UZS", "880 UZS", "1,000 UZS (tax-free)", "1,500 UZS"],
                2,
                "Aholi har 1 kVt·soat ortiqcha elektr uchun 1 000 so‘m soliqsiz subsidiya oladi (Soliq ilovasi orqali).",
                "Физлица получают 1 000 сум/кВт·ч без подоходного налога через приложение Soliq.",
                "Households receive 1,000 UZS/kWh tax-free via the Soliq mobile app.",
            ),
            _q(
                "s8_q2",
                "VMQ-243 (01.06.2026) bo‘yicha yuridik shaxslar ortiqcha elektrni tarmoqqa necha so‘mdan sotadilar (II guruh 1 100 so‘mning 80%)?",
                "По какой цене юрлица продают излишки в сеть по ПКМ-243 (80% от тарифа II группы 1 100 сум)?",
                "At what price do commercial entities sell excess solar power to the grid under VMQ-243 (80% of 1,100 UZS)?",
                ["650 so‘m/kVt·soat", "880 so‘m/kVt·soat", "1 000 so‘m/kVt·soat", "1 100 so‘m/kVt·soat"],
                ["650 сум/кВт·ч", "880 сум/кВт·ч", "1 000 сум/кВт·ч", "1 100 сум/кВт·ч"],
                ["650 UZS/kWh", "880 UZS/kWh", "1,000 UZS/kWh", "1,100 UZS/kWh"],
                1,
                "1 100 · 0,80 = 880 so‘m/kVt·soat (kamida 10 yillik shartnoma bilan).",
                "1 100 · 0,80 = 880 сум/кВт·ч (договор минимум на 10 лет).",
                "1,100 × 0.80 = 880 UZS/kWh with a minimum 10-year contract.",
            ),
            _q(
                "s8_q3",
                "O‘RQ-1014 qonuniga ko‘ra 10 yillik mol-mulk va yer solig‘i imtiyozini olish uchun 100 kW FES yoniga kamida qancha BESS o‘rnatish kerak?",
                "Какой минимальной мощности BESS нужна к 100 кВт ФЭС для получения 10-летней налоговой льготы по ЗРУ-1014?",
                "Under O‘RQ-1014, what minimum BESS capacity must pair with a 100 kW PV plant for the 10-year tax exemption?",
                ["10 kW (10%)", "25 kW (25%)", "50 kW (50%)", "100 kW (100%)"],
                ["10 кВт (10%)", "25 кВт (25%)", "50 кВт (50%)", "100 кВт (100%)"],
                ["10 kW (10%)", "25 kW (25%)", "50 kW (50%)", "100 kW (100%)"],
                1,
                "O‘RQ-1014 bo‘yicha kamida 25% quvvatga teng BESS (100 kW uchun ≥ 25 kW) 10 yillik soliq imtiyozini beradi.",
                "По ЗРУ-1014 требуется BESS мощностью не менее 25% от ФЭС (≥ 25 кВт для 100 кВт).",
                "O‘RQ-1014 requires BESS of at least 25% of PV capacity (≥ 25 kW for 100 kW PV).",
            ),
            _q(
                "s8_q4",
                "Qaysi quvvatgacha bo‘lgan FES lar uchun loyiha va «O‘zenergoinspeksiya» xulosasi talab etilmaydi?",
                "До какой мощности ФЭС не требуются проект и заключение «Узэнергоинспекции»?",
                "Up to what PV capacity are project documentation and Uzenergoinspeksiya approval waived?",
                ["≤ 5 kW", "≤ 20 kW", "≤ 100 kW", "≤ 300 kW"],
                ["≤ 5 кВт", "≤ 20 кВт", "≤ 100 кВт", "≤ 300 кВт"],
                ["≤ 5 kW", "≤ 20 kW", "≤ 100 kW", "≤ 300 kW"],
                1,
                "20 kW gacha bo‘lgan FES lar soddalashtirilgan tartibda ulanadi.",
                "ФЭС мощностью до 20 кВт подключаются в упрощённом порядке.",
                "PV installations up to 20 kW qualify for simplified grid connection.",
            ),
            _q(
                "s8_q5",
                "630 kVA (cos φ = 0,92) transformatorga 40% qoida bo‘yicha jami maksimal qancha kW FES ulash mumkin?",
                "Какую максимальную суммарную мощность ФЭС можно подключить к трансформатору 630 кВА (cos φ = 0,92) по правилу 40%?",
                "What is the maximum total PV capacity allowed on a 630 kVA (cos φ = 0.92) transformer under the 40% rule?",
                ["120,0 kW", "231,8 kW", "350,0 kW", "580,0 kW"],
                ["120,0 кВт", "231,8 кВт", "350,0 кВт", "580,0 кВт"],
                ["120.0 kW", "231.8 kW", "350.0 kW", "580.0 kW"],
                1,
                "P_FES_max = 630 · 0,92 · 0,40 = 231,8 kW.",
                "P_ФЭС_max = 630 · 0,92 · 0,40 = 231,8 кВт.",
                "P_PV_max = 630 × 0.92 × 0.40 = 231.8 kW.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 9
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 9,
        "title_i18n": {
            "uz": "9-dars. FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE)",
            "ru": "Урок 9. Проектирование ФЭС, PVsyst, коэффициент PR и экономическая оценка (LCOE)",
            "en": "Lesson 9. PV System Design, PVsyst, Performance Ratio (PR), and Economics (LCOE)",
        },
        "content_i18n": {
            "uz": """## 9.1. FES loyihalashning 5 ta izchil bosqichi
1. **Obyektni o‘rganish (Site Survey)**: 12 oylik iste’mol grafigi, tom/yer o‘lchami, mustahkamlik (ShNQ 2.01.07), soya va TP/shchit.
2. **Dastlabki quvvat va uskuna tanlash**: TOPCon panel, invertor (DC/AC 120–130%), stringlar va BESS.
3. **Kompyuter simulyatsiyasi (PVsyst / PV*SOL / Global Solar Atlas)**: Solargis/Meteonorm/NASA POWER, 3D soya modeli va yo‘qotishlar balansi.
4. **Ishchi loyiha va TZ**: Bir chiziqli elektr sxema (SLD), AutoCAD joylashuv, kabellar va himoya hisobi.
5. **Texnik-iqtisodiy asoslash (TEA)**: CAPEX, OPEX, oddiy o‘zini oqlash (**SPB**) va elektr tannarxi (**LCOE**).

## 9.2. Unumdorlik koeffitsiyenti (PR) va P50 / P75 / P90
$$\\text{PR} = \\frac{E_{\\text{AC}}}{P_{\\text{nom}} \\cdot (H_{\\text{POA}} / 1)} \\cdot 100\\%, \\qquad \\text{LCOE} = \\frac{\\text{CAPEX} + \\sum \\text{OPEX}}{\\sum E_{\\text{AC}}}, \\qquad \\text{SPB} = \\frac{\\text{CAPEX}}{F_{\\text{yil}}}$$

- **PR baholash (O‘zbekiston iqlimi, O‘z DSt/IEC 62446-1 va ShNQ 2.04.15-23)**:
  - **80–85%**: A’lo / Yaxshi
  - **75–80%**: Me’yoriy (Normal)
  - **65–75%**: Pasaygan (chang, soya yoki *clipping*)
  - **< 65%**: Nosozlik! (uzilgan string, kuygan saqlagich yoki tarmoq kuchlanishi oshishi)
- **Ehtimollik prognozlari (PVsyst)**: **P50** — o‘rtacha prognoz; **P75 ≈ 0,96·P50** — konservativ; **P90 ≈ 0,91·P50** — bank va investorlar uchun 90% ishonchli minimal prognoz.

### Amaliy masala
100 kWp FES (CAPEX = 600 mln so‘m, OPEX = 10 mln so‘m/yil) yiliga $155\\,000\\text{ kVt}\\cdot\\text{soat}$ beradi (tarif 1 100 so‘m): yalpi tejam 170,5 mln, sof foyda $F_{\\text{yil}} = 160{,}5\\text{ mln so‘m/yil}$, $\\text{SPB} = 600 / 160{,}5 \\approx \\mathbf{3{,}74\\text{ yil}}$; 20 yillik $\\text{LCOE} \\approx \\mathbf{270\\text{ so‘m/kVt}\\cdot\\text{soat}}$ (tarmoq tarifidan 4 barobar arzon!).
""",
            "ru": """## 9.1. Проектирование, PVsyst, PR и LCOE
Этапы: Site Survey → выбор оборудования → симуляция PVsyst → рабочий проект (SLD) → ТЭО.
**Performance Ratio (PR)**: $\\text{PR} = E_{\\text{AC}} / (P_{\\text{ном}} \\cdot H_{\\text{POA}}) \\cdot 100\\%$. В Узбекистане 75–85% — норма/отлично, <65% — неисправность. Для банков рассчитываются **P50**, **P75 ≈ 0,96·P50** и **P90 ≈ 0,91·P50**. Окупаемость промышленной On-Grid ФЭС в Узбекистане — **3,5–4,5 года**, а 20-летний **LCOE ≈ 270 сум/кВт·ч**.""",
            "en": """## 9.1. PV Design, PVsyst, Performance Ratio, and LCOE
Five stages: Site Survey → Equipment Sizing → PVsyst Simulation → Working Design (SLD) → Feasibility (TEA).
**Performance Ratio**: $\\text{PR} = E_{\\text{AC}} / (P_{\\text{nom}} \\cdot H_{\\text{POA}}) \\cdot 100\\%$ (75–85% normal/good in Uzbekistan; <65% indicates a fault). Bankable PVsyst probabilities: **P50**, **P75 ≈ 0.96·P50**, **P90 ≈ 0.91·P50**. Typical commercial On-Grid SPB is **3.5–4.5 years** with 20-year **LCOE ≈ 270 UZS/kWh**.""",
        },
        "quiz_data": [
            _q(
                "s9_q1",
                "100 kWp FES bir yilda E_AC = 156 000 kVt·soat elektr berdi, H_POA = 1 950 kVt·soat/m². PR koeffitsiyenti qancha?",
                "ФЭС 100 кВтp выработала 156 000 кВт·ч за год при H_POA = 1 950 кВт·ч/м². Чему равен PR?",
                "A 100 kWp PV plant generated 156,000 kWh with H_POA = 1,950 kWh/m². What is its PR?",
                ["65,0%", "72,5%", "80,0%", "91,0%"],
                ["65,0%", "72,5%", "80,0%", "91,0%"],
                ["65.0%", "72.5%", "80.0%", "91.0%"],
                2,
                "Ideal generatsiya = 100 · 1 950 = 195 000 kVt·soat; PR = (156 000 / 195 000) · 100% = 80,0%.",
                "Идеальная выработка = 195 000 кВт·ч; PR = (156 000 / 195 000) · 100% = 80,0%.",
                "Ideal yield = 195,000 kWh; PR = (156,000 / 195,000) × 100% = 80.0%.",
            ),
            _q(
                "s9_q2",
                "O‘zbekiston iqlimida stansiyaning PR ko‘rsatkichi 65% dan pastga tushsa, bu nimani anglatadi?",
                "О чём свидетельствует падение PR солнечной станции ниже 65% в климате Узбекистана?",
                "What does a Performance Ratio (PR) below 65% indicate in Uzbekistan's climate?",
                ["A’lo ishlash", "Me’yoriy holat", "Nosozlik (uzilgan string, kuygan saqlagich yoki tarmoq kuchlanishi oshishi)", "Kafolat muddati tugagani"],
                ["Отличная работа", "Нормальный режим", "Неисправность (обрыв стринга, сгоревший предохранитель или перенапряжение сети)", "Окончание гарантии"],
                ["Excellent operation", "Normal performance", "Fault (open string, blown fuse, or grid overvoltage tripping)", "Warranty expiration"],
                2,
                "PR < 65% jiddiy texnik nosozlik belgisidir va zudlik bilan diagnostika talab qiladi.",
                "PR < 65% указывает на серьёзную неисправность и требует немедленной диагностики.",
                "PR < 65% signals a serious technical fault requiring immediate inspection.",
            ),
            _q(
                "s9_q3",
                "PVsyst hisobotida bank va investorlar uchun eng noqulay yilda ham 90% ishonch bilan kafolatlanadigan minimal generatsiya qaysi ko‘rsatkich?",
                "Какой показатель PVsyst отражает минимальную выработку с 90% вероятностью для банков и инвесторов?",
                "Which PVsyst probability metric represents the 90%-confidence bankable minimum annual yield?",
                ["P10", "P50", "P75", "P90 (≈ 0,91 · P50)"],
                ["P10", "P50", "P75", "P90 (≈ 0,91 · P50)"],
                ["P10", "P50", "P75", "P90 (≈ 0.91 · P50)"],
                3,
                "P90 (≈ 0,91 · P50) — bank kreditlari uchun eng konservativ va ishonchli minimal prognoz.",
                "P90 (≈ 0,91 · P50) используется банками для оценки гарантированного минимума выработки.",
                "P90 (≈ 0.91 × P50) is the conservative minimum yield banks rely on for project financing.",
            ),
            _q(
                "s9_q4",
                "LCOE (Levelized Cost of Electricity) nimani ifodalaydi?",
                "Что показывает показатель LCOE (нормированная стоимость электроэнергии)?",
                "What does LCOE (Levelized Cost of Electricity) represent?",
                ["Stansiyaning faqat 1-yilgi narxi", "Butun xizmat muddati davomida ishlab chiqarilgan 1 kVt·soat elektr energiyasining o‘rtacha tannarxi", "Invertor FIK qiymati", "Yerga ulash qarshiligi"],
                ["Стоимость станции за 1 год", "Средняя себестоимость 1 кВт·ч электроэнергии за весь срок службы станции", "КПД инвертора", "Сопротивление заземления"],
                ["First-year equipment cost only", "Average lifecycle cost per kWh generated over the plant's lifetime", "Inverter efficiency", "Grounding resistance"],
                1,
                "LCOE = (CAPEX + ΣOPEX) / ΣE_AC — butun xizmat muddati bo‘yicha 1 kVt·soat elektr tannarxi.",
                "LCOE = (CAPEX + ΣOPEX) / ΣE_AC — полная себестоимость 1 кВт·ч за весь срок службы.",
                "LCOE = (CAPEX + ΣOPEX) / ΣE_AC measures the lifetime cost per kWh produced.",
            ),
            _q(
                "s9_q5",
                "CAPEX = 600 mln so‘m va yillik sof foyda F_yil = 160,5 mln so‘m bo‘lsa, oddiy o‘zini oqlash muddati (SPB) qancha?",
                "При CAPEX = 600 млн сум и чистой годовой выгоде 160,5 млн сум чему равен простой срок окупаемости (SPB)?",
                "With CAPEX = 600M UZS and annual net savings of 160.5M UZS, what is the simple payback period (SPB)?",
                ["1,5 yil", "3,74 yil (3 yil 9 oy)", "6,2 yil", "10,0 yil"],
                ["1,5 года", "3,74 года (3 года 9 месяцев)", "6,2 года", "10,0 лет"],
                ["1.5 years", "3.74 years (3 yr 9 mo)", "6.2 years", "10.0 years"],
                1,
                "SPB = 600 / 160,5 ≈ 3,74 yil.",
                "SPB = 600 / 160,5 ≈ 3,74 года.",
                "SPB = 600 / 160.5 ≈ 3.74 years.",
            ),
        ],
    },
    # ──────────────────────────────────────────────────────────────────────────
    # LESSON 10
    # ──────────────────────────────────────────────────────────────────────────
    {
        "order_index": 10,
        "title_i18n": {
            "uz": "10-dars. FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va xavfsizlik",
            "ru": "Урок 10. Пусконаладка ФЭС (IEC 62446-1), техобслуживание (O&M) и электробезопасность",
            "en": "Lesson 10. PV Commissioning (IEC 62446-1), O&M Maintenance, and Electrical Safety",
        },
        "content_i18n": {
            "uz": """## 10.1. Ishga tushirishdan oldingi 5 ta majburiy sinov (O‘z DSt/IEC 62446-1:2021)
1. **Vizual tekshiruv**: Yoriqlar yo‘qligi, MC4 ulagichlar zichligi (turli markadagi MC4 larni aralashtirmaslik!), UV himoya va ogohlantirish belgilari.
2. **Yerga ulash qarshiligi ($R_{\\text{PE}}$)**: Me’yor **$R \\le 4\\;\\Omega$**.
3. **Qutblilik va salt yurish kuchlanishi ($V_{oc}$)**: Bir xil stringlar kuchlanishi o‘rtasidagi farq **$\\le 5\\%$** bo‘lishi shart.
4. **Izolyatsiya qarshiligi ($R_{\\text{iso}}$)**: Megohmmetr bilan DC kabellar izolyatsiyasi o‘lchanadi — me’yor **$R_{\\text{iso}} > 1\\text{ M}\\Omega$**.
5. **Ishchi tok va termografiya (Teplovizor)**: String toklari hamda *hot-spot* / bo‘sh klemmalar tekshiriladi.

## 10.2. Panellarni xavfsiz yuvish qoidalari (O&M)
Yuvilmagan panellar O‘zbekiston changli iqlimida **10–25%** energiya yo‘qotadi, lekin noto‘g‘ri yuvish oynani darz ketkazadi:
- **Vaqt va harorat**: Faqat erta tong yoki kechqurun; suv va panel harorat farqi **$\\Delta T \\le 10\\,^\\circ\\text{C}$** (qizigan $+65\\,^\\circ\\text{C}$ panelga sovuq suv *termoshok* beradi!).
- **Suv sifati**: Yumshoq/toza suv, **$\\text{pH} = 6{,}5\\text{–}8{,}5$**.
- **Suv bosimi**: **$\\le 0{,}7\\text{ MPa}$ (7 bar)** — kuchli Karcher bosimi mikro-yoriqlar hosil qiladi.
- **Asbob-uskuna**: Yumshoq neylon cho‘tka va rezina sidirgich (abraziv kukun antirefleks qoplamani qirib tashlaydi).

## 10.3. Ko‘p uchraydigan nosozliklar va elektr xavfsizligi
FES uzilishlarining 80% i 3 sababga bog‘liq: (1) tarmoq kuchlanishi oshishi (masalan, Deye F41/F45), (2) DC izolyatsiya xatosi (F24 — namlangan ulagich/kabel), (3) **bo‘sh tortilgan MC4 ulagichlar va DC klemmalar** — yong‘inlarning 1-raqamli sababchisi!
**Oltin xavfsizlik qoidasi**: Quyosh panelini «o‘chirib» bo‘lmaydi — quyosh tushib turganda DC kabellarda 600–1000 V bor! Yuklama ostida hech qachon MC4 uzmang: **avval AC avtomatni, keyin DC uzgichni o‘chiring**, so‘ng dielektrik qo‘lqop bilan ishlang.
""",
            "ru": """## 10.1. Пусконаладка (IEC 62446-1), мойка и безопасность
5 обязательных проверок перед пуском: визуальный осмотр (не смешивать разные бренды MC4!), $R_{\\text{PE}} \\le 4\\;\\Omega$, полярность и разброс $V_{oc}$ стрингов **$\\le 5\\%$**, сопротивление изоляции **$R_{\\text{iso}} > 1\\text{ МОм}$**, токи и тепловизор.
Правила мойки панелей: утром/вечером ($\\Delta T \\le 10\\,^\\circ\\text{C}$ — защита от термошока), pH 6,5–8,5, давление **$\\le 0{,}7\\text{ МПа}$ (7 бар)**, мягкая нейлоновая щётка. При отключении: **сначала AC-автомат, затем DC-выключатель** — никогда не разъединяйте MC4 под нагрузкой!""",
            "en": """## 10.1. Commissioning (IEC 62446-1), O&M Cleaning, and Safety
Five mandatory commissioning tests: visual/MC4 check (never cross-mate different MC4 brands), $R_{\\text{PE}} \\le 4\\;\\Omega$, polarity & string $V_{oc}$ deviation **$\\le 5\\%$**, insulation resistance **$R_{\\text{iso}} > 1\\text{ M}\\Omega$**, and operating current + thermal imaging.
Safe cleaning rules: cool hours only ($\\Delta T \\le 10\\,^\\circ\\text{C}$ to prevent thermal shock), pH 6.5–8.5, pressure **$\\le 0.7\\text{ MPa}$ (7 bar)**, soft nylon brush. Safe shutdown sequence: **AC breaker first, then DC isolator** — never disconnect MC4 under load!""",
        },
        "quiz_data": [
            _q(
                "s10_q1",
                "O‘z DSt/IEC 62446-1:2021 bo‘yicha DC kabellar izolyatsiya qarshiligi (R_iso) kamida qancha bo‘lishi shart?",
                "Каким должно быть минимальное сопротивление изоляции DC-кабелей (R_iso) по IEC 62446-1:2021?",
                "What is the minimum required DC insulation resistance (R_iso) per IEC 62446-1:2021?",
                ["> 4 Ω", "> 100 kΩ", "> 1 MΩ", "> 100 MΩ"],
                ["> 4 Ом", "> 100 кОм", "> 1 МОм", "> 100 МОм"],
                ["> 4 Ω", "> 100 kΩ", "> 1 MΩ", "> 100 MΩ"],
                2,
                "Megohmmetr bilan o‘lchanganda R_iso > 1 MΩ bo‘lishi shart; past chiqsa kabel shikastlangan yoki namlangan.",
                "По стандарту R_iso должно превышать 1 МОм; ниже — повреждение или влага в кабеле.",
                "IEC 62446-1 requires R_iso > 1 MΩ; lower readings indicate damaged or wet DC insulation.",
            ),
            _q(
                "s10_q2",
                "Panellarni yuvishda ruxsat etilgan maksimal suv bosimi va harorat farqi (ΔT) qancha?",
                "Каковы предельно допустимое давление воды и перепад температур (ΔT) при мойке панелей?",
                "What are the maximum allowable water pressure and temperature difference (ΔT) when washing PV panels?",
                ["≤ 2,0 MPa, ΔT ≤ 30 °C", "≤ 0,7 MPa (7 bar), ΔT ≤ 10 °C", "≤ 5,0 MPa, farqi yo‘q", "≤ 0,1 MPa, ΔT ≤ 50 °C"],
                ["≤ 2,0 МПа, ΔT ≤ 30 °C", "≤ 0,7 МПа (7 бар), ΔT ≤ 10 °C", "≤ 5,0 МПа, не важно", "≤ 0,1 МПа, ΔT ≤ 50 °C"],
                ["≤ 2.0 MPa, ΔT ≤ 30 °C", "≤ 0.7 MPa (7 bar), ΔT ≤ 10 °C", "≤ 5.0 MPa, any ΔT", "≤ 0.1 MPa, ΔT ≤ 50 °C"],
                1,
                "Bosim ≤ 0,7 MPa (mikro-yoriq bo‘lmasligi uchun) va ΔT ≤ 10 °C (termoshok oldini olish uchun) shart.",
                "Давление ≤ 0,7 МПа (защита от микротрещин) и ΔT ≤ 10 °C (защита от термошока стекла).",
                "Pressure ≤ 0.7 MPa prevents micro-cracks and ΔT ≤ 10 °C prevents glass thermal shock.",
            ),
            _q(
                "s10_q3",
                "FES larda yong‘in chiqishining eng ko‘p uchraydigan 1-raqamli texnik sababi nima?",
                "Какова причина №1 возникновения пожаров на солнечных электростанциях?",
                "What is the #1 most common technical cause of fires in PV installations?",
                ["Panellarning chang bosishi", "Bo‘sh tortilgan yoki sifatsiz MC4 ulagichlar va DC klemmalar", "Wi-Fi monitoring uzilishi", "Yomg‘ir yog‘ishi"],
                ["Запыление панелей", "Плохо затянутые или некачественные разъёмы MC4 и DC-клеммы", "Потеря Wi-Fi мониторинга", "Дождь"],
                ["Dust on panels", "Loose or poorly crimped/cross-mated MC4 connectors and DC terminals", "Wi-Fi outage", "Rain"],
                1,
                "Bo‘sh tortilgan yoki turli markadagi MC4 ulagichlar qizib, DC yoy hosil qiladi va yong‘inga olib keladi.",
                "Слабый контакт в MC4 и DC-клеммах вызывает перегрев, дугу и возгорание.",
                "Loose or cross-mated MC4 connectors overheat and initiate sustained DC arc fires.",
            ),
            _q(
                "s10_q4",
                "3 ta bir xil stringda Voc mos ravishda 762 V, 760 V va 712 V chiqdi. 3-stringda nima muammo bor?",
                "В трёх одинаковых стрингах измерено Voc: 762 В, 760 В и 712 В. В чём проблема 3-го стринга?",
                "Three identical strings measure Voc = 762 V, 760 V, and 712 V. What is wrong with String 3?",
                ["Hammasi normal", "Farq 6,6% (> 5%) — taxminan 1 ta panel ulanmay qolgan yoki ishdan chiqqan", "Invertor sozlamasi noto‘g‘ri", "Tarmoq chastotasi tushgan"],
                ["Всё в норме", "Отклонение 6,6% (> 5%) — не подключена или вышла из строя 1 панель", "Ошибка инвертора", "Упала частота сети"],
                ["All normal", "6.6% deviation (> 5%) — roughly 1 panel is bypassed/unconnected or failed", "Inverter setting error", "Grid frequency drop"],
                1,
                "762 − 712 = 50 V (bitta panel Voc ≈ 48–50 V; farq 6,6% > 5% me’yor).",
                "762 − 712 = 50 В (одна панель ≈ 48–50 В; отклонение 6,6% превышает норму 5%).",
                "762 − 712 = 50 V (~1 module Voc), a 6.6% deviation exceeding the 5% commissioning limit.",
            ),
            _q(
                "s10_q5",
                "FES da ta’mirlash ishlaridan oldin xavfsiz o‘chirish tartibi qanday bajariladi?",
                "Какова правильная последовательность безопасного отключения ФЭС перед обслуживанием?",
                "What is the safe shutdown sequence before servicing a PV system?",
                ["To‘g‘ridan-to‘g‘ri MC4 ulagichni uzish", "Avval AC avtomatni, keyin DC uzgichni o‘chirish", "Avval yerga ulashni uzish", "Faqat Wi-Fi ni o‘chirish"],
                ["Сразу разъединить MC4", "Сначала отключить AC-автомат, затем DC-выключатель", "Сначала отключить заземление", "Выключить Wi-Fi"],
                ["Unplug MC4 directly", "Switch off AC breaker first, then DC isolator", "Disconnect earthing first", "Turn off Wi-Fi only"],
                1,
                "Avval AC avtomat (yuklama uziladi), keyin DC uzgich o‘chiriladi — yuklama ostida MC4 uzish qat’iyan taqiqlanadi!",
                "Сначала AC-автомат (снятие нагрузки), затем DC-выключатель; разрывать MC4 под нагрузкой запрещено!",
                "Shut off AC breaker first to remove load, then open the DC isolator; never break MC4 under load.",
            ),
        ],
    },
]


# ──────────────────────────────────────────────────────────────────────────────
# 15-QUESTION COMPREHENSIVE FINAL EXAM (covering all 10 lessons)
# ──────────────────────────────────────────────────────────────────────────────
SOLAR_FINAL_EXAM: list[dict[str, Any]] = [
    _q(
        "sf_01",
        "FES loyihalashda panel yuzasiga tushadigan real jami nurlanish (to‘g‘ri + sochilgan + albedo) qaysi kattalik bilan o‘lchanadi?",
        "Какой показатель отражает реальную суммарную радиацию (прямую + рассеянную + альбедо) в плоскости панели?",
        "Which metric captures total incident solar irradiation (direct + diffuse + albedo) on the tilted panel plane?",
        ["GHI", "DNI", "DHI", "POA (H_POA)"],
        ["GHI", "DNI", "DHI", "POA (H_POA)"],
        ["GHI", "DNI", "DHI", "POA (H_POA)"],
        3,
        "FES generatsiya hisoblarida qiya panel tekisligiga tushadigan H_POA ishlatiladi.",
        "В расчётах выработки ФЭС используется радиация в плоскости панели H_POA.",
        "PV yield calculations always rely on Plane-of-Array irradiation (H_POA).",
        lesson_order=1,
    ),
    _q(
        "sf_02",
        "Samarqandda Y_sol = 1 585 kVt·soat/kWp·yil bo‘lgan hududda yillik 38 000 kVt·soat iste’molni qoplash uchun qancha quvvatli FES kerak?",
        "Какая мощность ФЭС нужна в Самарканде (Y_уд = 1 585 кВт·ч/кВтp·год) для покрытия 38 000 кВт·ч/год?",
        "What PV capacity is needed in Samarkand (Y_spec = 1,585 kWh/kWp·yr) to cover 38,000 kWh/yr?",
        ["12 kWp", "24–25 kWp", "40 kWp", "60 kWp"],
        ["12 кВтp", "24–25 кВтp", "40 кВтp", "60 кВтp"],
        ["12 kWp", "24–25 kWp", "40 kWp", "60 kWp"],
        1,
        "P_nom = 38 000 / 1 585 ≈ 23,97 kWp → amalda standart 25 kWp FES tanlanadi.",
        "P_ном = 38 000 / 1 585 ≈ 23,97 кВтp → выбирается стандартная 25 кВтp.",
        "P_nom = 38,000 / 1,585 ≈ 23.97 kWp → standard 25 kWp installation.",
        lesson_order=1,
    ),
    _q(
        "sf_03",
        "550 Wp quyosh paneli yuzasi 2,583 m² bo‘lsa, STC (1000 W/m²) sharoitida uning FIK (η) nechaga teng?",
        "Каков КПД (η) панели 550 Втp площадью 2,583 м² при стандартных условиях STC (1000 Вт/м²)?",
        "What is the STC efficiency (η) of a 550 Wp panel with an area of 2.583 m² at 1000 W/m²?",
        ["16,5%", "18,4%", "21,3%", "26,0%"],
        ["16,5%", "18,4%", "21,3%", "26,0%"],
        ["16.5%", "18.4%", "21.3%", "26.0%"],
        2,
        "η = 550 / (2,583 · 1000) · 100% = 21,3%.",
        "η = 550 / (2,583 · 1000) · 100% = 21,3%.",
        "η = 550 / (2.583 × 1000) × 100% = 21.3%.",
        lesson_order=2,
    ),
    _q(
        "sf_04",
        "600 Wp N-type TOPCon paneli (1-yil −1%, keyingi yillar −0,40%/yil) 25-yil oxirida boshlang‘ich quvvatining necha foizini saqlab qoladi?",
        "Сколько процентов начальной мощности сохранит панель N-type TOPCon (1-й год −1%, далее −0,40%/год) к концу 25-го года?",
        "What percentage of initial power does an N-type TOPCon panel (−1% Yr 1, −0.40%/yr thereafter) retain after 25 years?",
        ["78,0%", "84,8%", "89,4%", "95,0%"],
        ["78,0%", "84,8%", "89,4%", "95,0%"],
        ["78.0%", "84.8%", "89.4%", "95.0%"],
        2,
        "Jami pasayish = 1% + 24 · 0,40% = 10,6% → qoldiq 89,4% (536,4 W).",
        "Суммарная деградация = 1% + 24 · 0,40% = 10,6% → остаток 89,4%.",
        "Total degradation = 1% + 24 × 0.40% = 10.6% → 89.4% retained.",
        lesson_order=3,
    ),
    _q(
        "sf_05",
        "Tekis tomda uzunligi L = 2,28 m panel β = 30° (sin 30° = 0,5; cos 30° = 0,866) burchakda, 21-dekabr α = 20° (tan 20° = 0,364) uchun minimal qator qadami d qancha?",
        "Чему равен минимальный межрядный шаг d для панели L = 2,28 м (β = 30°, α = 20°, tan 20° = 0,364)?",
        "What is the minimum row pitch d for L = 2.28 m at β = 30° and winter sun α = 20° (tan 20° = 0.364)?",
        ["2,80 m", "3,95 m", "5,10 m", "7,40 m"],
        ["2,80 м", "3,95 м", "5,10 м", "7,40 м"],
        ["2.80 m", "3.95 m", "5.10 m", "7.40 m"],
        2,
        "h = 1,14 m; soya = 1,14/0,364 = 3,13 m; proyeksiya = 1,97 m; d = 1,97 + 3,13 = 5,10 m.",
        "h = 1,14 м; тень = 3,13 м; проекция = 1,97 м; d = 5,10 м.",
        "h = 1.14 m; shadow = 3.13 m; footprint = 1.97 m; pitch d = 5.10 m.",
        lesson_order=4,
    ),
    _q(
        "sf_06",
        "Bitta MPPT kirishiga parallel ulanadigan ikki string (10 panelli va 14 panelli) haqida qaysi fikr to‘g‘ri?",
        "Какое утверждение верно о параллельном подключении стрингов по 10 и 14 панелей на один MPPT-вход?",
        "Which statement is true about paralleling a 10-panel string and a 14-panel string into one MPPT input?",
        ["Muammosiz ishlaydi", "Taqiqlanadi — bitta MPPT dagi parallel stringlarda panellar soni va qiyaligi bir xil bo‘lishi shart", "Quvvat 20% ga ortadi", "Faqat yozda ruxsat etiladi"],
        ["Работает без проблем", "Запрещено — параллельные стринги на одном MPPT должны иметь одинаковое число панелей и наклон", "Мощность растёт на 20%", "Разрешено только летом"],
        ["Works fine", "Prohibited — parallel strings on one MPPT must have identical panel counts and tilt", "Boosts power by 20%", "Allowed in summer only"],
        1,
        "Kuchlanish farqi tufayli uzun string qisqa stringga teskari tok beradi va quvvat keskin yo‘qoladi.",
        "Из-за разницы напряжений возникают обратные токи и резкие потери мощности.",
        "Voltage mismatch causes backfeeding and severe power losses on a shared MPPT.",
        lesson_order=5,
    ),
    _q(
        "sf_07",
        "20 kW uch fazali invertorga 42 ta 585 Wp panel ulangan. DC/AC nisbati nechaga teng?",
        "К трёхфазному инвертору 20 кВт подключено 42 панели по 585 Втp. Чему равно соотношение DC/AC?",
        "A 20 kW 3-phase inverter has 42 × 585 Wp panels connected. What is the DC/AC ratio?",
        ["95%", "110%", "123%", "155%"],
        ["95%", "110%", "123%", "155%"],
        ["95%", "110%", "123%", "155%"],
        2,
        "42 · 585 W = 24,57 kWp; 24,57 / 20,0 = 1,2285 ≈ 123% (optimal 120–130% ichida).",
        "42 · 585 = 24,57 кВтp; 24,57 / 20,0 = 123% (в оптимальном диапазоне 120–130%).",
        "42 × 585 W = 24.57 kWp; 24.57 / 20 = 123% (optimal).",
        lesson_order=5,
    ),
    _q(
        "sf_08",
        "Tungi 12 kVt·soat iste’mol uchun 51,2 V LiFePO4 (DOD = 0,85, η = 0,92) tizimiga nechta standart 5,12 kVt·soat (100 Ah) modul kerak?",
        "Сколько модулей 5,12 кВт·ч (100 А·ч, 51,2 В, DOD 0,85, η 0,92) нужно для ночного потребления 12 кВт·ч?",
        "How many standard 5.12 kWh (100 Ah, 51.2 V, DOD 0.85, η 0.92) LiFePO4 modules cover 12 kWh nighttime load?",
        ["1 ta modul", "2 ta modul", "3 ta modul (300 Ah)", "6 ta modul"],
        ["1 модуль", "2 модуля", "3 модуля (300 А·ч)", "6 модулей"],
        ["1 module", "2 modules", "3 modules (300 Ah)", "6 modules"],
        2,
        "C = 12 000 / (51,2 · 0,85 · 0,92) ≈ 300 Ah → 300 / 100 = 3 ta 5,12 kVt·soat modul.",
        "C = 12 000 / (51,2 · 0,85 · 0,92) ≈ 300 А·ч → 3 модуля по 100 А·ч.",
        "C = 12,000 / (51.2 × 0.85 × 0.92) ≈ 300 Ah → 3 × 100 Ah modules.",
        lesson_order=6,
    ),
    _q(
        "sf_09",
        "15 panelli string (627 V, 13,16 A) invertordan 45 m uzoqda, 4 mm² mis quyosh kabeli (ρ = 0,020) ulangan. Kuchlanish tushishi ΔU% qancha?",
        "Стринг (627 В, 13,16 А) на расстоянии 45 м, медный кабель 4 мм² (ρ = 0,020). Чему равно падение напряжения ΔU%?",
        "A string (627 V, 13.16 A) is 45 m away via 4 mm² copper PV cable (ρ = 0.020). What is ΔU%?",
        ["0,94%", "2,40%", "3,80%", "5,92%"],
        ["0,94%", "2,40%", "3,80%", "5,92%"],
        ["0.94%", "2.40%", "3.80%", "5.92%"],
        0,
        "ΔU = (2 · 45 · 13,16 · 0,020) / 4 = 5,92 V; ΔU% = (5,92 / 627) · 100% = 0,94% (< 2% me’yor).",
        "ΔU = 5,92 В; ΔU% = (5,92 / 627) · 100% = 0,94% (< 2%).",
        "ΔU = 5.92 V; ΔU% = (5.92 / 627) × 100% = 0.94% (< 2% limit).",
        lesson_order=7,
    ),
    _q(
        "sf_10",
        "I_sc = 13,8 A va I_max_fuse = 25 A bo‘lgan string uchun gPV saqlagich nominali qaysi shartdan tanlanadi?",
        "Из какого условия выбирается номинал предохранителя gPV для стринга с I_sc = 13,8 А и I_max_fuse = 25 А?",
        "Which sizing rule determines the gPV fuse rating for a string with I_sc = 13.8 A and I_max_fuse = 25 A?",
        ["1,5 · I_sc ≤ I_n ≤ I_max_fuse → 25 A gPV", "0,5 · I_sc → 10 A AC avtomat", "3 · I_sc → 40 A", "Saqlagich kerak emas"],
        ["1,5 · I_sc ≤ I_n ≤ I_max_fuse → 25 А gPV", "0,5 · I_sc → 10 А AC", "3 · I_sc → 40 А", "Предохранитель не нужен"],
        ["1.5 · I_sc ≤ I_n ≤ I_max_fuse → 25 A gPV", "0.5 · I_sc → 10 A AC", "3 · I_sc → 40 A", "No fuse needed"],
        0,
        "1,5 · 13,8 = 20,7 A va chegara ≤ 25 A → standart 25 A / 1000–1500 V DC gPV saqlagich tanlanadi.",
        "1,5 · 13,8 = 20,7 А ≤ 25 А → стандартный предохранитель 25 А gPV.",
        "1.5 × 13.8 = 20.7 A ≤ 25 A → standard 25 A gPV fuse.",
        lesson_order=7,
    ),
    _q(
        "sf_11",
        "«Quyoshli xonadon»da 5 kWp FES yiliga 4 500 kVt·soat uy ichida (900 so‘m) tejadi va 3 200 kVt·soatni tarmoqqa (1 000 so‘m) sotdi. Yillik umumiy foyda qancha?",
        "ФЭС 5 кВтp сэкономила 4 500 кВт·ч дома (по 900 сум) и продала в сеть 3 200 кВт·ч (по 1 000 сум). Какова годовая выгода?",
        "A 5 kWp home PV system offset 4,500 kWh (900 UZS) and exported 3,200 kWh (1,000 UZS). What is total annual benefit?",
        ["4 050 000 so‘m", "5 500 000 so‘m", "7 250 000 so‘m", "9 000 000 so‘m"],
        ["4 050 000 сум", "5 500 000 сум", "7 250 000 сум", "9 000 000 сум"],
        ["4,050,000 UZS", "5,500,000 UZS", "7,250,000 UZS", "9,000,000 UZS"],
        2,
        "4 500 · 900 + 3 200 · 1 000 = 4 050 000 + 3 200 000 = 7 250 000 so‘m/yil.",
        "4 500 · 900 + 3 200 · 1 000 = 7 250 000 сум/год.",
        "4,500 × 900 + 3,200 × 1,000 = 7,250,000 UZS/year.",
        lesson_order=8,
    ),
    _q(
        "sf_12",
        "O‘zbekistonda 6–10/0,4 kV transformatorga jami yuklamaning necha foizigacha FES ulashga ruxsat etiladi?",
        "До какого процента от мощности трансформатора 6–10/0,4 кВ разрешено подключать ФЭС в Узбекистане?",
        "Up to what percentage of a 6–10/0.4 kV distribution transformer's capacity can PV plants be connected in Uzbekistan?",
        ["15%", "40%", "75%", "100%"],
        ["15%", "40%", "75%", "100%"],
        ["15%", "40%", "75%", "100%"],
        1,
        "P_FES_max ≤ S_tr · cos φ · 0,40 — tarmoq kuchlanishi 253 V dan oshib ketmasligi uchun 40% chegara o‘rnatilgan.",
        "Ограничение 40% защищает сеть 0,4 кВ от перенапряжения (>253 В) и отключений инверторов.",
        "The 40% cap prevents 0.4 kV grid overvoltage (>253 V) and nuisance inverter tripping.",
        lesson_order=8,
    ),
    _q(
        "sf_13",
        "O‘zbekiston korxonasi uchun 100 kWp On-Grid FES ning 20 yillik taxminiy LCOE tannarxi (tarmoq 1 100 so‘m bo‘lganda) odatda qancha chiqadi?",
        "Каков ориентировочный 20-летний LCOE для промышленной On-Grid ФЭС 100 кВтp в Узбекистане?",
        "What is the typical 20-year LCOE for a 100 kWp commercial On-Grid PV plant in Uzbekistan?",
        ["~270 so‘m/kVt·soat (tarmoqdan ~4 barobar arzon)", "~950 so‘m/kVt·soat", "~1 400 so‘m/kVt·soat", "~2 200 so‘m/kVt·soat"],
        ["~270 сум/кВт·ч (в ~4 раза дешевле сети)", "~950 сум/кВт·ч", "~1 400 сум/кВт·ч", "~2 200 сум/кВт·ч"],
        ["~270 UZS/kWh (~4× cheaper than grid)", "~950 UZS/kWh", "~1,400 UZS/kWh", "~2,200 UZS/kWh"],
        0,
        "(600 mln + 20 · 10 mln) / 2 960 000 ≈ 270 so‘m/kVt·soat.",
        "(600 млн + 20 · 10 млн) / 2 960 000 ≈ 270 сум/кВт·ч.",
        "(600M + 20×10M) / 2,960,000 ≈ 270 UZS/kWh (~4× cheaper than 1,100 UZS grid tariff).",
        lesson_order=9,
    ),
    _q(
        "sf_14",
        "Yozgi peshinda (+65 °C qizigan panelga) sovuq suv sepib yuvish qanday xavf tug‘diradi?",
        "Какую опасность представляет полив раскалённой (+65 °C) солнечной панели холодной водой в летний полдень?",
        "What hazard occurs if cold water is sprayed on a hot (+65 °C) solar panel at midday?",
        ["Panel quvvati 2 barobar oshadi", "Termoshok tufayli panel oynasi darz ketadi", "Faqat chang yaxshiroq ketadi", "Hech qanday xavf yo‘q"],
        ["Мощность вырастет вдвое", "Термошок вызовет растрескивание стекла панели", "Пыль смоется лучше", "Никакой опасности нет"],
        ["Power doubles", "Thermal shock cracks the panel glass", "Better dust removal only", "No hazard"],
        1,
        "Yuvish faqat salqin paytda va ΔT ≤ 10 °C bo‘lganda bajarilishi shart.",
        "Мойка допускается только в прохладное время при ΔT ≤ 10 °C.",
        "Washing must only be done during cool hours with ΔT ≤ 10 °C to avoid thermal shock.",
        lesson_order=10,
    ),
    _q(
        "sf_15",
        "O‘z DSt/IEC 62446-1:2021 bo‘yicha FES ni ishga tushirishda qaysi me’yorlar majmui to‘g‘ri ko‘rsatilgan?",
        "Какой набор пусконаладочных норм по IEC 62446-1:2021 указан верно?",
        "Which set of IEC 62446-1:2021 commissioning limits is completely accurate?",
        ["R_PE ≤ 4 Ω, R_iso > 1 MΩ, stringlar Voc farqi ≤ 5%", "R_PE ≤ 30 Ω, R_iso > 10 kΩ, stringlar farqi ≤ 20%", "R_PE ≤ 10 Ω, R_iso > 0,1 MΩ, farq tekshirilmaydi", "Faqat vizual ko‘rik yetarli"],
        ["R_PE ≤ 4 Ом, R_iso > 1 МОм, разброс Voc стрингов ≤ 5%", "R_PE ≤ 30 Ом, R_iso > 10 кОм, разброс ≤ 20%", "R_PE ≤ 10 Ом, R_iso > 0,1 МОм", "Достаточно визуального осмотра"],
        ["R_PE ≤ 4 Ω, R_iso > 1 MΩ, string Voc deviation ≤ 5%", "R_PE ≤ 30 Ω, R_iso > 10 kΩ, deviation ≤ 20%", "R_PE ≤ 10 Ω, R_iso > 0.1 MΩ", "Visual inspection only"],
        0,
        "IEC 62446-1 bo‘yicha R_PE ≤ 4 Ω, R_iso > 1 MΩ va bir xil stringlar Voc farqi ≤ 5% bo‘lishi shart.",
        "Нормы IEC 62446-1: R_PE ≤ 4 Ом, R_iso > 1 МОм, разброс Voc между одинаковыми стрингами ≤ 5%.",
        "IEC 62446-1 requires R_PE ≤ 4 Ω, R_iso > 1 MΩ, and identical-string Voc deviation ≤ 5%.",
        lesson_order=10,
    ),
]
