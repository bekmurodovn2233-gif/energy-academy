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

THERMAL_HANDBOOK_CHUNKS: list[dict[str, object]] = [{'chapter': "So'zboshi va qo'llanmadan foydalanish tartibi",
  'pages': (2, 2),
  'text': 'So‘zboshi va qo‘llanmadan foydalanish tartibi Ushbu o‘quv qo‘llanma «Issiqlik '
          'energetikasi» sohasini noldan boshlab o‘rganayotgan talabalar, yosh muhandislar va '
          'amaliyotchilar uchun mo‘ljallangan. Kitobning bosh maqsadi — murakkab differensial '
          'tenglamalarga cho‘kib ketmasdan, har bir energetik bilishi shart bo‘lgan poydevor '
          'qonuniyatlarni oddiy, ravon va o‘zaro bog‘langan tizim shaklida tushuntirishdir. '
          'Qo‘llanmadagi barcha formulalar, fizik kattaliklar, jadvallar va amaliy misollar siz '
          'taqdim etgan klassik darsliklar (O. M. Rabinovich, M. A. Mixeyev va I. M. Mixeyeva, Ye. '
          'A. Krasnoshchekov, G. P. Pankratov, X. A. Alimov, Ye. G. Malyavina) hamda O‘zbekiston '
          'Respublikasining amaldagi ShNQ 2.04.07-22, ShNQ 2.01.18-24 va EN 1434 / MID 2014/32/EU '
          'me’yoriy hujjatlari asosida yagona mantiqiy zanjirga birlashtirildi. Har bir dars '
          'nazariy asos, hayotiy tushuntirish, formulalar, jadval yoki sxema, qadamma-qadam '
          'yechilgan amaliy masala va o‘zini tekshirish savollaridan iborat. Mundarija 1-dars '
          'Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi 2-dars '
          'Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari 3-dars Issiqlik '
          'dvigatellari sikllari: Karno, Renkin va Brayton 4-dars Suv va suv bug‘i — issiqlik '
          'energetikasining bosh ishchi jismi 5-dars Issiqlik o‘tkazuvchanlik (Furye qonuni) va '
          'ko‘p qatlamli devorlar 6-dars Konveksiya, nurlanish va murakkab issiqlik almashinuvi '
          '7-dars Issiqlik almashtirish apparatlari (IAA) va ularning hisobi 8-dars Qozon '
          'qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari 9-dars Issiqlik tarmoqlari, '
          'binolar issiqlik yo‘qotishlari va ShNQ me’yorlari 10-dars Issiqlik energiyasini hisobga '
          'olish (EN 1434) va energiya tejamkorligi Ilova Tezkor ma’lumotnoma: asosiy formulalar, '
          'birliklar va manbalar ro‘yxati O‘qish bo‘yicha qisqa tavsiya Har bir darsni ketma-ket '
          'o‘qing: 1–4-darslar sizga energiya qanday aylanishi (termodinamika va bug‘), '
          '5–7-darslar issiqlik qanday uzatilishi (devor, quvur, issiqlik almashtirgich), '
          '8–10-darslar esa bu bilimlarning O‘zbekiston qozonxonalari, IES/IEM, issiqlik '
          'tarmoqlari va hisoblagichlarida qanday ishlashini ko‘rsatib beradi.',
  'formulas': []},
 {'chapter': '1-dars. Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
             '(3-sahifa)',
  'pages': (3, 3),
  'text': 'Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi Dars maqsadi: '
          'Issiqlik energetikasining vazifasini tushunish, gaz va bug‘ning asosiy holat '
          'parametrlarini (bosim, harorat, solishtirma hajm) farqlash hamda SI birliklarida erkin '
          'hisoblashni o‘rganish. 1.1. Issiqlik energetikasi nima bilan shug‘ullanadi? Issiqlik '
          'energetikasi — bu tabiiy yoqilg‘ilar (tabiiy gaz, ko‘mir, mazut) yoki boshqa issiqlik '
          'manbalaridan olingan issiqlik energiyasini elektr energiyasiga va binolarni isitish '
          'hamda sanoat ehtiyojlari uchun zarur bo‘lgan issiqlikka aylantirish, uzatish va undan '
          'samarali foydalanish haqidagi muhandislik sohasidir. O‘zbekistonda ishlab '
          'chiqariladigan elektr energiyasining asosiy qismi va shaharlarning markazlashtirilgan '
          'issiqlik ta’minoti aynan issiqlik elektr stansiyalari (IES), issiqlik elektr markazlari '
          '(IEM) va qozonxonalar hissasiga to‘g‘ri keladi. Sohani tushunish uchun bir oddiy '
          'zanjirni tasavvur qiling: choynakda suv qaynatganingizda, gaz plitasidagi olovning '
          'kimyoviy energiyasi suvga issiqlik sifatida o‘tadi, suv bug‘ga aylanadi va bug‘ bosim '
          'hosil qilib choynak qopqog‘ini ko‘taradi. Katta elektr stansiyasida ham xuddi shu '
          'hodisa yuz beradi — faqat choynak o‘rnida qozon qurilmasi, qopqoq o‘rnida esa '
          'generatorni aylantiruvchi bug‘ turbinasi ishlaydi. Bu jarayonlarda energiyani tashuvchi '
          'modda (suv, bug‘, havo yoki yonish gazlari) ishchi jism deb ataladi. Yoqilg‘i (Tabiiy '
          'gaz, ko‘mir) Qozon qurilmasi Issiqlik → Bug‘ Turbina / Tarmoq Mexanik ish / Isitish '
          'Iste’molchi Elektr va Issiqlik 1.1-rasm. Issiqlik energetikasida energiyaning asosiy '
          'aylanish zanjiri. 1.2. Ishchi jismning asosiy holat parametrlari O. M. Rabinovich '
          'darsligining birinchi bobida ta’kidlanganidek, har qanday gaz yoki bug‘ning ayni '
          'daqiqadagi fizik holatini bilish uchun uchta asosiy kattalik — holat parametrlari '
          'yetarli bo‘ladi: bosim (p), harorat (T) va solishtirma hajm (v). Bu uch parametr o‘zaro '
          'chambarchas bog‘langan: ulardan ikkitasi ma’lum bo‘lsa, uchinchisini topish mumkin. 1) '
          'Solishtirma hajm (v) va zichlik (ρ) Solishtirma hajm — bu 1 kilogramm modda egallagan '
          'hajm bo‘lib, SI tizimida m³/kg bilan o‘lchanadi. Uning teskari qiymati zichlik (ρ, '
          'kg/m³) deyiladi — ya’ni 1 kub metr hajmdagi moddaning massasi. Masalan, xona '
          'haroratidagi suvning zichligi qariyb 1000 kg/m³, uning solishtirma hajmi esa 0,001 '
          'm³/kg ga teng.',
  'formulas': []},
 {'chapter': '1-dars. Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
             '(4-sahifa)',
  'pages': (4, 4),
  'text': '1.1-formula. Solishtirma hajm va zichlik bog‘liqligi 𝑣= 𝑉 𝑚= 1 𝜌 𝜌= 𝑚 𝑉= 1 𝑣 bu yerda: '
          'V — umumiy hajm (m³); m — modda massasi (kg); v — solishtirma hajm (m³/kg); ρ — zichlik '
          '(kg/m³). 2) Bosim (p): absolyut, ortiqcha va vakuum Bosim — bu gaz yoki suyuqlikning '
          'idish devorining 1 kvadrat metr yuzasiga tik ravishda beradigan kuchi (p = F / A). SI '
          'tizimida asosiy bosim birligi Paskal (Pa = N/m²) hisoblanadi. Amaliyotda 1 Pa juda '
          'kichik bo‘lgani uchun kilopaskal (1 kPa = 10³ Pa), megapaskal (1 MPa = 10⁶ Pa) va bar '
          '(1 bar = 10⁵ Pa = 0,1 MPa) birliklari ko‘p qo‘llaniladi. Boshlovchilar eng ko‘p '
          'adashadigan nuqta — manometr ko‘rsatkichi bilan absolyut bosimning farqidir. Quvur yoki '
          'qozonga ulangan manometr har doim atmosfera bosimidan ortiqcha bosimni (port) '
          'ko‘rsatadi. Termodinamik formulalarda esa faqat absolyut bosim (pabs) ishlatiladi! Agar '
          'tizimdagi bosim atmosferadan past bo‘lsa (masalan, bug‘ turbinasi kondensatorida), u '
          'holda vakuummetr siyraklanish (vakuum) qiymatini (pvak) ko‘rsatadi. 1.2-formula. '
          'Absolyut, ortiqcha va vakuum bosimlari bog‘liqligi 𝑝abs = 𝑝bar + 𝑝ort 𝑝abs = 𝑝bar −𝑝vak '
          'bu yerda: pbar — barometrik (atmosfera) bosim (normal sharoitda 101 325 Pa ≈ 0,1013 MPa '
          '≈ 1 bar); port — manometr ko‘rsatkichi; pvak — vakuummetr ko‘rsatkichi. 3) Harorat (t '
          'va T): Selsiy va Kelvin shkalasi Harorat modda molekulalarining issiqlik harakati '
          'jadalligini ko‘rsatadi. Kundalik hayotda va qozonxona datchiklarida Selsiy shkalasi (t, '
          '°C) ishlatiladi, lekin termodinamikaning barcha asosiy qonunlari absolyut Kelvin '
          'shkalasida (T, K) yoziladi. Absolyut nol (0 K = −273,15 °C) nazariy jihatdan '
          'molekulalar harakati to‘xtaydigan eng past haroratdir. Muhim qoida: haroratning o‘zini '
          'hisoblaganda T = t + 273,15 (amaliy hisoblarda ko‘pincha +273) qo‘shiladi, ammo '
          'haroratlar farqi (ΔT = Δt) ikkala shkalada ham bir xil bo‘ladi! Masalan, suv 20 °C dan '
          '70 °C gacha qizdirilsa, farq 50 °C ham, 50 K ham bo‘ladi. 1.3. Ideal gaz qonuni '
          '(Klapeyron–Mendeleyev tenglamasi) Bosim, hajm va harorat o‘rtasidagi asosiy ko‘prik — '
          'ideal gaz holat tenglamasidir. Havo, azot, kislorod va qozonlardan chiqadigan tutun '
          'gazlari odatdagi bosimlarda o‘zini ideal gazga juda yaqin tutadi. Shuning uchun bu '
          'formula issiqlik energetikasida eng ko‘p ishlatiladigan tayanch tenglama hisoblanadi.',
  'formulas': ['kal (Pa = N/m²) hisoblanadi. Amaliyotda 1 Pa juda kich',
               'gani uchun kilopaskal (1 kPa = 10³ Pa',
               'megapaskal (1 MPa = 10⁶ Pa) va bar (1 bar = 10⁵ Pa = 0',
               'yoziladi. Absolyut nol (0 K = −273',
               'atning o‘zini hisoblaganda T = t + 273']},
 {'chapter': '1-dars. Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
             '(5-sahifa)',
  'pages': (5, 5),
  'text': '1.3-formula. Klapeyron va Klapeyron–Mendeleyev tenglamalari 𝑝· 𝑣= 𝑅· 𝑇 𝑝· 𝑉= 𝑚· 𝑅· 𝑇 𝑅= '
          '𝑅𝜇 𝑀 bu yerda: p — absolyut bosim (Pa); V — hajm (m³); m — massa (kg); T — absolyut '
          'harorat (K); Rμ = 8314 J/(kmol·K) — universal gaz doimiysi; M — gazning molyar massasi '
          '(kg/kmol); havo uchun R ≈ 287 J/(kg·K). 1.4. Issiqlik energetikasida SI birliklari va '
          'amaliy konvertatsiya O‘zbekistondagi eski qozonxona hujjatlarida hali ham kaloriya '
          '(kkal, Gkal) va texnik atmosfera (kgs/sm² = at) uchrab turadi, yangi ShNQ va xalqaro '
          'standartlarda esa faqat SI tizimi (J, kJ, MJ, Vt, kVt, MVt, Pa, MPa) talab qilinadi. '
          'Muhandis bu birliklarni bir-biriga xatosiz o‘tkaza olishi shart. Kattalik SI birligi '
          'Amaliy / eski birlik Aniq o‘tkazish nisbati Issiqlik energiyasi (Q) Joul (J), kJ, MJ, '
          'GJ kkal, Gkal, kVt·soat 1 kkal = 4,1868 kJ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat Issiqlik '
          'quvvati (Φ, Q̇) Vatt (W = J/s), kW, MW Gkal/soat, kkal/soat 1 Gkal/soat = 1,163 MW; 1 '
          'kW = 860 kkal/soat Bosim (p) Paskal (Pa), kPa, MPa bar, at (kgs/sm²), mm sim. ust. 1 '
          'MPa = 10 bar ≈ 10,197 at; 1 bar = 100 kPa Harorat (T, t) Kelvin (K), Selsiy (°C) °C T '
          '(K) = t (°C) + 273,15; ΔT = Δt Massaviy sarf (G) kg/s t/soat, kg/soat 1 t/soat = 1000 / '
          '3600 = 0,2778 kg/s 1.1-amaliy masala (Rabinovich asosida). Ballondagi havo massasini '
          'aniqlash Sharti: Hajmi V = 0,5 m³ bo‘lgan po‘lat ballonda harorati t = 27 °C bo‘lgan '
          'siqilgan havo saqlanmoqda. Ballon manometri port = 0,9 MPa ni ko‘rsatmoqda. Atmosfera '
          'bosimi pbar = 0,1 MPa. Ballondagi havo massasini (kg) toping. Yechish: 1. Absolyut '
          'bosimni SI birligiga (Pa) o‘tkazamiz: pabs = pbar + port = 0,1 + 0,9 = 1,0 MPa = 1 000 '
          '000 Pa. 2. Haroratni Kelvin shkalasiga o‘tkazamiz: T = 27 + 273,15 = 300,15 K ≈ 300 K. '
          '3. Havo uchun gaz doimiysi R = 287 J/(kg·K). Klapeyron–Mendeleyev formulasidan massani '
          'topamiz: m = (pabs · V) / (R · T) = (1 000 000 · 0,5) / (287 · 300) = 500 000 / 86 100 '
          '≈ 5,81 kg.',
  'formulas': ['va texnik atmosfera (kgs/sm² = at) uchrab turadi',
               'kVt·soat 1 kkal = 4',
               'kJ; 1 Gkal = 4',
               'GJ = 1163 kVt·soat Issiqlik quvvati (Φ',
               'Q̇) Vatt (W = J/s',
               'kkal/soat 1 Gkal/soat = 1']},
 {'chapter': '1-dars. Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
             '(6-sahifa)',
  'pages': (6, 6),
  'text': 'Javob: Ballonda taxminan 5,81 kg siqilgan havo bor. Agar manometr ko‘rsatkichiga '
          'atmosfera bosimini qo‘shishni unutganingizda, javob 10 % xato chiqqan bo‘lar edi! '
          'Amaliyotda ko‘p uchraydigan xato Qozonxona issiqlik quvvatini hisoblayotganda 1 '
          'Gkal/soat = 1,163 MW nisbatini teskari qo‘llash (1,163 ga bo‘lish o‘rniga ko‘paytirish) '
          'ko‘p uchraydi. Oson eslab qolish usuli: megavatt soni har doim gigakaloriya/soat '
          'sonidan sal kattaroq bo‘ladi (masalan, 10 Gkal/soat = 11,63 MW). 1.2-amaliy masala. '
          'Shahar qozonxonasi quvvatini SI va Gkal/soat da baholash Sharti: Toshkentdagi tuman '
          'qozonxonasi qishki yuklama davrida soatiga Q = 8,6 Gkal/soat issiqlik ishlab '
          'chiqarmoqda. 1) Bu quvvatni megavatt (MW) ga o‘tkazing; 2) Agar qozonxona 1 sutka (24 '
          'soat) shu rejimda ishlasa, jami qancha gigajoul (GJ) va kVt·soat issiqlik energiyasi '
          'beriladi? Yechish: 1. 1 Gkal/soat = 1,163 MW bo‘lgani uchun: Φ = 8,6 · 1,163 = 10,0 MW. '
          '2. 1 sutkada berilgan issiqlik (Gkal): 8,6 · 24 = 206,4 Gkal. 3. SI birligiga (GJ) '
          'o‘tkazish (1 Gkal = 4,1868 GJ): 206,4 · 4,1868 ≈ 864,2 GJ. 4. kVt·soat hisobida (10,0 '
          'MW = 10 000 kW): 10 000 · 24 = 240 000 kVt·soat (240 MWh). 1-dars bo‘yicha esda tuting '
          'Ishchi jism holatini uchta parametr belgilaydi: absolyut bosim (p), absolyut harorat '
          '(T) va solishtirma hajm (v). Barcha termodinamik hisoblarda harorat Kelvin (K), bosim '
          'esa absolyut Paskal (Pa) da olinadi. O‘zbekistonning yangi ShNQ hujjatlari SI tizimida '
          '(MW, kW, MPa, GJ) yuritiladi; 1 Gkal = 4,1868 GJ = 1163 kVt·soat. O‘zini tekshirish '
          'savollari: 1. Manometr 0,6 MPa ko‘rsatsa va barometrik bosim 0,1 MPa bo‘lsa, quvurdagi '
          'absolyut bosim nechaga teng? 2. Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal '
          'issiqlik beradi? 3. Nega termodinamik formulalarda Selsiy emas, balki Kelvin shkalasi '
          'ishlatiladi?',
  'formulas': ['hisoblayotganda 1 Gkal/soat = 1',
               'Gkal/soat = 11',
               'ki yuklama davrida soatiga Q = 8',
               'adi? Yechish: 1. 1 Gkal/soat = 1',
               'MW bo‘lgani uchun: Φ = 8',
               'igiga (GJ) o‘tkazish (1 Gkal = 4']},
 {'chapter': '2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari (7-sahifa)',
  'pages': (7, 7),
  'text': 'Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari Dars maqsadi: Energiya '
          'saqlanish qonunini (1-qonun), issiqlik sig‘imi va entalpiya mohiyatini, 4 ta asosiy gaz '
          'jarayonini hamda issiqlikning tabiiy oqish yo‘nalishini (2-qonun va entropiya) oddiy '
          'tilda o‘zlashtirish. 2.1. Issiqlik sig‘imi, ichki energiya va entalpiya 1 kilogramm '
          'moddaning haroratini 1 °C (yoki 1 K) ga ko‘tarish uchun zarur bo‘lgan issiqlik miqdori '
          'solishtirma issiqlik sig‘imi (c) deyiladi (birligi: kJ/(kg·K)). Suvning issiqlik '
          'sig‘imi tabiatdagi eng yuqori qiymatlardan biri bo‘lib, qariyb 4,19 kJ/(kg·K) ga teng; '
          'havo esa o‘zgarmas bosimda bor- yo‘g‘i 1,005 kJ/(kg·K) issiqlik sig‘imiga ega. Aynan '
          'shuning uchun suv isitish tizimlarida eng qulay issiqlik eltuvchi hisoblanadi — 1 kg '
          'suv 1 kg havoga qaraganda 4 barobar ko‘p issiqlik tashiydi. Gazlarda ikki xil issiqlik '
          'sig‘imi farqlanadi: o‘zgarmas hajmdagi (cv) va o‘zgarmas bosimdagi (cp). Gaz o‘zgarmas '
          'bosimda qizdirilganda u nafaqat qiziydi, balki kengayib tashqi ish ham bajaradi, '
          'shuning uchun har doim cp > cv bo‘ladi. Ularning farqi gaz doimiysiga teng (Mayer '
          'tenglamasi: cp − cv = R), nisbati esa adiabata ko‘rsatkichi (k = cp / cv; havo uchun k '
          '≈ 1,4) deyiladi. Modda ichidagi molekulalarning harakat va o‘zaro ta’sir energiyasi '
          'ichki energiya (u) deb ataladi. Oqimda harakatlanayotgan suv, bug‘ yoki gaz (masalan, '
          'qozon quvurlari va turbinada) uchun esa ichki energiyaga bosim energiyasi (p·v) '
          'qo‘shilib, entalpiya (h = u + p·v, kJ/kg) tushunchasi kiritiladi. Sodda qilib aytganda, '
          'entalpiya — oqayotgan bug‘ yoki issiq suvning o‘zi bilan olib yuradigan to‘liq issiqlik '
          'zaxirasidir. 2.2. Termodinamikaning birinchi qonuni Termodinamikaning birinchi qonuni — '
          'bu energiyaning saqlanish va bir turdan ikkinchi turga aylanish qonunidir. Agar 1 kg '
          'gazga tashqaridan q miqdorda issiqlik bersak, bu energiya ikki yo‘nalishga sarflanadi: '
          'bir qismi gazning o‘zini qizdirishga (ichki energiyasini Δu ga oshirishga), qolgan '
          'qismi esa gazning kengayib porshenni itarishiga (tashqi mexanik ish l bajarishga) '
          'ketadi. 2.1-formula. Termodinamikaning birinchi qonuni (yopiq tizim va oqim uchun) 𝑞= Δ '
          '𝑢+ 𝑙 𝑞= Δ ℎ+ 𝑙tex bu yerda: q — keltirilgan solishtirma issiqlik (kJ/kg); Δu — ichki '
          'energiya o‘zgarishi; l — kengayish ishi; Δh — entalpiya o‘zgarishi; ltex — turbina yoki '
          'kompressor valiga beriladigan texnik ish (kJ/kg). Ikkinchi tenglama (q = Δh + ltex) '
          'issiqlik energetikasining eng qulay ishchi qurolidir. Masalan, issiqlik almashinuvi '
          'bo‘lmagan (izolyatsiyalangan) bug‘ turbinasida q = 0 bo‘ladi, shunda',
  'formulas': ['g (Mayer tenglamasi: cp − cv = R',
               'esa adiabata ko‘rsatkichi (k = cp / cv; havo uchun k ≈ 1',
               'entalpiya (h = u + p·v',
               'yalangan) bug‘ turbinasida q = 0 bo‘ladi']},
 {'chapter': '2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari (8-sahifa)',
  'pages': (8, 8),
  'text': 'turbinaning ishlab chiqaradigan texnik ishi shunchaki bug‘ning kirish va chiqish '
          'entalpiyalari farqiga teng bo‘ladi: ltex = h1 − h2. 2.3. To‘rtta asosiy termodinamik '
          'jarayon Rabinovich darsligining VI bobida ideal gazlarda kechadigan asosiy jarayonlar '
          'tizimli bayon etilgan. Har bir jarayonda holat parametrlaridan biri o‘zgarmas saqlanadi '
          '(yoki tashqi issiqlik almashinuvi nolga teng bo‘ladi): Jarayon nomi O‘zgarmas kattalik '
          'Holat bog‘liqligi Issiqlik (q) Energetikadagi real misoli Izoxorik Hajm (v = const) p1 '
          '/ T1 = p2 / T2 q = cv(T2 − T1); l = 0 Yopiq po‘lat ballonda gazni qizdirish, benzinli '
          'dvigatelda yonish Izobarik Bosim (p = const) v1 / T1 = v2 / T2 q = cp(T2 − T1) = Δh '
          'Bug‘ qozonida suvni qizdirish va bug‘latish, gaz turbinasi yonish kamerasi Izotermik '
          'Harorat (T = const) p1v1 = p2v2 q = l = RT ln(v2/v1) Kuchli sovutkichli ko‘p bosqichli '
          'kompressorda gazni siqish Adiabatik Issiqlik almashmaydi (q = 0) p1v1 k = p2v2 k q = 0; '
          'l = −Δu Bug‘ va gaz turbinalarida tez kengayish, izolyatsiyalangan kompressor v p '
          'Izoxorik (v = const) Izobarik (p = const) Izotermik (T = const) Adiabatik (q = 0) '
          '2.1-rasm. To‘rtta asosiy termodinamik jarayonning p–v diagrammadagi ko‘rinishi (egri '
          'chiziq ostidagi yuza kengayish ishini ifodalaydi).',
  'formulas': []},
 {'chapter': '2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari (9-sahifa)',
  'pages': (9, 9),
  'text': '2.4. Termodinamikaning ikkinchi qonuni va entropiya Birinchi qonun energiya miqdorining '
          'saqlanishini aytadi, lekin jarayonning qaysi yo‘nalishda borishini cheklamaydi. Hayotda '
          'esa issiq choy sovuq xonada o‘z-o‘zidan soviydi, lekin sovuq choy xonadagi havodan '
          'issiqlik tortib olib qaynay olmaydi. Aynan mana shu tabiiy yo‘nalishni '
          'termodinamikaning ikkinchi qonuni ifodalaydi: Klauzius ta’rifi: Issiqlik o‘z-o‘zidan '
          'sovuq jismdan issiq jismga o‘ta olmaydi (buning uchun tashqaridan ish — masalan, '
          'sovutkich yoki issiqlik nasosi kompressori ishi talab etiladi). Kelvin–Plank ta’rifi: '
          'Issiqlik manbaidan olingan issiqlikni 100 % to‘liq mexanik ishga aylantiruvchi davriy '
          'ishlaydigan dvigatel (ikkinchi tur abadiy dvigatel) yaratib bo‘lmaydi; issiqlikning bir '
          'qismi albatta sovuq manbaga (kondensatorga yoki atmosferaga) chiqarib yuborilishi '
          'shart. Ikkinchi qonunni miqdoriy baholash uchun entropiya (s, kJ/(kg·K)) tushunchasi '
          'kiritilgan. Qaytar jarayonlarda entropiya o‘zgarishi Δs = q / T ga teng. Real (qaytmas) '
          'jarayonlarda — masalan, ishqalanish, quvurdagi bosim yo‘qotishi yoki issiqlikning '
          'harorat farqi orqali o‘tishida — entropiya har doim ortadi. Energetik muhandis uchun bu '
          'juda muhim xulosa beradi: entropiya qancha ko‘p ortsa, foydali ish bajarish imkoniyati '
          '(eksergiya) shuncha ko‘p yo‘qoladi. 2.1-amaliy masala. Izobarik jarayonda havoni '
          'qizdirish Sharti: O‘zgarmas bosimda m = 2 kg havo t1 = 20 °C dan t2 = 120 °C gacha '
          'qizdirildi. Havo uchun cp = 1,005 kJ/(kg·K), cv = 0,718 kJ/(kg·K). Berilgan issiqlik '
          'miqdorini (Q), ichki energiya o‘zgarishini (ΔU) va bajarilgan kengayish ishini (L) '
          'toping. Yechish: 1. Haroratlar farqi: ΔT = t2 − t1 = 120 − 20 = 100 K. 2. Izobarik '
          'jarayonda keltirilgan umumiy issiqlik: Q = m · cp · ΔT = 2 · 1,005 · 100 = 201,0 kJ. 3. '
          'Ichki energiya o‘zgarishi: ΔU = m · cv · ΔT = 2 · 0,718 · 100 = 143,6 kJ. 4. 1-qonundan '
          'kengayish ishi: L = Q − ΔU = 201,0 − 143,6 = 57,4 kJ. Xulosa: Havoga berilgan 201 kJ '
          'issiqlikning 71,4 % qismi uni qizdirishga (ΔU), qolgan 28,6 % qismi esa kengayish '
          'ishiga (L) sarflandi. 2.2-amaliy masala. Bug‘ turbinasida entalpiya farqi orqali quvvat '
          'topish',
  'formulas': ['izdirildi. Havo uchun cp = 1',
               'cv = 0',
               'ltirilgan umumiy issiqlik: Q = m · cp · ΔT = 2 · 1',
               'chki energiya o‘zgarishi: ΔU = m · cv · ΔT = 2 · 0',
               'qonundan kengayish ishi: L = Q − ΔU = 201']},
 {'chapter': '2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari (10-sahifa)',
  'pages': (10, 10),
  'text': 'Sharti: Bug‘ turbinasiga kirayotgan bug‘ning entalpiyasi h1 = 3450 kJ/kg, turbinadan '
          'chiqayotgan bug‘ning entalpiyasi esa h2 = 2450 kJ/kg. Turbinadan sekundiga D = 25 kg/s '
          'bug‘ o‘tmoqda (issiqlik yo‘qotishi q ≈ 0). Turbinaning ichki quvvatini (MW) toping. '
          'Yechish: 1. Oqim uchun 1-qonundan (q = 0): 1 kg bug‘ bajaradigan texnik ish ltex = h1 − '
          'h2 = 3450 − 2450 = 1000 kJ/kg. 2. Turbinaning ichki quvvati: Ni = D · ltex = 25 kg/s · '
          '1000 kJ/kg = 25 000 kW = 25,0 MW. Xulosa: Entalpiya tushunchasi tufayli murakkab '
          'porshen-bosim hisoblarisiz, ikki sonni ayirish orqali turbinaning to‘liq quvvatini '
          'topish mumkin! Qaytmaslik va amaliy yo‘qotishlar Real qurilmalarda quvur bo‘ylab bosim '
          'tushishi (drossellash), ishqalanish va issiqlikning tashqariga chiqib ketishi jarayonni '
          'qaytmas qiladi. Shuning uchun real turbinaning quvvati ideal adiabatik (izoentropik) '
          'quvvatning odatda 82–88 % ini tashkil etadi — bu ko‘rsatkich nisbiy ichki FIK (ηoi) '
          'deyiladi. 2-dars bo‘yicha esda tuting 1-qonun (q = Δu + l) — energiya yo‘qdan bor '
          'bo‘lmaydi; oqim qurilmalarida (qozon, turbina) asosiy kattalik entalpiya (h) '
          'hisoblanadi. Suvning issiqlik sig‘imi (4,19 kJ/(kg·K)) havonikidan ~4 marta yuqori — '
          'shuning uchun u issiqlik tarmoqlarining asosiy tashuvchisidir. 2-qonun tufayli hech bir '
          'issiqlik stansiyasi issiqlikni 100 % elektrga aylantira olmaydi; bir qism issiqlik '
          'sovuq manbaga uzatilishi shart. O‘zini tekshirish savollari: 1. Nega o‘zgarmas '
          'bosimdagi issiqlik sig‘imi (cp) o‘zgarmas hajmdagidan (cv) doim katta bo‘ladi? 2. '
          'Izoxorik va adiabatik jarayonlarning bir-biridan asosiy farqi nimada? 3. Entropiyaning '
          'ortishi issiqlik stansiyasi samaradorligiga qanday ta’sir qiladi?',
  'formulas': ['tgan bug‘ning entalpiyasi h1 = 3450 kJ/kg',
               'D · ltex = 25 kg/s · 1000 kJ/kg = 25 000 kW = 25']},
 {'chapter': '3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton (11-sahifa)',
  'pages': (11, 11),
  'text': 'Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton Dars maqsadi: Issiqlik qanday '
          'qilib uzluksiz aylanma siklda elektr energiyasiga aylanishini, Karno maksimal FIK '
          'chegarasini hamda bug‘ (Renkin), gaz (Brayton) va bug‘-gaz (BGQ) sikllarining ishlash '
          'mantiqini tushunish. 3.1. Aylanma jarayon (sikl) va termik FIK nima? Agar gazni bir '
          'marta kengaytirib ish olsak, porshen oxiriga borib to‘xtab qoladi. Elektr stansiyasi '
          'kuniga 24 soat to‘xtovsiz ishlashi uchun ishchi jism dastlabki holatiga qaytib '
          'keladigan yopiq jarayonlar zanjiri — aylanma jarayon (termodinamik sikl) tashkil '
          'etilishi kerak. Har qanday issiqlik dvigatelida ishchi jism issiq manbadan (masalan, '
          'qozon o‘txonasidan) q1 issiqlik oladi, uning bir qismini foydali mexanik ishga (lsikl = '
          'q1 − q2) aylantiradi, qolgan q2 issiqlikni esa sovuq manbaga (kondensator yoki tashqi '
          'muhitga) chiqarib yuboradi. Siklning samaradorligi termik foydali ish koeffitsiyenti '
          '(FIK, ηt) bilan baholanadi. 3.1-formula. Issiqlik siklining termik FIK va Karno sikli '
          'maksimal FIK 𝜂𝑡= 𝑞1 −𝑞2 𝑞1 = 1 −𝑞2 𝑞1 𝜂𝐾= 1 −𝑇2 𝑇1 bu yerda: q1 — issiq manbadan '
          'olingan issiqlik; q2 — sovuq manbaga berilgan issiqlik; T1 — issiq manba absolyut '
          'harorati (K); T2 — sovuq manba absolyut harorati (K). 3.2. Karno sikli — tabiat qo‘ygan '
          'eng yuqori chegara Fransuz muhandisi Sadi Karno isbotlaganidek, berilgan T1 va T2 '
          'haroratlar oralig‘ida ishlaydigan barcha dvigatellar ichida eng yuqori FIK ga faqat '
          'ideal qaytar Karno sikli (2 ta izoterma va 2 ta adiabata) erisha oladi. E’tibor bering: '
          'Karno FIK ishchi jismning turiga bog‘liq emas, u faqat haroratlarga bog‘liq! Bundan '
          'butun issiqlik energetikasining bosh strategiyasi kelib chiqadi: stansiyaning FIK ni '
          'oshirish uchun issiq manba haroratini (T1) imkon qadar ko‘tarish, sovuq manba '
          'haroratini (T2) esa imkon qadar pasaytirish kerak. Masalan, zamonaviy gaz turbinalarida '
          'yonish harorati 1200–1400 °C gacha ko‘tarilishi aynan Karno qonunidan kelib chiqadi.',
  'formulas': ['foydali mexanik ishga (lsikl = q1 − q2) aylantiradi']},
 {'chapter': '3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton (12-sahifa)',
  'pages': (12, 12),
  'text': '3.1-rasm. Issiq va sovuq manba haroratlarining Karno maksimal FIK ga ta’siri '
          '(3.1-formula asosida). 3.3. Bug‘-kuch stansiyalari (Renkin sikli) va gaz turbinalari '
          '(Brayton sikli) Amaliyotda Karno siklini to‘liq amalga oshirish texnik jihatdan qiyin '
          '(nam bug‘ni siqish qiyin), shuning uchun IES va IEM larda uchta asosiy real sikl '
          'qo‘llaniladi (Rabinovich VIII bob va Pankratov 3–4-boblar): 1. Renkin sikli (Bug‘ '
          'turbinasi / IES asosi): 4 ta asosiy qurilmadan iborat: (1) Ta’minlash nasosi suv '
          'bosimini ko‘taradi; (2) Bug‘ qozoni suvni qaynatib, yuqori bosimli o‘ta qizdirilgan '
          'bug‘ga aylantiradi; (3) Bug‘ turbinasi bug‘ni kengaytirib generatorni aylantiradi; (4) '
          'Kondensator ishlatilgan bug‘ni sovutib yana suvga (kondensatga) aylantiradi. An’anaviy '
          'bug‘ IES larining elektr FIK odatda 35–42 % atrofida bo‘ladi. 2. Brayton sikli (Gaz '
          'turbinasi / GTQ): Ishchi jism — havo va tabiiy gaz yonish mahsulotlari. Kompressor '
          'havoni siqadi, yonish kamerasida tabiiy gaz yonib harorat 1100–1300 °C ga yetadi, '
          'so‘ngra gaz turbinasi aylanadi. Avtonom gaz turbinasining FIK odatda 32–38 %, chunki '
          'chiqayotgan gazlar hali juda issiq (500–600 °C) bo‘ladi. 3. Bug‘-gaz qurilmasi (BGQ / '
          'CCGT — eng zamonaviy yechim): O‘zbekistonda so‘nggi yillarda qurilgan yangi '
          'stansiyalarning (Toshkent IES, Navoiy IES, To‘raqo‘rg‘on, Talimarjon, Sirdaryo BGQ) '
          'asosini aynan shu sikl tashkil etadi! Bunda gaz turbinasidan chiqayotgan 550 °C li '
          'issiq gazlar havoga tashlanmaydi, balki qozon-utilizatorga yuborilib, bug‘ ishlab '
          'chiqaradi va ikkinchi — bug‘ turbinasini ham aylantiradi. Natijada umumiy elektr FIK '
          '55–60 % gacha ko‘tariladi!',
  'formulas': []},
 {'chapter': '3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton (13-sahifa)',
  'pages': (13, 13),
  'text': 'Sikl / Qurilma turi Ishchi jism Kirish harorati (t1) Real elektr FIK Asosiy afzalligi '
          'Renkin sikli (IES) Suv va suv bug‘i 500–565 °C 35–42 % Ko‘mir, mazut va gazda ishlay '
          'oladi, ishonchli Brayton sikli (GTQ) Havo + yonish gazi 1000–1300 °C 32–38 % Tez ishga '
          'tushadi (10–15 daqiqa), suv kam sarflaydi Kombinatsiyalangan BGQ Gaz + Suv bug‘i '
          '1200–1400 °C 55–60 % Eng yuqori samaradorlik, tabiiy gazni 30–35 % tejaydi '
          'Kogeneratsiya (IEM) Suv bug‘i + tarmoq suvi 500–540 °C Umumiy 75–85 % Elektr bilan '
          'birga shahar isitish issiqligini ham beradi 3.1-amaliy masala. Karno chegarasi va real '
          'bug‘ stansiyasini solishtirish Sharti: Bug‘ elektr stansiyasida qozondan chiqayotgan '
          'bug‘ harorati t1 = 540 °C, kondensatordagi sovutish harorati esa t2 = 30 °C. 1) Ushbu '
          'haroratlar orasida nazariy maksimal (Karno) FIK ni toping; 2) Agar stansiyaning real '
          'elektr FIK 38 % bo‘lsa va u 100 MW elektr quvvati bersa, qozonda yoqilg‘idan sekundiga '
          'qancha issiqlik quvvati olinishi va kondensatorda qancha issiqlik yo‘qotilishini '
          'hisoblang. Yechish: 1. Haroratlarni Kelvinga o‘tkazamiz: T1 = 540 + 273 = 813 K; T2 = '
          '30 + 273 = 303 K. 2. Karno maksimal FIK: ηK = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7 '
          '%). 3. Real stansiyada yoqilg‘idan olinadigan issiqlik quvvati: Q1 = Ne / ηe = 100 MW / '
          '0,38 = 263,2 MW. 4. Sovuq manbaga va boshqa yo‘qotishlarga ketadigan issiqlik quvvati: '
          'Qyo‘q = 263,2 − 100 = 163,2 MW. Xulosa: Karno chegarasi 62,7 % bo‘lsa-da, real bug‘ IES '
          'da yoqilg‘i energiyasining qariyb 62 % i yo‘qoladi. Agar bu stansiya IEM '
          '(kogeneratsiya) rejimida ishlasa, o‘sha 163 MW ning katta qismi shaharni isitishga '
          'yo‘naltiriladi! 3.2-amaliy masala. Eski IES o‘rniga zamonaviy BGQ qurilganda gaz tejami',
  'formulas': ['chiqayotgan bug‘ harorati t1 = 540 °C',
               'Karno maksimal FIK: ηK = 1 − (303 / 813) = 1 − 0',
               'nadigan issiqlik quvvati: Q1 = Ne / ηe = 100 MW / 0',
               'igan issiqlik quvvati: Qyo‘q = 263']},
 {'chapter': '3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton (14-sahifa)',
  'pages': (14, 14),
  'text': 'Sharti: O‘zbekistondagi 450 MW quvvatli eski bug‘ IES (η1 = 36 %) o‘rniga xuddi shu '
          'quvvatli zamonaviy bug‘-gaz qurilmasi — BGQ (η2 = 58 %) ishga tushirildi. Tabiiy '
          'gazning yonish issiqligi Qir = 34 MJ/m³. Har 1 soatda qancha tabiiy gaz tejalishini '
          'hisoblang. Yechish: 1. Eski IES ga kerakli issiqlik quvvati: Q1 = 450 / 0,36 = 1250 '
          'MJ/s → soatlik gaz sarfi: (1250 / 34) · 3600 ≈ 132 353 m³/soat. 2. Yangi BGQ ga kerakli '
          'issiqlik quvvati: Q2 = 450 / 0,58 = 775,9 MJ/s → soatlik gaz sarfi: (775,9 / 34) · 3600 '
          '≈ 82 154 m³/soat. 3. Soatlik tabiiy gaz tejami: 132 353 − 82 154 = 50 199 m³/soat '
          '(qariyb 38 % gaz tejami!). 3-dars bo‘yicha esda tuting Karno FIK (ηK = 1 − T2/T1) — har '
          'qanday issiqlik dvigateli uchun tabiat belgilagan eng yuqori nazariy chegaradir. Renkin '
          'sikli — bug‘ turbinalari, Brayton sikli — gaz turbinalari asosidir; ularning birlashuvi '
          '(BGQ) FIK ni 55–60 % ga olib chiqadi. Issiq haroratni (T1) oshirish va chiqindi '
          'issiqlikdan (BGQ yoki IEM) foydalanish yoqilg‘ini tejashning eng samarali yo‘lidir. '
          'O‘zini tekshirish savollari: 1. Sovuq manba harorati T2 yozda 20 °C dan 40 °C ga '
          'ko‘tarilsa, IES ning FIK qanday o‘zgaradi? 2. Renkin siklining 4 ta asosiy qurilmasini '
          'ketma-ket sanab bering. 3. Nega BGQ (bug‘-gaz qurilmasi) oddiy bug‘ IES ga qaraganda '
          'ancha tejamkor?',
  'formulas': ['kerakli issiqlik quvvati: Q1 = 450 / 0', 'kerakli issiqlik quvvati: Q2 = 450 / 0']},
 {'chapter': '4-dars. Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi (15-sahifa)',
  'pages': (15, 15),
  'text': 'Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi Dars maqsadi: Suvning '
          'bosim ostida qaynash qonuniyatini, to‘yingan, nam va o‘ta qizdirilgan bug‘ turlarini, '
          'bug‘lanish issiqligi va quruqlik darajasini hamda qozonxonalarda suv tayyorlash va '
          'deaeratsiya nima uchun shart ekanligini tushunish. 4.1. Nega aynan suv va suv bug‘i '
          'tanlanadi? Issiqlik elektr stansiyalari va qozonxonalarning 90 foizdan ortig‘ida bosh '
          'ishchi jism sifatida suv va suv bug‘i ishlatiladi. Buning to‘rtta oddiy sababi bor: suv '
          'arzon va hamma yerda mavjud, u zaharli hamda yong‘inga xavfli emas, uning issiqlik '
          'sig‘imi (4,19 kJ/(kg·K)) va bug‘lanish issiqligi (atmosfera bosimida 2257 kJ/kg) juda '
          'katta, shuningdek bug‘ga aylanganda hajmi keskin kengayib katta mexanik ish bajara '
          'oladi. 4.2. O‘zgarmas bosimda suvning bug‘ga aylanish bosqichlari Tasavvur qiling, '
          'porshenli silindrda 0 °C haroratli 1 kg suv bor va unga o‘zgarmas bosimda (masalan, p = '
          '0,1 MPa) issiqlik beryapmiz. Bu jarayon to‘rtta aniq bosqichdan o‘tadi (S. L. Rivkin '
          'jadvallari va Alimov uslubiy qo‘llanmasi asosida): 1. Qaynashgacha qizish (to‘yinmagan '
          'suv): Suv 0 °C dan qaynash harorati ts gacha qiziydi. Atmosfera bosimida (0,1 MPa) ts = '
          '99,6 °C (101,3 kPa da 100 °C). Bosim qancha yuqori bo‘lsa, qaynash harorati shuncha '
          'ko‘tariladi: masalan, 1 MPa (10 bar) bosimda suv 179,9 °C da, 10 MPa da esa 311,0 °C da '
          'qaynaydi! 2. Qaynash va nam to‘yingan bug‘ (0 < x < 1): Qaynash boshlangach, butun suv '
          'bug‘ga aylanib bo‘lmaguncha harorat o‘zgarmaydi (t = ts = const). Berilayotgan issiqlik '
          'suv molekulalari orasidagi bog‘lanishni uzishga — yashirin bug‘lanish issiqligiga (r) '
          'sarflanadi. Bug‘ va suv tomchilari aralashmasidagi quruq bug‘ ulushi quruqlik darajasi '
          '(x) deyiladi (x = 0 — qaynoq suv, x = 1 — quruq to‘yingan bug‘). 3. Quruq to‘yingan '
          'bug‘ (x = 1): Oxirgi suv tomchisi ham bug‘langanda hosil bo‘ladigan bug‘. Uning '
          'entalpiyasi h″ = h′ + r ga teng. 4. O‘ta qizdirilgan bug‘ (t > ts): Agar quruq bug‘ni '
          'qozonning bug‘ o‘ta qizdirgichida yana qizdirsak, uning harorati qaynash haroratidan '
          'oshib ketadi (masalan, 540 °C gacha). Bug‘ turbinalarida aynan o‘ta qizdirilgan bug‘ '
          'ishlatiladi, chunki u turbinaning parraklarini suv tomchilari bilan yemirmaydi va '
          'yuqori FIK beradi.',
  'formulas': ['p = 0',
               'MPa) ts = 99',
               'lik darajasi (x) deyiladi (x = 0 — qaynoq suv',
               'x = 1 — quruq to‘yingan bug‘). 3. Quruq to‘yinga',
               'n bug‘ (x = 1): Oxirgi suv tomchisi ham bug‘langanda hos']},
 {'chapter': '4-dars. Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi (16-sahifa)',
  'pages': (16, 16),
  'text': 'Keltirilgan issiqlik (h t (°C) 1. Suv qizishi (t < t_s) 2. Qaynash — Nam bug‘ t = t_s = '
          'const, issiqlik r sarflanadi x = 0 → x = 1 3. O‘ta qizdirilgan bug‘ (t > t_s) h′ h″ = '
          'h′ + r 4.1-rasm. O‘zgarmas bosimda suvning qizishi, qaynashi va bug‘ning o‘ta qizish '
          'grafigi. 4.1-formula. Nam to‘yingan bug‘ entalpiyasi va o‘ta qizdirilgan bug‘ issiqligi '
          'ℎ𝑥= ℎ′ + 𝑥· 𝑟 𝑟= ℎ″ −ℎ′ bu yerda: h′ — qaynash haroratidagi suv entalpiyasi (kJ/kg); h″ '
          '— quruq to‘yingan bug‘ entalpiyasi (kJ/kg); r — bug‘lanish issiqligi (kJ/kg); x — '
          'quruqlik darajasi (0 dan 1 gacha). 4.3. Suv va to‘yingan bug‘ning amaliy jadvali (S. L. '
          'Rivkin asosida) Suv bug‘i ideal gaz qonuniga bo‘ysunmaydi, shuning uchun muhandislar '
          'uning parametrlarini maxsus suv va suv bug‘i jadvallari (S. L. Rivkin ma’lumotnomasi) '
          'hamda h–s diagramma yordamida aniqlaydilar. Quyida amaliy hisoblar uchun eng ko‘p '
          'ishlatiladigan bosimlardagi tayanch qiymatlar berilgan: Bosim p (MPa) Qaynash ts (°C) '
          'Suv entalpiyasi h′ (kJ/kg) Bug‘lanish r (kJ/kg) Quruq bug‘ h″ (kJ/kg) 0,10 (1 bar) 99,6 '
          '417,5 2257,9 2675,4 0,40 (4 bar) 143,6 604,7 2133,4 2738,1 1,00 (10 bar) 179,9 762,6 '
          '2014,8 2777,4 2,00 (20 bar) 212,4 908,6 1889,8 2798,4 4,00 (40 bar) 250,3 1087,4 1713,5 '
          '2800,9 10,0 (100 bar) 311,0 1407,9 1317,6 2725,5 E’tibor bering: Bosim ortishi bilan '
          'qaynash harorati (ts) ko‘tariladi, lekin bug‘lanish issiqligi (r) kamayib boradi. '
          'Kritik nuqtada (pkr = 22,06 MPa, tkr = 374,0 °C) suv va bug‘ orasidagi chegara butunlay '
          'yo‘qoladi (r = 0).',
  'formulas': ['t_s) 2. Qaynash — Nam bug‘ t = t_s = const',
               'h′ h″ = h′ + r 4.1-rasm. O‘zgarmas bosimda suvning q',
               'boradi. Kritik nuqtada (pkr = 22',
               'tkr = 374',
               'hegara butunlay yo‘qoladi (r = 0']},
 {'chapter': '4-dars. Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi (17-sahifa)',
  'pages': (17, 17),
  'text': '4.4. Qozonxonalarda suv tayyorlash va deaeratsiya nima uchun kerak? X. A. Alimov va N. '
          'M. Kurbanova (ToshDTU, 2022) qo‘llanmasida alohida ta’kidlanganidek, oddiy vodoprovod '
          'yoki ariq suvini to‘g‘ridan-to‘g‘ri bug‘ qozoniga yuborish qat’iyan man etiladi. Buning '
          'ikkita xavfli sababi bor: Qattiqlik tuzlari (quyqa — nakip): Suvdagi kalsiy va magniy '
          'tuzlari qozon quvurlari devoriga cho‘kib qalin qatlam hosil qiladi. Quyqa issiqlikni '
          'yomon o‘tkazadi (po‘latdan 40–100 barobar yomon), natijada quvur qizib yorilishi va '
          'yoqilg‘i sarfi 5–15 % ortib ketishi mumkin. Shuning uchun suv kimyoviy suv tozalash '
          '(KST) sexidan o‘tkaziladi (Alimov me’yoriga ko‘ra kirish harorati 25–30 °C). Erigan '
          'gazlar (kislorod O2 va CO2) — korroziya: Suvda erigan kislorod qizigan po‘lat '
          'quvurlarni tezda zanglatib teshadi. Uni chiqarib tashlash uchun atmosfera deaeratori '
          '(bosim ~0,12 MPa, harorat 104 °C) ishlatiladi: suv qaynash darajasigacha qizdirilganda '
          'erigan gazlar suvdan ajralib chiqib ketadi. 4.1-amaliy masala. Qozonda bug‘ hosil '
          'qilish uchun zarur issiqlik Sharti: Sanoat qozonxonasiga deaeratordan tsuv = 100 °C '
          'haroratli suv (hsuv ≈ 419 kJ/kg) kiradi. Qozon p = 1,0 MPa bosimda quruqlik darajasi x '
          '= 0,95 bo‘lgan nam bug‘ ishlab chiqarmoqda. Bug‘ unumdorligi D = 3,6 t/soat (= 1,0 '
          'kg/s). Qozonning foydali issiqlik quvvatini (MW) toping. Yechish: 1. 4.3-jadvaldan p = '
          '1,0 MPa uchun: h′ = 762,6 kJ/kg, r = 2014,8 kJ/kg. 2. Nam bug‘ entalpiyasi '
          '(4.1-formula): hx = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 kJ/kg. 3. 1 kg '
          'suvni shu bug‘ga aylantirish uchun zarur issiqlik: q = hx − hsuv = 2676,7 − 419,0 = '
          '2257,7 kJ/kg. 4. Qozonning foydali issiqlik quvvati: Qf = D · q = 1,0 kg/s · 2257,7 '
          'kJ/kg = 2257,7 kW ≈ 2,26 MW. 4.2-amaliy masala. Deaeratsiya uchun zarur bug‘ miqdorini '
          'baholash (Alimov asosida) Sharti: Atmosfera deaeratoriga (td = 104 °C, hd = 436 kJ/kg) '
          'kimyoviy tozalangan sovuq suv (tsuv = 25 °C, hsuv = 105 kJ/kg) Gsuv = 5 kg/s sarf bilan '
          'kirmoqda. Uni qizdirish uchun quruq to‘yingan bug‘ (h″ = 2700 kJ/kg) beriladi. Qancha '
          'bug‘ sarfi (Dd, kg/s) kerak? Yechish:',
  'formulas': ['di. Qozon p = 1',
               'bosimda quruqlik darajasi x = 0',
               'qarmoqda. Bug‘ unumdorligi D = 3',
               't/soat (= 1',
               'Yechish: 1. 4.3-jadvaldan p = 1',
               'MPa uchun: h′ = 762']},
 {'chapter': '4-dars. Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi (18-sahifa)',
  'pages': (18, 18),
  'text': '1. Deaeratorning issiqlik balansi: Dd · (h″ − hd) = Gsuv · (hd − hsuv). 2. Bug‘ '
          'beradigan issiqlik: 2700 − 436 = 2264 kJ/kg; suvga kerakli issiqlik: 436 − 105 = 331 '
          'kJ/kg. 3. Bug‘ sarfi: Dd = 5 · 331 / 2264 = 1655 / 2264 ≈ 0,73 kg/s (2,63 t/soat). '
          '4-dars bo‘yicha esda tuting Bosim qancha yuqori bo‘lsa, suvning qaynash harorati (ts) '
          'shuncha yuqori, bug‘lanish issiqligi (r) esa shuncha kichik bo‘ladi. Quruqlik darajasi '
          '(x) nam bug‘dagi quruq bug‘ ulushini ko‘rsatadi; turbinalar uchun o‘ta qizdirilgan bug‘ '
          '(t > ts) talab qilinadi. Qozon umrini saqlash uchun ikkita himoya shart: quyqaga qarshi '
          'kimyoviy suv tozalash va kislorod korroziyasiga qarshi deaerator (104 °C). O‘zini '
          'tekshirish savollari: 1. Nega 10 bar (1 MPa) bosimda suv 100 °C da emas, balki 179,9 °C '
          'da qaynaydi? 2. Atmosfera deaeratori qozonxonada qanday vazifani bajaradi? 3. Nam bug‘ '
          'entalpiyasi hx quruq to‘yingan bug‘ entalpiyasi h″ dan katta bo‘lishi mumkinmi?',
  'formulas': ['kJ/kg. 3. Bug‘ sarfi: Dd = 5 · 331 / 2264 = 1655 / 2264 ≈ 0']},
 {'chapter': '5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar '
             '(19-sahifa)',
  'pages': (19, 19),
  'text': 'Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar Dars maqsadi: '
          'Issiqlik uzatishning uchta usulini farqlash, Furye qonuni va issiqlik o‘tkazuvchanlik '
          'koeffitsiyenti (λ) mohiyatini anglash hamda bino devori va quvur izolyatsiyasining '
          'termik qarshiligini hisoblashni o‘rganish. 5.1. Issiqlik uzatishning uchta asosiy usuli '
          'M. A. Mixeyev va I. M. Mixeyeva (1977) klassik darsligining birinchi bobida '
          'ta’kidlanganidek, ikki jism yoki muhit o‘rtasida haroratlar farqi mavjud bo‘lgan har '
          'qanday joyda issiqlik issiqdan sovuqqa tomon oqadi. Tabiatda va texnikada issiqlik '
          'uzatishning uchta elementar usuli mavjud: Issiqlik o‘tkazuvchanlik (konduksiya): '
          'Issiqlikning qattiq jism ichida (yoki harakatsiz gaz/suyuqlikda) zarrachalarning '
          'bevosita to‘qnashuvi orqali uzatilishi. Misol: issiq choyga solingan metall qoshiqning '
          'dastasi qizishi yoki qishda xonadagi issiqlikning g‘isht devor orqali ko‘chaga chiqib '
          'ketishi. Konveksiya: Issiqlikning harakatlanayotgan suyuqlik yoki gaz oqimi bilan birga '
          'ko‘chirilishi. Misol: isitish radiatoridan ko‘tarilayotgan iliq havo oqimi yoki quvurda '
          'oqayotgan issiq suv. Issiqlik nurlanishi (radiatsiya): Issiqlikning elektromagnit '
          'to‘lqinlar orqali hatto bo‘shliqda (vakuumda) ham uzatilishi. Misol: Quyoshning Yerni '
          'isitishi yoki qozon o‘txonasidagi olovning quvurlarga nurlanishi. Vaqt birligida (1 '
          'sekundda) biror yuza orqali o‘tadigan issiqlik miqdori issiqlik oqimi (Q, W) deyiladi. '
          '1 m² yuzadan o‘tadigan issiqlik oqimi esa issiqlik oqimi zichligi (q = Q / F, W/m²) deb '
          'ataladi. 5.2. Furye qonuni va issiqlik o‘tkazuvchanlik koeffitsiyenti (λ) Qalinligi δ '
          '(m) bo‘lgan bir jinsli tekis devorning bir tomonida harorat t1, ikkinchi tomonida t2 '
          '(t1 > t2) bo‘lsa, devordan o‘tadigan issiqlik oqimi Furye qonuni bilan aniqlanadi. '
          'Materialning issiqlikni qanchalik yaxshi yoki yomon o‘tkazishini issiqlik '
          'o‘tkazuvchanlik koeffitsiyenti (λ, W/(m·K)) ko‘rsatadi. 5.1-formula. Bir qatlamli va '
          'ko‘p qatlamli tekis devor uchun Furye qonuni 𝑞= 𝜆 𝛿(𝑡1 −𝑡2) = 𝑡1 −𝑡2 𝑅 𝑅um = 𝛿1 𝜆1 + 𝛿2 '
          '𝜆2 + … + 𝛿𝑛 𝜆𝑛 bu yerda: q — issiqlik oqimi zichligi (W/m²); λ — materialning issiqlik '
          'o‘tkazuvchanligi (W/(m·K)); δ — qatlam qalinligi (m); R = δ/λ — qatlamning termik '
          'qarshiligi (m²·K/W). E’tibor bering: λ qancha katta bo‘lsa (masalan, mis va po‘lat), '
          'material issiqlikni shuncha tez o‘tkazadi — bunday materiallar qozon quvurlari va '
          'issiqlik almashtirgichlar uchun kerak. Aksincha, λ',
  'formulas': ['a issiqlik oqimi zichligi (q = Q / F']},
 {'chapter': '5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar '
             '(20-sahifa)',
  'pages': (20, 20),
  'text': 'qancha kichik bo‘lsa (masalan, mineral paxta, penopolistirol), material issiqlikni '
          'shuncha yaxshi ushlab qoladi — ular bino va quvurlarni izolyatsiyalash uchun '
          'ishlatiladi. Material nomi λ, W/(m·K) Issiqlik energetikasida qo‘llanilishi Mis (Cu) '
          '380–400 Yuqori samarali issiqlik almashtirgichlar, quyosh kollektorlari Uglerodli '
          'po‘lat 45–50 Qozon quvurlari, issiqlik tarmoqlari, radiatorlar Temir-beton 1,69–2,04 '
          'Bino konstruksiyalari (issiqlikni tez yo‘qotadi — izolyatsiya shart!) Pishgan g‘isht '
          'terimi 0,56–0,70 Tashqi devorlar (O‘zbekistonda keng tarqalgan) Suv (20 °C) / Havo '
          '(harakatsiz) 0,60 / 0,026 Harakatsiz havo eng yaxshi tabiiy izolyatordir Mineral paxta '
          '/ Bazalt tola 0,038–0,048 Quvurlar, qozonlar va binolar issiqlik izolyatsiyasi '
          'Penopolistirol (EPS / XPS) 0,032–0,040 Binolarning tashqi devor va poydevor issiqlik '
          'himoyasi 5.3. Ko‘p qatlamli devorda harorat taqsimoti Zamonaviy binolar va qozon '
          'devorlari bir necha qatlamdan iborat bo‘ladi. Elektr zanjirida ketma-ket ulangan '
          'qarshiliklar qo‘shilganidek, ko‘p qatlamli devorda ham har bir qatlamning termik '
          'qarshiligi (Ri = δi / λi) oddiygina qo‘shiladi. Qaysi qatlamning termik qarshiligi '
          'katta bo‘lsa, asosiy harorat pasayishi aynan shu qatlamda yuz beradi.',
  'formulas': []},
 {'chapter': '5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar '
             '(21-sahifa)',
  'pages': (21, 21),
  'text': '5.1-rasm. 380 mm g‘isht devor + 100 mm mineral paxta izolyatsiyasi bo‘ylab harorat '
          'pasayishi (Malyavina va Mixeyev metodikasi bo‘yicha). 5.4. Silindrik quvur va '
          'izolyatsiya qalinligi Issiqlik tarmoqlari va qozon quvurlari tekis emas, balki '
          'silindrik shaklga ega. Ye. A. Krasnoshchekov (1-bob) va A7 qo‘llanmasiga ko‘ra, '
          'uzunligi 1 metr bo‘lgan silindrik quvurdan yo‘qoladigan chiziqli issiqlik oqimi (ql, '
          'W/m) quvurning ichki va tashqi diametrlari nisbatining natural logarifmiga bog‘liq: '
          '5.2-formula. Silindrik quvur (yoki izolyatsiya qatlami) orqali chiziqli issiqlik oqimi '
          '𝑞𝑙= 2𝜋𝜆( 𝑡1 −𝑡2 ) ln ( 𝑑2 / 𝑑1 ) bu yerda: ql — 1 metr quvur uzunligidan o‘tadigan '
          'issiqlik (W/m); d1 va d2 — qatlamning ichki va tashqi diametrlari (m); t1, t2 — ichki '
          'va tashqi sirt haroratlari (°C). 5.1-amaliy masala. Izolyatsiya issiqlik yo‘qotishini '
          'necha barobar kamaytiradi? Sharti: Qalinligi δ1 = 0,38 m bo‘lgan pishgan g‘isht '
          'devorning (λ1 = 0,58 W/(m·K)) ichki sirti t1 = 18 °C, tashqi sirti t2 = −12 °C. 1) '
          'Izolyatsiyasiz devordan o‘tadigan issiqlik oqimi q1 ni toping; 2) Devor tashqarisiga '
          'qalinligi δ2 = 0,08 m (8 sm) mineral paxta (λ2 = 0,040 W/(m·K)) qo‘yilgach, yangi '
          'issiqlik oqimi q2 qanchaga kamayadi? Yechish:',
  'formulas': ['tiradi? Sharti: Qalinligi δ1 = 0',
               'pishgan g‘isht devorning (λ1 = 0',
               'W/(m·K)) ichki sirti t1 = 18 °C',
               'or tashqarisiga qalinligi δ2 = 0',
               'm (8 sm) mineral paxta (λ2 = 0']},
 {'chapter': '5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar '
             '(22-sahifa)',
  'pages': (22, 22),
  'text': '1. G‘isht devorning termik qarshiligi: R1 = 0,38 / 0,58 = 0,655 m²·K/W. 2. '
          'Izolyatsiyasiz issiqlik oqimi: q1 = (18 − (−12)) / 0,655 = 30 / 0,655 = 45,8 W/m². 3. '
          'Mineral paxtaning termik qarshiligi: R2 = 0,08 / 0,040 = 2,000 m²·K/W. 4. Umumiy '
          'qarshilik: Rum = 0,655 + 2,000 = 2,655 m²·K/W. 5. Yangi issiqlik oqimi: q2 = 30 / 2,655 '
          '= 11,3 W/m². Xulosa: Bor-yo‘g‘i 8 sm mineral paxta issiqlik yo‘qotishini 4,05 barobar '
          '(45,8 dan 11,3 W/m² gacha) kamaytirdi! 5.2-amaliy masala. Issiq suv quvurining '
          'izolyatsiyadan issiqlik yo‘qotishi Sharti: Tashqi diametri d1 = 0,108 m (108 mm) '
          'bo‘lgan po‘lat issiqlik quvuri qalinligi 50 mm bo‘lgan mineral paxta (λ = 0,045 '
          'W/(m·K)) bilan o‘ralgan (tashqi diametr d2 = 0,208 m). Izolyatsiyaning ichki sirti t1 = '
          '90 °C, tashqi sirti t2 = 25 °C. Uzunligi L = 100 m quvurdan jami qancha issiqlik '
          'yo‘qoladi? Yechish: 1. Diametrlar nisbati: d2 / d1 = 0,208 / 0,108 = 1,926 → ln(1,926) '
          '= 0,655. 2. 1 metr quvurdan chiziqli issiqlik yo‘qotishi (5.2-formula): ql = 2 · 3,1416 '
          '· 0,045 · (90 − 25) / 0,655 = 18,38 / 0,655 ≈ 28,1 W/m. 3. 100 metr quvurdan umumiy '
          'yo‘qotish: Q = 28,1 · 100 = 2 810 W (2,81 kW). Taqqoslash: Xuddi shu quvur '
          'izolyatsiyasiz bo‘lganida 100 metrdan 20–25 kW atrofida (deyarli 8 barobar ko‘p!) '
          'issiqlik havoga uchib ketar edi. 5-dars bo‘yicha esda tuting Issiqlik uch usulda '
          'uzatiladi: issiqlik o‘tkazuvchanlik (qattiq jismlar), konveksiya (oqayotgan '
          'suyuqlik/gaz) va nurlanish (to‘lqinlar). Ko‘p qatlamli devorning umumiy termik '
          'qarshiligi qatlamlar qarshiliklari yig‘indisiga teng: Rum = Σ(δi / λi). Issiqlik '
          'izolyatsiyasida asosiy maqsad λ ni kamaytirish (0,035–0,045 W/(m·K)), issiqlik '
          'almashtirgichlarda esa λ ni oshirishdir. O‘zini tekshirish savollari: 1. 50 mm mineral '
          'paxta (λ = 0,04) termik qarshiligi jihatidan necha millimetr g‘isht devorga (λ = 0,60) '
          'teng? 2. Nega bino izolyatsiyasini ichkaridan emas, tashqaridan qo‘yish tavsiya etiladi '
          '(5.1-rasmga qarang)? 3. Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning λ qiymati nima '
          'uchun keskin ortib ketadi?',
  'formulas': ['orning termik qarshiligi: R1 = 0',
               'atsiyasiz issiqlik oqimi: q1 = (18 − (−12)) / 0',
               'taning termik qarshiligi: R2 = 0',
               'W. 4. Umumiy qarshilik: Rum = 0',
               'Yangi issiqlik oqimi: q2 = 30 / 2',
               'i Sharti: Tashqi diametri d1 = 0']},
 {'chapter': '6-dars. Konveksiya, nurlanish va murakkab issiqlik almashinuvi (23-sahifa)',
  'pages': (23, 23),
  'text': 'Konveksiya, nurlanish va murakkab issiqlik almashinuvi Dars maqsadi: Nyuton–Rixman va '
          'Stefan–Bolsman qonunlarini bilish, o‘xshashlik sonlarining (Re, Pr, Nu) fizik ma’nosini '
          'sodda tilda tushunish hamda umumiy issiqlik uzatish koeffitsiyenti (k) ni hisoblash. '
          '6.1. Konvektiv issiqlik almashinuvi (Nyuton–Rixman qonuni) Qattiq devor yuzasi '
          '(masalan, isitish radiatori, qozon quvuri yoki bino devori) bilan uning yonidan oqib '
          'o‘tayotgan suyuqlik yoki gaz o‘rtasidagi issiqlik almashinuvi issiqlik berish '
          '(konveksiya) deyiladi. Mixeyev darsligining 2–4-boblarida ko‘rsatilganidek, bu '
          'jarayonning jadalligi issiqlik berish koeffitsiyenti (α, W/(m²·K)) bilan baholanadi. '
          '6.1-formula. Nyuton–Rixman qonuni 𝑞= 𝛼· ( 𝑡dev −𝑡suy ) 𝑄= 𝛼· 𝐹· Δ 𝑡 bu yerda: α — '
          'issiqlik berish koeffitsiyenti (W/(m²·K)); tdev — devor sirti harorati (°C); tsuy — '
          'suyuqlik/gaz harorati (°C); F — issiqlik almashish yuzasi (m²). Konveksiya ikki turga '
          'bo‘linadi: tabiiy (erkin) konveksiya — issiq havo yengillashib o‘z- o‘zidan yuqoriga '
          'ko‘tariladi (radiator, bino devorlari); majburiy konveksiya — suyuqlik yoki gaz nasos '
          'yoxud ventilyator yordamida majburan haydaladi (quvurlar, issiqlik almashtirgichlar). '
          'Majburiy konveksiyada oqim tezligi yuqori bo‘lgani uchun α qiymati o‘nlab barobar katta '
          'bo‘ladi! Issiqlik almashinuv sharoiti α, W/(m²·K) Amaliy izoh Xona ichki devori (tabiiy '
          'havo + nurlanish) 8,7 ShNQ / Malyavina hisobiy qiymati Bino tashqi devori (qishki '
          'shamol ta’sirida) 23,0 ShNQ / Malyavina hisobiy qiymati Quvurlarda majburiy havo/gaz '
          'oqimi 15 – 150 Qozon tutun gazlari, havo isitgichlar Quvurlarda majburiy suv oqimi 1 '
          '000 – 10 000 Issiqlik almashtirgichlar, qozon ekonomayzeri Suvning qaynashi va bug‘ning '
          'kondensatsiyasi 4 000 – 20 000 Eng jadal issiqlik almashinuv (qozon va kondensator) '
          '6.2. O‘xshashlik sonlari (Re, Pr, Nu) — oddiy ma’nosi Mixeyev va Krasnoshchekov '
          'darsliklarida konvektiv α ni topish uchun uchta o‘lchamsiz son (o‘xshashlik mezonlari) '
          'ko‘p uchraydi. Ularni murakkab formula sifatida emas, oddiy fizik ko‘rsatkich',
  'formulas': []},
 {'chapter': '6-dars. Konveksiya, nurlanish va murakkab issiqlik almashinuvi (24-sahifa)',
  'pages': (24, 24),
  'text': 'sifatida eslab qoling: Reynolds soni (Re = w·d / ν): Oqimning tinch (laminar, Re < '
          '2300) yoki girdobli (turbulent, Re > 10 000) ekanini ko‘rsatadi. Turbulent oqimda '
          'suyuqlik yaxshi aralashadi va issiqlik uzatish keskin kuchayadi. Prandtl soni (Pr): '
          'Suyuqlikning o‘z fizik xossalarini (qovushqoqlik va issiqlik o‘tkazuvchanlik nisbatini) '
          'tavsiflaydi (havo uchun Pr ≈ 0,7, suv uchun haroratga qarab Pr ≈ 2–7). Nusselt soni (Nu '
          '= α·d / λ): Konvektiv issiqlik almashinuvi jadalligini ko‘rsatadi. Muhandis avval Re va '
          'Pr orqali Nu ni topadi, so‘ngra undan α = Nu·λ / d ni hisoblab chiqaradi. 6.3. Issiqlik '
          'nurlanishi (Stefan–Bolsman qonuni) Harorati absolyut noldan yuqori bo‘lgan har qanday '
          'jism atrofiga issiqlik nurlari tarqatadi. Nurlanish quvvati haroratning to‘rtinchi '
          'darajasiga (T⁴) proporsionaldir! Shu sababli past haroratlarda (20–60 °C) nurlanish '
          'uncha sezilmasa-da, qozon o‘txonasida (1200–1600 °C) issiqlikning 80–90 foizi aynan '
          'nurlanish orqali uzatiladi. 6.2-formula. Real jism uchun Stefan–Bolsman qonuni 𝑞= 𝜀· 𝜎0 '
          '· 𝑇4 = 𝜀· 5,67 · ( 𝑇 100) bu yerda: ε — jismning qoralik darajasi (0 dan 1 gacha; '
          'g‘isht/bo‘yoq ≈ 0,90–0,94; yaltiroq alyuminiy folga ≈ 0,05–0,10); σ0 = 5,67·10⁻⁸ '
          'W/(m²·K⁴) — Stefan–Bolsman doimiysi; T — absolyut harorat (K). 6.4. Umumiy issiqlik '
          'uzatish koeffitsiyenti (k) Real qurilmalarda (bino devori, radiator, issiqlik '
          'almashtirgich) issiqlik bir suyuqlikdan devorga (konveksiya α1), devor ichidan '
          '(issiqlik o‘tkazuvchanlik δ/λ) va devordan ikkinchi suyuqlikka (konveksiya α2) '
          'ketma-ket o‘tadi. Bu yaxlit jarayon issiqlik uzatish deyiladi va uning bosh '
          'ko‘rsatkichi — issiqlik uzatish koeffitsiyenti (k, W/(m²·K)). 6.3-formula. Tekis devor '
          'orqali umumiy issiqlik uzatish (asosiy formula) 𝑅0 = 1 𝛼1 + ∑𝛿𝑖 𝜆𝑖 + 1 𝛼2 𝑘= 1 𝑅0 𝑄= 𝑘· '
          '𝐹· (𝑡f1 −𝑡f2) bu yerda: R0 — umumiy issiqlik uzatish qarshiligi (m²·K/W); k — issiqlik '
          'uzatish koeffitsiyenti (W/(m²·K)); tf1 va tf2 — issiq va sovuq muhit haroratlari (°C). '
          '6.1-amaliy masala. Qozon quvuridagi quyqaning (nakip) zarari Sharti: Qalinligi δp = 4 '
          'mm (0,004 m) po‘lat devor (λp = 45 W/(m·K)) bir tomondan issiq gazlar (α1 = 60 '
          'W/(m²·K)), ikkinchi tomondan qaynayotgan suv (α2 = 5000 W/(m²·K)) bilan yuviladi. 1)',
  'formulas': ['uchun Stefan–Bolsman qonuni 𝑞= 𝜀· 𝜎0 · 𝑇4 = 𝜀· 5',
               'σ0 = 5',
               'zarari Sharti: Qalinligi δp = 4 mm (0']},
 {'chapter': '6-dars. Konveksiya, nurlanish va murakkab issiqlik almashinuvi (25-sahifa)',
  'pages': (25, 25),
  'text': 'Toza devor uchun k1 ni; 2) Suv tomonida bor-yo‘g‘i 3 mm quyqa (λq = 1,0 W/(m·K)) '
          'yig‘ilganda k2 ni toping. Yechish: 1. Toza devor qarshiligi: R01 = 1/60 + 0,004/45 + '
          '1/5000 = 0,01667 + 0,00009 + 0,00020 = 0,01696 m²·K/W → k1 = 1 / 0,01696 = 59,0 '
          'W/(m²·K). 2. 3 mm quyqaning qarshiligi: Rq = 0,003 / 1,0 = 0,00300 m²·K/W (po‘lat devor '
          'qarshiligidan 33 marta katta!). 3. Quyqa bilan umumiy qarshilik: R02 = 0,01696 + '
          '0,00300 = 0,01996 m²·K/W → k2 = 1 / 0,01996 = 50,1 W/(m²·K). Xulosa: 3 mm quyqa '
          'issiqlik uzatishni 15 % pasaytirdi; gaz tomonidagi kichik α1 esa umumiy k ni cheklab '
          'turgan asosiy omildir! 6.2-amaliy masala. Quvur sirtidan nurlanish orqali issiqlik '
          'yo‘qotishni kamaytirish Sharti: Yuzasi F = 10 m² bo‘lgan issiq metall sirtning harorati '
          't = 127 °C (T = 400 K). 1) Sirt oddiy qora bo‘yoq bilan bo‘yalgan (ε1 = 0,90); 2) Sirt '
          'yaltiroq alyuminiy folga bilan qoplangan (ε2 = 0,10). Har ikki holda nurlanish '
          'quvvatini solishtiring (Stefan–Bolsman qonuni). Yechish: 1. (T / 100)⁴ = (400 / 100)⁴ = '
          '4⁴ = 256. 2. Qora sirt nurlanishi: q1 = 0,90 · 5,67 · 256 = 1 306 W/m² → 10 m² da 13,06 '
          'kW. 3. Alyuminiy folga bilan: q2 = 0,10 · 5,67 · 256 = 145 W/m² → 10 m² da 1,45 kW. '
          'Xulosa: Yaltiroq alyuminiy qoplama nurlanish yo‘qotishini 9 barobar kamaytiradi! 6-dars '
          'bo‘yicha esda tuting Umumiy issiqlik uzatish koeffitsiyenti k har doim eng kichik α dan '
          'kichik bo‘ladi — samaradorlikni oshirish uchun aynan eng sust tomondagi α ni (masalan, '
          'qovurg‘alash orqali) kuchaytirish kerak. Nurlanish T⁴ ga proporsional bo‘lgani uchun '
          'yuqori haroratli qozon o‘txonalarida hal qiluvchi rol o‘ynaydi. Qattiq quyqa qatlami (λ '
          '≈ 1 W/(m·K)) qozon samaradorligini keskin tushiradi va devor qizishiga olib keladi. '
          'O‘zini tekshirish savollari:',
  'formulas': ['da bor-yo‘g‘i 3 mm quyqa (λq = 1',
               'Toza devor qarshiligi: R01 = 1/60 + 0',
               'm²·K/W → k1 = 1 / 0',
               'mm quyqaning qarshiligi: Rq = 0',
               'bilan umumiy qarshilik: R02 = 0',
               'm²·K/W → k2 = 1 / 0']},
 {'chapter': '6-dars. Konveksiya, nurlanish va murakkab issiqlik almashinuvi (26-sahifa)',
  'pages': (26, 26),
  'text': '1. Agar α1 = 50 W/(m²·K) va α2 = 5000 W/(m²·K) bo‘lsa, k ni oshirish uchun qaysi '
          'tomonni kuchaytirish foydali? 2. Reynolds soni Re nimani bildiradi va qaysi oqimda '
          'issiqlik yaxshiroq uzatiladi? 3. Nega issiq quvurlar usti yaltiroq alyuminiy folga '
          'bilan qoplanadi?',
  'formulas': ['Agar α1 = 50 W/(m²·K) va α2 = 5000 W/(m²·K) bo‘lsa']},
 {'chapter': '7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi (27-sahifa)',
  'pages': (27, 27),
  'text': 'Issiqlik almashtirish apparatlari (IAA) va ularning hisobi Dars maqsadi: Issiqlik '
          'almashtirgichlarning asosiy turlarini bilish, to‘g‘ri va qarama- qarshi oqim '
          'afzalligini tushunish hamda issiqlik balansi va o‘rtacha logarifmik harorat bosimi '
          'yordamida apparat yuzasini hisoblash. 7.1. Issiqlik almashtirish apparati nima va '
          'qanday turlari bor? Issiqlik almashtirish apparati (IAA) — bu bir issiq muhitdan '
          'ikkinchi sovuq muhitga issiqlik uzatuvchi qurilmadir. Uyimizdagi isitish radiatori, '
          'avtomobil radiatori, issiq suv tayyorlaydigan plastinkali boyler, IES kondensatori va '
          'qozon ekonomayzeri — bularning barchasi IAA hisoblanadi. Mixeyev (7-bob) va '
          'Krasnoshchekov (12-bob) tasnifiga ko‘ra, ular ishlash prinsipiga qarab uch guruhga '
          'bo‘linadi: Rekuperativ (sirtli) apparatlar (eng keng tarqalgan): Issiq va sovuq '
          'muhitlar bir-biridan qattiq metall devor (quvur yoki yupqa plastinka) bilan ajratilgan '
          'bo‘lib, o‘zaro aralashmaydi. Misol: qobiq- quvurli va plastinkali issiqlik '
          'almashtirgichlar. Aralashtiruvchi (kontaktli) apparatlar: Issiq va sovuq muhitlar '
          'bevosita qo‘shilib issiqlik almashadi. Misol: qozonxona deaeratori va IES gradirnyasi '
          '(sovutish minorasi). Regenerativ apparatlar: Maxsus to‘ldirgich (g‘isht yoki metall '
          'g‘ildirak) navbatma-navbat avval issiq gazdan qiziydi, keyin esa sovuq havoga '
          'issiqligini beradi. Misol: katta IES qozonlarining aylanma havo qizdirgichlari. 7.2. '
          'To‘g‘ri oqim va qarama-qarshi oqim: qaysi biri samaraliroq? Rekuperativ apparatda issiq '
          'va sovuq suyuqliklar bir yo‘nalishda (to‘g‘ri oqim) yoki bir-biriga teskari yo‘nalishda '
          '(qarama-qarshi oqim) harakatlanishi mumkin. Quyidagi grafikdan ko‘rinib turibdiki, '
          'qarama-qarshi oqim har doim ustunlikka ega: unda haroratlar farqi apparatning butun '
          'uzunligi bo‘ylab bir tekis saqlanadi, sovuq suyuqlikni hatto issiq suyuqlikning chiqish '
          'haroratidan ham balandroq qizdirish mumkin, natijada talab qilinadigan metall yuzasi '
          '(F) 15–30 % kichikroq chiqadi!',
  'formulas': []},
 {'chapter': '7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi (28-sahifa)',
  'pages': (28, 28),
  'text': '7.1-rasm. To‘g‘ri va qarama-qarshi oqimli issiqlik almashtirgichlarda harorat '
          'o‘zgarishi (Mixeyev 7-bob asosida). 7.3. Issiqlik almashtirgichni hisoblashning ikki '
          'asosiy tenglamasi Har qanday IAA ni hisoblash (loyihalash yoki tekshirish) bor-yo‘g‘i '
          'ikkita fundamental tenglamaga tayanadi: issiqlik balansi tenglamasi (issiqlik qancha '
          'berilsa, shuncha olinadi) va issiqlik uzatish tenglamasi. 7.1-formula. Issiqlik balansi '
          'va issiqlik uzatish asosiy tenglamalari 𝑄= 𝐺1𝑐𝑝1 (𝑡1 ′ −𝑡1 ″ ) = 𝐺2𝑐𝑝2 (𝑡2 ″ −𝑡2 ′ ) = '
          '𝑘· 𝐹· Δ 𝑡o‘rt bu yerda: G1, G2 — issiq va sovuq muhit massaviy sarflari (kg/s); t′ — '
          'kirish, t″ — chiqish haroratlari (°C); k — issiqlik uzatish koeffitsiyenti (W/(m²·K)); '
          'F — issiqlik almashish yuzasi (m²); Δto‘rt — o‘rtacha logarifmik harorat bosimi (°C). '
          '7.2-formula. O‘rtacha logarifmik harorat bosimi (Δto‘rt) Δ 𝑡o‘rt = Δ 𝑡katta −Δ 𝑡kichik '
          'ln ( Δ 𝑡katta / Δ 𝑡kichik ) bu yerda: Δtkatta va Δtkichik — apparatning ikki uchidagi '
          'issiq va sovuq suyuqlik haroratlari farqining kattasi va kichigi. Qulay qoida: agar '
          'Δtkatta / Δtkichik ≤ 1,7 bo‘lsa, oddiy o‘rtacha arifmetik (Δtkatta + Δtkichik)/2 ni '
          'olish ham 2 % aniqlik beradi!',
  'formulas': []},
 {'chapter': '7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi (29-sahifa)',
  'pages': (29, 29),
  'text': '7.4. Qobiq-quvurli va plastinkali apparatlar taqqoslovi Ko‘rsatkich Qobiq-quvurli IAA '
          'Plastinkali IAA (zamonaviy ITP) Issiqlik uzatish (k, suv-suv) 800 – 1 500 W/(m²·K) 3 '
          '000 – 6 000 W/(m²·K) (3–4 barobar yuqori) O‘lchami va vazni Katta, uzun, ko‘p joy '
          'egallaydi Juda ixcham, qobiq-quvurlidan 4– 5 marta kichik Bosim va harorat chegarasi '
          'Yuqori bosim va bug‘ uchun juda chidamli Odatda 1,6–2,5 MPa va 150–180 °C gacha '
          'Tozalash va xizmat ko‘rsatish Ichki quvurlarni mexanik tozalash qiyinroq Yig‘ma turlari '
          'oson ochilib yuviladi, quvvat qo‘shish mumkin 7.1-amaliy masala (Krasnoshchekov 12-bob '
          'asosida). Issiq suv boyleri yuzasini hisoblash Sharti: Bino issiqlik punktida (ITP) '
          'plastinkali qarama-qarshi oqimli suv-suv issiqlik almashtirgich sovuq vodoprovod suvini '
          't2′ = 10 °C dan t2″ = 60 °C gacha qizdiradi (sarfi G2 = 1,0 kg/s, cp = 4,19 kJ/(kg·K)). '
          'Isituvchi tarmoq suvi t1′ = 95 °C da kirib, t1″ = 45 °C da chiqadi. Issiqlik uzatish '
          'koeffitsiyenti k = 3500 W/(m²·K). Kerakli issiqlik almashish yuzasi F ni toping. '
          'Yechish: 1. Issiqlik yuklamasi (7.1-formula): Q = 1,0 · 4190 · (60 − 10) = 209 500 W '
          '(209,5 kW). 2. Qarama-qarshi oqimda ikki uchdagi harorat farqlari: 1-uch (issiq kirish '
          '/ sovuq chiqish): Δt1 = 95 − 60 = 35 °C; 2-uch (issiq chiqish / sovuq kirish): Δt2 = 45 '
          '− 10 = 35 °C. 3. Ikkala uchdagi farq teng bo‘lgani uchun: Δto‘rt = 35 °C. 4. Kerakli '
          'issiqlik almashish yuzasi: F = Q / (k · Δto‘rt) = 209 500 / (3500 · 35) = 209 500 / 122 '
          '500 ≈ 1,71 m². Javob: Taxminan 1,71 m² yuzali ixcham plastinkali apparat yetarli '
          '(zaxira 15 % bilan ~2,0 m² tanlanadi). 7.2-amaliy masala. To‘g‘ri va qarama-qarshi '
          'oqimda Δto‘rt ni taqqoslash Sharti: Issiq suv 110 °C dan 70 °C gacha soviydi, sovuq suv '
          'esa 20 °C dan 60 °C gacha qiziydi. Qarama-qarshi oqim va to‘g‘ri oqim uchun o‘rtacha '
          'logarifmik harorat bosimini (Δto‘rt) hisoblab solishtiring.',
  'formulas': ['G2 = 1',
               'cp = 4',
               'Isituvchi tarmoq suvi t1′ = 95 °C da kirib',
               't1″ = 45 °C da chiqadi. Issiqlik uzatish koeffitsi',
               'yenti k = 3500 W/(m²·K). Kerakli issiqlik almashish yu',
               'k yuklamasi (7.1-formula): Q = 1']},
 {'chapter': '7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi (30-sahifa)',
  'pages': (30, 30),
  'text': 'Yechish: 1. Qarama-qarshi oqimda: 1-uchda 110 − 60 = 50 °C; 2-uchda 70 − 20 = 50 °C → '
          'Δto‘rt = 50,0 °C. 2. To‘g‘ri oqimda: kirishda Δtkatta = 110 − 20 = 90 °C; chiqishda '
          'Δtkichik = 70 − 60 = 10 °C. Δto‘rt = (90 − 10) / ln(90 / 10) = 80 / 2,197 = 36,4 °C. '
          'Xulosa: Xuddi shu issiqlikni uzatish uchun to‘g‘ri oqimli apparat qarama-qarshi '
          'oqimlisidan 50 / 36,4 = 1,37 barobar (37 %) kattaroq va qimmatroq bo‘lishi kerak! '
          '7-dars bo‘yicha esda tuting Har qanday IAA hisobi Q = G·cp·Δt va Q = k·F·Δto‘rt '
          'tenglamalariga asoslanadi. Qarama-qarshi oqim har doim to‘g‘ri oqimdan samaraliroq '
          'bo‘lib, kichikroq yuzada ko‘proq issiqlik uzatadi. O‘zbekistondagi zamonaviy '
          'binolarning issiqlik punktlarida yuqori k tufayli plastinkali apparatlar standartga '
          'aylangan. O‘zini tekshirish savollari: 1. Rekuperativ va aralashtiruvchi issiqlik '
          'almashtirgichlar bir-biridan nimasi bilan farq qiladi? 2. Nega to‘g‘ri oqimda sovuq '
          'suyuqlikni issiq suyuqlikning chiqish haroratidan baland qizdirib bo‘lmaydi? 3. Apparat '
          'ichida quyqa yig‘ilib k ikki barobar kamaysa, uning issiqlik quvvati qanday o‘zgaradi?',
  'formulas': ['C. Δto‘rt = (90 − 10) / ln(90 / 10) = 80 / 2']},
 {'chapter': '8-dars. Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari '
             '(31-sahifa)',
  'pages': (31, 31),
  'text': 'Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari Dars maqsadi: Bug‘ va '
          'suv isitish qozonlarining tuzilishini, yoqilg‘i yonish issiqligi va qozonning issiqlik '
          'balansini (FIK), qozonxona yordamchi tugunlarini hamda IES va IEM (kogeneratsiya) '
          'farqini aniq bilish. 8.1. Qozon qurilmasi qanday ishlaydi? X. A. Alimov (ToshDTU, 2022) '
          'va G. P. Pankratov (2-bob) darsliklariga ko‘ra, qozon qurilmasi — bu organik '
          'yoqilg‘ining kimyoviy energiyasini yonish orqali suvga (suv isitish qozoni) yoki yuqori '
          'bosimli bug‘ga (bug‘ qozoni) o‘tkazib beradigan issiqlik generatoridir. Zamonaviy '
          'energetik qozon quyidagi asosiy qizish yuzalaridan tashkil topadi: O‘txona va ekran '
          'quvurlari: Yoqilg‘i (tabiiy gaz, ko‘mir) yonadigan kamera; olovning nurlanish issiqligi '
          'devorlardagi suvli ekran quvurlariga o‘tadi va suv qaynaydi. Baraban (yoki to‘g‘ri '
          'oqimli kontur): Suv va bug‘ aralashmasini ajratib, quruq bug‘ni yuqoriga yo‘naltiradi. '
          'Bug‘ o‘ta qizdirgich: Quruq to‘yingan bug‘ni 400–565 °C gacha qizdiradi (faqat bug‘ '
          'qozonlarida). Suv ekonomayzeri va havo qizdirgich («dum» yuzalari): Mo‘ridan chiqib '
          'ketayotgan tutun gazlarining qoldiq issiqligini ushlab qolib, qozonga kirayotgan suvni '
          'va yonish havosini oldindan isitadi — bu qozon FIK ni 8–12 % oshiradi! O‘txona '
          'Nurlanish (qaynash) O‘ta qizdirgich Bug‘: 500–565 °C Ekonomayzer Suvni oldindan isitish '
          'Havo qizdirgich → Mo‘ri Chiqish gazi: 120–150 °C 8.1-rasm. Tutun gazlarining qozon '
          'qizish yuzalari bo‘ylab harakatlanishi (harorat 1500 °C dan ~130 °C gacha tushadi). '
          '8.2. Yoqilg‘i yonish issiqligi va qozonning issiqlik balansi 1 kg qattiq/suyuq yoqilg‘i '
          'yoki 1 m³ tabiiy gaz to‘liq yonganda ajralib chiqadigan issiqlik miqdori quyi yonish '
          'issiqligi (Qir) deyiladi. O‘zbekistondagi tabiiy gaz uchun o‘rtacha Qir ≈ 33,5– 35,5 '
          'MJ/m³ (8000–8500 kkal/m³), Angren qo‘ng‘ir ko‘miri uchun ~12–15 MJ/kg, mazut uchun ~40 '
          'MJ/kg. Taqqoslash uchun shartli yoqilg‘i tushunchasi ishlatiladi: 1 kg shartli yoqilg‘i '
          '(sh.y.) = 29,31 MJ = 7000 kkal. Qozonning foydali ish koeffitsiyenti (ηq) odatda '
          'teskari issiqlik balansi orqali — barcha issiqlik yo‘qotishlarini 100 % dan ayirish '
          'yo‘li bilan aniqlanadi (Pankratov 2-bob):',
  'formulas': ['kg shartli yoqilg‘i (sh.y.) = 29',
               'MJ = 7000 kkal. Qozonning foydali ish koeffitsiye']},
 {'chapter': '8-dars. Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari '
             '(32-sahifa)',
  'pages': (32, 32),
  'text': '8.1-formula. Qozonning teskari issiqlik balansi va yoqilg‘i sarfi 𝜂𝑞= 100 −(𝑞2 + 𝑞3 + '
          '𝑞4 + 𝑞5 + 𝑞6) 𝐵= 𝑄𝑓 𝑄𝑖 𝑟· 𝜂𝑞 bu yerda: q2 — chiqib ketayotgan tutun gazlari bilan '
          'yo‘qotish (eng kattasi: 4–8 %); q3 — kimyoviy chala yonish (CO, 0–1 %); q4 — mexanik '
          'chala yonish (ko‘mirda 1–4 %, gazda 0 %); q5 — tashqi muhitga nurlanish/konveksiya '
          '(0,5–2 %); q6 — shlak issiqligi (gazda 0 %); B — yoqilg‘i sarfi (m³/s yoki kg/s). 8.3. '
          'Qozonxonaning muhim yordamchi tugunlari (Alimov, 2022) Qozonxona faqat qozonning '
          'o‘zidan iborat emas. X. A. Alimov qo‘llanmasiga muvofiq, barqaror ishlash uchun '
          'quyidagi uchta yordamchi tugun bo‘lishi shart: (1) Reduksion-sovutish qurilmasi (RSQ) — '
          'yuqori bosimli va haroratli bug‘ni texnologik iste’molchi talab qilgan pastroq '
          'bosim/haroratga tushirib beradi; (2) Uzluksiz puflash separatori — qozon barabanidan '
          'tuzli suvni chiqarib tashlashda hosil bo‘ladigan ikkilamchi bug‘ni ajratib olib '
          'deaeratorga qaytaradi (issiqlikni tejaydi); (3) Kondensat baki va deaerator — qaytib '
          'kelgan toza kondensatni yig‘ib, yangi tozalangan suv bilan aralashtirib '
          'gazsizlantiradi. 8.4. IES va IEM (kogeneratsiya) o‘rtasidagi asosiy farq Mezon IES '
          '(Kondensatsion elektr stansiya) IEM (Issiqlik elektr markazi) Asosiy mahsuloti Faqat '
          'elektr energiyasi Bir vaqtning o‘zida elektr + issiqlik Ishlatilgan bug‘ taqdiri '
          'Kondensatorda sovutilib, issiqligi suvga/havoga chiqariladi Turbinadan olingan bug‘ '
          'shahar isitish tarmog‘i suvini qizdiradi Yoqilg‘idan foydalanish 35–42 % (BGQ da 55–60 '
          '%) 75–85 % (eng yuqori yoqilg‘i samaradorligi) Joylashuv talabi Yoqilg‘i va katta suv '
          'manbai yonida Issiqlik iste’molchilariga (shahar, zavod) yaqin joyda 8.1-amaliy masala. '
          'Tabiiy gaz qozonining FIK va soatlik gaz sarfini topish Sharti: Tabiiy gazda (Qir = '
          '34,0 MJ/m³) ishlaydigan suv isitish qozonining foydali issiqlik quvvati Qf = 2,0 MW (= '
          '2,0 MJ/s). O‘lchovlar natijasida yo‘qotishlar aniqlandi: q2 = 6,2 %, q3 = 0,3 %, q5 = '
          '1,5 % (gazda q4 = q6 = 0). Qozon FIK ni va soatlik tabiiy gaz sarfini (m³/soat) toping. '
          'Yechish:',
  'formulas': ['sh Sharti: Tabiiy gazda (Qir = 34',
               'foydali issiqlik quvvati Qf = 2',
               'MW (= 2',
               'a yo‘qotishlar aniqlandi: q2 = 6',
               'q3 = 0',
               'q5 = 1']},
 {'chapter': '8-dars. Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari '
             '(33-sahifa)',
  'pages': (33, 33),
  'text': '1. Qozonning foydali ish koeffitsiyenti (8.1-formula): ηq = 100 − (6,2 + 0,3 + 1,5) = '
          '92,0 % (0,92). 2. Sekundlik gaz sarfi: B = 2,0 / (34,0 · 0,92) = 2,0 / 31,28 = 0,06394 '
          'm³/s. 3. Soatlik gaz sarfi: Bsoat = 0,06394 · 3600 ≈ 230,2 m³/soat. Amaliy eslatma: '
          'Agar mo‘ridan chiqayotgan tutun gazi harorati 20 °C ga oshib ketsa, q2 taxminan 1 % ga '
          'ko‘payadi — bu esa yiliga minglab kub metr ortiqcha gaz sarfi demakdir! Qozonxona '
          'ishlatishda 3 ta amaliy oltin qoida 1) Chiqish tutun gazi haroratini kuzating: gaz '
          'qozonlarida me’yor 110–145 °C; har 15–20 °C oshish ~1 % ortiqcha gaz sarfiga olib '
          'keladi. 2) Ortiqcha havo (αhavo) balansi: havo kam bo‘lsa chala yonish (CO) va qurum '
          'hosil bo‘ladi, havo haddan ko‘p bo‘lsa ortiqcha havo issiqlikni mo‘ridan olib chiqib '
          'ketadi (gaz gorelkasi uchun optimal αhavo = 1,05–1,15). 3) Kondensatni albatta '
          'qaytaring: 80–90 °C li toza kondensatni qozonga qaytarish ham suv tozalash xarajatini, '
          'ham gaz sarfini 10–15 % kamaytiradi. 8-dars bo‘yicha esda tuting Qozon FIK ni '
          'aniqlashda eng katta yo‘qotish — mo‘ridan chiqib ketayotgan tutun gazlari issiqligi '
          '(q2). Zamonaviy gaz qozonlarining me’yoriy FIK 90–94 % ni tashkil etadi (kondensatsion '
          'qozonlarda yanada yuqori). IEM (kogeneratsiya) kondensator yo‘qotishini shahar '
          'isitishiga yo‘naltirib, yoqilg‘idan foydalanishni 75–85 % ga yetkazadi. O‘zini '
          'tekshirish savollari: 1. Qozonda ekonomayzer nima vazifani bajaradi va u qayerda '
          'joylashadi? 2. Nega tabiiy gazda ishlaydigan qozonlarda q4 va q6 nolga teng bo‘ladi? 3. '
          'IES va IEM o‘rtasidagi asosiy texnik-iqtisodiy farq nimada?',
  'formulas': ['fitsiyenti (8.1-formula): ηq = 100 − (6',
               'Sekundlik gaz sarfi: B = 2',
               'Soatlik gaz sarfi: Bsoat = 0',
               'orelkasi uchun optimal αhavo = 1']},
 {'chapter': '9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
             '(34-sahifa)',
  'pages': (34, 34),
  'text': 'Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari Dars maqsadi: '
          'O‘zbekistonning ShNQ 2.04.07-22 («Issiqlik tarmoqlari») va ShNQ 2.01.18-24 me’yoriy '
          'talablarini bilish, issiqlik tarmoqlarining tuzilishini tushunish hamda bino issiqlik '
          'yo‘qotishlarini hisoblash asoslarini egallash. 9.1. Issiqlik tarmoqlari tasnifi (ShNQ '
          '2.04.07-22 bo‘yicha) Qozonxona yoki IEM da ishlab chiqarilgan issiqlik energiyasini '
          'turar joy va korxonalarga yetkazib beruvchi quvurlar, nasos stansiyalari va issiqlik '
          'punktlari majmui issiqlik tarmog‘i deyiladi. O‘zbekiston Respublikasida ushbu soha ShNQ '
          '2.04.07-22 «Issiqlik tarmoqlari» (Qurilish vazirining 10.11.2022 yildagi 198-son '
          'buyrug‘i, Adliya vazirligi hisob raqami №125) bilan tartibga solinadi. ShNQ 2.04.07-22 '
          'qo‘llanish doirasi: harorati 200 °C gacha va bosimi Py = 2,5 MPa gacha bo‘lgan issiq '
          'suv hamda harorati 350 °C gacha va bosimi Py = 4,0 MPa gacha bo‘lgan suv bug‘ini '
          'tashuvchi tarmoqlarni loyihalash qoidalarini belgilaydi. Vazifasiga ko‘ra tarmoqlar uch '
          'bosqichga bo‘linadi: 1. Magistral issiqlik tarmoqlari: Issiqlik manbaidan '
          '(IEM/qozonxona) turar joy mavzelari va yirik korxonalarga kirish joyigacha bo‘lgan '
          'katta diametrli asosiy quvurlar. 2. Taqsimlovchi tarmoqlar: Mavze va korxona hududi '
          'ichida markaziy issiqlik punktidan (MIP) tarqaluvchi quvurlar. 3. Tarmoqlanish (ulash '
          'liniyasi): Alohida bino va inshootning individual issiqlik punktigacha (ITP) keladigan '
          'uchastka. IEM / Qozonxona Ta’minlovchi: 95–130 °C Qaytuvchi: 50–70 °C Magistral (issiq) '
          'ITP / ABT tuguni IAA + Avtomatika + Issiqlik hisoblagichi 70–85 °C Bino isitish tizimi '
          'Radiatorlar, iliq pol va issiq suv (IGT) 9.1-rasm. Ikki quvurli yopiq '
          'markazlashtirilgan issiqlik ta’minoti sxemasi (ShNQ 2.04.07-22 asosida). ShNQ '
          '2.04.07-22 da zamonaviy binolar uchun avtomatlashtirilgan boshqaruv tuguni (ABT) '
          'tushunchasi kiritilgan: u binoning issiqlik tizimini tarmoqqa ulash nuqtasida '
          'o‘rnatilib, tashqi havo haroratiga qarab harorat va gidravlik rejimni avtomatik '
          'rostlaydi hamda issiqlik energiyasini aniq hisobga oladi. O‘zbekistonda hozirda ochiq '
          'tizimlardan (radiator suvi jo‘mrakdan oqadigan eski tizim) yopiq tizimlarga (ITP da '
          'plastinkali boyler orqali toza ichimlik suvini qizdirish) o‘tish ustuvor hisoblanadi.',
  'formulas': ['ti 200 °C gacha va bosimi Py = 2', 'ti 350 °C gacha va bosimi Py = 4']},
 {'chapter': '9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
             '(35-sahifa)',
  'pages': (35, 35),
  'text': '9.2. Binolarning issiqlik yo‘qotishlari (Malyavina, 2007) Isitish tizimi to‘g‘ri '
          'ishlashi uchun qishda binodan qancha issiqlik tashqariga chiqib ketayotganini bilish '
          'kerak. Ye. G. Malyavina (*Binolarning issiqlik yo‘qotishlari*) qo‘llanmasiga ko‘ra, '
          'binoning umumiy issiqlik yo‘qotishi ikkita asosiy tarkibiy qismdan iborat: Transmissiya '
          'issiqlik yo‘qotishi (Qtr): Tashqi devorlar, derazalar, tom, eshiklar va poydevor orqali '
          'issiqlik uzatish yo‘li bilan chiqib ketadigan issiqlik. Infiltratsiya (shamollatish) '
          'issiqlik yo‘qotishi (Qinf): Deraza tirqishlari va shamollatish kanallari orqali xonaga '
          'kiradigan sovuq tashqi havoni xona haroratigacha (+20 °C) isitishga sarflanadigan '
          'issiqlik. 9.1-formula. Bino to‘suvchi konstruksiyalaridan transmissiya issiqlik '
          'yo‘qotishi 𝑄tr = ∑𝐹𝑖 𝑅0𝑖 · (𝑡ichki −𝑡tashqi) · 𝑛 bu yerda: Fi — har bir konstruksiya '
          '(devor, deraza, tom) yuzasi (m²); R0i — uning umumiy issiqlik uzatish qarshiligi '
          '(m²·K/W); tichki — xona hisobiy harorati (odatda +20 °C); ttashqi — hududning eng sovuq '
          '5 kunlik harorati (Toshkent uchun −15 °C atrofida); n — tashqi muhitga nisbatan '
          'tuzatish koeffitsiyenti (tashqi devor/deraza uchun n = 1,0). 9.3. ShNQ 2.01.18-24 '
          'bo‘yicha energiya sarfi normalari O‘zbekistonda binolarni isitish va shamollatishga '
          'sarflanadigan energiya miqdori ShNQ 2.01.18-24 (Qurilish va uy-joy kommunal xo‘jaligi '
          'vazirining 14.01.2025 yildagi 01/2-4-son buyrug‘i, Adliya vazirligi №330) bilan '
          'me’yorlanadi. Normativ ko‘rsatkich hududning isitish mavsumi gradus- sutkasi (Dd, '
          '°C·sutka) ga qarab belgilanadi. Quyida hujjatning 2-jadvalidan amaliy misollar '
          'keltirilgan: Bino turi (ShNQ 2.01.18-24, 2- jadval) Dd ≤ 2000 (W/m²) 2000 < Dd ≤ 3000 '
          '(W/m²) Dd > 3000 (W/m²) Maktabgacha ta’lim tashkilotlari (1 qavatli) 100 110 '
          'Maktabgacha ta’lim tashkilotlari (2 qavatli) Umumta’lim maktablari (2 qavatli) '
          'Umumta’lim maktablari (3 qavatli) Akademik litsey va kollejlar (2 qavatli) Akademik '
          'litsey va kollejlar (3 qavatli)',
  'formulas': ['tashqi devor/deraza uchun n = 1']},
 {'chapter': '9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
             '(36-sahifa)',
  'pages': (36, 36),
  'text': 'Xulosa: Qavatlar soni ortishi bilan binoning ixchamligi oshadi va 1 m² maydonga to‘g‘ri '
          'keladigan normativ issiqlik sarfi (qov) sezilarli kamayadi. 9.1-amaliy masala. 3 '
          'qavatli maktabning normativ isitish quvvatini baholash Sharti: Toshkent shahrida (Dd ≈ '
          '2000–2500 °C·sutka, ya’ni 2-ustun: 2000 < Dd ≤ 3000) joylashgan 3 qavatli umumta’lim '
          'maktabining umumiy isitiladigan maydoni A = 3 200 m². 1) ShNQ 2.01.18-24 bo‘yicha '
          'maktabning isitish va tabiiy shamollatish uchun normativ maksimal issiqlik quvvatini '
          '(kW) toping; 2) Agar isitish tizimidagi harorat grafigi 80/60 °C (Δt = 20 °C) bo‘lsa, '
          'kirish quvuridagi issiq suv sarfini (t/soat) hisoblang. Yechish: 1. 9.3-jadvaldan 3 '
          'qavatli maktab uchun (2000 < Dd ≤ 3000): qov = 50 W/m². 2. Normativ issiqlik quvvati: Q '
          '= qov · A = 50 · 3200 = 160 000 W = 160 kW (0,16 MW). 3. Issiq suv massaviy sarfi '
          '(7.1-formuladan): G = Q / (cp · Δt) = 160 / (4,19 · 20) = 160 / 83,8 = 1,91 kg/s. 4. '
          'Soatlik sarf: Gsoat = 1,91 · 3,6 ≈ 6,87 t/soat. 9.2-amaliy masala. Xonaning '
          'transmissiya issiqlik yo‘qotishini hisoblash Sharti: Toshkentdagi burchak xonasining '
          'tashqi g‘isht devori yuzasi Fdev = 18 m² (R0,dev = 1,20 m²·K/W), ikki qavatli oynali '
          'derazasi yuzasi Fder = 4 m² (R0,der = 0,42 m²·K/W). Ichki harorat tichki = +20 °C, '
          'tashqi hisobiy harorat ttashqi = −15 °C (n = 1,0). Xonaning transmissiya issiqlik '
          'yo‘qotishini (W) toping. Yechish: 1. Haroratlar farqi: Δt = 20 − (−15) = 35 °C. 2. '
          'Devor orqali yo‘qotish: Qdev = (18 / 1,20) · 35 = 15 · 35 = 525 W. 3. Deraza orqali '
          'yo‘qotish: Qder = (4 / 0,42) · 35 = 9,52 · 35 ≈ 333 W. 4. Jami transmissiya yo‘qotishi: '
          'Qtr = 525 + 333 = 858 W. E’tibor bering: Deraza yuzasi devordan 4,5 marta kichik bo‘lsa '
          'ham, umumiy yo‘qotishning qariyb 39 % i aynan derazaga to‘g‘ri kelmoqda! 9-dars '
          'bo‘yicha esda tuting ShNQ 2.04.07-22 O‘zbekistonda 200 °C / 2,5 MPa gacha suv va 350 °C '
          '/ 4,0 MPa gacha bug‘ tarmoqlarini loyihalashni belgilaydi.',
  'formulas': ['harorat grafigi 80/60 °C (Δt = 20 °C) bo‘lsa',
               'ov · A = 50 · 3200 = 160 000 W = 160 kW (0',
               'iy sarfi (7.1-formuladan): G = Q / (cp · Δt) = 160 / (4',
               'kg/s. 4. Soatlik sarf: Gsoat = 1',
               'qi g‘isht devori yuzasi Fdev = 18 m² (R0',
               'dev = 1']},
 {'chapter': '9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
             '(37-sahifa)',
  'pages': (37, 37),
  'text': 'Binoning issiqlik yo‘qotishi transmissiya (devor/deraza/tom) va infiltratsiya (sovuq '
          'havo kirishi) yig‘indisidan iborat. ShNQ 2.01.18-24 bo‘yicha binoning solishtirma '
          'issiqlik sarfi (W/m²) uning turi, qavatliligi va iqlim zonasi (Dd) ga bog‘liq. O‘zini '
          'tekshirish savollari: 1. Magistral, taqsimlovchi va tarmoqlanish issiqlik tarmoqlari '
          'bir-biridan nimasi bilan farq qiladi? 2. Nega 1 qavatli bog‘cha binosi 2 qavatlisiga '
          'qaraganda 1 m² uchun ko‘proq issiqlik sarflaydi? 3. Ochiq va yopiq issiqlik ta’minoti '
          'tizimlarining farqini tushuntirib bering.',
  'formulas': []},
 {'chapter': '10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
             '(38-sahifa)',
  'pages': (38, 38),
  'text': 'Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi Dars maqsadi: '
          'Issiqlik energiyasi hisoblagichining ishlash prinsipini, EN 1434 / MID standartlari '
          'talablarini (aniqlik sinflari, 5DN/10DN montaj qoidasi), past-ΔT muammosini hamda '
          'issiqlik tizimlarida energiya tejashning 5 ta asosiy chorasini o‘zlashtirish. 10.1. '
          'Issiqlik hisoblagichi qanday ishlaydi? «O‘lchanmagan energiyani boshqarib bo‘lmaydi» — '
          'bu issiqlik energetikasi va energiya auditining oltin qoidasidir. Zamonaviy issiqlik '
          'energiyasi hisoblagichi (EN 1434-1:2022 va Yevropa MID 2014/32/EU MI-004 direktivasi '
          'asosida) uchta tarkibiy qismdan iborat yagona o‘lchov majmuasidir: 1. Oqim datchigi '
          '(sarf o‘lchagich): Quvurdan o‘tayotgan suv hajmini (m³) o‘lchaydi (ultratovushli, '
          'elektromagnit yoki mexanik-qanotchali). 2. Juftlangan harorat datchiklari (Pt500 / '
          'Pt100, EN 60751): Biri ta’minlovchi (issiq, θ1), ikkinchisi qaytuvchi (sovigan, θ2) '
          'quvurga o‘rnatilib, aniq haroratlar farqini (Δθ = θ1 − θ2) o‘lchaydi. 3. Elektron '
          'hisoblagich (kalkulyator): Oqim va harorat signallarini qabul qilib, suvning zichligi '
          'va issiqlik sig‘imini (k-koeffitsiyent) hisobga olgan holda iste’mol qilingan issiqlik '
          'energiyasini (kVt·soat, MWh yoki GJ) uzluksiz jamlaydi. 10.1-formula. Yopiq tizimda '
          'issiqlik hisoblagichining asosiy hisoblash tenglamasi 𝑄= ∫𝐺· (ℎ1 −ℎ2) 𝑑𝜏≈𝑉· 𝑘𝑡· (𝜃1 '
          '−𝜃2) bu yerda: Q — o‘lchangan issiqlik energiyasi (kJ yoki kVt·soat); V — o‘tgan suv '
          'hajmi (m³); kt — issiqlik koeffitsiyenti (harorat va bosimga bog‘liq, kJ/(m³·K)); θ1, '
          'θ2 — kirish va chiqish haroratlari (°C). 10.2. EN 1434 aniqlik sinflari va montaj '
          'qoidalari EN 1434 va MID (MI-004) standartlari issiqlik hisoblagichlarini uchta aniqlik '
          'sinfiga ajratadi: 1- sinf (eng yuqori aniqlik — magistral tarmoqlar va IEM chiqishi '
          'uchun), 2-sinf (eng keng tarqalgan — ko‘p qavatli uylar va korxonalar ITP si uchun) va '
          '3-sinf (xonadon darajasidagi hisoblagichlar uchun). Ruxsat etilgan maksimal nisbiy '
          'xatoliklar (MPE) quyidagicha belgilanadi: Tarkibiy qism 1-sinf / 2-sinf MPE formulasi '
          '(MID MI-004) Amaliy talab va chegara Oqim datchigi (Ef) 1-sinf: ±(1 + 0,01·qp/q); '
          '2-sinf: ± (2 + 0,02·qp/q) Har qanday holatda ±5 % dan oshmasligi shart; qp/qi ≥ 10',
  'formulas': []},
 {'chapter': '10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
             '(39-sahifa)',
  'pages': (39, 39),
  'text': 'Tarkibiy qism 1-sinf / 2-sinf MPE formulasi (MID MI-004) Amaliy talab va chegara '
          'Harorat juftligi (Et) ±(0,5 + 3·Δθmin / Δθ) % Isitish tizimlari uchun afzal Δθmin = 3 '
          'K; Δθmax/Δθmin ≥ 10 Kalkulyator (Ec) ±(0,5 + Δθmin / Δθ) % Harorat farqi qancha kichik '
          'bo‘lsa, xatolik shuncha ortadi Kirish to‘g‘ri uchastkasi: ≥ 5DN–10DN Oqim datchigi '
          'Chiqish: ≥ 3DN–5DN Oqim yo‘nalishi (filtr oldinda) Tirsak va zadvijkalar datchikdan '
          'uzoqda! 10.1-rasm. Issiqlik hisoblagichi oqim datchigini to‘g‘ri montaj qilish (5DN / '
          '10DN qoidasi). Past-ΔT sindromi (Low-ΔT) nima va nega xavfli? Agar binoda radiatorlar '
          'noto‘g‘ri sozlangan yoki ortiqcha suv aylanayotgan bo‘lsa, ta’minlovchi va qaytuvchi '
          'suv haroratlari farqi (Δθ) 20–25 °C o‘rniga 3–5 °C gacha tushib ketadi. Natijada: (1) '
          'nasoslar keragidan 3–4 barobar ko‘p elektr sarflaydi; (2) issiqlik hisoblagichining '
          'nisbiy xatoligi keskin ortadi; (3) IEM va qozonxona samaradorligi tushib ketadi. 10.3. '
          'Issiqlik energetikasida tejamkorlikning 5 ta eng samarali chorasi ShNQ 2.01.18-24, A2 '
          '(ob-havoga bog‘liq avtomatika) va A7/A8 (quvur izolyatsiyasi) qo‘llanmalari asosida '
          'amaliyotda eng tez o‘zini oqlaydigan 5 ta chora quyidagilardir: 1. Ob-havoga bog‘liq '
          'avtomatik boshqaruv (ABT): Tashqi havo iliganda (kuz/bahor) tarmoq suvi haroratini '
          'avtomatik pasaytirish — binoni ortiqcha qizdirishni («deraza ochib isitish») yo‘qotib, '
          '15– 25 % issiqlik tejaydi. 2. Quvurlarni to‘liq issiqlik izolyatsiyasi qilish: Yerto‘la '
          'va cherdakdagi yalang‘och issiq quvurlarni mineral paxta yoki ko‘piklangan kauchuk '
          'bilan qoplash issiqlik yo‘qotishini 75–85 % kamaytiradi (o‘zini oqlash muddati 1 yildan '
          'kam). 3. Ikki quvurli tizimda gidravlik balanslash va termoregulyatorlar: Har bir '
          'xonada kerakli haroratni saqlash va past-ΔT muammosini bartaraf etish (10–15 % tejam). '
          '4. Qozonlarda tutun gazlari tarkibi va haroratini nazorat qilish: Ortiqcha havo '
          'koeffitsiyentini (αhavo) me’yorida ushlash va ekonomayzerni toza tutish (3–7 % gaz '
          'tejami). 5. Tashqi devor va derazalarni issiqlik himoyasi bilan mustahkamlash: 5-darsda '
          'hisoblaganimizdek, sifatli izolyatsiya va energiya tejovchi oynalar binoning umumiy '
          'issiqlik yuklamasini 35–50 % gacha pasaytiradi.',
  'formulas': []},
 {'chapter': '10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
             '(40-sahifa)',
  'pages': (40, 40),
  'text': '10.1-amaliy masala. Issiqlik hisoblagichi o‘lchovi va xatolik tahlili Sharti: Ko‘p '
          'qavatli uy ITP siga o‘rnatilgan 2-sinf issiqlik hisoblagichi 1 sutkada (24 soat) V = '
          '120 m³ suv o‘tganini qayd etdi. O‘rtacha kirish harorati θ1 = 75 °C, qaytish harorati '
          'θ2 = 55 °C (kt ≈ 1,145 kVt·soat/(m³·K)). 1) Sutkalik issiqlik energiyasini (kVt·soat va '
          'Gkal) toping; 2) Δθmin = 3 K bo‘lganda harorat juftligining ruxsat etilgan maksimal '
          'xatoligini (Et) hisoblang. Yechish: 1. Haroratlar farqi: Δθ = 75 − 55 = 20 K. 2. '
          'Sutkalik issiqlik energiyasi: Q = 120 · 1,145 · 20 = 2 748 kVt·soat. Gkal ga o‘tkazamiz '
          '(1 Gkal = 1163 kVt·soat): 2748 / 1163 ≈ 2,36 Gkal. 3. Harorat juftligi xatoligi (MID '
          'MI-004): Et = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95 % (juda yuqori aniqlik!). '
          'Taqqoslash: Agar Δθ = 20 K o‘rniga 4 K bo‘lganida edi, Et = ±(0,5 + 9/4) = ±2,75 % ga '
          'chiqib, o‘lchov aniqligi deyarli 3 barobar yomonlashardi. 10.2-amaliy masala. ABT '
          'avtomatikasi o‘rnatishning o‘zini oqlash muddati Sharti: 4 qavatli jamoat binosi bir '
          'isitish mavsumida 400 Gkal issiqlik energiyasi sarflaydi. 1 Gkal issiqlik tarifi '
          'shartli ravishda 350 000 so‘m deb olinsin. Binoning ITP siga ob-havoga bog‘liq '
          'avtomatik boshqaruv tuguni (ABT) o‘rnatish xarajati 42 mln so‘m bo‘lib, u issiqlik '
          'sarfini 20 % kamaytiradi. Oddiy o‘zini oqlash muddatini (SPB) hisoblang. Yechish: 1. '
          'Mavsumiy issiqlik tejami: ΔQ = 400 · 0,20 = 80 Gkal/yil. 2. Yillik pul tejami: 80 · 350 '
          '000 = 28 000 000 so‘m/yil (28 mln so‘m). 3. Oddiy o‘zini oqlash muddati: SPB = 42 / 28 '
          '= 1,5 yil (1,5 isitish mavsumi!). Xulosa: ABT avtomatikasi va quvur izolyatsiyasi '
          'O‘zbekiston sharoitida eng tez o‘zini oqlaydigan muhandislik yechimlaridir. 10-dars '
          'bo‘yicha esda tuting Issiqlik hisoblagichi 3 qismdan iborat: oqim datchigi, juftlangan '
          'harorat datchiklari (Pt500) va elektron kalkulyator. To‘g‘ri o‘lchov uchun 5DN/10DN '
          'to‘g‘ri quvur uchastkalari, kirish filtri va yetarli Δθ (≥ 15–20 °C) bo‘lishi shart.',
  'formulas': ['ish harorati θ1 = 75 °C',
               'qaytish harorati θ2 = 55 °C (kt ≈ 1',
               'asi: Q = 120 · 1',
               'Gkal ga o‘tkazamiz (1 Gkal = 1163 kVt·soat): 2748 / 1163 ≈ 2',
               'gi xatoligi (MID MI-004): Et = ±(0',
               'Et = ±(0']},
 {'chapter': '10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
             '(41-sahifa)',
  'pages': (41, 41),
  'text': 'ABT avtomatikasi va quvur izolyatsiyasi issiqlik energetikasida eng tez samara '
          'beradigan tejamkorlik choralaridir. O‘zini tekshirish savollari: 1. Nega oqim '
          'datchigining oldidan kamida 5DN–10DN to‘g‘ri quvur qoldiriladi? 2. Past-ΔT sindromi '
          'issiqlik hisoblagichi aniqligi va nasos elektr sarfiga qanday ta’sir qiladi? 3. '
          'Ob-havoga bog‘liq avtomatik boshqaruv (ABT) qaysi mavsumlarda eng ko‘p issiqlik '
          'tejaydi?',
  'formulas': []},
 {'chapter': 'Yakuniy ilova — 10 ta darsning formulalar jadvali (42-sahifa)',
  'pages': (42, 42),
  'text': 'YAKUNIY ILOVA • TEZKOR MUHANDISLIK MA’LUMOTNOMASI 10 ta darsning yakuniy formulalar '
          'jadvali va manbalar Maqsad: Butun kurs davomida o‘rganilgan eng muhim formulalar va '
          'O‘zbekiston standartlarini bitta qulay ma’lumotnomada jamlash. A.1. Asosiy hisoblash '
          'formulalari jamlanmasi Dars Tushuncha / Qonun Asosiy formula Asosiy SI birligi 1-dars '
          'Ideal gaz holat tenglamasi p · V = m · R · T Pa, m³, kg, K 1-dars Absolyut bosim va '
          'Kelvin pabs = pbar + port; T = t + 273,15 Pa (MPa), K 2-dars Termodinamika 1-qonuni q = '
          'Δu + l; q = Δh + ltex kJ/kg 3-dars Karno maksimal FIK ηK = 1 − T2 / T1 o‘lchamsiz (%) '
          '4-dars Nam bug‘ entalpiyasi hx = h′ + x · r kJ/kg 5-dars Furye qonuni (ko‘p qatlamli '
          'devor) q = (t1 − t2) / Σ(δi / λi) W/m² 5-dars Silindrik quvur issiqlik oqimi ql = '
          '2πλ(t1 − t2) / ln(d2/d1) W/m 6-dars Nyuton–Rixman va Stefan–Bolsman q = α·Δt; q = '
          'ε·σ0·T⁴ W/m² 6-dars Umumiy issiqlik uzatish koeffitsiyenti k = 1 / (1/α1 + Σδi/λi + 1/ '
          'α2) W/(m²·K) 7-dars IAA issiqlik balansi va yuzasi Q = G·cp·Δt = k·F·Δto‘rt W (kW), m² '
          '8-dars Qozon FIK va yoqilg‘i sarfi ηq = 100 − Σqi; B = Qf / (Qi r·ηq) %, m³/s (kg/s) '
          '9-dars Bino transmissiya issiqlik yo‘qotishi Qtr = Σ(Fi / R0i)·(tich − ttash)·n W (kW) '
          '10- dars Issiqlik hisoblagichi energiyasi Q = V · kt · (θ1 − θ2) kVt·soat, GJ',
  'formulas': ['l gaz holat tenglamasi p · V = m · R · T Pa',
               'bsolyut bosim va Kelvin pabs = pbar + port; T = t + 273',
               'simal FIK ηK = 1 − T2 / T1 o‘lchamsiz (%) 4-dars Nam bug‘ e',
               'ntalpiyasi hx = h′ + x · r kJ/kg 5-dars Furye qonuni (ko‘p q',
               'issiqlik balansi va yuzasi Q = G·cp·Δt = k·F·Δto‘rt W (kW',
               'ik hisoblagichi energiyasi Q = V · kt · (θ1 − θ2) kVt·soat']},
 {'chapter': "Yakuniy ilova — Asosiy adabiyotlar va O'zbekiston ShNQ standartlari (43-sahifa)",
  'pages': (43, 43),
  'text': 'A.2. Foydalanilgan asosiy adabiyotlar va O‘zbekiston standartlari Ushbu qo‘llanmadagi '
          'barcha nazariy qoidalar, formulalar va jadvallar faqat tasdiqlangan manbalar va '
          'amaldagi me’yoriy hujjatlar asosida tayyorlandi: 1. ShNQ 2.04.07-22 «Issiqlik '
          'tarmoqlari» — O‘zbekiston Respublikasi Qurilish vazirining 10.11.2022 yildagi 198-son '
          'buyrug‘i (Adliya vazirligi hisob №125). 2. ShNQ 2.01.18-24 «Binolar va inshootlarni '
          'isitish, shamollatish va konditsiyalash uchun energiya sarfi normalari» — Qurilish va '
          'uy-joy kommunal xo‘jaligi vazirining 14.01.2025 yildagi 01/2-4-son buyrug‘i (Adliya '
          'vazirligi №330). 3. EN 1434 (1–6-qismlar, 2022–2025) va MID 2014/32/EU (VI-ilova, '
          'MI-004) — Issiqlik energiyasi hisoblagichlari bo‘yicha xalqaro metrologiya standartlari '
          '(o‘zbekcha ilmiy-texnik tarjima). 4. O. M. Rabinovich — Texnik termodinamikadan '
          'masalalar to‘plami (4-nashr, 1969; 1–8-boblar o‘zbekcha ilmiy-texnik tarjimasi). 5. M. '
          'A. Mixeyev, I. M. Mixeyeva — Issiqlik uzatish asoslari (2-nashr, 1977; 1–10-boblar '
          'o‘zbekcha to‘liq tarjimasi). 6. Ye. A. Krasnoshchekov, A. S. Sukomel — Issiqlik '
          'uzatishdan masalalar to‘plami (4-nashr, 1980; 1–12-boblar va 1–25-jadvallar o‘zbekcha '
          'tarjimasi). 7. G. P. Pankratov — Issiqlik texnikasidan masalalar to‘plami (2-nashr, '
          '1986; 1–6-boblar o‘zbekcha tarjimasi). 8. X. A. Alimov, N. M. Kurbanova — «Qozon '
          'qurilmalari» fanidan kurs ishiga uslubiy ko‘rsatmalar (Toshkent: ToshDTU, 2022) hamda '
          'S. L. Rivkin — Suv va suv bug‘ining termodinamik xossalari. 9. Ye. G. Malyavina — '
          'Binolarning issiqlik yo‘qotishlari (AVOK-PRESS, 2007; o‘zbekcha tarjima) va '
          'isitish-izolyatsiya bo‘yicha A1–A8 amaliy qo‘llanmalar. 10. Energetika sohasi atamalari '
          'uch tilli lug‘ati (5 000 atama, RU–EN–UZ, Toshkent, 2026).',
  'formulas': []}]

SOLAR_HANDBOOK_CHUNKS: list[dict[str, object]] = [{'chapter': "So'zboshi va qo'llanmadan foydalanish tartibi (2-sahifa)",
  'pages': (2, 2),
  'text': 'So‘zboshi va qo‘llanmadan foydalanish tartibi Ushbu o‘quv qo‘llanma «Quyosh '
          'energetikasi» sohasini noldan boshlab o‘rganmoqchi bo‘lgan talabalar, boshlovchi '
          'muhandislar va quyosh fotoelektrik stansiyalari (FES) bilan ishlashni xohlovchilar '
          'uchun tayyorlandi. Kitobning asosiy tamoyili — ortiqcha murakkabliksiz, har bir '
          'muhandis bilishi zarur bo‘lgan poydevor qonuniyatlar, aniq formulalar va O‘zbekiston '
          'sharoitidagi real qoidalarni yagona tizimda taqdim etishdir. Qo‘llanma sizning '
          'arxivingizdagi tasdiqlangan manbalar — PhD Z. T. Kenjayev (ToshDTU REM / '
          '«Eltech-malaka», 2026), Delft Texnologiya Universiteti (*Solar Energy*, 2014), I. '
          'Moukhtar va boshq. (Springer, 2021), A. I. Anarbayev (2015), *PVsyst 8* qo‘llanmasi '
          'hamda O‘zbekistonning amaldagi PQ-57, O‘RQ-1014, VMQ-243, VMQ-247, ShNQ 2.04.15-23 va '
          'O‘z DSt/IEC 62446- 1:2021 hujjatlari asosida jamlandi. Mundarija 1-dars Quyosh '
          'energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati 2-dars Quyosh '
          'elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika 3-dars Quyosh '
          'panellari turlari va texnik pasportini (datasheet) o‘qish 4-dars Panel joylashuvi: '
          'qiyalik burchagi, azimut va soya hisobi 5-dars Invertorlar va FES tizimlari: On-Grid, '
          'Off-Grid, Gibrid va string hisobi 6-dars Akkumulyatorlar va BESS (energiya saqlash '
          'tizimlari) asoslari 7-dars Kabellar, elektr himoyasi va yerga ulash (PUE va IEC '
          '60364-7-712) 8-dars O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va '
          'tarmoqqa ulash 9-dars FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash '
          '(LCOE) 10-dars FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va '
          'xavfsizlik Ilova Tezkor ma’lumotnoma: asosiy formulalar, standartlar va manbalar '
          'ro‘yxati Kursning mantiqiy tuzilmasi 1–4-darslarda quyosh nuri qanday qilib panelda '
          'tokka aylanishi va panellarni to‘g‘ri joylashtirishni, 5–7-darslarda invertor, BESS '
          'akkumulyatorlari, kabellar va himoya tizimini hisoblashni, 8–10-darslarda esa '
          'O‘zbekiston qonunchiligi, loyihalash, sinov va ekspluatatsiya amaliyotini '
          'bosqichma-bosqich o‘rganasiz.',
  'formulas': []},
 {'chapter': '1-dars. Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati '
             '(3-sahifa)',
  'pages': (3, 3),
  'text': 'Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati Dars maqsadi: '
          'Quyosh energiyasining ikki asosiy yo‘nalishini (PV va issiqlik/CSP) farqlash, nurlanish '
          'turlarini (GHI, DNI, DHI, POA) tushunish hamda O‘zbekiston hududlarining quyosh '
          'generatsiya salohiyatini hisoblash. 1.1. Quyosh energetikasining asosiy yo‘nalishlari '
          'Quyosh — Yer yuzidagi eng ulkan qayta tiklanuvchi energiya manbaidir. Delft Texnologiya '
          'Universiteti (2014) va I. Moukhtar (Springer, 2021) darsliklarida ko‘rsatilganidek, '
          'quyosh nuridan foydalanish ikki yirik yo‘nalishga bo‘linadi: Fotoelektrik energetika '
          '(PV / FES — eng ommabop): Yarimo‘tkazgichli quyosh panellari yorug‘lik energiyasini '
          'harakatlanuvchi qismlarsiz, shovqinsiz va yoqilg‘isiz to‘g‘ridan-to‘g‘ri elektr '
          'energiyasiga aylantiradi. Xonadon tomida (3–15 kW) ham, yirik sanoat stansiyalarida '
          '(5–500 MW) ham keng qo‘llaniladi. Quyosh issiqlik energetikasi (Kollektorlar va CSP): '
          'Quyosh nuri suvni isitish (uy-joy quyosh kollektorlari) yoki ko‘zgular yordamida bir '
          'nuqtaga jamlab bug‘ hosil qilish va bug‘ turbinasini aylantirish (CSP — '
          'konsentratsiyalangan quyosh stansiyalari) uchun ishlatiladi. Ushbu qo‘llanmada asosiy '
          'e’tibor O‘zbekistonda eng jadal rivojlanayotgan quyosh fotoelektrik stansiyalari (FES) '
          'va ularning energiya saqlash tizimlariga (BESS) qaratiladi. 1.2. Quyosh nurlanishi va '
          'uning tarkibiy qismlari Yer atmosferasi chegarasiga yetib keladigan quyosh nurlanishi '
          'o‘rtacha 1361 W/m² (quyosh doimiysi) ni tashkil etadi. Nurlar atmosferadan o‘tayotganda '
          'bulutlar, chang va gazlar tomonidan qisman yutiladi hamda sochiladi. Natijada ochiq '
          'kunda Yer yuzasiga maksimal ~1000 W/m² quvvat yetib keladi. Aynan shu qiymat (1000 '
          'W/m², havo massasi AM 1,5, harorat 25 °C) butun dunyoda quyosh panellarini sinashning '
          'standart sharoiti (STC) qilib olingan. Muhandislik hisoblarida va PVsyst dasturida '
          'ikkita tushunchani aniq ajratish shart: nurlanish quvvati (Irradiance, W/m²) — ayni '
          'lahzadagi quvvat zichligi; insolyatsiya / nurlanish energiyasi (Irradiation, '
          'kVt·soat/m²) — ma’lum vaqt (kun yoki yil) davomida to‘plangan jami energiya. Belgi '
          'To‘liq nomi Oddiy tushuntirish va qayerda ishlatiladi? GHI Global Horizontal '
          'Irradiation Gorizontal (tekis yer) yuzaga tushadigan umumiy quyosh energiyasi (to‘g‘ri '
          '+ sochilgan). Hududning umumiy iqlim pasporti. DNI Direct Normal Irradiation Quyosh '
          'diskidan to‘g‘ri (sochilmasdan) keladigan tik nur. Trekkerli FES va CSP stansiyalari '
          'uchun asosiy ko‘rsatkich.',
  'formulas': []},
 {'chapter': '1-dars. Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati '
             '(4-sahifa)',
  'pages': (4, 4),
  'text': 'Belgi To‘liq nomi Oddiy tushuntirish va qayerda ishlatiladi? DHI Diffuse Horizontal '
          'Irradiation Osmon va bulutlardan sochilib keladigan yorug‘lik. Bulutli kunlarda panel '
          'faqat DHI hisobiga ishlaydi. POA (HPOA) Plane of Array Irradiation Qiya o‘rnatilgan '
          'panel tekisligiga tushadigan real jami nurlanish (to‘g‘ri + sochilgan + yerdan qaytgan '
          'albedo). FES hisobida aynan POA ishlatiladi! 1.3. O‘zbekistonning quyosh salohiyati '
          'O‘zbekiston yiliga 300 dan ortiq quyoshli kunga ega bo‘lib, quyosh energetikasi uchun '
          'dunyodagi eng qulay hududlardan biridir. Z. T. Kenjayev (ToshDTU REM, 2026) va Global '
          'Solar Atlas ma’lumotlariga ko‘ra, O‘zbekiston hududlarida 1 kWp o‘rnatilgan quyosh '
          'stansiyasi yiliga o‘rtacha 1 360 dan 1 666 kVt·soatgacha elektr energiyasi ishlab '
          'chiqaradi (Toshkent shahrida optimal 33° qiyalik va 180° janubiy yo‘nalishda — 1 542 '
          'kVt·soat/kWp·yil). 1.1-rasm. O‘zbekiston hududlarida 1 kWp quvvatli tarmoqqa ulangan '
          'FES ning yillik solishtirma ishlab chiqarishi. 1.4. «Pik quyosh soatlari» (PSH) '
          'tushunchasi Boshlovchilar uchun eng qulay hisob usuli — pik quyosh soatlari (PSH — Peak '
          'Sun Hours). Agar bir kun davomida panel tekisligiga jami 5,2 kVt·soat/m² quyosh '
          'energiyasi tushsa, bu panel xuddi 5,2 soat davomida 1000 W/m² (1 kW/m²) maksimal '
          'nurlanish ostida ishlagandek bo‘ladi. Ya’ni PSH (soat/kun) = HPOA (kVt·soat/m²·kun)! '
          '1.1-formula. FES ning taxminiy kunlik va yillik elektr energiyasi ishlab chiqarishi '
          '𝐸kun = 𝑃nom · PSH · PR 𝐸yil = 𝑃nom · 𝑌sol bu yerda: Pnom — o‘rnatilgan FES quvvati '
          '(kWp); PSH — kunlik pik quyosh soatlari (soat/kun); PR — tizim unumdorlik '
          'koeffitsiyenti (O‘zbekiston issiq iqlimida odatda 0,78–0,82); Ysol — hududning yillik '
          'solishtirma generatsiyasi (Toshkentda ≈ 1542 kVt·soat/kWp·yil).',
  'formulas': []},
 {'chapter': '1-dars. Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati '
             '(5-sahifa)',
  'pages': (5, 5),
  'text': '1.1-amaliy masala. Toshkentdagi 10 kWp xonadon FES ning yillik generatsiyasi Sharti: '
          'Toshkent shahridagi xonadon tomiga quvvati Pnom = 10 kWp bo‘lgan quyosh stansiyasi '
          'optimal burchakda (33°, janub) o‘rnatildi. 1) Stansiya bir yilda o‘rtacha qancha elektr '
          'energiyasi ishlab chiqaradi? 2) Yozgi kunda PSH = 6,8 soat va PR = 0,78 bo‘lsa, bir '
          'kunlik ishlab chiqarish qancha bo‘ladi? Yechish: 1. Yillik ishlab chiqarish (Toshkent '
          'Ysol = 1542 kVt·soat/kWp·yil): Eyil = 10 · 1542 = 15 420 kVt·soat/yil (oyiga o‘rtacha '
          '~1 285 kVt·soat). 2. Yozgi bir kunlik ishlab chiqarish: Ekun = 10 · 6,8 · 0,78 = 53,0 '
          'kVt·soat/kun. 1.2-amaliy masala. Oylik elektr iste’moliga qarab kerakli FES quvvatini '
          'topish Sharti: Samarqanddagi kichik korxona yiliga E = 38 000 kVt·soat elektr '
          'energiyasi iste’mol qiladi. Hududning solishtirma generatsiyasi Ysol = 1 585 '
          'kVt·soat/kWp·yil. Yillik iste’molni to‘liq qoplash uchun qancha quvvatli FES kerak? '
          'Yechish: 1. Kerakli nominal quvvat: Pnom = E / Ysol = 38 000 / 1 585 ≈ 23,97 kWp. 2. '
          'Amaliy tanlov: standart 25 kWp quvvatli tarmoqqa ulangan FES loyihalanadi. 1-dars '
          'bo‘yicha esda tuting Nurlanish quvvati (W/m²) — oniy kattalik, insolyatsiya '
          '(kVt·soat/m²) — ma’lum vaqtdagi jami energiyadir. FES hisobida gorizontal GHI emas, '
          'balki qiya panel tekisligiga tushadigan HPOA ishlatiladi. O‘zbekistonda 1 kWp FES '
          'yiliga hududga qarab 1 360–1 666 kVt·soat (Toshkentda 1 542 kVt·soat) energiya beradi. '
          'O‘zini tekshirish savollari: 1. GHI va POA nurlanishlari bir-biridan nimasi bilan farq '
          'qiladi? 2. Nega yozgi kunda 10 kWp stansiya 10 × 6,8 = 68 kVt·soat emas, balki ~53 '
          'kVt·soat beradi? 3. Buxoroda o‘rnatilgan 20 kWp FES bir yilda taxminan qancha elektr '
          'ishlab chiqaradi?',
  'formulas': ['hiqaradi? 2) Yozgi kunda PSH = 6',
               'soat va PR = 0',
               'unlik ishlab chiqarish: Ekun = 10 · 6']},
 {'chapter': '2-dars. Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika '
             '(6-sahifa)',
  'pages': (6, 6),
  'text': 'Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika Dars '
          'maqsadi: Quyosh nuri kremniy plastinkasida qanday qilib doimiy tok (DC) hosil '
          'qilishini, I–V va P–V egri chiziqlarining asosiy nuqtalarini (Voc, Isc, MPP, FF, η) '
          'hamda haroratning panel kuchlanishiga ta’sirini tushunish. 2.1. Quyosh nuri qanday '
          'qilib elektr tokiga aylanadi? Zamonaviy quyosh panellarining 95 foizdan ortig‘i kremniy '
          '(Si) yarimo‘tkazgichidan tayyorlanadi (Delft TU, 2014). Oddiy qilib tushuntirganda, '
          'bitta quyosh elementi (yacheyka) ikki yupqa qatlamning birlashmasidan — p–n o‘tishdan '
          'iborat: yuqori qatlam ortiqcha elektronlarga ega (n-tur, fosfor qo‘shilgan), pastki '
          'qatlam esa bo‘sh o‘rinlar — kovaklarga ega (p-tur, bor qo‘shilgan). Quyosh nuri '
          'zarralari (fotonlar) kremniyga urilganda elektronlarni atomdan uzib chiqaradi (ichki '
          'fotoeffekt). Ikki qatlam chegarasidagi ichki elektr maydon elektronlarni bir tomonga '
          '(yuqoriga), kovaklarni ikkinchi tomonga (pastga) ajratib yuboradi. Agar yuqori va '
          'pastki metall kontaktlarni tashqi yuklamaga (masalan, lampochka yoki invertorga) '
          'ulasak, zanjir bo‘ylab doimiy elektr toki (DC) oqa boshlaydi! Bitta kremniy elementi '
          'atigi 0,55–0,68 V kuchlanish beradi, shuning uchun 60, 72 yoki 144 ta element ketma-ket '
          'ulanib bitta quyosh panelini (40–50 V) hosil qiladi. Quyosh fotonlari n-qatlam (− '
          'elektronlar) p-qatlam (+ kovaklar) Tashqi yuklama (DC tok oqimi) e⁻ → 1 ta kremniy '
          'element ≈ 0,6 V 2.1-rasm. Kremniy quyosh elementida p–n o‘tish orqali doimiy tok (DC) '
          'hosil bo‘lish sxemasi. 2.2. I–V va P–V xarakteristika: 4 ta asosiy nuqta Quyosh '
          'panelining «pasport yuragi» — uning tok-kuchlanish (I–V) va quvvat-kuchlanish (P– V) '
          'egri chiziqlaridir. Har bir quyosh panelida to‘rtta asosiy elektr kattalik mavjud: Salt '
          'yurish kuchlanishi (Voc, V): Panelga hech narsa ulanmagan (ochiq zanjir, I = 0) '
          'holatdagi eng katta kuchlanish. Invertorning maksimal kirish kuchlanishini tekshirishda '
          'ishlatiladi! Qisqa tutashuv toki (Isc, A): Panelning plyus va minus simlari bevosita '
          'tutashtirilgandagi (V = 0) eng katta tok. Saqlagich va kabellarni tanlashda '
          'ishlatiladi. Maksimal quvvat nuqtasi (MPP — Vmp, Imp): Panel eng ko‘p quvvat (Pmax = '
          'Vmp · Imp) beradigan oltin nuqta. Zamonaviy invertorlar ichidagi MPPT kontrolleri '
          'panelni doim aynan shu nuqtada ushlab turadi. To‘ldirish koeffitsiyenti (FF) va FIK '
          '(η): FF panel sifatini ko‘rsatadi (sifatli kremniy panellarda 0,76–0,83), η esa panelga '
          'tushgan quyosh nurining necha foizi elektrga aylanganini bildiradi',
  'formulas': ['I = 0) holatdagi eng katta kuchlanish. Invertorn']},
 {'chapter': '2-dars. Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika '
             '(7-sahifa)',
  'pages': (7, 7),
  'text': '(zamonaviy panellarda 21–23,5 %). 2.1-formula. To‘ldirish koeffitsiyenti (FF), FIK (η) '
          'va harorat tuzatmasi FF = 𝑉𝑚𝑝· 𝐼𝑚𝑝 𝑉𝑜𝑐· 𝐼𝑠𝑐 𝜂= 𝑃max 𝑆· 𝐸· 100 % 𝑉𝑜𝑐(𝑇) = 𝑉𝑜𝑐[1 + ( 𝑇−25 '
          ') 𝛽𝑇 100 ] bu yerda: S — panel yuzasi (m²); E = 1000 W/m² (STC nurlanish); T — element '
          'harorati (°C); βT — kuchlanishning harorat koeffitsiyenti (manfiy qiymat, odatda −0,25 '
          'dan −0,30 %/°C gacha). 2.3. Nega yozda issiq havoda quyosh paneli quvvati pasayadi? '
          'Boshlovchilar ko‘pincha «havo qancha issiq bo‘lsa, quyosh paneli shuncha ko‘p tok '
          'beradi» deb o‘ylashadi. Aslida buning aksi! Quyosh paneliga issiqlik emas, yorug‘lik '
          'kerak. Harorat 25 °C dan har +1 °C ga oshganda panelning kuchlanishi (Voc) taxminan '
          '0,26–0,30 % ga, quvvati (Pmax) esa 0,30– 0,36 % ga pasayadi. O‘zbekistonning yozgi '
          'jaziramasida havo +42 °C bo‘lganda, tomdagi qora panel 65–70 °C gacha qiziydi va uning '
          'quvvati pasportdagidan 12–16 % kamayadi. Aksincha, qishki sovuqda (−15 °C) kuchlanish '
          'keskin ko‘tariladi — agar loyihachi buni hisobga olmasa, qishki sovuq tongda invertor '
          'yonib ketishi mumkin! 2.2-rasm. 550 Wp quyosh panelining 25 °C (STC) va 65 °C '
          '(O‘zbekiston yozi) sharoitidagi I–V va P–V egri chiziqlari. 2.1-amaliy masala (Kenjayev '
          'kursi asosida). Panel FIK va FF ni tekshirish Sharti: 550 Wp quyosh panelining pasport '
          'ko‘rsatkichlari: Voc = 49,83 V, Isc = 13,80 A, Vmp = 41,80 V, Imp = 13,16 A. Panel '
          'o‘lchamlari 2,278 m × 1,134 m. To‘ldirish koeffitsiyenti (FF) va FIK (η) ni hisoblang.',
  'formulas': ['pasport ko‘rsatkichlari: Voc = 49', 'Isc = 13', 'Vmp = 41', 'Imp = 13']},
 {'chapter': '2-dars. Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V xarakteristika '
             '(8-sahifa)',
  'pages': (8, 8),
  'text': 'Yechish: 1. Nominal quvvatni tekshiramiz: Pmax = 41,80 · 13,16 = 550,1 W. 2. To‘ldirish '
          'koeffitsiyenti: FF = 550,1 / (49,83 · 13,80) = 550,1 / 687,65 = 0,800 (80,0 %) — juda '
          'sifatli ko‘rsatkich. 3. Panel yuzasi: S = 2,278 · 1,134 = 2,583 m². 4. FIK (STC, E = '
          '1000 W/m²): η = 550,1 / (2,583 · 1000) · 100 % = 21,3 %. 2.2-amaliy masala. Qishki '
          'sovuqda (−15 °C) kuchlanish o‘sishini hisoblash Sharti: Yuqoridagi panel uchun Voc = '
          '49,83 V (25 °C da) va harorat koeffitsiyenti βT = −0,28 %/ °C. Qishda T = −15 °C '
          'sovuqda bitta panelning salt yurish kuchlanishi qanchaga ko‘tariladi? Yechish: 1. '
          'Harorat farqi: T − 25 = −15 − 25 = −40 °C. 2. 2.1-formuladan: Voc(−15 °C) = 49,83 · [1 '
          '+ (−40 · (−0,28)) / 100] = 49,83 · (1 + 0,112) = 55,41 V. Xulosa: Qishki sovuqda bitta '
          'panel kuchlanishi +5,58 V ga (11,2 % ga) oshdi! 18 ta panel ketma- ket ulangan stringda '
          'bu +100 V ortiqcha kuchlanish deganidir. 2-dars bo‘yicha esda tuting Quyosh paneli '
          'ichki fotoeffekt hisobiga doimiy tok (DC) ishlab chiqaradi; yorug‘lik kuchi tokni (I), '
          'harorat esa kuchlanishni (V) boshqaradi. Issiq havoda panel kuchlanishi va quvvati '
          'pasayadi, qishki sovuqda esa Voc ko‘tariladi. Sifatli zamonaviy panelda FF ≈ 0,78–0,82 '
          'va η ≈ 21–23 % bo‘ladi. O‘zini tekshirish savollari: 1. Voc va Vmp kuchlanishlari qaysi '
          'ish rejimlarida o‘lchanadi? 2. Nega yozda +42 °C issiqda panel quvvati bahordagi +20 °C '
          'quyoshli kundan kamroq bo‘lishi mumkin? 3. Agar panel yuzasi 2,6 m² va quvvati 585 Wp '
          'bo‘lsa, uning FIK nechaga teng?',
  'formulas': ['l quvvatni tekshiramiz: Pmax = 41',
               'o‘ldirish koeffitsiyenti: FF = 550',
               'rsatkich. 3. Panel yuzasi: S = 2',
               'E = 1000 W/m²): η = 550',
               'Yuqoridagi panel uchun Voc = 49',
               'va harorat koeffitsiyenti βT = −0']},
 {'chapter': '3-dars. Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish (9-sahifa)',
  'pages': (9, 9),
  'text': 'Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish Dars maqsadi: '
          'Zamonaviy quyosh panellari texnologiyalarini (PERC, N-type TOPCon, HJT, Bifacial, '
          'Half-Cut) farqlash, STC va NOCT sharoitlari farqini bilish hamda har qanday panel '
          'pasportini mustaqil o‘qiy olish. 3.1. Zamonaviy quyosh panellari texnologiyalari '
          'Bozorda 10 yil oldin ko‘k rangli polikristall panellar hukmron bo‘lgan bo‘lsa, bugungi '
          'kunda O‘zbekiston bozorida deyarli to‘liq yuqori samarali monokristall panellar '
          '(550–710 Wp) ishlatilmoqda. Ularni tanlashda 4 ta asosiy atamani bilish kifoya: PERC '
          '(P-type): Yaqin yillargacha eng keng tarqalgan monokristall texnologiya (FIK 20,5–21,5 '
          '%). Narxi arzonroq, lekin dastlabki yilda degradatsiyasi (LID) biroz yuqoriroq (2 %). '
          'N-type TOPCon (bugungi asosiy standart): Fosforli n-tur kremniy asosida yaratilgan '
          'zamonaviy panellar (FIK 22,0–23,2 %). Harorat koeffitsiyenti yaxshiroq (−0,29 %/°C), '
          'birinchi yilgi yo‘qotishi atigi 1 %, 30 yillik kafolatga ega va O‘zbekistonning issiq '
          'iqlimida yiliga 3–5 % ko‘proq energiya beradi. HJT (Getero-o‘tish): Eng past harorat '
          'yo‘qotishi (−0,24 %/°C) va eng yuqori FIK (23–24 %), lekin narxi qimmatroq. Half-Cut '
          '(yarim kesilgan) va Bifacial (ikki tomonlama): Half-Cut texnologiyasida har bir '
          'yacheyka ikkiga bo‘linadi — bu ichki qarshilik va qizishni 4 barobar kamaytiradi, soya '
          'tushganda esa panelning faqat yarmi o‘chadi. Bifacial (ikki oynali) panellar esa orqa '
          'tomoni bilan ham yerdan qaytgan nur (albedo) hisobiga +5 dan +15 % gacha qo‘shimcha '
          'elektr ishlab chiqaradi! Texnologiya FIK (η) Harorat (γP) Degradatsiya O‘zbekiston '
          'sharoitida tavsiya Polikristall (eski) 16–18 % −0,40 %/°C 0,7 %/yil Yangi loyihalarda '
          'qo‘llanilmaydi Mono PERC (P-type) 20,5–21,5 % −0,35 %/°C 0,55 %/yil Byudjet loyihalar '
          'uchun maqbul N-type TOPCon 22,0–23,2 % −0,29 %/°C 0,40 %/yil Eng optimal tanlov (narx / '
          'sifat) Bifacial TOPCon 22,5–23,5 % −0,29 %/°C 0,40 %/yil Ochiq yer, tekis oq tom va '
          'naveslar uchun eng yaxshi',
  'formulas': []},
 {'chapter': '3-dars. Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish (10-sahifa)',
  'pages': (10, 10),
  'text': '3.2. STC va NOCT (NMOT) — pasportdagi ikki ustun nimani anglatadi? Har bir quyosh '
          'panelining texnik pasportida (datasheet) elektr parametrlari ikkita ustunda beriladi: '
          'STC va NOCT (yoki NMOT). STC (Standard Test Conditions): Laboratoriya sharoiti — '
          'nurlanish 1000 W/m², element harorati 25 °C, AM 1,5. Panelning «550 Wp» yoki «600 Wp» '
          'nomi aynan STC bo‘yicha beriladi. NOCT / NMOT (Nominal Operating Cell Temperature): '
          'Real tabiat sharoitiga yaqin ko‘rsatkich — nurlanish 800 W/m², havo harorati 20 °C, '
          'shamol 1 m/s. Bu sharoitda 600 Wp panel real ravishda taxminan 450–455 W beradi. '
          'Shuning uchun hech qachon STC quvvatini real doimiy quvvat deb adashtirmang! 3.3. Panel '
          'pasportidagi muhim mexanik va himoya parametrlari Elektr parametrlaridan tashqari, '
          'pasportning pastki qismidagi 4 ta parametrni tekshirish xavfsizlik uchun juda muhim '
          '(O‘z DSt/IEC 61215 va 61730): 1. Maksimal tizim kuchlanishi (Vsys): Zamonaviy '
          'panellarda 1500 V DC (eski modellarda 1000 V). String kuchlanishi qishda ham bundan '
          'oshmasligi shart. 2. Maksimal ketma-ket saqlagich nominali (Imax_fuse): Odatda 25 A '
          'yoki 30 A — parallel stringlar soni 3 tadan oshganda har bir stringga shu qiymatdan '
          'oshmaydigan gPV saqlagich qo‘yiladi. 3. Baypas diodlar soni: Standart panellarda 3 ta '
          '(ulash qutisida — junction box). Soya tushgan qismni chetlab o‘tib, panel qizib '
          'kuyishini (hot-spot) oldini oladi. 4. Mexanik yuklama va himoya darajasi: Old yuza '
          '(qor) 5400 Pa, orqa yuza (shamol) 2400 Pa; ulash qutisi IP68 (chang va suvdan to‘liq '
          'himoya). Bifacial panelni qachon olish foydasiz? Agar panel qora shifer yoki profnastil '
          'tomga bor-yo‘g‘i 5–10 sm balandlikda yopishtirib o‘rnatilsa, uning orqa tomoniga '
          'yorug‘lik tushmaydi va bifacial qo‘shimcha effekti 0–1 % ga tushib qoladi. Ikki '
          'tomonlama panel faqat yerdan kamida 0,8–1,2 m balandda (ochiq maydon, naves, oq '
          'membrana tom) o‘rnatilganda o‘zini to‘liq oqlaydi. 3.1-amaliy masala. 25 yillik '
          'degradatsiya hisobi (PERC vs N-type TOPCon) Sharti: Ikkita 600 Wp panelni '
          'solishtiramiz: A — P-type PERC (1-yil −2 %, keyingi yillar −0,55 %/yil); B — N-type '
          'TOPCon (1-yil −1 %, keyingi yillar −0,40 %/yil). 25-yil oxirida har bir panelning '
          'qoldiq quvvati necha foiz va necha vatt bo‘ladi? Yechish:',
  'formulas': []},
 {'chapter': '3-dars. Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish (11-sahifa)',
  'pages': (11, 11),
  'text': '1. PERC (A): Jami pasayish = 2 % + 24 · 0,55 % = 2 + 13,2 = 15,2 % → Qoldiq: 84,8 % '
          '(600 · 0,848 = 508,8 W). 2. TOPCon (B): Jami pasayish = 1 % + 24 · 0,40 % = 1 + 9,6 = '
          '10,6 % → Qoldiq: 89,4 % (600 · 0,894 = 536,4 W). Xulosa: 25-yilga kelib N-type TOPCon '
          'paneli PERC dan qariyb 28 W (5,4 %) ko‘proq quvvat saqlab qoladi. 3.2-amaliy masala. '
          'Tom maydoniga nechta panel sig‘ishini hisoblash Sharti: Tekis qiya tomning foydali '
          'o‘lchami 12 m × 6 m (72 m²). Tanlangan 585 Wp panel o‘lchami 2,278 m × 1,134 m. '
          'Panellar orasida 2 sm montaj oralig‘i va chetlardan 0,5 m xavfsizlik zonasi '
          'qoldiriladi. Tomga nechta panel sig‘adi va jami quvvat qancha bo‘ladi? Yechish: 1. '
          'Foydali uzunlik: 12 − 2·0,5 = 11,0 m; foydali eni: 6 − 2·0,5 = 5,0 m. 2. Panellarni '
          'vertikal (portret) joylashtirsak: eni bo‘ylab 5,0 / (2,278 + 0,02) = 2 qator; uzunlik '
          'bo‘ylab 11,0 / (1,134 + 0,02) = 9 ta panel. 3. Jami panellar soni: 2 · 9 = 18 ta panel. '
          '4. Jami o‘rnatilgan quvvat: 18 · 585 W = 10 530 W = 10,53 kWp. 3-dars bo‘yicha esda '
          'tuting O‘zbekistonning issiq iqlimi uchun bugungi kunda eng maqbul texnologiya — N-type '
          'TOPCon Half-Cut panellaridir. STC (1000 W/m², 25 °C) — solishtirish uchun laboratoriya '
          'quvvati; NOCT (800 W/m², 20 °C) — real ishlashga yaqin quvvat. Har doim pasportdan Vsys '
          '(1500 V), Imax_fuse, baypas diodlar (3 ta) va IP68 himoya darajasini tekshiring. O‘zini '
          'tekshirish savollari: 1. Half-Cut (yarim kesilgan) panelning oddiy panelga nisbatan '
          'asosiy afzalligi nimada? 2. Nega 600 Wp panel NOCT ustunida 450 W atrofida '
          'ko‘rsatiladi? 3. Baypas diodlar buzilsa, panelda qanday xavfli hodisa yuz berishi '
          'mumkin?',
  'formulas': ['PERC (A): Jami pasayish = 2 % + 24 · 0',
               'TOPCon (B): Jami pasayish = 1 % + 24 · 0',
               'W = 10 530 W = 10']},
 {'chapter': '4-dars. Panel joylashuvi: qiyalik burchagi, azimut va soya hisobi (12-sahifa)',
  'pages': (12, 12),
  'text': 'Panel joylashuvi: qiyalik burchagi, azimut va soya hisobi Dars maqsadi: O‘zbekiston '
          'hududlari uchun optimal qiyalik burchagi va janubiy azimutni hisoblash, qatorlararo '
          'soya tushmaslik masofasini (21-dekabr qoidasi) aniqlash hamda soyaning stringga '
          'ta’sirini tushunish. 4.1. Azimut va optimal qiyalik burchagi (βopt) Quyosh paneli yil '
          'davomida eng ko‘p energiya yig‘ishi uchun u quyosh nurlariga imkon qadar tik qaragan '
          'bo‘lishi kerak. Buni ikkita burchak belgilaydi: Azimut (yo‘nalish): O‘zbekiston '
          'Shimoliy yarimsharda joylashgani uchun panellar qat’iy janubga (180°) qaratib '
          'o‘rnatiladi. Agar tom konstruksiyasi tufayli janubdan ±20°–30° chetga chiqilsa, yillik '
          'yo‘qotish bor-yo‘g‘i 2–4 % ni tashkil etadi; lekin shimolga (0°) o‘rnatish 35–45 % '
          'yo‘qotishga olib keladi. Qiyalik burchagi (β): Panelning gorizontal yuzaga nisbatan '
          'egilish burchagi. Z. T. Kenjayev kursida O‘zbekiston kengliklari (φ = 37°–44°) uchun '
          'yillik maksimal generatsiya beradigan empirik formula keltirilgan: 4.1-formula. Yillik '
          'optimal qiyalik burchagi va qatorlararo soya masofasi 𝛽opt = 0,568 · 𝜑+ 14,5° 𝑑= ℎ '
          'tan𝛼+ 𝐿· cos𝛽 bu yerda: φ — joyning geografik kengligi (Toshkent uchun 41,3°); h = L · '
          'sin β — qatorning vertikal balandligi (m); L — panel (yoki stol) uzunligi (m); α — '
          '21-dekabr soat 09:00 yoki 15:00 dagi quyosh balandlik burchagi (°); d — bir qator '
          'boshidan keyingi qator boshigacha masofa (qadam, m). Amaliyotda qiyalik burchagi '
          'stansiyaning maqsadiga qarab ham tanlanadi: (1) Yillik maksimal energiya (tarmoqqa '
          'ulangan On-Grid FES) uchun β ≈ 30°–35° (Toshkentda 33°); (2) Faqat yozgi yuklama '
          '(konditsioner, sug‘orish nasoslari) uchun β ≈ 15°–20°; (3) Avtonom qishki tizimlar '
          '(Off- Grid) uchun β ≈ φ + 15° ≈ 55°–60° (qor ham tez sirpanib tushadi). 4.2. '
          'Qatorlararo masofa va 21-dekabr qoidasi Yerga yoki tekis tomga bir necha qator panellar '
          'o‘rnatilganda, oldingi qator orqadagi qatorga soya solmasligi kerak. Eng uzun soya '
          'yilning eng qisqa kuni — 21-dekabrda tushadi. Muhandislik standartlariga ko‘ra, '
          '21-dekabr soat 09:00 dan 15:00 gacha (quyoshning asosiy ish soatlarida) qatorlar '
          'bir-biriga umuman soya solmasligi kerak.',
  'formulas': ['torlararo soya masofasi 𝛽opt = 0',
               'h = L · sin β — qatorning vertikal balandligi (m']},
 {'chapter': '4-dars. Panel joylashuvi: qiyalik burchagi, azimut va soya hisobi (13-sahifa)',
  'pages': (13, 13),
  'text': '21-dekabr quyosh nuri (burchak α) L β h = L·sinβ 2-qator Qator qadami d = L·cosβ + '
          'h/tanα Soya uzunligi = h / tanα 4.1-rasm. Qiya o‘rnatilgan quyosh panellari qatorlari '
          'orasidagi soyasiz masofa (d) sxemasi. 4.3. Soyaning halokatli ta’siri va oldini olish '
          'Ko‘pchilik «10 ta paneldan bittasining 10 foiziga soya tushsa, quvvat ham 10 foiz '
          'kamayadi» deb o‘ylaydi. Bu katta xato! Panellar ketma-ket (string) ulangani uchun bitta '
          'soyaga tushgan element butun zanjir tokini bo‘g‘ib qo‘yadi — xuddi bog‘ shlangini bir '
          'joydan bosib qo‘ygandek! Natijada bitta daraxt yoki mo‘ri soyasi butun string quvvatini '
          '30–60 % ga tushirib yuborishi va soyali yacheykani qizdirib (hot-spot) shikastlashi '
          'mumkin. O‘zbekiston shahri Kenglik φ (°) Optimal βopt (°) Amaliy montaj tavsiyasi '
          'Termiz (Surxondaryo) 37,2° 35,6° (amaliy 30– 33°) Yozgi yuklama ko‘p bo‘lsa 25– 30° '
          'Buxoro / Samarqand 39,7° 37,0° (amaliy 30– 35°) Janub (180°), changga qarshi ≥ 20° '
          'Toshkent / Farg‘ona 41,3° 38,0° (amaliy 33– 35°) Global Solar Atlas bo‘yicha 33° '
          'optimal Nukus (Qoraqalpog‘iston) 42,5° 38,6° (amaliy 35– 38°) Kuchli shamol yuklamasini '
          'hisobga olish shart 4.1-amaliy masala. Tekis tomda 2 qator panel orasidagi masofani '
          'hisoblash Sharti: Toshkentdagi tekis tomga uzunligi L = 2,28 m bo‘lgan panellar β = 30° '
          'burchakda o‘rnatilmoqda. 21-dekabr soat 10:00 (va 14:00) da quyosh balandligi α = 20° '
          '(tan 20° = 0,364; sin 30° = 0,50; cos 30° = 0,866). Qatorlararo minimal qadam d va sof '
          'bo‘sh oraliqni toping. Yechish: 1. Panelning vertikal balandligi: h = 2,28 · sin 30° = '
          '2,28 · 0,50 = 1,14 m. 2. Panelning gorizontal proyeksiyasi: L · cos 30° = 2,28 · 0,866 '
          '= 1,97 m. 3. Soya uzunligi (sof bo‘sh oraliq): h / tan 20° = 1,14 / 0,364 = 3,13 m. 4. '
          'Qatorlararo umumiy qadam: d = 1,97 + 3,13 = 5,10 m. Amaliy maslahat: Agar tom kichik '
          'bo‘lsa, qiyalikni 30° dan 15° ga tushirish orqali (yoki Sharq– G‘arb «chodir» '
          'sxemasida) maydonga 40–50 % ko‘proq quvvat sig‘dirish mumkin!',
  'formulas': ['tdagi tekis tomga uzunligi L = 2',
               'da quyosh balandligi α = 20° (tan 20° = 0',
               'sin 30° = 0',
               'cos 30° = 0',
               'lning vertikal balandligi: h = 2',
               'sin 30° = 2']},
 {'chapter': '4-dars. Panel joylashuvi: qiyalik burchagi, azimut va soya hisobi (14-sahifa)',
  'pages': (14, 14),
  'text': '4.2-amaliy masala. Toshkent uchun formula bo‘yicha βopt ni hisoblash Sharti: Toshkent '
          'shahrining kengligi φ = 41,3°. 4.1-formula yordamida nazariy optimal burchakni toping '
          'va nima uchun amalda ko‘pincha 30°–33° olinishini tushuntiring. Yechish: 1. βopt = '
          '0,568 · 41,3 + 14,5 = 23,46 + 14,5 = 37,96° ≈ 38°. 2. Amaliy izoh: O‘zbekistonda yoz '
          'oylarida quyosh juda baland va bulutsiz bo‘lgani hamda shamol yuklamasi + qatorlararo '
          'soya masofasini tejash zarurati tufayli amalda 30°–33° tanlanadi (yillik energiya farqi '
          '1 % dan kam, lekin yer/tom maydoni 15 % tejaladi). 4-dars bo‘yicha esda tuting '
          'O‘zbekistonda panellar qat’iy janubga (180°) va odatda 30°–35° (tekis tomda 15°–20°) '
          'qiyalikda o‘rnatiladi. Qatorlararo masofa 21-dekabr quyosh balandligi bo‘yicha d = '
          'L·cosβ + h/tanα formulasidan topiladi. Kichik soya ham ketma-ket ulangan butun string '
          'quvvatini keskin tushiradi — loyihalashda daraxt, mo‘ri va parapet soyasini albatta '
          'tekshiring. O‘zini tekshirish savollari: 1. Nega qatorlararo masofa hisobida aynan '
          '21-dekabr kuni tanlanadi? 2. Qiyalik burchagini 35° dan 15° ga kamaytirsak, qatorlararo '
          'soya uzunligi qanday o‘zgaradi? 3. Nega panellarni 10° dan ham yassi (tekis) o‘rnatish '
          'O‘zbekiston changli iqlimida tavsiya etilmaydi?',
  'formulas': ['shkent shahrining kengligi φ = 41', 'shuntiring. Yechish: 1. βopt = 0']},
 {'chapter': '5-dars. Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string hisobi '
             '(15-sahifa)',
  'pages': (15, 15),
  'text': 'Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string hisobi Dars maqsadi: '
          'Invertorning vazifasini (DC→AC va MPPT), FES ning uchta tizim turini farqlash hamda har '
          'qanday invertor uchun stringdagi maksimal va minimal panellar sonini xatosiz hisoblash. '
          '5.1. Invertor — quyosh stansiyasining «miyasi» Quyosh panellari doimiy tok (DC) ishlab '
          'chiqaradi, uyimizdagi jihozlar va O‘zbekiston elektr tarmog‘i esa o‘zgaruvchan tokda '
          '(AC, 220/380 V, 50 Hz) ishlaydi. Invertor — bu panellardan kelgan DC tokni toza '
          'sinusoidali AC tokka aylantirib beruvchi bosh elektron qurilmadir. Zamonaviy '
          'invertorlarning FIK 97–98,8 % ga yetadi va ular quyidagi 4 ta vazifani bir vaqtda '
          'bajaradi: 1. DC → AC o‘zgartirish va tarmoq bilan sinxronlash (kuchlanish, chastota 50 '
          'Hz va faza bo‘yicha). 2. MPPT (Maximum Power Point Tracking): Har soniyada panellarning '
          'maksimal quvvat nuqtasini qidirib topish (ko‘p invertorlarda 2 dan 12 tagacha mustaqil '
          'MPPT kirishi bo‘ladi). 3. Xavfsizlik va himoya: Tarmoqda elektr o‘chganda avariya '
          'oldini olish uchun anti-islanding (tarmoqqa tok bermaslik), izolyatsiya nazorati va '
          'ortiqcha kuchlanishdan himoya. 4. Monitoring: Wi-Fi / 4G orqali telefonda (FusionSolar, '
          'Solarman, iSolarCloud) kunlik generatsiyani kuzatish. 5.2. FES tizimlarining uchta '
          'asosiy turi Tizim turi Asosiy tarkibi Elektr o‘chganda nima bo‘ladi? Qayerda '
          'qo‘llaniladi? On-Grid (Tarmoqqa ulangan) Panellar + Tarmoq invertori + Ikki tomonlama '
          'hisoblagich Xavfsizlik uchun o‘chadi (akkumulyator yo‘q) Eng arzon va tez o‘zini '
          'oqlaydigan — shahar uylari, zavodlar, «Quyoshli xonadon» Off-Grid (Avtonom) Panellar + '
          'Avtonom invertor + Akkumulyatorlar Tarmoqqa umuman ulanmaydi, doim akkumulyatordan '
          'ishlaydi Elektr liniyasi yetib bormagan cho‘l, ferma, dala hovli, baza Gibrid (Hybrid) '
          'Panellar + Gibrid invertor + LiFePO4 BESS + Tarmoq 10–20 millisekundda avtomatik '
          'akkumulyatorga o‘tadi (UPS kabi) Elektr tez-tez o‘chadigan hududlar, klinika, ofis va '
          'zamonaviy uylar',
  'formulas': []},
 {'chapter': '5-dars. Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string hisobi '
             '(16-sahifa)',
  'pages': (16, 16),
  'text': 'PV Stringlar DC (400–850 V) Gibrid Invertor MPPT + DC/AC + BMS ↔ BESS (48 V / HV) Bino '
          'yuklamasi (AC) Ikki tomonlama hisoblagich ↔ HET tarmog‘i 5.1-rasm. Gibrid quyosh '
          'fotoelektrik stansiyasining umumiy blok-sxemasi. 5.3. Stringdagi panellar soni va DC/AC '
          'nisbati Panellarni ketma-ket ulaganda kuchlanish qo‘shiladi, tok esa o‘zgarmaydi — bu '
          'zanjir string deyiladi. Kenjayev (12-mavzu) va PVsyst qoidalariga ko‘ra, string '
          'loyihalashda 3 ta oltin qoidaga qat’iy amal qilinadi: 1. Maksimal panellar soni (Nmax): '
          'Eng sovuq qishki tongda (−15 °C) stringning umumiy salt yurish kuchlanishi invertorning '
          'ruxsat etilgan maksimal DC kuchlanishidan (Vmax_inv, masalan 1000 V yoki 1100 V) '
          'oshmasligi shart! 2. DC/AC nisbati (Overloading): Panellar jami DC quvvati invertor AC '
          'quvvatidan odatda 115–130 % (maksimal 150 %) katta olinadi, chunki panellar O‘zbekiston '
          'issig‘ida kamdan-kam hollarda 100 % STC quvvatiga chiqadi. 3. MPPT muvozanati: Bitta '
          'MPPT kirishiga parallel ulanadigan stringlarda panellar soni bir xil va bir xil '
          'qiyalikda bo‘lishi shart (farq 5 % dan oshmasligi kerak). 5.1-formula. Stringdagi '
          'maksimal va minimal panellar soni 𝑁max = ⌊ 𝑉max_inv 𝑉𝑜𝑐( 𝑇min ) ⌋ 𝑁min = ⌈𝑉MPPT_min '
          '𝑉𝑚𝑝( 𝑇max ) ⌉ bu yerda: Vmax_inv — invertorning maksimal DC kirish kuchlanishi (V); '
          'Voc(Tmin) — qishki sovuqdagi bitta panel kuchlanishi (V); VMPPT_min — invertor MPPT '
          'quyi chegarasi (V); Vmp(Tmax) — yozgi issiqdagi (+65 °C) ishchi kuchlanish (V). '
          '5.1-amaliy masala. 50 kW invertor uchun stringdagi maksimal panellar soni Sharti: 50 kW '
          'uch fazali invertorning Vmax_inv = 1100 V, MPPT diapazoni 200–1000 V. 2-darsdagi 550 Wp '
          'panel ishlatilmoqda: qishda (−15 °C) Voc = 55,41 V; yozda (+65 °C) Vmp = 37,1 V. Bitta '
          'stringga nechta panel ulash mumkin? Yechish: 1. Maksimal soni (pastga yaxlitlanadi): '
          'Nmax = ⌊1100 / 55,41⌋ = ⌊19,85⌋ = 19 ta panel. 2. Minimal soni (yuqoriga yaxlitlanadi): '
          'Nmin = ⌈200 / 37,1⌉ = ⌈5,39⌉ = 6 ta panel. 3. Optimal ish nuqtasi (invertorning nominal '
          '600–650 V kuchlanishi atrofida): 650 / 41,8 ≈ 15–16 ta panel har bir stringda!',
  'formulas': ['fazali invertorning Vmax_inv = 1100 V',
               'ilmoqda: qishda (−15 °C) Voc = 55',
               'V; yozda (+65 °C) Vmp = 37',
               'pastga yaxlitlanadi): Nmax = ⌊1100 / 55',
               'yuqoriga yaxlitlanadi): Nmin = ⌈200 / 37']},
 {'chapter': '5-dars. Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string hisobi '
             '(17-sahifa)',
  'pages': (17, 17),
  'text': '5.2-amaliy masala. 20 kW invertor uchun DC/AC nisbatini tekshirish Sharti: 20 kW uch '
          'fazali invertorga 42 ta 585 Wp panel (2 ta MPPT × 21 ta? Yo‘q — 14 tadan 3 ta string!) '
          'ulandi. DC/AC nisbatini toping. Yechish: 1. Jami DC quvvat: 42 · 585 W = 24 570 W = '
          '24,57 kWp. 2. DC/AC nisbati: 24,57 / 20,0 = 1,23 (123 %) — me’yoriy 120–130 % ichida, '
          'juda optimal! 5-dars bo‘yicha esda tuting On-Grid — eng tejamkor, Off-Grid — tarmoqsiz '
          'joylar uchun, Gibrid — elektr uzilishlaridan himoyalangan universal tizim. Stringdagi '
          'Nmax doim qishki sovuq (Tmin) bo‘yicha, Nmin esa yozgi issiq (Tmax) bo‘yicha '
          'hisoblanadi. O‘zbekistonda maqbul DC/AC nisbati 120–130 % ni tashkil etadi; bitta MPPT '
          'dagi parallel stringlar bir xil bo‘lishi shart. O‘zini tekshirish savollari: 1. Nega '
          'On-Grid invertor tarmoqda elektr o‘chganda avtomatik to‘xtaydi? 2. Agar string '
          'kuchlanishi qishda invertorning Vmax_inv chegarasidan oshsa nima sodir bo‘ladi? 3. '
          'Bitta MPPT kirishiga 10 ta panelli va 14 ta panelli ikki stringni parallel ulash '
          'mumkinmi?',
  'formulas': ['Jami DC quvvat: 42 · 585 W = 24 570 W = 24']},
 {'chapter': '6-dars. Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari (18-sahifa)',
  'pages': (18, 18),
  'text': 'Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari Dars maqsadi: GEL/AGM va '
          'LiFePO4 akkumulyatorlari farqini, DOD, C-rate, BMS va 4S arxitekturasini tushunish '
          'hamda xonadon yoki sanoat obyekti uchun zarur akkumulyator sig‘imini hisoblash. 6.1. '
          'Nega akkumulyator (BESS) kerak? Quyosh faqat kunduzi (soat 08:00–17:00) elektr beradi, '
          'uylarda va korxonalarda esa asosiy iste’mol ko‘pincha kechqurun (soat 18:00–23:00) yuz '
          'beradi. BESS (Battery Energy Storage System) kunduzi ishlab chiqarilgan ortiqcha '
          'elektrni kimyoviy energiya shaklida saqlab, kechasi yoki elektr o‘chgan paytda qayta '
          'beradi. Bundan tashqari, O‘zbekistonda O‘RQ-1014 qonuniga ko‘ra, quyosh stansiyasining '
          'kamida 25 % quvvatiga teng BESS o‘rnatgan korxonalarga 10 yilgacha mol-mulk va yer '
          'solig‘idan imtiyoz beriladi! 6.2. GEL/AGM va LiFePO4 (LFP) taqqoslovi Z. T. Kenjayev '
          '(11-mavzu: Akkumulyatorlar, BESS, 2026) va A. I. Anarbayev (2015) qo‘llanmalaridan '
          'ko‘rinadiki, bugungi kunda eski qo‘rg‘oshin-kislotali (AGM/GEL) batareyalardan '
          'zamonaviy litiy-temir-fosfat (LiFePO4 / LFP) batareyalariga to‘liq o‘tilmoqda: '
          '6.1-rasm. AGM, GEL va LiFePO4 akkumulyatorlarining xizmat sikllari va ruxsat etilgan '
          'razryad chuqurligi (DOD). Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy '
          'BESS) Xizmat sikllari soni 500 – 1 200 sikl (2–4 yil) 5 000 – 6 500+ sikl (10–15 yil)',
  'formulas': []},
 {'chapter': '6-dars. Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari (19-sahifa)',
  'pages': (19, 19),
  'text': 'Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) Razryad chuqurligi '
          '(DOD) 50–60 % (chuqur tushsa tez buziladi) 80–90 % (foydali sig‘imi ancha katta) '
          'Zaryad-razryad FIK (η) 80–85 % 95 % Zaryad tezligi (C- rate) Sekin (0,1C–0,2C; 6–10 '
          'soat) Tez (0,5C–1C; 1–2 soatda to‘ladi) Boshqaruv va xavfsizlik BMS yo‘q, balanslash '
          'qiyin Ichki BMS (CAN/RS485), yong‘inga eng chidamli litiy turi 6.3. Asosiy atamalar: '
          'DOD, C-rate, LV vs HV va 4S arxitektura DOD (Depth of Discharge): Akkumulyator '
          'zaryadining necha foizini xavfsiz ishlatish mumkinligi (LiFePO4 uchun 80–90 %). C-rate '
          '(zaryad/razryad tezligi): 100 Ah batareya uchun 0,5C = 50 A (2 soatda '
          'to‘ladi/bo‘shaydi), 1C = 100 A (1 soatda). Past kuchlanishli (LV — 48 V / 51,2 V) va '
          'Yuqori kuchlanishli (HV — 160–800 V): Uy-joy gibrid tizimlarida (5–15 kW) odatda '
          'xavfsiz 48 V (51,2 V) LiFePO4 modullari ishlatiladi. Sanoat va konteynerli BESS (100 '
          'kWh – 10 MWh) tizimlarida esa kabel kesimini va issiqlik yo‘qotishini kamaytirish uchun '
          'HV (yuqori kuchlanishli) stoykalar va 4S arxitektura (BMU/BCU → PCS → EMSU → EMS/Cloud) '
          'qo‘llaniladi. 6.4. Akkumulyator sig‘imi va himoya avtomatini hisoblash 6.1-formula. '
          'Kerakli akkumulyator sig‘imi (Ah va kVt·soat) va LV avtomat toki 𝐶kerakli = 𝐸tungi 𝑈· '
          'DOD · 𝜂 𝐼avt = 1,25 · 𝑃max 𝑈 bu yerda: Etungi — akkumulyatordan talab qilinadigan '
          'energiya (W·soat); U — tizim kuchlanishi (masalan, 48 V yoki 51,2 V); DOD — razryad '
          'chuqurligi (0,80–0,90); η — invertor va batareya umumiy FIK (0,90–0,95); Iavt — DC '
          'himoya avtomati nominal toki (A). LiFePO4 sozlashda muhim amaliy qoida (Kenjayev, '
          '11-mavzu) Deye, Auxsol va boshqa gibrid invertorlarni LiFePO4 batareyaga ulaganda '
          'albatta BMS aloqa kabelini (CAN/RS485) ulang va eski qo‘rg‘oshin batareyalariga xos '
          'bo‘lgan Float Charge / Equalization rejimlarini o‘chirib qo‘ying — aks holda litiy '
          'yacheykalarining xizmat muddati qisqaradi. 6.1-amaliy masala. Xonadon uchun LiFePO4 '
          'BESS sig‘imini hisoblash',
  'formulas': ['C = 50 A (2 soatda to‘ladi/bo‘shaydi',
               'C = 100 A (1 soatda). Past kuchlanishli (LV — 48',
               'va LV avtomat toki 𝐶kerakli = 𝐸tungi 𝑈· DOD · 𝜂 𝐼avt = 1']},
 {'chapter': '6-dars. Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari (20-sahifa)',
  'pages': (20, 20),
  'text': 'Sharti: Xonadon tungi vaqtda (18:00–07:00) Etungi = 12 kVt·soat (12 000 W·soat) elektr '
          'energiyasi sarflaydi. Tizim kuchlanishi U = 51,2 V (LiFePO4, DOD = 0,85, umumiy η = '
          '0,92). Kerakli batareya sig‘imini (Ah va kVt·soat) hamda standart 5,12 kVt·soat (100 '
          'Ah) modullar sonini toping. Yechish: 1. Amper-soat sig‘imi (6.1-formula): C = 12 000 / '
          '(51,2 · 0,85 · 0,92) = 12 000 / 40,04 ≈ 300 Ah. 2. Nominal energiya sig‘imi: 300 Ah · '
          '51,2 V = 15 360 W·soat = 15,36 kVt·soat. 3. Standart 5,12 kVt·soat (100 Ah) modullar '
          'soni: 300 / 100 = 3 ta modul (parallel ulanadi). 6.2-amaliy masala. 48 V tizimda DC '
          'avtomat va kabel tokini aniqlash Sharti: 5 kW quvvatli gibrid invertor 48 V '
          'akkumulyator bankiga ulangan. Maksimal razryad tokini va DC avtomat nominalini '
          'hisoblang. Yechish: 1. Maksimal ishchi tok: Imax = 5 000 W / 48 V = 104,2 A. 2. Himoya '
          'avtomati (1,25 zaxira koeffitsiyenti bilan): Iavt = 1,25 · 104,2 = 130,2 A → standart '
          '125 A yoki 160 A DC MCCB tanlanadi (kabel kesimi kamida 35 mm² mis!). 6-dars bo‘yicha '
          'esda tuting LiFePO4 batareyasi 6000+ sikl, 80–90 % DOD, 95 % FIK va BMS himoyasi bilan '
          'GEL/AGM dan har tomonlama ustun. Akkumulyator sig‘imi C = E / (U · DOD · η) '
          'formulasidan, DC avtomat esa 1,25 · Imax qoidasidan topiladi. 48 V tizimlarda tok juda '
          'katta (100–200 A) bo‘lgani uchun qalin mis kabellar va sifatli DC MCCB avtomat shart. '
          'O‘zini tekshirish savollari: 1. 10 kVt·soat nominal LiFePO4 (DOD 85 %) va 10 kVt·soat '
          'GEL (DOD 50 %) batareyalardan qancha real energiya olish mumkin? 2. Nega yirik (MW '
          'darajadagi) BESS tizimlari 48 V emas, balki 800–1500 V (HV) kuchlanishda quriladi? 3. '
          'BMS (Battery Management System) batareyani qaysi xavflardan himoya qiladi?',
  'formulas': ['rflaydi. Tizim kuchlanishi U = 51',
               'DOD = 0',
               'umumiy η = 0',
               'oat sig‘imi (6.1-formula): C = 12 000 / (51',
               'V = 15 360 W·soat = 15',
               'Maksimal ishchi tok: Imax = 5 000 W / 48 V = 104']},
 {'chapter': '7-dars. Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712) '
             '(21-sahifa)',
  'pages': (21, 21),
  'text': 'Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712) Dars maqsadi: Quyosh '
          'kabellarini (DC va AC) kuchlanish tushishi bo‘yicha hisoblash, gPV saqlagich, DC/AC '
          'avtomat va SPD chaqmoqdan himoyani to‘g‘ri tanlash hamda PUE talabi bo‘yicha yerga '
          'ulash (R ≤ 4 Ω) qoidasini bilish. 7.1. Quyosh kabeli (PV1-F / H1Z2Z2-K) va kuchlanish '
          'tushishi Quyosh panellaridan invertorgacha tortiladigan doimiy tok (DC) liniyasida '
          'oddiy maishiy sim ishlatish qat’iyan man etiladi! Faqat maxsus IEC 62930 / EN 50618 '
          'standartidagi ikki qavatli izolyatsiyali, ultrabinafsha nurlarga (UV), −40 °C dan +90 '
          '°C haroratga va 1500 V DC ga chidamli qalaylangan mis quyosh kabeli (4 mm² yoki 6 mm²) '
          'ishlatiladi. Kabel kesimini tanlashda ikkita shart tekshiriladi: (1) ruxsat etilgan '
          'qizish toki va (2) kuchlanish tushishi (ΔU). O‘zbekiston PUE va IEC 60364-7-712 '
          'talablariga ko‘ra, kuchlanish yo‘qotishi DC qismda ≤ 2 % (eng yaxshisi ≤ 1 %), AC '
          'qismda ≤ 3 % va jami tizimda ≤ 5 % dan oshmasligi shart. 7.1-formula. DC kabelda '
          'kuchlanish tushishi (ΔU) va minimal kesim (S) Δ 𝑈= 2 · 𝐿· 𝐼· 𝜌 𝑆 Δ 𝑈% = Δ 𝑈 𝑈DC · 100 % '
          '𝑆≥2 · 𝐿· 𝐼· 𝜌 Δ 𝑈rux bu yerda: L — paneldan invertorgacha bir tomonlama masofa (m; «2» '
          'koeffitsiyenti plyus va minus simlarni hisobga oladi); I — string ishchi toki Imp (A); '
          'ρ — misning solishtirma qarshiligi (60 °C ishchi haroratda ρCu ≈ 0,020 Ω·mm²/m); S — '
          'kabel kesimi (mm²). 7.2. DC va AC himoya apparatlari (Nima qayerda turadi?) Doimiy tok '
          '(DC) o‘zgaruvchan tokdan (AC) farqli ravishda nol nuqtadan o‘tmaydi, shuning uchun DC '
          'zanjirda elektr yoyi (duga) o‘chmay yonib turadi va yong‘in chiqaradi! Shuning uchun DC '
          'tomonda hech qachon oddiy AC avtomat ishlatib bo‘lmaydi — faqat maxsus yoy o‘chiruvchi '
          'kamerali DC uzgich va gPV saqlagich qo‘yiladi. PV String + / − (DC) DC Himoya Qutisi '
          'gPV + DC Uzgich + DC SPD (Type II) Invertor DC → AC AC Himoya Qutisi AC Avtomat + RCD + '
          'AC SPD Tarmoq Umumiy yerga ulash shinasiga (PE, R ≤ 4 Ω) 7.1-rasm. FES ning DC va AC '
          'elektr himoyasi hamda yerga ulash sxemasi. Himoya qurilmasi Standart / Me’yor Tanlash '
          'qoidasi (Kenjayev & IEC) gPV saqlagich IEC 60269-6 1,5 · Isc ≤ In ≤ Imax_fuse (odatda '
          '20 A yoki 25 A, 1000/1500 V DC)',
  'formulas': []},
 {'chapter': '7-dars. Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712) '
             '(22-sahifa)',
  'pages': (22, 22),
  'text': 'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) DC SPD (chaqmoq) '
          'IEC 61643-31 Uc ≥ 1,15 · Voc(Tmin) (masalan, 1000 V yoki 1200 V DC, Type II) AC avtomat '
          '(MCB/MCCB) IEC 60947-2 In = 1,25 · Imax_AC (3-fazali invertor chiqishi uchun) Yerga '
          'ulash (PE) PUE / IEC 60364-5-54 Yerga ulash qarshiligi R ≤ 4 Ω; panellar ramasi va '
          'metall konstruksiya 6–16 mm² PE sim bilan ulanadi 7.1-amaliy masala. DC quyosh kabelida '
          'kuchlanish tushishini tekshirish Sharti: 15 ta 550 Wp paneldan iborat string (UDC = 15 '
          '· 41,8 = 627 V, Imp = 13,16 A) invertordan L = 45 m uzoqlikda joylashgan. Kesimi S = 4 '
          'mm² mis quyosh kabeli (ρ = 0,020 Ω·mm²/m) tanlangan. Kuchlanish tushishi ΔU % me’yorga '
          '(≤ 2 %) mos keladimi? Yechish: 1. Kuchlanish tushishi (Volt): ΔU = (2 · 45 · 13,16 · '
          '0,020) / 4 = 23,69 / 4 = 5,92 V. 2. Foizda yo‘qotish: ΔU % = (5,92 / 627) · 100 % = '
          '0,94 %. Javob: 0,94 % < 2 % — 4 mm² kabel to‘liq mos keladi va energiya yo‘qotishi '
          'minimal (1 % dan kam)! 7.2-amaliy masala. gPV saqlagich va DC SPD ni tanlash Sharti: '
          'Stringda 16 ta panel bor: Isc = 13,8 A, Imax_fuse = 25 A, qishki Voc(−15 °C) = 16 · '
          '55,41 = 886,6 V. Mos keladigan gPV saqlagich va DC SPD kuchlanishini tanlang. Yechish: '
          '1. gPV saqlagich toki: 1,5 · 13,8 = 20,7 A; chegara ≤ 25 A → standart 25 A / 1000 V DC '
          '(gPV) tanlanadi. 2. DC SPD kuchlanishi: Uc ≥ 1,15 · 886,6 = 1 019,6 V → 1000 V SPD '
          'yetmaydi, 1100 V yoki 1200 V DC Type II SPD tanlanadi! 7-dars bo‘yicha esda tuting DC '
          'qismda faqat UV ga chidamli quyosh kabeli (4–6 mm²), gPV saqlagich va DC uzgich '
          'ishlatiladi; kuchlanish tushishi DC ≤ 2 %, AC ≤ 3 %. DC SPD kuchlanishi qishki maksimal '
          'kuchlanishdan kamida 1,15 marta katta bo‘lishi shart. Barcha panellar ramasi, metall '
          'konstruksiya, invertor va SPD yerga ulash konturiga (R ≤ 4 Ω) ulanishi majburiy. O‘zini '
          'tekshirish savollari: 1. Nega quyosh stansiyasining DC qismiga oddiy maishiy AC avtomat '
          'qo‘yish yong‘inga olib keladi? 2. 7.1-masalada masofa 45 m o‘rniga 120 m bo‘lsa, 4 mm² '
          'kabel yetadimi yoki 6 mm² ga o‘tish kerakmi? 3. PUE bo‘yicha FES yerga ulash qarshiligi '
          'necha Omdan oshmasligi kerak?',
  'formulas': ['at (MCB/MCCB) IEC 60947-2 In = 1',
               'paneldan iborat string (UDC = 15 · 41',
               'Imp = 13',
               'mis quyosh kabeli (ρ = 0',
               'chlanish tushishi (Volt): ΔU = (2 · 45 · 13',
               'V. 2. Foizda yo‘qotish: ΔU % = (5']},
 {'chapter': '8-dars. O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa '
             'ulash (23-sahifa)',
  'pages': (23, 23),
  'text': 'O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa ulash Dars '
          'maqsadi: O‘zbekistonda quyosh stansiyalarini tartibga soluvchi bosh hujjatlar (PQ-57, '
          'O‘RQ-1014, VMQ-243, VMQ-247, VMQ-610/555), «Quyoshli xonadon» dasturi, yuridik shaxslar '
          'sotish narxi, soliq imtiyozlari va tarmoqqa ulash chegaralarini aniq bilish. 8.1. '
          '«Quyoshli xonadon» va elektr energiyasini tarmoqqa sotish qoidalari O‘zbekiston '
          'Prezidentining PQ-57 (16.02.2023) qarori va Vazirlar Mahkamasining VMQ-247 (14.06.2023) '
          'qarori bilan aholi va tadbirkorlar uchun quyosh energiyasidan foydalanishning kuchli '
          'iqtisodiy mexanizmi yaratildi (Kenjayev 1–3 va 13-mavzular, 2026-yilgi yangilanishlar '
          'bilan): Jismoniy shaxslar («Quyoshli xonadon»): Xonadon o‘z ehtiyojidan ortiqcha ishlab '
          'chiqarib, umumiy tarmoqqa (HET) uzatgan har 1 kVt·soat elektr energiyasi uchun davlat '
          'byudjetidan 1 000 so‘m miqdorida subsidiya to‘lanadi (Soliq mobil ilovasi orqali karta '
          'hisobiga o‘tkaziladi va daromad solig‘idan ozod). Yuridik shaxslar (korxona va '
          'tadbirkorlar): O‘z ehtiyojidan ortiqcha elektrni tarmoqqa sotganda II tarif guruhi '
          'narxining 80 foizi miqdorida haq oladi. VMQ-243 (01.06.2026) bo‘yicha II guruh tarifi 1 '
          '100 so‘m/kVt·soat bo‘lgani uchun, sotish narxi 880 so‘m/kVt·soat ni tashkil etadi '
          '(shartnoma muddati kamida 10 yil). Amaldagi elektr tariflari (VMQ-243, 01.06.2026): '
          'Yuridik shaxslar (I, II, IV guruhlar) — 1 100 so‘m/kVt·soat; aholi (III guruh) oylik '
          'iste’mol hajmiga qarab tabaqalashtirilgan: 650 / 900 / 1 100 / 1 600 / 1 900 / 2 200 '
          'so‘m/kVt·soat. 8.2. Soliq imtiyozlari (O‘RQ-1014 qonuni) O‘RQ-1014 qonuniga muvofiq, '
          'qayta tiklanuvchi energiya manbalari (jumladan FES) o‘rnatgan yuridik shaxslar '
          'tarmoqdan uzilmagan holda ham quyidagi soliq imtiyozlaridan foydalanadilar: 3 yil '
          'muddatga mol-mulk solig‘i va yer solig‘idan ozod etish (100 kW gacha bo‘lgan qurilmalar '
          'uchun — qurilma o‘rnatilgan qismiga); 10 yil muddatga mol-mulk va yer solig‘idan ozod '
          'etish — agar o‘rnatilgan quyosh stansiyasi quvvatining kamida 25 foiziga teng energiya '
          'saqlash tizimi (BESS) bilan birga o‘rnatilsa! 8.3. Tarmoqqa ulash kuchlanish darajalari '
          'va transformator chegarasi VMQ-610 (22.07.2019), VMQ-555 (31.08.2021) va PQ-57 '
          'hujjatlariga ko‘ra, quyosh stansiyasining quvvatiga qarab u qaysi kuchlanish tarmog‘iga '
          'ulanishi va qanday ruxsatnoma talab qilinishi aniq belgilangan:',
  'formulas': []},
 {'chapter': '8-dars. O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa '
             'ulash (24-sahifa)',
  'pages': (24, 24),
  'text': 'FES quvvati Ulanish kuchlanishi Rasmiylashtirish va texnik talablar ≤ 10 kW 0,23 kV (1 '
          'faza) Loyiha va «O‘zenergoinspeksiya» xulosasi talab etilmaydi (≤ 20 kW) 3 – 100 kW 0,4 '
          'kV (3 faza) ≤ 20 kW — soddalashtirilgan; > 20 kW — loyiha, texnik shart va sinov '
          'protokoli 20 – 2 000 kW 6 – 10 kV Transformator punkti (TP) orqali; ≥ 300 kW Energetika '
          'vazirligi ro‘yxatiga kiradi 1 – 20 MW 35 kV To‘liq loyiha, podstansiya, dispetcherlik '
          '(SCADA) va rele himoyasi 10 – 40 MW / ≥ 20 MW 110 kV / 220 kV Magistral elektr '
          'tarmoqlari («O‘zbekiston MET» AJ) orqali ulanadi 8.1-formula. 6–10/0,4 kV '
          'transformatorga ulash mumkin bo‘lgan maksimal FES quvvati 𝑃FES_max ≤𝑆tr · cos𝜑· 0,40 bu '
          'yerda: Str — mahalla yoki korxona transformatorining nominal quvvati (kVA); cos φ — '
          'quvvat koeffitsiyenti (odatda 0,90–0,95); 0,40 — tarmoq barqarorligi va kuchlanish '
          'oshib ketmasligi uchun 40 % chegara. 8.1-amaliy masala. 630 kVA transformatorga '
          'maksimal qancha FES ulash mumkin? Sharti: Mahalla transformatori quvvati Str = 630 kVA '
          '(10/0,4 kV), cos φ = 0,92. Ushbu transformatorga 40 % qoida bo‘yicha jami qancha kW '
          'quyosh stansiyalari ulanishi mumkin? Yechish: 1. 8.1-formuladan: PFES_max = 630 · 0,92 '
          '· 0,40 = 231,8 kW. Amaliy ma’nosi: Agar mahallada allaqachon 230 kW FES ulangan bo‘lsa, '
          'tarmoqda kuchlanish 253 V dan oshib invertorlar o‘chib qolmasligi uchun yangi katta FES '
          'ni 0,4 kV ga emas, alohida liniya yoki 10 kV ga ulash talab etiladi. 8.2-amaliy masala. '
          '«Quyoshli xonadon» dasturida yillik daromad va tejam Sharti: 5 kWp FES yiliga 7 700 '
          'kVt·soat elektr beradi. Shundan 4 500 kVt·soat uyning o‘zida iste’mol qilindi (o‘rtacha '
          'tejash tarifi 900 so‘m), qolgan 3 200 kVt·soat esa tarmoqqa sotildi (1 000 '
          'so‘m/kVt·soat). Yillik umumiy iqtisodiy foydani hisoblang. Yechish: 1. O‘z iste’molidan '
          'tejam: 4 500 · 900 = 4 050 000 so‘m. 2. Tarmoqqa sotishdan subsidiya: 3 200 · 1 000 = 3 '
          '200 000 so‘m (soliqsiz!).',
  'formulas': ['a transformatori quvvati Str = 630 kVA (10/0',
               'cos φ = 0',
               'formuladan: PFES_max = 630 · 0',
               'iya: 3 200 · 1 000 = 3 200 000 so‘m (soliqsiz!']},
 {'chapter': '8-dars. O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa '
             'ulash (25-sahifa)',
  'pages': (25, 25),
  'text': '3. Jami yillik foyda: 4 050 000 + 3 200 000 = 7 250 000 so‘m/yil. 8-dars bo‘yicha esda '
          'tuting «Quyoshli xonadon» (VMQ-247) — 1 000 so‘m/kVt·soat (soliqsiz); yuridik shaxslar '
          'sotish narxi — 880 so‘m/kVt·soat (80 % × 1 100 so‘m). O‘RQ-1014 bo‘yicha 25 %+ BESS '
          'bilan o‘rnatilgan FES 10 yillik mol-mulk va yer solig‘i imtiyozini beradi. 20 kW gacha '
          'FES soddalashtirilgan tartibda ulanadi; 6–10/0,4 kV transformatorga jami yuklamaning 40 '
          '% igacha FES ulanadi. O‘zini tekshirish savollari: 1. Aholi va yuridik shaxslarning '
          'ortiqcha elektrni tarmoqqa sotish narxida qanday farq bor? 2. 10 yillik soliq '
          'imtiyozini olish uchun 100 kW FES yoniga kamida qancha quvvatli BESS o‘rnatish kerak? '
          '3. Nega bitta transformatorga cheksiz ko‘p quyosh stansiyasi ulab bo‘lmaydi?',
  'formulas': []},
 {'chapter': '9-dars. FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) '
             '(26-sahifa)',
  'pages': (26, 26),
  'text': 'FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) Dars maqsadi: '
          'FES loyihalashning 5 ta amaliy bosqichini, PVsyst dasturining asosiy natijalarini (PR, '
          'P50/P75/P90), yo‘qotishlar balansini hamda LCOE va o‘zini oqlash muddatini (SPB) '
          'hisoblashni o‘rganish. 9.1. FES loyihalashning 5 ta izchil bosqichi Z. T. Kenjayev '
          '(12-mavzu) va PVsyst 8 qo‘llanmasiga ko‘ra, sifatli quyosh stansiyasi loyihasi quyidagi '
          '5 qadamda tayyorlanadi: 1. Obyektni o‘rganish (Site Survey): Elektr iste’molining 12 '
          'oylik grafigini olish, tom/yer maydonini o‘lchash, tom mustahkamligini (ShNQ 2.01.07), '
          'soya manbalarini va ulanish nuqtasini (TP/shchit) tekshirish. 2. Dastlabki quvvat va '
          'uskuna tanlash: Panel turi (masalan, 585 Wp TOPCon), invertor quvvati (DC/AC 120–130 '
          '%), stringlar soni va zarur bo‘lsa BESS hajmini aniqlash. 3. Kompyuter simulyatsiyasi '
          '(PVsyst / PV*SOL / Global Solar Atlas): Hududning ko‘p yillik meteorologik ma’lumotlari '
          '(Solargis / Meteonorm / NASA POWER), 3D soya modeli va barcha yo‘qotishlarni (harorat, '
          'kabel, invertor, changlanish) hisobga olib yillik generatsiyani aniqlash. 4. Ishchi '
          'loyiha va Texnik Topshiriq (TZ): Bir chiziqli elektr sxema (SLD), joylashuv chizmasi '
          '(AutoCAD), kabellar va himoya jadvali, yerga ulash va chaqmoqdan himoya hisobi. 5. '
          'Texnik-iqtisodiy asoslash (TEA): Umumiy investitsiya (CAPEX), yillik xizmat xarajati '
          '(OPEX), o‘zini oqlash muddati (SPB) va 1 kVt·soat elektr tannarxini (LCOE) hisoblash. '
          '9.2. Unumdorlik koeffitsiyenti (PR) va P50 / P75 / P90 Stansiyaning qanchalik sifatli '
          'loyihalanganini va ishlayotganini baholaydigan eng asosiy xalqaro ko‘rsatkich — '
          'Performance Ratio (PR) (O‘z DSt/IEC 62446-1 va ShNQ 2.04.15-23). PR — stansiyaning real '
          'elektr ishlab chiqarishini ideal (yo‘qotishsiz) ishlab chiqarishga nisbatidir. '
          '9.1-formula. Unumdorlik koeffitsiyenti (PR), LCOE va oddiy o‘zini oqlash (SPB) PR = 𝐸AC '
          '𝑃nom · ( 𝐻POA / 1 ) · 100 % LCOE = CAPEX + ∑OPEX ∑𝐸AC SPB = CAPE 𝐹yil bu yerda: EAC — '
          'hisoblagich o‘lchagan real elektr energiyasi (kVt·soat); Pnom — stansiya nominal '
          'quvvati (kWp); HPOA — panel tekisligiga tushgan nurlanish energiyasi (kVt·soat/m²; 1 '
          'kW/m² standartga bo‘linadi); Fyil — yillik sof iqtisodiy foyda (so‘m/yil). PR qiymati '
          '(O‘zbekiston iqlimi) Baho Muhandislik xulosasi 80 – 85 % A’lo / Yaxshi Zamonaviy TOPCon '
          '+ to‘g‘ri loyiha + muntazam yuvish',
  'formulas': ['OPEX ∑𝐸AC SPB = CAPE 𝐹yil bu yerda: EAC — hisoblagich o‘lcha']},
 {'chapter': '9-dars. FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) '
             '(27-sahifa)',
  'pages': (27, 27),
  'text': 'PR qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 75 – 80 % Me’yoriy (Normal) '
          'O‘zbekiston issiq va changli iqlimi uchun standart ko‘rsatkich 65 – 75 % Pasaygan '
          'Changlanish, qisman soya yoki invertor cheklovi (clipping) bor < 65 % Nosozlik! Uzilgan '
          'string, kuygan saqlagich, tarmoq kuchlanishi oshishi yoki jiddiy nuqson Bank kreditlari '
          'va yirik investorlar uchun PVsyst hisobotida uchta ehtimollik ko‘rsatkichi beriladi: '
          'P50 — o‘rtacha kutilayotgan yillik generatsiya (50 % ehtimol bilan bundan ko‘p); P75 ≈ '
          '0,96 · P50 — konservativ prognoz; P90 ≈ 0,91 · P50 — eng noqulay ob-havo yilida ham 90 '
          '% ishonch bilan kafolatlanadigan minimal generatsiya. 9.1-amaliy masala. 100 kWp '
          'korxona FES ning PR ko‘rsatkichini tekshirish Sharti: 100 kWp quyosh stansiyasi 1 yil '
          'davomida EAC = 156 000 kVt·soat elektr ishlab chiqardi. Shu yilda panel tekisligiga '
          'tushgan jami quyosh nurlanishi HPOA = 1 950 kVt·soat/m² bo‘ldi. Stansiyaning PR '
          'qiymatini hisoblab baho bering. Yechish: 1. Ideal (yo‘qotishsiz) ishlab chiqarish: 100 '
          '· 1 950 = 195 000 kVt·soat. 2. PR = (156 000 / 195 000) · 100 % = 80,0 %. Xulosa: PR = '
          '80,0 % — O‘zbekistonning issiq iqlimi uchun juda yaxshi ko‘rsatkich (stansiya sog‘lom '
          'ishlamoqda). 9.2-amaliy masala. Korxona uchun 100 kWp On-Grid FES ning o‘zini oqlash '
          'muddati Sharti: 100 kWp On-Grid FES ni «kalit topshirish» narxi CAPEX = 600 mln so‘m. '
          'Stansiya yiliga 155 000 kVt·soat beradi va hammasi korxonaning kunduzgi iste’molida '
          'sarflanadi (VMQ-243 II guruh tarifi 1 100 so‘m/kVt·soat). Yillik texnik xizmat OPEX = '
          '10 mln so‘m. Oddiy o‘zini oqlash muddati (SPB) va 20 yillik taxminiy LCOE ni toping. '
          'Yechish: 1. Yillik yalpi tejam: 155 000 · 1 100 = 170,5 mln so‘m/yil. 2. Yillik sof '
          'foyda: Fyil = 170,5 − 10 = 160,5 mln so‘m/yil. 3. Oddiy o‘zini oqlash: SPB = 600 / '
          '160,5 ≈ 3,74 yil (3 yil 9 oy!). 4. 20 yillik taxminiy LCOE (o‘rtacha 148 000 '
          'kVt·soat/yil × 20 = 2,96 mln kVt·soat): LCOE = (600 mln + 20 · 10 mln) / 2 960 000 = '
          '800 mln / 2,96 mln ≈ 270 so‘m/kVt·soat',
  'formulas': ['Xulosa: PR = 80',
               'yalpi tejam: 155 000 · 1 100 = 170',
               'l. 2. Yillik sof foyda: Fyil = 170',
               'Oddiy o‘zini oqlash: SPB = 600 / 160',
               'ha 148 000 kVt·soat/yil × 20 = 2']},
 {'chapter': '9-dars. FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) '
             '(28-sahifa)',
  'pages': (28, 28),
  'text': '(tarmoq tarifidan 4 barobar arzon!). 9-dars bo‘yicha esda tuting PR — stansiya '
          'sifatining bosh mezoni: O‘zbekistonda 75–85 % normal/yaxshi, 65 % dan past bo‘lsa '
          'nosozlik belgisi. P50 o‘rtacha prognoz, P90 (~0,91·P50) esa bank va investorlar uchun '
          'ishonchli minimal prognozdir. O‘zbekiston korxonalari uchun On-Grid FES o‘rtacha '
          '3,5–4,5 yilda o‘zini oqlaydi, 20 yillik LCOE esa tarmoq tarifidan 3–4 barobar arzon '
          'chiqadi. O‘zini tekshirish savollari: 1. PR formulasida nima uchun GHI emas, balki HPOA '
          'ishlatiladi? 2. Agar stansiyaning PR ko‘rsatkichi 1 yil ichida 81 % dan 62 % ga tushib '
          'ketsa, birinchi nimani tekshirasiz? 3. CAPEX va OPEX tushunchalari nimani anglatadi?',
  'formulas': []},
 {'chapter': '10-dars. FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va xavfsizlik '
             '(29-sahifa)',
  'pages': (29, 29),
  'text': 'FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va xavfsizlik Dars '
          'maqsadi: Stansiyani ishga tushirishdan oldingi majburiy testlarni (O‘z DSt/IEC '
          '62446-1), panellarni xavfsiz yuvish qoidalarini, termografiya va hot-spot aniqlashni '
          'hamda invertor xatolarini bartaraf etishni o‘rganish. 10.1. Ishga tushirishdan oldingi '
          'sinovlar (O‘z DSt/IEC 62446- 1:2021) Quyosh stansiyasi montaj qilib bo‘lingach, uni '
          'shunchaki «yoqib qo‘yish» xavfli. O‘z DSt/IEC 62446-1:2021 va Kenjayev (13-mavzu) '
          'talablariga ko‘ra, har bir FES ishga tushirishdan oldin 5 ta asosiy tekshiruvdan '
          'o‘tkazilib, sinov protokoli tuzilishi shart: 1. Vizual tekshiruv: Panellarda yoriq '
          'yo‘qligi, MC4 ulagichlarning zichligi (turli markadagi MC4 larni aralashtirmaslik!), '
          'kabellar UV himoyasida ekani va ogohlantiruvchi belgilar mavjudligi. 2. Yerga ulash '
          'qarshiligi (RPE): Maxsus o‘lchov asbobi bilan tekshiriladi — me’yor R ≤ 4 Ω. 3. '
          'Qutblilik va salt yurish kuchlanishi (Voc): Har bir stringning plyus/minus qutbi '
          'to‘g‘riligi va bir xil stringlar kuchlanishi o‘rtasidagi farq ≤ 5 % ekani tekshiriladi. '
          '4. Izolyatsiya qarshiligi (Riso): Megohmmetr bilan DC kabellar izolyatsiyasi o‘lchanadi '
          '— me’yor Riso > 1 MΩ (agar past bo‘lsa, kabel qirilgan yoki namlik kirgan!). 5. Ishchi '
          'tok va termografiya (Teplovizor): Stansiya yoqilgach, tok qisqichi bilan har bir string '
          'toki tekshiriladi va teplovizor orqali qiziyotgan nuqtalar (hot-spot, bo‘sh tortilgan '
          'klemmalar) aniqlanadi. 10.2. Panellarni yuvish va muntazam texnik xizmat (O&M) '
          'O‘zbekistonning quruq va changli iqlimida (ayniqsa bahor-yoz oylarida) yuvilmagan '
          'panellar chang qatlami tufayli 10–25 % gacha energiya yo‘qotadi (Kenjayev, 14-mavzu). '
          'Ammo panellarni noto‘g‘ri yuvish ularga mikro-yoriq tushiradi va shishasini '
          'xiralashtiradi! Quyidagi 4 ta qat’iy qoidaga amal qiling: Yuvish parametri Ruxsat '
          'etilgan me’yor Qoida buzilsa nima bo‘ladi? Yuvish vaqti va harorat Erta tong yoki '
          'kechqurun; ΔT ≤ 10 °C Qizigan (+65 °C) panelga sovuq suv sepilsa termoshok bo‘lib oyna '
          'darz ketadi! Suv sifati (pH) Yumshoq/toza suv, pH = 6,5 – 8,5 Qattiq sho‘r suv oynada '
          'oq tuz qatlami qoldirib yorug‘likni to‘sadi Suv bosimi ≤ 0,7 MPa (7 bar) Kuchli Karcher '
          'bosimi kremniy elementlarda ko‘rinmas mikro-yoriqlar hosil qiladi',
  'formulas': ['pH = 6']},
 {'chapter': '10-dars. FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va xavfsizlik '
             '(30-sahifa)',
  'pages': (30, 30),
  'text': 'Yuvish parametri Ruxsat etilgan me’yor Qoida buzilsa nima bo‘ladi? Asbob-uskuna Yumshoq '
          'neylon cho‘tka, rezina sidirgich Qattiq cho‘tka va abraziv kukun oynaning antirefleks '
          'qoplamasini qirib tashlaydi 10.3. Ko‘p uchraydigan nosozliklar va yong‘in xavfsizligi '
          'Amaliyotda (Kenjayev 14-mavzu) FES dagi uzilishlarning 80 % i uchta oddiy sababga borib '
          'taqaladi: (1) Tarmoq kuchlanishi oshib ketishi (masalan, Deye 3-fazali invertorlarda '
          'F41/F45 xatosi — AC kuchlanish me’yordan chiqqanda invertor o‘chib-yonib «zig-zag» '
          'grafik beradi); (2) DC izolyatsiya xatosi (masalan, F24 — yomg‘irda namlangan ulagich '
          'yoki shikastlangan kabel); (3) Bo‘sh tortilgan MC4 ulagichlar va DC klemmalar — FES '
          'lardagi yong‘inlarning 1-raqamli sababchisi! Shuning uchun yilda kamida 1 marta barcha '
          'AC/DC klemmalarni tortib tekshirish va teplovizor ko‘rigidan o‘tkazish shart. Elektr '
          'xavfsizligi: Quyosh panelini «o‘chirib» bo‘lmaydi! Invertor o‘chirilgan bo‘lsa ham, '
          'quyosh nuri tushib turgan har qanday lahzada panellar va DC kabellarda 600–1000 V '
          'doimiy kuchlanish mavjud bo‘ladi! Yuklama ostida (tok oqib turganda) MC4 ulagichni '
          'uzish kuchli elektr yoyi va kuyishga olib keladi — avval albatta AC avtomatni, keyin DC '
          'uzgichni o‘chiring, faqat shundan so‘ng dielektrik qo‘lqop bilan ishlang. 10.1-amaliy '
          'masala. Changlanishdan yo‘qotilayotgan pulni hisoblash Sharti: 50 kWp korxona FES i '
          'yozning 4 oyida (oyiga o‘rtacha 8 500 kVt·soat) chang tufayli 15 % kam energiya '
          'bermoqda. Tarif 1 100 so‘m/kVt·soat. 4 oylik yo‘qotish qancha so‘mni tashkil etadi va '
          'oyiga 1 marta yuvish (400 000 so‘m/marta) o‘zini oqlaydimi? Yechish: 1. 4 oylik normal '
          'generatsiya: 4 · 8 500 = 34 000 kVt·soat. 2. 15 % chang yo‘qotishi: 34 000 · 0,15 = 5 '
          '100 kVt·soat. 3. Pul yo‘qotishi: 5 100 · 1 100 = 5 610 000 so‘m. 4. 4 marta yuvish '
          'xarajati: 4 · 400 000 = 1 600 000 so‘m → sof foyda +4,01 mln so‘m! 10.2-amaliy masala. '
          'Ishga tushirishda stringlar muvozanatini tekshirish Sharti: 3 ta bir xil 16-panelli '
          'stringning salt yurish kuchlanishlari o‘lchandi: 1-string = 762 V, 2- string = 760 V, '
          '3-string = 712 V. Qaysi stringda muammo bor va nima bo‘lgan? Yechish: 1. 1- va 2-string '
          'farqi: (762 − 760) / 762 = 0,26 % (≤ 5 %, normal).',
  'formulas': ['nishlari o‘lchandi: 1-string = 762 V',
               'string = 760 V',
               'string = 712 V. Qaysi stringda muammo bor va nima bo‘',
               'ing farqi: (762 − 760) / 762 = 0']},
 {'chapter': '10-dars. FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va xavfsizlik '
             '(31-sahifa)',
  'pages': (31, 31),
  'text': '2. 3-string farqi: 762 − 712 = 50 V (6,6 % > 5 %, nosozlik!). 3. Diagnostika: Bitta '
          'panelning Voc ≈ 48–50 V bo‘lgani uchun, 3-stringda 1 ta panel ulanmay qolib ketgan yoki '
          'bitta panel butunlay ishdan chiqqan! 10-dars bo‘yicha esda tuting Ishga tushirishda O‘z '
          'DSt/IEC 62446-1 bo‘yicha RPE ≤ 4 Ω, Riso > 1 MΩ, qutblilik va stringlar farqi (≤ 5 %) '
          'albatta o‘lchanadi. Panellar faqat salqin paytda (ΔT ≤ 10 °C), yumshoq suv (pH 6,5–8,5) '
          'va past bosimda (≤ 0,7 MPa) yuviladi. Yuklama ostida hech qachon MC4 ulagichni uzmang — '
          'avval AC avtomat, keyin DC uzgich o‘chiriladi. O‘zini tekshirish savollari: 1. Nega '
          'yozgi peshinda quyosh paneliga sovuq suv sepib yuvish qat’iyan taqiqlanadi? 2. '
          'Izolyatsiya qarshiligi Riso 1 MΩ dan past chiqsa, stansiyani ishga tushirish mumkinmi? '
          '3. FES da yong‘in chiqishining eng ko‘p uchraydigan texnik sababi nima?',
  'formulas': ['string farqi: 762 − 712 = 50 V (6']},
 {'chapter': 'Yakuniy ilova — 10 ta darsning formulalar jadvali (32-sahifa)',
  'pages': (32, 32),
  'text': 'YAKUNIY ILOVA • TEZKOR MUHANDISLIK MA’LUMOTNOMASI 10 ta darsning yakuniy formulalar '
          'jadvali va manbalar Maqsad: Quyosh energetikasi bo‘yicha barcha asosiy formulalar, '
          'O‘zbekiston me’yorlari va tasdiqlangan adabiyotlarni bitta tezkor ma’lumotnomada '
          'jamlash. A.1. Asosiy hisoblash formulalari jamlanmasi Dars Tushuncha / Parametr Asosiy '
          'formula Asosiy me’yor / birlik 1-dars Kunlik va yillik generatsiya Ekun = Pnom·PSH·PR; '
          'Eyil = Pnom·Ysol kVt·soat (Toshkent: 1542) 2-dars To‘ldirish koeffitsiyenti va FIK FF = '
          '(VmpImp)/(VocIsc); η = Pmax/(S·E) FF ≈ 0,80; η ≈ 21–23 % 2-dars Harorat bo‘yicha Voc '
          'Voc(T) = Voc[1 + (T − 25)βT/100] Volt (Tmin qishda tekshiriladi) 4-dars Optimal qiyalik '
          'va qator qadami βopt = 0,568φ + 14,5°; d = h/tanα + L·cosβ gradus (°), metr (m) 5-dars '
          'Stringdagi maksimal panellar Nmax = ⌊Vmax_inv / Voc(Tmin)⌋ dona (DC/AC: 120– 130 %) '
          '6-dars BESS sig‘imi va DC avtomat C = E / (U · DOD · η); Iavt = 1,25·Imax Ah, Amper '
          '(LiFePO4 DOD 85 %) 7-dars DC kabel kuchlanish tushishi ΔU = 2·L·I·ρ / S (ρCu ≈ 0,020) '
          'DC ≤ 2 %, AC ≤ 3 %, RPE ≤ 4 Ω 8-dars Transformator FES chegarasi PFES_max ≤ Str · cos φ '
          '· 0,40 kW (6–10/0,4 kV TP) 9-dars PR, LCOE va SPB PR = EAC / (Pnom·HPOA); SPB = '
          'CAPEX/Fyil PR: 75–85 %; yil 10- dars Sinov va yuvish me’yorlari Riso > 1 MΩ; pH '
          '6,5–8,5; ≤ 0,7 MPa; ΔT ≤ 10 °C O‘z DSt/IEC 62446- 1:2021 A.2. Foydalanilgan asosiy '
          'adabiyotlar va O‘zbekiston standartlari Ushbu qo‘llanmadagi barcha nazariy qoidalar, '
          'formulalar va tariflar faqat siz taqdim etgan tasdiqlangan manbalar va amaldagi '
          'qonunchilik hujjatlari asosida tayyorlandi:',
  'formulas': ['qiyalik va qator qadami βopt = 0',
               'd = h/tanα + L·cosβ gradus (°',
               'BESS sig‘imi va DC avtomat C = E / (U · DOD · η); Iavt = 1',
               'kabel kuchlanish tushishi ΔU = 2·L·I·ρ / S (ρCu ≈ 0']},
 {'chapter': "Yakuniy ilova — Asosiy adabiyotlar va O'zbekiston standartlari (33-sahifa)",
  'pages': (33, 33),
  'text': '1. PhD, dots. Z. T. Kenjayev — «Eltech-malaka» / ToshDTU REM: Quyosh fotoelektrik '
          'stansiyalari (1–14-mavzular o‘quv kursi, 2026). 2. K. Jäger, O. Isabella, A. H. M. '
          'Smets, R. van Swaaij, M. Zeman — Solar Energy: Fundamentals, Technology, and Systems '
          '(Delft University of Technology, 2014; o‘zbekcha nashr). 3. I. Moukhtar, A. Z. El Dein, '
          'A. A. Elbaset, Y. Mitani — Solar Energy: Technologies, Design, Modeling, and Economics '
          '(Springer Nature, 2021; o‘zbekcha tarjima). 4. A. I. Anarbayev — Fotoelektrik '
          'o‘zgartirgichli avtonom energiya ta’minoti tizimini hisoblash bo‘yicha qo‘llanma (NVC '
          '«EKO-ENERGIYA», Toshkent, 2015; o‘zbekcha tarjima). 5. PVsyst SA — PVsyst 8: Tarmoqqa '
          'ulangan tizimlar — foydalanuvchi qo‘llanmasi (o‘zbekcha tarjima). 6. O‘zbekiston '
          'Respublikasi qonunchiligi: O‘RQ-1014, PQ-57 (16.02.2023), VMQ-243 (01.06.2026), VMQ-247 '
          '(14.06.2023), VMQ-555 (31.08.2021), VMQ-610 (22.07.2019). 7. Texnik standartlar: ShNQ '
          '2.04.15-23, O‘z DSt/IEC 62446-1:2021, O‘z DSt/IEC 61215, IEC 60364-7-712, IEC 61643-31, '
          'IEC 60269-6, PUE.',
  'formulas': []}]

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
