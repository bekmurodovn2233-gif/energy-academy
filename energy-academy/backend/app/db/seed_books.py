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
