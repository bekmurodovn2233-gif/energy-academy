"""Authoritative Energy Academy UZ textbook catalog (replaces old foreign open-access books)."""

from typing import Any

ACADEMY_BOOKS_CATALOG: list[dict[str, Any]] = [
    {
        "id": "ea-uz-thermal-01",
        "domain": "thermal",
        "title": "Issiqlik energetikasi: 10 darslik tizimli o‘quv qo‘llanma (ShNQ 2.04.07-22, ShNQ 2.01.18-24, EN 1434)",
        "author": "Energy Academy UZ (Mixeyev, Rabinovich, Pankratov, Alimov, Malyavina asosida)",
        "year": 2026,
        "language": "uz",
        "url": "https://energy-academy-lemon.vercel.app/modules/thermal",
        "license": "Energy Academy UZ — Rasmiy o‘quv bazasi",
        "copyright_mode": "full_translation_permitted",
        "local_path": "storage/academy_books/Issiqlik_Energetikasi_10_Dars_Qollanma.pdf",
        "summary_uz": (
            "Issiqlik energetikasi bo‘yicha 10 ta yaxlit darsdan iborat rasmiy o‘quv qo‘llanma: "
            "holat parametrlari va SI tizimi, termodinamikaning 1- va 2-qonunlari, Karno/Renkin/Brayton/BGQ sikllari, "
            "suv va suv bug‘i (S. L. Rivkin jadvallari, deaeratsiya), Furye issiqlik o‘tkazuvchanligi, konveksiya va nurlanish "
            "(Nyuton–Rixman, Stefan–Bolsman, Re/Pr/Nu), issiqlik almashtirish apparatlari (IAA), qozon qurilmalari va IES/IEM, "
            "issiqlik tarmoqlari hamda bino issiqlik yo‘qotishlari (ShNQ 2.04.07-22, ShNQ 2.01.18-24), "
            "shuningdek issiqlik hisoblagichlari (EN 1434 / MID MI-004) va energiya tejamkorligi."
        ),
    },
    {
        "id": "ea-uz-solar-02",
        "domain": "solar",
        "title": "Quyosh energetikasi: 10 darslik tizimli o‘quv qo‘llanma (PQ-57, O‘RQ-1014, VMQ-243/247, ShNQ 2.04.15-23, IEC 62446-1)",
        "author": "Energy Academy UZ (PhD Z. T. Kenjayev, Delft TU, Moukhtar, Anarbayev, PVsyst 8 asosida)",
        "year": 2026,
        "language": "uz",
        "url": "https://energy-academy-lemon.vercel.app/modules/solar",
        "license": "Energy Academy UZ — Rasmiy o‘quv bazasi",
        "copyright_mode": "full_translation_permitted",
        "local_path": "storage/academy_books/Quyosh_Energetikasi_10_Dars_Qollanma.pdf",
        "summary_uz": (
            "Quyosh energetikasi bo‘yicha 10 ta yaxlit darsdan iborat rasmiy o‘quv qo‘llanma: "
            "quyosh radiatsiyasi (GHI/DNI/DHI/POA) va O‘zbekiston salohiyati (Toshkent 1 542 kVt·soat/kWp·yil), "
            "p-n o‘tish va I–V xarakteristika, N-type TOPCon/PERC/Bifacial panellar pasporti (STC/NOCT), "
            "optimal qiyalik burchagi va 21-dekabr soya hisobi, On-Grid/Off-Grid/Gibrid invertorlar va string hisobi, "
            "LiFePO4 BESS akkumulyatorlari va 4S arxitektura, DC/AC kabellar va elektr himoyasi (gPV, SPD, PE ≤ 4 Ω), "
            "O‘zbekiston qonunchiligi («Quyoshli xonadon» 1 000 so‘m, yuridik 880 so‘m, O‘RQ-1014 10 yil soliq imtiyozi), "
            "PVsyst/PR/LCOE/SPB hamda IEC 62446-1 sinov va O&M xavfsizligi."
        ),
    },
    {
        "id": "ea-uz-electrical-03",
        "domain": "electrical",
        "title": "Elektr energetikasi: 10 darslik tizimli o‘quv qo‘llanma (NavDKTU ETT 2026, PUE, GOST 32144-2013, IEC 60364, IEC 61850)",
        "author": "Energy Academy UZ (NavDKTU ETT 2026, PUE, GOST 32144-2013, IEC 60364/61850 asosida)",
        "year": 2026,
        "language": "uz",
        "url": "https://energy-academy-lemon.vercel.app/modules/electrical",
        "license": "Energy Academy UZ — Rasmiy o‘quv bazasi",
        "copyright_mode": "full_translation_permitted",
        "local_path": "storage/academy_books/Elektr_Energetikasi_10_Dars_Qollanma.pdf",
        "summary_uz": (
            "Elektr energetikasi bo‘yicha 10 ta yaxlit darsdan iborat rasmiy o‘quv qo‘llanma: "
            "elektr energiya tizimi va PUE ishonchlilik toifalari (I, II, III), Om qonuni va uch fazali Y/Δ zanjirlar, "
            "aktiv/reaktiv/to‘la quvvat (S/P/Q) va UKRM kompensatsiyasi (NavDKTU balansi), generatsiya turlari, yuklama grafiklari va Still formulasi, "
            "kuch transformatorlari va N−1 zaxiralash (S_nom ≥ S_max/1,4), havo (EUL) va kabel (XLPE) liniyalari kesimini 4 mezon bo‘yicha tanlash, "
            "kuchlanish yo‘qotishi, RPN/PBV va GOST 32144-2013 sifat me’yorlari, tarmoq quvvat va energiya isroflari (τ metodi), "
            "qisqa tutashuv toklari (K3/K2/K1), RZA, UZO (30 mA) va yerga ulash (R_PE ≤ 4 Ω), shuningdek Z keltirilgan xarajatlar va Smart Grid (ASKUE, SCADA, IEC 61850)."
        ),
    },
    {
        "id": "ea-uz-audit-04",
        "domain": "audit",
        "title": "Energiya auditi: 10 darslik tizimli o‘quv qo‘llanma (O‘RQ-940, VMQ-690, VMQ-673/277, SHNQ 2.01.04, SHNQ 2.01.18-24)",
        "author": "Energy Academy UZ (O‘RQ-940, VMQ-690/673, Pilipenko, Malyavina, ISO 50002-1, DIN EN 16247 asosida)",
        "year": 2026,
        "language": "uz",
        "url": "https://energy-academy-lemon.vercel.app/modules/audit",
        "license": "Energy Academy UZ — Rasmiy o‘quv bazasi",
        "copyright_mode": "full_translation_permitted",
        "local_path": "storage/academy_books/Energiya_Auditi_10_Dars_Qollanma.pdf",
        "summary_uz": (
            "Energiya auditi bo‘yicha 10 ta yaxlit darsdan iborat rasmiy o‘quv qo‘llanma: "
            "O‘zbekiston qonunchiligi (O‘RQ-940, VMQ-690 majburiy chegaralari ≥500 t.sh.yo. va >200 m², ESKO modeli), "
            "energiya birliklari (1 t.sh.yo. = 8 141 kVt·soat, 1 m³ gaz = 9,239 kVt·soat), EUI va CO₂ hisobi (IGES 2024: 0,577 kg/kVt·soat), "
            "6 bosqichli audit sikli va HDD normalizatsiyasi, 7 ta o‘lchov asbobi va teplovizor oltin qoidalari, "
            "SHNQ 2.01.04-18/25 issiqlik fizikasi (R₀, U, issiqlik ko‘priklari), GSOP va bino issiqlik balansi (SHNQ 2.01.01-22), "
            "LED/VFD kubik qonuni va UKRM elektr auditi, qozonxona FIK va issiqlik nasoslari (COP), "
            "ECM tadbirlarining SPP/NPV tahlili va VMQ-673 subsidiyalari (100%/20%/40%), shuningdek VMQ-690 A–G toifalash, energetika pasporti va ISO 50001."
        ),
    },
]

# Backwards-compatible alias used by admin overview endpoint
OPEN_ACCESS_BOOKS_CATALOG = ACADEMY_BOOKS_CATALOG
