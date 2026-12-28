"""Idempotent startup seeder for Energy Academy UZ official handbooks (RAG + pgvector).

Purges all legacy foreign open-access books (`source_provider == 'open_access_catalog'`)
and indexes the user's authoritative Uzbek handbooks chunk-by-chunk for the 7-agent AI system.
"""

import asyncio
import hashlib
import math
import re

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.db.open_books_catalog import ACADEMY_BOOKS_CATALOG
from app.models.research import DocumentChunk, ResearchDocument

_DOMAIN_TO_CATEGORY = {
    "thermal": "thermal_engineering",
    "solar": "solar_pv",
    "electrical": "electrical_power",
    "audit": "energy_audit",
}

THERMAL_HANDBOOK_CHUNKS: list[dict[str, object]] = [
    {
        "chapter": "1-dars. Issiqlik energetikasi, holat parametrlari va SI birliklar tizimi",
        "pages": (3, 6),
        "text": (
            "Issiqlik energetikasi yoqilg‘i (tabiiy gaz, ko‘mir, mazut) energiyasini IES, IEM va qozonxonalarda elektr hamda issiqlik energiyasiga aylantiradi. "
            "Ishchi jismning holatini uchta parametr belgilaydi: absolyut bosim p (Pa), absolyut harorat T (K) va solishtirma hajm v = V/m = 1/ρ (m³/kg). "
            "Absolyut bosim: p_abs = p_bar + p_ort (manometr ortiqcha bosimni ko‘rsatadi) yoki p_abs = p_bar - p_vak (kondensatorda vakuum). "
            "Harorat: T = t + 273,15 K, haroratlar farqi ΔT = Δt. Ideal gaz holat tenglamasi (Klapeyron–Mendeleyev): p·V = m·R·T, R = R_μ/M (R_μ = 8314 J/(kmol·K), havo uchun R ≈ 287 J/(kg·K)). "
            "SI konvertatsiyasi: 1 kkal = 4,1868 kJ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat; 1 Gkal/soat = 1,163 MW; 1 MPa = 10 bar ≈ 10,197 at; 1 t/soat = 0,2778 kg/s."
        ),
        "formulas": ["v = V/m = 1/ρ", "p_abs = p_bar + p_ort", "p·V = m·R·T", "1 Gkal/soat = 1,163 MW"],
    },
    {
        "chapter": "2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari",
        "pages": (7, 10),
        "text": (
            "Suvning solishtirma issiqlik sig‘imi c ≈ 4,19 kJ/(kg·K), havoniki c_p ≈ 1,005 kJ/(kg·K) (suv havodan ~4 marta ko‘p issiqlik tashiydi). "
            "Mayer tenglamasi: c_p - c_v = R; adiabata ko‘rsatkichi k = c_p/c_v (havo uchun k ≈ 1,4). Entalpiya h = u + p·v (kJ/kg). "
            "Termodinamikaning 1-qonuni: yopiq tizimda q = Δu + l, oqimda q = Δh + l_tex. Izolyatsiyalangan bug‘ turbinasida (q = 0) texnik ish l_tex = h1 - h2, quvvat N_i = D·(h1 - h2). "
            "4 ta asosiy jarayon: izoxorik (v = const, l = 0), izobarik (p = const, q = Δh), izotermik (T = const, p1v1 = p2v2), adiabatik (q = 0, p1v1^k = p2v2^k). "
            "2-qonun (Klauzius va Kelvin–Plank): issiqlikni 100% ishga aylantirib bo‘lmaydi; real qaytmas jarayonlarda entropiya (s) ortadi va foydali ish qobiliyati (eksergiya) kamayadi; real turbina nisbiy ichki FIK η_oi = 82–88%."
        ),
        "formulas": ["q = Δu + l", "q = Δh + l_tex", "c_p - c_v = R", "Δs = q/T"],
    },
    {
        "chapter": "3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin, Brayton va BGQ",
        "pages": (11, 14),
        "text": (
            "Issiqlik siklining termik FIK: η_t = (q1 - q2)/q1 = 1 - q2/q1. Ideal Karno sikli maksimal nazariy chegara beradi: η_K = 1 - T2/T1 (faqat Kelvin haroratlariga bog‘liq). "
            "Renkin sikli (bug‘ IES): 4 ta asosiy qurilma — ta’minlash nasosi, bug‘ qozoni, bug‘ turbinasi, kondensator; elektr FIK 35–42% (500–565 °C). "
            "Brayton sikli (gaz turbinasi, GTQ): kompressor, yonish kamerasi (1000–1300 °C), gaz turbinasi; elektr FIK 32–38%, chiqish gazlari 500–600 °C. "
            "Kombinatsiyalangan bug‘-gaz qurilmasi (BGQ / CCGT — Toshkent, Navoiy, To‘raqo‘rg‘on, Talimarjon, Sirdaryo BGQ): gaz turbinasidan chiqayotgan 550 °C gazlar qozon-utilizatorda bug‘ hosil qilib bug‘ turbinasini aylantiradi; elektr FIK 55–60%, tabiiy gazni 30–38% tejaydi. "
            "Kogeneratsiya (IEM): elektr + shahar isitish issiqligi, umumiy yoqilg‘i samaradorligi 75–85%."
        ),
        "formulas": ["η_t = 1 - q2/q1", "η_K = 1 - T2/T1"],
    },
    {
        "chapter": "4-dars. Suv va suv bug‘i, S. L. Rivkin jadvallari va deaeratsiya",
        "pages": (15, 18),
        "text": (
            "O‘zgarmas bosimda suvning bug‘lanishi 4 bosqichdan o‘tadi: qaynashgacha qizish, qaynash va nam to‘yingan bug‘ (0 < x < 1, t = t_s = const), quruq to‘yingan bug‘ (x = 1, h'' = h' + r) va o‘ta qizdirilgan bug‘ (t > t_s). "
            "Nam bug‘ entalpiyasi: h_x = h' + x·r. Rivkin jadvallari: 0,1 MPa (1 bar) da t_s = 99,6 °C, h' = 417,5, r = 2257,9, h'' = 2675,4 kJ/kg; 1,0 MPa (10 bar) da t_s = 179,9 °C, h' = 762,6, r = 2014,8, h'' = 2777,4 kJ/kg; 10 MPa da t_s = 311,0 °C. Kritik nuqta: p_kr = 22,06 MPa, t_kr = 374,0 °C (r = 0). "
            "X. A. Alimov (ToshDTU, 2022) bo‘yicha suv tayyorlash: kalsiy/magniy quyqasiga qarshi kimyoviy suv tozalash (KST, 25–30 °C) va erigan O2/CO2 korroziyasiga qarshi atmosfera deaeratori (~0,12 MPa, 104 °C)."
        ),
        "formulas": ["h_x = h' + x·r", "r = h'' - h'", "D_d·(h'' - h_d) = G_suv·(h_d - h_suv)"],
    },
    {
        "chapter": "5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar",
        "pages": (19, 22),
        "text": (
            "M. A. Mixeyev bo‘yicha issiqlik 3 usulda uzatiladi: issiqlik o‘tkazuvchanlik (konduksiya), konveksiya va nurlanish (radiatsiya). "
            "Furye qonuni (tekis devor): q = (λ/δ)·(t1 - t2) = (t1 - t2)/R; ko‘p qatlamli devorda R_um = Σ(δ_i / λ_i). "
            "Materiallarning λ (W/(m·K)) qiymatlari: mis 380–400, po‘lat 45–50, temir-beton 1,69–2,04, pishgan g‘isht 0,56–0,70, suv 0,60, harakatsiz havo 0,026, mineral paxta 0,038–0,048, penopolistirol (EPS/XPS) 0,032–0,040. "
            "Silindrik quvur va izolyatsiya orqali chiziqli issiqlik oqimi: q_l = 2πλ(t1 - t2) / ln(d2/d1) (W/m). 80 mm mineral paxta 380 mm g‘isht devor issiqlik yo‘qotishini ~4 barobar kamaytiradi."
        ),
        "formulas": ["q = (t1 - t2) / R_um", "R_um = Σ(δ_i / λ_i)", "q_l = 2πλ(t1 - t2) / ln(d2/d1)"],
    },
    {
        "chapter": "6-dars. Konveksiya, nurlanish va umumiy issiqlik uzatish (k)",
        "pages": (23, 26),
        "text": (
            "Nyuton–Rixman qonuni: q = α·(t_dev - t_suy), Q = α·F·Δt. ShNQ/Malyavina qiymatlari: ichki devor α_ich = 8,7 W/(m²·K), tashqi devor α_tash = 23,0 W/(m²·K); majburiy havo 15–150, majburiy suv 1000–10000, qaynash/kondensatsiya 4000–20000 W/(m²·K). "
            "O‘xshashlik sonlari: Reynolds Re = w·d/ν (laminar Re < 2300, turbulent Re > 10000), Prandtl Pr, Nusselt Nu = α·d/λ. "
            "Stefan–Bolsman nurlanish qonuni: q = ε·σ0·T⁴ = ε·5,67·(T/100)⁴ (qozon o‘txonasida 80–90% issiqlik nurlanish orqali o‘tadi; yaltiroq alyuminiy folga ε ≈ 0,05–0,10 nurlanishni 9 barobar kamaytiradi). "
            "Umumiy issiqlik uzatish: R0 = 1/α1 + Σ(δ_i/λ_i) + 1/α2, k = 1/R0, Q = k·F·(t_f1 - t_f2). k doim eng kichik α dan kichik bo‘ladi; 3 mm quyqa (λ ≈ 1,0) qozon issiqlik uzatishini ~15% pasaytiradi."
        ),
        "formulas": ["q = α·Δt", "q = ε·σ0·T⁴", "R0 = 1/α1 + Σ(δ_i/λ_i) + 1/α2", "k = 1/R0"],
    },
    {
        "chapter": "7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi",
        "pages": (27, 30),
        "text": (
            "IAA turlari: rekuperativ (sirtli — qobiq-quvurli, plastinkali), aralashtiruvchi (kontaktli — deaerator, gradirnya) va regenerativ (aylanma havo qizdirgich). "
            "Qarama-qarshi oqim har doim to‘g‘ri oqimdan samaraliroq (yuzani 15–30% kamaytiradi va sovuq muhitni issiq muhit chiqish haroratidan balandroq qizdira oladi). "
            "Asosiy tenglamalar: Q = G1·cp1·(t1' - t1'') = G2·cp2·(t2'' - t2') = k·F·Δt_o‘rt. O‘rtacha logarifmik harorat bosimi: Δt_o‘rt = (Δt_katta - Δt_kichik) / ln(Δt_katta / Δt_kichik). "
            "Plastinkali IAA (k = 3000–6000 W/(m²·K)) qobiq-quvurli IAA (800–1500 W/(m²·K)) dan 3–4 barobar yuqori issiqlik uzatishga ega va zamonaviy bino ITP larida standart hisoblanadi."
        ),
        "formulas": ["Q = G·c_p·Δt = k·F·Δt_o‘rt", "Δt_o‘rt = (Δt_katta - Δt_kichik) / ln(Δt_katta / Δt_kichik)"],
    },
    {
        "chapter": "8-dars. Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari",
        "pages": (31, 33),
        "text": (
            "Qozon qizish yuzalari: o‘txona va ekran quvurlari, baraban, bug‘ o‘ta qizdirgich (400–565 °C), suv ekonomayzeri va havo qizdirgich («dum» yuzalari, FIK ni 8–12% oshiradi). "
            "Quyi yonish issiqligi Q_i^r: O‘zbekiston tabiiy gazi 33,5–35,5 MJ/m³, Angren qo‘ng‘ir ko‘miri 12–15 MJ/kg, mazut ~40 MJ/kg; 1 kg shartli yoqilg‘i = 29,31 MJ = 7000 kkal. "
            "Teskari issiqlik balansi: η_q = 100 - (q2 + q3 + q4 + q5 + q6); eng katta yo‘qotish — tutun gazlari q2 (4–8%), tabiiy gazda q4 = q6 = 0. Yoqilg‘i sarfi B = Q_f / (Q_i^r · η_q). "
            "Alimov bo‘yicha yordamchi tugunlar: RSQ, uzluksiz puflash separatori, kondensat baki va deaerator. Gaz qozonlari me’yoriy FIK 90–94%, chiqish tutun gazi 110–145 °C, optimal ortiqcha havo α_havo = 1,05–1,15."
        ),
        "formulas": ["η_q = 100 - (q2 + q3 + q4 + q5 + q6)", "B = Q_f / (Q_i^r · η_q)"],
    },
    {
        "chapter": "9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari",
        "pages": (34, 37),
        "text": (
            "ShNQ 2.04.07-22 «Issiqlik tarmoqlari» (10.11.2022, №198, Adliya №125): 200 °C / 2,5 MPa gacha issiq suv va 350 °C / 4,0 MPa gacha bug‘ tarmoqlarini belgilaydi. "
            "Tarmoq bosqichlari: magistral, taqsimlovchi (MIP dan) va tarmoqlanish (ITP/ABT gacha). Yopiq tizimlarga va avtomatlashtirilgan boshqaruv tugunlariga (ABT) o‘tish ustuvor. "
            "Malyavina (2007): bino issiqlik yo‘qotishi = transmissiya Q_tr = Σ(F_i / R_0i)·(t_ichki - t_tashqi)·n + infiltratsiya Q_inf. Toshkent uchun t_tashqi ≈ -15 °C, t_ichki = +20 °C. "
            "ShNQ 2.01.18-24 (14.01.2025, №01/2-4, Adliya №330): 2000 < D_d ≤ 3000 zonada (Toshkent) normativ q_ov: 1 qavatli MTT 100 W/m², 2 qavatli MTT 61 W/m², 2 qavatli maktab 72 W/m², 3 qavatli maktab 50 W/m², 2 qavatli litsey 73 W/m², 3 qavatli litsey 52 W/m²."
        ),
        "formulas": ["Q_tr = Σ(F_i / R_0i)·(t_ichki - t_tashqi)·n", "Q = q_ov · A"],
    },
    {
        "chapter": "10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi",
        "pages": (38, 41),
        "text": (
            "EN 1434-1:2022 va MID 2014/32/EU MI-004: issiqlik hisoblagichi 3 qismdan iborat — oqim datchigi (ultratovushli/elektromagnit/mexanik), juftlangan harorat datchiklari (Pt500/Pt100, EN 60751) va elektron kalkulyator. "
            "Asosiy tenglama: Q ≈ V · k_t · (θ1 - θ2). Aniqlik sinflari: 1-sinf (magistral/IEM), 2-sinf (ko‘p qavatli uy/ITP), 3-sinf (xonadon). MPE harorat juftligi: E_t = ±(0,5 + 3·Δθ_min/Δθ)%, afzal Δθ_min = 3 K. "
            "Montaj qoidasi: oqim datchigidan oldin ≥ 5DN–10DN to‘g‘ri quvur + filtr, keyin ≥ 3DN–5DN. Past-ΔT sindromi (Δθ = 3–5 °C) nasos elektr sarfini 3–4 barobar oshiradi va hisoblagich xatoligini keskin kuchaytiradi. "
            "Tejamkorlikning 5 chorasi: ABT (15–25%, SPB ~1,5 yil), quvur izolyatsiyasi (75–85% yo‘qotishni kamaytiradi, SPB < 1 yil), gidravlik balanslash va termoregulyatorlar (10–15%), qozon tutun gazi nazorati (3–7%), devor/deraza issiqlik himoyasi (35–50%)."
        ),
        "formulas": ["Q = V · k_t · (θ1 - θ2)", "E_t = ±(0,5 + 3·Δθ_min / Δθ) %"],
    },
]


SOLAR_HANDBOOK_CHUNKS: list[dict[str, object]] = [
    {
        "chapter": "1-dars. Quyosh energetikasi, quyosh radiatsiyasi (GHI/DNI/DHI/POA) va O‘zbekiston salohiyati",
        "pages": (3, 5),
        "text": (
            "Quyosh doimiysi 1361 W/m², standart sinov sharoiti (STC) 1000 W/m², AM 1,5, 25 °C. "
            "Irradiance (W/m²) oniy quvvat, Irradiation (kVt·soat/m²) jami energiya. "
            "FES hisobida qiya panel tekisligiga tushadigan POA (H_POA) ishlatiladi. "
            "O‘zbekistonda 300+ quyoshli kun, 1 kWp FES yiliga 1 360–1 666 kVt·soat beradi (Toshkent 33°/180° — 1 542, Farg‘ona 1 465, Samarqand 1 585, Buxoro 1 615, Navoiy 1 630, Qashqadaryo/Surxondaryo 1 660). "
            "Kunlik generatsiya: E_kun = P_nom · PSH · PR (O‘zbekistonda PR = 0,78–0,82)."
        ),
        "formulas": ["E_kun = P_nom·PSH·PR", "E_yil = P_nom·Y_sol"],
    },
    {
        "chapter": "2-dars. Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika",
        "pages": (6, 8),
        "text": (
            "95%+ panellar kremniydan (Si, n-tur fosfor, p-tur bor) tayyorlanadi; bitta element 0,55–0,68 V DC beradi. "
            "Asosiy nuqtalar: Voc, Isc, MPP (Vmp, Imp), to‘ldirish koeffitsiyenti FF = (Vmp·Imp)/(Voc·Isc) ≈ 0,76–0,83, FIK η = Pmax/(S·E)·100% ≈ 21–23,5%. "
            "Harorat +1 °C oshganda Voc −0,26–0,30%, Pmax −0,30–0,36% pasayadi (yozda 65–70 °C da −12–16%). "
            "Qishda −15 °C da Voc keskin ko‘tariladi: Voc(T) = Voc[1 + (T − 25)·β_T/100] (+11,2%)."
        ),
        "formulas": ["FF = (Vmp·Imp)/(Voc·Isc)", "η = Pmax/(S·E)·100%", "Voc(T) = Voc[1 + (T - 25)·β_T/100]"],
    },
    {
        "chapter": "3-dars. Quyosh panellari turlari (PERC, N-type TOPCon, HJT, Half-Cut, Bifacial) va datasheet",
        "pages": (9, 11),
        "text": (
            "O‘zbekiston issiq iqlimi uchun eng optimal tanlov — N-type TOPCon Half-Cut (FIK 22,0–23,2%, γ_P = −0,29 %/°C, 1-yil −1%, keyin −0,40%/yil, 30 yil kafolat). "
            "Half-Cut ichki qarshilikni 4 barobar kamaytiradi. Bifacial faqat 0,8–1,2 m balandda +5–15% albedo beradi. "
            "STC (1000 W/m², 25 °C) vs NOCT/NMOT (800 W/m², 20 °C, 1 m/s). Pasport parametrlari: V_sys = 1500 V DC, I_max_fuse = 25–30 A, 3 ta baypas diod (hot-spot himoyasi), 5400 Pa qor / 2400 Pa shamol, IP68."
        ),
        "formulas": ["V_sys = 1500 V DC", "I_max_fuse = 25-30 A"],
    },
    {
        "chapter": "4-dars. Panel joylashuvi: qiyalik burchagi, azimut va 21-dekabr soya hisobi",
        "pages": (12, 14),
        "text": (
            "O‘zbekistonda panellar qat’iy janubga (180°) qaratiladi (±20–30° yo‘qotish 2–4%, shimol 35–45%). "
            "Optimal qiyalik: β_opt = 0,568·φ + 14,5° (Toshkentda nazariy 38°, amalda 30–33°; yozgi 15–20°; qishki Off-Grid 55–60°). "
            "Qatorlararo masofa 21-dekabr 09:00–15:00 bo‘yicha d = h/tan(α) + L·cos(β) dan topiladi. "
            "Bitta soya butun ketma-ket string quvvatini 30–60% tushiradi va hot-spot chaqiradi."
        ),
        "formulas": ["β_opt = 0,568·φ + 14,5°", "d = h/tan(α) + L·cos(β)"],
    },
    {
        "chapter": "5-dars. Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string hisobi",
        "pages": (15, 17),
        "text": (
            "Invertor (FIK 97–98,8%) DC→AC 220/380 V 50 Hz o‘zgartirish, MPPT, anti-islanding va monitoring (FusionSolar, Solarman, iSolarCloud) bajaradi. "
            "On-Grid tarmoq o‘chganda xavfsizlik uchun o‘chadi; Gibrid 10–20 ms da akkumulyatorga (UPS) o‘tadi. "
            "String hisobi: N_max = ⌊V_max_inv / Voc(T_min)⌋, N_min = ⌈V_MPPT_min / Vmp(T_max)⌉. "
            "Optimal DC/AC nisbati 115–130% (maks 150%); bitta MPPT dagi parallel stringlar bir xil bo‘lishi shart (farq ≤ 5%)."
        ),
        "formulas": ["N_max = ⌊V_max_inv / Voc(T_min)⌋", "N_min = ⌈V_MPPT_min / Vmp(T_max)⌉"],
    },
    {
        "chapter": "6-dars. Akkumulyatorlar va BESS (LiFePO4, DOD, C-rate, BMS va 4S arxitektura)",
        "pages": (18, 20),
        "text": (
            "LiFePO4 (LFP) 5 000–6 500+ sikl, DOD 80–90%, FIK 95%, 0,5C–1C va ichki BMS (CAN/RS485) bilan GEL/AGM dan ustun. "
            "Uy-joy gibrid LV 48 V / 51,2 V; sanoat BESS HV 160–800 V/1500 V va 4S arxitektura (BMU/BCU → PCS → EMSU → EMS/Cloud). "
            "Sig‘im: C = E_tungi / (U · DOD · η); DC avtomat I_avt = 1,25 · P_max / U. "
            "LiFePO4 da Float Charge va Equalization o‘chirilishi shart."
        ),
        "formulas": ["C = E_tungi / (U·DOD·η)", "I_avt = 1,25·P_max/U"],
    },
    {
        "chapter": "7-dars. Kabellar (PV1-F / H1Z2Z2-K), elektr himoyasi (gPV, SPD) va yerga ulash (PUE)",
        "pages": (21, 22),
        "text": (
            "DC liniyada faqat IEC 62930 / EN 50618 1500 V DC UV quyosh kabeli (4–6 mm²) ishlatiladi. "
            "Kuchlanish tushishi: ΔU = 2·L·I·ρ / S (ρ_Cu ≈ 0,020); me’yor DC ≤ 2% (yaxshisi ≤ 1%), AC ≤ 3%, jami ≤ 5%. "
            "DC yoy o‘chmagani uchun oddiy AC avtomat taqiqlanadi! gPV saqlagich (IEC 60269-6): 1,5·Isc ≤ In ≤ Imax_fuse. "
            "DC SPD (IEC 61643-31): Uc ≥ 1,15·Voc(T_min). Yerga ulash (PUE): R_PE ≤ 4 Ω."
        ),
        "formulas": ["ΔU = 2·L·I·ρ/S", "1,5·Isc ≤ In ≤ Imax_fuse", "Uc ≥ 1,15·Voc(T_min)", "R_PE ≤ 4 Ω"],
    },
    {
        "chapter": "8-dars. O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozi va tarmoqqa ulash",
        "pages": (23, 25),
        "text": (
            "PQ-57 va VMQ-247 («Quyoshli xonadon»): aholi tarmoqqa uzatgan 1 kVt·soat uchun 1 000 so‘m soliqsiz subsidiya. "
            "VMQ-243 (01.06.2026): yuridik shaxslar II guruh 1 100 so‘m, ortiqcha elektrni sotish 80% = 880 so‘m/kVt·soat (10 yillik shartnoma). "
            "O‘RQ-1014: 3 yil (≤100 kW) yoki 10 yil (≥25% BESS bilan) mol-mulk va yer solig‘idan ozod. "
            "VMQ-610/555: ≤20 kW soddalashtirilgan; transformator chegarasi P_FES_max ≤ S_tr · cos φ · 0,40."
        ),
        "formulas": ["P_FES_max ≤ S_tr·cosφ·0,40"],
    },
    {
        "chapter": "9-dars. FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE / SPB)",
        "pages": (26, 28),
        "text": (
            "5 bosqich: Site Survey → Uskuna tanlash → PVsyst/PV*SOL simulyatsiya → Ishchi loyiha (SLD/AutoCAD) → TEA. "
            "PR = E_AC / (P_nom · H_POA) · 100% (O‘zbekistonda 80–85% a’lo, 75–80% me’yoriy, 65–75% pasaygan, <65% nosozlik). "
            "PVsyst ehtimolliklari: P50, P75 ≈ 0,96·P50, P90 ≈ 0,91·P50. "
            "Korxona 100 kWp On-Grid FES SPB ≈ 3,5–4,5 yil, 20 yillik LCOE ≈ 270 so‘m/kVt·soat."
        ),
        "formulas": ["PR = E_AC/(P_nom·H_POA)·100%", "LCOE = (CAPEX + ΣOPEX)/ΣE_AC", "SPB = CAPEX/F_yil"],
    },
    {
        "chapter": "10-dars. FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va xavfsizlik",
        "pages": (29, 31),
        "text": (
            "O‘z DSt/IEC 62446-1:2021 bo‘yicha 5 majburiy test: vizual/MC4 (turli markalarni aralashtirmaslik), R_PE ≤ 4 Ω, qutblilik va string Voc farqi ≤ 5%, R_iso > 1 MΩ, tok + teplovizor. "
            "Panellarni yuvish: salqin payt (ΔT ≤ 10 °C, termoshok oldini olish), pH 6,5–8,5, bosim ≤ 0,7 MPa (7 bar), yumshoq neylon cho‘tka. "
            "Yong‘in #1 sababi — bo‘sh MC4 va DC klemmalar. O‘chirish tartibi: avval AC avtomat, keyin DC uzgich."
        ),
        "formulas": ["R_PE ≤ 4 Ω", "R_iso > 1 MΩ", "ΔT ≤ 10 °C", "p ≤ 0,7 MPa"],
    },
]


ELECTRICAL_HANDBOOK_CHUNKS: list[dict[str, object]] = [
    {
        "chapter": "1-dars. Elektr energiya tizimi, kuchlanish pog‘onalari va PUE ishonchlilik toifalari",
        "pages": (3, 5),
        "text": (
            "Elektr energiya tizimi (EET) 4 bo‘g‘indan iborat: Generatsiya (6–24 kV) → Magistral tarmoq (110/220/500 kV) → Taqsimlash tarmog‘i (35/10/6/0,4 kV) → Iste’molchi (220/230 V va 380/400 V, 50 Hz). "
            "Kuchlanishni 10 marta oshirish tokni 10 marta va issiqlik isrofini (I²·R) 100 marta kamaytiradi. "
            "PUE bo‘yicha ishonchlilik toifalari: I-toifa (2 mustaqil manba + AVR; alohida guruhga 3-manba — UPS/dizel), II-toifa (2 manba, qo‘lda o‘tkazish), III-toifa (1 manba, uzilish ≤ 24 soat)."
        ),
        "formulas": ["P = U·I", "ΔP = I²·R"],
    },
    {
        "chapter": "2-dars. Elektr kattaliklari, Om qonuni va uch fazali zanjirlar (Y / Δ)",
        "pages": (6, 8),
        "text": (
            "Om qonuni I = U/R; o‘tkazgich qarshiligi R = ρ·l/S (mis ρ_Cu = 0,018–0,020, alyuminiy ρ_Al = 0,029–0,031 Ω·mm²/m). "
            "Uch fazali tizimda (120° fazaviy siljish): Yulduz (Y) da U_lin = √3·U_f (380/220 V), I_lin = I_f; Uchburchak (Δ) da U_lin = U_f, I_lin = √3·I_f. "
            "3 fazali yuklama toki: I_3f = P / (√3 · U_lin · cos φ) (100 kW, 380 V, cos φ = 0,85 da I ≈ 178,7 A)."
        ),
        "formulas": ["I = U/R", "R = ρ·l/S", "U_lin = √3·U_f", "I_3f = P/(√3·U_lin·cos φ)"],
    },
    {
        "chapter": "3-dars. Aktiv, reaktiv va to‘la quvvat (S/P/Q) hamda reaktiv quvvatni kompensatsiyalash (UKRM)",
        "pages": (9, 11),
        "text": (
            "Quvvat uchburchagi: S = √(P² + Q²) (kVA), P = S·cos φ (kW), Q = S·sin φ = P·tan φ (kVAr). "
            "Reaktiv quvvat (Q) elektr dvigatellar va transformatorlarda magnit maydon yaratadi, lekin tarmoqni yuklaydi va isrofni oshiradi. "
            "UKRM kondensator quvvati: Q_k = P·(tan φ_1 − tan φ_2) (400 kW korxonada cos φ ni 0,75 dan 0,95 ga ko‘tarish uchun Q_k = 221,2 kVAr kerak, bu transformatorni 112 kVA ga bo‘shatadi). "
            "NavDKTU reaktiv balans sharti: ΣQ_G + ΣQ_kq ≥ ΣQ_yuk + ΣΔQ_tr + ΣΔQ_lin + Q_zax."
        ),
        "formulas": ["S = √(P² + Q²)", "Q_k = P·(tan φ_1 - tan φ_2)", "ΣQ_G + ΣQ_kq ≥ ΣQ_yuk + ΣΔQ_tr + ΣΔQ_lin + Q_zax"],
    },
    {
        "chapter": "4-dars. Elektr stansiyalari, yuklama grafiklari va tarmoq konfiguratsiyalari",
        "pages": (12, 14),
        "text": (
            "Generatsiya turlari: IES/BGQ (55–60% FIK, bazaviy yuklama), GES (1–2 daqiqada ishga tushib kechki 18:00–21:00 cho‘qqini qoplaydi), QES/ShES + BESS. "
            "Yuklama ko‘rsatkichlari: to‘ldirish koeffitsiyenti k_to‘l = P_o‘rt / P_max, maksimal yuklamadan foydalanish soatlari T_max = W_yil / P_max. "
            "Tarmoq sxemalari: Radial, Magistral va Halqasimon (ikki tomonlama ta’minot). "
            "Nominal kuchlanishni tanlash (Still formulasi): U_nom = 4,34 · √(L + 16·P) (25 MW, 45 km → 91,6 kV → 110 kV)."
        ),
        "formulas": ["k_to‘l = P_o‘rt/P_max", "T_max = W_yil/P_max", "U_nom = 4,34·√(L + 16·P)"],
    },
    {
        "chapter": "5-dars. Kuch transformatorlari, pasport parametrlari va N−1 zaxiralash",
        "pages": (15, 17),
        "text": (
            "Kuch transformatorlari FIK 98,5–99,5%. Pasport parametrlari: salt ishlash isrofi ΔP_0 (magnit o‘zakda, 8 760 soat o‘zgarmas), qisqa tutashuv isrofi ΔP_q (chulg‘amda, yuklama kvadratiga proporsional), qisqa tutashuv kuchlanishi u_k% (0,4 kV da 4,5–6%, 110 kV da 10,5%). "
            "I va II-toifa iste’molchilar uchun 2 ta bir xil transformator qo‘yiladi (N−1 qoidasi): bittasi o‘chganda ikkinchisi 40% avariya ortiqcha yuklamasini (kuniga 6 soatgacha) ko‘tarishi uchun S_nom ≥ S_max / 1,4 bo‘lishi shart."
        ),
        "formulas": ["S_nom ≥ S_max / 1,4", "ΔP_tr = ΔP_0 + ΔP_q·(S/S_nom)²"],
    },
    {
        "chapter": "6-dars. Havo (EUL) va kabel (XLPE) liniyalari hamda kesim tanlashning 4 mezoni",
        "pages": (18, 19),
        "text": (
            "Havo liniyasi (EUL — AS po‘lat-alyuminiy sim) arzon va ta’miri oson; Kabel liniyasi (KL — tikilgan polietilen XLPE) shaharlarda qo‘llaniladi va 2–4 barobar qimmat. "
            "PUE bo‘yicha kesim tanlashning 4 mezoni: 1) Iqtisodiy tok zichligi F_iqt = I_norm / j_iqt (alyuminiy/AS uchun 1,0–1,1 A/mm²); 2) Avariya rejimida qizish I_av ≤ I_rux (+70 °C); 3) Toj razryadi (korona: 110 kV ≥ AS-70, 220 kV ≥ AS-240); 4) Ruxsat etilgan kuchlanish yo‘qotishi ΔU%."
        ),
        "formulas": ["F_iqt = I_norm / j_iqt", "I_av ≤ I_rux"],
    },
    {
        "chapter": "7-dars. Kuchlanish yo‘qotishi, RPN/PBV rostlash va GOST 32144-2013 elektr sifati",
        "pages": (20, 21),
        "text": (
            "Kuchlanish yo‘qotishi: ΔU = (P·R + Q·X) / U_nom (kV). "
            "GOST 32144-2013 me’yorlari: 0,4 kV da normal og‘ish ±5%, chegaraviy ±10%; 110 kV da normal ≤ 5–10%, avariya ≤ 15%; chastota 50 Hz ±0,2 Hz (95% vaqt) va ±0,4 Hz (100% vaqt). "
            "Kuchlanishni rostlash: RPN (yuklama ostida avtomatik, ±9×1,78% = ±16%), PBV (uzilgan holatda qo‘lda, ±2×2,5% = ±5%) va UKRM (reaktiv quvvatni joyida kompensatsiyalash)."
        ),
        "formulas": ["ΔU = (P·R + Q·X) / U_nom", "ΔU% = (ΔU / U_nom)·100%"],
    },
    {
        "chapter": "8-dars. Elektr tarmoqlarida quvvat va energiya isroflari hamda τ metodi",
        "pages": (22, 23),
        "text": (
            "O‘zbekiston elektr tarmoqlarida o‘rtacha texnik isrof 10–13%. "
            "Liniyada maksimal quvvat isrofi: ΔP_lin = (P² + Q²) / U² · R. "
            "Transformatorlarda: ΔP_tr = n·ΔP_0 + (1/n)·ΔP_q·(S_max/S_nom)². "
            "Maksimal isroflar vaqti: τ = (0,124 + T_max / 10000)² · 8760 (soat/yil). "
            "Yillik energiya isrofi: ΔW_yil = ΔP_lin·τ + n·ΔP_0·8760 + ΔP_yuk,tr·τ."
        ),
        "formulas": ["ΔP_lin = (P² + Q²)/U² · R", "τ = (0,124 + T_max/10000)² · 8760", "ΔW_yil = ΔP_lin·τ + n·ΔP_0·8760 + ΔP_yuk,tr·τ"],
    },
    {
        "chapter": "9-dars. Qisqa tutashuv toklari, rele himoyasi (RZA), UZO va elektr xavfsizligi (PTB)",
        "pages": (24, 25),
        "text": (
            "Qisqa tutashuv turlari: 3 fazali K^(3) (eng og‘ir hisobiy), 2 fazali K^(2) va 1 fazali yerga K^(1) (tarmoqda 70–80%). "
            "Toklar: I_q^(3) = U_o‘rt / (√3 · Z_Σ), zarba toki i_zarb = √2 · k_zarb · I_q^(3). "
            "RZA 4 talabi: Selektivlik, Tezkorlik, Sezgirlik, Ishonchlilik. "
            "Himoya apparatlari: MCB/MCCB avtomatlar, UZO (30 mA / 0,04 s; AC > 50 mA hayot uchun xavfli), Vakuumli va SF₆ o‘chirgichlar. "
            "Yerga ulash qarshiligi R_PE ≤ 4 Ω; PTB 5 oltin qoidasi (uzish, bloklash, kuchlanish yo‘qligini tekshirish, yerga ulash, to‘siq/plakat)."
        ),
        "formulas": ["I_q^(3) = U_o‘rt/(√3·Z_Σ)", "i_zarb = √2·k_zarb·I_q^(3)", "R_PE ≤ 4 Ω"],
    },
    {
        "chapter": "10-dars. Texnik-iqtisodiy taqqoslash (Z) va zamonaviy Smart Grid (IEC 61850)",
        "pages": (26, 27),
        "text": (
            "Tarmoq variantlarini solishtirishda yillik keltirilgan xarajatlar mezoni ishlatiladi: Z = 0,12·K + C_am + ΔW_yil·β (eng kichik Z ga ega variant optimal). "
            "Smart Grid 4 tayanchi: 1) ASKUE (ikki tomonlama aqlli hisoblagichlar); 2) SCADA / EMS real vaqt dispecherlik boshqaruvi; 3) Taqsimlangan generatsiya (QES/FES + BESS); 4) Raqamli nimstansiya (IEC 61850 — optik tolali GOOSE va Sampled Values xabarlari)."
        ),
        "formulas": ["Z = 0,12·K + C_am + ΔW_yil·β"],
    },
]


AUDIT_HANDBOOK_CHUNKS: list[dict[str, object]] = [
    {
        "chapter": "1-dars. Energiya auditi nima? Maqsadi, turlari va O‘zbekiston qonunchiligi",
        "pages": (3, 5),
        "text": (
            "Energiya auditi YoER (elektr, gaz, issiqlik, suv) iste’moli va isrofini aniqlab, ECM rejasi va energetika pasporti beradi. "
            "VMQ-690 (19.10.2024): 4 tur (Dastlabki, Davriy 3–5 yil, Navbatdan tashqari, Ekspress ≤2 oy); "
            "majburiy chegara korxonalarda ≥500 t.sh.yo. yoki ≥250 t motor yoqilg‘isi, binolarda >200 m² (A–G toifalash). "
            "O‘RQ-940 (12-modda): ESKO modeli (tejalgan energiya pulidan qoplash). VMQ-673: aholi uy-joy auditi 100% subsidiya."
        ),
        "formulas": ["E_yil ≥ 500 t.sh.yo.", "A_bino > 200 m²"],
    },
    {
        "chapter": "2-dars. Energiya resurslari, o‘lchov birliklari va CO₂ emissiya hisobi",
        "pages": (6, 8),
        "text": (
            "E = P·t; E_yil = P·k_yuk·t_yil. Konversiya: 1 Gkal = 1 163 kVt·soat = 4,1868 GJ = 0,14286 t.sh.yo.; "
            "1 t.sh.yo. = 8 141 kVt·soat = 29,308 GJ; 1 m³ O‘zbekiston tabiiy gazi = 9,239 kVt·soat (33,26 MJ). "
            "EUI = E_jami / A (kVt·soat/(m²·yil)). IGES 2024 CO₂ omili: elektr 0,577 kg/kVt·soat, tabiiy gaz 1,96 kg/m³."
        ),
        "formulas": ["E = P·t", "M_CO2 = (E_el·0,577 + V_gaz·1,96)/1000"],
    },
    {
        "chapter": "3-dars. Energiya auditi bosqichlari va bazaviy ma’lumotlarni yig‘ish",
        "pages": (9, 11),
        "text": (
            "6 bosqichli sikl (VMQ-690 / ISO 50002-1): Shartnoma → 3 yil (bino) / 5 yil (sanoat) statistika → O‘lchovlar → Balans → ECM → Hisobot va A–G pasport. "
            "Hujjat haqqoniyligiga buyurtmachi, xulosaga auditor javobgar. Anomaliyalar («0,000 Gkal») taxmin qilinmaydi, aktda qayd etiladi. "
            "Ob-havo normalizatsiyasi: E_norm = E_fakt · (HDD_me’yor / HDD_fakt)."
        ),
        "formulas": ["EnPI = E_davr / X", "E_norm = E_fakt · (HDD_me’yor / HDD_fakt)"],
    },
    {
        "chapter": "4-dars. Instrumental tekshiruv va zamonaviy o‘lchov asboblari",
        "pages": (12, 14),
        "text": (
            "7 ta kalibrlangan asbob: Teplovizor, Elektr sifat analizatori, Tutun gazi analizatori, Ultratovushli sarf o‘lchagich (quvurni kesmasdan), Pirometr, Lyuksmetr, Termoanemometr/gigrometr. "
            "Teplovizor 4 oltin qoidasi: ΔT ≥ 10–15 °C, quyosh tushmasligi, shamol < 5 m/s, to‘g‘ri ε (g‘isht 0,92–0,95; yaltiroq metallda mat lenta). "
            "Ventilyatsiya sarfi: L_havo = 3 600 · F · v."
        ),
        "formulas": ["δ = |X_o‘lch − X_haq|/X_haq · 100%", "L_havo = 3600 · F · v"],
    },
    {
        "chapter": "5-dars. Bino to‘suvchi konstruksiyalarining issiqlik fizikasi (SHNQ 2.01.04)",
        "pages": (15, 17),
        "text": (
            "R₀ = 1/8,7 + Σ(δ_i/λ_i) + 1/23; U = 1/R₀. SHNQ 2.01.04-18/25: zamonaviy izolyatsiya λ ≤ 0,06 Vt/(m·K). "
            "Toshkent R₀ me’yorlari: devor 2,20–2,60, tom 3,20–3,60, Low-E deraza 0,55–0,70, pol 2,00–2,40 m²·K/Vt. "
            "Tashqi izolyatsiya devorni iliq zonada saqlaydi va shudring nuqtasini (~10,7 °C) tashqariga chiqarib mog‘or oldini oladi; 10 sm bazalt paxta g‘isht devor yo‘qotishini 4,1 baravar (75%) kamaytiradi."
        ),
        "formulas": ["R_0 = 1/8,7 + Σ(δ_i/λ_i) + 1/23", "U = 1/R_0"],
    },
    {
        "chapter": "6-dars. Binoning issiqlik balansi va issiqlik yo‘qotishlarini hisoblash",
        "pages": (18, 20),
        "text": (
            "Tipik yo‘qotishlar: devor 35%, deraza/eshik 22%, tom 18%, ventilyatsiya/infiltratsiya 15%, pol/ko‘priklar 10%. "
            "GSOP = (t_ich − t_is)·z_is (SHNQ 2.01.01-22: Nukus 3 334, Samarqand 2 421, Toshkent 2 341, Buxoro 2 180, Termiz 1 459 °C·sutka). "
            "Yillik isitish: Q_yil = 0,024 · GSOP · (H_tr + H_vent) − Q_tush (H_vent ≈ 0,34·n·V)."
        ),
        "formulas": ["GSOP = (t_ich − t_is)·z_is", "Q_yil = 0,024·GSOP·(H_tr + H_vent) − Q_tush"],
    },
    {
        "chapter": "7-dars. Elektr ta’minoti, yoritish, elektr motorlar va reaktiv quvvat auditi",
        "pages": (21, 23),
        "text": (
            "Sanoatda 60–70% elektr yuritmalarga, jamoat binolarida 25–40% yoritishga ketadi. "
            "LED chiroqlar 100–140 lm/Vt (35 000–50 000 soat, qoplanish 1–1,5 yil). "
            "Kubik qonun (VFD): P_2/P_1 = (n_2/n_1)³ — tezlikni 20% kamaytirish quvvatni ~49% qisqartiradi. "
            "cos φ < 0,92 bo‘lsa jarima xavfi tug‘iladi; UKRM orqali cos φ ≥ 0,95 ga ko‘tariladi."
        ),
        "formulas": ["P_2/P_1 = (n_2/n_1)³", "cos φ = P / √(P² + Q²)"],
    },
    {
        "chapter": "8-dars. Isitish, shamollatish, konditsiyalash (HVAC) va qozonxona auditi",
        "pages": (24, 26),
        "text": (
            "Tutun haroratini 20 °C pasaytirish qozon FIKini ~1% oshiradi; 1 mm quyqa 3–5% gaz isrofiga olib keladi. "
            "Kondensatsion qozon (FIK 95–98%) uchun qaytish suvi < 55 °C bo‘lishi shart. Ob-havo avtomatikasi 10–15% gaz tejaydi. "
            "Issiqlik nasosi COP = Q_issiq / E_elektr (SCOP 3,0 oddiy elektr qozondan 3 baravar tejamkor; O‘zbekistonda FES va VMQ-673 40% subsidiyasi bilan optimal)."
        ),
        "formulas": ["COP = Q_issiq / E_elektr", "C_1kVt·s = T_elektr / COP"],
    },
    {
        "chapter": "9-dars. Energiya tejash tadbirlari (ECM), iqtisodiy tahlil va VMQ-673 subsidiyalari",
        "pages": (27, 29),
        "text": (
            "ECM 3 toifasi: xarajatsiz (0–6 oy), kam xarajatli (1–3 yil: LED, izolyatsiya, VFD), kapital (4–10+ yil). "
            "SPP = I_0 / S_yil; NPV = Σ[CF_t/(1+r)^t] − I_0 (NPV > 0 foydali). Tadbirlar o‘zaro ta’siri ketma-ket hisoblanadi (30% + 18% → 42,6%). "
            "VMQ-673/277 subsidiyalari: uy-joy auditi 100%, quyosh/qozon 20%, issiqlik nasosi 40% (50 BHM gacha; 1 yilda yechilsa 100% qaytariladi)."
        ),
        "formulas": ["SPP = I_0 / S_yil", "NPV = Σ[CF_t/(1+r)^t] − I_0"],
    },
    {
        "chapter": "10-dars. Bino energiya toifasi (A–G), energetika pasporti va hisobot tayyorlash",
        "pages": (30, 32),
        "text": (
            "VMQ-690 (2-ilova) A–G toifalari δ = (E_fakt − E_etalon)/E_etalon · 100% bo‘yicha: A (<-40%), B (-40..-26%), C (-25..-11%), D (-10..+4%), E (+5..+14%), F (+15..+25%), G (>+25% mukammal ta’mir). "
            "VMQ-690 58-bandi: hisobot va energetika pasporti Maxsus elektron platformada («Energonazorat») ro‘yxatdan o‘tgach audit yakunlanadi. "
            "Doimiy nazorat uchun ISO 50001 (PDCA sikli) joriy etiladi."
        ),
        "formulas": ["δ = (E_fakt − E_etalon) / E_etalon · 100%"],
    },
]

HANDBOOK_CHUNKS_BY_BOOK_ID: dict[str, list[dict[str, object]]] = {
    "ea-uz-thermal-01": THERMAL_HANDBOOK_CHUNKS,
    "ea-uz-solar-02": SOLAR_HANDBOOK_CHUNKS,
    "ea-uz-electrical-03": ELECTRICAL_HANDBOOK_CHUNKS,
    "ea-uz-audit-04": AUDIT_HANDBOOK_CHUNKS,
}


def _deterministic_embedding(text: str, dim: int = 384) -> list[float]:
    """Build a normalized 384-dim deterministic bag-of-tokens embedding for pgvector."""
    vec = [0.0] * dim
    tokens = re.findall(r"[a-zA-Z0-9\u0400-\u04FF'‘’]{2,}", text.lower())
    if not tokens:
        return vec
    for tok in tokens:
        digest = hashlib.sha256(tok.encode("utf-8")).digest()
        idx = int.from_bytes(digest[:2], "big") % dim
        sign = 1.0 if (digest[2] & 1) == 0 else -1.0
        vec[idx] += sign
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [round(v / norm, 6) for v in vec]


async def seed_open_books(session: AsyncSession) -> dict[str, int]:
    """Purge old foreign open-access books and seed Energy Academy UZ official handbooks."""
    # 1. Remove legacy 12 foreign open-access books
    purge_res = await session.execute(
        delete(ResearchDocument).where(ResearchDocument.source_provider == "open_access_catalog")
    )
    purged = int(purge_res.rowcount or 0)

    created = 0
    updated = 0

    for book in ACADEMY_BOOKS_CATALOG:
        dedup_hash = hashlib.sha256(f"academy_book:{book['id']}".encode("utf-8")).hexdigest()
        category = _DOMAIN_TO_CATEGORY.get(book["domain"], book["domain"])
        book_chunks = HANDBOOK_CHUNKS_BY_BOOK_ID.get(str(book["id"]), [])
        existing = (
            await session.execute(
                select(ResearchDocument).where(ResearchDocument.dedup_hash == dedup_hash)
            )
        ).scalar_one_or_none()

        if existing is None:
            doc = ResearchDocument(
                dedup_hash=dedup_hash,
                category=category,
                original_title=book["title"],
                uzbek_title=book["title"],
                authors=[book["author"]],
                publication_year=book["year"],
                publisher="Energy Academy UZ",
                language=book["language"],
                doi_or_url=book["url"],
                license_info=book["license"],
                translation_status="completed",
                verification_status="verified",
                chapter_page_refs=[
                    {"chapter": str(c["chapter"]), "pages": f"{c['pages'][0]}-{c['pages'][1]}"}
                    for c in book_chunks
                ],
                source_provider="academy_official_handbook",
                pdf_url=book["url"],
                local_pdf_path=book["local_path"],
                copyright_mode=book["copyright_mode"],
                credibility_score=1.0,
                validation_score=1.0,
                abstract_original=book["summary_uz"],
                summary_uzbek=book["summary_uz"],
                document_type="book",
                is_indexed=True,
            )
            session.add(doc)
            await session.flush()

            for idx, ch in enumerate(book_chunks):
                ch_text = f"{ch['chapter']}. {ch['text']}"
                p_start, p_end = ch["pages"]
                session.add(
                    DocumentChunk(
                        document_id=doc.id,
                        chunk_index=idx,
                        chapter_title=str(ch["chapter"]),
                        page_start=int(p_start),
                        page_end=int(p_end),
                        content_original=ch_text,
                        content_uzbek=str(ch["text"]),
                        formulas=list(ch["formulas"]),
                        tables=[],
                        embedding=_deterministic_embedding(ch_text),
                        search_tsv=func.to_tsvector("simple", ch_text),
                    )
                )
            created += 1
        else:
            existing.uzbek_title = book["title"]
            existing.summary_uzbek = book["summary_uz"]
            existing.is_indexed = True
            updated += 1

    await session.commit()
    return {"purged_foreign": purged, "books_created": created, "books_updated": updated}


async def _main() -> None:
    async with AsyncSessionLocal() as session:
        stats = await seed_open_books(session)
    print(
        f"Academy handbooks seed complete: purged_foreign={stats['purged_foreign']}, "
        f"created={stats['books_created']}, updated={stats['books_updated']}"
    )


if __name__ == "__main__":
    asyncio.run(_main())
