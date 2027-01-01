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

ELECTRICAL_HANDBOOK_CHUNKS: list[dict[str, object]] = [{'chapter': 'So‘zboshi va qo‘llanmadan foydalanish tartibi (4-kitob: Elektr energetikasi)',
  'pages': (2, 2),
  'text': 'So‘zboshi va qo‘llanmadan foydalanish tartibi Ushbu o‘quv qo‘llanma elektr energetikasi sohasini '
          'noldan boshlab o‘rganmoqchi bo‘lgan talabalar va boshlovchi energetika muhandislari uchun '
          'mo‘ljallangan. Kitobda murakkab matematik isbotlar o‘rniga har bir muhandis amaliyotda kundalik '
          'duch keladigan asosiy qonunlar, aniq formulalar, tarmoq sxemalari va real hisob-kitob namunalari '
          'sodda tilda jamlangan. Qo‘llanma sizning arxivingizdagi NavDKTU «Elektr tarmoqlari va tizimlari» '
          'uslubiy ko‘rsatmasi (2026), PUE (Elektr qurilmalarini tuzish qoidalari) hamda GOST 32144-2013 '
          '(elektr energiyasi sifati) standartlari asosida tayyorlandi. Mundarija 1-dars Elektr energetikasi '
          'nima? Tizim tuzilmasi va kuchlanish pog‘onalari 3 2-dars Elektr zanjirlari asoslari: DC, AC va '
          'uch fazali tizim (Y / Δ) 5 3-dars Aktiv, reaktiv va to‘la quvvat: quvvat uchburchagi va reaktiv '
          'balans 7 4-dars Elektr stansiyalari va elektr tarmoqlari konfiguratsiyalari 9 5-dars Kuch '
          'transformatorlari va nimstansiyalarni tanlash 13 6-dars Elektr uzatish liniyalari (havo va kabel) '
          'va sim kesimini tanlash 15 7-dars Kuchlanish yo‘qotilishi, elektr sifati va kuchlanishni rostlash '
          '17 8-dars Elektr tarmoqlarida quvvat va energiya isroflarini hisoblash 19 9-dars Qisqa tutashuv '
          'toklari, rele himoyasi (RZA) va elektr xavfsizligi 21 10-dars Tarmoqni texnik-iqtisodiy '
          'taqqoslash, ASKUE va Smart Grid 23 Ilova Tezkor ma’lumotnoma: kuchlanishlar, transformatorlar va '
          'formulalar 27 Kursning mantiqiy tuzilmasi 1–3-darslarda elektr energetikasining fizik poydevori '
          '(kuchlanish, uch fazali tok, P/Q/S quvvatlari) o‘rganiladi; 4–6-darslarda elektr stansiyalari, '
          'transformatorlar va elektr uzatish liniyalarini tanlash ko‘rib chiqiladi; 7–10-darslarda '
          'kuchlanishni rostlash, isroflarni hisoblash, qisqa tutashuvdan himoya, yerga ulash va aqlli '
          'tarmoqlar (Smart Grid) amaliy masalalar bilan mustahkamlanadi.',
  'formulas': []},
 {'chapter': '1-dars. Elektr energetika tizimining 4 bo‘g‘ini va standart kuchlanish pog‘onalari',
  'pages': (3, 3),
  'text': '1-DARS • ELEKTR ENERGETIKASIGA KIRISH Elektr energetikasi nima? Tizim tuzilmasi va kuchlanish '
          'pog‘onalari Dars maqsadi: Elektr energiyasining stansiyadan xonadongacha bosib o‘tadigan yo‘lini, '
          'O‘zbekiston standart kuchlanish pog‘onalarini va iste’molchilarning 3 ta ishonchlilik toifasini '
          '(PUE) o‘zlashtirish. 1.1. Elektr energetika tizimining 4 ta bo‘g‘ini Elektr energetikasi — elektr '
          'energiyasini ishlab chiqarish, uzoq masofalarga uzatish, hududlar bo‘ylab taqsimlash va '
          'iste’molchilarga sifatli yetkazib berish tizimidir. Elektr energiyasining eng muhim xususiyati — '
          'uni katta hajmda omborda saqlab bo‘lmaydi: har bir soniyada ishlab chiqarilayotgan quvvat '
          'iste’mol qilinayotgan quvvatga teng bo‘lishi shart (O‘zbekistonda standart chastota — 50 Hz). 1. '
          'GENERATSIYA IES, GES, QES, ShES (6–24 kV → 220/500 kV) 2. MAGISTRAL UZATISH Yuqori kuchlanishli '
          'EUL (110 / 220 / 500 kV) 3. TAQSIMLASH Nimstansiya va TP (35 / 10 / 6 / 0,4 kV) 4. ISTE’MOLCHI '
          'Zavod, bino, xonadon (220/230 V va 380/400 V) 1.1-rasm. Elektr energiyasini ishlab chiqarishdan '
          'iste’molchigacha yetkazishning 4 bosqichli zanjiri. 1.2. Nega elektr energiyasi yuqori '
          'kuchlanishda uzatiladi? Bir xil quvvatni (P = U · I) uzoq masofaga uzatishda kuchlanishni (U) 10 '
          'baravar oshirsak, simdan oqadigan tok (I) 10 baravar kamayadi. Simning qizish isrofi esa tokning '
          'kvadratiga (ΔP = I² · R) proporsional bo‘lgani uchun isrof 100 baravar kamayadi! Shuning uchun '
          'stansiyadan chiqqan elektr energiyasi avval kuchaytiruvchi transformatorda 220–500 kV ga '
          'ko‘tariladi, shaharga kelgach esa pasaytiruvchi nimstansiyalarda 110 → 35 → 10 → 0,4 kV ga '
          'tushiriladi. Kuchlanish pog‘onasi Tarmoq turi O‘zbekistonda qo‘llanilish sohasi 0,23 / 0,4 kV '
          '(230/400 V) Past kuchlanishli Xonadonlar, ko‘p qavatli uylar, kichik do‘kon va ofislar 6 kV va 10 '
          'kV O‘rta taqsimlash Shahar va qishloq tarmoqlari, zavod sexlari, kichik FES 35 kV Tuman '
          'taqsimlash Tuman nimstansiyalari, yirik nasos stansiyalari, 1–20 MVt FES 110 kV Hududiy uzatish '
          'Shaharlararo va viloyat ichidagi asosiy halqa tarmoqlari 220 kV va 500 kV Magistral (tizim) Yirik '
          'IES/GES/QES larni respublika va qo‘shni davlatlar bilan bog‘lash',
  'formulas': ['P = U·I', 'ΔP = I²·R = (P²/U²)·R']},
 {'chapter': '1-dars. PUE ishonchlilik toifalari (I, II, III) va amaliy masalalar 1.1–1.2',
  'pages': (4, 4),
  'text': '1.3. Iste’molchilarning elektr ta’minoti ishonchlilik toifalari (PUE) NavDKTU ETT (2026) va PUE '
          'qoidalariga ko‘ra, barcha elektr iste’molchilari elektr uzilib qolganda yetkaziladigan zarar '
          'darajasiga qarab 3 ta ishonchlilik toifasiga bo‘linadi: I toifa (eng mas’uliyatli): Elektr '
          'uzilishi inson hayotiga xavf tug‘diradigan yoki katta iqtisodiy/texnologik falokat keltiradigan '
          'obyektlar (shifoxona jarrohlik bo‘limi, metro, metallurgiya pechi, yong‘in nasosi). Kamida 2 ta '
          'mustaqil manbadan (AVR — avtomatik zaxira ulagich bilan) ta’minlanadi; alohida guruh uchun '
          '3-manba (UPS/dizel-generator) qo‘yiladi. II toifa: Elektr uzilishi ommaviy mahsulot yo‘qotilishi '
          'yoki ko‘p sonli aholining normal faoliyati buzilishiga olib keladigan obyektlar (yirik zavodlar, '
          'ko‘p qavatli liftli uylar, universitetlar). 2 ta mustaqil manbadan ta’minlanadi (navbatchi xodim '
          'zaxiraga o‘tkazguncha qisqa uzilishga ruxsat beriladi). III toifa: Qolgan barcha iste’molchilar '
          '(yakka tartibdagi uylar, kichik ustaxonalar, omborlar). 1 ta manbadan ta’minlanadi; ta’mirlash '
          'uchun uzilish muddati 1 sutkadan (24 soatdan) oshmasligi kerak. 1.1-amaliy masala. Kuchlanishni '
          'oshirish tok va isrofni qanchaga kamaytiradi? Sharti: 10 MVt aktiv quvvatni (cos φ = 1) bitta '
          'liniya orqali (a) 35 kV da va (b) 110 kV da uzatishda liniya toklari va isroflar nisbati qanday '
          'bo‘ladi? Yechish: 1. 35 kV da tok: I1 = P / (√3 · U1) = 10 000 / (1,732 × 35) = 165,0 A. 2. 110 '
          'kV da tok: I2 = 10 000 / (1,732 × 110) = 52,5 A (3,14 baravar kam!). 3. Isroflar nisbati: ΔP1 / '
          'ΔP2 = (110 / 35)² = (3,14)² = 9,88 baravar — 110 kV da quvvat isrofi qariyb 10 baravar kam! '
          '1.2-amaliy masala. Obyektlarning ishonchlilik toifasini belgilash Sharti: Tuman shifoxonasi, 9 '
          'qavatli liftli turar joy va qishloqdagi kichik nonvoyxona uchun PUE bo‘yicha ishonchlilik toifasi '
          'va manbalar sonini aniqlang. Yechish: 1. Tuman shifoxonasi: I toifa (reanimatsiya/operatsiya '
          'xonasi uchun 2 mustaqil tarmoq + AVR + 3-manba dizel/UPS). 2. 9 qavatli liftli uy: II toifa (2 ta '
          'transformatorli TP dan zaxiralangan ta’minot; yong‘in nasosi I toifa). 3. Kichik nonvoyxona: III '
          'toifa (1 ta ta’minot liniyasi yetarli). 1-dars bo‘yicha esda tuting',
  'formulas': ['I = P/(√3·U)', 'ΔP₁/ΔP₂ = (U₂/U₁)²']},
 {'chapter': '2-dars. Om qonuni, o‘tkazgich qarshiligi, DC va AC tok farqi',
  'pages': (5, 5),
  'text': 'Elektr tizimi 4 bo‘g‘indan iborat: Generatsiya → Magistral uzatish → Taqsimlash → Iste’mol (50 '
          'Hz). Kuchlanishni oshirish tokni kamaytiradi, isrof esa kuchlanish kvadratiga teskari '
          'proporsional kamayadi. I va II toifa iste’molchilar kamida 2 ta mustaqil manbadan, III toifa esa '
          '1 ta manbadan ta’minlanadi. O‘zini tekshirish savollari: 1. Nega elektr energiyasini '
          'to‘g‘ridan-to‘g‘ri 0,4 kV da uzoq masofaga uzatib bo‘lmaydi? 2. I toifa va II toifa '
          'iste’molchilar o‘rtasidagi asosiy texnik farq nimada? 3. O‘zbekistonda magistral elektr '
          'tarmoqlari qaysi kuchlanish pog‘onalarida ishlaydi? 2-DARS • ELEKTR ZANJIRLARI VA UCH FAZALI '
          'TIZIM Elektr zanjirlari asoslari: DC, AC va uch fazali tizim (Y / Δ) Dars maqsadi: Om va '
          'Joul-Lens qonunlarini takrorlash, doimiy (DC) va o‘zgaruvchan (AC) tok farqini bilish hamda uch '
          'fazali tizimda «yulduz» (Y) va «uchburchak» (Δ) ulanishlarini √3 koeffitsiyenti bilan hisoblashni '
          'o‘rganish. 2.1. Elektr zanjirining poydevor qonunlari Elektr tokini quvurdan oqayotgan suvga '
          'qiyoslash mumkin: kuchlanish (U, Volt) — suv bosimi; tok kuchi (I, Amper) — suv sarfi; qarshilik '
          '(R, Om) — quvurning torligi. Ularning o‘zaro bog‘liqligi barcha elektrotexnikaning poydevori — Om '
          'qonuni bilan ifodalanadi: 2.1-formula. Om qonuni, elektr quvvati va o‘tkazgich qarshiligi 𝐼= 𝑈 𝑅 '
          '𝑃= 𝑈· 𝐼= 𝐼2 · 𝑅 𝑅= 𝜌· 𝑙 𝑆 Bu yerda: ρ — solishtirma qarshilik (mis uchun 0,018–0,020 Ω·mm²/m, '
          'alyuminiy uchun 0,029–0,031 Ω·mm²/m); l — sim uzunligi (m); S — ko‘ndalang kesim yuzasi (mm²). '
          '2.2. Doimiy (DC) va o‘zgaruvchan (AC) tok farqi Doimiy tokda (DC) elektronlar faqat bir '
          'yo‘nalishda (plyusdan minusga) oqadi — batareykalar, akkumulyatorlar va quyosh panellari DC '
          'beradi. O‘zgaruvchan tokda (AC) esa tok yo‘nalishi soniyasiga 50 marta (50 Hz) sinusoida bo‘yicha '
          'o‘zgarib turadi. Nega butun dunyo elektr tarmoqlari AC da ishlaydi? Chunki faqat o‘zgaruvchan tok '
          'kuchlanishini transformator yordamida osongina oshirish va pasaytirish mumkin!',
  'formulas': ['I = U/R', 'P = U·I = I²·R', 'R = ρ·l/S']},
 {'chapter': '2-dars. Uch fazali tizim: Yulduz (Y) va Uchburchak (Δ) ulanish, 2.1-masala',
  'pages': (6, 6),
  'text': '2.3. Uch fazali tizim: nima uchun 220/230 V va 380/400 V? Zamonaviy elektr tarmoqlari bitta emas, '
          'balki fazasi bir-biridan 120° ga siljigan uchta faza (L1/A, L2/B, L3/C) hamda bitta nol (N) '
          'simdan iborat. Bu tizim ikkita ulkan ustunlik beradi: (1) sanoat elektr motorlari uchun tabiiy '
          'aylanuvchi magnit maydon yaratadi; (2) bir xil quvvatni uzatish uchun sim sarfini qariyb 25% '
          'tejaydi. YULDUZ (Y) ULANISH A (L1) B (L2) C (L3) N (Nol) U_lin = √3 · U_f (380/220 V); I_lin = '
          'I_f UCHBURCHAK (Δ) ULANISH A (L1) B (L2) C (L3) U_lin = U_f (380 V); I_lin = √3 · I_f 2.1-rasm. '
          'Uch fazali tizimda «yulduz» (Y) va «uchburchak» (Δ) ulanish sxemalari hamda kuchlanish-tok '
          'munosabatlari. Yulduz (Y) ulanishda ixtiyoriy faza bilan nol (N) orasida faza kuchlanishi (Uf = '
          '220/230 V — xonadon rozetkalari), ikkita faza orasida esa liniya kuchlanishi (Ulin = √3 · 220 ≈ '
          '380 V yoki √3 · 230 ≈ 400 V — uch fazali motorlar) hosil bo‘ladi. 2.2-formula. Bir fazali va uch '
          'fazali tarmoqda tok kuchi va aktiv quvvat 𝐼1𝑓= 𝑃 𝑈𝑓· cos𝜑 𝐼3𝑓= 𝑃 √3 · 𝑈lin · cos𝜑 Bu yerda: √3 ≈ '
          '1,732; P — aktiv quvvat (Vt); Uf = 220/230 V; Ulin = 380/400 V (yoki kV da olinsa P kVt da '
          'olinadi). 2.1-amaliy masala. Uch fazali elektr motorning nominal tokini topish Sharti: Nasos '
          'stansiyasidagi uch fazali elektr motorning quvvati P = 15 kVt, liniya kuchlanishi Ulin = 380 V '
          '(0,38 kV), quvvat koeffitsiyenti cos φ = 0,85 va FIKi η = 0,90. Motor tarmoqdan qancha tok (A) '
          'oladi? Yechish: 1. Tarmoqdan olinadigan elektr quvvati: Pel = 15 / 0,90 = 16,67 kVt. 2. Liniya '
          'toki: I3f = 16,67 / (1,732 × 0,38 × 0,85) = 16,67 / 0,559 = 29,8 A. Amaliy natija: Ushbu motor '
          'uchun kamida 32 A yoki 40 A nominal tokli uch fazali avtomatik o‘chirgich tanlanadi. 2.2-amaliy '
          'masala. Bir fazali xonadon yuklamasida tok va kabel qarshiligi',
  'formulas': ['U_lin = √3·U_f', 'I_lin = √3·I_f', 'I_1f = P/(U_f·cos φ)', 'I_3f = P/(√3·U_lin·cos φ)']},
 {'chapter': '2-dars. Bir fazali kabel qarshiligi (2.2-masala) va 3-dars kirish: P, Q, S quvvatlar',
  'pages': (7, 7),
  'text': 'Sharti: 230 V rozetkaga 4,6 kVt quvvatli elektr plita (cos φ = 1) ulangan. (1) Tok kuchini '
          'toping. (2) 25 metr uzunlikdagi 2,5 mm² mis kabelning (borish+qaytish = 50 m, ρ = 0,018 Ω·mm²/m) '
          'qarshiligi qancha? Yechish: 1. Tok kuchi: I = 4 600 / 230 = 20,0 A (25 A avtomat kerak). 2. Kabel '
          'qarshiligi: R = 0,018 × 50 / 2,5 = 0,36 Ω (kuchlanish tushishi ΔU = 20 × 0,36 = 7,2 V, ya’ni '
          '3,1%). 2-dars bo‘yicha esda tuting AC tok transformatsiya qilish osonligi tufayli butun elektr '
          'tarmog‘ining asosini tashkil qiladi. Yulduz (Y) ulanishda liniya kuchlanishi faza kuchlanishidan '
          '√3 ≈ 1,732 baravar katta (380/220 V). Uch fazali tok formulasida √3 ni unutmaslik har bir elektr '
          'muhandisining birinchi qoidasidir. O‘zini tekshirish savollari: 1. Agar faza kuchlanishi 230 V '
          'bo‘lsa, ikki faza orasidagi liniya kuchlanishi necha Volt bo‘ladi? 2. Nega uch fazali tizimda '
          'barcha yuklamalarni uchta fazaga teng taqsimlash (simmetriya) muhim? 3. Bir xil kesimdagi '
          'alyuminiy simning qarshiligi mis simnikidan taxminan necha baravar katta? 3-DARS • QUVVAT '
          'UCHBURCHAGI VA REAKTIV BALANS Aktiv, reaktiv va to‘la quvvat: quvvat uchburchagi va reaktiv '
          'balans Dars maqsadi: Aktiv (P), reaktiv (Q) va to‘la (S) quvvatlarning fizik ma’nosini, quvvat '
          'uchburchagini hamda NavDKTU ETT (2026) bo‘yicha tarmoqning reaktiv quvvat balansini hisoblashni '
          'o‘rganish. 3.1. O‘zgaruvchan tokda quvvatning 3 turi Doimiy tokda faqat bitta quvvat (P = U · I) '
          'mavjud. O‘zgaruvchan tokda esa elektr motorlar va transformatorlar magnit maydon yaratishi '
          'kerakligi sababli uchta quvvat tushunchasi kiritiladi: Aktiv quvvat (P, kVt / MVt): Haqiqiy '
          'foydali ish bajaradigan quvvat (yorug‘lik, issiqlik, valning aylanishi). Hisoblagich aynan shuni '
          '(kVt·soat) hisoblaydi. Reaktiv quvvat (Q, kVAr / MVAr): Motor va transformator o‘ramlarida magnit '
          'maydon yaratib, manba bilan iste’molchi o‘rtasida «borib-kelib» turadigan quvvat. U foydali ish '
          'qilmaydi, lekin sim va transformatorni qo‘shimcha tok bilan yuklaydi. To‘la quvvat (S, kVA / '
          'MVA): Aktiv va reaktiv quvvatning vektor yig‘indisi. Transformator va generatorlar aynan to‘la '
          'quvvat (kVA/MVA) bo‘yicha tanlanadi!',
  'formulas': ['ΔU = I·R', 'P = U·I·cos φ']},
 {'chapter': '3-dars. Quvvat uchburchagi, kondensator quvvati Q_k va reaktiv balans (NavDKTU ETT)',
  'pages': (8, 8),
  'text': '3.1-rasm. Quvvat uchburchagi: kondensator batareyasi (Q_k) yordamida cos φ ni 0,75 dan 0,95 ga '
          'ko‘tarish to‘la quvvat S ni 21% qisqartiradi. 3.1-formula. Quvvat uchburchagi va kondensator '
          'batareyasi quvvati (Q_k) 𝑆= √𝑃2 + 𝑄2 𝑄= 𝑃· tan𝜑 𝑄𝑘= 𝑃· (tan𝜑1 −tan𝜑2 ) Bu yerda: tan φ1 — '
          'kompensatsiyadan oldingi, tan φ2 — maqsadli (masalan, cos φ2 = 0,95 da tan φ2 = 0,329) burchak '
          'tangensi. 3.2. Tarmoqning reaktiv quvvat balansi (NavDKTU ETT uslubiyoti) Tuman elektr tarmog‘ini '
          'loyihalashda (NavDKTU ETT, 2026) tarmoqda reaktiv quvvat yetishmovchiligi yuzaga kelmasligi uchun '
          'reaktiv quvvat balansi tekshiriladi: generatorlar beradigan reaktiv quvvat (ΣQG) hamda '
          'kondensator batareyalari quvvati (ΣQkq) yig‘indisi iste’molchilar yuklamasi (ΣQyuk), '
          'transformator va liniya isroflari (ΔQtr + ΔQlin) hamda 5–10% zaxira yig‘indisini qoplashi shart: '
          '3.2-formula. Tuman elektr tarmog‘ining reaktiv quvvat balansi ∑𝑄𝐺+ ∑𝑄kq ≥∑𝑄yuk + ∑𝛥𝑄tr + ∑𝛥𝑄lin + '
          '𝑄zax Agar generatorlar quvvati yetishmasa, yetishmagan qism nimstansiyalarda kondensator '
          'batareyalari (UKRM / BSK) o‘rnatish orqali qoplanadi. 3.1-amaliy masala. Zavodda cos φ ni 0,75 '
          'dan 0,95 ga ko‘tarish Sharti: Zavodning aktiv yuklamasi P = 400 kVt, hozirgi quvvat '
          'koeffitsiyenti cos φ1 = 0,75 (tan φ1 = 0,882). Uni cos φ2 = 0,95 (tan φ2 = 0,329) ga ko‘tarish '
          'uchun qancha quvvatli kondensator',
  'formulas': ['S = √(P² + Q²)',
               'Q = P·tan φ',
               'Q_k = P·(tan φ₁ − tan φ₂)',
               'ΣQ_G + ΣQ_kq ≥ ΣQ_yuk + ΣΔQ_tr + ΣΔQ_lin + Q_zax']},
 {'chapter': '3-dars. UKRM hisobi (3.1-masala) va tuman tarmog‘i P, Q, S yig‘indisi (3.2-masala)',
  'pages': (9, 9),
  'text': 'qurilmasi (Qk) kerak va to‘la quvvat S qanchaga kamayadi? Yechish: 1. Zarur kondensator quvvati: '
          'Qk = 400 × (0,882 − 0,329) = 400 × 0,553 = 221,2 kVAr (standart 225 yoki 250 kVAr UKRM '
          'tanlanadi). 2. Oldingi to‘la quvvat: S1 = 400 / 0,75 = 533,3 kVA. 3. Yangi to‘la quvvat: S2 = 400 '
          '/ 0,95 = 421,1 kVA (transformator 112 kVA ga yengillashdi!). 3.2-amaliy masala. Tuman tarmog‘i '
          'yuklamasining umumiy P, Q, S qiymatlari Sharti: Tuman tarmog‘ida 3 ta nimstansiya bor: (1) P1 = '
          '12 MVt, cos φ1 = 0,85 (tan φ = 0,62); (2) P2 = 8 MVt, cos φ2 = 0,90 (tan φ = 0,484); (3) P3 = 10 '
          'MVt, cos φ3 = 0,80 (tan φ = 0,75). Umumiy yuklamaning P, Q, S qiymatlarini toping. Yechish: 1. ΣP '
          '= 12 + 8 + 10 = 30,0 MVt. 2. ΣQ = 12×0,62 + 8×0,484 + 10×0,75 = 7,44 + 3,87 + 7,50 = 18,81 MVAr. '
          '3. ΣS = √(30² + 18,81²) = √(900 + 353,8) = 35,41 MVA (o‘rtacha cos φ = 30 / 35,41 = 0,847). '
          '3-dars bo‘yicha esda tuting Aktiv quvvat P (kVt) — foydali ish; Reaktiv quvvat Q (kVAr) — magnit '
          'maydon; To‘la quvvat S (kVA) — uskunaning umumiy yuklamasi. Kondensator batareyasi (UKRM) reaktiv '
          'quvvatni iste’molchi yonida ishlab chiqarib, tarmoq tokini va isrofini kamaytiradi. Reaktiv '
          'quvvat yetishmovchiligi tarmoqda kuchlanishning keskin pasayib ketishiga olib keladi. O‘zini '
          'tekshirish savollari: 1. Nega transformator quvvati kVt da emas, balki kVA (MVA) da belgilanadi? '
          '2. Elektr isitkich (TEN) uchun reaktiv quvvat Q nechaga teng? 3. cos φ ni 0,80 dan 0,95 ga '
          'ko‘tarish liniyadagi quvvat isrofiga qanday ta’sir qiladi? 4-DARS • STANSIYALAR VA TARMOQ '
          'SXEMALARI',
  'formulas': ['Q_k = P·(tan φ₁ − tan φ₂)', 'ΣS = √((ΣP)² + (ΣQ)²)']},
 {'chapter': '4-dars. Elektr stansiyalari turlari (IES/BGQ, GES, QES/ShES+BESS) va sutkalik yuklama',
  'pages': (10, 10),
  'text': 'Elektr stansiyalari va elektr tarmoqlari konfiguratsiyalari Dars maqsadi: Elektr stansiyalarining '
          'asosiy turlarini, sutkalik yuklama grafigini tahlil qilishni hamda radial, magistral va '
          'halqasimon elektr tarmog‘i sxemalarining afzallik va kamchiliklarini farqlashni o‘rganish. 4.1. '
          'Elektr stansiyalarining turlari va O‘zbekiston energetikasidagi roli O‘zbekiston energetika '
          'tizimida elektr energiyasi bir necha turdagi stansiyalarda ishlab chiqariladi va ularning har '
          'biri sutkalik yuklama grafigida o‘z vazifasini bajaradi: Issiqlik elektr stansiyalari (IES / '
          'BGQ): Tabiiy gaz va ko‘mir yoqib ishlaydi; tizimning asosiy (bazaviy) yuklamasini ko‘taradi. '
          'Zamonaviy bug‘-gaz qurilmalari (BGQ) 55–60% FIK bilan ishlaydi. Gidroelektr stansiyalari (GES): '
          'Suv oqimi energiyasidan foydalanadi. 1–2 daqiqada ishga tushib, kechki pik (eng yuqori) yuklamani '
          'qoplashda bebaho rol o‘ynaydi. Quyosh (QES) va shamol (ShES) stansiyalari: Yoqilg‘isiz, ekologik '
          'toza energiya beradi; kunning yorug‘ va shamolli soatlarida tarmoqqa quvvat uzatadi va BESS '
          '(akkumulyator) bilan birga barqarorlashtiriladi. 4.2. Sutkalik yuklama grafigi (P_max, P_o‘rt, '
          'P_min) Aholi va korxonalar elektrni sutka davomida bir tekis iste’mol qilmaydi: tungi 02:00–05:00 '
          'da eng kam (Pmin), kechki 18:00–21:00 da esa eng ko‘p (Pmax) bo‘ladi. Tarmoq uskunalari '
          '(transformator, simlar) aynan maksimal yuklama (Pmax) ga mo‘ljallab loyihalanadi.',
  'formulas': ['P_max', 'P_o‘rt', 'P_min']},
 {'chapter': '4-dars. 24 soatlik yuklama grafigi va tarmoq konfiguratsiyalari (Radial, Magistral, Halqa)',
  'pages': (11, 11),
  'text': '4.1-rasm. Tuman nimstansiyasining tipik 24 soatlik yuklama grafigi: tungi minimum, kunduzgi plato '
          'va kechki pik. 4.3. Elektr tarmoqlari konfiguratsiyalari (sxemalari) NavDKTU ETT (2026) kurs '
          'loyihasida eng mas’uliyatli bosqich — iste’molchilarni manbaga ulashning eng maqbul sxemasini '
          'tanlashdir. Asosiy uchta sxema mavjud: Sxema turi Tuzilishi Afzalligi Kamchiligi Radial '
          '(nursimon) Har bir nimstansiyaga manbadan alohida liniya boradi. Oddiy, rele himoyasi oson, '
          'boshqarish qulay. Bir zanjirli bo‘lsa ishonchliligi past (II/I toifa uchun 2 zanjir kerak). '
          'Magistral Bitta umumiy liniyaga bir nechta nimstansiya ketma-ket ulanadi. Liniya uzunligi va '
          'kapital xarajat kam. Bosh qismda avariya bo‘lsa barcha keyingi iste’molchilar o‘chadi. Halqasimon '
          '(yopiq) Nimstansiyalar manba bilan ikki tomondan yopiq halqaga ulanadi. Yuqori ishonchlilik (har '
          'qanday uchastka uzilsa ham zaxira bor), kam isrof. Rele himoyasi murakkabroq, qisqa tutashuv toki '
          'yuqoriroq.',
  'formulas': []},
 {'chapter': '4-dars. Yuklama to‘ldirish koeffitsiyenti, T_max va Still formulasi (4.1–4.2 masalalar)',
  'pages': (12, 12),
  'text': '4.1-formula. Yuklama grafigini to‘ldirish koeffitsiyenti va maksimal yuklama soati (T_max) 𝑘to‘l '
          '= 𝑃o‘rt 𝑃max 𝑇max = 𝑊yil 𝑃max Bu yerda: Wyil — yillik elektr iste’moli (MVt·soat); Tmax — '
          'maksimal yuklamadan foydalanish vaqti (soat/yil, odatda 3 500–6 500 soat). 4.1-amaliy masala. '
          'Yuklama grafigi ko‘rsatkichlarini hisoblash Sharti: 4.1-rasmdagi nimstansiyada Pmax = 27,5 MVt, '
          'sutkalik o‘rtacha yuklama Po‘rt = 19,2 MVt. (1) To‘ldirish koeffitsiyentini toping. (2) Bir '
          'sutkada va bir yilda (365 kun) qancha elektr energiyasi uzatiladi? Yechish: 1. To‘ldirish '
          'koeffitsiyenti: kto‘l = 19,2 / 27,5 = 0,698 (69,8%). 2. Sutkalik energiya: Wsut = 19,2 MVt × 24 '
          'soat = 460,8 MVt·soat/sutka. 3. Yillik energiya (taxminiy): 460,8 × 365 = 168 192 MVt·soat/yil '
          '(Tmax = 168 192 / 27,5 = 6 116 soat/yil). 4.2-amaliy masala. Tarmoq nominal kuchlanishini tanlash '
          '(Still formulasi) Sharti: 25 MVt quvvatni L = 45 km masofaga uzatish kerak. Empirik Still '
          'formulasi Unom = 4,34 · √(L + 16·P) bo‘yicha qaysi standart kuchlanish (35, 110 yoki 220 kV) '
          'tanlanadi? Yechish: 1. Unom = 4,34 × √(45 + 16 × 25) = 4,34 × √(445) = 4,34 × 21,1 = 91,6 kV. 2. '
          'Eng yaqin standart pog‘ona — 110 kV tanlanadi! 4-dars bo‘yicha esda tuting IES bazaviy yuklamani, '
          'GES tez pik yuklamani, QES/ShES esa kunduzgi/shamolli ekologik generatsiyani ta’minlaydi. I va II '
          'toifa iste’molchilar uchun ikki zanjirli radial yoki halqasimon (yopiq) sxema tanlanadi. Still '
          'formulasi uzatilayotgan quvvat (P) va masofa (L) bo‘yicha optimal nominal kuchlanishni tez '
          'aniqlaydi. O‘zini tekshirish savollari: 1. Nega GES lar kechki pik yuklamani qoplashda IES lardan '
          'qulayroq? 2. Halqasimon tarmoqning bitta uchastkasida avariya sodir bo‘lsa, iste’molchilar qanday '
          'ta’minlanadi? 3. Yuklama grafigi to‘ldirish koeffitsiyenti 1,0 ga yaqinlashishi nimani anglatadi?',
  'formulas': ['k_to‘l = P_o‘rt / P_max', 'T_max = W_yil / P_max', 'U_nom = 4,34·√(L + 16·P)']},
 {'chapter': '5-dars. Kuch transformatorlari ishlash prinsipi, k_tr, N−1 sharti va pasport parametrlari',
  'pages': (13, 13),
  'text': '5-DARS • KUCH TRANSFORMATORLARI VA NIMSTANSIYALAR Kuch transformatorlari va nimstansiyalarni '
          'tanlash Dars maqsadi: Transformatorning ishlash prinsipini, asosiy pasport parametrlarini (S_nom, '
          'u_k%, ΔP_0, ΔP_q) bilish hamda 1 va 2 transformatorli nimstansiyalarda nominal quvvatni avariya '
          'sharti bo‘yicha to‘g‘ri tanlashni o‘rganish. 5.1. Transformator qanday ishlaydi? Kuch '
          'transformatori — bu harakatlanuvchi qismlari bo‘lmagan, elektromagnit induksiya qonuni asosida '
          'o‘zgaruvchan tok kuchlanishini bir pog‘onadan ikkinchisiga (chastotani 50 Hz da saqlagan holda) '
          'o‘zgartiradigan qurilmadir. U elektrotexnik po‘lat o‘zak va ikkita (birlamchi W1 va ikkilamchi '
          'W2) chulg‘amdan iborat. Zamonaviy moyli kuch transformatorlarining FIKi juda yuqori — 98,5–99,5% '
          'ga yetadi. 5.1-formula. Transformatsiya koeffitsiyenti va 2 transformatorli nimstansiya quvvati '
          '𝑘tr = 𝑈1 𝑈2 = 𝑊1 𝑊2 = 𝐼2 𝐼1 𝑆nom ≥𝑆max 𝑘av (𝑘av = 1,4) 2 transformatorli nimstansiyada bitta '
          'transformator ishdan chiqqanda, ikkinchisi avariya rejimida 40% gacha o‘ta yuklanish bilan (kav = '
          '1,4) sutkasiga 6 soatgacha butun yuklamani ko‘tara olishi kerak! 5.2. Transformator pasportidagi '
          '4 ta muhim ko‘rsatkich 1. Nominal quvvat (Snom, kVA / MVA): Standart qator: 100, 160, 250, 400, '
          '630, 1000, 1600, 2500 kVA; yuqori kuchlanishda (35–110 kV): 6,3; 10; 16; 25; 40; 63 MVA. 2. Salt '
          'yurish isrofi (ΔP0, kVt): Transformator tarmoqqa ulangan zahoti (hatto yuklama nol bo‘lsa ham) '
          'po‘lat o‘zakda doimiy yo‘qoladigan quvvat. 3. Qisqa tutashuv isrofi (ΔPq, kVt): Nominal yuklamada '
          'mis/alyuminiy chulg‘amlar qizishiga ketadigan quvvat isrofi (yuklama kvadratiga proporsional '
          'o‘zgaradi). 4. Qisqa tutashuv kuchlanishi (uk, %): Transformatorning ichki induktiv qarshiligini '
          'belgilaydi (odatda 0,4 kV da 4,5–6%, 110 kV da 10,5%). Qisqa tutashuv tokini cheklash uchun '
          'muhim! Transformator turi S_nom ΔP_0 (kVt) ΔP_q (kVt) u_k (%) TMG-400/10 (10/0,4 kV) 400 kVA 0,85 '
          '5,5 4,5% TMG-1000/10 (10/0,4 kV) 1 000 kVA 1,55 10,8 5,5% TDN-10000/110 (110/10 kV) 10 MVA 14,0 '
          '60,0 10,5%',
  'formulas': ['k_tr = U₁/U₂ = W₁/W₂ = I₂/I₁', 'S_nom ≥ S_max / 1,4']},
 {'chapter': '5-dars. 110/10 kV va 10/0,4 kV transformator tanlash (5.1–5.2 amaliy masalalar)',
  'pages': (14, 14),
  'text': 'Transformator turi S_nom ΔP_0 (kVt) ΔP_q (kVt) u_k (%) TDN-16000/110 (110/10 kV) 16 MVA 19,0 85,0 '
          '10,5% TRDN-25000/110 (110/10 kV) 25 MVA 27,0 120,0 10,5% 5.3. Nimstansiyada 1 ta yoki 2 ta '
          'transformator? NavDKTU ETT (2026) va PUE qoidalariga muvofiq: I va II toifa iste’molchilarni '
          'ta’minlovchi nimstansiyalarda albatta 2 ta bir xil quvvatli transformator o‘rnatiladi. Normal '
          'rejimda har bir transformator taxminan 50–70% yuklanish bilan (eng yuqori FIK zonasida!) '
          'ishlaydi. Faqat III toifa iste’molchilar uchun 1 ta transformatorga ruxsat beriladi. 5.1-amaliy '
          'masala. 110/10 kV nimstansiya uchun transformatorlar soni va quvvatini tanlash Sharti: II toifa '
          'iste’molchilarni ta’minlovchi nimstansiyaning maksimal to‘la yuklamasi Smax = 21,5 MVA. '
          'Transformatorlar sonini, standart quvvatini va normal/avariya yuklanish koeffitsiyentlarini '
          'aniqlang. Yechish: 1. II toifa bo‘lgani uchun 2 ta transformator (n = 2) olinadi. 2. Avariya '
          'sharti bo‘yicha minimal quvvat: Snom ≥ 21,5 / 1,4 = 15,36 MVA. 3. Standart qatordan eng yaqin '
          'katta quvvat — 2 × TDN-16000/110 (2 × 16 MVA) tanlanadi. 4. Yuklanish tekshiruvi: normal rejimda '
          'knorm = 21,5 / (2 × 16) = 0,67 (67%); avariya rejimida kav = 21,5 / 16 = 1,34 ≤ 1,40 — talab '
          'to‘liq bajarildi! 5.2-amaliy masala. 10/0,4 kV transformatorning yuqori va past tomon nominal '
          'toklari Sharti: TMG-1000/10 (1 000 kVA, 10 / 0,4 kV) transformatorining 10 kV va 0,4 kV '
          'tomonlaridagi nominal toklarini toping. Yechish: 1. 10 kV tomoni: I1 = 1 000 / (1,732 × 10) = '
          '57,7 A. 2. 0,4 kV tomoni: I2 = 1 000 / (1,732 × 0,4) = 1 443,4 A (25 baravar katta — shuning '
          'uchun past tomon shinalari juda qalin bo‘ladi!). 5-dars bo‘yicha esda tuting Kuch transformatori '
          'faqat o‘zgaruvchan tokda ishlaydi va 98,5–99,5% FIKga ega.',
  'formulas': ['k_norm = S_max/(2·S_nom)', 'k_av = S_max/S_nom ≤ 1,4', 'I = S/(√3·U)']},
 {'chapter': '6-dars. Havo (EUL/AS) va kabel (KL/XLPE) liniyalari, kesim tanlashning 4 oltin sharti',
  'pages': (15, 15),
  'text': 'I va II toifa nimstansiyalarda 2 ta transformator o‘rnatiladi va S_nom ≥ S_max / 1,4 sharti '
          'tekshiriladi. ΔP_0 — doimiy (po‘lat) isrof, ΔP_q — yuklamaga bog‘liq (chulg‘am) isrofidir. O‘zini '
          'tekshirish savollari: 1. Nega transformatorni doimiy tok (DC) manbaiga ulab bo‘lmaydi? 2. 2 × 10 '
          'MVA transformatorli nimstansiya avariya rejimida maksimal qancha MVA yuklamani ko‘tara oladi? 3. '
          'Transformatorning salt yurish isrofi (ΔP_0) yuklama o‘zgarganda o‘zgaradimi? 6-DARS • HAVO VA '
          'KABEL LINIYALARI Elektr uzatish liniyalari (havo va kabel) va sim kesimini tanlash Dars maqsadi: '
          'Havo (EUL) va kabel liniyalarining tuzilishini, AS markali simlar va XLPE kabellarni bilish hamda '
          'sim kesimini iqtisodiy tok zichligi, qizish toki va tojlanish shartlari bo‘yicha tanlashni '
          'o‘rganish. 6.1. Havo liniyalari (EUL) va kabel liniyalari (KL) Elektr energiyasini uzatish uchun '
          'ikki xil liniya qo‘llaniladi: (1) Havo elektr uzatish liniyalari (EUL / VL) — tayanch (opora), '
          'izolyator va yalang‘och po‘lat-alyuminiy (AS — alyuminiy-stal) simlardan iborat. Qurilishi arzon, '
          'ta’mirlash oson, magistral va tuman tarmoqlarida asosiy vosita. (2) Kabel liniyalari (KL) — yer '
          'ostiga yotqiziladigan, izolyatsiyalangan (zamonaviy tikilgan polietilen — XLPE) mis yoki '
          'alyuminiy kabellar. Shahar ichida va zavod hududida qo‘llaniladi; narxi EUL dan 2–4 baravar '
          'qimmat, lekin ob-havodan himoyalangan. 6.2. Sim kesimini tanlashning 4 ta oltin sharti (PUE va '
          'NavDKTU ETT) Liniya simi haddan tashqari ingichka olinsa qizib erib ketadi va katta isrof beradi; '
          'haddan tashqari yo‘g‘on olinsa esa metall va tayanch xarajati oshib ketadi. Shu sababli PUE '
          'bo‘yicha sim kesimi (F, mm²) 4 bosqichda tanlanadi va tekshiriladi: 1. Iqtisodiy tok zichligi '
          'bo‘yicha tanlash (Fiqt): 35 kV va undan yuqori liniyalarda kapital xarajat va yillik isrof '
          'muvozanatini ta’minlaydi. 2. Ruxsat etilgan qizish toki bo‘yicha tekshirish (Iav ≤ Irux): Eng '
          'og‘ir (avariya) rejimda ham sim harorati ruxsat etilgan chegaradan (AS simlarda +70 °C) '
          'oshmasligi shart. 3. Tojlanish (korona) sharti bo‘yicha tekshirish: 110 kV va undan yuqori '
          'liniyalarda sim ingichka bo‘lsa, atrofida havo ionlashib «chirsillaydi» va energiya isrof '
          'bo‘ladi. PUE minimal kesimlari: 110 kV ≥ AS-70, 220 kV ≥ AS-240. 4. Kuchlanish yo‘qotilishi '
          'bo‘yicha tekshirish (ΔU%): 7-darsda batafsil ko‘riladi.',
  'formulas': ['I_av ≤ I_rux', '110 kV ≥ AS-70', '220 kV ≥ AS-240']},
 {'chapter': '6-dars. Iqtisodiy tok zichligi, AS simlar jadvali va 6.1–6.2 amaliy masalalar',
  'pages': (16, 16),
  'text': '6.1-formula. Liniya ishchi toki va iqtisodiy sim kesimi 𝐼norm = 𝑆max 𝑛· √3 · 𝑈nom 𝐹iqt = 𝐼norm '
          '𝑗iqt Bu yerda: n — zanjirlar soni (1 yoki 2); jiqt — iqtisodiy tok zichligi (A/mm²): yalang‘och '
          'alyuminiy/AS simlar uchun Tmax = 3000–5000 soatda 1,1 A/mm², Tmax > 5000 soatda 1,0 A/mm² (PUE). '
          'AS sim markasi r₀ (Ω/km) x₀ (Ω/km, 110 kV) I_rux (A, +25 °C) Qo‘llanilishi AS-70/11 0,428 0,432 '
          '265 A 35–110 kV (min.) AS-95/16 0,306 0,423 330 A 35–110 kV AS-120/19 0,244 0,415 390 A 110 kV '
          '(eng keng) AS-150/24 0,194 0,409 450 A 110 kV AS-240/32 0,121 0,394 605 A 110–220 kV 6.1-amaliy '
          'masala. 110 kV ikki zanjirli havo liniyasi uchun AS sim tanlash Sharti: 110 kV ikki zanjirli (n = '
          '2) liniya orqali Smax = 38 MVA quvvat uzatiladi (Tmax = 4 800 soat/yil, jiqt = 1,1 A/mm²). Sim '
          'markasini tanlang va avariya qizish toki hamda tojlanish shartidan tekshiring. Yechish: 1. Normal '
          'tok (1 zanjirda): Inorm = 38 000 / (2 × 1,732 × 110) = 99,7 A. 2. Iqtisodiy kesim: Fiqt = 99,7 / '
          '1,1 = 90,6 mm² → standart AS-95/16 tanlanadi. 3. Avariya toki (1 zanjir uzilganda): Iav = 2 × '
          '99,7 = 199,4 A ≤ 330 A (Irux) — qizishdan o‘tdi! 4. Tojlanish sharti (110 kV): 95 mm² ≥ 70 mm² — '
          'o‘tdi! Javob: 2 × AS-95/16. 6.2-amaliy masala. 40 km uzunlikdagi AS-120 liniyaning to‘la '
          'qarshiligi Sharti: 110 kV bir zanjirli L = 40 km uzunlikdagi AS-120/19 liniyaning aktiv (R) va '
          'induktiv (X) qarshiligini toping (yuqoridagi jadvaldan). Yechish: 1. Aktiv qarshilik: R = r0 · L '
          '= 0,244 × 40 = 9,76 Ω. 2. Induktiv qarshilik: X = x0 · L = 0,415 × 40 = 16,60 Ω (ikki zanjirli '
          'bo‘lsa ikkalasi ham 2 ga bo‘linadi). 6-dars bo‘yicha esda tuting',
  'formulas': ['I_norm = S_max/(n·√3·U_nom)', 'F_iqt = I_norm / j_iqt', 'R = r₀·L', 'X = x₀·L']},
 {'chapter': '7-dars. Kuchlanish yo‘qotilishi formulasi (ΔU, ΔU%) va GOST 32144-2013 me’yorlari',
  'pages': (17, 17),
  'text': 'AS simlarda alyuminiy tokni o‘tkazadi, ichidagi po‘lat o‘zak esa mexanik mustahkamlikni '
          'ta’minlaydi. Sim kesimi avval iqtisodiy tok zichligidan (j_iqt) tanlanadi, so‘ngra avariya '
          'qizishi (I_av ≤ I_rux) va tojlanishdan tekshiriladi. 110 kV da minimal kesim AS-70, 220 kV da esa '
          'AS-240 dan kichik bo‘lmasligi kerak. O‘zini tekshirish savollari: 1. AS-120/19 belgisidagi 120 va '
          '19 raqamlari nimani anglatadi? 2. Nega yuqori kuchlanishli havo liniyalarida mis emas, balki '
          'po‘lat-alyuminiy (AS) sim ishlatiladi? 3. Ikki zanjirli liniyadan bitta zanjir uzilsa, qolgan '
          'zanjirdagi tok necha baravar ortadi? 7-DARS • KUCHLANISH YO‘QOTILISHI VA ROSTLASH Kuchlanish '
          'yo‘qotilishi, elektr sifati va kuchlanishni rostlash Dars maqsadi: Elektr liniyasidagi kuchlanish '
          'yo‘qotilishini (ΔU%) hisoblash, GOST 32144-2013 bo‘yicha ruxsat etilgan kuchlanish og‘ishlarini '
          'bilish hamda transformatorda kuchlanishni rostlash usullarini (RPN va PBV) o‘rganish. 7.1. Nega '
          'liniya oxirida kuchlanish pasayib ketadi? Elektr toki liniyaning aktiv (R) va induktiv (X) '
          'qarshiligidan o‘tganda kuchlanishning bir qismi yo‘qoladi — xuddi uzun suv quvurining oxirida '
          'bosim pasayib qolgani kabi. Natijada manbada 230 V bo‘lgan kuchlanish tarmoq oxiridagi xonadonga '
          '195–200 V bo‘lib yetib borishi mumkin. Past kuchlanishda chiroqlar xiralashadi, elektr motorlar '
          'qiziydi va muzlatkich kompressorlari ishdan chiqadi. 7.1-formula. Uch fazali liniyada kuchlanish '
          'yo‘qotilishi (ΔU va ΔU%) 𝛥𝑈= 𝑃· 𝑅+ 𝑄· 𝑋 𝑈nom 𝛥𝑈% = 𝑃· 𝑅+ 𝑄· 𝑋 𝑈nom 2 · 100% Birliklar mosligi: P '
          '(MVt), Q (MVAr), R va X (Ω), Unom (kV) bo‘lganda ΔU to‘g‘ridan-to‘g‘ri kV da chiqadi! 7.2. Elektr '
          'energiyasi sifati me’yorlari (GOST 32144-2013) O‘zbekistonda amaldagi GOST 32144-2013 standartiga '
          'ko‘ra iste’molchi kirishidagi kuchlanish og‘ishi va chastota qat’iy chegaralangan: Sifat '
          'ko‘rsatkichi Normal ruxsat etilgan chegara Cheklangan / Avariya chegarasi Kuchlanish og‘ishi (0,4 '
          'kV) ±5% (220 V da 209–231 V) ±10% (198–242 V, qisqa muddat) Yuqori kuchlanish (110 kV) Normal '
          'rejimda ≤ 5–10% isrof Avariya rejimida ≤ 15%',
  'formulas': ['ΔU = (P·R + Q·X)/U_nom', 'ΔU% = (P·R + Q·X)/U_nom² · 100%']},
 {'chapter': '7-dars. Kuchlanishni rostlash (RPN, PBV, UKRM) va 7.1–7.2 amaliy masalalar',
  'pages': (18, 18),
  'text': 'Sifat ko‘rsatkichi Normal ruxsat etilgan chegara Cheklangan / Avariya chegarasi Chastota og‘ishi '
          '(50 Hz) ±0,2 Hz (95% vaqt davomida) ±0,4 Hz (100% vaqt davomida) 7.3. Kuchlanishni rostlashning '
          'asosiy usullari Kuchlanishni me’yorida ushlab turish uchun elektr tarmoqlarida uchta asosiy '
          'vosita qo‘llaniladi: 1. RPN (Yuklama ostida kuchlanishni rostlash): 35–110 kV li kuch '
          'transformatorlariga o‘rnatiladi. Elektrni o‘chirmasdan turib avtomatik ravishda chulg‘am '
          'o‘ramlari sonini ±9 × 1,78% (jami ±16%) oralig‘ida o‘zgartirib, iste’molchi kuchlanishini kun-tun '
          'barqaror ushlab turadi! 2. PBV (Qo‘zg‘atishsiz almashtirish): 10/0,4 kV li kichik '
          'transformatorlarda bo‘ladi. Faqat transformatorni tarmoqdan o‘chirgandan keyin qo‘lda ±2 × 2,5% '
          '(±5%) ga (masalan, qishki/yozgi mavsumga) sozlanadi. 3. Reaktiv quvvat kompensatsiyasi (UKRM): '
          '7.1-formuladan ko‘rinib turibdiki, Q ni kamaytirish Q · X qo‘shiluvchisini qisqartirib, liniya '
          'oxiridagi kuchlanishni bevosita ko‘taradi. 7.1-amaliy masala. 110 kV liniyada kuchlanish '
          'yo‘qotilishini hisoblash Sharti: 6.2-masaladagi 40 km uzunlikdagi 110 kV bir zanjirli AS-120 '
          'liniya (R = 9,76 Ω, X = 16,60 Ω) orqali P = 25 MVt va Q = 15 MVAr quvvat uzatilmoqda. Liniyadagi '
          'kuchlanish yo‘qotilishini (kV va % da) toping. Yechish: 1. ΔU = (25 × 9,76 + 15 × 16,60) / 110 = '
          '(244 + 249) / 110 = 493 / 110 = 4,48 kV. 2. Foizda: ΔU% = (4,48 / 110) × 100% = 4,07% (normal '
          'rejim uchun juda yaxshi ko‘rsatkich!). 7.2-amaliy masala. RPN pog‘onasini tanlash Sharti: 110/10 '
          'kV nimstansiya kirishiga yuqoridagi liniya orqali 115 − 4,48 = 110,5 kV kuchlanish kelmoqda '
          '(nominal 115 kV shoxobchada 10,5 kV chiqishi kerak). Transformatorning RPN pog‘onasi 1,78% (≈2,05 '
          'kV). Kechki pikda shinalarda kuchlanishni 10,5 kV da ushlab turish uchun RPN qaysi pog‘onaga '
          'o‘tkaziladi? Yechish: 1. Kuchlanish farqi: 110,5 − 115,0 = −4,5 kV. 2. Zarur pog‘ona soni: −4,5 / '
          '2,05 = −2,2 → eng yaqin butun pog‘ona −2 pog‘ona (o‘ramlar kamaytirilib ikkilamchi kuchlanish '
          '3,56% ga ko‘tariladi). 7-dars bo‘yicha esda tuting Kuchlanish yo‘qotilishi ham aktiv (P·R), ham '
          'reaktiv (Q·X) quvvat oqimiga bog‘liq.',
  'formulas': ['RPN: ±9×1,78% = ±16%', 'PBV: ±2×2,5% = ±5%']},
 {'chapter': '8-dars. Elektr tarmoqlarida texnik isroflar va 35/110/220 kV taqqoslanishi',
  'pages': (19, 19),
  'text': 'GOST 32144-2013 bo‘yicha 0,4 kV tarmoqda kuchlanish og‘ishi normal rejimda ±5% dan oshmasligi '
          'kerak. RPN transformatorni o‘chirmasdan avtomatik, PBV esa faqat o‘chirib qo‘lda rostlaydi. '
          'O‘zini tekshirish savollari: 1. Kuchlanish yo‘qotilishini kamaytirish uchun muhandis qaysi 3 ta '
          'parametrga ta’sir qila oladi? 2. RPN va PBV qurilmalari bir-biridan nimasi bilan farq qiladi? 3. '
          'Nega yuqori kuchlanishli liniyalarda Q·X qo‘shiluvchisi ko‘pincha P·R dan katta bo‘ladi? 8-DARS • '
          'QUVVAT VA ENERGIYA ISROFLARI Elektr tarmoqlarida quvvat va energiya isroflarini hisoblash Dars '
          'maqsadi: Havo liniyalari va kuch transformatorlaridagi aktiv hamda reaktiv quvvat isroflarini '
          '(ΔP, ΔQ), shuningdek maksimal isroflar vaqti (τ) yordamida yillik elektr energiyasi isroflarini '
          '(ΔW) hisoblashni o‘rganish. 8.1. Elektr energiyasi uzatishda nima uchun yo‘qoladi? Elektr '
          'energiyasi stansiyadan iste’molchigacha yetib kelguncha uning ma’lum qismi (O‘zbekiston '
          'tarmoqlarida o‘rtacha 10–13%) liniya simlari va transformatorlarni qizdirishga sarflanadi. Bu '
          'texnik isroflar deyiladi. Ularni aniq hisoblash har bir ETT loyihasining (NavDKTU, 2026) va '
          'energiya auditining majburiy qismidir. 8.1-rasm. 20 MVt quvvatni 50 km ga uzatishda tarmoq '
          'kuchlanishini 35 kV dan 110–220 kV ga oshirish isrofni keskin kamaytiradi.',
  'formulas': ['ΔP ∝ 1/U²']},
 {'chapter': '8-dars. Liniya va transformator isroflari, τ vaqti va 8.1–8.2 amaliy masalalar',
  'pages': (20, 20),
  'text': '8.2. Liniya va transformatorlardagi quvvat isroflari Elektr uzatish liniyasidagi aktiv (ΔPlin) va '
          'reaktiv (ΔQlin) quvvat isroflari to‘la quvvat kvadratiga to‘g‘ri, kuchlanish kvadratiga esa '
          'teskari proporsionaldir: 8.1-formula. Liniya va transformatordagi aktiv quvvat isroflari 𝛥𝑃lin = '
          '𝑃2 + 𝑄2 𝑈nom 2 · 𝑅 𝛥𝑃tr = 𝑛· 𝛥𝑃0 + 1 𝑛· 𝛥𝑃𝑞· 𝑆max 𝑆nom 2 Bu yerda: n — parallel ishlayotgan '
          'transformatorlar soni (1 yoki 2); ΔP0 — salt yurish isrofi; ΔPq — qisqa tutashuv isrofi. Liniya '
          'reaktiv isrofi ΔQlin da R o‘rniga X qo‘yiladi. 8.3. Yillik elektr energiyasi isrofi (ΔW) va τ '
          'vaqti Yuqoridagi formulalar faqat eng yuqori (pik) yuklamadagi bir lahzalik quvvat isrofini '
          '(ΔPmax) beradi. Yil davomida yuklama o‘zgarib turgani uchun yillik energiya isrofini topishda '
          'maksimal isroflar vaqti (τ) qo‘llaniladi: 8.2-formula. Maksimal isroflar vaqti (τ) va yillik '
          'energiya isrofi (ΔW) 𝜏= 0,124 + 𝑇max 10000 2 · 8760 𝛥𝑊yil = 𝛥𝑃lin · 𝜏+ 𝑛· 𝛥𝑃0 · 8760 + 𝛥𝑃yuk,tr · '
          '𝜏 E’tibor bering: transformatorning salt yurish isrofi (ΔP0) yil bo‘yi uzluksiz 8 760 soat davom '
          'etadi, yuklama isroflari esa τ soatga ko‘paytiriladi! 8.1-amaliy masala. 110 kV liniyadagi quvvat '
          'va yillik energiya isrofi Sharti: 7.1-masaladagi 40 km 110 kV liniya (R = 9,76 Ω) orqali P = 25 '
          'MVt va Q = 15 MVAr uzatilmoqda (Tmax = 5 000 soat/yil). Liniyaning pik quvvat isrofi va yillik '
          'energiya isrofini toping. Yechish: 1. Aktiv quvvat isrofi: ΔPlin = (25² + 15²) / 110² × 9,76 = '
          '(850 / 12 100) × 9,76 = 0,686 MVt (686 kVt) (ya’ni 2,74%). 2. Maksimal isroflar vaqti: τ = (0,124 '
          '+ 0,500)² × 8 760 = 0,3894 × 8 760 = 3 411 soat/yil. 3. Yillik energiya isrofi: ΔWlin = 0,686 MVt '
          '× 3 411 soat = 2 340 MVt·soat/yil. 8.2-amaliy masala. 2 × 16 MVA nimstansiyada transformator '
          'isroflari Sharti: 2 ta TDN-16000/110 transformator (ΔP0 = 19 kVt, ΔPq = 85 kVt) Smax = 21,5 MVA '
          'yuklama bilan (τ = 3 411 soat) ishlamoqda. Yillik energiya isrofini toping. Yechish: 1. Salt '
          'yurish isrofi: 2 × 19 kVt × 8 760 soat = 332 880 kVt·soat/yil. 2. Yuklama isrofi (pik): (1/2) × '
          '85 × (21,5 / 16)² = 42,5 × 1,806 = 76,7 kVt.',
  'formulas': ['ΔP_lin = (P² + Q²)/U_nom² · R',
               'ΔP_tr = n·ΔP₀ + (1/n)·ΔP_q·(S_max/S_nom)²',
               'τ = (0,124 + T_max/10000)² · 8760',
               'ΔW_yil = ΔP_lin·τ + n·ΔP₀·8760 + ΔP_yuk,tr·τ']},
 {'chapter': '8-dars yakuni va 9-dars kirish: Qisqa tutashuv (K(3), K(2), K(1)) va zarba toki',
  'pages': (21, 21),
  'text': '3. Yuklama energiya isrofi: 76,7 × 3 411 = 261 624 kVt·soat/yil. 4. Jami transformator isrofi: '
          '332,9 + 261,6 = 594,5 MVt·soat/yil. 8-dars bo‘yicha esda tuting Liniya isrofi yuklama kvadratiga '
          'to‘g‘ri, kuchlanish kvadratiga esa teskari proporsionaldir. Transformator salt yurish isrofi '
          '(ΔP_0) yiliga 8 760 soat, yuklama isrofi esa τ soat bo‘yicha hisoblanadi. Isroflarni '
          'kamaytirishning eng samarali usullari: cos φ ni oshirish, sim kesimini kattalashtirish va kam '
          'yuklamada 1 ta transformatorni o‘chirish. O‘zini tekshirish savollari: 1. Nega yillik energiya '
          'isrofini topishda ΔP_max ni 8 760 soatga emas, balki τ ga ko‘paytiramiz? 2. Yuklama 2 baravar '
          'kamaysa, liniyadagi aktiv quvvat isrofi necha baravar kamayadi? 3. Tungi kam yuklamada 2 '
          'transformatorli nimstansiyada bitta transformatorni vaqtincha o‘chirish qaysi isrofni tejaydi? '
          '9-DARS • QISQA TUTASHUV, HIMOYA VA XAVFSIZLIK Qisqa tutashuv toklari, rele himoyasi (RZA) va '
          'elektr xavfsizligi Dars maqsadi: Qisqa tutashuv (QT) turlari va xavfini tushunish, avtomatik '
          'o‘chirgich va rele himoyasining (RZA) ishlash tamoyilini bilish hamda PUE bo‘yicha yerga ulash va '
          'elektr xavfsizligi qoidalarini o‘zlashtirish. 9.1. Qisqa tutashuv (QT) nima va u nima uchun '
          'xavfli? Qisqa tutashuv (QT) — bu izolyatsiya shikastlanishi yoki tasodifiy ulanish tufayli turli '
          'fazalar orasida (yoki faza bilan yer/nol orasida) juda kichik qarshilikli yo‘l paydo bo‘lishidir. '
          'Bunda tok kuchi normal ishchi tokdan 10–50 baravar oshib, minglab Amperga yetadi! Agar QT 0,1–0,5 '
          'soniya ichida uzilmasa, simlar erib yong‘in chiqadi va transformatorlar portlab ketishi mumkin. '
          'Turlari: uch fazali (K(3)) — eng og‘ir simmetrik QT (uskuna tanlashda asosiy hisob); ikki fazali '
          '(K(2)); va eng ko‘p uchraydigan (70–80% holatda) — bir fazali yerga/nolga tutashuv (K(1)). '
          '9.1-formula. Uch fazali qisqa tutashuv toki va zarba toki 𝐼𝑞 ( 3 ) = 𝑈o‘rt √3 · √𝑅𝛴 2 + 𝑋𝛴 2 '
          '𝑖zarb = √ 2 · 𝑘zarb · 𝐼𝑞 ( 3 ) Bu yerda: RΣ, XΣ — manbadan QT nuqtasigacha bo‘lgan umumiy '
          'qarshilik (Ω); kzarb = 1,3–1,8 — zarba koeffitsiyenti (elektrodinamik mustahkamlikni tekshirish '
          'uchun).',
  'formulas': ['I_q^(3) = U_o‘rt/(√3·√(R_Σ² + X_Σ²))', 'i_zarb = √2·k_zarb·I_q^(3)']},
 {'chapter': '9-dars. Rele himoyasi (RZA 4 talabi), o‘chirgichlar, UZO 30 mA, R_PE ≤ 4 Ω va PTB 5 qoidasi',
  'pages': (22, 22),
  'text': '9.2. Rele himoyasi va avtomatika (RZA) hamda o‘chirgichlar Elektr tarmog‘ining «immunitet tizimi» '
          '— bu Rele himoyasi va avtomatika (RZA) hamda avtomatik o‘chirgichlardir. RZA ga 4 ta qat’iy talab '
          'qo‘yiladi: (1) Selektivlik (faqat avariya bo‘lgan uchastkani o‘chirib, sog‘lom qismlarni '
          'qoldirish); (2) Tezkorlik (millisoniyalarda ishlash); (3) Sezgirlik (eng uzoq nuqtadagi kichik QT '
          'ni ham sezish); (4) Ishonchlilik (kerak paytda rad etmaslik, tinch paytda yolg‘on ishlamaslik). '
          'Himoya qurilmasi Kuchlanish darajasi Vazifasi va qo‘llanilishi Avtomatik o‘chirgich (MCB/MCCB) '
          '0,23 / 0,4 kV O‘ta yuklanish (issiq) va qisqa tutashuvdan (magnit) himoya UZO / Difavtomat (RCD) '
          '0,23 / 0,4 kV 30 mA sizish tokida 0,04 soniyada o‘chirib insonni tok urishidan saqlaydi Vakuumli '
          '/ Elegaz (SF₆) o‘chirgich 6–500 kV Yuqori kuchlanishli nimstansiyalarda katta QT tokini yoyi '
          'bilan uzish Tok o‘chirish (MTZ) va Differensial himoya 6–500 kV (RZA) Liniya va '
          'transformatorlarni mikroprotsessorli relelar bilan himoyalash 9.3. Elektr xavfsizligi va yerga '
          'ulash (PUE) Inson tanasi uchun 50 mA (0,05 A) dan yuqori o‘zgaruvchan tok hayot uchun o‘ta '
          'xavflidir. Zamonaviy bino va korxonalarda uchta himoya qalqoni birgalikda ishlaydi: (1) Himoya '
          'yerga ulash (PE) — barcha metall korpuslarni yerga ulash (0,4 kV da PUE me’yori: RPE ≤ 4 Ω); (2) '
          'TN-S / TN-C- S tizimi (alohida ishchi nol N va himoya yerga ulash PE simlari); (3) UZO (30 mA) — '
          'nam xonalar va rozetkalar uchun majburiy! Ta’mirlashda elektr xavfsizligining 5 oltin qoidasi '
          '(PTB) (1) Tarmoqni barcha tomondan o‘chiring va ko‘rinadigan uzilish hosil qiling; (2) Qayta '
          'ulanishdan bloklab, «Ulanmasin! Odamlar ishlamoqda!» plakatini iling; (3) Maxsus indikator bilan '
          'kuchlanish yo‘qligini tekshiring; (4) Ko‘chma yerga ulagich qo‘ying; (5) Ish joyini to‘sib, '
          'xavfsizlik belgisini o‘rnating. 9.1-amaliy masala. 10 kV shinalarda uch fazali qisqa tutashuv '
          'tokini topish Sharti: 110/10 kV nimstansiyaning 10 kV (Uo‘rt = 10,5 kV) shinalarigacha bo‘lgan '
          'umumiy induktiv qarshilik XΣ = 1,15 Ω (RΣ ≈ 0,15 Ω). Uch fazali QT tokini va zarba tokini (kzarb '
          '= 1,8) hisoblang. Yechish:',
  'formulas': ['R_PE ≤ 4 Ω', 'I_UZO = 30 mA (0,04 s)']},
 {'chapter': '9-dars. 10 kV shinalarda QT toki (9.1-masala) va xonadon avtomat/UZO tanlash (9.2-masala)',
  'pages': (23, 23),
  'text': '1. To‘la qarshilik: ZΣ = √(0,15² + 1,15²) = 1,16 Ω. 2. QT toki: Iq(3) = 10,5 / (1,732 × 1,16) = '
          '5,23 kA (5 230 A). 3. Zarba toki: izarb = 1,414 × 1,8 × 5,23 = 13,3 kA → kamida 20 kA uzish '
          'qobiliyatli vakuumli o‘chirgich tanlanadi. 9.2-amaliy masala. Xonadon avtomati va UZO tanlash '
          'Sharti: Hammomdagi 2,2 kVt li elektr suv isitkich (230 V) uchun qaysi avtomatik o‘chirgich va UZO '
          'tanlanadi? Yechish: 1. Ishchi tok: I = 2 200 / 230 = 9,57 A. 2. Tanlov: C16 (16 A) avtomat + 30 '
          'mA (yoki 10 mA) UZO (yoki 16 A / 30 mA difavtomat) hamda 3×2,5 mm² mis kabel (PE simi bilan). '
          '9-dars bo‘yicha esda tuting Qisqa tutashuv toki normal tokdan o‘nlab baravar katta bo‘lib, RZA va '
          'o‘chirgich uni soniyaning ulushida uzishi shart. Selektivlik — faqat nosoz uchastkani uzib, '
          'qolgan iste’molchilarni elektrsiz qoldirmaslik tamoyilidir. 0,4 kV tarmoqlarda yerga ulash '
          'qarshiligi R_PE ≤ 4 Ω va inson himoyasi uchun 30 mA UZO qo‘llaniladi. O‘zini tekshirish '
          'savollari: 1. Oddiy avtomatik o‘chirgich (MCB) va UZO (RCD) o‘rtasidagi asosiy vazifa farqi '
          'nimada? 2. RZA ning selektivlik talabi buzilsa tarmoqda qanday holat yuz beradi? 3. Nega yerga '
          'ulashsiz metall korpusli kir yuvish mashinasi hayot uchun xavfli? 10-DARS • IQTISODIY TAQQOSLASH '
          'VA SMART GRID',
  'formulas': ['Z_Σ = √(R_Σ² + X_Σ²)', 'I_q^(3) = 5,23 kA', 'i_zarb = 13,3 kA']},
 {'chapter': '10-dars. Texnik-iqtisodiy taqqoslash (Z mezoni) va Smart Grid 4 tayanchi (ASKUE, SCADA, IEC '
             '61850)',
  'pages': (24, 24),
  'text': 'Tarmoqni texnik-iqtisodiy taqqoslash, ASKUE va Smart Grid Dars maqsadi: Elektr tarmog‘i '
          'variantlarini keltirilgan yillik xarajatlar (Z) bo‘yicha taqqoslashni (NavDKTU ETT, 2026) hamda '
          'zamonaviy raqamli energetika (ASKUE, SCADA, Smart Grid) tamoyillarini o‘rganish. 10.1. Tarmoq '
          'variantlarini texnik-iqtisodiy taqqoslash (NavDKTU ETT) Tarmoqni loyihalashda odatda 2–3 ta '
          'texnik jihatdan yaroqli variant (masalan, 110 kV radial sxema va 110 kV halqasimon sxema) ishlab '
          'chiqiladi. Qaysi biri eng foydali? Eng arzon quriladigan variant ko‘pincha katta energiya isrofi '
          'berib, 10 yilda qimmatga tushib ketadi. Shu sababli elektr energetikasida eng maqbul variant '
          'keltirilgan yillik xarajatlar (Z) minimumi bo‘yicha tanlanadi: 10.1-formula. Keltirilgan yillik '
          'xarajatlar (Z) mezoni 𝑍= 𝐸𝑛· 𝐾+ 𝐶eksp 𝐶eksp = 𝐶am + 𝐶isrof ( 𝐶isrof = 𝛥𝑊yil · 𝛽) Bu yerda: K — '
          'kapital qo‘yilma (liniya va nimstansiya qurilish narxi); En — me’yoriy samaradorlik '
          'koeffitsiyenti (0,12); Cam — amortizatsiya va ta’mirlash (~6–8% K dan); Cisrof — yillik energiya '
          'isroflari qiymati (β — 1 kVt·soat narxi). Eng kichik Z ga ega variant g‘olib hisoblanadi! 10.2. '
          'Zamonaviy raqamli energetika: ASKUE, SCADA va Smart Grid Bugungi O‘zbekiston elektr energetikasi '
          'an’anaviy bir tomonlama tarmoqdan ikki tomonlama Aqlli tarmoq (Smart Grid) ga o‘tmoqda. Uning '
          'to‘rtta tayanch texnologiyasi: Texnologiya Amaliy vazifasi va O‘zbekistondagi o‘rni ASKUE (Aqlli '
          'hisoblagichlar) Elektr iste’molini masofadan real vaqtda o‘lchash, tijorat isroflarini '
          '(o‘g‘irlikni) yo‘qotish va quyosh FES dan tarmoqqa sotilgan energiyani (ikki tomonlama) '
          'hisoblash. SCADA / EMS Dispetcher markazidan barcha nimstansiyalar kuchlanishi, quvvati va '
          'o‘chirgichlarini real vaqtda nazorat qilish va masofadan boshqarish tizimi. Taqsimlangan '
          'generatsiya + BESS Iste’molchilar (prosumerlar) tomidagi quyosh FES lari va yirik BESS '
          'akkumulyatorlari orqali kechki pik yuklamani yumshatish va tarmoq isrofini kamaytirish. Raqamli '
          'nimstansiya (IEC 61850) Mis kabellar o‘rniga optik tolali aloqa va raqamli rele himoyasidan '
          'foydalanib, avariyalarni bir necha millisoniyada aniqlash va izolyatsiyalash.',
  'formulas': ['Z = E_n·K + C_am + ΔW_yil·β', 'E_n = 0,12']},
 {'chapter': '10-dars. To‘rt energetika sohasi bog‘liqligi va 10.1–10.2 iqtisodiy samara masalalari',
  'pages': (25, 25),
  'text': 'To‘rtta energetika sohasining o‘zaro bog‘liqligi Ushbu 4 kitoblik majmuada o‘rgangan barcha '
          'yo‘nalishlar aslida bitta yaxlit tizimdir: Issiqlik energetikasi (1-kitob) va Quyosh energetikasi '
          '(2-kitob) energiya ishlab chiqaradi; Elektr energetikasi (4-kitob) uni sifatli va isrofsiz '
          'yetkazib beradi; Energiya auditi (3-kitob) esa barcha bo‘g‘inlarda isrofni topib, tizimni '
          'tejamkor qiladi! 10.1-amaliy masala. Ikki tarmoq variantini keltirilgan xarajat (Z) bo‘yicha '
          'taqqoslash Sharti: 1-variant (radial): K1 = 40 mlrd so‘m, Cam,1 = 2,8 mlrd so‘m/yil, yillik isrof '
          'ΔW1 = 3,5 mln kVt·soat. 2-variant (halqa): K2 = 44 mlrd so‘m, Cam,2 = 3,08 mlrd so‘m/yil, ΔW2 = '
          '2,1 mln kVt·soat. En = 0,12 va β = 1 100 so‘m/kVt·soat bo‘lsa, qaysi variant foydali? Yechish: 1. '
          '1-variant: Cisrof,1 = 3,5 mln × 1 100 = 3,85 mlrd so‘m. Z1 = 0,12 × 40 + 2,8 + 3,85 = 4,8 + 6,65 '
          '= 11,45 mlrd so‘m/yil. 2. 2-variant: Cisrof,2 = 2,1 mln × 1 100 = 2,31 mlrd so‘m. Z2 = 0,12 × 44 '
          '+ 3,08 + 2,31 = 5,28 + 5,39 = 10,67 mlrd so‘m/yil. Xulosa: 2-variant (halqa) qurilishi 4 mlrd '
          'qimmatroq bo‘lsa-da, isrofi ancha kamligi uchun yiliga 0,78 mlrd so‘m arzon tushadi va g‘olib '
          'tanlanadi! 10.2-amaliy masala. Tarmoq isrofini 2% ga kamaytirishning yillik iqtisodiy samarasi '
          'Sharti: Tuman elektr tarmog‘i yiliga 200 mln kVt·soat energiya uzatadi. ASKUE va UKRM joriy etish '
          'orqali umumiy isroflar 12% dan 10% ga tushirildi. Yiliga qancha elektr va pul tejaladi? (1 100 '
          'so‘m/kVt·soat). Yechish: 1. Tejalgan energiya: 200 mln × 0,02 = 4,0 mln kVt·soat/yil. 2. '
          'Iqtisodiy samara: 4,0 mln × 1 100 = 4,4 mlrd so‘m/yil (hamda 2 308 tonna CO₂ kamayishi!). 10-dars '
          'bo‘yicha esda tuting Tarmoq variantlari faqat qurilish narxi (K) bilan emas, keltirilgan yillik '
          'xarajat Z = E_n·K + C_am + C_isrof bilan taqqoslanadi. ASKUE, SCADA va raqamli nimstansiyalar '
          '(IEC 61850) elektr tarmog‘ining ishonchliligi va shaffofligini oshiradi.',
  'formulas': ['Z₁ = 11,45 mlrd', 'Z₂ = 10,67 mlrd', 'ΔZ = 0,78 mlrd so‘m/yil']},
 {'chapter': '10-dars xulosasi va o‘zini tekshirish savollari (Smart Grid va ASKUE)',
  'pages': (26, 26),
  'text': 'Smart Grid an’anaviy stansiyalarni quyosh FES, BESS va aqlli iste’molchilar bilan yagona tizimga '
          'birlashtiradi. O‘zini tekshirish savollari: 1. Nega qurilish narxi eng arzon tarmoq varianti har '
          'doim ham iqtisodiy jihatdan eng foydali bo‘lavermaydi? 2. ASKUE tizimi quyosh paneli o‘rnatgan '
          'xonadonlar uchun nima sababdan zarur? 3. Smart Grid ning an’anaviy elektr tarmog‘idan asosiy '
          'farqi nimada?',
  'formulas': []},
 {'chapter': 'Yakuniy ilova A.1–A.2. Elektr energetikasi tezkor formulalar jadvali va O‘zbekiston me’yorlari '
             '(PUE, GOST 32144-2013, IEC 61850)',
  'pages': (27, 27),
  'text': 'YAKUNIY ILOVA • TEZKOR MUHANDISLIK MA’LUMOTNOMASI Asosiy formulalar, standart qatorlar va '
          'O‘zbekiston normalari Elektr tarmoqlarini loyihalash, hisoblash va ekspluatatsiya qilishda eng '
          'ko‘p ishlatiladigan tezkor formulalar, standart qiymatlar hamda me’yoriy hujjatlar jamlanmasi. '
          'A.1. Elektr energetikasi bo‘yicha tezkor formulalar jadvali Kattalik / Masala Formula / Standart '
          'qiymat Amaliy izoh Uch fazali tok I = S / (√3 · Unom) = P / (√3 · U · cos φ) √3 ≈ 1,732; U = 0,4; '
          '10; 35; 110 kV Quvvat uchburchagi S = √(P² + Q²); Q = P · tan φ cos φ = P / S (maqsad: ≥0,95) '
          'Kondensator quvvati Qk = P · (tan φ1 − tan φ2) UKRM quvvatini tanlash Still formulasi Unom = 4,34 '
          '· √(L + 16 · P) Optimal kuchlanish (kV) 2 ta transformator Snom ≥ Smax / 1,4 I va II toifa '
          'nimstansiyalar (PUE) Iqtisodiy sim kesimi Fiqt = Inorm / jiqt AS sim: jiqt = 1,0–1,1 A/mm² '
          'Kuchlanish yo‘qotilishi ΔU% = (P·R + Q·X) / U² × 100% 0,4 kV: ±5%; 110 kV: ≤10% Liniya aktiv '
          'isrofi ΔP = (P² + Q²) / U² · R ΔW = ΔP · τ Uch fazali QT toki Iq (3) = Uo‘rt / (√3 · ZΣ) '
          'O‘chirgich va RZA tanlash Keltirilgan xarajat Z = 0,12 · K + Cam + ΔW · β Eng kichik Z — optimal '
          'variant A.2. Asosiy me’yoriy hujjatlar va metodik manbalar 1. A. O. Norqulov, F. M. Raximov, I. '
          'B. Tog‘ayev, B. Ramazonov (2026). «Elektr tarmoqlari va tizimlari» fanidan kurs loyihalarini '
          'bajarish bo‘yicha uslubiy ko‘rsatma. Navoiy: Navoiy davlat konchilik va texnologiyalar '
          'universiteti. 2. PUE (Elektr qurilmalarini tuzish qoidalari): Iste’molchilarning ishonchlilik '
          'toifalari, iqtisodiy tok zichligi, ruxsat etilgan qizish toklari, himoya va yerga ulash (RPE ≤ 4 '
          'Ω) me’yorlari. 3. GOST 32144-2013: Umumiy maqsadli elektr ta’minoti tizimlarida elektr energiyasi '
          'sifati me’yorlari (kuchlanish og‘ishi ±5%/±10%, chastota 50 Hz ±0,2 Hz). 4. IEC 60364 / IEC '
          '61850: Past kuchlanishli elektr qurilmalari xavfsizligi hamda raqamli nimstansiyalar va Smart '
          'Grid aloqa standartlari.',
  'formulas': ['I = S/(√3·U_nom)',
               'S = √(P²+Q²)',
               'Q_k = P·(tan φ₁−tan φ₂)',
               'U_nom = 4,34·√(L+16·P)',
               'S_nom ≥ S_max/1,4',
               'F_iqt = I_norm/j_iqt',
               'ΔU% = (P·R+Q·X)/U²·100%',
               'ΔP = (P²+Q²)/U²·R',
               'I_q^(3) = U_o‘rt/(√3·Z_Σ)',
               'Z = 0,12·K+C_am+ΔW·β']}]

AUDIT_HANDBOOK_CHUNKS: list[dict[str, object]] = [{'chapter': 'So‘zboshi va qo‘llanmadan foydalanish tartibi (3-kitob: Energiya auditi)',
  'pages': (2, 2),
  'text': 'So‘zboshi va qo‘llanmadan foydalanish tartibi Ushbu o‘quv qo‘llanma energiya auditi sohasini '
          'noldan boshlab o‘rganmoqchi bo‘lgan talabalar, boshlovchi energiya auditorlari va bino-inshootlar '
          'muhandislari uchun tayyorlandi. Kitobning asosiy tamoyili — ortiqcha murakkabliksiz, har bir '
          'muhandis bilishi shart bo‘lgan poydevor tushunchalar, aniq formulalar va O‘zbekiston qonunchiligi '
          'talablarini yagona tizimda taqdim etishdir. Qo‘llanma sizning arxivingizdagi tasdiqlangan '
          'manbalar — O‘RQ-940 (07.08.2024), VMQ-690 (19.10.2024), VMQ-673 (24.10.2025) va VMQ-277 '
          '(03.06.2026), SHNQ 2.01.04-18/25, SHNQ 2.01.18-24, N. V. Pilipenko (ITMO, 2016), Ye. G. Malyavina '
          '(AVOK, 2007), «Turar joy binolarining energiya auditi» (2026) hamda ISO 50002-1 / DIN EN 16247 '
          'standartlari asosida tuzildi. Mundarija 1-dars Energiya auditi nima? Maqsadi, turlari va '
          'O‘zbekiston qonunchiligi 3 2-dars Energiya resurslari, o‘lchov birliklari va CO₂ emissiya hisobi '
          '6 3-dars Energiya auditi bosqichlari va bazaviy ma’lumotlarni yig‘ish 9 4-dars Instrumental '
          'tekshiruv va zamonaviy o‘lchov asboblari 12 5-dars Bino to‘suvchi konstruksiyalarining issiqlik '
          'fizikasi (SHNQ 2.01.04) 15 6-dars Binoning issiqlik balansi va issiqlik yo‘qotishlarini hisoblash '
          '18 7-dars Elektr ta’minoti, yoritish, elektr motorlar va reaktiv quvvat auditi 21 8-dars Isitish, '
          'shamollatish, konditsiyalash (HVAC) va qozonxona auditi 24 9-dars Energiya tejash tadbirlari '
          '(ECM), iqtisodiy tahlil va VMQ-673 subsidiyalari 27 10-dars Bino energiya toifasi (A–G), '
          'energetika pasporti va hisobot tayyorlash 30 Ilova Tezkor ma’lumotnoma: birliklar, formulalar va '
          'O‘zbekiston standartlari 33 Kursning mantiqiy tuzilmasi 1–3-darslarda energiya auditining huquqiy '
          'poydevori, birliklari va o‘tkazish tartibi bilan tanishasiz; 4–6-darslarda asbob-uskunalar, '
          'teplovizor va bino issiqlik balansini hisoblashni o‘rganasiz; 7–10- darslarda elektr va HVAC '
          'tizimlari, iqtisodiy qoplanish, VMQ-673 subsidiyalari hamda A–G toifali energetika pasportini '
          'tuzishni amaliy misollarda o‘zlashtirasiz.',
  'formulas': []},
 {'chapter': '1-dars. Energiya auditi mohiyati va O‘zbekiston qonunchiligi (O‘RQ-940, VMQ-690, VMQ-673)',
  'pages': (3, 3),
  'text': '1-DARS • ENERGIYA AUDITIGA KIRISH Energiya auditi nima? Maqsadi, turlari va O‘zbekiston '
          'qonunchiligi Dars maqsadi: Energiya auditining mohiyati, turlari (dastlabki, davriy, ekspress), '
          'majburiy audit chegaralari va O‘zbekistonning asosiy qonunchilik hujjatlarini (O‘RQ-940, VMQ- '
          '690, VMQ-673) sodda tilda o‘zlashtirish. 1.1. Energiya auditi nima va u nima uchun kerak? '
          'Energiya auditi (energetika tekshiruvi) — bu bino, inshoot yoki sanoat korxonasida elektr '
          'energiyasi, tabiiy gaz, issiqlik energiyasi va suv kabi yoqilg‘i-energetika resurslari (YoER) '
          'qanday sarflanayotganini, qayerda behuda yo‘qotilayotganini aniqlash hamda ularni tejash bo‘yicha '
          'iqtisodiy asoslangan yechimlar ishlab chiqish jarayonidir. Oddiy hayotiy misol bilan '
          'tushuntirsak: energiya auditi bino yoki zavod uchun tibbiy diagnostika kabidir. Shifokor avval '
          'tahlillar olib, kasallik sababini aniqlab, so‘ngra dori yozgani kabi, energiya auditori ham avval '
          'hisoblagich ma’lumotlarini o‘rganadi, teplovizor va elektr analizatorlar bilan o‘lchovlar '
          'o‘tkazadi, shundan keyingina «qaysi devorni izolyatsiya qilish yoki qaysi nasosni almashtirish '
          'eng tez foyda beradi?» degan savolga aniq javob beradi. N. V. Pilipenko (ITMO, 2016) va xalqaro '
          'ISO 50002 standartiga ko‘ra, sifatli energiya auditi uchta asosiy natija beradi: (1) obyektning '
          'haqiqiy energiya iste’moli va isrof nuqtalari xaritasi; (2) energiya tejash tadbirlarining (ECM) '
          'texnik-iqtisodiy ro‘yxati; (3) rasmiy energetika pasporti va energiya samaradorligi toifasi. 1.2. '
          'Energiya auditining turlari (VMQ-690 bo‘yicha) O‘zbekiston Respublikasi Vazirlar Mahkamasining '
          '2024-yil 19-oktabrdagi 690-son qarori (VMQ-690) bilan energiya auditi majburiy yoki ixtiyoriy '
          'shaklda o‘tkazilishi hamda quyidagi 4 turga bo‘linishi belgilangan: Audit turi Qachon va nima '
          'maqsadda o‘tkaziladi? Asosiy xususiyati Dastlabki audit Obyektda birinchi marta o‘tkaziladi; '
          'bazaviy energiya sarfi va yo‘qotishlar baholanadi. Ilk energetika pasporti va 5 yillik tejash '
          'rejasi tuziladi. Davriy audit Avvalgi audit tavsiyalarining bajarilishini va yangi '
          'ko‘rsatkichlarni tekshirish uchun. Reja bo‘yicha muntazam (odatda 3–5 yilda bir marta) '
          'yangilanadi. Navbatdan tashqari O‘zenergoinspeksiya talabi bilan yoki energiya sarfi keskin '
          'oshganda, rekonstruksiyadan so‘ng. Sababni tezkor aniqlash va bartaraf etishga qaratiladi.',
  'formulas': []},
 {'chapter': '1-dars. Energiya auditining 4 turi, majburiy chegaralar (≥500 t.sh.yo., >200 m²) va ESKO '
             'modeli',
  'pages': (4, 4),
  'text': 'Audit turi Qachon va nima maqsadda o‘tkaziladi? Asosiy xususiyati Ekspress audit Faqat bitta '
          'energiya turi (masalan, faqat gaz) yoki alohida agregat/sex bo‘yicha qisqa tekshiruv. 2 oygacha '
          'bajariladi; dastlabki/davriy audit o‘rnini bosmaydi. 1.3. O‘zbekistonning asosiy qonunchilik '
          'bazasi (2024–2026) So‘nggi yillarda O‘zbekistonda energiya samaradorligi sohasida mutlaqo yangi '
          'huquqiy tizim yaratildi. Har bir energiya auditori quyidagi to‘rtta asosiy hujjatni bilishi '
          'shart: O‘RQ-940 (07.08.2024, 30.12.2025 tahr.): «Energiyani tejash, undan oqilona foydalanish va '
          'energiya samaradorligini oshirish to‘g‘risida»gi Qonun. Majburiy audit, ESKO (energiya servis '
          'kompaniyalari — 12-modda) shartnomalari va soliq/moliyaviy imtiyozlar (22-modda) asosini '
          'belgilaydi. VMQ-690 (19.10.2024): Ikkita muhim Nizomni tasdiqlagan: (1-ilova) yillik iste’moli '
          '500 t.sh.yo. (tonna shartli yoqilg‘i) va undan ortiq yoki 250 tonna va undan ortiq motor '
          'yoqilg‘isi sarflaydigan yuridik shaxslar (Davlat energetika reyestri) uchun majburiy audit; '
          '(2-ilova) foydalanish maydoni 200 m² dan ortiq bino va inshootlarning energiya auditi hamda A–G '
          'toifalash tizimi (2024-yil 1- noyabrdan joriy etilgan). VMQ-673 (24.10.2025) va VMQ-277 '
          '(03.06.2026): Energiya samaradorligi milliy agentligi platformasi orqali aholi uy-joylari '
          'energiya auditi xarajatiga 100% davlat subsidiyasi, quyosh paneli/geliokollektor/qozonga 20%, '
          'issiqlik nasosiga 40% (50 BHM gacha) subsidiya hamda «yashil ta’mir» krediti foiz '
          'kompensatsiyasini joriy etgan. SHNQ 2.01.04-18 (va SHNQ 2.01.04-25) hamda SHNQ 2.01.18-24: '
          'Binolarning issiqlik himoyasi va isitish-shamollatish uchun energiya sarfi me’yorlarini '
          'belgilovchi asosiy shaharsozlik normalari. Vakolatli organlar va raqamli platformalar Sanoat va '
          'yirik iste’molchilar auditi Energiya samaradorligi milliy agentligi (auditorlarni attestatsiya '
          'qilish va Yagona reyestr) hamda O‘zenergoinspeksiya («Energonazorat» platformasi) nazorati '
          'ostida; bino va inshootlar auditi esa Qurilish va uy-joy kommunal xo‘jaligi vazirligining Maxsus '
          'elektron platformasi orqali ro‘yxatdan o‘tkaziladi. 1.4. ESKO (Energiya servis kompaniyasi) '
          'modeli nima? Ko‘pgina korxona yoki maktab-shifoxonalarda energiya tejovchi uskunalar sotib '
          'olishga boshlang‘ich mablag‘ yetishmaydi. O‘RQ-940 qonunining 12-moddasida mustahkamlangan ESKO '
          '(Energy Service Company) modeli aynan shu muammoni hal qiladi: ESKO kompaniyasi energiya auditini '
          'o‘tkazadi, uskunalarni o‘z hisobidan o‘rnatadi va xizmat haqini kelajakda tejalgan energiya puli '
          'hisobidan (masalan, 3–5 yil davomida) qaytarib oladi. Natijada buyurtmachi byudjetidan katta '
          'mablag‘ chiqarmasdan zamonaviy tizimga ega bo‘ladi.',
  'formulas': ['≥500 t.sh.yo./yil', '≥250 t motor yoqilg‘isi', '>200 m²']},
 {'chapter': '1-dars. Majburiy audit chegarasi (1.1-masala) va turar joy auditi (1.2-masala)',
  'pages': (5, 5),
  'text': '1.1-amaliy masala. Korxona majburiy energiya auditiga tushadimi? Sharti: O‘rta hajmli '
          'to‘qimachilik korxonasi yiliga 2 400 000 kVt·soat elektr energiyasi va 180 000 m³ tabiiy gaz '
          'iste’mol qiladi. Ushbu korxona VMQ-690 bo‘yicha majburiy energiya auditidan o‘tishi shartmi? (1 '
          'kVt·soat ≈ 0,0001228 t.sh.yo. birlamchi ekvivalentda yoki VMQ-690 hisobida 1000 kVt·soat ≈ 0,1228 '
          't.sh.yo. (issiq ekvivalent) / 0,30–0,34 t.sh.yo. (yoqilg‘i ekvivalenti); 1000 m³ tabiiy gaz ≈ '
          '1,15 t.sh.yo.). Yechish (bevosita issiqlik ekvivalenti bo‘yicha): 1. Elektr energiyasi: 2 400 '
          'ming kVt·soat × 0,1228 t.sh.yo./ming kVt·soat = 294,7 t.sh.yo. 2. Tabiiy gaz: 180 ming m³ × 1,15 '
          't.sh.yo./ming m³ = 207,0 t.sh.yo. 3. Jami yillik iste’mol: 294,7 + 207,0 = 501,7 t.sh.yo./yil. '
          'Xulosa: Yillik iste’mol 500 t.sh.yo. chegarasidan oshgani sababli korxona Davlat energetika '
          'reyestriga kiritiladi va majburiy energiya auditidan o‘tishi shart. 1.2-amaliy masala. Turar joy '
          'binosida audit majburiymi yoki ixtiyoriymi? Sharti: (a) Toshkent shahridagi 242 m² maydonli yakka '
          'tartibdagi xususiy uy; (b) 1 850 m² maydonli yangi qurilgan 5 qavatli ko‘p kvartirali uy (MKD). '
          'VMQ-690 va VMQ-673 bo‘yicha qaysi birida audit tartibi qanday qo‘llaniladi? Yechish: 1. 242 m² '
          'yakka tartibdagi uy: VMQ-690 2-ilovasiga ko‘ra jismoniy shaxslar yakka tartibdagi uy-joylarini '
          'ixtiyoriy ravishda auditdan o‘tkazadi. VMQ-673 bo‘yicha esa bunday audit xarajati davlat '
          'tomonidan 100% subsidiya qilinadi (15 kun ichida bajariladi). 2. 1 850 m² yangi ko‘p kvartirali '
          'uy: Foydalanish maydoni 200 m² dan katta bo‘lgan ko‘p kvartirali uy bo‘lgani uchun VMQ-690 ga '
          'muvofiq energetika pasporti va A–G energiya samaradorligi toifasini olish majburiy tartibda '
          'amalga oshiriladi. 1-dars bo‘yicha esda tuting Energiya auditi — isrofni aniq o‘lchash, tejash '
          'chorasini iqtisodiy asoslash va energetika pasporti berish tizimi. Majburiy chegara (VMQ-690): '
          'korxonalarda ≥500 t.sh.yo. yoki ≥250 t motor yoqilg‘isi; binolarda >200 m² maydon. Aholi '
          'uy-joylari uchun VMQ-673 orqali energiya auditi 100% subsidiyalanadi. O‘zini tekshirish '
          'savollari: 1. Dastlabki va ekspress energiya auditi bir-biridan nimasi bilan farq qiladi? 2. '
          'VMQ-690 qaroriga ko‘ra qaysi korxonalar Davlat energetika reyestriga kiritiladi? 3. ESKO modeli '
          'buyurtmachi uchun qanday moliyaviy qulaylik yaratadi?',
  'formulas': ['1000 kVt·s ≈ 0,1228 t.sh.yo.', '1000 m³ gaz ≈ 1,15 t.sh.yo.']},
 {'chapter': '2-dars. Quvvat va energiya farqi hamda yagona birliklar jadvali (kVt·soat, Gkal, m³ gaz, '
             't.sh.yo.)',
  'pages': (6, 6),
  'text': '2-DARS • ENERGIYA BIRLIKLARI VA KONVERSIYA Energiya resurslari, o‘lchov birliklari va CO₂ '
          'emissiya hisobi Dars maqsadi: Elektr, issiqlik va gaz iste’molini yagona o‘lchov birligiga '
          '(kVt·soat, GJ, t.sh.yo.) o‘tkazish, quvvat va energiyani farqlash hamda O‘zbekiston tarmog‘i '
          'bo‘yicha CO₂ tashlamalarini hisoblashni o‘rganish. 2.1. Quvvat (kVt) va energiya (kVt·soat) farqi '
          'Boshlovchilar eng ko‘p adashtiradigan tushuncha — quvvat va energiya o‘rtasidagi farqdir. Quvvat '
          '(P, o‘lchov birligi — Vt yoki kVt) uskuna ayni bir soniyada qancha ish bajarayotganini (avtomobil '
          'tezligi — km/soat kabi) ko‘rsatadi. Energiya (E, o‘lchov birligi — kVt·soat yoki Joul) esa ma’lum '
          'vaqt ichida sarflangan jami hajmni (bosib o‘tilgan masofa — km kabi) bildiradi. 2.1-formula. '
          'Energiya, quvvat va ishlash vaqti bog‘liqligi 𝐸= 𝑃· 𝑡 𝐸yil = 𝑃· 𝑘yuk · 𝑡yil Bu yerda: E — '
          'energiya (kVt·soat); P — nominal quvvat (kVt); t — ishlash vaqti (soat); kyuk — o‘rtacha '
          'yuklanish koeffitsiyenti (masalan, 0,6–0,85). 2.2. Har xil resurslarni yagona birlikka o‘tkazish '
          'Real auditda sizga elektr hisoblagichi kVt·soat da, markaziy isitish hisoblagichi Gkal '
          '(gigakaloriya) da, tabiiy gaz hisoblagichi esa m³ (kub metr) da ma’lumot beradi. Ularni qo‘shib '
          'binoning umumiy energiya balansini tuzish uchun barchasini yagona birlikka — kVt·soat, GJ yoki '
          't.sh.yo. (tonna shartli yoqilg‘i) ga o‘tkazish shart. Shartli yoqilg‘i (t.sh.yo.) — yonish '
          'issiqligi aniq 7 000 kkal/kg (29,308 MJ/kg) deb qabul qilingan etalon yoqilg‘idir. O‘zbekistonda '
          'davlat hisobotlari va VMQ-690 chegaralari aynan t.sh.yo. da, bino solishtirma iste’moli (EUI) esa '
          'kVt·soat/(m²·yil) da yuritiladi. Energiya birligi / Resurs kVt·soat ekvivalenti GJ (MJ) '
          'ekvivalenti t.sh.yo. ekvivalenti 1 kVt·soat (elektr/issiqlik) 1,000 0,0036 GJ (3,6 MJ) 0,0001228 '
          't.sh.yo. 1 Gkal (issiqlik energiyasi) 1 163,0 4,1868 GJ 0,14286 t.sh.yo. 1 m³ tabiiy gaz '
          '(O‘zbekiston) 9,239* 0,03326 GJ (33,26 MJ) 0,001135 t.sh.yo. 1 t.sh.yo. (shartli yoqilg‘i) 8 '
          '141,0 29,308 GJ 1,000 t.sh.yo. 1 tonna ko‘mir (o‘rtacha) 4 500–6 200 16,2–22,3 GJ 0,55–0,76 '
          't.sh.yo.',
  'formulas': ['E = P·t',
               'E_yil = P·k_yuk·t_yil',
               '1 Gkal = 1163 kVt·s',
               '1 t.sh.yo. = 8141 kVt·s = 29,308 GJ']},
 {'chapter': '2-dars. Birlamchi energiya, CO₂ emissiya omili (IGES 2024: 0,577 kg/kVt·s) va 2.1-masala (EUI)',
  'pages': (7, 7),
  'text': '*Izoh: «Turar joy binolarining energiya auditi» (2026) ekspert tahliliga ko‘ra, barcha boblararo '
          'hisoblarda tabiiy gaz uchun yagona 9,239 kVt·soat/m³ (≈7 945 kkal/m³) ekvivalentidan foydalanish '
          'jadval ziddiyatlarining oldini oladi. 2.3. Birlamchi va yakuniy energiya farqi Hisoblagichda '
          'ko‘rinadigan energiya — yakuniy (iste’mol) energiyasidir. Lekin 1 kVt·soat elektr energiyasi '
          'bizning rozetkamizga yetib kelguncha issiqlik elektr stansiyasida (IES) qariyb 2,5–2,8 '
          'kVt·soatlik tabiiy gaz yoqiladi va tarmoqda 10–12% yo‘qotiladi. Shu sababli ekologik va davlat '
          'miqyosidagi baholashda birlamchi energiya koeffitsiyenti (elektr uchun ~2,5–2,8; tabiiy gaz uchun '
          '~1,1) hisobga olinadi. 2.4. Issiqxona gazlari (CO₂) tashlamasini hisoblash Har bir energiya '
          'tejash tadbiri nafaqat pul tejaydi, balki atmosferaga chiqadigan karbonat angidrid (CO₂) '
          'miqdorini kamaytiradi. O‘zbekiston elektr tarmog‘i asosan gazda ishlovchi IESlarga tayanganligi '
          'sababli, IGES 2024 ma’lumotlariga ko‘ra elektr energiyasi uchun CO₂ emissiya omili 0,577 kg '
          'CO₂/kVt·soat ni tashkil etadi. Tabiiy gaz yonishida esa har 1 m³ gazdan o‘rtacha 1,96 kg CO₂ '
          '(yoki ~0,202 kg CO₂/kVt·soat) ajralib chiqadi. 2.2-formula. Yillik CO₂ tashlamasi va kamayishini '
          'hisoblash 𝑀CO2 = 𝐸el · 0,577 + 𝑉gaz · 1,96 1000 (tonna CO₂/yil) Bu yerda: Eel — yillik elektr '
          'sarfi (kVt·soat); Vgaz — yillik tabiiy gaz sarfi (m³). 2.1-amaliy masala. 242 m² uyning umumiy '
          'energiya balansi va EUI ko‘rsatkichi Sharti: Toshkentdagi 242 m² maydonli turar joy yiliga 8 878 '
          'kVt·soat elektr energiyasi va 4 200 m³ tabiiy gaz iste’mol qiladi. Uyning umumiy yakuniy energiya '
          'sarfini (kVt·soat va t.sh.yo. da) hamda 1 m² ga to‘g‘ri keladigan solishtirma energiya '
          'iste’molini (EUI) toping. Yechish: 1. Tabiiy gazning issiqlik ekvivalenti: Egaz = 4 200 m³ × '
          '9,239 kVt·soat/m³ = 38 804 kVt·soat/yil. 2. Jami yakuniy energiya: Ejami = 8 878 + 38 804 = 47 '
          '682 kVt·soat/yil. 3. t.sh.yo. ga o‘tkazish: 47 682 / 8 141 = 5,86 t.sh.yo./yil. 4. Solishtirma '
          'iste’mol (EUI): 47 682 / 242 m² = 197,0 kVt·soat/(m²·yil). 2.2-amaliy masala. Yillik CO₂ '
          'tashlamasini hisoblash Sharti: Yuqoridagi 242 m² uyning (8 878 kVt·soat elektr va 4 200 m³ gaz) '
          'yillik CO₂ tashlamasi necha tonna bo‘ladi? Yechish:',
  'formulas': ['M_CO2 = (E_el·0,577 + V_gaz·1,96)/1000', '1 m³ gaz = 9,239 kVt·s', 'EUI = E_jami / A']},
 {'chapter': '2-dars. Yillik CO₂ tashlamasi (2.2-masala: 13,35 t CO₂/yil) va xulosa',
  'pages': (8, 8),
  'text': '1. Elektrdan CO₂: 8 878 × 0,577 = 5 123 kg = 5,12 t CO₂. 2. Gazdan CO₂: 4 200 × 1,96 = 8 232 kg = '
          '8,23 t CO₂. 3. Jami: 5,12 + 8,23 = 13,35 tonna CO₂/yil. 2-dars bo‘yicha esda tuting 1 Gkal = 1 '
          '163 kVt·soat; 1 t.sh.yo. = 8 141 kVt·soat = 29,308 GJ; 1 m³ tabiiy gaz = 9,239 kVt·soat. '
          'O‘zbekiston elektr tarmog‘i uchun zamonaviy emissiya omili 0,577 kg CO₂/kVt·soat (IGES 2024). EUI '
          '(kVt·soat/m²·yil) — turli o‘lchamdagi binolarni o‘zaro adolatli taqqoslashning bosh mezonidir. '
          'O‘zini tekshirish savollari: 1. 2 kVt quvvatli isitkich kuniga 5 soat ishlasa, 30 kunda qancha '
          'energiya sarflaydi? 2. 100 Gkal issiqlik energiyasi necha kVt·soat va necha t.sh.yo. ga teng? 3. '
          'Nega elektr energiyasining CO₂ omili tabiiy gaznikidan (1 kVt·soat hisobida) qariyb 2,8 baravar '
          'yuqori?',
  'formulas': ['M_CO2 = 13,35 t/yil']},
 {'chapter': '3-dars. Energiya auditining 6 bosqichli sikli (VMQ-690 / ISO 50002-1) va dastlabki hujjatlar '
             'paketi',
  'pages': (9, 9),
  'text': '3-DARS • AUDIT METODOLOGIYASI VA BAZAVIY CHIZIQ Energiya auditi bosqichlari va bazaviy '
          'ma’lumotlarni yig‘ish Dars maqsadi: VMQ-690 va ISO 50002-1 / DIN EN 16247 bo‘yicha audit '
          'bosqichlarini ketma-ket o‘rganish, hujjatlar ro‘yxatini shakllantirish, so‘rovnoma o‘tkazish va '
          'bazaviy chiziqni (baseline) to‘g‘ri qurish. 3.1. Energiya auditining tizimli bosqichlari Energiya '
          'auditi tasodifiy ko‘rik emas, balki aniq tartibga solingan muhandislik jarayonidir. VMQ-690 '
          '(1-ilova: korxonalar uchun 4 bosqich; 2-ilova: binolar uchun 6 bosqich) hamda xalqaro ISO 50002-1 '
          '/ DIN EN 16247-1 standartlari o‘zaro to‘liq uyg‘unlashgan: 1-BOSQICH Shartnoma va audit dasturi '
          '2-BOSQICH Hujjat va 3–5 yil statistika yig‘ish 3-BOSQICH Vizual ko‘rik va o‘lchovlar 4-BOSQICH '
          'Energiya balansi va tahlil 5-BOSQICH ECM reja va iqtisodiy baho 6-BOSQICH Hisobot va Pasport '
          '(A–G) 3.1-rasm. VMQ-690 va ISO 50002-1 standartlari bo‘yicha energiya auditining 6 bosqichli '
          'sikli. 3.2. Dastlabki hujjatlar paketi (nimalarni so‘rash kerak?) Obyektga borishdan oldin '
          'auditor buyurtmachidan asosiy texnik va moliyaviy hujjatlarni yig‘ib oladi. VMQ-690 ga ko‘ra, '
          'hujjatlarning haqqoniyligiga buyurtmachi, tahlil va xulosaning to‘g‘riligiga esa energiya '
          'auditori javobgardir. 1. Kadastr va arxitektura hujjatlari: Binoning umumiy va isitiladigan '
          'maydoni (m²), qavatlar soni, qurilgan yili, devor va tom konstruksiyasi tarkibi. 2. Hisoblagich '
          'ko‘rsatkichlari va shartnomalar: Binolar uchun kamida oxirgi 3 yil, sanoat korxonalari uchun '
          'oxirgi 5 yil davomidagi oylik elektr, gaz, issiqlik va suv iste’moli fakturalari (akt- '
          'sverkalar). 3. Uskunalar ro‘yxati (inventarizatsiya): Qozonlar, nasoslar, konditsionerlar, '
          'liftlar, yoritish chiroqlari va elektr motorlarining nominal quvvati hamda ishlash rejimi. 4. '
          'Foydalanish rejimi va so‘rovnoma: Binoda yashovchi yoki ishlovchilar soni, ish soatlari, qishda '
          'qaysi xonalar sovib ketishi yoki yozda qizib ketishi bo‘yicha foydalanuvchilar bilan so‘rovnoma '
          '(VMQ-690, 27-band). 3.3. Bazaviy chiziq (Baseline) va ma’lumotlardagi anomaliyalar Bazaviy chiziq '
          '(Energy Baseline) — bu obyektning auditdan oldingi normal, o‘rtacha energiya iste’moli '
          'darajasidir. Oylik ma’lumotlarni jadvalga solganda auditor ikki muhim qonuniyatni ko‘radi: (1) '
          'bazaviy yuklama (baseload) — yil davomida ob-havodan qat’i nazar sarflanadigan energiya',
  'formulas': []},
 {'chapter': '3-dars. Bazaviy chiziq (Baseline), anomaliyalar, EnPI, HDD normalizatsiyasi va 3.1-masala',
  'pages': (10, 10),
  'text': '(yoritish, muzlatkich, server, issiq suv); (2) mavsumiy yuklama — qishda isitish, yozda sovutish '
          'hisobiga keskin ortadigan qism. Amaliyotda ko‘p uchraydigan ma’lumot xatolari Real auditlarda '
          '(masalan, 12 ta talabalar turar joyi — TTJ auditida aniqlanganidek) hisoblagichning ayrim oylarda '
          '«0,000 Gkal» ko‘rsatib qolishi, bir nechta binoning bitta umumiy hisoblagichga ulanganligi, yoki '
          'kadastr maydoni bilan amaldagi isitiladigan maydonning farq qilishi ko‘p uchraydi. Auditor bunday '
          'anomaliyalarni taxmin bilan to‘ldirmasligi, balki aktda ochiq qayd etishi va o‘lchov asbobi bilan '
          'tekshirishi shart. 3.4. Energiya iste’molining normalizatsiyasi Agar 2024-yil qishi juda sovuq, '
          '2025-yil qishi esa iliq kelgan bo‘lsa, shunchaki ikki yilning gaz sarfini solishtirib «energiya '
          'tejaldi» deb bo‘lmaydi. To‘g‘ri taqqoslash uchun iste’mol ob-havo (isitish daraja-sutkalari — '
          'HDD) yoki ishlab chiqarish hajmi (mahsulot tonnasi, yashovchilar soni) bo‘yicha normalizatsiya '
          'qilinadi. 3.1-formula. Solishtirma energiya ko‘rsatkichi (EnPI — Energy Performance Indicator) '
          'EnPI = 𝐸davr 𝑋 𝐸norm = 𝐸fakt · HDDme’yor HDDfakt Bu yerda: X — ta’sir etuvchi omil (maydon m², '
          'mahsulot tonnasi yoki talabalar soni); HDD — isitish davri daraja- sutkalari (°C·sutka). '
          '3.1-amaliy masala. Bazaviy va mavsumiy yuklamani ajratish Sharti: O‘quv binosida may–sentabr '
          '(isitishsiz) oylarida o‘rtacha oylik gaz sarfi issiq suv uchun 450 m³/oy ni tashkil etadi. Yillik '
          'jami gaz sarfi esa 18 400 m³. Isitishga va issiq suvga ketgan yillik gaz ulushlarini ajrating. '
          'Yechish: 1. Yillik bazaviy (issiq suv) gaz sarfi: 450 m³/oy × 12 oy = 5 400 m³/yil (29,3%). 2. '
          'Isitishga sarflangan gaz: 18 400 − 5 400 = 13 000 m³/yil (70,7%). Xulosa: Gaz xarajatining 70% '
          'dan ortig‘i isitishga ketmoqda — demak, auditda asosiy e’tibor bino qobig‘i va qozonxonaga '
          'qaratilishi lozim.',
  'formulas': ['EnPI = E_davr / X', 'E_norm = E_fakt · (HDD_me’yor / HDD_fakt)']},
 {'chapter': '3-dars. Ob-havo bo‘yicha normalizatsiya (3.2-masala) va xulosa',
  'pages': (11, 11),
  'text': '3.2-amaliy masala. Ob-havo bo‘yicha normalizatsiya Sharti: Bino 2025-yil qishida (HDDfakt = 2 100 '
          '°C·sutka) isitish uchun 63 000 kVt·soat sarfladi. Hududning ko‘p yillik me’yoriy ko‘rsatkichi '
          'HDDme’yor = 2 400 °C·sutka. Me’yoriy qishda bu bino qancha issiqlik sarflagan bo‘lardi? Yechish: '
          '3.1-formula bo‘yicha: Enorm = 63 000 × (2 400 / 2 100) = 63 000 × 1,143 = 72 000 kVt·soat/yil. '
          '3-dars bo‘yicha esda tuting Bino auditida 3 yillik, sanoat auditida 5 yillik faktura va '
          'hisoblagich ma’lumotlari yig‘iladi. Bazaviy yuklamani mavsumiy yuklamadan ajratish energiya '
          'isrofining haqiqiy manbasini darhol ko‘rsatadi. Yillararo taqqoslashda albatta ob-havo (HDD) yoki '
          'ishlab chiqarish hajmi bo‘yicha normalizatsiya qilinadi. O‘zini tekshirish savollari: 1. VMQ-690 '
          'bo‘yicha hujjatlarning haqqoniyligiga kim, xulosaning to‘g‘riligiga kim javobgar? 2. Nega yozgi '
          'oylardagi gaz yoki elektr sarfi bazaviy yuklamani aniqlashda muhim? 3. Hisoblagich ma’lumotida '
          'bir oy «0» chiqib qolsa, auditor qanday yo‘l tutishi kerak?',
  'formulas': ['E_norm = 63000 × (2400/2100) = 72000 kVt·s/yil']},
 {'chapter': '4-dars. Instrumental tekshiruv va auditorning 7 ta asosiy o‘lchov asbobi',
  'pages': (12, 12),
  'text': '4-DARS • INSTRUMENTAL TEKSHIRUV Instrumental tekshiruv va zamonaviy o‘lchov asboblari Dars '
          'maqsadi: Energiya auditorining asosiy o‘lchov asboblarini (teplovizor, elektr analizatori, gaz '
          'analizatori, sarf o‘lchagich, lyuksmetr), ulardan foydalanish shartlarini va o‘lchov xatoligini '
          'baholashni o‘rganish. 4.1. Nega faqat hujjatlar yetarli emas? Qog‘ozdagi loyiha hujjatlari bino '
          'qanday qurilishi kerak bo‘lganini ko‘rsatadi, lekin amalda devor ichida bo‘shliq qolganmi, qozon '
          'ortiqcha havo bilan yonyaptimi yoki elektr tarmog‘ida fazalar notekis yuklanganmi — buni faqat '
          'instrumental o‘lchov asboblari aniqlab beradi. VMQ-690 talabiga ko‘ra, barcha o‘lchov vositalari '
          'davlat metrologik qiyoslovidan (kalibrovkadan) o‘tgan bo‘lishi shart. 4.2. Energiya auditorining '
          '7 ta asosiy asbobi O‘lchov asbobi Nimani o‘lchaydi? Qaysi yashirin nuqsonni fosh qiladi? '
          'Teplovizor (infraqizil kamera) Sirt harorati taqsimoti (°C, termogramma) Issiqlik ko‘priklari, '
          'izolyatsiya uzilishi, deraza tirqishlari, qizib ketgan elektr kontaktlari. Elektr sifat '
          'analizatori U, I, P, Q, S, cos φ, garmonikalar (THD) Fazalar nomutanosibligi, past cos φ, tungi '
          'parazit yuklamalar, kuchlanish og‘ishi. Tutun gazi analizatori O₂, CO, CO₂, NOₓ va tutun harorati '
          '(°C) Qozonda noto‘g‘ri yoqilg‘i/havo nisbati, chala yonish va past FIK sababi. Ultratovushli sarf '
          'o‘lchagich Quvur ichidagi suv/issiqlik tashuvchi tezligi (m³/soat) Quvurni kesmasdan turib nasos '
          'unumdorligi va tarmoq muvozanatini tekshirish. Pirometr (kontaktsiz termometr) Nuqtaviy sirt '
          'harorati (°C) Quvurlar (uzatish/qaytish), radiatorlar va podshipniklar haroratini tezkor '
          'o‘lchash. Lyuksmetr Yoritilganlik darajasi (Lyuks, lk) Me’yordan past (ko‘zga zararli) yoki '
          'ortiqcha (isrofli) yoritish zonalarini aniqlash. Termoanemometr va gigrometr Havo harorati, '
          'tezligi (m/s) va nisbiy namlik (%) Ventilyatsiya kanali sarfi, xona mikroiqlimi va kondensat '
          '(mog‘or) xavfi.',
  'formulas': []},
 {'chapter': '4-dars. Teplovizor 4 oltin qoidasi (Pilipenko), nisbiy xatolik δ va ventilyatsiya sarfi '
             '(4.1-masala)',
  'pages': (13, 13),
  'text': '4.3. Teplovizion tekshiruvning oltin qoidalari Teplovizor eng ta’sirchan diagnostika vositasidir, '
          'ammo noto‘g‘ri ob-havoda olingan surat mutlaqo yolg‘on natija beradi. Pilipenko (2016) va xalqaro '
          'standartlarga ko‘ra, binoni teplovizorda to‘g‘ri suratga olish uchun to‘rtta shart bajarilishi '
          'kerak: 1. Harorat farqi yetarli bo‘lishi: Ichki va tashqi havo harorati farqi kamida ΔT ≥ 10–15 '
          '°C bo‘lishi kerak (O‘zbekistonda eng qulay davr — noyabr–fevral oylari). 2. To‘g‘ridan-to‘g‘ri '
          'quyosh nuri tushmasligi: Tashqi tekshiruv ertalab quyosh chiqishidan oldin yoki bulutli kunda '
          'o‘tkaziladi, aks holda quyosh qizdirgan devor «issiqlik yo‘qotayotgandek» ko‘rinadi. 3. Kuchli '
          'shamol va yog‘ingarchilik yo‘qligi: Shamol tezligi 5 m/s dan past, devor quruq bo‘lishi lozim. 4. '
          'Nurlanish koeffitsiyentini (ε) to‘g‘ri kiritish: G‘isht va suvoq uchun ε ≈ 0,92–0,95; bo‘yalmagan '
          'yaltiroq metall (alyuminiy/po‘lat) uchun ε ≈ 0,10–0,25 — yaltiroq metallda teplovizor xato '
          'ko‘rsatadi (lenta yopishtirib o‘lchanadi). 4.4. O‘lchov xatoliklarini baholash (Pilipenko usuli) '
          'Har qanday asbobning o‘z aniqlik klassi bor. Auditor bitta nuqtada bir marta o‘lchab xulosa '
          'chiqarmasdan, kamida 3–5 marta o‘lchab o‘rtacha qiymatni oladi va nisbiy xatolikni (δ) nazorat '
          'qiladi: 4.1-formula. Nisbiy o‘lchov xatoligi va havo sarfi formulasi 𝛿= |𝑋o‘lch −𝑋haq| 𝑋haq · 100 '
          '% 𝐿havo = 3600 · 𝐹· 𝑣 Bu yerda: Lhavo — ventilyatsiya kanali havo sarfi (m³/soat); F — kanal '
          'ko‘ndalang kesim yuzasi (m²); v — termoanemometr bilan o‘lchangan o‘rtacha havo tezligi (m/s). '
          '4.1-amaliy masala. Ventilyatsiya kanalidan chiqib ketayotgan havo sarfini o‘lchash Sharti: O‘quv '
          'binosining chiqarish ventilyatsiyasi to‘g‘ri to‘rtburchak shaklda bo‘lib, o‘lchamlari 0,4 m × 0,5 '
          'm. Termoanemometr kanal kesimida o‘rtacha v = 3,5 m/s tezlikni ko‘rsatdi. Soatlik havo sarfini '
          '(m³/soat) toping. Yechish: 1. Kanal kesim yuzasi: F = 0,4 × 0,5 = 0,20 m². 2. Havo sarfi: Lhavo = '
          '3 600 × 0,20 × 3,5 = 2 520 m³/soat. Amaliy baho: Agar loyiha bo‘yicha bu xonaga atigi 1 500 '
          'm³/soat yetarli bo‘lsa, ortiqcha 1 020 m³/soat iliq havo tashqariga behuda haydalmoqda — chastota '
          'o‘zgartirgich (VFD) o‘rnatish kerak.',
  'formulas': ['δ = |X_o‘lch − X_haq|/X_haq · 100%', 'L_havo = 3600·F·v']},
 {'chapter': '4-dars. Izolyatsiyasiz quvur issiqlik yo‘qotishi (4.2-masala) va xulosa',
  'pages': (14, 14),
  'text': '4.2-amaliy masala. Quvur izolyatsiyasiz qismidan issiqlik yo‘qotishini pirometr bilan baholash '
          'Sharti: Qozonxonadagi izolyatsiyasiz po‘lat quvurning sirt harorati pirometr bilan o‘lchanganda '
          'ts = 78 °C, xona harorati esa tx = 18 °C chiqdi. Quvur yuzasi A = 12 m², issiqlik berish '
          'koeffitsiyenti α ≈ 11 Vt/(m²·K). Izolyatsiya qilingandan keyin sirt 28 °C ga tushsa, soatiga '
          'qancha issiqlik tejaladi? Yechish: 1. Hozirgi yo‘qotish: Q1 = α · A · (ts1 − tx) = 11 × 12 × (78 '
          '− 18) = 7 920 Vt (7,92 kVt). 2. Izolyatsiyadan keyin: Q2 = 11 × 12 × (28 − 18) = 1 320 Vt (1,32 '
          'kVt). 3. Tejalgan quvvat: 7,92 − 1,32 = 6,60 kVt (bir mavsumda 3 600 soatda ≈ 23 760 kVt·soat '
          'tejam!). 4-dars bo‘yicha esda tuting Barcha o‘lchov asboblari davlat qiyoslovidan (kalibrovkadan) '
          'o‘tgan bo‘lishi shart. Teplovizion tekshiruv ΔT ≥ 10–15 °C da, quyosh tushmagan va shamolsiz '
          'paytda o‘tkaziladi. Yaltiroq metall sirtlarda pirometr va teplovizor past ε tufayli xato '
          'ko‘rsatadi — mat lenta qo‘llang. O‘zini tekshirish savollari: 1. Nega yozda tush paytida quyosh '
          'tushib turgan tashqi devorni teplovizorda tekshirib bo‘lmaydi? 2. Qozonning tutun gazi tarkibini '
          'qaysi asbob o‘lchaydi va qanday ko‘rsatkichlarni chiqaradi? 3. Ultratovushli sarf o‘lchagichning '
          'quvurga o‘rnatiladigan oddiy hisoblagichdan asosiy afzalligi nimada?',
  'formulas': ['Q = α·A·(t_s − t_x)']},
 {'chapter': '5-dars. Bino qobig‘i issiqlik fizikasi: λ, R₀, U-qiymat va SHNQ 2.01.04-18/25 me’yorlari',
  'pages': (15, 15),
  'text': '5-DARS • BINO QOBIG‘I ISSIQLIK FIZIKASI Bino to‘suvchi konstruksiyalarining issiqlik fizikasi '
          '(SHNQ 2.01.04) Dars maqsadi: Bino qobig‘i (devor, tom, pol, deraza) orqali issiqlik o‘tish '
          'qarshiligi (R₀) va issiqlik o‘tkazuvchanlik koeffitsiyentini (U) hisoblash, SHNQ 2.01.04-18/25 '
          'talablari bilan solishtirish hamda issiqlik ko‘priklarini aniqlash. 5.1. Issiqlik himoyasining '
          'uchta asosiy kattaligi: λ, R₀ va U Binoni qishda issiq, yozda salqin saqlaydigan barcha tashqi '
          'elementlar (devor, tom, deraza, eshik, pol) birgalikda bino qobig‘i (to‘suvchi konstruksiyalar) '
          'deb ataladi. Qobiq sifatini baholash uchun atigi uchta fizik kattalikni bilish kifoya (Malyavina, '
          '2007): Issiqlik o‘tkazuvchanlik koeffitsiyenti (λ, Vt/(m·K)): Materialning o‘zidan issiqlikni '
          'qanchalik tez o‘tkazishi. λ qancha kichik bo‘lsa, material shuncha yaxshi issiqlik saqlaydi! '
          'Masalan: temir-beton λ ≈ 1,70; pishgan g‘isht λ ≈ 0,58–0,70; bazalt paxta (minvata) yoki '
          'penopolistirol (XPS) λ ≈ 0,035– 0,042 Vt/(m·K). Issiqlik uzatishga qarshilik (R₀, m²·K/Vt): Butun '
          'devor qatlamlarining issiqlik chiqib ketishiga ko‘rsatadigan umumiy to‘sig‘i. R₀ qancha katta '
          'bo‘lsa, bino shuncha issiq! Issiqlik uzatish koeffitsiyenti (U = 1/R₀, Vt/(m²·K)): Yevropa va '
          'xalqaro standartlarda qo‘llaniladigan teskari kattalik. U qancha kichik bo‘lsa, issiqlik '
          'yo‘qotilishi shuncha kam! 5.1-formula. Ko‘p qatlamli devorning issiqlik uzatishga qarshiligi (R₀) '
          'va U- qiymati 𝑅0 = 1 𝛼ich + 𝑛 ∑ 𝑖= 1 𝛿𝑖 𝜆𝑖 + 1 𝛼tash 𝑈= 1 𝑅0 Bu yerda: αich = 8,7 Vt/(m²·K) '
          '(ichki sirt); αtash = 23 Vt/(m²·K) (tashqi sirt); δi — har bir qatlam qalinligi (metrda!); λi — '
          'qatlamning issiqlik o‘tkazuvchanligi. 5.2. SHNQ 2.01.04-18 / SHNQ 2.01.04-25 me’yorlari va '
          'materiallar O‘zbekistonda binolarning issiqlik himoyasi SHNQ 2.01.04-2018 (hamda 2027-yil '
          '8-yanvardan kuchga kiruvchi yangi SHNQ 2.01.04-25) bilan tartibga solinadi. Ushbu normaga ko‘ra, '
          'zamonaviy issiqlik izolyatsiya materiallari uchun λ ≤ 0,06 Vt/(m·K) talabi hamda energiya '
          'tejamkor 2–3 qavatli (Low-E qoplamali, GOST 24866-2014) oynalar qo‘llanilishi tavsiya etiladi. '
          'Konstruksiya elementi Eski binolar (haqiqiy R₀) Tavsiya etilgan me’yor (Toshkent, R₀tal) '
          'Yaxshilash chorasi Tashqi devor (38–40 sm g‘isht) 0,70–0,85 m²·K/Vt 2,20–2,60 m²·K/Vt 8–10 sm '
          'bazalt paxta / XPS',
  'formulas': ['R₀ = 1/8,7 + Σ(δ_i/λ_i) + 1/23', 'U = 1/R₀']},
 {'chapter': '5-dars. SHNQ 2.01.04 jadvali, issiqlik ko‘priklari, shudring nuqtasi va tashqi izolyatsiya '
             '(5.1-rasm)',
  'pages': (16, 16),
  'text': 'Konstruksiya elementi Eski binolar (haqiqiy R₀) Tavsiya etilgan me’yor (Toshkent, R₀tal) '
          'Yaxshilash chorasi Tom / chordoq yopmasi 1,10–1,60 m²·K/Vt 3,20–3,60 m²·K/Vt 12–15 sm '
          'mineral/bazalt paxta Derazalar 0,32–0,42 (eski yog‘och / 1 kam.) 0,55–0,70 m²·K/Vt 2 kamerali '
          'Low-E + argon Pol (yer ustida/yerto‘la ustida) 0,60–1,00 m²·K/Vt 2,00–2,40 m²·K/Vt 5–8 sm XPS '
          'plita 5.3. Issiqlik ko‘priklari va shudring nuqtasi Issiqlik ko‘prigi (thermal bridge) — bu '
          'devorning qolgan qismiga qaraganda issiqlikni ancha tez o‘tkazib yuboradigan mahalliy zaif '
          'nuqtadir. Eng ko‘p uchraydigan issiqlik ko‘priklari: izolyatsiyalanmagan temir-beton ustunlar '
          '(kolonnalar), balkon plitalari, deraza romi atrofidagi bo‘shliqlar va poydevor tutashuv joylari. '
          'Issiqlik ko‘prigi ichki sirtda haroratni pasaytirib yuboradi; sirt harorati shudring nuqtasidan '
          '(masalan, xona 20 °C va 55% namlikda ≈ 10,7 °C) pastga tushsa, devor namlanib mog‘or bosadi. '
          'ICHKI XONA +20 °C Suvoq 2 sm Pishgan g‘isht (40 sm) λ = 0,64 Vt/(m·K) Bazalt paxta 10 sm (λ=0,04) '
          'TASHQI HAVO −10 °C Harorat egri chizig‘i: Asosiy tushish bazalt izolyatsiya qatlamida sodir '
          'bo‘ladi G‘isht iliq zonada qoladi! 5.1-rasm. Tashqi tomondan 10 sm bazalt paxta bilan '
          'izolyatsiyalangan g‘isht devor kesimi va harorat taqsimoti. Nega izolyatsiyani tashqi tomondan '
          'qo‘yish afzal? Izolyatsiya tashqi tomondan qo‘yilganda asosiy g‘isht/beton devor iliq zonada '
          'qoladi, qishda muzlab yorilmaydi va shudring nuqtasi xonadan uzoqda — tashqi qatlamda joylashadi. '
          'Ichki izolyatsiya esa devorni sovuqda qoldirib, ichki mog‘or xavfini oshiradi. 5.1-amaliy masala. '
          '40 sm g‘isht devorning izolyatsiyasiz va izolyatsiyali R₀ qiymati Sharti: 40 sm (0,40 m) pishgan '
          'g‘isht devor (λ = 0,64 Vt/(m·K)) va 2 sm ichki suvoq (λ = 0,80 Vt/(m·K)). (1) Hozirgi R0 va U ni '
          'toping. (2) Tashqarisiga 10 sm (0,10 m) bazalt paxta (λ = 0,040 Vt/(m·K)) qo‘yilsa, issiqlik '
          'yo‘qotilishi necha baravar kamayadi?',
  'formulas': ['λ ≤ 0,06 Vt/(m·K)']},
 {'chapter': '5-dars. 40 sm g‘isht devor + 10 sm bazalt paxta (5.1-masala) va Low-E deraza (5.2-masala)',
  'pages': (17, 17),
  'text': 'Yechish: 1. Izolyatsiyasiz: R0,1 = 1/8,7 + 0,02/0,80 + 0,40/0,64 + 1/23 = 0,115 + 0,025 + 0,625 + '
          '0,043 = 0,808 m²·K/Vt; U1 = 1 / 0,808 = 1,24 Vt/(m²·K). 2. 10 sm bazalt bilan: Qo‘shimcha '
          'qarshilik Riz = 0,10 / 0,040 = 2,50 m²·K/Vt. Jami R0,2 = 0,808 + 2,50 = 3,308 m²·K/Vt; U2 = 1 / '
          '3,308 = 0,30 Vt/(m²·K). 3. Samara: 3,308 / 0,808 = 4,1 baravar (devor orqali issiqlik '
          'yo‘qotilishi 75% ga kamayadi!). 5.2-amaliy masala. Deraza almashtirishning soatlik quvvat tejami '
          'Sharti: 242 m² uyda derazalar umumiy maydoni 30,72 m². Eski derazalar R0,1 = 0,38 m²·K/Vt, yangi '
          '2 kamerali Low-E derazalar R0,2 = 0,65 m²·K/Vt. Tashqi harorat −5 °C, ichki harorat +20 °C (ΔT = '
          '25 K) bo‘lganda issiqlik oqimi qanchaga kamayadi? Yechish: 1. Eski derazalar: Q1 = 30,72 × 25 / '
          '0,38 = 2 021 Vt. 2. Yangi derazalar: Q2 = 30,72 × 25 / 0,65 = 1 182 Vt. 3. Tejam: 2 021 − 1 182 = '
          '839 Vt (41,5% kamayish). 5-dars bo‘yicha esda tuting λ kichik = yaxshi izolyatsiya; R₀ katta = '
          'issiq bino; U = 1/R₀ kichik = kam yo‘qotish. 10 sm bazalt paxta (R = 2,50) issiqlik saqlash '
          'bo‘yicha qariyb 1,6 metr qalinlikdagi g‘isht devorga teng. Issiqlik ko‘priklarini bartaraf etish '
          'ham energiyani tejaydi, ham devordagi mog‘orning oldini oladi. O‘zini tekshirish savollari: 1. '
          'Devor qalinligini 2 baravar oshirsak, uning issiqlik qarshiligi R qanday o‘zgaradi? 2. Nega '
          'tashqi izolyatsiya ichki izolyatsiyadan konstruktiv va gigiyenik jihatdan ustun? 3. Issiqlik '
          'ko‘prigi nima va u binoning qaysi joylarida ko‘p uchraydi?',
  'formulas': ['R₀,₁ = 0,808 → R₀,₂ = 3,308 m²·K/Vt (4,1×)']},
 {'chapter': '6-dars. Binoning issiqlik balansi va issiqlik yo‘qotish tuzilmasi (6.1-rasm)',
  'pages': (18, 18),
  'text': '6-DARS • ISSIQLIK BALANSI Binoning issiqlik balansi va issiqlik yo‘qotishlarini hisoblash Dars '
          'maqsadi: Binodan issiqlik qayerlardan chiqib ketishini (transmissiya va infiltratsiya), isitish '
          'davri daraja-sutkalarini (GSOP/HDD) hamda yillik isitish energiyasi ehtiyojini SHNQ 2.01.18-24 '
          'bo‘yicha hisoblashni o‘rganish. 6.1. Issiqlik qayerdan chiqib ketadi? Qishda bino ichidagi '
          'haroratni +20 °C da ushlab turish uchun qozonxona yoki markaziy tarmoqdan beriladigan issiqlik '
          'ikkita asosiy kanal orqali tashqariga chiqib ketadi: (1) transmissiya yo‘qotishlari (Qtr) — '
          'devor, tom, deraza, eshik va pol orqali bevosita o‘tib ketadigan issiqlik; (2) infiltratsiya va '
          'ventilyatsiya yo‘qotishlari (Qvent) — deraza tirqishlaridan kiradigan sovuq havo va shamollatish '
          'orqali chiqib ketadigan iliq havo. 6.1-rasm. O‘zbekistondagi izolyatsiyalanmagan tipik turar joy '
          'binosida issiqlik yo‘qotishlarining tarkibiy taqsimoti. 6.2. Isitish davri daraja-sutkalari (GSOP '
          '/ HDD) tushunchasi Yillik isitish energiyasini hisoblash uchun har bir kunning ob-havosini '
          'alohida hisoblab o‘tirmasdan, qulay iqlim ko‘rsatkichi — Isitish davri daraja-sutkalari (GSOP / '
          'HDD) qo‘llaniladi. U isitish mavsumining davomiyligi (zis, sutka) va ichki-tashqi o‘rtacha '
          'harorat farqining ko‘paytmasiga teng:',
  'formulas': []},
 {'chapter': '6-dars. GSOP formulasi, O‘zbekiston shaharlari iqlimi (SHNQ 2.01.01-22) va 6.1-masala',
  'pages': (19, 19),
  'text': '6.1-formula. Daraja-sutkalar (GSOP) va binoning yillik isitish balansi GSOP = (𝑡ich −𝑡is ) · 𝑧is '
          '𝑄yil = 0,024 · GSOP · (𝐻tr + 𝐻vent ) −𝑄tush Bu yerda: 0,024 = 24 soat / 1000 (Vt dan kVt·soat ga '
          'o‘tish koeffitsiyenti); Htr = Σ(Ai / R0,i) — transmissiya o‘tkazuvchanligi (Vt/K); Hvent = 0,28 · '
          'cp · ρ · n · V ≈ 0,34 · n · V — ventilyatsiya o‘tkazuvchanligi (Vt/K); Qtush — ichki (odamlar, '
          'jihozlar) va quyosh issiqlik tushumlari (kVt·soat/yil). 6.3. O‘zbekiston shaharlari uchun iqlimiy '
          'parametrlar (SHNQ 2.01.01-22) O‘zbekiston hududi shimoldan janubga qarab keskin iqlimiy farqqa '
          'ega. Nukusda isitish mavsumi qariyb 160 kun davom etsa, Termizda 100 kundan ham kam bo‘ladi. Shu '
          'bois bino energiya me’yori har bir viloyatning GSOP qiymatiga bog‘lab olinadi: Shahar Isitish '
          'davri, zis (sutka) O‘rtacha harorat, tis (°C) GSOP (tich=20 °C da, °C·sutka) Nukus '
          '(Qoraqalpog‘iston) 158 −1,1 °C 3 334 Toshkent 133 +2,4 °C 2 341 Samarqand 136 +2,2 °C 2 421 '
          'Buxoro 126 +2,7 °C 2 180 Termiz (Surxondaryo) 96 +4,8 °C 1 459 6.4. Ichki va quyosh issiqlik '
          'tushumlari Binoni faqat qozon isitmaydi — ichkarida yashayotgan odamlar (har bir kishi tinch '
          'holatda ~80– 100 Vt), yoritish chiroqlari, maishiy texnika va janubiy derazalardan tushadigan '
          'quyosh nuri ham qo‘shimcha issiqlik beradi (Qtush). SHNQ 2.01.18-24 metodikasida ushbu tushumlar '
          'foydalanish koeffitsiyenti (η ≈ 0,80–0,85) bilan ayirib tashlanadi va sof isitish ehtiyoji '
          'olinadi. 6.1-amaliy masala. 242 m² uyning transmissiya issiqlik yo‘qotishini hisoblash Sharti: '
          'Toshkentdagi 242 m² uyning elementlari: devor 198 m² (R0 = 0,81), tom 242 m² (R0 = 2,60), deraza '
          '30,72 m² (R0 = 0,48), tashqi eshik 14,76 m² (R0 = 0,60), pol 242 m² (R0 = 1,40, pasaytirish '
          'koeffitsiyenti 0,6). Umumiy transmissiya o‘tkazuvchanligi Htr va yillik transmissiya yo‘qotishini '
          '(GSOP = 2 341) toping. Yechish: 1. Devor: 198 / 0,81 = 244,4 Vt/K; Tom: 242 / 2,60 = 93,1 Vt/K. '
          '2. Deraza: 30,72 / 0,48 = 64,0 Vt/K; Eshik: 14,76 / 0,60 = 24,6 Vt/K.',
  'formulas': ['GSOP = (t_ich − t_is)·z_is',
               'Q_yil = 0,024·GSOP·(H_tr + H_vent) − Q_tush',
               'H_vent ≈ 0,34·n·V']},
 {'chapter': '6-dars. 242 m² uyning transmissiya, ventilyatsiya va qozon gaz sarfi (6.1–6.2 masalalar)',
  'pages': (20, 20),
  'text': '3. Pol: (242 / 1,40) × 0,6 = 103,7 Vt/K. 4. Jami: Htr = 244,4 + 93,1 + 64,0 + 24,6 + 103,7 = '
          '529,8 Vt/K. 5. Yillik transmissiya yo‘qotishi: Qtr = 0,024 × 2 341 × 529,8 = 29 766 kVt·soat/yil. '
          '6.2-amaliy masala. Ventilyatsiya yo‘qotishi va qozon gaz sarfini topish Sharti: Yuqoridagi uyning '
          'hajmi V = 726 m³ (balandligi 3 m), havo almashinuv karraligi n = 0,5 soat⁻¹. Ichki va quyosh '
          'tushumlari Qtush = 6 800 kVt·soat/yil, qozon FIKi ηqoz = 0,90. Yillik sof isitish ehtiyoji va '
          'zarur tabiiy gaz hajmini toping. Yechish: 1. Ventilyatsiya o‘tkazuvchanligi: Hvent = 0,34 × 0,5 × '
          '726 = 123,4 Vt/K. 2. Yillik ventilyatsiya yo‘qotishi: Qvent = 0,024 × 2 341 × 123,4 = 6 933 '
          'kVt·soat/yil. 3. Sof isitish ehtiyoji: Qis = 29 766 + 6 933 − 6 800 = 29 899 kVt·soat/yil. 4. '
          'Zarur tabiiy gaz: Vgaz = 29 899 / (9,239 × 0,90) = 3 596 m³/yil. 6-dars bo‘yicha esda tuting '
          'Binodan issiqlik transmissiya (qobiq orqali) va ventilyatsiya/infiltratsiya (havo orqali) '
          'yo‘qoladi. GSOP (daraja-sutka) hudud iqlimini bitta sonda ifodalaydi: Toshkentda ~2 341, Nukusda '
          '~3 334 °C·sutka. Gaz sarfini hisoblashda albatta qozon FIKini (0,82–0,95) va issiq suv gazini '
          'isitishdan ajratib oling. O‘zini tekshirish savollari: 1. Nega bir xil loyihadagi bino Nukusda '
          'Termizga qaraganda 2 baravardan ko‘proq isitish energiyasi sarflaydi? 2. Xona haroratini qishda '
          '+22 °C dan +20 °C ga tushirish isitish sarfini taxminan necha foizga kamaytiradi? 3. Deraza '
          'tirqishlarini zichlash qaysi issiqlik yo‘qotish turini kamaytiradi?',
  'formulas': ['H_tr = 529,8 Vt/K', 'Q_is = 29899 kVt·s/yil', 'V_gaz = 3596 m³/yil']},
 {'chapter': '7-dars. Elektr tizimlari auditi, LED yoritish (100–140 lm/Vt) va elektr motorlarda VFD kubik '
             'qonuni',
  'pages': (21, 21),
  'text': '7-DARS • ELEKTR TIZIMLARI AUDITI Elektr ta’minoti, yoritish, elektr motorlar va reaktiv quvvat '
          'auditi Dars maqsadi: Elektr yuklama grafigini tahlil qilish, yoritishni LED ga o‘tkazish, elektr '
          'motorlarda chastota o‘zgartirgich (VFD) samarasini hisoblash hamda reaktiv quvvat (cos φ) '
          'kompensatsiyasini tushunish. 7.1. Elektr energiyasi qayerlarda isrof bo‘ladi? Binolar va sanoat '
          'korxonalarida elektr energiyasi asosan to‘rt yo‘nalishda sarflanadi: elektr yuritmalar (nasos, '
          'ventilyator, kompressor — sanoatda 60–70%), yoritish (jamoat binolarida 25–40%), '
          'sovutish/konditsiyalash va texnologik/maishiy jihozlar. Elektr auditida auditor uchta asosiy '
          'manbani tekshiradi: (1) eskirgan chiroqlar; (2) yarim yuklamada to‘liq tezlikda aylanayotgan '
          'nasos va motorlar; (3) past quvvat koeffitsiyenti (cos φ) va fazalar nomutanosibligi. 7.2. '
          'Yoritish tizimi auditi va LED modernizatsiyasi Chiroqning energiya samaradorligi uning yorug‘lik '
          'berish ko‘rsatkichi (lyumen/Vatt — lm/Vt) bilan o‘lchanadi. Oddiy cho‘g‘lanma lampa iste’mol '
          'qilgan elektrning 90% ini issiqlikka aylantirib, bor-yo‘g‘i 12–15 lm/Vt beradi. Zamonaviy sifatli '
          'LED chiroqlar esa 100–140 lm/Vt beradi va bir xil yorug‘likni 6–8 baravar kam elektr bilan '
          'yaratadi. Chiroq turi Yorug‘lik unumi (lm/Vt) Xizmat muddati (soat) Audit tavsiyasi Cho‘g‘lanma '
          'lampa 10–15 1 000 Zudlik bilan LED ga almashtirish (qoplanish <1 yil) Lyuminessent (LBC/T8) 55–75 '
          '8 000–10 000 LED naycha/panelga o‘tkazish (40–50% tejam) DRL / Natriy (ko‘cha) 50–90 12 000 '
          'Ko‘cha LED chiroq + foto- relega almashtirish Zamonaviy LED 100–140 35 000–50 000 '
          'Harakat/yorug‘lik datchiklari bilan qo‘llash 7.3. Elektr motorlar va chastota o‘zgartirgich (VFD) '
          'siri Nasos va ventilyatorlar uchun tabiatning ajoyib qonuni — kubik qonun amal qiladi: agar nasos '
          'aylanish tezligini (n) chastota o‘zgartirgich (VFD / ChO‘) yordamida atigi 20% ga kamaytirsangiz '
          '(ya’ni 80% tezlikda ishlatsangiz), uning elektr quvvati 20% ga emas, balki 49% ga kamayadi! '
          'Sababi quvvat tezlikning kubiga proporsionaldir:',
  'formulas': []},
 {'chapter': '7-dars. Kubik qonun, cos φ kompensatsiyasi (UKRM) va 7.1–7.2 amaliy masalalar (LED va 15 kVt '
             'VFD)',
  'pages': (22, 22),
  'text': '7.1-formula. Nasos va ventilyatorlarning kubik qonuni hamda quvvat koeffitsiyenti 𝑃2 𝑃1 = 𝑛2 𝑛1 3 '
          'cos𝜑= 𝑃 𝑆= 𝑃 √𝑃2 + 𝑄2 Bu yerda: P — aktiv quvvat (kVt, foydali ish); Q — reaktiv quvvat (kVAr, '
          'magnit maydon uchun); S — to‘la quvvat (kVA). 7.4. Reaktiv quvvat va cos φ kompensatsiyasi Elektr '
          'motorlar va transformatorlar ishlashi uchun aktiv quvvatdan (P) tashqari magnit maydon '
          'yaratadigan reaktiv quvvat (Q) ham oladi. Agar cos φ < 0,92 bo‘lsa, kabel va transformatorlardan '
          'ortiqcha tok oqib, qiziydi va energiya ta’minoti korxonasi reaktiv energiya uchun jarima (ustama) '
          'qo‘llaydi. Yechim oddiy: avtomatik kondensator qurilmasi (UKRM) o‘rnatilib, cos φ ≥ 0,95 ga '
          'ko‘tariladi — bu tadbir odatda 1–1,5 yilda o‘zini to‘liq qoplaydi. 7.1-amaliy masala. O‘quv '
          'binosida 200 ta chiroqni LED ga almashtirish Sharti: Universitet korpusida 200 dona 36 Vt li eski '
          'lyuminessent chiroq (ballast bilan 42 Vt) kuniga 8 soat, yiliga 260 kun yonadi. Ularni 18 Vt li '
          'LED chiroqlarga almashtirish (1 donasi 65 000 so‘m) yiliga qancha elektr va pul tejaydi? (II '
          'guruh tarifi: 1 100 so‘m/kVt·soat). Yechish: 1. Quvvat farqi: ΔP = 200 × (42 − 18) Vt = 4 800 Vt '
          '= 4,8 kVt. 2. Yillik elektr tejami: ΔE = 4,8 kVt × (8 × 260 soat) = 4,8 × 2 080 = 9 984 '
          'kVt·soat/yil. 3. Yillik pul tejami: 9 984 × 1 100 = 10,98 mln so‘m/yil. 4. Xarajat va qoplanish: '
          '200 × 65 000 = 13,0 mln so‘m; SPP = 13,0 / 10,98 = 1,18 yil (14 oy)! 7.2-amaliy masala. 15 kVt li '
          'nasosga chastota o‘zgartirgich (VFD) o‘rnatish Sharti: Isitish tizimidagi 15 kVt quvvatli '
          'sirkulyatsiya nasosi yiliga 3 500 soat ishlaydi. VFD o‘rnatib uning o‘rtacha aylanish tezligini '
          '80% ga (n2/n1 = 0,80) tushirsak, yiliga qancha elektr tejaladi? Yechish: 1. Yangi quvvat: P2 = 15 '
          '× (0,80)³ = 15 × 0,512 = 7,68 kVt (samaradorlik tuzatmasi bilan ~8,1 kVt). 2. Yillik tejam: (15 − '
          '8,1) × 3 500 = 24 150 kVt·soat/yil (1 100 so‘mda ≈ 26,6 mln so‘m/yil). 7-dars bo‘yicha esda '
          'tuting LED chiroqlarga o‘tish va harakat datchiklari o‘rnatish eng tez qoplanadigan (1–1,5 yil) '
          'elektr chorasidir.',
  'formulas': ['P₂/P₁ = (n₂/n₁)³', 'cos φ = P / √(P² + Q²)']},
 {'chapter': '7-dars xulosasi: LED, VFD (−49% quvvat) va cos φ ≥ 0,95',
  'pages': (23, 23),
  'text': 'Kubik qonun: nasos/ventilyator tezligini 20% kamaytirish elektr sarfini qariyb 45–49% '
          'qisqartiradi. cos φ ni 0,95 dan yuqori ushlab turish tarmoq yo‘qotishlari va reaktiv energiya '
          'jarimalarini bartaraf etadi. O‘zini tekshirish savollari: 1. Nega lyuminessent chiroq quvvatini '
          'hisoblashda faqat lampa (36 Vt) emas, ballast (drossel) yo‘qotishi ham qo‘shiladi? 2. Nasos '
          'sarfini jo‘mrak (zadvijka) bilan bo‘g‘ish va VFD bilan boshqarish o‘rtasida qanday farq bor? 3. '
          'Kondensator qurilmasi (UKRM) korxona elektr tarmog‘ida qaysi ko‘rsatkichni yaxshilaydi?',
  'formulas': []},
 {'chapter': '8-dars. Qozonxona auditi (eski vs kondensatsion 95–98% FIK) va isitishda 4 arzon tejash usuli',
  'pages': (24, 24),
  'text': '8-DARS • ISSIQLIK TA’MINOTI VA HVAC AUDITI Isitish, shamollatish, konditsiyalash (HVAC) va '
          'qozonxona auditi Dars maqsadi: Qozonxona FIKi va tutun gazi yo‘qotishlarini baholash, isitish '
          'tarmog‘ini gidravlik muvozanatlash, konditsioner va issiqlik nasoslarining COP/EER '
          'ko‘rsatkichlarini to‘g‘ri hisoblashni o‘rganish. 8.1. Qozonxona auditi: issiqlik qayerda '
          'yo‘qoladi? Ko‘pgina bino va korxonalarda energiya xarajatining 60–75% qismi qozonxona hissasiga '
          'to‘g‘ri keladi. Qozonning haqiqiy foydali ish koeffitsiyenti (FIK, ηqoz) pasportdagidan 8–15% '
          'past bo‘lishi odatiy holdir. Asosiy yo‘qotish — tutun gazlari bilan chiqib ketadigan issiqlik '
          '(q2). Oddiy muhandislik qoidasi: tutun gazi haroratini har 20 °C ga pasaytirish qozon FIKini '
          'qariyb 1% ga oshiradi! Qozon turi Amaldagi FIK Tutun harorati Auditda tekshiriladigan asosiy '
          'nuqta Eski cho‘yan / po‘lat qozon 72–80% 200–280 °C Quyqa (nakip), ortiqcha havo (O₂ > 7%), '
          'izolyatsiya Zamonaviy an’anaviy gaz qozoni 88–92% 120–160 °C Gorelka sozlashi (O₂ = 2– 4%), '
          'ob-havo avtomatikasi Kondensatsion gaz qozoni 95–98%* 45–65 °C Qaytish suvi <55 °C bo‘lishi '
          '(kondensatsiya rejimi) *Pastki yonish issiqligi bo‘yicha shartli FIK 102–107% deb yoziladi; '
          'yuqori yonish issiqligi bo‘yicha esa fizik chegarada 95–98% ni tashkil etadi. 8.2. Isitish '
          'tizimidagi eng arzon tejash usullari 1. Ob-havoga bog‘liq avtomatika (pogodozavisimiy '
          'regulyator): Tashqarida havo +10 °C ga iliganda ham qozon suvni 75 °C da haydab tursa, xonalar '
          'haddan tashqari qizib, odamlar derazani ochib qo‘yadi. Avtomatika tashqi haroratga qarab suv '
          'haroratini pasaytiradi va 10–15% gaz tejaydi. 2. Gidravlik balanslash va termostatik klapanlar: '
          'Ko‘p qavatli binolarda birinchi qavat issiq, oxirgi qavat sovuq bo‘lishi muvozanat yo‘qligidan '
          'dalolat beradi. Balanslash klapanlari va radiator termostatlari issiqlikni barcha xonalarga teng '
          'taqsimlaydi. 3. Quvur va armatura izolyatsiyasi: Yerto‘la va qozonxonadagi ochiq quvurlarni 30–50 '
          'mm mineral paxta yoki kauchuk bilan o‘rash 1–2 yilda o‘zini qoplaydi. 4. Qozon ichki yuzasini '
          'quyqadan (nakip) tozalash: Atigi 1 mm quyqa qatlami issiqlik o‘tishini keskin yomonlashtirib, '
          'yoqilg‘i sarfini 3–5% ga oshirib yuboradi.',
  'formulas': ['1 mm quyqa → +3–5% gaz isrofi', 't_qayt < 55 °C']},
 {'chapter': '8-dars. Issiqlik nasoslari (COP/EER), O‘zbekiston progressiv tariflari va 8.1–8.2 amaliy '
             'masalalar',
  'pages': (25, 25),
  'text': '8.3. Konditsioner va issiqlik nasoslari: COP va EER Konditsioner va issiqlik nasoslari elektrdan '
          'issiqlik «yaratmaydi», balki issiqlikni bir joydan ikkinchi joyga ko‘chiradi. Shu sababli '
          'ularning samaradorligi FIK bilan emas, balki COP (isitish koeffitsiyenti) va EER (sovutish '
          'koeffitsiyenti) bilan o‘lchanadi. Agar issiqlik nasosining COP = 3,5 bo‘lsa, u 1 kVt·soat elektr '
          'sarflab uyga 3,5 kVt·soat issiqlik olib kiradi. 8.1-formula. Issiqlik nasosi COP ko‘rsatkichi va '
          'qozon bilan iqtisodiy solishtirish COP = 𝑄issiq 𝐸elektr 𝐶1 kVt·s = 𝑇elektr COP Bu yerda: C1 kVt·s '
          '— 1 kVt·soat issiqlikning tannarxi (so‘m/kVt·soat); Telektr — elektr energiyasi tarifi '
          '(so‘m/kVt·soat). O‘zbekiston tariflarida muhim ogohlantirish! Aholi uy-joylarida tabiiy gaz va '
          'elektrning progressiv (bosqichli) tariflari qo‘llaniladi. Elektr sarfi yuqori bosqichga (1 600–2 '
          '200 so‘m/kVt·soat) chiqib ketsa, issiqlik nasosining elektr to‘lovi kutilganidan keskin oshib '
          'ketishi mumkin! Shuning uchun O‘zbekistonda issiqlik nasosini quyosh FES bilan birgalikda (yoki '
          'gazsiz hududlarda, VMQ-673 ning 40% subsidiyasi bilan) o‘rnatish iqtisodiy jihatdan eng to‘g‘ri '
          'yechimdir. 8.1-amaliy masala. Eski qozonni kondensatsion qozonga almashtirish tejami Sharti: Bino '
          'isitish ehtiyoji Qis = 120 000 kVt·soat/yil. Eski qozon FIKi η1 = 0,78; yangi kondensatsion qozon '
          'FIKi η2 = 0,95. Yiliga necha m³ tabiiy gaz tejaladi? Yechish: 1. Eski qozon gazi: V1 = 120 000 / '
          '(9,239 × 0,78) = 16 652 m³/yil. 2. Yangi qozon gazi: V2 = 120 000 / (9,239 × 0,95) = 13 672 '
          'm³/yil. 3. Tejalgan gaz: 16 652 − 13 672 = 2 980 m³/yil (17,9% tejam!). 8.2-amaliy masala. '
          'Issiqlik nasosi va elektr qozonni taqqoslash Sharti: Gaz tarmog‘i yetib bormagan hududda bino '
          'yiliga 30 000 kVt·soat issiqlik talab qiladi. Oddiy elektr qozon (FIK = 0,98) va havo-suv '
          'issiqlik nasosi (o‘rtacha mavsumiy SCOP = 3,0) qancha elektr sarflaydi? Yechish: 1. Oddiy elektr '
          'qozon: 30 000 / 0,98 = 30 612 kVt·soat/yil. 2. Issiqlik nasosi: 30 000 / 3,0 = 10 000 '
          'kVt·soat/yil. 3. Tejam: 20 612 kVt·soat/yil (elektr xarajati 3 baravar kamayadi!).',
  'formulas': ['COP = Q_issiq / E_elektr', 'C_1kVt·s = T_elektr / COP']},
 {'chapter': '8-dars xulosasi: tutun harorati (−20 °C → +1% FIK), quyqa va issiqlik nasosi',
  'pages': (26, 26),
  'text': '8-dars bo‘yicha esda tuting Tutun haroratini 20 °C ga pasaytirish qozon FIKini ~1% oshiradi; 1 mm '
          'quyqa esa 3–5% gaz isrofiga olib keladi. Ob-havo avtomatikasi, gidravlik balanslash va quvur '
          'izolyatsiyasi eng arzon issiqlik tejash choralaridir. Issiqlik nasosi oddiy elektr isitkichdan 3 '
          'baravar tejamkor, lekin O‘zbekistonda progressiv elektr tarifini albatta hisobga oling. O‘zini '
          'tekshirish savollari: 1. Kondensatsion qozon yuqori FIKda ishlashi uchun qaytish suvi harorati '
          'necha gradusdan past bo‘lishi kerak? 2. Nega ko‘p qavatli binoda gidravlik balanslashsiz birinchi '
          'qavat issiq, oxirgi qavat sovuq bo‘ladi? 3. COP = 3,5 degani fizik jihatdan nimani anglatadi?',
  'formulas': []},
 {'chapter': '9-dars. Energiya tejash tadbirlarining (ECM) 3 toifasi va SPP grafigi (9.1-rasm)',
  'pages': (27, 27),
  'text': '9-DARS • ECM VA IQTISODIY TAHLIL Energiya tejash tadbirlari (ECM), iqtisodiy tahlil va VMQ-673 '
          'subsidiyalari Dars maqsadi: Energiya tejash tadbirlarini (ECM) xarajat darajasiga ko‘ra saralash, '
          'oddiy qoplanish muddati (SPP) va sof joriy qiymatni (NPV) hisoblash hamda O‘zbekistonning VMQ-673 '
          'davlat subsidiya mexanizmini amalda qo‘llash. 9.1. Energiya tejash tadbirlarining (ECM) 3 toifasi '
          'Yaxshi energiya auditori buyurtmachiga faqat qimmatbaho rekonstruksiyani emas, balki uch '
          'bosqichli, real bajariladigan Energiya tejash tadbirlari (ECM — Energy Conservation Measures) '
          'rejasini taklif etadi: 1. Xarajatsiz va tashkiliy choralar (0–6 oy): Xona haroratini sozlash, '
          'tungi/dam olish kunlari keraksiz chiroq va uskunalarni o‘chirish, eshiklarga prujina (dovodchik) '
          'qo‘yish, qozon rejimini sozlash (5–10% tejam). 2. Kam xarajatli, tez qoplanadigan choralar (1–3 '
          'yil): LED yoritish, quvur izolyatsiyasi, VFD o‘rnatish, reaktiv quvvat kompensatsiyasi (UKRM), '
          'deraza zichlagichlari (10–25% tejam). 3. Kapital (investitsion) choralar (4–10+ yil): Tashqi '
          'devor va tomni to‘liq izolyatsiyalash, derazalarni Low-E ga almashtirish, quyosh FES va issiqlik '
          'nasosi o‘rnatish (25–50% tejam). 9.1-rasm. O‘zbekiston sharoitida asosiy energiya tejash '
          'tadbirlarining (ECM) o‘rtacha oddiy qoplanish muddati (SPP). 9.2. Iqtisodiy baholashning asosiy '
          'ko‘rsatkichlari: SPP va NPV Har bir ECM tadbirining foydaliligini buyurtmachiga isbotlash uchun '
          'ikkita asosiy moliyaviy ko‘rsatkich hisoblanadi: Oddiy qoplanish muddati (SPP) — sarflangan pul '
          'necha yilda qaytishini',
  'formulas': []},
 {'chapter': '9-dars. Iqtisodiy baholash (SPP, NPV), VMQ-673/277 subsidiyalari (100%/20%/40%) va tadbirlar '
             'o‘zaro ta’siri',
  'pages': (28, 28),
  'text': 'ko‘rsatadi; Sof joriy qiymat (NPV) — pulning vaqt bo‘yicha qiymatini (diskont stavkasi r) '
          'inobatga olib, loyihaning butun xizmat muddatidagi sof foydasini ko‘rsatadi. 9.1-formula. Oddiy '
          'qoplanish muddati (SPP) va Sof joriy qiymat (NPV) SPP = 𝐼0 𝑆yil NPV = 𝑁 ∑ 𝑡= 1 CF𝑡 ( 1 + 𝑟) 𝑡−𝐼0 '
          'Bu yerda: I0 — boshlang‘ich investitsiya (subsidiyani ayirgandan keyingi sof xarajat, so‘m); Syil '
          '— yillik pul tejami (so‘m/yil); CFt — t-yildagi sof pul oqimi; r — diskont stavkasi; N — xizmat '
          'muddati (yil). Agar NPV > 0 bo‘lsa, loyiha iqtisodiy jihatdan foydali! 9.3. O‘zbekistonda VMQ-673 '
          'va VMQ-277 davlat subsidiyalari (2025–2026) Vazirlar Mahkamasining 2025-yil 24-oktabrdagi 673-son '
          '(VMQ-673) va 2026-yil 3-iyundagi 277-son (VMQ-277) qarorlari aholi uy-joylarida energiya tejash '
          'tadbirlarining qoplanish muddatini keskin qisqartirdi: Yo‘nalish / Uskuna Subsidiya miqdori '
          'Asosiy shartlar va cheklovlar Uy-joy energiya auditi 100% 15 kun ichida bajariladi; xulosa 3 yil '
          'amal qiladi; narx: T = t0·(A/100)0,8. Quyosh paneli, geliokollektor, qozon 20% Energiya '
          'samaradorligi milliy agentligi platformasi orqali audit xulosasi asosida. Issiqlik nasosi 40% 50 '
          'BHM gacha chegarada; uskuna 1 yil ichida yechib olinsa subsidiya 100% qaytariladi. «Yashil '
          'ta’mir» krediti Foiz kompens. Uy-joyni izolyatsiyalash va energiya tejamkor ta’mirlash uchun '
          'imtiyozli kredit foiz qoplamasi. Tadbirlarning o‘zaro ta’sirini unutmang! Agar siz bir vaqtda ham '
          'binoni izolyatsiya qilsangiz (issiqlik talabini 30% kamaytiradi), ham eski qozonni '
          'almashtirsangiz (FIKni 18% oshiradi), umumiy tejam 30% + 18% = 48% emas, balki ketma-ket '
          'hisoblanadi: qolgan 70% issiqlikning 18% i tejaladi, jami 30% + 12,6% = 42,6%! Auditor har doim '
          'tadbirlarni o‘zaro ta’sirini hisobga olib, eng arzonidan boshlab ketma-ket hisoblaydi. 9.1-amaliy '
          'masala. VMQ-673 subsidiyasi bilan quyosh FES qoplanish muddati Sharti: Xonadonga 5 kVt quvvatli '
          'quyosh FES o‘rnatish narxi 32,5 mln so‘m. VMQ-673 bo‘yicha 20% subsidiya olinadi. FES yiliga 7 '
          '500 kVt·soat ishlab chiqarib, yiliga 6,75 mln so‘m iqtisodiy',
  'formulas': ['SPP = I₀ / S_yil', 'NPV = Σ CF_t/(1+r)^t − I₀', 'T = t₀·(A/100)^0,8']},
 {'chapter': '9-dars. VMQ-673 subsidiyali FES SPP (9.1-masala: 4,81 → 3,85 yil) va NPV (9.2-masala: +1,71 '
             'mln)',
  'pages': (29, 29),
  'text': 'foyda beradi. Subsidiyasiz va subsidiyali SPP ni taqqoslang. Yechish: 1. Subsidiyasiz SPP: 32,5 / '
          '6,75 = 4,81 yil. 2. 20% subsidiya miqdori: 32,5 × 0,20 = 6,5 mln so‘m; xonadon xarajati: 32,5 − '
          '6,5 = 26,0 mln so‘m. 3. Subsidiyali SPP: 26,0 / 6,75 = 3,85 yil (qariyb 1 yil tezroq qoplanadi!). '
          '9.2-amaliy masala. Oddiy NPV baholash (3 yillik loyiha) Sharti: Quvur izolyatsiyasi loyihasi I0 = '
          '12 mln so‘m turadi va 3 yil davomida har yili CF = 6 mln so‘m gaz tejaydi. Diskont stavkasi r = '
          '15% (0,15). Loyihaning NPV qiymatini toping. Yechish: 1. 1-yil: 6 / 1,15 = 5,22 mln; 2-yil: 6 / '
          '1,15² = 4,54 mln; 3-yil: 6 / 1,15³ = 3,95 mln so‘m. 2. Jami diskontlangan tushum: 5,22 + 4,54 + '
          '3,95 = 13,71 mln so‘m. 3. NPV = 13,71 − 12,0 = +1,71 mln so‘m (> 0) — loyiha moliyaviy jihatdan '
          'foydali! 9-dars bo‘yicha esda tuting ECM rejasini har doim xarajatsiz va tez qoplanadigan (1–3 '
          'yil) choralardan boshlab tartiblang. Bir nechta tadbir birga qo‘llanganda ularning o‘zaro ta’siri '
          '(ketma-ket qisqarish) hisobga olinishi shart. VMQ-673 orqali uy-joy auditi 100%, quyosh/qozon '
          '20%, issiqlik nasosi 40% subsidiyalanadi. O‘zini tekshirish savollari: 1. Oddiy qoplanish muddati '
          '(SPP) nima uchun uzoq muddatli loyihalarda NPV o‘rnini to‘liq bosa olmaydi? 2. VMQ-673 bo‘yicha '
          'subsidiya bilan o‘rnatilgan uskuna 1 yil ichida yechib olinsa qanday chora ko‘riladi? 3. Nega '
          'avval binoni izolyatsiya qilib, so‘ngra yangi qozon quvvatini tanlash to‘g‘riroq?',
  'formulas': ['SPP = 3,85 yil', 'NPV = +1,71 mln > 0']},
 {'chapter': '10-dars. VMQ-690 (2-ilova) bo‘yicha bino energiya toifasi (A–G) va og‘ish indeksi δ',
  'pages': (30, 30),
  'text': '10-DARS • TOIFALASH, PASPORT VA ISO 50001 Bino energiya toifasi (A–G), energetika pasporti va '
          'hisobot tayyorlash Dars maqsadi: VMQ-690 2-ilovasi bo‘yicha binoga A–G energiya samaradorligi '
          'toifasini berish, energetika pasporti va yakuniy hisobot tuzilmasini bilish hamda ISO 50001 '
          'energiya menejmentiga o‘tish yo‘lini tushunish. 10.1. Bino energiya samaradorligi toifasi (A–G) '
          'qanday aniqlanadi? 2024-yil 1-noyabrdan boshlab O‘zbekistonda maydoni 200 m² dan ortiq barcha '
          'bino va inshootlar uchun VMQ-690 (2-ilova) asosida yagona A, B, C, D, E, F, G energiya '
          'samaradorligi toifalash tizimi joriy etilgan. Toifa binoning haqiqiy yillik energiya iste’moli '
          '(Efakt) uning SHNQ 2.01.18-24 bo‘yicha etalon (me’yoriy) iste’molidan (Eetalon) necha foizga '
          'og‘ishiga qarab aniqlanadi: 10.1-formula. Energiya iste’moli og‘ish kattaligi (δ, %) 𝛿= 𝐸fakt '
          '−𝐸etalon 𝐸etalon · 100% Manfiy og‘ish (−%) — bino me’yordan kamroq energiya sarflaydi (samarador: '
          'A, B, C). Musbat og‘ish (+%) — bino me’yordan ko‘proq sarflaydi (isrofli: E, F, G). 10.1-rasm. '
          'O‘zbekiston Respublikasi VMQ-690 (2-ilova) bo‘yicha bino va inshootlarning A–G energiya '
          'samaradorligi shkalasi.',
  'formulas': ['δ = (E_fakt − E_etalon)/E_etalon · 100%']},
 {'chapter': '10-dars. A–G toifalar jadvali, 6 bo‘limli yakuniy hisobot va energetika pasporti (VMQ-690 '
             '58-band)',
  'pages': (31, 31),
  'text': 'Toifa Og‘ish kattaligi (δ, %) VMQ-690 (2-ilova) rasmiy tavsiyasi A −40% dan ko‘proq Iqtisodiy '
          'rag‘batlantirish mumkin bo‘lgan eng samarador bino B −40% dan −26% gacha Iqtisodiy '
          'rag‘batlantirish mumkin bo‘lgan energiya samarador bino C −25% dan −11% gacha Iqtisodiy '
          'rag‘batlantirish mumkin bo‘lgan energiya samarador bino D −10% dan +4% gacha Normal iste’mol E '
          '+5% dan +14% gacha Bino va inshootlarda issiqlik yo‘qotishlarini kamaytirish zarur F +15% dan '
          '+25% gacha Bino va inshootlarda issiqlik yo‘qotishlarini kamaytirish zarur G +25% dan ko‘proq '
          'Bino va inshootlarni mukammal ta’mirlash yoki rekonstruksiya qilish talab etiladi 10.2. Yakuniy '
          'hisobot va energetika pasporti tuzilmasi VMQ-690 ning 58-bandiga ko‘ra, hisobot va energetika '
          'pasporti Maxsus elektron platformada (korxonalar uchun «Energonazorat» da) ro‘yxatdan '
          'o‘tkazilmaguncha energiya auditi yakunlangan hisoblanmaydi. Sifatli hisobot 6 ta asosiy bo‘limdan '
          'iborat bo‘ladi: 1. Boshqaruv xulosasi (Executive Summary): Rahbarlar uchun 1–2 betlik qisqa '
          'xulosa — jami sarf, energiya toifasi, jami tejash potensiali (kVt·soat va so‘m) va umumiy '
          'qoplanish muddati. 2. Obyekt tavsifi va bazaviy iste’mol: Kadastr ma’lumotlari, 3–5 yillik '
          'faktura tahlili va energiya balansi. 3. Instrumental tekshiruv natijalari: Teplogrammalar, elektr '
          'analizator, gaz analizator va mikroiqlim o‘lchov bayonnomalari. 4. Muhandislik tizimlari tahlili: '
          'Bino qobig‘i (R0), isitish/HVAC, elektr va yoritish bo‘yicha nomuvofiqliklar sabablari. 5. '
          'Tashkiliy-texnik tadbirlar rejasi (ECM): Har bir chora bo‘yicha fizik tejam, pul tejami, '
          'investitsiya, SPP, NPV va CO₂ kamayishi jadvali. 6. Energetika pasporti: Tasdiqlangan shakl '
          'bo‘yicha bino/korxonaning rasmiy energetik ko‘rsatkichlari va A–G toifasi. 10.3. Auditdan so‘ng: '
          'ISO 50001 energiya menejmentiga o‘tish Energiya auditi — bu bir martalik «suratcha» '
          '(diagnostika). Tejalgan natijani yillar davomida saqlab qolish uchun korxona va yirik muassasalar '
          'xalqaro ISO 50001 energiya menejmenti tizimini (PDCA sikli: Rejalashtir → Bajar → Tekshir → '
          'Takomillashtir) joriy etadi. Auditda topilgan bazaviy chiziq (baseline) va EnPI ko‘rsatkichlari '
          'ISO 50001 ning tayyor poydevori bo‘lib xizmat qiladi.',
  'formulas': []},
 {'chapter': '10-dars. TTJ energiya toifasi (10.1-masala: G → C) va umumiy ECM paketi SPP (10.2-masala: 1,43 '
             'yil)',
  'pages': (32, 32),
  'text': '10.1-amaliy masala. Binoning VMQ-690 energiya toifasini aniqlash Sharti: Talabalar turar joyining '
          '(TTJ) haqiqiy solishtirma energiya iste’moli Efakt = 212 kVt·soat/(m²·yil), SHNQ 2.01.18-24 '
          'bo‘yicha etalon me’yori esa Eetalon = 160 kVt·soat/(m²·yil). (1) Binoning hozirgi toifasini '
          'aniqlang. (2) ECM tadbirlari bilan iste’mol 132 kVt·soat/(m²·yil) ga tushirilsa, bino qaysi '
          'toifaga o‘tadi? Yechish: 1. Hozirgi holat: δ1 = (212 − 160) / 160 × 100% = +32,5% → «G» toifa '
          '(+25% dan ko‘proq — mukammal ta’mir zarur). 2. ECM dan keyin: δ2 = (132 − 160) / 160 × 100% = '
          '−17,5% → «C» toifa (−25% dan −11% gacha — energiya samarador bino!). 10.2-amaliy masala. Yakuniy '
          'audit xulosasi uchun jami tejash paketini yig‘ish Sharti: Auditda 3 ta tadbir tanlandi: (1) LED '
          'yoritish — 13 mln so‘m, tejam 11 mln/yil; (2) Quvur izolyatsiyasi — 12 mln so‘m, tejam 8 mln/yil; '
          '(3) Ob-havo avtomatikasi — 25 mln so‘m, tejam 16 mln/yil. Paketning umumiy qoplanish muddatini '
          'toping. Yechish: 1. Jami investitsiya: 13 + 12 + 25 = 50 mln so‘m. 2. Jami yillik tejam: 11 + 8 + '
          '16 = 35 mln so‘m/yil. 3. Umumiy SPP: 50 / 35 = 1,43 yil (17 oy) — rahbariyat tasdiqlashi uchun '
          'juda jozibador paket! 10-dars bo‘yicha esda tuting VMQ-690 toifalari (A–G) haqiqiy iste’molning '
          'SHNQ 2.01.18 etalonidan foiz og‘ishi (δ, %) bo‘yicha beriladi. Hisobot va energetika pasporti '
          'Maxsus elektron platformada ro‘yxatdan o‘tkazilgach qonuniy kuchga kiradi. Audit natijalarini '
          'doimiy nazorat qilish uchun ISO 50001 (PDCA) tizimiga o‘tiladi. O‘zini tekshirish savollari: 1. '
          'Og‘ish kattaligi δ = −15% bo‘lgan bino VMQ-690 bo‘yicha qaysi toifaga kiradi? 2. Energetika '
          'pasporti elektron platformada ro‘yxatdan o‘tgandan keyin unga o‘zgartirish kiritish mumkinmi? 3. '
          'Energiya auditi bilan ISO 50001 energiya menejmenti o‘rtasidagi asosiy farq nimada?',
  'formulas': ['δ₁ = +32,5% (G)', 'δ₂ = −17,5% (C)', 'SPP = 1,43 yil']},
 {'chapter': 'Yakuniy ilova A.1–A.2. Energiya auditi tezkor formulalar jadvali va qonunchilik (O‘RQ-940, '
             'VMQ-690, VMQ-673)',
  'pages': (33, 33),
  'text': 'YAKUNIY ILOVA • TEZKOR MUHANDISLIK MA’LUMOTNOMASI Asosiy birliklar, formulalar va O‘zbekiston '
          'me’yoriy hujjatlari Ushbu yakuniy sahifa dala tekshiruvi va hisobot tayyorlash jarayonida '
          'energiya auditori eng ko‘p murojaat qiladigan aniq koeffitsiyentlar, formulalar va qonun '
          'hujjatlarini bitta joyda jamlaydi. A.1. Tezkor formulalar va konversiya jadvali Ko‘rsatkich '
          'Formula / Qiymat Amaliy izoh Asosiy konversiya 1 Gkal = 1 163 kVt·soat = 4,1868 GJ Issiqlik '
          'hisoblagichini kVt·soat ga o‘tkazish Shartli yoqilg‘i 1 t.sh.yo. = 8 141 kVt·soat = 29,308 GJ '
          'VMQ-690 majburiy chegara: ≥500 t.sh.yo. Tabiiy gaz ekvivalenti 1 m³ = 9,239 kVt·soat (33,26 MJ) '
          'Bino balansi uchun yagona qiymat CO₂ emissiya omili Elektr: 0,577 kg/kVt·s; Gaz: 1,96 kg/m³ '
          'O‘zbekiston tarmog‘i (IGES 2024) Issiqlik qarshiligi R0 = 1/8,7 + Σ(δi/λi) + 1/23; U = 1/R0 R0 '
          'katta = issiq bino (SHNQ 2.01.04) Daraja-sutka (GSOP) GSOP = (tich − tis) · zis Toshkent: 2 341; '
          'Nukus: 3 334 °C·sutka Kubik qonun (VFD) P2 / P1 = (n2 / n1)³ Tezlik −20% → quvvat ~−49% Issiqlik '
          'nasosi COP = Qissiq / Eelektr Odatda SCOP = 2,8–3,8 Oddiy qoplanish (SPP) SPP = I0 / Syil (yil) '
          'Tez qoplanish: ≤3–5 yil Bino og‘ish indeksi δ = (Efakt − Eetalon) / Eetalon × 100% A (<−40%) dan '
          'G (>+25%) gacha A.2. Qo‘llanmada tayanilgan asosiy hujjatlar va adabiyotlar 1. O‘RQ-940 '
          '(07.08.2024, 30.12.2025 tahr.): «Energiyani tejash, undan oqilona foydalanish va energiya '
          'samaradorligini oshirish to‘g‘risida»gi O‘zbekiston Respublikasi Qonuni. 2. VMQ-690 (19.10.2024): '
          '«Yoqilg‘i-energetika resurslari iste’molchilarini hamda bino va inshootlarni energiya iste’molini '
          'energiya auditidan o‘tkazish tartiblarini belgilash to‘g‘risida»gi Vazirlar Mahkamasi Qarori. 3. '
          'VMQ-673 (24.10.2025) va VMQ-277 (03.06.2026): Aholi uy-joylari energiya auditi (100% subsidiya), '
          'quyosh/qozon (20%) va issiqlik nasosi (40%) subsidiya hamda «yashil ta’mir» tartibi.',
  'formulas': ['1 Gkal = 1163 kVt·s',
               '1 t.sh.yo. = 8141 kVt·s',
               '1 m³ gaz = 9,239 kVt·s',
               'R₀ = 1/8,7 + Σ(δ/λ) + 1/23',
               'P₂/P₁ = (n₂/n₁)³',
               'SPP = I₀/S_yil',
               'δ = (E_fakt−E_etalon)/E_etalon·100%']},
 {'chapter': 'Yakuniy ilova A.2 davomi. Qurilish issiqlik texnikasi (SHNQ 2.01.04 / 2.01.18) va xalqaro '
             'standartlar (ISO 50001 / 50002)',
  'pages': (34, 34),
  'text': '4. SHNQ 2.01.04-18 / SHNQ 2.01.04-25: «Qurilish issiqlik texnikasi»; SHNQ 2.01.18-24: «Binolar va '
          'inshootlarni isitish, shamollatish va konditsiyalash uchun energiya sarfi me’yorlari»; SHNQ '
          '2.01.01-22: «Qurilish iqlimshunosligi». 5. N. V. Pilipenko (2016). Energeticheskoye obsledovaniye '
          'zdaniy i soorujeniy. Energoaudit. Sankt- Peterburg: ITMO Universiteti. 6. Ye. G. Malyavina '
          '(2007). Teplopoteri zdaniya: spravochnoye posobiye. Moskva: AVOK-PRESS. 7. Xalqaro standartlar: '
          'ISO 50002-1 (Energy audits), DIN EN 16247-1/2 (Energy audits — Buildings), ISO 50001 (Energy '
          'management systems).',
  'formulas': []}]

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
            existing.chapter_page_refs = [
                {"chapter": str(c["chapter"]), "pages": f"{c['pages'][0]}-{c['pages'][1]}"}
                for c in book_chunks
            ]
            existing.is_indexed = True

            existing_chunk_count = int(
                (
                    await session.execute(
                        select(func.count(DocumentChunk.id)).where(
                            DocumentChunk.document_id == existing.id
                        )
                    )
                ).scalar_one()
                or 0
            )
            if existing_chunk_count != len(book_chunks):
                await session.execute(
                    delete(DocumentChunk).where(DocumentChunk.document_id == existing.id)
                )
                for idx, ch in enumerate(book_chunks):
                    ch_text = f"{ch['chapter']}. {ch['text']}"
                    p_start, p_end = ch["pages"]
                    session.add(
                        DocumentChunk(
                            document_id=existing.id,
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
