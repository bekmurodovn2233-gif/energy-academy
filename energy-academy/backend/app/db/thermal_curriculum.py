"""Authoritative 10-lesson curriculum, 50 topic quizzes (5 per lesson), and 15-question
final engineering exam for Module 1: Issiqlik energetikasi.

Source: User-provided 43-page official Uzbek handbook
`Issiqlik_Energetikasi_10_Dars_Qollanma.pdf` (Rabinovich, Mixeyev & Mixeyeva,
Krasnoshchekov, Pankratov, Alimov & Kurbanova, Malyavina, ShNQ 2.04.07-22,
ShNQ 2.01.18-24, EN 1434 / MID 2014/32/EU MI-004).
"""

from typing import Any


def _i18n(uz: str, ru: str | None = None, en: str | None = None) -> dict[str, str]:
    return {"uz": uz, "ru": ru or uz, "en": en or uz}


def _q(
    qid: str,
    q_uz: str,
    opts_uz: list[str],
    correct_index: int,
    exp_uz: str,
    lesson_order: int | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "id": qid,
        "question_i18n": _i18n(q_uz),
        "options_i18n": {"uz": opts_uz, "ru": opts_uz, "en": opts_uz},
        "correct_index": correct_index,
        "explanation_i18n": _i18n(exp_uz),
    }
    if lesson_order is not None:
        item["lesson_order"] = lesson_order
    return item


THERMAL_LESSONS: list[dict[str, Any]] = [
    # -------------------------------------------------------------------------
    # 1-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 1,
        "title_i18n": _i18n(
            "1-dars. Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi",
            "Урок 1. Теплоэнергетика, параметры состояния и система СИ",
            "Lesson 1. Thermal Power Engineering, State Parameters & SI Units",
        ),
        "content_i18n": _i18n(
            """### 1.1. Issiqlik energetikasi nima bilan shug‘ullanadi?
Issiqlik energetikasi — bu tabiiy yoqilg‘ilar (tabiiy gaz, ko‘mir, mazut) yoki boshqa issiqlik manbalaridan olingan **issiqlik energiyasini** elektr energiyasiga va binolarni isitish hamda sanoat ehtiyojlari uchun zarur bo‘lgan issiqlikka aylantirish, uzatish va undan samarali foydalanish haqidagi muhandislik sohasidir. O‘zbekistonda elektr energiyasining asosiy qismi va shaharlarning markazlashtirilgan issiqlik ta’minoti aynan **IES**, **IEM** va qozonxonalar hissasiga to‘g‘ri keladi.

Energiyani tashuvchi modda (suv, bug‘, havo yoki yonish gazlari) **ishchi jism** deb ataladi. Asosiy aylanish zanjiri: **Yoqilg‘i → Qozon qurilmasi → Turbina / Tarmoq → Iste’molchi**.

### 1.2. Ishchi jismning asosiy holat parametrlari (O. M. Rabinovich)
Har qanday gaz yoki bug‘ning fizik holatini uchta asosiy kattalik belgilaydi:
1. **Solishtirma hajm ($v$, m³/kg) va zichlik ($\\rho$, kg/m³):** $v = V/m = 1/\\rho$. Xona haroratidagi suv uchun $\\rho \\approx 1000$ kg/m³, $v \\approx 0{,}001$ m³/kg.
2. **Bosim ($p$, Pa):** $1\\text{ bar} = 10^5\\text{ Pa} = 0{,}1\\text{ MPa}$. Manometr doim ortiqcha bosimni ($p_{\\text{ort}}$) ko‘rsatadi, termodinamik formulalarda esa faqat **absolyut bosim** ishlatiladi: $p_{\\text{abs}} = p_{\\text{bar}} + p_{\\text{ort}}$ (vakuumda $p_{\\text{abs}} = p_{\\text{bar}} - p_{\\text{vak}}$).
3. **Harorat ($t$ va $T$):** Formulalarda absolyut Kelvin shkalasi ishlatiladi: $T = t + 273{,}15\\text{ K}$. Haroratlar farqi esa ikkala shkalada bir xil: $\\Delta T = \\Delta t$.

### 1.3. Ideal gaz qonuni va SI birliklar konvertatsiyasi
Klapeyron–Mendeleyev tenglamasi: $p \\cdot V = m \\cdot R \\cdot T$, bu yerda $R = R_\\mu / M$, $R_\\mu = 8314\\text{ J/(kmol·K)}$, havo uchun $R \\approx 287\\text{ J/(kg·K)}$.

**O‘zbekiston ShNQ va SI o‘tkazish nisbatlari:**
- $1\\text{ kkal} = 4{,}1868\\text{ kJ}$; $1\\text{ Gkal} = 4{,}1868\\text{ GJ} = 1163\\text{ kVt·soat}$
- $1\\text{ Gkal/soat} = 1{,}163\\text{ MW}$; $1\\text{ kW} = 860\\text{ kkal/soat}$
- $1\\text{ MPa} = 10\\text{ bar} \\approx 10{,}197\\text{ at}$; $1\\text{ t/soat} = 0{,}2778\\text{ kg/s}$

### 1.4. Amaliy misollar
- **Ballondagi havo massasi:** $V = 0{,}5\\text{ m}^3$, $t = 27\\,^\\circ\\text{C}$ ($300\\text{ K}$), $p_{\\text{ort}} = 0{,}9\\text{ MPa}$, $p_{\\text{bar}} = 0{,}1\\text{ MPa}$ → $p_{\\text{abs}} = 1{,}0\\text{ MPa} = 10^6\\text{ Pa}$ → $m = (10^6 \\cdot 0{,}5)/(287 \\cdot 300) \\approx 5{,}81\\text{ kg}$.
- **Shahar qozonxonasi:** $Q = 8{,}6\\text{ Gkal/soat} \\rightarrow \\Phi = 8{,}6 \\cdot 1{,}163 = 10{,}0\\text{ MW}$. 1 sutkada $206{,}4\\text{ Gkal} \\approx 864{,}2\\text{ GJ} = 240\\,000\\text{ kVt·soat}$."""
        ),
        "formulas": [
            {"symbol": "v, ρ", "expression": "v = V / m = 1 / ρ", "unit": "m³/kg, kg/m³", "description_i18n": _i18n("Solishtirma hajm va zichlik bog‘liqligi")},
            {"symbol": "p_abs", "expression": "p_abs = p_bar + p_ort ; p_abs = p_bar − p_vak", "unit": "Pa (MPa)", "description_i18n": _i18n("Absolyut, ortiqcha va vakuum bosimlari")},
            {"symbol": "p·V", "expression": "p · V = m · R · T", "unit": "Pa·m³", "description_i18n": _i18n("Klapeyron–Mendeleyev ideal gaz tenglamasi")},
            {"symbol": "Gkal → MW", "expression": "1 Gkal/soat = 1,163 MW ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat", "unit": "MW, GJ", "description_i18n": _i18n("Issiqlik quvvati va energiyasini SI ga o‘tkazish")},
        ],
        "quiz_data": [
            _q("th1_q1", "Manometr 0,6 MPa ortiqcha bosim ko‘rsatsa va barometrik bosim 0,1 MPa bo‘lsa, quvurdagi absolyut bosim nechaga teng?", ["0,5 MPa", "0,6 MPa", "0,7 MPa", "1,6 MPa"], 2, "p_abs = p_bar + p_ort = 0,1 + 0,6 = 0,7 MPa."),
            _q("th1_q2", "Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal issiqlik beradi?", ["1,5 Gkal/soat", "2,0 Gkal/soat", "2,7 Gkal/soat", "3,0 Gkal/soat"], 1, "1 Gkal/soat = 1,163 MW bo‘lgani uchun 2,326 / 1,163 = 2,0 Gkal/soat."),
            _q("th1_q3", "Termodinamik formulalarda harorat qaysi shkalada qo‘yiladi va ΔT bilan Δt o‘rtasidagi munosabat qanday?", ["Selsiyda; ΔT = Δt + 273", "Kelvinda; ΔT = Δt", "Kelvinda; ΔT = Δt + 273,15", "Selsiyda; ΔT = Δt"], 1, "Formulalarda T = t + 273,15 K olinadi, ammo haroratlar farqi ikkala shkalada bir xil (ΔT = Δt)."),
            _q("th1_q4", "1 Gkal issiqlik energiyasi SI tizimida necha GJ va kVt·soatga teng?", ["1,163 GJ va 860 kVt·soat", "3,6 GJ va 1000 kVt·soat", "4,1868 GJ va 1163 kVt·soat", "2,93 GJ va 700 kVt·soat"], 2, "1 Gkal = 4,1868 GJ = 1163 kVt·soat."),
            _q("th1_q5", "Havo uchun gaz doimiysi R taxminan nechaga teng?", ["8314 J/(kg·K)", "4190 J/(kg·K)", "287 J/(kg·K)", "1005 J/(kg·K)"], 2, "Universal gaz doimiysi R_μ = 8314 J/(kmol·K), havoning molyar massasi M ≈ 29 kg/kmol bo‘lgani uchun R = 8314 / 29 ≈ 287 J/(kg·K)."),
        ],
    },
    # -------------------------------------------------------------------------
    # 2-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 2,
        "title_i18n": _i18n(
            "2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari",
            "Урок 2. 1-й и 2-й законы термодинамики и основные газовые процессы",
            "Lesson 2. 1st & 2nd Laws of Thermodynamics and Core Gas Processes",
        ),
        "content_i18n": _i18n(
            """### 2.1. Issiqlik sig‘imi, ichki energiya va entalpiya
1 kg moddaning haroratini 1 K ga ko‘tarish uchun zarur issiqlik **solishtirma issiqlik sig‘imi ($c$)** deyiladi. Suv uchun $c \\approx 4{,}19\\text{ kJ/(kg·K)}$, havo uchun $c_p \\approx 1{,}005\\text{ kJ/(kg·K)}$ — suv havodan ~4 barobar ko‘p issiqlik tashiydi.

Gazlarda har doim $c_p > c_v$ bo‘ladi, chunki o‘zgarmas bosimda qizdirilganda gaz kengayib tashqi ish ham bajaradi. **Mayer tenglamasi:** $c_p - c_v = R$, adiabata ko‘rsatkichi $k = c_p / c_v$ (havo uchun $k \\approx 1{,}4$). Oqimda harakatlanayotgan muhitning to‘liq issiqlik zaxirasi **entalpiya** deyiladi: $h = u + p \\cdot v$.

### 2.2. Termodinamikaning birinchi qonuni
Yopiq tizimda: $q = \\Delta u + l$. Oqim qurilmalarida (qozon, turbina): $q = \\Delta h + l_{\\text{tex}}$. Izolyatsiyalangan bug‘ turbinasida ($q = 0$) 1 kg bug‘ning texnik ishi shunchaki entalpiyalar farqiga teng: $l_{\\text{tex}} = h_1 - h_2$, ichki quvvat esa $N_i = D \\cdot (h_1 - h_2)$.

### 2.3. To‘rtta asosiy termodinamik jarayon
- **Izoxorik ($v = \\text{const}$):** $l = 0$, $q = c_v(T_2 - T_1)$ (yopiq ballonda gaz qizdirish).
- **Izobarik ($p = \\text{const}$):** $q = c_p(T_2 - T_1) = \\Delta h$ (bug‘ qozoni, gaz turbinasi yonish kamerasi).
- **Izotermik ($T = \\text{const}$):** $p_1 v_1 = p_2 v_2$, $q = l = R T \\ln(v_2/v_1)$ (sovutkichli kompressor).
- **Adiabatik ($q = 0$):** $p_1 v_1^k = p_2 v_2^k$, $l = -\\Delta u$ (turbinalarda tez kengayish).

### 2.4. Termodinamikaning ikkinchi qonuni va entropiya
- **Klauzius ta’rifi:** Issiqlik o‘z-o‘zidan sovuq jismdan issiq jismga o‘ta olmaydi.
- **Kelvin–Plank ta’rifi:** Issiqlikni 100% mexanik ishga aylantiruvchi davriy dvigatel yaratib bo‘lmaydi; issiqlikning bir qismi albatta sovuq manbaga uzatilishi shart.
- **Entropiya ($s$, kJ/(kg·K)):** Qaytar jarayonda $\\Delta s = q/T$. Real qaytmas jarayonlarda (ishqalanish, drossellash) entropiya doim ortadi va foydali ish qobiliyati (**eksergiya**) kamayadi. Real turbinaning nisbiy ichki FIK $\\eta_{oi} = 82\\text{–}88\\%$."""
        ),
        "formulas": [
            {"symbol": "c_p − c_v", "expression": "c_p − c_v = R ; k = c_p / c_v", "unit": "kJ/(kg·K)", "description_i18n": _i18n("Mayer tenglamasi va adiabata ko‘rsatkichi")},
            {"symbol": "q (1-qonun)", "expression": "q = Δu + l ; q = Δh + l_tex", "unit": "kJ/kg", "description_i18n": _i18n("Termodinamikaning 1-qonuni (yopiq tizim va oqim)")},
            {"symbol": "N_i", "expression": "N_i = D · (h_1 − h_2)", "unit": "kW (MW)", "description_i18n": _i18n("Bug‘ turbinasining ichki quvvati")},
            {"symbol": "Δs", "expression": "Δs = q / T", "unit": "kJ/(kg·K)", "description_i18n": _i18n("Qaytar jarayonda entropiya o‘zgarishi")},
        ],
        "quiz_data": [
            _q("th2_q1", "Nega gazlarda o‘zgarmas bosimdagi issiqlik sig‘imi (c_p) o‘zgarmas hajmdagidan (c_v) doim katta bo‘ladi?", ["Chunki bosim o‘zgarganda massa ortadi", "Chunki o‘zgarmas bosimda qizdirilganda gaz kengayib tashqi ish ham bajaradi", "Chunki c_v faqat suyuqliklarga tegishli", "Chunki harorat Kelvinda o‘lchanadi"], 1, "O‘zgarmas bosimda berilgan issiqlik ham ichki energiyani oshirishga, ham kengayish ishini bajarishga ketadi (c_p − c_v = R)."),
            _q("th2_q2", "Bug‘ turbinasiga kirish entalpiyasi h1 = 3450 kJ/kg, chiqish h2 = 2450 kJ/kg va bug‘ sarfi D = 25 kg/s (q ≈ 0). Turbinaning ichki quvvati qancha?", ["10,0 MW", "25,0 MW", "50,0 MW", "86,25 MW"], 1, "l_tex = 3450 − 2450 = 1000 kJ/kg; N_i = 25 · 1000 = 25 000 kW = 25,0 MW."),
            _q("th2_q3", "Qaysi termodinamik jarayonda kengayish ishi nolga teng (l = 0)?", ["Izobarik", "Izotermik", "Izoxorik", "Adiabatik"], 2, "Izoxorik jarayonda hajm o‘zgarmaydi (v = const), shuning uchun kengayish ishi l = 0."),
            _q("th2_q4", "1 kg suv 1 kg havoga qaraganda taxminan necha barobar ko‘p issiqlik tashiydi?", ["~2 barobar", "~4 barobar", "~10 barobar", "Bir xil"], 1, "Suvning issiqlik sig‘imi 4,19 kJ/(kg·K), havoniki 1,005 kJ/(kg·K) — qariyb 4,17 barobar yuqori."),
            _q("th2_q5", "Real qaytmas jarayonlarda entropiyaning ortishi issiqlik stansiyasi uchun nimani anglatadi?", ["Quvvat 100% ga yetishini", "Foydali ish bajarish imkoniyati (eksergiya) yo‘qolishini", "Qozon bosimi ko‘tarilishini", "Yoqilg‘i sarfi kamayishini"], 1, "Ishqalanish va drossellash natijasida entropiya ortadi, bu esa foydali ish qobiliyati (eksergiya) kamayishiga olib keladi."),
        ],
    },
    # -------------------------------------------------------------------------
    # 3-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 3,
        "title_i18n": _i18n(
            "3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton",
            "Урок 3. Циклы тепловых двигателей: Карно, Ренкина и Брайтона",
            "Lesson 3. Heat Engine Cycles: Carnot, Rankine & Brayton",
        ),
        "content_i18n": _i18n(
            """### 3.1. Termodinamik sikl va Karno maksimal FIK chegarasi
Uzluksiz elektr ishlab chiqarish uchun ishchi jism dastlabki holatiga qaytadigan yopiq jarayon (**sikl**) tashkil etiladi. Termik FIK: $\\eta_t = (q_1 - q_2)/q_1 = 1 - q_2/q_1$.

Sadi Karno isbotlaganidek, $T_1$ va $T_2$ haroratlar orasida eng yuqori nazariy FIK ga ideal **Karno sikli** (2 ta izoterma + 2 ta adiabata) erishadi:
$$\\eta_K = 1 - \\frac{T_2}{T_1}$$
Karno FIK ishchi jism turiga bog‘liq emas — faqat absolyut haroratlarga bog‘liq. Demak, samaradorlikni oshirish uchun $T_1$ ni ko‘tarish, $T_2$ ni esa pasaytirish zarur.

### 3.2. Real energetik sikllar (IES, GTQ, BGQ, IEM)
1. **Renkin sikli (Bug‘ IES):** 4 ta asosiy qurilma — *ta’minlash nasosi → bug‘ qozoni → bug‘ turbinasi → kondensator*. Kirish harorati 500–565 °C, real elektr FIK **35–42%**.
2. **Brayton sikli (Gaz turbinasi / GTQ):** Kompressor + yonish kamerasi (1000–1300 °C) + gaz turbinasi. Tez ishga tushadi (10–15 daqiqa), elektr FIK **32–38%**, chiqish gazlari 500–600 °C.
3. **Bug‘-gaz qurilmasi (BGQ / CCGT):** O‘zbekistonning yangi stansiyalari (Toshkent, Navoiy, To‘raqo‘rg‘on, Talimarjon, Sirdaryo BGQ) asosi. Gaz turbinasidan chiqayotgan 550 °C gazlar **qozon-utilizatorda** bug‘ hosil qilib, 2-turbinani (bug‘ turbinasini) aylantiradi. Umumiy elektr FIK **55–60%**, tabiiy gazni **30–38%** tejaydi.
4. **Kogeneratsiya (IEM):** Elektr bilan birga shahar isitish issiqligini ham berib, yoqilg‘idan foydalanishni **75–85%** ga yetkazadi.

### 3.3. Amaliy misol
$t_1 = 540\\,^\\circ\\text{C}$ ($813\\text{ K}$), $t_2 = 30\\,^\\circ\\text{C}$ ($303\\text{ K}$) bo‘lganda Karno chegarasi $\\eta_K = 1 - 303/813 = 62{,}7\\%$. 450 MW eski IES ($\\eta = 36\\%$) o‘rniga BGQ ($\\eta = 58\\%$) qo‘yilganda soatiga **50 199 m³** (~38%) tabiiy gaz tejaladi."""
        ),
        "formulas": [
            {"symbol": "η_t", "expression": "η_t = (q_1 − q_2) / q_1 = 1 − q_2 / q_1", "unit": "%", "description_i18n": _i18n("Issiqlik siklining termik FIK")},
            {"symbol": "η_K", "expression": "η_K = 1 − T_2 / T_1", "unit": "%", "description_i18n": _i18n("Karno siklining maksimal nazariy FIK")},
        ],
        "quiz_data": [
            _q("th3_q1", "Issiq manba harorati 540 °C (813 K) va sovuq manba harorati 30 °C (303 K) bo‘lsa, Karno maksimal FIK taxminan nechaga teng?", ["38,0%", "54,0%", "62,7%", "94,4%"], 2, "η_K = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7%)."),
            _q("th3_q2", "Renkin siklining 4 ta asosiy qurilmasi qaysi javobda to‘g‘ri ko‘rsatilgan?", ["Kompressor, yonish kamerasi, gaz turbinasi, mo‘ri", "Ta’minlash nasosi, bug‘ qozoni, bug‘ turbinasi, kondensator", "Nasos, radiator, deaerator, gradirnya", "Qozon, ekonomayzer, filtr, hisoblagich"], 1, "Renkin sikli ta’minlash nasosi, bug‘ qozoni, bug‘ turbinasi va kondensatordan iborat."),
            _q("th3_q3", "Zamonaviy bug‘-gaz qurilmalarining (BGQ / CCGT) real elektr FIK odatda qancha bo‘ladi?", ["25–30%", "35–42%", "55–60%", "90–95%"], 2, "Gaz turbinasining chiqindi issiqligini qozon-utilizator orqali bug‘ turbinasida ishlatish elektr FIK ni 55–60% ga chiqaradi."),
            _q("th3_q4", "Yozda kondensatordagi sovuq manba harorati T2 20 °C dan 40 °C ga ko‘tarilsa, IES ning FIK qanday o‘zgaradi?", ["Ortadi", "Kamayadi", "O‘zgarmaydi", "Ikki barobar oshadi"], 1, "η_K = 1 − T2/T1 formulasiga ko‘ra T2 oshishi bilan FIK kamayadi."),
            _q("th3_q5", "Kogeneratsiya (IEM) rejimida yoqilg‘i energiyasidan umumiy foydalanish darajasi nechaga yetadi?", ["35–42%", "50–55%", "75–85%", "100%"], 2, "IEM elektr bilan birga kondensator/turbinadan olingan issiqlikni shahar isitishiga yo‘naltirib 75–85% samaradorlik beradi."),
        ],
    },
    # -------------------------------------------------------------------------
    # 4-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 4,
        "title_i18n": _i18n(
            "4-dars. Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi",
            "Урок 4. Вода и водяной пар — главное рабочее тело теплоэнергетики",
            "Lesson 4. Water & Steam — Primary Working Fluid",
        ),
        "content_i18n": _i18n(
            """### 4.1. O‘zgarmas bosimda suvning bug‘ga aylanish 4 bosqichi
1. **Qaynashgacha qizish ($t < t_s$):** Bosim ortishi bilan qaynash harorati $t_s$ keskin ko‘tariladi: 0,1 MPa (1 bar) da $99{,}6\\,^\\circ\\text{C}$, 1,0 MPa (10 bar) da $179{,}9\\,^\\circ\\text{C}$, 10 MPa da $311{,}0\\,^\\circ\\text{C}$.
2. **Qaynash va nam to‘yingan bug‘ ($0 < x < 1$):** Qaynash davomida harorat o‘zgarmaydi ($t = t_s = \\text{const}$), issiqlik **yashirin bug‘lanish issiqligi ($r$)** ga sarflanadi. Quruq bug‘ ulushi **quruqlik darajasi ($x$)** deyiladi: $h_x = h' + x \\cdot r$.
3. **Quruq to‘yingan bug‘ ($x = 1$):** $h'' = h' + r$.
4. **O‘ta qizdirilgan bug‘ ($t > t_s$):** Bug‘ o‘ta qizdirgichda 400–565 °C gacha qizdiriladi — turbina parraklarini suv tomchilaridan himoyalaydi va FIK ni oshiradi.

### 4.2. S. L. Rivkin tayanch jadvali va kritik nuqta
- $p = 0{,}10\\text{ MPa}$: $t_s = 99{,}6\\,^\\circ\\text{C}$, $h' = 417{,}5$, $r = 2257{,}9$, $h'' = 2675{,}4\\text{ kJ/kg}$
- $p = 1{,}00\\text{ MPa}$: $t_s = 179{,}9\\,^\\circ\\text{C}$, $h' = 762{,}6$, $r = 2014{,}8$, $h'' = 2777{,}4\\text{ kJ/kg}$
- $p = 4{,}00\\text{ MPa}$: $t_s = 250{,}3\\,^\\circ\\text{C}$, $h' = 1087{,}4$, $r = 1713{,}5$, $h'' = 2800{,}9\\text{ kJ/kg}$
- **Kritik nuqta:** $p_{\\text{kr}} = 22{,}06\\text{ MPa}$, $t_{\\text{kr}} = 374{,}0\\,^\\circ\\text{C}$ ($r = 0$).

### 4.3. Suv tayyorlash va deaeratsiya (X. A. Alimov, ToshDTU)
- **Kimyoviy suv tozalash (KST):** Kalsiy va magniy tuzlari (quyqa — nakip) po‘latdan 40–100 barobar yomon issiqlik o‘tkazadi va yoqilg‘i sarfini 5–15% oshiradi.
- **Atmosfera deaeratori (~0,12 MPa, 104 °C):** Suvda erigan kislorod ($\\text{O}_2$) va $\\text{CO}_2$ gazlarini chiqarib, po‘lat quvurlarni korroziyadan himoya qiladi."""
        ),
        "formulas": [
            {"symbol": "h_x", "expression": "h_x = h' + x · r ; r = h'' − h'", "unit": "kJ/kg", "description_i18n": _i18n("Nam to‘yingan bug‘ entalpiyasi va bug‘lanish issiqligi")},
            {"symbol": "D_d", "expression": "D_d · (h'' − h_d) = G_suv · (h_d − h_suv)", "unit": "kg/s", "description_i18n": _i18n("Atmosfera deaeratorining issiqlik balansi")},
        ],
        "quiz_data": [
            _q("th4_q1", "1,0 MPa (10 bar) bosimda suv necha gradusda qaynaydi?", ["99,6 °C", "143,6 °C", "179,9 °C", "311,0 °C"], 2, "S. L. Rivkin jadvaliga ko‘ra 1,0 MPa (10 bar) bosimda suv 179,9 °C da qaynaydi."),
            _q("th4_q2", "Suvning bosimi ortib borishi bilan uning qaynash harorati (t_s) va bug‘lanish issiqligi (r) qanday o‘zgaradi?", ["Ikkalasi ham ortadi", "t_s ortadi, r kamayadi", "t_s kamayadi, r ortadi", "Ikkalasi ham o‘zgarmaydi"], 1, "Bosim ortishi bilan t_s ko‘tariladi, r esa kamayib kritik nuqtada (22,06 MPa; 374 °C) nolga tenglashadi."),
            _q("th4_q3", "Atmosfera deaeratori qozonxonada qanday asosiy vazifani bajaradi?", ["Suv bosimini 10 MPa gacha ko‘taradi", "Suvda erigan kislorod (O2) va CO2 gazlarini chiqarib korroziyaning oldini oladi", "Tutun gazlarini sovutadi", "Bug‘ni 540 °C gacha o‘ta qizdiradi"], 1, "Atmosfera deaeratori (~0,12 MPa, 104 °C) suvdan erigan O2 va CO2 gazlarini ajratib, quvurlarni korroziyadan saqlaydi."),
            _q("th4_q4", "p = 1,0 MPa da h' = 762,6 kJ/kg va r = 2014,8 kJ/kg. Quruqlik darajasi x = 0,95 bo‘lgan nam bug‘ entalpiyasi h_x nechaga teng?", ["2014,8 kJ/kg", "2676,7 kJ/kg", "2777,4 kJ/kg", "2910,0 kJ/kg"], 1, "h_x = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 kJ/kg."),
            _q("th4_q5", "Nega bug‘ turbinalarida nam bug‘ emas, balki o‘ta qizdirilgan bug‘ (t > t_s) ishlatiladi?", ["Arzonroq bo‘lgani uchun", "Turbina parraklarini suv tomchilari bilan yemirmasligi va yuqori FIK berishi uchun", "Bosimi past bo‘lgani uchun", "Qozonda oson hosil bo‘lgani uchun"], 1, "O‘ta qizdirilgan bug‘da suv tomchilari yo‘q, shu bois parraklar eroziyaga uchramaydi va sikl FIK yuqori bo‘ladi."),
        ],
    },
    # -------------------------------------------------------------------------
    # 5-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 5,
        "title_i18n": _i18n(
            "5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar",
            "Урок 5. Теплопроводность (закон Фурье) и многослойные стенки",
            "Lesson 5. Thermal Conduction (Fourier's Law) & Multilayer Walls",
        ),
        "content_i18n": _i18n(
            """### 5.1. Issiqlik uzatishning 3 usuli (M. A. Mixeyev)
1. **Issiqlik o‘tkazuvchanlik (konduksiya):** Qattiq jismlar ichida zarrachalar to‘qnashuvi orqali.
2. **Konveksiya:** Harakatlanayotgan suyuqlik yoki gaz oqimi bilan.
3. **Nurlanish (radiatsiya):** Elektromagnit to‘lqinlar orqali hatto vakuumda ham.

### 5.2. Furye qonuni va ko‘p qatlamli devor
Tekis devordan o‘tadigan issiqlik oqimi zichligi: $q = \\frac{\\lambda}{\\delta}(t_1 - t_2) = \\frac{t_1 - t_2}{R}$. Ko‘p qatlamli devorda termik qarshiliklar qo‘shiladi: $R_{\\text{um}} = \\sum (\\delta_i / \\lambda_i)$.

**Asosiy materiallarning $\\lambda$ (W/(m·K)) qiymatlari:**
- Mis: **380–400** | Po‘lat: **45–50** | Temir-beton: **1,69–2,04**
- Pishgan g‘isht: **0,56–0,70** | Suv: **0,60** | Harakatsiz havo: **0,026**
- Mineral paxta / bazalt: **0,038–0,048** | Penopolistirol (EPS/XPS): **0,032–0,040**

### 5.3. Silindrik quvur va amaliy samara
Silindrik quvur yoki izolyatsiyadan 1 m uzunlikdagi issiqlik yo‘qotishi:
$$q_l = \\frac{2\\pi\\lambda(t_1 - t_2)}{\\ln(d_2 / d_1)}$$
380 mm g‘isht devorga bor-yo‘g‘i **80 mm mineral paxta** ($\\lambda = 0{,}040$) qo‘yilsa, issiqlik yo‘qotishi **4,05 barobar** (45,8 dan 11,3 W/m² gacha) kamayadi!"""
        ),
        "formulas": [
            {"symbol": "q (Furye)", "expression": "q = (t_1 − t_2) / R_um ; R_um = Σ(δ_i / λ_i)", "unit": "W/m²", "description_i18n": _i18n("Ko‘p qatlamli tekis devor uchun Furye qonuni")},
            {"symbol": "q_l", "expression": "q_l = 2πλ(t_1 − t_2) / ln(d_2 / d_1)", "unit": "W/m", "description_i18n": _i18n("Silindrik quvur va izolyatsiya orqali chiziqli issiqlik oqimi")},
        ],
        "quiz_data": [
            _q("th5_q1", "50 mm mineral paxta (λ = 0,04 W/(m·K)) termik qarshiligi jihatidan necha millimetr g‘isht devorga (λ = 0,60 W/(m·K)) teng?", ["150 mm", "380 mm", "500 mm", "750 mm"], 3, "R = 0,05 / 0,04 = 1,25 m²·K/W; g‘isht qalinligi δ = R · λ = 1,25 · 0,60 = 0,75 m = 750 mm."),
            _q("th5_q2", "Issiqlik izolyatsiyasi materiallari uchun λ koeffitsiyenti qanday bo‘lishi talab qilinadi?", ["Imkon qadar katta (300–400)", "Imkon qadar kichik (0,032–0,048 W/(m·K))", "Aynan 1,0 ga teng", "Haroratga bog‘liq emas"], 1, "λ qancha kichik bo‘lsa, material issiqlikni shuncha yaxshi ushlab qoladi."),
            _q("th5_q3", "Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning issiqlik o‘tkazuvchanligi λ nima uchun keskin ortib ketadi?", ["Suvning λ (0,60) harakatsiz havo λ (0,026) dan ~23 barobar katta bo‘lgani uchun", "Suv quvurni sovutgani uchun", "Mineral paxta erib ketgani uchun", "Bosim oshgani uchun"], 0, "Izolyatsiya g‘ovaklaridagi harakatsiz havo (λ = 0,026) o‘rnini suv (λ = 0,60) egallashi natijasida izolyatsiya xususiyati keskin yomonlashadi."),
            _q("th5_q4", "Silindrik quvur izolyatsiyasidan 1 metr uzunlikdagi issiqlik oqimi q_l qaysi kattalikka teskari proporsional?", ["λ ga", "ln(d2 / d1) ga", "(t1 − t2) ga", "2π ga"], 1, "q_l = 2πλ(t1 − t2) / ln(d2 / d1) formulasida ln(d2 / d1) maxrajda turadi."),
            _q("th5_q5", "380 mm g‘isht devorga 80 mm mineral paxta (λ = 0,040) qo‘shilganda umumiy issiqlik yo‘qotishi taxminan necha barobar kamayadi?", ["1,5 barobar", "2 barobar", "4 barobar", "10 barobar"], 2, "R1 = 0,655 va R2 = 2,000 → R_um = 2,655 m²·K/W; 2,655 / 0,655 ≈ 4,05 barobar kamayadi."),
        ],
    },
    # -------------------------------------------------------------------------
    # 6-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 6,
        "title_i18n": _i18n(
            "6-dars. Konveksiya, nurlanish va murakkab issiqlik almashinuvi",
            "Урок 6. Конвекция, излучение и сложный теплообмен",
            "Lesson 6. Convection, Radiation & Overall Heat Transfer",
        ),
        "content_i18n": _i18n(
            """### 6.1. Konveksiya (Nyuton–Rixman qonuni) va o‘xshashlik sonlari
$q = \\alpha \\cdot (t_{\\text{dev}} - t_{\\text{suy}})$. ShNQ / Malyavina hisobiy qiymatlari: xona ichki devori $\\alpha_{\\text{ich}} = 8{,}7\\text{ W/(m}^2\\text{·K)}$, tashqi devor $\\alpha_{\\text{tash}} = 23{,}0\\text{ W/(m}^2\\text{·K)}$; majburiy suv oqimi 1000–10 000, qaynash/kondensatsiya 4000–20 000 W/(m²·K).

**Uchta asosiy o‘xshashlik soni:**
- **Reynolds ($Re = w \\cdot d / \\nu$):** Oqim rejimi — laminar ($Re < 2300$) yoki turbulent ($Re > 10\\,000$, issiqlik almashinuvi keskin kuchayadi).
- **Prandtl ($Pr$):** Suyuqlikning fizik xossalari nisbati (havo $\\approx 0{,}7$, suv $\\approx 2\\text{–}7$).
- **Nusselt ($Nu = \\alpha \\cdot d / \\lambda$):** Konvektiv issiqlik almashinuvi jadalligi.

### 6.2. Issiqlik nurlanishi (Stefan–Bolsman qonuni)
$q = \\varepsilon \\cdot \\sigma_0 \\cdot T^4 = \\varepsilon \\cdot 5{,}67 \\cdot (T/100)^4$. Haroratning 4-darajasiga proporsional bo‘lgani uchun qozon o‘txonasida (1200–1600 °C) issiqlikning **80–90%** i nurlanish orqali uzatiladi. Yaltiroq alyuminiy folga ($\\varepsilon = 0{,}10$) qora bo‘yoqqa ($\\varepsilon = 0{,}90$) nisbatan nurlanish yo‘qotishini **9 barobar** kamaytiradi.

### 6.3. Umumiy issiqlik uzatish koeffitsiyenti ($k$)
$$R_0 = \\frac{1}{\\alpha_1} + \\sum \\frac{\\delta_i}{\\lambda_i} + \\frac{1}{\\alpha_2}, \\quad k = \\frac{1}{R_0}, \\quad Q = k \\cdot F \\cdot (t_{f1} - t_{f2})$$
**Oltin qoida:** $k$ har doim eng kichik $\\alpha$ dan kichik bo‘ladi — shuning uchun samaradorlikni oshirishda eng sust tomon (masalan, gaz tomoni qovurg‘alash orqali) kuchaytiriladi. Qozon quvurida bor-yo‘g‘i **3 mm quyqa** ($\\lambda = 1{,}0$) $k$ ni ~15% pasaytiradi."""
        ),
        "formulas": [
            {"symbol": "q (konv)", "expression": "q = α · (t_dev − t_suy)", "unit": "W/m²", "description_i18n": _i18n("Nyuton–Rixman konveksiya qonuni")},
            {"symbol": "q (nurl)", "expression": "q = ε · 5,67 · (T / 100)⁴", "unit": "W/m²", "description_i18n": _i18n("Stefan–Bolsman nurlanish qonuni")},
            {"symbol": "R_0, k", "expression": "R_0 = 1/α_1 + Σ(δ_i/λ_i) + 1/α_2 ; k = 1 / R_0", "unit": "W/(m²·K)", "description_i18n": _i18n("Umumiy issiqlik uzatish qarshiligi va koeffitsiyenti")},
        ],
        "quiz_data": [
            _q("th6_q1", "Agar α1 = 50 W/(m²·K) (gaz) va α2 = 5000 W/(m²·K) (suv) bo‘lsa, umumiy k ni oshirish uchun qaysi tomonni kuchaytirish foydali?", ["Suv tomonini (α2)", "Gaz tomonini (α1)", "Po‘lat devor qalinligini oshirish", "Har ikkisining ahamiyati bir xil"], 1, "k doim eng kichik α bilan cheklanadi; 1/50 qarshiligi 1/5000 dan 100 barobar katta, shuning uchun gaz tomonini kuchaytirish (qovurg‘alash) zarur."),
            _q("th6_q2", "ShNQ va Malyavina bo‘yicha bino ichki va tashqi devorlari uchun standart α qiymatlari qanday?", ["Ichki 23,0; tashqi 8,7 W/(m²·K)", "Ichki 8,7; tashqi 23,0 W/(m²·K)", "Ikkalasi ham 10,0 W/(m²·K)", "Ichki 100; tashqi 500 W/(m²·K)"], 1, "Tashqi devorda qishki shamol ta’siri tufayli α_tash = 23,0, xona ichida esa α_ich = 8,7 W/(m²·K) olinadi."),
            _q("th6_q3", "Reynolds soni Re > 10 000 bo‘lganda oqim rejimi qanday bo‘ladi?", ["Laminar (tinch)", "Turbulent (girdobli, issiqlik uzatish kuchli)", "Harakatsiz", "Vakuum"], 1, "Re < 2300 — laminar, Re > 10 000 — turbulent oqim bo‘lib, suyuqlik faol aralashgani uchun issiqlik uzatish keskin kuchayadi."),
            _q("th6_q4", "Issiq quvur sirti qora bo‘yoq (ε = 0,90) o‘rniga yaltiroq alyuminiy folga (ε = 0,10) bilan qoplansa, nurlanish yo‘qotishi necha barobar kamayadi?", ["2 barobar", "4 barobar", "9 barobar", "16 barobar"], 2, "Stefan–Bolsman qonunida q ~ ε, shuning uchun 0,90 / 0,10 = 9 barobar kamayadi."),
            _q("th6_q5", "Qozon o‘txonasida (1200–1600 °C) issiqlikning 80–90% qismi qaysi usulda ekran quvurlariga uzatiladi?", ["Konduksiya orqali", "Tabiiy konveksiya orqali", "Issiqlik nurlanishi (T⁴) orqali", "Drossellash orqali"], 2, "Nurlanish T⁴ ga proporsional bo‘lgani uchun yuqori haroratli o‘txonada asosiy (80–90%) ulushni egallaydi."),
        ],
    },
    # -------------------------------------------------------------------------
    # 7-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 7,
        "title_i18n": _i18n(
            "7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi",
            "Урок 7. Теплообменные аппараты (ТОА) и их расчёт",
            "Lesson 7. Heat Exchangers & LMTD Design",
        ),
        "content_i18n": _i18n(
            """### 7.1. IAA turlari (Mixeyev va Krasnoshchekov tasnifi)
1. **Rekuperativ (sirtli):** Muhitlar metall devor orqali ajratilgan (qobiq-quvurli, plastinkali boyler, radiator, kondensator).
2. **Aralashtiruvchi (kontaktli):** Muhitlar bevosita qo‘shiladi (deaerator, gradirnya).
3. **Regenerativ:** To‘ldirgich navbatma-navbat issiq gazdan qizib, sovuq havoga issiqlik beradi (IES aylanma havo qizdirgichi).

### 7.2. Qarama-qarshi oqim va ikki fundamental tenglama
Qarama-qarshi oqimda haroratlar farqi apparat bo‘ylab bir tekis saqlanadi, sovuq suyuqlikni issiq suyuqlik chiqish haroratidan ham balandroq qizdirish mumkin va kerakli metall yuzasi **15–30% kichikroq** chiqadi.

$$Q = G_1 c_{p1}(t_1' - t_1'') = G_2 c_{p2}(t_2'' - t_2') = k \\cdot F \\cdot \\Delta t_{\\text{o‘rt}}$$
$$\\Delta t_{\\text{o‘rt}} = \\frac{\\Delta t_{\\text{katta}} - \\Delta t_{\\text{kichik}}}{\\ln(\\Delta t_{\\text{katta}} / \\Delta t_{\\text{kichik}})}$$

### 7.3. Plastinkali va qobiq-quvurli IAA taqqoslovi
Zamonaviy bino ITP larida **plastinkali IAA** ($k = 3000\\text{–}6000\\text{ W/(m}^2\\text{·K)}$) qobiq-quvurli apparatlardan ($k = 800\\text{–}1500$) 3–4 barobar samaraliroq va 4–5 barobar ixchamroq. Yuqori bosim va bug‘ uchun esa qobiq-quvurli IAA chidamliroq."""
        ),
        "formulas": [
            {"symbol": "Q (IAA)", "expression": "Q = G·c_p·Δt = k · F · Δt_o‘rt", "unit": "W (kW)", "description_i18n": _i18n("IAA issiqlik balansi va issiqlik uzatish tenglamalari")},
            {"symbol": "Δt_o‘rt", "expression": "Δt_o‘rt = (Δt_katta − Δt_kichik) / ln(Δt_katta / Δt_kichik)", "unit": "°C (K)", "description_i18n": _i18n("O‘rtacha logarifmik harorat bosimi (LMTD)")},
        ],
        "quiz_data": [
            _q("th7_q1", "Qozonxona deaeratori va IES gradirnyasi issiqlik almashtirish apparatlarining qaysi turiga kiradi?", ["Rekuperativ (sirtli)", "Aralashtiruvchi (kontaktli)", "Regenerativ", "Plastinkali"], 1, "Deaerator va gradirnyada issiq hamda sovuq muhitlar bevosita qo‘shilib issiqlik almashadi (aralashtiruvchi IAA)."),
            _q("th7_q2", "Nega qarama-qarshi oqimli IAA to‘g‘ri oqimlisidan samaraliroq hisoblanadi?", ["Suv sarfini ikki barobar oshiradi", "O‘rtacha harorat bosimi katta bo‘lib, kerakli metall yuzasi 15–30% kichik chiqadi", "Faqat bug‘da ishlaydi", "Quvur diametri kattaroq bo‘ladi"], 1, "Qarama-qarshi oqimda Δt_o‘rt yuqori bo‘ladi va sovuq suyuqlikni issiq suyuqlik chiqish haroratidan ham balandroq qizdirish mumkin."),
            _q("th7_q3", "Zamonaviy bino ITP larida suv-suv plastinkali IAA ning issiqlik uzatish koeffitsiyenti k odatda qancha bo‘ladi?", ["100–300 W/(m²·K)", "800–1500 W/(m²·K)", "3000–6000 W/(m²·K)", "20 000–50 000 W/(m²·K)"], 2, "Plastinkali IAA da k = 3000–6000 W/(m²·K), bu qobiq-quvurlidan 3–4 barobar yuqori."),
            _q("th7_q4", "Issiqlik almashtirgichda Q = 209 500 W, k = 3500 W/(m²·K) va Δt_o‘rt = 35 °C bo‘lsa, kerakli yuza F taxminan nechaga teng?", ["0,85 m²", "1,71 m²", "3,50 m²", "5,98 m²"], 1, "F = Q / (k · Δt_o‘rt) = 209 500 / (3500 · 35) = 209 500 / 122 500 ≈ 1,71 m²."),
            _q("th7_q5", "Agar apparat ichida quyqa yig‘ilib k ikki barobar kamaysa (F va Δt_o‘rt o‘zgarmasa), issiqlik quvvati Q qanday o‘zgaradi?", ["Ikki barobar ortadi", "Ikki barobar kamayadi", "O‘zgarmaydi", "To‘rt barobar ortadi"], 1, "Q = k · F · Δt_o‘rt bo‘lgani uchun k ikki barobar tushsa, uzatiladigan issiqlik quvvati ham ikki barobar kamayadi."),
        ],
    },
    # -------------------------------------------------------------------------
    # 8-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 8,
        "title_i18n": _i18n(
            "8-dars. Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari",
            "Урок 8. Котельные установки, ПГУ, ТЭС и ТЭЦ",
            "Lesson 8. Boilers, CCGT & Power/CHP Plants",
        ),
        "content_i18n": _i18n(
            """### 8.1. Qozon qizish yuzalari (Alimov va Pankratov)
Tutun gazlari harakat yo‘li: **O‘txona (nurlanish, qaynash) → Bug‘ o‘ta qizdirgich (500–565 °C) → Suv ekonomayzeri → Havo qizdirgich → Mo‘ri (120–150 °C)**. Ekonomayzer va havo qizdirgich («dum» yuzalari) qozon FIK ni **8–12%** oshiradi.

### 8.2. Yoqilg‘i yonish issiqligi va teskari issiqlik balansi
O‘zbekiston tabiiy gazi uchun $Q_i^r \\approx 33{,}5\\text{–}35{,}5\\text{ MJ/m}^3$, Angren qo‘ng‘ir ko‘miri ~12–15 MJ/kg, 1 kg shartli yoqilg‘i = **29,31 MJ = 7000 kkal**.
$$\\eta_q = 100 - (q_2 + q_3 + q_4 + q_5 + q_6), \\quad B = \\frac{Q_f}{Q_i^r \\cdot \\eta_q}$$
- Eng katta yo‘qotish: chiqish tutun gazlari $q_2$ (4–8%). Tabiiy gazda $q_4 = q_6 = 0$.
- Zamonaviy gaz qozonlari FIK: **90–94%**; optimal ortiqcha havo $\\alpha_{\\text{havo}} = 1{,}05\\text{–}1{,}15$.
- Mo‘ri tutun gazi harorati har 15–20 °C ga oshsa, $q_2$ ~1% ga ortadi.

### 8.3. Qozonxona yordamchi tugunlari va IES vs IEM
Asosiy yordamchi tugunlar: **RSQ** (reduksion-sovutish qurilmasi), **uzluksiz puflash separatori** va **kondensat baki + deaerator**. 80–90 °C kondensatni qaytarish gaz sarfini **10–15%** tejaydi. **IES** faqat elektr (35–42%, BGQ da 55–60%), **IEM** esa elektr + issiqlik berib **75–85%** yoqilg‘i samaradorligiga erishadi."""
        ),
        "formulas": [
            {"symbol": "η_q", "expression": "η_q = 100 − (q_2 + q_3 + q_4 + q_5 + q_6)", "unit": "%", "description_i18n": _i18n("Qozonning teskari issiqlik balansi")},
            {"symbol": "B", "expression": "B = Q_f / (Q_i^r · η_q)", "unit": "m³/s (kg/s)", "description_i18n": _i18n("Qozonning yoqilg‘i sarfi")},
        ],
        "quiz_data": [
            _q("th8_q1", "Qozonda suv ekonomayzeri qanday vazifani bajaradi?", ["Yoqilg‘ini maydalaydi", "Chiqib ketayotgan tutun gazlari issiqligi hisobiga qozonga kirayotgan suvni oldindan isitadi", "Bug‘ bosimini tushiradi", "Suvdan kislorodni chiqaradi"], 1, "Ekonomayzer «dum» yuzasi bo‘lib, tutun gazlari issiqligidan foydalanib qozon FIK ni oshiradi."),
            _q("th8_q2", "Tabiiy gazda ishlaydigan qozonda qaysi issiqlik yo‘qotishlari nolga teng bo‘ladi?", ["q2 va q5", "q3 va q5", "q4 (mexanik chala yonish) va q6 (shlak issiqligi)", "q2 va q3"], 2, "Tabiiy gazda qattiq qoldiq va shlak bo‘lmagani uchun q4 = 0 va q6 = 0."),
            _q("th8_q3", "Gaz qozonida q2 = 6,2%, q3 = 0,3%, q5 = 1,5% (q4 = q6 = 0). Qozonning foydali ish koeffitsiyenti η_q nechaga teng?", ["88,0%", "90,5%", "92,0%", "93,8%"], 2, "η_q = 100 − (6,2 + 0,3 + 1,5) = 92,0%."),
            _q("th8_q4", "Gaz gorelkasi uchun optimal ortiqcha havo koeffitsiyenti (α_havo) qaysi oraliqda bo‘lishi kerak?", ["0,70–0,85", "1,05–1,15", "1,80–2,20", "3,0–4,0"], 1, "α_havo = 1,05–1,15 bo‘lganda ham kimyoviy chala yonish (CO), ham ortiqcha havo bilan issiqlik chiqib ketishi minimal bo‘ladi."),
            _q("th8_q5", "1 kg shartli yoqilg‘ining (sh.y.) yonish issiqligi SI tizimida nechaga teng?", ["14,5 MJ", "29,31 MJ (7000 kkal)", "34,0 MJ", "41,87 MJ"], 1, "Xalqaro va milliy energetik hisobda 1 kg shartli yoqilg‘i = 29,31 MJ = 7000 kkal."),
        ],
    },
    # -------------------------------------------------------------------------
    # 9-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 9,
        "title_i18n": _i18n(
            "9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari",
            "Урок 9. Тепловые сети, теплопотери зданий и нормы ШНК",
            "Lesson 9. District Heating Networks, Building Heat Loss & ShNQ Standards",
        ),
        "content_i18n": _i18n(
            """### 9.1. Issiqlik tarmoqlari (ShNQ 2.04.07-22)
**ShNQ 2.04.07-22 «Issiqlik tarmoqlari»** (10.11.2022, №198, Adliya №125) harorati **200 °C gacha / bosimi 2,5 MPa gacha** issiq suv hamda **350 °C gacha / 4,0 MPa gacha** bug‘ tarmoqlarini loyihalashni belgilaydi. Tarmoq 3 bosqichga bo‘linadi: **Magistral → Taqsimlovchi (MIP dan) → Tarmoqlanish (ITP / ABT gacha)**. O‘zbekistonda ochiq tizimlardan **yopiq tizimlarga** (ITP da plastinkali boyler + ABT avtomatikasi) o‘tish ustuvor.

### 9.2. Binolarning issiqlik yo‘qotishlari (Ye. G. Malyavina)
Umumiy yo‘qotish = **transmissiya** ($Q_{\\text{tr}}$) + **infiltratsiya** ($Q_{\\text{inf}}$):
$$Q_{\\text{tr}} = \\sum \\frac{F_i}{R_{0i}} \\cdot (t_{\\text{ichki}} - t_{\\text{tashqi}}) \\cdot n$$
Toshkent uchun hisobiy tashqi harorat $t_{\\text{tashqi}} \\approx -15\\,^\\circ\\text{C}$, ichki $+20\\,^\\circ\\text{C}$ ($\\Delta t = 35\\,^\\circ\\text{C}$). Deraza yuzasi devordan kichik bo‘lsa-da, $R_0$ kichikligi sababli umumiy yo‘qotishning 35–40% gacha qismini tashkil etishi mumkin.

### 9.3. ShNQ 2.01.18-24 energiya sarfi normalari
**ShNQ 2.01.18-24** (14.01.2025, Adliya №330) bo‘yicha $2000 < D_d \\le 3000\\,^\\circ\\text{C·sutka}$ zonada (Toshkent):
- 1 qavatli MTT: **100 W/m²** | 2 qavatli MTT: **61 W/m²**
- 2 qavatli maktab: **72 W/m²** | 3 qavatli maktab: **50 W/m²**
- 2 qavatli litsey: **73 W/m²** | 3 qavatli litsey: **52 W/m²**
Qavatlar soni ortishi bilan binoning ixchamligi oshadi va solishtirma issiqlik sarfi kamayadi."""
        ),
        "formulas": [
            {"symbol": "Q_tr", "expression": "Q_tr = Σ(F_i / R_0i) · (t_ichki − t_tashqi) · n", "unit": "W (kW)", "description_i18n": _i18n("Bino to‘suvchi konstruksiyalaridan transmissiya issiqlik yo‘qotishi")},
            {"symbol": "Q (ShNQ)", "expression": "Q = q_ov · A ; G = Q / (c_p · Δt)", "unit": "W, kg/s", "description_i18n": _i18n("Normativ isitish quvvati va tarmoq suvi sarfi")},
        ],
        "quiz_data": [
            _q("th9_q1", "ShNQ 2.04.07-22 bo‘yicha issiq suv tarmoqlarining qo‘llanish chegarasi qanday?", ["100 °C va 1,0 MPa gacha", "200 °C va 2,5 MPa gacha", "350 °C va 4,0 MPa gacha", "540 °C va 10 MPa gacha"], 1, "ShNQ 2.04.07-22 issiq suv uchun 200 °C / 2,5 MPa gacha, bug‘ uchun esa 350 °C / 4,0 MPa gacha tarmoqlarni qamrab oladi."),
            _q("th9_q2", "Yopiq issiqlik ta’minoti tizimining ochiq tizimdan asosiy farqi nimada?", ["Radiator suvi to‘g‘ridan-to‘g‘ri jo‘mrakdan oqadi", "Ichimlik suvi ITP da plastinkali boyler orqali tarmoq suviga aralashmasdan qizdiriladi", "Faqat ko‘mir qozonlarida ishlaydi", "Issiqlik hisoblagichi o‘rnatilmaydi"], 1, "Yopiq tizimda tarmoq suvi aylanma konturda qoladi, issiq suv (IGT) esa ITP boylerida toza ichimlik suvidan tayyorlanadi."),
            _q("th9_q3", "ShNQ 2.01.18-24 bo‘yicha Toshkent zonasida (2000 < D_d ≤ 3000) 3 qavatli maktab (A = 3200 m², q_ov = 50 W/m²) ning normativ isitish quvvati qancha?", ["100 kW", "160 kW", "230 kW", "320 kW"], 1, "Q = q_ov · A = 50 · 3200 = 160 000 W = 160 kW."),
            _q("th9_q4", "Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 m² uchun ko‘proq issiqlik sarflaydi?", ["1 qavatli binoda derazalar bo‘lmaydi", "Qavatlar soni kam bo‘lganda 1 m² maydonga to‘g‘ri keladigan tashqi devor va tom yuzasi kattaroq bo‘ladi", "2 qavatli binoda harorat past ushlanadi", "ShNQ faqat 2 qavatli binolarga amal qiladi"], 1, "Qavatlar soni ortishi bilan binoning ixchamligi oshadi va solishtirma issiqlik yo‘qotishi kamayadi."),
            _q("th9_q5", "Bino umumiy issiqlik yo‘qotishining ikki asosiy tarkibiy qismi qaysilar?", ["Nurlanish va bug‘lanish", "Transmissiya (Q_tr) va infiltratsiya (Q_inf)", "Korroziya va quyqa", "Deaeratsiya va kondensatsiya"], 1, "Malyavina metodikasiga ko‘ra bino issiqlik yo‘qotishi to‘suvchi konstruksiyalar (transmissiya) va sovuq havo kirishi (infiltratsiya) yig‘indisidan iborat."),
        ],
    },
    # -------------------------------------------------------------------------
    # 10-DARS
    # -------------------------------------------------------------------------
    {
        "order_index": 10,
        "title_i18n": _i18n(
            "10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi",
            "Урок 10. Учёт тепловой энергии (EN 1434) и энергосбережение",
            "Lesson 10. Heat Metering (EN 1434) & Energy Efficiency",
        ),
        "content_i18n": _i18n(
            """### 10.1. Issiqlik hisoblagichi tuzilishi (EN 1434 / MID MI-004)
Zamonaviy issiqlik energiyasi hisoblagichi 3 ta qismdan iborat:
1. **Oqim datchigi** (ultratovushli, elektromagnit yoki mexanik — suv hajmi $V$, m³).
2. **Juftlangan harorat datchiklari** (Pt500 / Pt100, EN 60751 — $\\theta_1$ va $\\theta_2$).
3. **Elektron kalkulyator:** $Q \\approx V \\cdot k_t \\cdot (\\theta_1 - \\theta_2)$.

### 10.2. Aniqlik sinflari, 5DN/10DN montaj qoidasi va Past-ΔT sindromi
- **1-sinf:** magistral va IEM chiqishi; **2-sinf:** ko‘p qavatli uy va korxona ITP; **3-sinf:** xonadon.
- Harorat juftligi ruxsat etilgan xatoligi: $E_t = \\pm(0{,}5 + 3 \\cdot \\Delta\\theta_{\\min} / \\Delta\\theta)\\%$, afzal $\\Delta\\theta_{\\min} = 3\\text{ K}$.
- **Montaj qoidasi:** oqim datchigidan oldin kamida **5DN–10DN** to‘g‘ri quvur + filtr, chiqishda **3DN–5DN**.
- **Past-$\\Delta T$ sindromi:** $\\Delta\\theta$ 20–25 °C o‘rniga 3–5 °C ga tushsa, nasos elektr sarfi **3–4 barobar** oshadi va hisoblagich nisbiy xatoligi keskin kuchayadi.

### 10.3. Tejamkorlikning 5 ta eng samarali chorasi
1. **Ob-havoga bog‘liq avtomatika (ABT):** 15–25% issiqlik tejami (SPB ~1,5 yil).
2. **Quvur izolyatsiyasi:** issiqlik yo‘qotishini 75–85% kamaytiradi (SPB < 1 yil).
3. **Gidravlik balanslash va termoregulyatorlar:** 10–15% tejam, past-$\\Delta T$ ni yo‘qotadi.
4. **Qozon tutun gazi va $\\alpha_{\\text{havo}}$ nazorati:** 3–7% gaz tejami.
5. **Devor va deraza issiqlik himoyasi:** yuklamani 35–50% gacha pasaytiradi."""
        ),
        "formulas": [
            {"symbol": "Q (EN 1434)", "expression": "Q ≈ V · k_t · (θ_1 − θ_2)", "unit": "kVt·soat (GJ)", "description_i18n": _i18n("Yopiq tizimda issiqlik hisoblagichining hisoblash tenglamasi")},
            {"symbol": "E_t (MID)", "expression": "E_t = ±(0,5 + 3 · Δθ_min / Δθ) %", "unit": "%", "description_i18n": _i18n("Harorat datchiklari juftligining ruxsat etilgan xatoligi")},
        ],
        "quiz_data": [
            _q("th10_q1", "Zamonaviy issiqlik energiyasi hisoblagichi (EN 1434) qaysi 3 asosiy qismdan iborat?", ["Nasos, radiator, zadvijka", "Oqim datchigi, juftlangan harorat datchiklari (Pt500) va elektron kalkulyator", "Manometr, termometr, baraban", "Deaerator, filtr, ekonomayzer"], 1, "EN 1434 bo‘yicha hisoblagich oqim datchigi, juftlangan harorat datchiklari va kalkulyatordan iborat."),
            _q("th10_q2", "Oqim datchigini montaj qilishda uning oldidan kamida qancha to‘g‘ri quvur uchastkasi qoldirilishi shart?", ["1DN", "5DN–10DN", "50DN", "To‘g‘ri uchastka shart emas"], 1, "Oqim profilini tekislash va o‘lchov xatoligini kamaytirish uchun kirishda ≥ 5DN–10DN, chiqishda ≥ 3DN–5DN talab etiladi."),
            _q("th10_q3", "Past-ΔT sindromi (Δθ = 3–5 °C) tizimda qanday salbiy oqibatga olib keladi?", ["Nasos elektr sarfi 3–4 barobar oshadi va hisoblagich xatoligi keskin kuchayadi", "Issiqlik tejaladi", "Hisoblagich aniqligi 10 barobar oshadi", "Qozon FIK 100% ga yetadi"], 0, "Past-ΔT holatida kerakli issiqlikni uzatish uchun ortiqcha suv haydaladi (nasos sarfi 3–4×) va Δθ kichikligi sababli E_t xatoligi keskin ortadi."),
            _q("th10_q4", "V = 120 m³, k_t = 1,145 kVt·soat/(m³·K), θ1 = 75 °C, θ2 = 55 °C bo‘lsa, sutkalik issiqlik energiyasi Q qancha?", ["1374 kVt·soat", "2748 kVt·soat", "5496 kVt·soat", "860 kVt·soat"], 1, "Q = 120 · 1,145 · (75 − 55) = 120 · 1,145 · 20 = 2748 kVt·soat (≈ 2,36 Gkal)."),
            _q("th10_q5", "ABT o‘rnatish xarajati 42 mln so‘m va yillik issiqlik tejami 28 mln so‘m/yil bo‘lsa, oddiy o‘zini oqlash muddati (SPB) qancha?", ["0,67 yil", "1,5 yil", "3,0 yil", "4,2 yil"], 1, "SPB = 42 / 28 = 1,5 yil (1,5 isitish mavsumi)."),
        ],
    },
]


# -----------------------------------------------------------------------------
# 15-QUESTION FINAL ENGINEERING EXAM (covering ALL 10 lessons for AI analysis)
# -----------------------------------------------------------------------------
THERMAL_FINAL_EXAM: list[dict[str, Any]] = [
    _q("th_ex_01", "Quvur manometri p_ort = 0,9 MPa ko‘rsatmoqda, barometrik bosim p_bar = 0,1 MPa. Klapeyron–Mendeleyev tenglamasiga qaysi absolyut bosim qo‘yiladi?", ["0,8 MPa", "0,9 MPa", "1,0 MPa (1 000 000 Pa)", "10,0 MPa"], 2, "p_abs = p_bar + p_ort = 0,1 + 0,9 = 1,0 MPa = 10⁶ Pa.", lesson_order=1),
    _q("th_ex_02", "Tuman qozonxonasining quvvati 8,6 Gkal/soat. Bu SI tizimida necha megavatt (MW) ga teng?", ["7,4 MW", "8,6 MW", "10,0 MW", "11,6 MW"], 2, "1 Gkal/soat = 1,163 MW → 8,6 · 1,163 = 10,0 MW.", lesson_order=1),
    _q("th_ex_03", "O‘zgarmas bosimda 2 kg havo (c_p = 1,005 kJ/(kg·K)) 20 °C dan 120 °C gacha qizdirilganda unga qancha issiqlik beriladi?", ["100,5 kJ", "143,6 kJ", "201,0 kJ", "419,0 kJ"], 2, "Q = m · c_p · ΔT = 2 · 1,005 · 100 = 201,0 kJ.", lesson_order=2),
    _q("th_ex_04", "Termodinamikaning 2-qonuni (Kelvin–Plank ta’rifi) nimani qat’iyan cheklaydi?", ["Energiyaning saqlanishini", "Issiqlikni 100% mexanik ishga aylantiruvchi davriy dvigatel yaratishni", "Bug‘ning bosim ostida qaynashini", "Konveksiya orqali issiqlik uzatishni"], 1, "Issiqlikning bir qismi albatta sovuq manbaga chiqarilishi shart; 100% FIK li issiqlik dvigateli mavjud emas.", lesson_order=2),
    _q("th_ex_05", "Nega zamonaviy bug‘-gaz qurilmasi (BGQ) an’anaviy bug‘ IES ga qaraganda 30–38% kamroq tabiiy gaz sarflaydi?", ["Chunki suv ishlatmaydi", "Gaz turbinasining 550 °C chiqindi gazlari qozon-utilizatorda bug‘ hosil qilib 2-turbinani aylantiradi (FIK 55–60%)", "Faqat ko‘mirda ishlaydi", "Kondensator harorati 0 °C bo‘ladi"], 1, "BGQ Brayton va Renkin sikllarini birlashtirib, umumiy elektr FIK ni 55–60% ga chiqaradi.", lesson_order=3),
    _q("th_ex_06", "Bug‘ IES da qozon bug‘i 540 °C (813 K), kondensator 30 °C (303 K). Real elektr FIK 38% bo‘lib 100 MW elektr berayotgan bo‘lsa, qozonda sekundiga qancha issiqlik quvvati olinmoqda?", ["100,0 MW", "163,2 MW", "263,2 MW", "380,0 MW"], 2, "Q1 = N_e / η_e = 100 / 0,38 = 263,2 MW.", lesson_order=3),
    _q("th_ex_07", "Suv va bug‘ orasidagi chegara yo‘qolib, yashirin bug‘lanish issiqligi r = 0 ga teng bo‘ladigan kritik nuqta parametrlari qaysilar?", ["p = 1,0 MPa, t = 179,9 °C", "p = 10,0 MPa, t = 311,0 °C", "p = 22,06 MPa, t = 374,0 °C", "p = 0,1 MPa, t = 100,0 °C"], 2, "Suvning kritik nuqtasi p_kr = 22,06 MPa va t_kr = 374,0 °C.", lesson_order=4),
    _q("th_ex_08", "Qozon quvurlarini kalsiy/magniy quyqasi va kislorod korroziyasidan himoya qilish uchun qaysi ikki texnologik bosqich shart?", ["Filtrlash va bo‘yash", "Kimyoviy suv tozalash (KST) va atmosfera deaeratsiyasi (104 °C)", "Faqat sovutish va bosim oshirish", "Drossellash va kondensatsiya"], 1, "KST qattiqlik tuzlarini, deaerator (104 °C) esa erigan O2 va CO2 gazlarini yo‘qotadi.", lesson_order=4),
    _q("th_ex_09", "Ko‘p qatlamli devorda (g‘isht 380 mm, R1 = 0,655 + mineral paxta 80 mm, R2 = 2,000) asosiy harorat pasayishi qaysi qatlamda sodir bo‘ladi?", ["G‘isht devorda", "Termik qarshiligi eng katta bo‘lgan mineral paxta izolyatsiyasida", "Har ikki qatlamda teng", "Faqat ichki havo qatlamida"], 1, "Harorat pasayishi qatlamning termik qarshiligiga (R_i = δ_i/λ_i) proporsional bo‘ladi.", lesson_order=5),
    _q("th_ex_10", "Po‘lat quvur devorida (λ = 45) suv tomonidan 3 mm quyqa (λ = 1,0) hosil bo‘lganda umumiy issiqlik uzatish koeffitsiyenti k qanday o‘zgaradi?", ["15% atrofida pasayadi va devor qizish xavfi ortadi", "O‘zgarmaydi", "2 barobar ortadi", "Faqat bosim pasayadi"], 0, "3 mm quyqaning termik qarshiligi (0,003) 4 mm po‘lat devor qarshiligidan (0,00009) 33 marta katta.", lesson_order=6),
    _q("th_ex_11", "Issiq suv 110 °C → 70 °C, sovuq suv 20 °C → 60 °C bo‘lganda qarama-qarshi oqimli IAA ning o‘rtacha logarifmik harorat bosimi Δt_o‘rt qancha?", ["36,4 °C", "40,0 °C", "50,0 °C", "90,0 °C"], 2, "Qarama-qarshi oqimda har ikki uchda Δt1 = 110−60 = 50 °C va Δt2 = 70−20 = 50 °C → Δt_o‘rt = 50,0 °C.", lesson_order=7),
    _q("th_ex_12", "Tabiiy gaz qozonida (Q_i^r = 34 MJ/m³, η_q = 0,92) foydali quvvat Q_f = 2,0 MW bo‘lsa, soatlik gaz sarfi taxminan qancha?", ["64 m³/soat", "115 m³/soat", "230 m³/soat", "460 m³/soat"], 2, "B = 2,0 / (34 · 0,92) = 0,06394 m³/s → B_soat = 0,06394 · 3600 ≈ 230,2 m³/soat.", lesson_order=8),
    _q("th_ex_13", "Qozonxona ishlatishda mo‘ridan chiqayotgan tutun gazi harorati me’yordan 20 °C ga oshib ketsa, bu qanday oqibat beradi?", ["Qozon FIK 5% ortadi", "Tutun gazi yo‘qotishi q2 taxminan 1% ga ortib, ortiqcha gaz sarflanadi", "Korroziya to‘xtaydi", "Deaerator bug‘ sarfi nolga tushadi"], 1, "Chiqish tutun gazi haroratining har 15–20 °C oshishi q2 ni ~1% ga ko‘paytiradi.", lesson_order=8),
    _q("th_ex_14", "Toshkentdagi burchak xonasida devor (F = 18 m², R0 = 1,20) va deraza (F = 4 m², R0 = 0,42), Δt = 35 °C (n = 1,0). Jami transmissiya issiqlik yo‘qotishi qancha?", ["525 W", "333 W", "858 W", "1240 W"], 2, "Q_dev = (18/1,20)·35 = 525 W; Q_der = (4/0,42)·35 ≈ 333 W; Q_tr = 525 + 333 = 858 W.", lesson_order=9),
    _q("th_ex_15", "MID MI-004 bo‘yicha issiqlik hisoblagichining harorat juftligi xatoligi E_t = ±(0,5 + 3·Δθ_min/Δθ)%. Δθ_min = 3 K va ishchi Δθ = 20 K bo‘lsa, E_t qancha?", ["±0,50%", "±0,95%", "±2,75%", "±5,00%"], 1, "E_t = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95%.", lesson_order=10),
]
