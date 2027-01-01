"""Authoritative 10-lesson curriculum, 50 topic quizzes (5 per lesson), and 15-question
final engineering exam for Module 1: Issiqlik energetikasi.

Rebuilt directly from the 43-page official Uzbek handbook
`Issiqlik_Energetikasi_10_Dars_Qollanma.pdf` with full Markdown sections,
LaTeX formulas, embedded 200-DPI diagrams, and solved engineering problems.
"""

from typing import Any

THERMAL_LESSONS: list[dict[str, Any]] = [{'order_index': 1,
  'title_i18n': {'uz': '1-dars. Issiqlik energetikasi nima? Holat parametrlari va SI birliklar '
                       'tizimi',
                 'ru': 'Урок 1. Теплоэнергетика, параметры состояния и система СИ',
                 'en': 'Lesson 1. Thermal Power Engineering, State Parameters & SI Units'},
  'content_i18n': {'uz': 'Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
                         'Dars maqsadi: Issiqlik energetikasining vazifasini tushunish, gaz va '
                         'bug‘ning asosiy holat parametrlarini (bosim, harorat, solishtirma hajm) '
                         'farqlash hamda SI birliklarida erkin hisoblashni o‘rganish.\n'
                         '\n'
                         '## 1.1. Issiqlik energetikasi nima bilan shug‘ullanadi?\n'
                         '\n'
                         'Issiqlik energetikasi — bu tabiiy yoqilg‘ilar (tabiiy gaz, ko‘mir, '
                         'mazut) yoki boshqa issiqlik manbalaridan olingan issiqlik energiyasini '
                         'elektr energiyasiga va binolarni isitish hamda sanoat ehtiyojlari uchun '
                         'zarur bo‘lgan issiqlikka aylantirish, uzatish va undan samarali '
                         'foydalanish haqidagi muhandislik sohasidir. O‘zbekistonda ishlab '
                         'chiqariladigan elektr energiyasining asosiy qismi va shaharlarning '
                         'markazlashtirilgan issiqlik ta’minoti aynan issiqlik elektr stansiyalari '
                         '(IES), issiqlik elektr markazlari (IEM) va qozonxonalar hissasiga '
                         'to‘g‘ri keladi. Sohani tushunish uchun bir oddiy zanjirni tasavvur '
                         'qiling: choynakda suv qaynatganingizda, gaz plitasidagi olovning '
                         'kimyoviy energiyasi suvga issiqlik sifatida o‘tadi, suv bug‘ga aylanadi '
                         'va bug‘ bosim hosil qilib choynak qopqog‘ini ko‘taradi. Katta elektr '
                         'stansiyasida ham xuddi shu hodisa yuz beradi — faqat choynak o‘rnida '
                         'qozon qurilmasi, qopqoq o‘rnida esa generatorni aylantiruvchi bug‘ '
                         'turbinasi ishlaydi. Bu jarayonlarda energiyani tashuvchi modda (suv, '
                         'bug‘, havo yoki yonish gazlari) ishchi jism deb ataladi. Yoqilg‘i '
                         '(Tabiiy gaz, ko‘mir) Qozon qurilmasi Issiqlik → Bug‘ Turbina / Tarmoq '
                         'Mexanik ish / Isitish Iste’molchi Elektr va Issiqlik\n'
                         '\n'
                         '![1.1-rasm. Absolyut, ortiqcha va vakuum bosim shkalasi hamda issiqlik '
                         'energetikasi aylanish zanjiri](/lessons/thermal/dars01_rasm01.png)\n'
                         '\n'
                         '## 1.2. Ishchi jismning asosiy holat parametrlari\n'
                         '\n'
                         'O. M. Rabinovich darsligining birinchi bobida ta’kidlanganidek, har '
                         'qanday gaz yoki bug‘ning ayni daqiqadagi fizik holatini bilish uchun '
                         'uchta asosiy kattalik — holat parametrlari yetarli bo‘ladi: bosim (p), '
                         'harorat (T) va solishtirma hajm (v). Bu uch parametr o‘zaro chambarchas '
                         'bog‘langan: ulardan ikkitasi ma’lum bo‘lsa, uchinchisini topish mumkin. '
                         '1) Solishtirma hajm (v) va zichlik (ρ) Solishtirma hajm — bu 1 kilogramm '
                         'modda egallagan hajm bo‘lib, SI tizimida m³/kg bilan o‘lchanadi. Uning '
                         'teskari qiymati zichlik (ρ, kg/m³) deyiladi — ya’ni 1 kub metr hajmdagi '
                         'moddaning massasi. Masalan, xona haroratidagi suvning zichligi qariyb '
                         '1000 kg/m³, uning solishtirma hajmi esa 0,001 m³/kg ga teng.\n'
                         '\n'
                         '### 1.1-formula. Solishtirma hajm va zichlik bog‘liqligi\n'
                         '\n'
                         '𝑣= 𝑉 𝑚= 1 𝜌 𝜌= 𝑚 𝑉= 1 𝑣 bu yerda: V — umumiy hajm (m³); m — modda '
                         'massasi (kg); v — solishtirma hajm (m³/kg); ρ — zichlik (kg/m³). 2) '
                         'Bosim (p): absolyut, ortiqcha va vakuum Bosim — bu gaz yoki suyuqlikning '
                         'idish devorining 1 kvadrat metr yuzasiga tik ravishda beradigan kuchi (p '
                         '= F / A). SI tizimida asosiy bosim birligi Paskal (Pa = N/m²) '
                         'hisoblanadi. Amaliyotda 1 Pa juda kichik bo‘lgani uchun kilopaskal (1 '
                         'kPa = 10³ Pa), megapaskal (1 MPa = 10⁶ Pa) va bar (1 bar = 10⁵ Pa = 0,1 '
                         'MPa) birliklari ko‘p qo‘llaniladi. Boshlovchilar eng ko‘p adashadigan '
                         'nuqta — manometr ko‘rsatkichi bilan absolyut bosimning farqidir. Quvur '
                         'yoki qozonga ulangan manometr har doim atmosfera bosimidan ortiqcha '
                         'bosimni (port) ko‘rsatadi. Termodinamik formulalarda esa faqat absolyut '
                         'bosim (pabs) ishlatiladi! Agar tizimdagi bosim atmosferadan past bo‘lsa '
                         '(masalan, bug‘ turbinasi kondensatorida), u holda vakuummetr '
                         'siyraklanish (vakuum) qiymatini (pvak) ko‘rsatadi.\n'
                         '\n'
                         '### 1.2-formula. Absolyut, ortiqcha va vakuum bosimlari bog‘liqligi\n'
                         '\n'
                         '𝑝abs = 𝑝bar + 𝑝ort 𝑝abs = 𝑝bar −𝑝vak bu yerda: pbar — barometrik '
                         '(atmosfera) bosim (normal sharoitda 101 325 Pa ≈ 0,1013 MPa ≈ 1 bar); '
                         'port — manometr ko‘rsatkichi; pvak — vakuummetr ko‘rsatkichi. 3) Harorat '
                         '(t va T): Selsiy va Kelvin shkalasi Harorat modda molekulalarining '
                         'issiqlik harakati jadalligini ko‘rsatadi. Kundalik hayotda va qozonxona '
                         'datchiklarida Selsiy shkalasi (t, °C) ishlatiladi, lekin '
                         'termodinamikaning barcha asosiy qonunlari absolyut Kelvin shkalasida (T, '
                         'K) yoziladi. Absolyut nol (0 K = −273,15 °C) nazariy jihatdan '
                         'molekulalar harakati to‘xtaydigan eng past haroratdir. Muhim qoida: '
                         'haroratning o‘zini hisoblaganda T = t + 273,15 (amaliy hisoblarda '
                         'ko‘pincha +273) qo‘shiladi, ammo haroratlar farqi (ΔT = Δt) ikkala '
                         'shkalada ham bir xil bo‘ladi! Masalan, suv 20 °C dan 70 °C gacha '
                         'qizdirilsa, farq 50 °C ham, 50 K ham bo‘ladi.\n'
                         '\n'
                         '## 1.3. Ideal gaz qonuni (Klapeyron–Mendeleyev tenglamasi)\n'
                         '\n'
                         'Bosim, hajm va harorat o‘rtasidagi asosiy ko‘prik — ideal gaz holat '
                         'tenglamasidir. Havo, azot, kislorod va qozonlardan chiqadigan tutun '
                         'gazlari odatdagi bosimlarda o‘zini ideal gazga juda yaqin tutadi. '
                         'Shuning uchun bu formula issiqlik energetikasida eng ko‘p ishlatiladigan '
                         'tayanch tenglama hisoblanadi.\n'
                         '\n'
                         '### 1.3-formula. Klapeyron va Klapeyron–Mendeleyev tenglamalari\n'
                         '\n'
                         '𝑝· 𝑣= 𝑅· 𝑇 𝑝· 𝑉= 𝑚· 𝑅· 𝑇 𝑅= 𝑅𝜇 𝑀 bu yerda: p — absolyut bosim (Pa); V — '
                         'hajm (m³); m — massa (kg); T — absolyut harorat (K); Rμ = 8314 '
                         'J/(kmol·K) — universal gaz doimiysi; M — gazning molyar massasi '
                         '(kg/kmol); havo uchun R ≈ 287 J/(kg·K).\n'
                         '\n'
                         '## 1.4. Issiqlik energetikasida SI birliklari va amaliy konvertatsiya\n'
                         '\n'
                         'O‘zbekistondagi eski qozonxona hujjatlarida hali ham kaloriya (kkal, '
                         'Gkal) va texnik atmosfera (kgs/sm² = at) uchrab turadi, yangi ShNQ va '
                         'xalqaro standartlarda esa faqat SI tizimi (J, kJ, MJ, Vt, kVt, MVt, Pa, '
                         'MPa) talab qilinadi. Muhandis bu birliklarni bir-biriga xatosiz o‘tkaza '
                         'olishi shart. Kattalik SI birligi Amaliy / eski birlik Aniq o‘tkazish '
                         'nisbati Issiqlik energiyasi (Q) Joul (J), kJ, MJ, GJ kkal, Gkal, '
                         'kVt·soat 1 kkal = 4,1868 kJ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat Issiqlik '
                         'quvvati (Φ, Q̇) Vatt (W = J/s), kW, MW Gkal/soat, kkal/soat 1 Gkal/soat '
                         '= 1,163 MW; 1 kW = 860 kkal/soat Bosim (p) Paskal (Pa), kPa, MPa bar, at '
                         '(kgs/sm²), mm sim. ust. 1 MPa = 10 bar ≈ 10,197 at; 1 bar = 100 kPa '
                         'Harorat (T, t) Kelvin (K), Selsiy (°C) °C T (K) = t (°C) + 273,15; ΔT = '
                         'Δt Massaviy sarf (G) kg/s t/soat, kg/soat 1 t/soat = 1000 / 3600 = '
                         '0,2778 kg/s\n'
                         '\n'
                         '## 1.1-amaliy masala (Rabinovich asosida). Ballondagi havo massasini '
                         'aniqlash\n'
                         '\n'
                         '> **Sharti:** Hajmi V = 0,5 m³ bo‘lgan po‘lat ballonda harorati t = 27 '
                         '°C bo‘lgan siqilgan havo saqlanmoqda. Ballon manometri port = 0,9 MPa ni '
                         'ko‘rsatmoqda. Atmosfera bosimi pbar = 0,1 MPa. Ballondagi havo massasini '
                         '(kg) toping. Yechish:\n'
                         '>\n'
                         '> 1. Absolyut bosimni SI birligiga (Pa) o‘tkazamiz: pabs = pbar + port = '
                         '0,1 + 0,9 = 1,0 MPa = 1 000\n'
                         '>\n'
                         '> 000 Pa.\n'
                         '>\n'
                         '> 2. Haroratni Kelvin shkalasiga o‘tkazamiz: T = 27 + 273,15 = 300,15 K '
                         '≈ 300 K.\n'
                         '>\n'
                         '> 3. Havo uchun gaz doimiysi R = 287 J/(kg·K). Klapeyron–Mendeleyev '
                         'formulasidan massani\n'
                         '>\n'
                         '> topamiz: m = (pabs · V) / (R · T) = (1 000 000 · 0,5) / (287 · 300) = '
                         '500 000 / 86 100 ≈ 5,81 kg.\n'
                         '>\n'
                         '> **Javob:** Ballonda taxminan 5,81 kg siqilgan havo bor. Agar manometr '
                         'ko‘rsatkichiga atmosfera bosimini qo‘shishni unutganingizda, javob 10 % '
                         'xato chiqqan bo‘lar edi! Amaliyotda ko‘p uchraydigan xato Qozonxona '
                         'issiqlik quvvatini hisoblayotganda 1 Gkal/soat = 1,163 MW nisbatini '
                         'teskari qo‘llash (1,163 ga bo‘lish o‘rniga ko‘paytirish) ko‘p uchraydi. '
                         'Oson eslab qolish usuli: megavatt soni har doim gigakaloriya/soat '
                         'sonidan sal kattaroq bo‘ladi (masalan, 10 Gkal/soat = 11,63 MW).\n'
                         '\n'
                         '## 1.2-amaliy masala. Shahar qozonxonasi quvvatini SI va Gkal/soat da\n'
                         '\n'
                         '> baholash Sharti: Toshkentdagi tuman qozonxonasi qishki yuklama davrida '
                         'soatiga Q = 8,6 Gkal/soat issiqlik ishlab chiqarmoqda. 1) Bu quvvatni '
                         'megavatt (MW) ga o‘tkazing; 2) Agar qozonxona 1 sutka (24 soat) shu '
                         'rejimda ishlasa, jami qancha gigajoul (GJ) va kVt·soat issiqlik '
                         'energiyasi beriladi? Yechish:\n'
                         '>\n'
                         '> 1. 1 Gkal/soat = 1,163 MW bo‘lgani uchun: Φ = 8,6 · 1,163 = 10,0 MW.\n'
                         '>\n'
                         '> 2. 1 sutkada berilgan issiqlik (Gkal): 8,6 · 24 = 206,4 Gkal.\n'
                         '>\n'
                         '> 3. SI birligiga (GJ) o‘tkazish (1 Gkal = 4,1868 GJ): 206,4 · 4,1868 ≈ '
                         '864,2 GJ.\n'
                         '>\n'
                         '> 4. kVt·soat hisobida (10,0 MW = 10 000 kW): 10 000 · 24 = 240 000 '
                         'kVt·soat (240 MWh).\n'
                         '>\n'
                         '> 1-dars bo‘yicha esda tuting Ishchi jism holatini uchta parametr '
                         'belgilaydi: absolyut bosim (p), absolyut harorat (T) va solishtirma hajm '
                         '(v). Barcha termodinamik hisoblarda harorat Kelvin (K), bosim esa '
                         'absolyut Paskal (Pa) da olinadi. O‘zbekistonning yangi ShNQ hujjatlari '
                         'SI tizimida (MW, kW, MPa, GJ) yuritiladi; 1 Gkal = 4,1868 GJ = 1163 '
                         'kVt·soat. O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Manometr 0,6 MPa ko‘rsatsa va barometrik bosim 0,1 MPa bo‘lsa, '
                         'quvurdagi absolyut bosim nechaga\n'
                         '>\n'
                         '> teng?\n'
                         '>\n'
                         '> 2. Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal issiqlik '
                         'beradi?\n'
                         '>\n'
                         '> 3. Nega termodinamik formulalarda Selsiy emas, balki Kelvin shkalasi '
                         'ishlatiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'v = \\frac{V}{m} = \\frac{1}{\\rho}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'p_{\\text{abs}} = p_{\\text{bar}} + p_{\\text{ort}}, \\qquad '
                         'p_{\\text{abs}} = p_{\\text{bar}} - p_{\\text{vak}}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'p \\cdot V = m \\cdot R \\cdot T \\qquad \\left(R = '
                         '\\frac{R_\\mu}{M},\\; R_\\mu = '
                         '8314\\;\\text{J/(kmol}\\cdot\\text{K)}\\right)\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '3–6-sahifalar.*',
                   'ru': 'Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
                         'Dars maqsadi: Issiqlik energetikasining vazifasini tushunish, gaz va '
                         'bug‘ning asosiy holat parametrlarini (bosim, harorat, solishtirma hajm) '
                         'farqlash hamda SI birliklarida erkin hisoblashni o‘rganish.\n'
                         '\n'
                         '## 1.1. Issiqlik energetikasi nima bilan shug‘ullanadi?\n'
                         '\n'
                         'Issiqlik energetikasi — bu tabiiy yoqilg‘ilar (tabiiy gaz, ko‘mir, '
                         'mazut) yoki boshqa issiqlik manbalaridan olingan issiqlik energiyasini '
                         'elektr energiyasiga va binolarni isitish hamda sanoat ehtiyojlari uchun '
                         'zarur bo‘lgan issiqlikka aylantirish, uzatish va undan samarali '
                         'foydalanish haqidagi muhandislik sohasidir. O‘zbekistonda ishlab '
                         'chiqariladigan elektr energiyasining asosiy qismi va shaharlarning '
                         'markazlashtirilgan issiqlik ta’minoti aynan issiqlik elektr stansiyalari '
                         '(IES), issiqlik elektr markazlari (IEM) va qozonxonalar hissasiga '
                         'to‘g‘ri keladi. Sohani tushunish uchun bir oddiy zanjirni tasavvur '
                         'qiling: choynakda suv qaynatganingizda, gaz plitasidagi olovning '
                         'kimyoviy energiyasi suvga issiqlik sifatida o‘tadi, suv bug‘ga aylanadi '
                         'va bug‘ bosim hosil qilib choynak qopqog‘ini ko‘taradi. Katta elektr '
                         'stansiyasida ham xuddi shu hodisa yuz beradi — faqat choynak o‘rnida '
                         'qozon qurilmasi, qopqoq o‘rnida esa generatorni aylantiruvchi bug‘ '
                         'turbinasi ishlaydi. Bu jarayonlarda energiyani tashuvchi modda (suv, '
                         'bug‘, havo yoki yonish gazlari) ishchi jism deb ataladi. Yoqilg‘i '
                         '(Tabiiy gaz, ko‘mir) Qozon qurilmasi Issiqlik → Bug‘ Turbina / Tarmoq '
                         'Mexanik ish / Isitish Iste’molchi Elektr va Issiqlik\n'
                         '\n'
                         '![1.1-rasm. Absolyut, ortiqcha va vakuum bosim shkalasi hamda issiqlik '
                         'energetikasi aylanish zanjiri](/lessons/thermal/dars01_rasm01.png)\n'
                         '\n'
                         '## 1.2. Ishchi jismning asosiy holat parametrlari\n'
                         '\n'
                         'O. M. Rabinovich darsligining birinchi bobida ta’kidlanganidek, har '
                         'qanday gaz yoki bug‘ning ayni daqiqadagi fizik holatini bilish uchun '
                         'uchta asosiy kattalik — holat parametrlari yetarli bo‘ladi: bosim (p), '
                         'harorat (T) va solishtirma hajm (v). Bu uch parametr o‘zaro chambarchas '
                         'bog‘langan: ulardan ikkitasi ma’lum bo‘lsa, uchinchisini topish mumkin. '
                         '1) Solishtirma hajm (v) va zichlik (ρ) Solishtirma hajm — bu 1 kilogramm '
                         'modda egallagan hajm bo‘lib, SI tizimida m³/kg bilan o‘lchanadi. Uning '
                         'teskari qiymati zichlik (ρ, kg/m³) deyiladi — ya’ni 1 kub metr hajmdagi '
                         'moddaning massasi. Masalan, xona haroratidagi suvning zichligi qariyb '
                         '1000 kg/m³, uning solishtirma hajmi esa 0,001 m³/kg ga teng.\n'
                         '\n'
                         '### 1.1-formula. Solishtirma hajm va zichlik bog‘liqligi\n'
                         '\n'
                         '𝑣= 𝑉 𝑚= 1 𝜌 𝜌= 𝑚 𝑉= 1 𝑣 bu yerda: V — umumiy hajm (m³); m — modda '
                         'massasi (kg); v — solishtirma hajm (m³/kg); ρ — zichlik (kg/m³). 2) '
                         'Bosim (p): absolyut, ortiqcha va vakuum Bosim — bu gaz yoki suyuqlikning '
                         'idish devorining 1 kvadrat metr yuzasiga tik ravishda beradigan kuchi (p '
                         '= F / A). SI tizimida asosiy bosim birligi Paskal (Pa = N/m²) '
                         'hisoblanadi. Amaliyotda 1 Pa juda kichik bo‘lgani uchun kilopaskal (1 '
                         'kPa = 10³ Pa), megapaskal (1 MPa = 10⁶ Pa) va bar (1 bar = 10⁵ Pa = 0,1 '
                         'MPa) birliklari ko‘p qo‘llaniladi. Boshlovchilar eng ko‘p adashadigan '
                         'nuqta — manometr ko‘rsatkichi bilan absolyut bosimning farqidir. Quvur '
                         'yoki qozonga ulangan manometr har doim atmosfera bosimidan ortiqcha '
                         'bosimni (port) ko‘rsatadi. Termodinamik formulalarda esa faqat absolyut '
                         'bosim (pabs) ishlatiladi! Agar tizimdagi bosim atmosferadan past bo‘lsa '
                         '(masalan, bug‘ turbinasi kondensatorida), u holda vakuummetr '
                         'siyraklanish (vakuum) qiymatini (pvak) ko‘rsatadi.\n'
                         '\n'
                         '### 1.2-formula. Absolyut, ortiqcha va vakuum bosimlari bog‘liqligi\n'
                         '\n'
                         '𝑝abs = 𝑝bar + 𝑝ort 𝑝abs = 𝑝bar −𝑝vak bu yerda: pbar — barometrik '
                         '(atmosfera) bosim (normal sharoitda 101 325 Pa ≈ 0,1013 MPa ≈ 1 bar); '
                         'port — manometr ko‘rsatkichi; pvak — vakuummetr ko‘rsatkichi. 3) Harorat '
                         '(t va T): Selsiy va Kelvin shkalasi Harorat modda molekulalarining '
                         'issiqlik harakati jadalligini ko‘rsatadi. Kundalik hayotda va qozonxona '
                         'datchiklarida Selsiy shkalasi (t, °C) ishlatiladi, lekin '
                         'termodinamikaning barcha asosiy qonunlari absolyut Kelvin shkalasida (T, '
                         'K) yoziladi. Absolyut nol (0 K = −273,15 °C) nazariy jihatdan '
                         'molekulalar harakati to‘xtaydigan eng past haroratdir. Muhim qoida: '
                         'haroratning o‘zini hisoblaganda T = t + 273,15 (amaliy hisoblarda '
                         'ko‘pincha +273) qo‘shiladi, ammo haroratlar farqi (ΔT = Δt) ikkala '
                         'shkalada ham bir xil bo‘ladi! Masalan, suv 20 °C dan 70 °C gacha '
                         'qizdirilsa, farq 50 °C ham, 50 K ham bo‘ladi.\n'
                         '\n'
                         '## 1.3. Ideal gaz qonuni (Klapeyron–Mendeleyev tenglamasi)\n'
                         '\n'
                         'Bosim, hajm va harorat o‘rtasidagi asosiy ko‘prik — ideal gaz holat '
                         'tenglamasidir. Havo, azot, kislorod va qozonlardan chiqadigan tutun '
                         'gazlari odatdagi bosimlarda o‘zini ideal gazga juda yaqin tutadi. '
                         'Shuning uchun bu formula issiqlik energetikasida eng ko‘p ishlatiladigan '
                         'tayanch tenglama hisoblanadi.\n'
                         '\n'
                         '### 1.3-formula. Klapeyron va Klapeyron–Mendeleyev tenglamalari\n'
                         '\n'
                         '𝑝· 𝑣= 𝑅· 𝑇 𝑝· 𝑉= 𝑚· 𝑅· 𝑇 𝑅= 𝑅𝜇 𝑀 bu yerda: p — absolyut bosim (Pa); V — '
                         'hajm (m³); m — massa (kg); T — absolyut harorat (K); Rμ = 8314 '
                         'J/(kmol·K) — universal gaz doimiysi; M — gazning molyar massasi '
                         '(kg/kmol); havo uchun R ≈ 287 J/(kg·K).\n'
                         '\n'
                         '## 1.4. Issiqlik energetikasida SI birliklari va amaliy konvertatsiya\n'
                         '\n'
                         'O‘zbekistondagi eski qozonxona hujjatlarida hali ham kaloriya (kkal, '
                         'Gkal) va texnik atmosfera (kgs/sm² = at) uchrab turadi, yangi ShNQ va '
                         'xalqaro standartlarda esa faqat SI tizimi (J, kJ, MJ, Vt, kVt, MVt, Pa, '
                         'MPa) talab qilinadi. Muhandis bu birliklarni bir-biriga xatosiz o‘tkaza '
                         'olishi shart. Kattalik SI birligi Amaliy / eski birlik Aniq o‘tkazish '
                         'nisbati Issiqlik energiyasi (Q) Joul (J), kJ, MJ, GJ kkal, Gkal, '
                         'kVt·soat 1 kkal = 4,1868 kJ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat Issiqlik '
                         'quvvati (Φ, Q̇) Vatt (W = J/s), kW, MW Gkal/soat, kkal/soat 1 Gkal/soat '
                         '= 1,163 MW; 1 kW = 860 kkal/soat Bosim (p) Paskal (Pa), kPa, MPa bar, at '
                         '(kgs/sm²), mm sim. ust. 1 MPa = 10 bar ≈ 10,197 at; 1 bar = 100 kPa '
                         'Harorat (T, t) Kelvin (K), Selsiy (°C) °C T (K) = t (°C) + 273,15; ΔT = '
                         'Δt Massaviy sarf (G) kg/s t/soat, kg/soat 1 t/soat = 1000 / 3600 = '
                         '0,2778 kg/s\n'
                         '\n'
                         '## 1.1-amaliy masala (Rabinovich asosida). Ballondagi havo massasini '
                         'aniqlash\n'
                         '\n'
                         '> **Sharti:** Hajmi V = 0,5 m³ bo‘lgan po‘lat ballonda harorati t = 27 '
                         '°C bo‘lgan siqilgan havo saqlanmoqda. Ballon manometri port = 0,9 MPa ni '
                         'ko‘rsatmoqda. Atmosfera bosimi pbar = 0,1 MPa. Ballondagi havo massasini '
                         '(kg) toping. Yechish:\n'
                         '>\n'
                         '> 1. Absolyut bosimni SI birligiga (Pa) o‘tkazamiz: pabs = pbar + port = '
                         '0,1 + 0,9 = 1,0 MPa = 1 000\n'
                         '>\n'
                         '> 000 Pa.\n'
                         '>\n'
                         '> 2. Haroratni Kelvin shkalasiga o‘tkazamiz: T = 27 + 273,15 = 300,15 K '
                         '≈ 300 K.\n'
                         '>\n'
                         '> 3. Havo uchun gaz doimiysi R = 287 J/(kg·K). Klapeyron–Mendeleyev '
                         'formulasidan massani\n'
                         '>\n'
                         '> topamiz: m = (pabs · V) / (R · T) = (1 000 000 · 0,5) / (287 · 300) = '
                         '500 000 / 86 100 ≈ 5,81 kg.\n'
                         '>\n'
                         '> **Javob:** Ballonda taxminan 5,81 kg siqilgan havo bor. Agar manometr '
                         'ko‘rsatkichiga atmosfera bosimini qo‘shishni unutganingizda, javob 10 % '
                         'xato chiqqan bo‘lar edi! Amaliyotda ko‘p uchraydigan xato Qozonxona '
                         'issiqlik quvvatini hisoblayotganda 1 Gkal/soat = 1,163 MW nisbatini '
                         'teskari qo‘llash (1,163 ga bo‘lish o‘rniga ko‘paytirish) ko‘p uchraydi. '
                         'Oson eslab qolish usuli: megavatt soni har doim gigakaloriya/soat '
                         'sonidan sal kattaroq bo‘ladi (masalan, 10 Gkal/soat = 11,63 MW).\n'
                         '\n'
                         '## 1.2-amaliy masala. Shahar qozonxonasi quvvatini SI va Gkal/soat da\n'
                         '\n'
                         '> baholash Sharti: Toshkentdagi tuman qozonxonasi qishki yuklama davrida '
                         'soatiga Q = 8,6 Gkal/soat issiqlik ishlab chiqarmoqda. 1) Bu quvvatni '
                         'megavatt (MW) ga o‘tkazing; 2) Agar qozonxona 1 sutka (24 soat) shu '
                         'rejimda ishlasa, jami qancha gigajoul (GJ) va kVt·soat issiqlik '
                         'energiyasi beriladi? Yechish:\n'
                         '>\n'
                         '> 1. 1 Gkal/soat = 1,163 MW bo‘lgani uchun: Φ = 8,6 · 1,163 = 10,0 MW.\n'
                         '>\n'
                         '> 2. 1 sutkada berilgan issiqlik (Gkal): 8,6 · 24 = 206,4 Gkal.\n'
                         '>\n'
                         '> 3. SI birligiga (GJ) o‘tkazish (1 Gkal = 4,1868 GJ): 206,4 · 4,1868 ≈ '
                         '864,2 GJ.\n'
                         '>\n'
                         '> 4. kVt·soat hisobida (10,0 MW = 10 000 kW): 10 000 · 24 = 240 000 '
                         'kVt·soat (240 MWh).\n'
                         '>\n'
                         '> 1-dars bo‘yicha esda tuting Ishchi jism holatini uchta parametr '
                         'belgilaydi: absolyut bosim (p), absolyut harorat (T) va solishtirma hajm '
                         '(v). Barcha termodinamik hisoblarda harorat Kelvin (K), bosim esa '
                         'absolyut Paskal (Pa) da olinadi. O‘zbekistonning yangi ShNQ hujjatlari '
                         'SI tizimida (MW, kW, MPa, GJ) yuritiladi; 1 Gkal = 4,1868 GJ = 1163 '
                         'kVt·soat. O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Manometr 0,6 MPa ko‘rsatsa va barometrik bosim 0,1 MPa bo‘lsa, '
                         'quvurdagi absolyut bosim nechaga\n'
                         '>\n'
                         '> teng?\n'
                         '>\n'
                         '> 2. Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal issiqlik '
                         'beradi?\n'
                         '>\n'
                         '> 3. Nega termodinamik formulalarda Selsiy emas, balki Kelvin shkalasi '
                         'ishlatiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'v = \\frac{V}{m} = \\frac{1}{\\rho}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'p_{\\text{abs}} = p_{\\text{bar}} + p_{\\text{ort}}, \\qquad '
                         'p_{\\text{abs}} = p_{\\text{bar}} - p_{\\text{vak}}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'p \\cdot V = m \\cdot R \\cdot T \\qquad \\left(R = '
                         '\\frac{R_\\mu}{M},\\; R_\\mu = '
                         '8314\\;\\text{J/(kmol}\\cdot\\text{K)}\\right)\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '3–6-sahifalar.*',
                   'en': 'Issiqlik energetikasi nima? Holat parametrlari va SI birliklar tizimi '
                         'Dars maqsadi: Issiqlik energetikasining vazifasini tushunish, gaz va '
                         'bug‘ning asosiy holat parametrlarini (bosim, harorat, solishtirma hajm) '
                         'farqlash hamda SI birliklarida erkin hisoblashni o‘rganish.\n'
                         '\n'
                         '## 1.1. Issiqlik energetikasi nima bilan shug‘ullanadi?\n'
                         '\n'
                         'Issiqlik energetikasi — bu tabiiy yoqilg‘ilar (tabiiy gaz, ko‘mir, '
                         'mazut) yoki boshqa issiqlik manbalaridan olingan issiqlik energiyasini '
                         'elektr energiyasiga va binolarni isitish hamda sanoat ehtiyojlari uchun '
                         'zarur bo‘lgan issiqlikka aylantirish, uzatish va undan samarali '
                         'foydalanish haqidagi muhandislik sohasidir. O‘zbekistonda ishlab '
                         'chiqariladigan elektr energiyasining asosiy qismi va shaharlarning '
                         'markazlashtirilgan issiqlik ta’minoti aynan issiqlik elektr stansiyalari '
                         '(IES), issiqlik elektr markazlari (IEM) va qozonxonalar hissasiga '
                         'to‘g‘ri keladi. Sohani tushunish uchun bir oddiy zanjirni tasavvur '
                         'qiling: choynakda suv qaynatganingizda, gaz plitasidagi olovning '
                         'kimyoviy energiyasi suvga issiqlik sifatida o‘tadi, suv bug‘ga aylanadi '
                         'va bug‘ bosim hosil qilib choynak qopqog‘ini ko‘taradi. Katta elektr '
                         'stansiyasida ham xuddi shu hodisa yuz beradi — faqat choynak o‘rnida '
                         'qozon qurilmasi, qopqoq o‘rnida esa generatorni aylantiruvchi bug‘ '
                         'turbinasi ishlaydi. Bu jarayonlarda energiyani tashuvchi modda (suv, '
                         'bug‘, havo yoki yonish gazlari) ishchi jism deb ataladi. Yoqilg‘i '
                         '(Tabiiy gaz, ko‘mir) Qozon qurilmasi Issiqlik → Bug‘ Turbina / Tarmoq '
                         'Mexanik ish / Isitish Iste’molchi Elektr va Issiqlik\n'
                         '\n'
                         '![1.1-rasm. Absolyut, ortiqcha va vakuum bosim shkalasi hamda issiqlik '
                         'energetikasi aylanish zanjiri](/lessons/thermal/dars01_rasm01.png)\n'
                         '\n'
                         '## 1.2. Ishchi jismning asosiy holat parametrlari\n'
                         '\n'
                         'O. M. Rabinovich darsligining birinchi bobida ta’kidlanganidek, har '
                         'qanday gaz yoki bug‘ning ayni daqiqadagi fizik holatini bilish uchun '
                         'uchta asosiy kattalik — holat parametrlari yetarli bo‘ladi: bosim (p), '
                         'harorat (T) va solishtirma hajm (v). Bu uch parametr o‘zaro chambarchas '
                         'bog‘langan: ulardan ikkitasi ma’lum bo‘lsa, uchinchisini topish mumkin. '
                         '1) Solishtirma hajm (v) va zichlik (ρ) Solishtirma hajm — bu 1 kilogramm '
                         'modda egallagan hajm bo‘lib, SI tizimida m³/kg bilan o‘lchanadi. Uning '
                         'teskari qiymati zichlik (ρ, kg/m³) deyiladi — ya’ni 1 kub metr hajmdagi '
                         'moddaning massasi. Masalan, xona haroratidagi suvning zichligi qariyb '
                         '1000 kg/m³, uning solishtirma hajmi esa 0,001 m³/kg ga teng.\n'
                         '\n'
                         '### 1.1-formula. Solishtirma hajm va zichlik bog‘liqligi\n'
                         '\n'
                         '𝑣= 𝑉 𝑚= 1 𝜌 𝜌= 𝑚 𝑉= 1 𝑣 bu yerda: V — umumiy hajm (m³); m — modda '
                         'massasi (kg); v — solishtirma hajm (m³/kg); ρ — zichlik (kg/m³). 2) '
                         'Bosim (p): absolyut, ortiqcha va vakuum Bosim — bu gaz yoki suyuqlikning '
                         'idish devorining 1 kvadrat metr yuzasiga tik ravishda beradigan kuchi (p '
                         '= F / A). SI tizimida asosiy bosim birligi Paskal (Pa = N/m²) '
                         'hisoblanadi. Amaliyotda 1 Pa juda kichik bo‘lgani uchun kilopaskal (1 '
                         'kPa = 10³ Pa), megapaskal (1 MPa = 10⁶ Pa) va bar (1 bar = 10⁵ Pa = 0,1 '
                         'MPa) birliklari ko‘p qo‘llaniladi. Boshlovchilar eng ko‘p adashadigan '
                         'nuqta — manometr ko‘rsatkichi bilan absolyut bosimning farqidir. Quvur '
                         'yoki qozonga ulangan manometr har doim atmosfera bosimidan ortiqcha '
                         'bosimni (port) ko‘rsatadi. Termodinamik formulalarda esa faqat absolyut '
                         'bosim (pabs) ishlatiladi! Agar tizimdagi bosim atmosferadan past bo‘lsa '
                         '(masalan, bug‘ turbinasi kondensatorida), u holda vakuummetr '
                         'siyraklanish (vakuum) qiymatini (pvak) ko‘rsatadi.\n'
                         '\n'
                         '### 1.2-formula. Absolyut, ortiqcha va vakuum bosimlari bog‘liqligi\n'
                         '\n'
                         '𝑝abs = 𝑝bar + 𝑝ort 𝑝abs = 𝑝bar −𝑝vak bu yerda: pbar — barometrik '
                         '(atmosfera) bosim (normal sharoitda 101 325 Pa ≈ 0,1013 MPa ≈ 1 bar); '
                         'port — manometr ko‘rsatkichi; pvak — vakuummetr ko‘rsatkichi. 3) Harorat '
                         '(t va T): Selsiy va Kelvin shkalasi Harorat modda molekulalarining '
                         'issiqlik harakati jadalligini ko‘rsatadi. Kundalik hayotda va qozonxona '
                         'datchiklarida Selsiy shkalasi (t, °C) ishlatiladi, lekin '
                         'termodinamikaning barcha asosiy qonunlari absolyut Kelvin shkalasida (T, '
                         'K) yoziladi. Absolyut nol (0 K = −273,15 °C) nazariy jihatdan '
                         'molekulalar harakati to‘xtaydigan eng past haroratdir. Muhim qoida: '
                         'haroratning o‘zini hisoblaganda T = t + 273,15 (amaliy hisoblarda '
                         'ko‘pincha +273) qo‘shiladi, ammo haroratlar farqi (ΔT = Δt) ikkala '
                         'shkalada ham bir xil bo‘ladi! Masalan, suv 20 °C dan 70 °C gacha '
                         'qizdirilsa, farq 50 °C ham, 50 K ham bo‘ladi.\n'
                         '\n'
                         '## 1.3. Ideal gaz qonuni (Klapeyron–Mendeleyev tenglamasi)\n'
                         '\n'
                         'Bosim, hajm va harorat o‘rtasidagi asosiy ko‘prik — ideal gaz holat '
                         'tenglamasidir. Havo, azot, kislorod va qozonlardan chiqadigan tutun '
                         'gazlari odatdagi bosimlarda o‘zini ideal gazga juda yaqin tutadi. '
                         'Shuning uchun bu formula issiqlik energetikasida eng ko‘p ishlatiladigan '
                         'tayanch tenglama hisoblanadi.\n'
                         '\n'
                         '### 1.3-formula. Klapeyron va Klapeyron–Mendeleyev tenglamalari\n'
                         '\n'
                         '𝑝· 𝑣= 𝑅· 𝑇 𝑝· 𝑉= 𝑚· 𝑅· 𝑇 𝑅= 𝑅𝜇 𝑀 bu yerda: p — absolyut bosim (Pa); V — '
                         'hajm (m³); m — massa (kg); T — absolyut harorat (K); Rμ = 8314 '
                         'J/(kmol·K) — universal gaz doimiysi; M — gazning molyar massasi '
                         '(kg/kmol); havo uchun R ≈ 287 J/(kg·K).\n'
                         '\n'
                         '## 1.4. Issiqlik energetikasida SI birliklari va amaliy konvertatsiya\n'
                         '\n'
                         'O‘zbekistondagi eski qozonxona hujjatlarida hali ham kaloriya (kkal, '
                         'Gkal) va texnik atmosfera (kgs/sm² = at) uchrab turadi, yangi ShNQ va '
                         'xalqaro standartlarda esa faqat SI tizimi (J, kJ, MJ, Vt, kVt, MVt, Pa, '
                         'MPa) talab qilinadi. Muhandis bu birliklarni bir-biriga xatosiz o‘tkaza '
                         'olishi shart. Kattalik SI birligi Amaliy / eski birlik Aniq o‘tkazish '
                         'nisbati Issiqlik energiyasi (Q) Joul (J), kJ, MJ, GJ kkal, Gkal, '
                         'kVt·soat 1 kkal = 4,1868 kJ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat Issiqlik '
                         'quvvati (Φ, Q̇) Vatt (W = J/s), kW, MW Gkal/soat, kkal/soat 1 Gkal/soat '
                         '= 1,163 MW; 1 kW = 860 kkal/soat Bosim (p) Paskal (Pa), kPa, MPa bar, at '
                         '(kgs/sm²), mm sim. ust. 1 MPa = 10 bar ≈ 10,197 at; 1 bar = 100 kPa '
                         'Harorat (T, t) Kelvin (K), Selsiy (°C) °C T (K) = t (°C) + 273,15; ΔT = '
                         'Δt Massaviy sarf (G) kg/s t/soat, kg/soat 1 t/soat = 1000 / 3600 = '
                         '0,2778 kg/s\n'
                         '\n'
                         '## 1.1-amaliy masala (Rabinovich asosida). Ballondagi havo massasini '
                         'aniqlash\n'
                         '\n'
                         '> **Sharti:** Hajmi V = 0,5 m³ bo‘lgan po‘lat ballonda harorati t = 27 '
                         '°C bo‘lgan siqilgan havo saqlanmoqda. Ballon manometri port = 0,9 MPa ni '
                         'ko‘rsatmoqda. Atmosfera bosimi pbar = 0,1 MPa. Ballondagi havo massasini '
                         '(kg) toping. Yechish:\n'
                         '>\n'
                         '> 1. Absolyut bosimni SI birligiga (Pa) o‘tkazamiz: pabs = pbar + port = '
                         '0,1 + 0,9 = 1,0 MPa = 1 000\n'
                         '>\n'
                         '> 000 Pa.\n'
                         '>\n'
                         '> 2. Haroratni Kelvin shkalasiga o‘tkazamiz: T = 27 + 273,15 = 300,15 K '
                         '≈ 300 K.\n'
                         '>\n'
                         '> 3. Havo uchun gaz doimiysi R = 287 J/(kg·K). Klapeyron–Mendeleyev '
                         'formulasidan massani\n'
                         '>\n'
                         '> topamiz: m = (pabs · V) / (R · T) = (1 000 000 · 0,5) / (287 · 300) = '
                         '500 000 / 86 100 ≈ 5,81 kg.\n'
                         '>\n'
                         '> **Javob:** Ballonda taxminan 5,81 kg siqilgan havo bor. Agar manometr '
                         'ko‘rsatkichiga atmosfera bosimini qo‘shishni unutganingizda, javob 10 % '
                         'xato chiqqan bo‘lar edi! Amaliyotda ko‘p uchraydigan xato Qozonxona '
                         'issiqlik quvvatini hisoblayotganda 1 Gkal/soat = 1,163 MW nisbatini '
                         'teskari qo‘llash (1,163 ga bo‘lish o‘rniga ko‘paytirish) ko‘p uchraydi. '
                         'Oson eslab qolish usuli: megavatt soni har doim gigakaloriya/soat '
                         'sonidan sal kattaroq bo‘ladi (masalan, 10 Gkal/soat = 11,63 MW).\n'
                         '\n'
                         '## 1.2-amaliy masala. Shahar qozonxonasi quvvatini SI va Gkal/soat da\n'
                         '\n'
                         '> baholash Sharti: Toshkentdagi tuman qozonxonasi qishki yuklama davrida '
                         'soatiga Q = 8,6 Gkal/soat issiqlik ishlab chiqarmoqda. 1) Bu quvvatni '
                         'megavatt (MW) ga o‘tkazing; 2) Agar qozonxona 1 sutka (24 soat) shu '
                         'rejimda ishlasa, jami qancha gigajoul (GJ) va kVt·soat issiqlik '
                         'energiyasi beriladi? Yechish:\n'
                         '>\n'
                         '> 1. 1 Gkal/soat = 1,163 MW bo‘lgani uchun: Φ = 8,6 · 1,163 = 10,0 MW.\n'
                         '>\n'
                         '> 2. 1 sutkada berilgan issiqlik (Gkal): 8,6 · 24 = 206,4 Gkal.\n'
                         '>\n'
                         '> 3. SI birligiga (GJ) o‘tkazish (1 Gkal = 4,1868 GJ): 206,4 · 4,1868 ≈ '
                         '864,2 GJ.\n'
                         '>\n'
                         '> 4. kVt·soat hisobida (10,0 MW = 10 000 kW): 10 000 · 24 = 240 000 '
                         'kVt·soat (240 MWh).\n'
                         '>\n'
                         '> 1-dars bo‘yicha esda tuting Ishchi jism holatini uchta parametr '
                         'belgilaydi: absolyut bosim (p), absolyut harorat (T) va solishtirma hajm '
                         '(v). Barcha termodinamik hisoblarda harorat Kelvin (K), bosim esa '
                         'absolyut Paskal (Pa) da olinadi. O‘zbekistonning yangi ShNQ hujjatlari '
                         'SI tizimida (MW, kW, MPa, GJ) yuritiladi; 1 Gkal = 4,1868 GJ = 1163 '
                         'kVt·soat. O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Manometr 0,6 MPa ko‘rsatsa va barometrik bosim 0,1 MPa bo‘lsa, '
                         'quvurdagi absolyut bosim nechaga\n'
                         '>\n'
                         '> teng?\n'
                         '>\n'
                         '> 2. Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal issiqlik '
                         'beradi?\n'
                         '>\n'
                         '> 3. Nega termodinamik formulalarda Selsiy emas, balki Kelvin shkalasi '
                         'ishlatiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'v = \\frac{V}{m} = \\frac{1}{\\rho}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'p_{\\text{abs}} = p_{\\text{bar}} + p_{\\text{ort}}, \\qquad '
                         'p_{\\text{abs}} = p_{\\text{bar}} - p_{\\text{vak}}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'p \\cdot V = m \\cdot R \\cdot T \\qquad \\left(R = '
                         '\\frac{R_\\mu}{M},\\; R_\\mu = '
                         '8314\\;\\text{J/(kmol}\\cdot\\text{K)}\\right)\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '3–6-sahifalar.*'},
  'formulas': [{'symbol': 'v, ρ',
                'expression': 'v = V / m = 1 / ρ',
                'unit': 'm³/kg, kg/m³',
                'description_i18n': {'uz': 'Solishtirma hajm va zichlik bog‘liqligi',
                                     'ru': 'Solishtirma hajm va zichlik bog‘liqligi',
                                     'en': 'Solishtirma hajm va zichlik bog‘liqligi'}},
               {'symbol': 'p_abs',
                'expression': 'p_abs = p_bar + p_ort ; p_abs = p_bar − p_vak',
                'unit': 'Pa (MPa)',
                'description_i18n': {'uz': 'Absolyut, ortiqcha va vakuum bosimlari',
                                     'ru': 'Absolyut, ortiqcha va vakuum bosimlari',
                                     'en': 'Absolyut, ortiqcha va vakuum bosimlari'}},
               {'symbol': 'p·V',
                'expression': 'p · V = m · R · T',
                'unit': 'Pa·m³',
                'description_i18n': {'uz': 'Klapeyron–Mendeleyev ideal gaz tenglamasi',
                                     'ru': 'Klapeyron–Mendeleyev ideal gaz tenglamasi',
                                     'en': 'Klapeyron–Mendeleyev ideal gaz tenglamasi'}},
               {'symbol': 'Gkal → MW',
                'expression': '1 Gkal/soat = 1,163 MW ; 1 Gkal = 4,1868 GJ = 1163 kVt·soat',
                'unit': 'MW, GJ',
                'description_i18n': {'uz': 'Issiqlik quvvati va energiyasini SI ga o‘tkazish',
                                     'ru': 'Issiqlik quvvati va energiyasini SI ga o‘tkazish',
                                     'en': 'Issiqlik quvvati va energiyasini SI ga o‘tkazish'}}],
  'quiz_data': [{'id': 'th1_q1',
                 'question_i18n': {'uz': 'Manometr 0,6 MPa ortiqcha bosim ko‘rsatsa va barometrik '
                                         'bosim 0,1 MPa bo‘lsa, quvurdagi absolyut bosim nechaga '
                                         'teng?',
                                   'ru': 'Manometr 0,6 MPa ortiqcha bosim ko‘rsatsa va barometrik '
                                         'bosim 0,1 MPa bo‘lsa, quvurdagi absolyut bosim nechaga '
                                         'teng?',
                                   'en': 'Manometr 0,6 MPa ortiqcha bosim ko‘rsatsa va barometrik '
                                         'bosim 0,1 MPa bo‘lsa, quvurdagi absolyut bosim nechaga '
                                         'teng?'},
                 'options_i18n': {'uz': ['0,5 MPa', '0,6 MPa', '0,7 MPa', '1,6 MPa'],
                                  'ru': ['0,5 MPa', '0,6 MPa', '0,7 MPa', '1,6 MPa'],
                                  'en': ['0,5 MPa', '0,6 MPa', '0,7 MPa', '1,6 MPa']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'p_abs = p_bar + p_ort = 0,1 + 0,6 = 0,7 MPa.',
                                      'ru': 'p_abs = p_bar + p_ort = 0,1 + 0,6 = 0,7 MPa.',
                                      'en': 'p_abs = p_bar + p_ort = 0,1 + 0,6 = 0,7 MPa.'}},
                {'id': 'th1_q2',
                 'question_i18n': {'uz': 'Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal '
                                         'issiqlik beradi?',
                                   'ru': 'Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal '
                                         'issiqlik beradi?',
                                   'en': 'Quvvati 2,326 MW bo‘lgan qozonxona soatiga necha Gkal '
                                         'issiqlik beradi?'},
                 'options_i18n': {'uz': ['1,5 Gkal/soat',
                                         '2,0 Gkal/soat',
                                         '2,7 Gkal/soat',
                                         '3,0 Gkal/soat'],
                                  'ru': ['1,5 Gkal/soat',
                                         '2,0 Gkal/soat',
                                         '2,7 Gkal/soat',
                                         '3,0 Gkal/soat'],
                                  'en': ['1,5 Gkal/soat',
                                         '2,0 Gkal/soat',
                                         '2,7 Gkal/soat',
                                         '3,0 Gkal/soat']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '1 Gkal/soat = 1,163 MW bo‘lgani uchun 2,326 / 1,163 = '
                                            '2,0 Gkal/soat.',
                                      'ru': '1 Gkal/soat = 1,163 MW bo‘lgani uchun 2,326 / 1,163 = '
                                            '2,0 Gkal/soat.',
                                      'en': '1 Gkal/soat = 1,163 MW bo‘lgani uchun 2,326 / 1,163 = '
                                            '2,0 Gkal/soat.'}},
                {'id': 'th1_q3',
                 'question_i18n': {'uz': 'Termodinamik formulalarda harorat qaysi shkalada '
                                         'qo‘yiladi va ΔT bilan Δt o‘rtasidagi munosabat qanday?',
                                   'ru': 'Termodinamik formulalarda harorat qaysi shkalada '
                                         'qo‘yiladi va ΔT bilan Δt o‘rtasidagi munosabat qanday?',
                                   'en': 'Termodinamik formulalarda harorat qaysi shkalada '
                                         'qo‘yiladi va ΔT bilan Δt o‘rtasidagi munosabat qanday?'},
                 'options_i18n': {'uz': ['Selsiyda; ΔT = Δt + 273',
                                         'Kelvinda; ΔT = Δt',
                                         'Kelvinda; ΔT = Δt + 273,15',
                                         'Selsiyda; ΔT = Δt'],
                                  'ru': ['Selsiyda; ΔT = Δt + 273',
                                         'Kelvinda; ΔT = Δt',
                                         'Kelvinda; ΔT = Δt + 273,15',
                                         'Selsiyda; ΔT = Δt'],
                                  'en': ['Selsiyda; ΔT = Δt + 273',
                                         'Kelvinda; ΔT = Δt',
                                         'Kelvinda; ΔT = Δt + 273,15',
                                         'Selsiyda; ΔT = Δt']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Formulalarda T = t + 273,15 K olinadi, ammo '
                                            'haroratlar farqi ikkala shkalada bir xil (ΔT = Δt).',
                                      'ru': 'Formulalarda T = t + 273,15 K olinadi, ammo '
                                            'haroratlar farqi ikkala shkalada bir xil (ΔT = Δt).',
                                      'en': 'Formulalarda T = t + 273,15 K olinadi, ammo '
                                            'haroratlar farqi ikkala shkalada bir xil (ΔT = Δt).'}},
                {'id': 'th1_q4',
                 'question_i18n': {'uz': '1 Gkal issiqlik energiyasi SI tizimida necha GJ va '
                                         'kVt·soatga teng?',
                                   'ru': '1 Gkal issiqlik energiyasi SI tizimida necha GJ va '
                                         'kVt·soatga teng?',
                                   'en': '1 Gkal issiqlik energiyasi SI tizimida necha GJ va '
                                         'kVt·soatga teng?'},
                 'options_i18n': {'uz': ['1,163 GJ va 860 kVt·soat',
                                         '3,6 GJ va 1000 kVt·soat',
                                         '4,1868 GJ va 1163 kVt·soat',
                                         '2,93 GJ va 700 kVt·soat'],
                                  'ru': ['1,163 GJ va 860 kVt·soat',
                                         '3,6 GJ va 1000 kVt·soat',
                                         '4,1868 GJ va 1163 kVt·soat',
                                         '2,93 GJ va 700 kVt·soat'],
                                  'en': ['1,163 GJ va 860 kVt·soat',
                                         '3,6 GJ va 1000 kVt·soat',
                                         '4,1868 GJ va 1163 kVt·soat',
                                         '2,93 GJ va 700 kVt·soat']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': '1 Gkal = 4,1868 GJ = 1163 kVt·soat.',
                                      'ru': '1 Gkal = 4,1868 GJ = 1163 kVt·soat.',
                                      'en': '1 Gkal = 4,1868 GJ = 1163 kVt·soat.'}},
                {'id': 'th1_q5',
                 'question_i18n': {'uz': 'Havo uchun gaz doimiysi R taxminan nechaga teng?',
                                   'ru': 'Havo uchun gaz doimiysi R taxminan nechaga teng?',
                                   'en': 'Havo uchun gaz doimiysi R taxminan nechaga teng?'},
                 'options_i18n': {'uz': ['8314 J/(kg·K)',
                                         '4190 J/(kg·K)',
                                         '287 J/(kg·K)',
                                         '1005 J/(kg·K)'],
                                  'ru': ['8314 J/(kg·K)',
                                         '4190 J/(kg·K)',
                                         '287 J/(kg·K)',
                                         '1005 J/(kg·K)'],
                                  'en': ['8314 J/(kg·K)',
                                         '4190 J/(kg·K)',
                                         '287 J/(kg·K)',
                                         '1005 J/(kg·K)']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Universal gaz doimiysi R_μ = 8314 J/(kmol·K), '
                                            'havoning molyar massasi M ≈ 29 kg/kmol bo‘lgani uchun '
                                            'R = 8314 / 29 ≈ 287 J/(kg·K).',
                                      'ru': 'Universal gaz doimiysi R_μ = 8314 J/(kmol·K), '
                                            'havoning molyar massasi M ≈ 29 kg/kmol bo‘lgani uchun '
                                            'R = 8314 / 29 ≈ 287 J/(kg·K).',
                                      'en': 'Universal gaz doimiysi R_μ = 8314 J/(kmol·K), '
                                            'havoning molyar massasi M ≈ 29 kg/kmol bo‘lgani uchun '
                                            'R = 8314 / 29 ≈ 287 J/(kg·K).'}}]},
 {'order_index': 2,
  'title_i18n': {'uz': '2-dars. Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari',
                 'ru': 'Урок 2. 1-й и 2-й законы термодинамики и основные газовые процессы',
                 'en': 'Lesson 2. 1st & 2nd Laws of Thermodynamics and Core Gas Processes'},
  'content_i18n': {'uz': 'Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari Dars '
                         'maqsadi: Energiya saqlanish qonunini (1-qonun), issiqlik sig‘imi va '
                         'entalpiya mohiyatini, 4 ta asosiy gaz jarayonini hamda issiqlikning '
                         'tabiiy oqish yo‘nalishini (2-qonun va entropiya) oddiy tilda '
                         'o‘zlashtirish.\n'
                         '\n'
                         '## 2.1. Issiqlik sig‘imi, ichki energiya va entalpiya\n'
                         '\n'
                         '1 kilogramm moddaning haroratini 1 °C (yoki 1 K) ga ko‘tarish uchun '
                         'zarur bo‘lgan issiqlik miqdori solishtirma issiqlik sig‘imi (c) deyiladi '
                         '(birligi: kJ/(kg·K)). Suvning issiqlik sig‘imi tabiatdagi eng yuqori '
                         'qiymatlardan biri bo‘lib, qariyb 4,19 kJ/(kg·K) ga teng; havo esa '
                         'o‘zgarmas bosimda bor- yo‘g‘i 1,005 kJ/(kg·K) issiqlik sig‘imiga ega. '
                         'Aynan shuning uchun suv isitish tizimlarida eng qulay issiqlik eltuvchi '
                         'hisoblanadi — 1 kg suv 1 kg havoga qaraganda 4 barobar ko‘p issiqlik '
                         'tashiydi. Gazlarda ikki xil issiqlik sig‘imi farqlanadi: o‘zgarmas '
                         'hajmdagi (cv) va o‘zgarmas bosimdagi (cp). Gaz o‘zgarmas bosimda '
                         'qizdirilganda u nafaqat qiziydi, balki kengayib tashqi ish ham bajaradi, '
                         'shuning uchun har doim cp > cv bo‘ladi. Ularning farqi gaz doimiysiga '
                         'teng (Mayer tenglamasi: cp − cv = R), nisbati esa adiabata ko‘rsatkichi '
                         '(k = cp / cv; havo uchun k ≈ 1,4) deyiladi. Modda ichidagi '
                         'molekulalarning harakat va o‘zaro ta’sir energiyasi ichki energiya (u) '
                         'deb ataladi. Oqimda harakatlanayotgan suv, bug‘ yoki gaz (masalan, qozon '
                         'quvurlari va turbinada) uchun esa ichki energiyaga bosim energiyasi '
                         '(p·v) qo‘shilib, entalpiya (h = u + p·v, kJ/kg) tushunchasi kiritiladi. '
                         'Sodda qilib aytganda, entalpiya — oqayotgan bug‘ yoki issiq suvning o‘zi '
                         'bilan olib yuradigan to‘liq issiqlik zaxirasidir.\n'
                         '\n'
                         '![2.1-rasm. Ideal gazning 4 ta asosiy termodinamik jarayoni (p–v '
                         'diagramma) va 1- va 2-qonunlar](/lessons/thermal/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.2. Termodinamikaning birinchi qonuni\n'
                         '\n'
                         'Termodinamikaning birinchi qonuni — bu energiyaning saqlanish va bir '
                         'turdan ikkinchi turga aylanish qonunidir. Agar 1 kg gazga tashqaridan q '
                         'miqdorda issiqlik bersak, bu energiya ikki yo‘nalishga sarflanadi: bir '
                         'qismi gazning o‘zini qizdirishga (ichki energiyasini Δu ga oshirishga), '
                         'qolgan qismi esa gazning kengayib porshenni itarishiga (tashqi mexanik '
                         'ish l bajarishga) ketadi.\n'
                         '\n'
                         '### 2.1-formula. Termodinamikaning birinchi qonuni (yopiq tizim va oqim '
                         'uchun)\n'
                         '\n'
                         '𝑞= Δ 𝑢+ 𝑙 𝑞= Δ ℎ+ 𝑙tex bu yerda: q — keltirilgan solishtirma issiqlik '
                         '(kJ/kg); Δu — ichki energiya o‘zgarishi; l — kengayish ishi; Δh — '
                         'entalpiya o‘zgarishi; ltex — turbina yoki kompressor valiga beriladigan '
                         'texnik ish (kJ/kg). Ikkinchi tenglama (q = Δh + ltex) issiqlik '
                         'energetikasining eng qulay ishchi qurolidir. Masalan, issiqlik '
                         'almashinuvi bo‘lmagan (izolyatsiyalangan) bug‘ turbinasida q = 0 '
                         'bo‘ladi, shunda\n'
                         '\n'
                         'turbinaning ishlab chiqaradigan texnik ishi shunchaki bug‘ning kirish va '
                         'chiqish entalpiyalari farqiga teng bo‘ladi: ltex = h1 − h2.\n'
                         '\n'
                         '## 2.3. To‘rtta asosiy termodinamik jarayon\n'
                         '\n'
                         'Rabinovich darsligining VI bobida ideal gazlarda kechadigan asosiy '
                         'jarayonlar tizimli bayon etilgan. Har bir jarayonda holat '
                         'parametrlaridan biri o‘zgarmas saqlanadi (yoki tashqi issiqlik '
                         'almashinuvi nolga teng bo‘ladi): Jarayon nomi O‘zgarmas kattalik Holat '
                         'bog‘liqligi Issiqlik (q) Energetikadagi real misoli Izoxorik Hajm (v = '
                         'const) p1 / T1 = p2 / T2 q = cv(T2 − T1); l = 0 Yopiq po‘lat ballonda '
                         'gazni qizdirish, benzinli dvigatelda yonish Izobarik Bosim (p = const) '
                         'v1 / T1 = v2 / T2 q = cp(T2 − T1) = Δh Bug‘ qozonida suvni qizdirish va '
                         'bug‘latish, gaz turbinasi yonish kamerasi Izotermik Harorat (T = const) '
                         'p1v1 = p2v2 q = l = RT ln(v2/v1) Kuchli sovutkichli ko‘p bosqichli '
                         'kompressorda gazni siqish Adiabatik Issiqlik almashmaydi (q = 0) p1v1 k '
                         '= p2v2 k q = 0; l = −Δu Bug‘ va gaz turbinalarida tez kengayish, '
                         'izolyatsiyalangan kompressor v p Izoxorik (v = const) Izobarik (p = '
                         'const) Izotermik (T = const) Adiabatik (q = 0)\n'
                         '\n'
                         'kengayish ishini ifodalaydi).\n'
                         '\n'
                         '## 2.4. Termodinamikaning ikkinchi qonuni va entropiya\n'
                         '\n'
                         'Birinchi qonun energiya miqdorining saqlanishini aytadi, lekin '
                         'jarayonning qaysi yo‘nalishda borishini cheklamaydi. Hayotda esa issiq '
                         'choy sovuq xonada o‘z-o‘zidan soviydi, lekin sovuq choy xonadagi havodan '
                         'issiqlik tortib olib qaynay olmaydi. Aynan mana shu tabiiy yo‘nalishni '
                         'termodinamikaning ikkinchi qonuni ifodalaydi: Klauzius ta’rifi: Issiqlik '
                         'o‘z-o‘zidan sovuq jismdan issiq jismga o‘ta olmaydi (buning uchun '
                         'tashqaridan ish — masalan, sovutkich yoki issiqlik nasosi kompressori '
                         'ishi talab etiladi). Kelvin–Plank ta’rifi: Issiqlik manbaidan olingan '
                         'issiqlikni 100 % to‘liq mexanik ishga aylantiruvchi davriy ishlaydigan '
                         'dvigatel (ikkinchi tur abadiy dvigatel) yaratib bo‘lmaydi; issiqlikning '
                         'bir qismi albatta sovuq manbaga (kondensatorga yoki atmosferaga) '
                         'chiqarib yuborilishi shart. Ikkinchi qonunni miqdoriy baholash uchun '
                         'entropiya (s, kJ/(kg·K)) tushunchasi kiritilgan. Qaytar jarayonlarda '
                         'entropiya o‘zgarishi Δs = q / T ga teng. Real (qaytmas) jarayonlarda — '
                         'masalan, ishqalanish, quvurdagi bosim yo‘qotishi yoki issiqlikning '
                         'harorat farqi orqali o‘tishida — entropiya har doim ortadi. Energetik '
                         'muhandis uchun bu juda muhim xulosa beradi: entropiya qancha ko‘p ortsa, '
                         'foydali ish bajarish imkoniyati (eksergiya) shuncha ko‘p yo‘qoladi.\n'
                         '\n'
                         '## 2.1-amaliy masala. Izobarik jarayonda havoni qizdirish\n'
                         '\n'
                         '> **Sharti:** O‘zgarmas bosimda m = 2 kg havo t1 = 20 °C dan t2 = 120 °C '
                         'gacha qizdirildi. Havo uchun cp = 1,005 kJ/(kg·K), cv = 0,718 kJ/(kg·K). '
                         'Berilgan issiqlik miqdorini (Q), ichki energiya o‘zgarishini (ΔU) va '
                         'bajarilgan kengayish ishini (L) toping. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: ΔT = t2 − t1 = 120 − 20 = 100 K.\n'
                         '>\n'
                         '> 2. Izobarik jarayonda keltirilgan umumiy issiqlik:\n'
                         '>\n'
                         '> Q = m · cp · ΔT = 2 · 1,005 · 100 = 201,0 kJ.\n'
                         '>\n'
                         '> 3. Ichki energiya o‘zgarishi:\n'
                         '>\n'
                         '> ΔU = m · cv · ΔT = 2 · 0,718 · 100 = 143,6 kJ.\n'
                         '>\n'
                         '> 4. 1-qonundan kengayish ishi:\n'
                         '>\n'
                         '> L = Q − ΔU = 201,0 − 143,6 = 57,4 kJ.\n'
                         '\n'
                         '**Xulosa:** Havoga berilgan 201 kJ issiqlikning 71,4 % qismi uni '
                         'qizdirishga (ΔU), qolgan 28,6 % qismi esa kengayish ishiga (L) '
                         'sarflandi.\n'
                         '\n'
                         '## 2.2-amaliy masala. Bug‘ turbinasida entalpiya farqi orqali quvvat '
                         'topish\n'
                         '\n'
                         '> **Sharti:** Bug‘ turbinasiga kirayotgan bug‘ning entalpiyasi h1 = 3450 '
                         'kJ/kg, turbinadan chiqayotgan bug‘ning entalpiyasi esa h2 = 2450 kJ/kg. '
                         'Turbinadan sekundiga D = 25 kg/s bug‘ o‘tmoqda (issiqlik yo‘qotishi q ≈ '
                         '0). Turbinaning ichki quvvatini (MW) toping. Yechish:\n'
                         '>\n'
                         '> 1. Oqim uchun 1-qonundan (q = 0): 1 kg bug‘ bajaradigan texnik ish '
                         'ltex = h1 − h2 = 3450 − 2450\n'
                         '>\n'
                         '> = 1000 kJ/kg.\n'
                         '>\n'
                         '> 2. Turbinaning ichki quvvati: Ni = D · ltex = 25 kg/s · 1000 kJ/kg = '
                         '25 000 kW = 25,0 MW.\n'
                         '\n'
                         '**Xulosa:** Entalpiya tushunchasi tufayli murakkab porshen-bosim '
                         'hisoblarisiz, ikki sonni ayirish orqali turbinaning to‘liq quvvatini '
                         'topish mumkin! Qaytmaslik va amaliy yo‘qotishlar Real qurilmalarda quvur '
                         'bo‘ylab bosim tushishi (drossellash), ishqalanish va issiqlikning '
                         'tashqariga chiqib ketishi jarayonni qaytmas qiladi. Shuning uchun real '
                         'turbinaning quvvati ideal adiabatik (izoentropik) quvvatning odatda '
                         '82–88 % ini tashkil etadi — bu ko‘rsatkich nisbiy ichki FIK (ηoi) '
                         'deyiladi. 2-dars bo‘yicha esda tuting 1-qonun (q = Δu + l) — energiya '
                         'yo‘qdan bor bo‘lmaydi; oqim qurilmalarida (qozon, turbina) asosiy '
                         'kattalik entalpiya (h) hisoblanadi. Suvning issiqlik sig‘imi (4,19 '
                         'kJ/(kg·K)) havonikidan ~4 marta yuqori — shuning uchun u issiqlik '
                         'tarmoqlarining asosiy tashuvchisidir. 2-qonun tufayli hech bir issiqlik '
                         'stansiyasi issiqlikni 100 % elektrga aylantira olmaydi; bir qism '
                         'issiqlik sovuq manbaga uzatilishi shart. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega o‘zgarmas bosimdagi issiqlik sig‘imi (cp) o‘zgarmas hajmdagidan '
                         '(cv) doim katta bo‘ladi?\n'
                         '\n'
                         '2. Izoxorik va adiabatik jarayonlarning bir-biridan asosiy farqi '
                         'nimada?\n'
                         '\n'
                         '3. Entropiyaning ortishi issiqlik stansiyasi samaradorligiga qanday '
                         'ta’sir qiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\Delta u + l, \\qquad q = \\Delta h + l_{\\text{tex}}, \\qquad h = '
                         'u + p \\cdot v\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'c_p - c_v = R, \\qquad k = \\frac{c_p}{c_v}, \\qquad N_i = D \\cdot (h_1 '
                         '- h_2)\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '7–10-sahifalar.*',
                   'ru': 'Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari Dars '
                         'maqsadi: Energiya saqlanish qonunini (1-qonun), issiqlik sig‘imi va '
                         'entalpiya mohiyatini, 4 ta asosiy gaz jarayonini hamda issiqlikning '
                         'tabiiy oqish yo‘nalishini (2-qonun va entropiya) oddiy tilda '
                         'o‘zlashtirish.\n'
                         '\n'
                         '## 2.1. Issiqlik sig‘imi, ichki energiya va entalpiya\n'
                         '\n'
                         '1 kilogramm moddaning haroratini 1 °C (yoki 1 K) ga ko‘tarish uchun '
                         'zarur bo‘lgan issiqlik miqdori solishtirma issiqlik sig‘imi (c) deyiladi '
                         '(birligi: kJ/(kg·K)). Suvning issiqlik sig‘imi tabiatdagi eng yuqori '
                         'qiymatlardan biri bo‘lib, qariyb 4,19 kJ/(kg·K) ga teng; havo esa '
                         'o‘zgarmas bosimda bor- yo‘g‘i 1,005 kJ/(kg·K) issiqlik sig‘imiga ega. '
                         'Aynan shuning uchun suv isitish tizimlarida eng qulay issiqlik eltuvchi '
                         'hisoblanadi — 1 kg suv 1 kg havoga qaraganda 4 barobar ko‘p issiqlik '
                         'tashiydi. Gazlarda ikki xil issiqlik sig‘imi farqlanadi: o‘zgarmas '
                         'hajmdagi (cv) va o‘zgarmas bosimdagi (cp). Gaz o‘zgarmas bosimda '
                         'qizdirilganda u nafaqat qiziydi, balki kengayib tashqi ish ham bajaradi, '
                         'shuning uchun har doim cp > cv bo‘ladi. Ularning farqi gaz doimiysiga '
                         'teng (Mayer tenglamasi: cp − cv = R), nisbati esa adiabata ko‘rsatkichi '
                         '(k = cp / cv; havo uchun k ≈ 1,4) deyiladi. Modda ichidagi '
                         'molekulalarning harakat va o‘zaro ta’sir energiyasi ichki energiya (u) '
                         'deb ataladi. Oqimda harakatlanayotgan suv, bug‘ yoki gaz (masalan, qozon '
                         'quvurlari va turbinada) uchun esa ichki energiyaga bosim energiyasi '
                         '(p·v) qo‘shilib, entalpiya (h = u + p·v, kJ/kg) tushunchasi kiritiladi. '
                         'Sodda qilib aytganda, entalpiya — oqayotgan bug‘ yoki issiq suvning o‘zi '
                         'bilan olib yuradigan to‘liq issiqlik zaxirasidir.\n'
                         '\n'
                         '![2.1-rasm. Ideal gazning 4 ta asosiy termodinamik jarayoni (p–v '
                         'diagramma) va 1- va 2-qonunlar](/lessons/thermal/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.2. Termodinamikaning birinchi qonuni\n'
                         '\n'
                         'Termodinamikaning birinchi qonuni — bu energiyaning saqlanish va bir '
                         'turdan ikkinchi turga aylanish qonunidir. Agar 1 kg gazga tashqaridan q '
                         'miqdorda issiqlik bersak, bu energiya ikki yo‘nalishga sarflanadi: bir '
                         'qismi gazning o‘zini qizdirishga (ichki energiyasini Δu ga oshirishga), '
                         'qolgan qismi esa gazning kengayib porshenni itarishiga (tashqi mexanik '
                         'ish l bajarishga) ketadi.\n'
                         '\n'
                         '### 2.1-formula. Termodinamikaning birinchi qonuni (yopiq tizim va oqim '
                         'uchun)\n'
                         '\n'
                         '𝑞= Δ 𝑢+ 𝑙 𝑞= Δ ℎ+ 𝑙tex bu yerda: q — keltirilgan solishtirma issiqlik '
                         '(kJ/kg); Δu — ichki energiya o‘zgarishi; l — kengayish ishi; Δh — '
                         'entalpiya o‘zgarishi; ltex — turbina yoki kompressor valiga beriladigan '
                         'texnik ish (kJ/kg). Ikkinchi tenglama (q = Δh + ltex) issiqlik '
                         'energetikasining eng qulay ishchi qurolidir. Masalan, issiqlik '
                         'almashinuvi bo‘lmagan (izolyatsiyalangan) bug‘ turbinasida q = 0 '
                         'bo‘ladi, shunda\n'
                         '\n'
                         'turbinaning ishlab chiqaradigan texnik ishi shunchaki bug‘ning kirish va '
                         'chiqish entalpiyalari farqiga teng bo‘ladi: ltex = h1 − h2.\n'
                         '\n'
                         '## 2.3. To‘rtta asosiy termodinamik jarayon\n'
                         '\n'
                         'Rabinovich darsligining VI bobida ideal gazlarda kechadigan asosiy '
                         'jarayonlar tizimli bayon etilgan. Har bir jarayonda holat '
                         'parametrlaridan biri o‘zgarmas saqlanadi (yoki tashqi issiqlik '
                         'almashinuvi nolga teng bo‘ladi): Jarayon nomi O‘zgarmas kattalik Holat '
                         'bog‘liqligi Issiqlik (q) Energetikadagi real misoli Izoxorik Hajm (v = '
                         'const) p1 / T1 = p2 / T2 q = cv(T2 − T1); l = 0 Yopiq po‘lat ballonda '
                         'gazni qizdirish, benzinli dvigatelda yonish Izobarik Bosim (p = const) '
                         'v1 / T1 = v2 / T2 q = cp(T2 − T1) = Δh Bug‘ qozonida suvni qizdirish va '
                         'bug‘latish, gaz turbinasi yonish kamerasi Izotermik Harorat (T = const) '
                         'p1v1 = p2v2 q = l = RT ln(v2/v1) Kuchli sovutkichli ko‘p bosqichli '
                         'kompressorda gazni siqish Adiabatik Issiqlik almashmaydi (q = 0) p1v1 k '
                         '= p2v2 k q = 0; l = −Δu Bug‘ va gaz turbinalarida tez kengayish, '
                         'izolyatsiyalangan kompressor v p Izoxorik (v = const) Izobarik (p = '
                         'const) Izotermik (T = const) Adiabatik (q = 0)\n'
                         '\n'
                         'kengayish ishini ifodalaydi).\n'
                         '\n'
                         '## 2.4. Termodinamikaning ikkinchi qonuni va entropiya\n'
                         '\n'
                         'Birinchi qonun energiya miqdorining saqlanishini aytadi, lekin '
                         'jarayonning qaysi yo‘nalishda borishini cheklamaydi. Hayotda esa issiq '
                         'choy sovuq xonada o‘z-o‘zidan soviydi, lekin sovuq choy xonadagi havodan '
                         'issiqlik tortib olib qaynay olmaydi. Aynan mana shu tabiiy yo‘nalishni '
                         'termodinamikaning ikkinchi qonuni ifodalaydi: Klauzius ta’rifi: Issiqlik '
                         'o‘z-o‘zidan sovuq jismdan issiq jismga o‘ta olmaydi (buning uchun '
                         'tashqaridan ish — masalan, sovutkich yoki issiqlik nasosi kompressori '
                         'ishi talab etiladi). Kelvin–Plank ta’rifi: Issiqlik manbaidan olingan '
                         'issiqlikni 100 % to‘liq mexanik ishga aylantiruvchi davriy ishlaydigan '
                         'dvigatel (ikkinchi tur abadiy dvigatel) yaratib bo‘lmaydi; issiqlikning '
                         'bir qismi albatta sovuq manbaga (kondensatorga yoki atmosferaga) '
                         'chiqarib yuborilishi shart. Ikkinchi qonunni miqdoriy baholash uchun '
                         'entropiya (s, kJ/(kg·K)) tushunchasi kiritilgan. Qaytar jarayonlarda '
                         'entropiya o‘zgarishi Δs = q / T ga teng. Real (qaytmas) jarayonlarda — '
                         'masalan, ishqalanish, quvurdagi bosim yo‘qotishi yoki issiqlikning '
                         'harorat farqi orqali o‘tishida — entropiya har doim ortadi. Energetik '
                         'muhandis uchun bu juda muhim xulosa beradi: entropiya qancha ko‘p ortsa, '
                         'foydali ish bajarish imkoniyati (eksergiya) shuncha ko‘p yo‘qoladi.\n'
                         '\n'
                         '## 2.1-amaliy masala. Izobarik jarayonda havoni qizdirish\n'
                         '\n'
                         '> **Sharti:** O‘zgarmas bosimda m = 2 kg havo t1 = 20 °C dan t2 = 120 °C '
                         'gacha qizdirildi. Havo uchun cp = 1,005 kJ/(kg·K), cv = 0,718 kJ/(kg·K). '
                         'Berilgan issiqlik miqdorini (Q), ichki energiya o‘zgarishini (ΔU) va '
                         'bajarilgan kengayish ishini (L) toping. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: ΔT = t2 − t1 = 120 − 20 = 100 K.\n'
                         '>\n'
                         '> 2. Izobarik jarayonda keltirilgan umumiy issiqlik:\n'
                         '>\n'
                         '> Q = m · cp · ΔT = 2 · 1,005 · 100 = 201,0 kJ.\n'
                         '>\n'
                         '> 3. Ichki energiya o‘zgarishi:\n'
                         '>\n'
                         '> ΔU = m · cv · ΔT = 2 · 0,718 · 100 = 143,6 kJ.\n'
                         '>\n'
                         '> 4. 1-qonundan kengayish ishi:\n'
                         '>\n'
                         '> L = Q − ΔU = 201,0 − 143,6 = 57,4 kJ.\n'
                         '\n'
                         '**Xulosa:** Havoga berilgan 201 kJ issiqlikning 71,4 % qismi uni '
                         'qizdirishga (ΔU), qolgan 28,6 % qismi esa kengayish ishiga (L) '
                         'sarflandi.\n'
                         '\n'
                         '## 2.2-amaliy masala. Bug‘ turbinasida entalpiya farqi orqali quvvat '
                         'topish\n'
                         '\n'
                         '> **Sharti:** Bug‘ turbinasiga kirayotgan bug‘ning entalpiyasi h1 = 3450 '
                         'kJ/kg, turbinadan chiqayotgan bug‘ning entalpiyasi esa h2 = 2450 kJ/kg. '
                         'Turbinadan sekundiga D = 25 kg/s bug‘ o‘tmoqda (issiqlik yo‘qotishi q ≈ '
                         '0). Turbinaning ichki quvvatini (MW) toping. Yechish:\n'
                         '>\n'
                         '> 1. Oqim uchun 1-qonundan (q = 0): 1 kg bug‘ bajaradigan texnik ish '
                         'ltex = h1 − h2 = 3450 − 2450\n'
                         '>\n'
                         '> = 1000 kJ/kg.\n'
                         '>\n'
                         '> 2. Turbinaning ichki quvvati: Ni = D · ltex = 25 kg/s · 1000 kJ/kg = '
                         '25 000 kW = 25,0 MW.\n'
                         '\n'
                         '**Xulosa:** Entalpiya tushunchasi tufayli murakkab porshen-bosim '
                         'hisoblarisiz, ikki sonni ayirish orqali turbinaning to‘liq quvvatini '
                         'topish mumkin! Qaytmaslik va amaliy yo‘qotishlar Real qurilmalarda quvur '
                         'bo‘ylab bosim tushishi (drossellash), ishqalanish va issiqlikning '
                         'tashqariga chiqib ketishi jarayonni qaytmas qiladi. Shuning uchun real '
                         'turbinaning quvvati ideal adiabatik (izoentropik) quvvatning odatda '
                         '82–88 % ini tashkil etadi — bu ko‘rsatkich nisbiy ichki FIK (ηoi) '
                         'deyiladi. 2-dars bo‘yicha esda tuting 1-qonun (q = Δu + l) — energiya '
                         'yo‘qdan bor bo‘lmaydi; oqim qurilmalarida (qozon, turbina) asosiy '
                         'kattalik entalpiya (h) hisoblanadi. Suvning issiqlik sig‘imi (4,19 '
                         'kJ/(kg·K)) havonikidan ~4 marta yuqori — shuning uchun u issiqlik '
                         'tarmoqlarining asosiy tashuvchisidir. 2-qonun tufayli hech bir issiqlik '
                         'stansiyasi issiqlikni 100 % elektrga aylantira olmaydi; bir qism '
                         'issiqlik sovuq manbaga uzatilishi shart. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega o‘zgarmas bosimdagi issiqlik sig‘imi (cp) o‘zgarmas hajmdagidan '
                         '(cv) doim katta bo‘ladi?\n'
                         '\n'
                         '2. Izoxorik va adiabatik jarayonlarning bir-biridan asosiy farqi '
                         'nimada?\n'
                         '\n'
                         '3. Entropiyaning ortishi issiqlik stansiyasi samaradorligiga qanday '
                         'ta’sir qiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\Delta u + l, \\qquad q = \\Delta h + l_{\\text{tex}}, \\qquad h = '
                         'u + p \\cdot v\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'c_p - c_v = R, \\qquad k = \\frac{c_p}{c_v}, \\qquad N_i = D \\cdot (h_1 '
                         '- h_2)\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '7–10-sahifalar.*',
                   'en': 'Termodinamikaning 1- va 2-qonunlari hamda asosiy gaz jarayonlari Dars '
                         'maqsadi: Energiya saqlanish qonunini (1-qonun), issiqlik sig‘imi va '
                         'entalpiya mohiyatini, 4 ta asosiy gaz jarayonini hamda issiqlikning '
                         'tabiiy oqish yo‘nalishini (2-qonun va entropiya) oddiy tilda '
                         'o‘zlashtirish.\n'
                         '\n'
                         '## 2.1. Issiqlik sig‘imi, ichki energiya va entalpiya\n'
                         '\n'
                         '1 kilogramm moddaning haroratini 1 °C (yoki 1 K) ga ko‘tarish uchun '
                         'zarur bo‘lgan issiqlik miqdori solishtirma issiqlik sig‘imi (c) deyiladi '
                         '(birligi: kJ/(kg·K)). Suvning issiqlik sig‘imi tabiatdagi eng yuqori '
                         'qiymatlardan biri bo‘lib, qariyb 4,19 kJ/(kg·K) ga teng; havo esa '
                         'o‘zgarmas bosimda bor- yo‘g‘i 1,005 kJ/(kg·K) issiqlik sig‘imiga ega. '
                         'Aynan shuning uchun suv isitish tizimlarida eng qulay issiqlik eltuvchi '
                         'hisoblanadi — 1 kg suv 1 kg havoga qaraganda 4 barobar ko‘p issiqlik '
                         'tashiydi. Gazlarda ikki xil issiqlik sig‘imi farqlanadi: o‘zgarmas '
                         'hajmdagi (cv) va o‘zgarmas bosimdagi (cp). Gaz o‘zgarmas bosimda '
                         'qizdirilganda u nafaqat qiziydi, balki kengayib tashqi ish ham bajaradi, '
                         'shuning uchun har doim cp > cv bo‘ladi. Ularning farqi gaz doimiysiga '
                         'teng (Mayer tenglamasi: cp − cv = R), nisbati esa adiabata ko‘rsatkichi '
                         '(k = cp / cv; havo uchun k ≈ 1,4) deyiladi. Modda ichidagi '
                         'molekulalarning harakat va o‘zaro ta’sir energiyasi ichki energiya (u) '
                         'deb ataladi. Oqimda harakatlanayotgan suv, bug‘ yoki gaz (masalan, qozon '
                         'quvurlari va turbinada) uchun esa ichki energiyaga bosim energiyasi '
                         '(p·v) qo‘shilib, entalpiya (h = u + p·v, kJ/kg) tushunchasi kiritiladi. '
                         'Sodda qilib aytganda, entalpiya — oqayotgan bug‘ yoki issiq suvning o‘zi '
                         'bilan olib yuradigan to‘liq issiqlik zaxirasidir.\n'
                         '\n'
                         '![2.1-rasm. Ideal gazning 4 ta asosiy termodinamik jarayoni (p–v '
                         'diagramma) va 1- va 2-qonunlar](/lessons/thermal/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.2. Termodinamikaning birinchi qonuni\n'
                         '\n'
                         'Termodinamikaning birinchi qonuni — bu energiyaning saqlanish va bir '
                         'turdan ikkinchi turga aylanish qonunidir. Agar 1 kg gazga tashqaridan q '
                         'miqdorda issiqlik bersak, bu energiya ikki yo‘nalishga sarflanadi: bir '
                         'qismi gazning o‘zini qizdirishga (ichki energiyasini Δu ga oshirishga), '
                         'qolgan qismi esa gazning kengayib porshenni itarishiga (tashqi mexanik '
                         'ish l bajarishga) ketadi.\n'
                         '\n'
                         '### 2.1-formula. Termodinamikaning birinchi qonuni (yopiq tizim va oqim '
                         'uchun)\n'
                         '\n'
                         '𝑞= Δ 𝑢+ 𝑙 𝑞= Δ ℎ+ 𝑙tex bu yerda: q — keltirilgan solishtirma issiqlik '
                         '(kJ/kg); Δu — ichki energiya o‘zgarishi; l — kengayish ishi; Δh — '
                         'entalpiya o‘zgarishi; ltex — turbina yoki kompressor valiga beriladigan '
                         'texnik ish (kJ/kg). Ikkinchi tenglama (q = Δh + ltex) issiqlik '
                         'energetikasining eng qulay ishchi qurolidir. Masalan, issiqlik '
                         'almashinuvi bo‘lmagan (izolyatsiyalangan) bug‘ turbinasida q = 0 '
                         'bo‘ladi, shunda\n'
                         '\n'
                         'turbinaning ishlab chiqaradigan texnik ishi shunchaki bug‘ning kirish va '
                         'chiqish entalpiyalari farqiga teng bo‘ladi: ltex = h1 − h2.\n'
                         '\n'
                         '## 2.3. To‘rtta asosiy termodinamik jarayon\n'
                         '\n'
                         'Rabinovich darsligining VI bobida ideal gazlarda kechadigan asosiy '
                         'jarayonlar tizimli bayon etilgan. Har bir jarayonda holat '
                         'parametrlaridan biri o‘zgarmas saqlanadi (yoki tashqi issiqlik '
                         'almashinuvi nolga teng bo‘ladi): Jarayon nomi O‘zgarmas kattalik Holat '
                         'bog‘liqligi Issiqlik (q) Energetikadagi real misoli Izoxorik Hajm (v = '
                         'const) p1 / T1 = p2 / T2 q = cv(T2 − T1); l = 0 Yopiq po‘lat ballonda '
                         'gazni qizdirish, benzinli dvigatelda yonish Izobarik Bosim (p = const) '
                         'v1 / T1 = v2 / T2 q = cp(T2 − T1) = Δh Bug‘ qozonida suvni qizdirish va '
                         'bug‘latish, gaz turbinasi yonish kamerasi Izotermik Harorat (T = const) '
                         'p1v1 = p2v2 q = l = RT ln(v2/v1) Kuchli sovutkichli ko‘p bosqichli '
                         'kompressorda gazni siqish Adiabatik Issiqlik almashmaydi (q = 0) p1v1 k '
                         '= p2v2 k q = 0; l = −Δu Bug‘ va gaz turbinalarida tez kengayish, '
                         'izolyatsiyalangan kompressor v p Izoxorik (v = const) Izobarik (p = '
                         'const) Izotermik (T = const) Adiabatik (q = 0)\n'
                         '\n'
                         'kengayish ishini ifodalaydi).\n'
                         '\n'
                         '## 2.4. Termodinamikaning ikkinchi qonuni va entropiya\n'
                         '\n'
                         'Birinchi qonun energiya miqdorining saqlanishini aytadi, lekin '
                         'jarayonning qaysi yo‘nalishda borishini cheklamaydi. Hayotda esa issiq '
                         'choy sovuq xonada o‘z-o‘zidan soviydi, lekin sovuq choy xonadagi havodan '
                         'issiqlik tortib olib qaynay olmaydi. Aynan mana shu tabiiy yo‘nalishni '
                         'termodinamikaning ikkinchi qonuni ifodalaydi: Klauzius ta’rifi: Issiqlik '
                         'o‘z-o‘zidan sovuq jismdan issiq jismga o‘ta olmaydi (buning uchun '
                         'tashqaridan ish — masalan, sovutkich yoki issiqlik nasosi kompressori '
                         'ishi talab etiladi). Kelvin–Plank ta’rifi: Issiqlik manbaidan olingan '
                         'issiqlikni 100 % to‘liq mexanik ishga aylantiruvchi davriy ishlaydigan '
                         'dvigatel (ikkinchi tur abadiy dvigatel) yaratib bo‘lmaydi; issiqlikning '
                         'bir qismi albatta sovuq manbaga (kondensatorga yoki atmosferaga) '
                         'chiqarib yuborilishi shart. Ikkinchi qonunni miqdoriy baholash uchun '
                         'entropiya (s, kJ/(kg·K)) tushunchasi kiritilgan. Qaytar jarayonlarda '
                         'entropiya o‘zgarishi Δs = q / T ga teng. Real (qaytmas) jarayonlarda — '
                         'masalan, ishqalanish, quvurdagi bosim yo‘qotishi yoki issiqlikning '
                         'harorat farqi orqali o‘tishida — entropiya har doim ortadi. Energetik '
                         'muhandis uchun bu juda muhim xulosa beradi: entropiya qancha ko‘p ortsa, '
                         'foydali ish bajarish imkoniyati (eksergiya) shuncha ko‘p yo‘qoladi.\n'
                         '\n'
                         '## 2.1-amaliy masala. Izobarik jarayonda havoni qizdirish\n'
                         '\n'
                         '> **Sharti:** O‘zgarmas bosimda m = 2 kg havo t1 = 20 °C dan t2 = 120 °C '
                         'gacha qizdirildi. Havo uchun cp = 1,005 kJ/(kg·K), cv = 0,718 kJ/(kg·K). '
                         'Berilgan issiqlik miqdorini (Q), ichki energiya o‘zgarishini (ΔU) va '
                         'bajarilgan kengayish ishini (L) toping. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: ΔT = t2 − t1 = 120 − 20 = 100 K.\n'
                         '>\n'
                         '> 2. Izobarik jarayonda keltirilgan umumiy issiqlik:\n'
                         '>\n'
                         '> Q = m · cp · ΔT = 2 · 1,005 · 100 = 201,0 kJ.\n'
                         '>\n'
                         '> 3. Ichki energiya o‘zgarishi:\n'
                         '>\n'
                         '> ΔU = m · cv · ΔT = 2 · 0,718 · 100 = 143,6 kJ.\n'
                         '>\n'
                         '> 4. 1-qonundan kengayish ishi:\n'
                         '>\n'
                         '> L = Q − ΔU = 201,0 − 143,6 = 57,4 kJ.\n'
                         '\n'
                         '**Xulosa:** Havoga berilgan 201 kJ issiqlikning 71,4 % qismi uni '
                         'qizdirishga (ΔU), qolgan 28,6 % qismi esa kengayish ishiga (L) '
                         'sarflandi.\n'
                         '\n'
                         '## 2.2-amaliy masala. Bug‘ turbinasida entalpiya farqi orqali quvvat '
                         'topish\n'
                         '\n'
                         '> **Sharti:** Bug‘ turbinasiga kirayotgan bug‘ning entalpiyasi h1 = 3450 '
                         'kJ/kg, turbinadan chiqayotgan bug‘ning entalpiyasi esa h2 = 2450 kJ/kg. '
                         'Turbinadan sekundiga D = 25 kg/s bug‘ o‘tmoqda (issiqlik yo‘qotishi q ≈ '
                         '0). Turbinaning ichki quvvatini (MW) toping. Yechish:\n'
                         '>\n'
                         '> 1. Oqim uchun 1-qonundan (q = 0): 1 kg bug‘ bajaradigan texnik ish '
                         'ltex = h1 − h2 = 3450 − 2450\n'
                         '>\n'
                         '> = 1000 kJ/kg.\n'
                         '>\n'
                         '> 2. Turbinaning ichki quvvati: Ni = D · ltex = 25 kg/s · 1000 kJ/kg = '
                         '25 000 kW = 25,0 MW.\n'
                         '\n'
                         '**Xulosa:** Entalpiya tushunchasi tufayli murakkab porshen-bosim '
                         'hisoblarisiz, ikki sonni ayirish orqali turbinaning to‘liq quvvatini '
                         'topish mumkin! Qaytmaslik va amaliy yo‘qotishlar Real qurilmalarda quvur '
                         'bo‘ylab bosim tushishi (drossellash), ishqalanish va issiqlikning '
                         'tashqariga chiqib ketishi jarayonni qaytmas qiladi. Shuning uchun real '
                         'turbinaning quvvati ideal adiabatik (izoentropik) quvvatning odatda '
                         '82–88 % ini tashkil etadi — bu ko‘rsatkich nisbiy ichki FIK (ηoi) '
                         'deyiladi. 2-dars bo‘yicha esda tuting 1-qonun (q = Δu + l) — energiya '
                         'yo‘qdan bor bo‘lmaydi; oqim qurilmalarida (qozon, turbina) asosiy '
                         'kattalik entalpiya (h) hisoblanadi. Suvning issiqlik sig‘imi (4,19 '
                         'kJ/(kg·K)) havonikidan ~4 marta yuqori — shuning uchun u issiqlik '
                         'tarmoqlarining asosiy tashuvchisidir. 2-qonun tufayli hech bir issiqlik '
                         'stansiyasi issiqlikni 100 % elektrga aylantira olmaydi; bir qism '
                         'issiqlik sovuq manbaga uzatilishi shart. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega o‘zgarmas bosimdagi issiqlik sig‘imi (cp) o‘zgarmas hajmdagidan '
                         '(cv) doim katta bo‘ladi?\n'
                         '\n'
                         '2. Izoxorik va adiabatik jarayonlarning bir-biridan asosiy farqi '
                         'nimada?\n'
                         '\n'
                         '3. Entropiyaning ortishi issiqlik stansiyasi samaradorligiga qanday '
                         'ta’sir qiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\Delta u + l, \\qquad q = \\Delta h + l_{\\text{tex}}, \\qquad h = '
                         'u + p \\cdot v\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'c_p - c_v = R, \\qquad k = \\frac{c_p}{c_v}, \\qquad N_i = D \\cdot (h_1 '
                         '- h_2)\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '7–10-sahifalar.*'},
  'formulas': [{'symbol': 'c_p − c_v',
                'expression': 'c_p − c_v = R ; k = c_p / c_v',
                'unit': 'kJ/(kg·K)',
                'description_i18n': {'uz': 'Mayer tenglamasi va adiabata ko‘rsatkichi',
                                     'ru': 'Mayer tenglamasi va adiabata ko‘rsatkichi',
                                     'en': 'Mayer tenglamasi va adiabata ko‘rsatkichi'}},
               {'symbol': 'q (1-qonun)',
                'expression': 'q = Δu + l ; q = Δh + l_tex',
                'unit': 'kJ/kg',
                'description_i18n': {'uz': 'Termodinamikaning 1-qonuni (yopiq tizim va oqim)',
                                     'ru': 'Termodinamikaning 1-qonuni (yopiq tizim va oqim)',
                                     'en': 'Termodinamikaning 1-qonuni (yopiq tizim va oqim)'}},
               {'symbol': 'N_i',
                'expression': 'N_i = D · (h_1 − h_2)',
                'unit': 'kW (MW)',
                'description_i18n': {'uz': 'Bug‘ turbinasining ichki quvvati',
                                     'ru': 'Bug‘ turbinasining ichki quvvati',
                                     'en': 'Bug‘ turbinasining ichki quvvati'}},
               {'symbol': 'Δs',
                'expression': 'Δs = q / T',
                'unit': 'kJ/(kg·K)',
                'description_i18n': {'uz': 'Qaytar jarayonda entropiya o‘zgarishi',
                                     'ru': 'Qaytar jarayonda entropiya o‘zgarishi',
                                     'en': 'Qaytar jarayonda entropiya o‘zgarishi'}}],
  'quiz_data': [{'id': 'th2_q1',
                 'question_i18n': {'uz': 'Nega gazlarda o‘zgarmas bosimdagi issiqlik sig‘imi (c_p) '
                                         'o‘zgarmas hajmdagidan (c_v) doim katta bo‘ladi?',
                                   'ru': 'Nega gazlarda o‘zgarmas bosimdagi issiqlik sig‘imi (c_p) '
                                         'o‘zgarmas hajmdagidan (c_v) doim katta bo‘ladi?',
                                   'en': 'Nega gazlarda o‘zgarmas bosimdagi issiqlik sig‘imi (c_p) '
                                         'o‘zgarmas hajmdagidan (c_v) doim katta bo‘ladi?'},
                 'options_i18n': {'uz': ['Chunki bosim o‘zgarganda massa ortadi',
                                         'Chunki o‘zgarmas bosimda qizdirilganda gaz kengayib '
                                         'tashqi ish ham bajaradi',
                                         'Chunki c_v faqat suyuqliklarga tegishli',
                                         'Chunki harorat Kelvinda o‘lchanadi'],
                                  'ru': ['Chunki bosim o‘zgarganda massa ortadi',
                                         'Chunki o‘zgarmas bosimda qizdirilganda gaz kengayib '
                                         'tashqi ish ham bajaradi',
                                         'Chunki c_v faqat suyuqliklarga tegishli',
                                         'Chunki harorat Kelvinda o‘lchanadi'],
                                  'en': ['Chunki bosim o‘zgarganda massa ortadi',
                                         'Chunki o‘zgarmas bosimda qizdirilganda gaz kengayib '
                                         'tashqi ish ham bajaradi',
                                         'Chunki c_v faqat suyuqliklarga tegishli',
                                         'Chunki harorat Kelvinda o‘lchanadi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'O‘zgarmas bosimda berilgan issiqlik ham ichki '
                                            'energiyani oshirishga, ham kengayish ishini '
                                            'bajarishga ketadi (c_p − c_v = R).',
                                      'ru': 'O‘zgarmas bosimda berilgan issiqlik ham ichki '
                                            'energiyani oshirishga, ham kengayish ishini '
                                            'bajarishga ketadi (c_p − c_v = R).',
                                      'en': 'O‘zgarmas bosimda berilgan issiqlik ham ichki '
                                            'energiyani oshirishga, ham kengayish ishini '
                                            'bajarishga ketadi (c_p − c_v = R).'}},
                {'id': 'th2_q2',
                 'question_i18n': {'uz': 'Bug‘ turbinasiga kirish entalpiyasi h1 = 3450 kJ/kg, '
                                         'chiqish h2 = 2450 kJ/kg va bug‘ sarfi D = 25 kg/s (q ≈ '
                                         '0). Turbinaning ichki quvvati qancha?',
                                   'ru': 'Bug‘ turbinasiga kirish entalpiyasi h1 = 3450 kJ/kg, '
                                         'chiqish h2 = 2450 kJ/kg va bug‘ sarfi D = 25 kg/s (q ≈ '
                                         '0). Turbinaning ichki quvvati qancha?',
                                   'en': 'Bug‘ turbinasiga kirish entalpiyasi h1 = 3450 kJ/kg, '
                                         'chiqish h2 = 2450 kJ/kg va bug‘ sarfi D = 25 kg/s (q ≈ '
                                         '0). Turbinaning ichki quvvati qancha?'},
                 'options_i18n': {'uz': ['10,0 MW', '25,0 MW', '50,0 MW', '86,25 MW'],
                                  'ru': ['10,0 MW', '25,0 MW', '50,0 MW', '86,25 MW'],
                                  'en': ['10,0 MW', '25,0 MW', '50,0 MW', '86,25 MW']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'l_tex = 3450 − 2450 = 1000 kJ/kg; N_i = 25 · 1000 = '
                                            '25 000 kW = 25,0 MW.',
                                      'ru': 'l_tex = 3450 − 2450 = 1000 kJ/kg; N_i = 25 · 1000 = '
                                            '25 000 kW = 25,0 MW.',
                                      'en': 'l_tex = 3450 − 2450 = 1000 kJ/kg; N_i = 25 · 1000 = '
                                            '25 000 kW = 25,0 MW.'}},
                {'id': 'th2_q3',
                 'question_i18n': {'uz': 'Qaysi termodinamik jarayonda kengayish ishi nolga teng '
                                         '(l = 0)?',
                                   'ru': 'Qaysi termodinamik jarayonda kengayish ishi nolga teng '
                                         '(l = 0)?',
                                   'en': 'Qaysi termodinamik jarayonda kengayish ishi nolga teng '
                                         '(l = 0)?'},
                 'options_i18n': {'uz': ['Izobarik', 'Izotermik', 'Izoxorik', 'Adiabatik'],
                                  'ru': ['Izobarik', 'Izotermik', 'Izoxorik', 'Adiabatik'],
                                  'en': ['Izobarik', 'Izotermik', 'Izoxorik', 'Adiabatik']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Izoxorik jarayonda hajm o‘zgarmaydi (v = const), '
                                            'shuning uchun kengayish ishi l = 0.',
                                      'ru': 'Izoxorik jarayonda hajm o‘zgarmaydi (v = const), '
                                            'shuning uchun kengayish ishi l = 0.',
                                      'en': 'Izoxorik jarayonda hajm o‘zgarmaydi (v = const), '
                                            'shuning uchun kengayish ishi l = 0.'}},
                {'id': 'th2_q4',
                 'question_i18n': {'uz': '1 kg suv 1 kg havoga qaraganda taxminan necha barobar '
                                         'ko‘p issiqlik tashiydi?',
                                   'ru': '1 kg suv 1 kg havoga qaraganda taxminan necha barobar '
                                         'ko‘p issiqlik tashiydi?',
                                   'en': '1 kg suv 1 kg havoga qaraganda taxminan necha barobar '
                                         'ko‘p issiqlik tashiydi?'},
                 'options_i18n': {'uz': ['~2 barobar', '~4 barobar', '~10 barobar', 'Bir xil'],
                                  'ru': ['~2 barobar', '~4 barobar', '~10 barobar', 'Bir xil'],
                                  'en': ['~2 barobar', '~4 barobar', '~10 barobar', 'Bir xil']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Suvning issiqlik sig‘imi 4,19 kJ/(kg·K), havoniki '
                                            '1,005 kJ/(kg·K) — qariyb 4,17 barobar yuqori.',
                                      'ru': 'Suvning issiqlik sig‘imi 4,19 kJ/(kg·K), havoniki '
                                            '1,005 kJ/(kg·K) — qariyb 4,17 barobar yuqori.',
                                      'en': 'Suvning issiqlik sig‘imi 4,19 kJ/(kg·K), havoniki '
                                            '1,005 kJ/(kg·K) — qariyb 4,17 barobar yuqori.'}},
                {'id': 'th2_q5',
                 'question_i18n': {'uz': 'Real qaytmas jarayonlarda entropiyaning ortishi issiqlik '
                                         'stansiyasi uchun nimani anglatadi?',
                                   'ru': 'Real qaytmas jarayonlarda entropiyaning ortishi issiqlik '
                                         'stansiyasi uchun nimani anglatadi?',
                                   'en': 'Real qaytmas jarayonlarda entropiyaning ortishi issiqlik '
                                         'stansiyasi uchun nimani anglatadi?'},
                 'options_i18n': {'uz': ['Quvvat 100% ga yetishini',
                                         'Foydali ish bajarish imkoniyati (eksergiya) yo‘qolishini',
                                         'Qozon bosimi ko‘tarilishini',
                                         'Yoqilg‘i sarfi kamayishini'],
                                  'ru': ['Quvvat 100% ga yetishini',
                                         'Foydali ish bajarish imkoniyati (eksergiya) yo‘qolishini',
                                         'Qozon bosimi ko‘tarilishini',
                                         'Yoqilg‘i sarfi kamayishini'],
                                  'en': ['Quvvat 100% ga yetishini',
                                         'Foydali ish bajarish imkoniyati (eksergiya) yo‘qolishini',
                                         'Qozon bosimi ko‘tarilishini',
                                         'Yoqilg‘i sarfi kamayishini']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Ishqalanish va drossellash natijasida entropiya '
                                            'ortadi, bu esa foydali ish qobiliyati (eksergiya) '
                                            'kamayishiga olib keladi.',
                                      'ru': 'Ishqalanish va drossellash natijasida entropiya '
                                            'ortadi, bu esa foydali ish qobiliyati (eksergiya) '
                                            'kamayishiga olib keladi.',
                                      'en': 'Ishqalanish va drossellash natijasida entropiya '
                                            'ortadi, bu esa foydali ish qobiliyati (eksergiya) '
                                            'kamayishiga olib keladi.'}}]},
 {'order_index': 3,
  'title_i18n': {'uz': '3-dars. Issiqlik dvigatellari sikllari: Karno, Renkin va Brayton',
                 'ru': 'Урок 3. Циклы тепловых двигателей: Карно, Ренкина и Брайтона',
                 'en': 'Lesson 3. Heat Engine Cycles: Carnot, Rankine & Brayton'},
  'content_i18n': {'uz': '**Issiqlik dvigatellari sikllari:** Karno, Renkin va Brayton Dars '
                         'maqsadi: Issiqlik qanday qilib uzluksiz aylanma siklda elektr '
                         'energiyasiga aylanishini, Karno maksimal FIK chegarasini hamda bug‘ '
                         '(Renkin), gaz (Brayton) va bug‘-gaz (BGQ) sikllarining ishlash mantiqini '
                         'tushunish.\n'
                         '\n'
                         '## 3.1. Aylanma jarayon (sikl) va termik FIK nima?\n'
                         '\n'
                         'Agar gazni bir marta kengaytirib ish olsak, porshen oxiriga borib '
                         'to‘xtab qoladi. Elektr stansiyasi kuniga 24 soat to‘xtovsiz ishlashi '
                         'uchun ishchi jism dastlabki holatiga qaytib keladigan yopiq jarayonlar '
                         'zanjiri — aylanma jarayon (termodinamik sikl) tashkil etilishi kerak. '
                         'Har qanday issiqlik dvigatelida ishchi jism issiq manbadan (masalan, '
                         'qozon o‘txonasidan) q1 issiqlik oladi, uning bir qismini foydali mexanik '
                         'ishga (lsikl = q1 − q2) aylantiradi, qolgan q2 issiqlikni esa sovuq '
                         'manbaga (kondensator yoki tashqi muhitga) chiqarib yuboradi. Siklning '
                         'samaradorligi termik foydali ish koeffitsiyenti (FIK, ηt) bilan '
                         'baholanadi.\n'
                         '\n'
                         '### 3.1-formula. Issiqlik siklining termik FIK va Karno sikli maksimal '
                         'FIK\n'
                         '\n'
                         '𝜂𝑡= 𝑞1 −𝑞2 𝑞1 = 1 −𝑞2 𝑞1 𝜂𝐾= 1 −𝑇2 𝑇1 bu yerda: q1 — issiq manbadan '
                         'olingan issiqlik; q2 — sovuq manbaga berilgan issiqlik; T1 — issiq manba '
                         'absolyut harorati (K); T2 — sovuq manba absolyut harorati (K).\n'
                         '\n'
                         '![3.1-rasm. Issiq va sovuq manba haroratlarining Karno maksimal FIK ga '
                         "ta'siri (3.1-formula asosida)](/lessons/thermal/dars03_rasm01.png)\n"
                         '\n'
                         '## 3.2. Karno sikli — tabiat qo‘ygan eng yuqori chegara\n'
                         '\n'
                         "![3.2-rasm. Kombinatsiyalangan Bug'-Gaz Qurilmasi (BGQ / CCGT, η = 55–60 "
                         '%) issiqlik sxemasi](/lessons/thermal/dars03_rasm02.png)\n'
                         '\n'
                         'Fransuz muhandisi Sadi Karno isbotlaganidek, berilgan T1 va T2 '
                         'haroratlar oralig‘ida ishlaydigan barcha dvigatellar ichida eng yuqori '
                         'FIK ga faqat ideal qaytar Karno sikli (2 ta izoterma va 2 ta adiabata) '
                         'erisha oladi. E’tibor bering: Karno FIK ishchi jismning turiga bog‘liq '
                         'emas, u faqat haroratlarga bog‘liq! Bundan butun issiqlik '
                         'energetikasining bosh strategiyasi kelib chiqadi: stansiyaning FIK ni '
                         'oshirish uchun issiq manba haroratini (T1) imkon qadar ko‘tarish, sovuq '
                         'manba haroratini (T2) esa imkon qadar pasaytirish kerak. Masalan, '
                         'zamonaviy gaz turbinalarida yonish harorati 1200–1400 °C gacha '
                         'ko‘tarilishi aynan Karno qonunidan kelib chiqadi.\n'
                         '\n'
                         '## 3.3. Bug‘-kuch stansiyalari (Renkin sikli) va gaz turbinalari\n'
                         '\n'
                         '(Brayton sikli) Amaliyotda Karno siklini to‘liq amalga oshirish texnik '
                         'jihatdan qiyin (nam bug‘ni siqish qiyin), shuning uchun IES va IEM larda '
                         'uchta asosiy real sikl qo‘llaniladi (Rabinovich VIII bob va Pankratov '
                         '3–4-boblar):\n'
                         '\n'
                         '1. Renkin sikli (Bug‘ turbinasi / IES asosi): 4 ta asosiy qurilmadan '
                         'iborat: (1) Ta’minlash nasosi suv\n'
                         '\n'
                         'bosimini ko‘taradi; (2) Bug‘ qozoni suvni qaynatib, yuqori bosimli o‘ta '
                         'qizdirilgan bug‘ga aylantiradi; (3) Bug‘ turbinasi bug‘ni kengaytirib '
                         'generatorni aylantiradi; (4) Kondensator ishlatilgan bug‘ni sovutib yana '
                         'suvga (kondensatga) aylantiradi. An’anaviy bug‘ IES larining elektr FIK '
                         'odatda 35–42 % atrofida bo‘ladi.\n'
                         '\n'
                         '2. Brayton sikli (Gaz turbinasi / GTQ): Ishchi jism — havo va tabiiy gaz '
                         'yonish mahsulotlari.\n'
                         '\n'
                         'Kompressor havoni siqadi, yonish kamerasida tabiiy gaz yonib harorat '
                         '1100–1300 °C ga yetadi, so‘ngra gaz turbinasi aylanadi. Avtonom gaz '
                         'turbinasining FIK odatda 32–38 %, chunki chiqayotgan gazlar hali juda '
                         'issiq (500–600 °C) bo‘ladi.\n'
                         '\n'
                         '3. Bug‘-gaz qurilmasi (BGQ / CCGT — eng zamonaviy yechim): O‘zbekistonda '
                         'so‘nggi yillarda\n'
                         '\n'
                         'qurilgan yangi stansiyalarning (Toshkent IES, Navoiy IES, To‘raqo‘rg‘on, '
                         'Talimarjon, Sirdaryo BGQ) asosini aynan shu sikl tashkil etadi! Bunda '
                         'gaz turbinasidan chiqayotgan 550 °C li issiq gazlar havoga tashlanmaydi, '
                         'balki qozon-utilizatorga yuborilib, bug‘ ishlab chiqaradi va ikkinchi — '
                         'bug‘ turbinasini ham aylantiradi. Natijada umumiy elektr FIK 55–60 % '
                         'gacha ko‘tariladi!\n'
                         '\n'
                         'Sikl / Qurilma turi Ishchi jism Kirish harorati (t1) Real elektr FIK '
                         'Asosiy afzalligi Renkin sikli (IES) Suv va suv bug‘i 500–565 °C 35–42 % '
                         'Ko‘mir, mazut va gazda ishlay oladi, ishonchli Brayton sikli (GTQ) Havo '
                         '+ yonish gazi 1000–1300 °C 32–38 % Tez ishga tushadi (10–15 daqiqa), suv '
                         'kam sarflaydi Kombinatsiyalangan BGQ Gaz + Suv bug‘i 1200–1400 °C 55–60 '
                         '% Eng yuqori samaradorlik, tabiiy gazni 30–35 % tejaydi Kogeneratsiya '
                         '(IEM) Suv bug‘i + tarmoq suvi 500–540 °C Umumiy 75–85 % Elektr bilan '
                         'birga shahar isitish issiqligini ham beradi\n'
                         '\n'
                         '## 3.1-amaliy masala. Karno chegarasi va real bug‘ stansiyasini '
                         'solishtirish\n'
                         '\n'
                         '> **Sharti:** Bug‘ elektr stansiyasida qozondan chiqayotgan bug‘ '
                         'harorati t1 = 540 °C, kondensatordagi sovutish harorati esa t2 = 30 °C. '
                         '1) Ushbu haroratlar orasida nazariy maksimal (Karno) FIK ni toping; 2) '
                         'Agar stansiyaning real elektr FIK 38 % bo‘lsa va u 100 MW elektr quvvati '
                         'bersa, qozonda yoqilg‘idan sekundiga qancha issiqlik quvvati olinishi va '
                         'kondensatorda qancha issiqlik yo‘qotilishini hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlarni Kelvinga o‘tkazamiz: T1 = 540 + 273 = 813 K; T2 = 30 + '
                         '273 = 303 K.\n'
                         '>\n'
                         '> 2. Karno maksimal FIK:\n'
                         '>\n'
                         '> ηK = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7 %).\n'
                         '>\n'
                         '> 3. Real stansiyada yoqilg‘idan olinadigan issiqlik quvvati:\n'
                         '>\n'
                         '> Q1 = Ne / ηe = 100 MW / 0,38 = 263,2 MW.\n'
                         '>\n'
                         '> 4. Sovuq manbaga va boshqa yo‘qotishlarga ketadigan issiqlik quvvati:\n'
                         '>\n'
                         '> Qyo‘q = 263,2 − 100 = 163,2 MW.\n'
                         '\n'
                         '**Xulosa:** Karno chegarasi 62,7 % bo‘lsa-da, real bug‘ IES da yoqilg‘i '
                         'energiyasining qariyb 62 % i yo‘qoladi. Agar bu stansiya IEM '
                         '(kogeneratsiya) rejimida ishlasa, o‘sha 163 MW ning katta qismi shaharni '
                         'isitishga yo‘naltiriladi!\n'
                         '\n'
                         '## 3.2-amaliy masala. Eski IES o‘rniga zamonaviy BGQ qurilganda gaz '
                         'tejami\n'
                         '\n'
                         '> **Sharti:** O‘zbekistondagi 450 MW quvvatli eski bug‘ IES (η1 = 36 %) '
                         'o‘rniga xuddi shu quvvatli zamonaviy bug‘-gaz qurilmasi — BGQ (η2 = 58 '
                         '%) ishga tushirildi. Tabiiy gazning yonish issiqligi Qir = 34 MJ/m³. Har '
                         '1 soatda qancha tabiiy gaz tejalishini hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Eski IES ga kerakli issiqlik quvvati: Q1 = 450 / 0,36 = 1250 MJ/s → '
                         'soatlik gaz sarfi: (1250 /\n'
                         '>\n'
                         '> 34) · 3600 ≈ 132 353 m³/soat.\n'
                         '>\n'
                         '> 2. Yangi BGQ ga kerakli issiqlik quvvati: Q2 = 450 / 0,58 = 775,9 MJ/s '
                         '→ soatlik gaz sarfi: (775,9\n'
                         '>\n'
                         '> / 34) · 3600 ≈ 82 154 m³/soat.\n'
                         '>\n'
                         '> 3. Soatlik tabiiy gaz tejami: 132 353 − 82 154 = 50 199 m³/soat '
                         '(qariyb 38 % gaz tejami!).\n'
                         '>\n'
                         '> 3-dars bo‘yicha esda tuting Karno FIK (ηK = 1 − T2/T1) — har qanday '
                         'issiqlik dvigateli uchun tabiat belgilagan eng yuqori nazariy '
                         'chegaradir. Renkin sikli — bug‘ turbinalari, Brayton sikli — gaz '
                         'turbinalari asosidir; ularning birlashuvi (BGQ) FIK ni 55–60 % ga olib '
                         'chiqadi. Issiq haroratni (T1) oshirish va chiqindi issiqlikdan (BGQ yoki '
                         'IEM) foydalanish yoqilg‘ini tejashning eng samarali yo‘lidir. O‘zini '
                         'tekshirish savollari:\n'
                         '>\n'
                         '> 1. Sovuq manba harorati T2 yozda 20 °C dan 40 °C ga ko‘tarilsa, IES '
                         'ning FIK qanday o‘zgaradi?\n'
                         '>\n'
                         '> 2. Renkin siklining 4 ta asosiy qurilmasini ketma-ket sanab bering.\n'
                         '>\n'
                         '> 3. Nega BGQ (bug‘-gaz qurilmasi) oddiy bug‘ IES ga qaraganda ancha '
                         'tejamkor?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         '\\eta_t = \\frac{q_1 - q_2}{q_1} = 1 - \\frac{q_2}{q_1}, \\qquad \\eta_K '
                         '= 1 - \\frac{T_2}{T_1}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '11–14-sahifalar.*',
                   'ru': '**Issiqlik dvigatellari sikllari:** Karno, Renkin va Brayton Dars '
                         'maqsadi: Issiqlik qanday qilib uzluksiz aylanma siklda elektr '
                         'energiyasiga aylanishini, Karno maksimal FIK chegarasini hamda bug‘ '
                         '(Renkin), gaz (Brayton) va bug‘-gaz (BGQ) sikllarining ishlash mantiqini '
                         'tushunish.\n'
                         '\n'
                         '## 3.1. Aylanma jarayon (sikl) va termik FIK nima?\n'
                         '\n'
                         'Agar gazni bir marta kengaytirib ish olsak, porshen oxiriga borib '
                         'to‘xtab qoladi. Elektr stansiyasi kuniga 24 soat to‘xtovsiz ishlashi '
                         'uchun ishchi jism dastlabki holatiga qaytib keladigan yopiq jarayonlar '
                         'zanjiri — aylanma jarayon (termodinamik sikl) tashkil etilishi kerak. '
                         'Har qanday issiqlik dvigatelida ishchi jism issiq manbadan (masalan, '
                         'qozon o‘txonasidan) q1 issiqlik oladi, uning bir qismini foydali mexanik '
                         'ishga (lsikl = q1 − q2) aylantiradi, qolgan q2 issiqlikni esa sovuq '
                         'manbaga (kondensator yoki tashqi muhitga) chiqarib yuboradi. Siklning '
                         'samaradorligi termik foydali ish koeffitsiyenti (FIK, ηt) bilan '
                         'baholanadi.\n'
                         '\n'
                         '### 3.1-formula. Issiqlik siklining termik FIK va Karno sikli maksimal '
                         'FIK\n'
                         '\n'
                         '𝜂𝑡= 𝑞1 −𝑞2 𝑞1 = 1 −𝑞2 𝑞1 𝜂𝐾= 1 −𝑇2 𝑇1 bu yerda: q1 — issiq manbadan '
                         'olingan issiqlik; q2 — sovuq manbaga berilgan issiqlik; T1 — issiq manba '
                         'absolyut harorati (K); T2 — sovuq manba absolyut harorati (K).\n'
                         '\n'
                         '![3.1-rasm. Issiq va sovuq manba haroratlarining Karno maksimal FIK ga '
                         "ta'siri (3.1-formula asosida)](/lessons/thermal/dars03_rasm01.png)\n"
                         '\n'
                         '## 3.2. Karno sikli — tabiat qo‘ygan eng yuqori chegara\n'
                         '\n'
                         "![3.2-rasm. Kombinatsiyalangan Bug'-Gaz Qurilmasi (BGQ / CCGT, η = 55–60 "
                         '%) issiqlik sxemasi](/lessons/thermal/dars03_rasm02.png)\n'
                         '\n'
                         'Fransuz muhandisi Sadi Karno isbotlaganidek, berilgan T1 va T2 '
                         'haroratlar oralig‘ida ishlaydigan barcha dvigatellar ichida eng yuqori '
                         'FIK ga faqat ideal qaytar Karno sikli (2 ta izoterma va 2 ta adiabata) '
                         'erisha oladi. E’tibor bering: Karno FIK ishchi jismning turiga bog‘liq '
                         'emas, u faqat haroratlarga bog‘liq! Bundan butun issiqlik '
                         'energetikasining bosh strategiyasi kelib chiqadi: stansiyaning FIK ni '
                         'oshirish uchun issiq manba haroratini (T1) imkon qadar ko‘tarish, sovuq '
                         'manba haroratini (T2) esa imkon qadar pasaytirish kerak. Masalan, '
                         'zamonaviy gaz turbinalarida yonish harorati 1200–1400 °C gacha '
                         'ko‘tarilishi aynan Karno qonunidan kelib chiqadi.\n'
                         '\n'
                         '## 3.3. Bug‘-kuch stansiyalari (Renkin sikli) va gaz turbinalari\n'
                         '\n'
                         '(Brayton sikli) Amaliyotda Karno siklini to‘liq amalga oshirish texnik '
                         'jihatdan qiyin (nam bug‘ni siqish qiyin), shuning uchun IES va IEM larda '
                         'uchta asosiy real sikl qo‘llaniladi (Rabinovich VIII bob va Pankratov '
                         '3–4-boblar):\n'
                         '\n'
                         '1. Renkin sikli (Bug‘ turbinasi / IES asosi): 4 ta asosiy qurilmadan '
                         'iborat: (1) Ta’minlash nasosi suv\n'
                         '\n'
                         'bosimini ko‘taradi; (2) Bug‘ qozoni suvni qaynatib, yuqori bosimli o‘ta '
                         'qizdirilgan bug‘ga aylantiradi; (3) Bug‘ turbinasi bug‘ni kengaytirib '
                         'generatorni aylantiradi; (4) Kondensator ishlatilgan bug‘ni sovutib yana '
                         'suvga (kondensatga) aylantiradi. An’anaviy bug‘ IES larining elektr FIK '
                         'odatda 35–42 % atrofida bo‘ladi.\n'
                         '\n'
                         '2. Brayton sikli (Gaz turbinasi / GTQ): Ishchi jism — havo va tabiiy gaz '
                         'yonish mahsulotlari.\n'
                         '\n'
                         'Kompressor havoni siqadi, yonish kamerasida tabiiy gaz yonib harorat '
                         '1100–1300 °C ga yetadi, so‘ngra gaz turbinasi aylanadi. Avtonom gaz '
                         'turbinasining FIK odatda 32–38 %, chunki chiqayotgan gazlar hali juda '
                         'issiq (500–600 °C) bo‘ladi.\n'
                         '\n'
                         '3. Bug‘-gaz qurilmasi (BGQ / CCGT — eng zamonaviy yechim): O‘zbekistonda '
                         'so‘nggi yillarda\n'
                         '\n'
                         'qurilgan yangi stansiyalarning (Toshkent IES, Navoiy IES, To‘raqo‘rg‘on, '
                         'Talimarjon, Sirdaryo BGQ) asosini aynan shu sikl tashkil etadi! Bunda '
                         'gaz turbinasidan chiqayotgan 550 °C li issiq gazlar havoga tashlanmaydi, '
                         'balki qozon-utilizatorga yuborilib, bug‘ ishlab chiqaradi va ikkinchi — '
                         'bug‘ turbinasini ham aylantiradi. Natijada umumiy elektr FIK 55–60 % '
                         'gacha ko‘tariladi!\n'
                         '\n'
                         'Sikl / Qurilma turi Ishchi jism Kirish harorati (t1) Real elektr FIK '
                         'Asosiy afzalligi Renkin sikli (IES) Suv va suv bug‘i 500–565 °C 35–42 % '
                         'Ko‘mir, mazut va gazda ishlay oladi, ishonchli Brayton sikli (GTQ) Havo '
                         '+ yonish gazi 1000–1300 °C 32–38 % Tez ishga tushadi (10–15 daqiqa), suv '
                         'kam sarflaydi Kombinatsiyalangan BGQ Gaz + Suv bug‘i 1200–1400 °C 55–60 '
                         '% Eng yuqori samaradorlik, tabiiy gazni 30–35 % tejaydi Kogeneratsiya '
                         '(IEM) Suv bug‘i + tarmoq suvi 500–540 °C Umumiy 75–85 % Elektr bilan '
                         'birga shahar isitish issiqligini ham beradi\n'
                         '\n'
                         '## 3.1-amaliy masala. Karno chegarasi va real bug‘ stansiyasini '
                         'solishtirish\n'
                         '\n'
                         '> **Sharti:** Bug‘ elektr stansiyasida qozondan chiqayotgan bug‘ '
                         'harorati t1 = 540 °C, kondensatordagi sovutish harorati esa t2 = 30 °C. '
                         '1) Ushbu haroratlar orasida nazariy maksimal (Karno) FIK ni toping; 2) '
                         'Agar stansiyaning real elektr FIK 38 % bo‘lsa va u 100 MW elektr quvvati '
                         'bersa, qozonda yoqilg‘idan sekundiga qancha issiqlik quvvati olinishi va '
                         'kondensatorda qancha issiqlik yo‘qotilishini hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlarni Kelvinga o‘tkazamiz: T1 = 540 + 273 = 813 K; T2 = 30 + '
                         '273 = 303 K.\n'
                         '>\n'
                         '> 2. Karno maksimal FIK:\n'
                         '>\n'
                         '> ηK = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7 %).\n'
                         '>\n'
                         '> 3. Real stansiyada yoqilg‘idan olinadigan issiqlik quvvati:\n'
                         '>\n'
                         '> Q1 = Ne / ηe = 100 MW / 0,38 = 263,2 MW.\n'
                         '>\n'
                         '> 4. Sovuq manbaga va boshqa yo‘qotishlarga ketadigan issiqlik quvvati:\n'
                         '>\n'
                         '> Qyo‘q = 263,2 − 100 = 163,2 MW.\n'
                         '\n'
                         '**Xulosa:** Karno chegarasi 62,7 % bo‘lsa-da, real bug‘ IES da yoqilg‘i '
                         'energiyasining qariyb 62 % i yo‘qoladi. Agar bu stansiya IEM '
                         '(kogeneratsiya) rejimida ishlasa, o‘sha 163 MW ning katta qismi shaharni '
                         'isitishga yo‘naltiriladi!\n'
                         '\n'
                         '## 3.2-amaliy masala. Eski IES o‘rniga zamonaviy BGQ qurilganda gaz '
                         'tejami\n'
                         '\n'
                         '> **Sharti:** O‘zbekistondagi 450 MW quvvatli eski bug‘ IES (η1 = 36 %) '
                         'o‘rniga xuddi shu quvvatli zamonaviy bug‘-gaz qurilmasi — BGQ (η2 = 58 '
                         '%) ishga tushirildi. Tabiiy gazning yonish issiqligi Qir = 34 MJ/m³. Har '
                         '1 soatda qancha tabiiy gaz tejalishini hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Eski IES ga kerakli issiqlik quvvati: Q1 = 450 / 0,36 = 1250 MJ/s → '
                         'soatlik gaz sarfi: (1250 /\n'
                         '>\n'
                         '> 34) · 3600 ≈ 132 353 m³/soat.\n'
                         '>\n'
                         '> 2. Yangi BGQ ga kerakli issiqlik quvvati: Q2 = 450 / 0,58 = 775,9 MJ/s '
                         '→ soatlik gaz sarfi: (775,9\n'
                         '>\n'
                         '> / 34) · 3600 ≈ 82 154 m³/soat.\n'
                         '>\n'
                         '> 3. Soatlik tabiiy gaz tejami: 132 353 − 82 154 = 50 199 m³/soat '
                         '(qariyb 38 % gaz tejami!).\n'
                         '>\n'
                         '> 3-dars bo‘yicha esda tuting Karno FIK (ηK = 1 − T2/T1) — har qanday '
                         'issiqlik dvigateli uchun tabiat belgilagan eng yuqori nazariy '
                         'chegaradir. Renkin sikli — bug‘ turbinalari, Brayton sikli — gaz '
                         'turbinalari asosidir; ularning birlashuvi (BGQ) FIK ni 55–60 % ga olib '
                         'chiqadi. Issiq haroratni (T1) oshirish va chiqindi issiqlikdan (BGQ yoki '
                         'IEM) foydalanish yoqilg‘ini tejashning eng samarali yo‘lidir. O‘zini '
                         'tekshirish savollari:\n'
                         '>\n'
                         '> 1. Sovuq manba harorati T2 yozda 20 °C dan 40 °C ga ko‘tarilsa, IES '
                         'ning FIK qanday o‘zgaradi?\n'
                         '>\n'
                         '> 2. Renkin siklining 4 ta asosiy qurilmasini ketma-ket sanab bering.\n'
                         '>\n'
                         '> 3. Nega BGQ (bug‘-gaz qurilmasi) oddiy bug‘ IES ga qaraganda ancha '
                         'tejamkor?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         '\\eta_t = \\frac{q_1 - q_2}{q_1} = 1 - \\frac{q_2}{q_1}, \\qquad \\eta_K '
                         '= 1 - \\frac{T_2}{T_1}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '11–14-sahifalar.*',
                   'en': '**Issiqlik dvigatellari sikllari:** Karno, Renkin va Brayton Dars '
                         'maqsadi: Issiqlik qanday qilib uzluksiz aylanma siklda elektr '
                         'energiyasiga aylanishini, Karno maksimal FIK chegarasini hamda bug‘ '
                         '(Renkin), gaz (Brayton) va bug‘-gaz (BGQ) sikllarining ishlash mantiqini '
                         'tushunish.\n'
                         '\n'
                         '## 3.1. Aylanma jarayon (sikl) va termik FIK nima?\n'
                         '\n'
                         'Agar gazni bir marta kengaytirib ish olsak, porshen oxiriga borib '
                         'to‘xtab qoladi. Elektr stansiyasi kuniga 24 soat to‘xtovsiz ishlashi '
                         'uchun ishchi jism dastlabki holatiga qaytib keladigan yopiq jarayonlar '
                         'zanjiri — aylanma jarayon (termodinamik sikl) tashkil etilishi kerak. '
                         'Har qanday issiqlik dvigatelida ishchi jism issiq manbadan (masalan, '
                         'qozon o‘txonasidan) q1 issiqlik oladi, uning bir qismini foydali mexanik '
                         'ishga (lsikl = q1 − q2) aylantiradi, qolgan q2 issiqlikni esa sovuq '
                         'manbaga (kondensator yoki tashqi muhitga) chiqarib yuboradi. Siklning '
                         'samaradorligi termik foydali ish koeffitsiyenti (FIK, ηt) bilan '
                         'baholanadi.\n'
                         '\n'
                         '### 3.1-formula. Issiqlik siklining termik FIK va Karno sikli maksimal '
                         'FIK\n'
                         '\n'
                         '𝜂𝑡= 𝑞1 −𝑞2 𝑞1 = 1 −𝑞2 𝑞1 𝜂𝐾= 1 −𝑇2 𝑇1 bu yerda: q1 — issiq manbadan '
                         'olingan issiqlik; q2 — sovuq manbaga berilgan issiqlik; T1 — issiq manba '
                         'absolyut harorati (K); T2 — sovuq manba absolyut harorati (K).\n'
                         '\n'
                         '![3.1-rasm. Issiq va sovuq manba haroratlarining Karno maksimal FIK ga '
                         "ta'siri (3.1-formula asosida)](/lessons/thermal/dars03_rasm01.png)\n"
                         '\n'
                         '## 3.2. Karno sikli — tabiat qo‘ygan eng yuqori chegara\n'
                         '\n'
                         "![3.2-rasm. Kombinatsiyalangan Bug'-Gaz Qurilmasi (BGQ / CCGT, η = 55–60 "
                         '%) issiqlik sxemasi](/lessons/thermal/dars03_rasm02.png)\n'
                         '\n'
                         'Fransuz muhandisi Sadi Karno isbotlaganidek, berilgan T1 va T2 '
                         'haroratlar oralig‘ida ishlaydigan barcha dvigatellar ichida eng yuqori '
                         'FIK ga faqat ideal qaytar Karno sikli (2 ta izoterma va 2 ta adiabata) '
                         'erisha oladi. E’tibor bering: Karno FIK ishchi jismning turiga bog‘liq '
                         'emas, u faqat haroratlarga bog‘liq! Bundan butun issiqlik '
                         'energetikasining bosh strategiyasi kelib chiqadi: stansiyaning FIK ni '
                         'oshirish uchun issiq manba haroratini (T1) imkon qadar ko‘tarish, sovuq '
                         'manba haroratini (T2) esa imkon qadar pasaytirish kerak. Masalan, '
                         'zamonaviy gaz turbinalarida yonish harorati 1200–1400 °C gacha '
                         'ko‘tarilishi aynan Karno qonunidan kelib chiqadi.\n'
                         '\n'
                         '## 3.3. Bug‘-kuch stansiyalari (Renkin sikli) va gaz turbinalari\n'
                         '\n'
                         '(Brayton sikli) Amaliyotda Karno siklini to‘liq amalga oshirish texnik '
                         'jihatdan qiyin (nam bug‘ni siqish qiyin), shuning uchun IES va IEM larda '
                         'uchta asosiy real sikl qo‘llaniladi (Rabinovich VIII bob va Pankratov '
                         '3–4-boblar):\n'
                         '\n'
                         '1. Renkin sikli (Bug‘ turbinasi / IES asosi): 4 ta asosiy qurilmadan '
                         'iborat: (1) Ta’minlash nasosi suv\n'
                         '\n'
                         'bosimini ko‘taradi; (2) Bug‘ qozoni suvni qaynatib, yuqori bosimli o‘ta '
                         'qizdirilgan bug‘ga aylantiradi; (3) Bug‘ turbinasi bug‘ni kengaytirib '
                         'generatorni aylantiradi; (4) Kondensator ishlatilgan bug‘ni sovutib yana '
                         'suvga (kondensatga) aylantiradi. An’anaviy bug‘ IES larining elektr FIK '
                         'odatda 35–42 % atrofida bo‘ladi.\n'
                         '\n'
                         '2. Brayton sikli (Gaz turbinasi / GTQ): Ishchi jism — havo va tabiiy gaz '
                         'yonish mahsulotlari.\n'
                         '\n'
                         'Kompressor havoni siqadi, yonish kamerasida tabiiy gaz yonib harorat '
                         '1100–1300 °C ga yetadi, so‘ngra gaz turbinasi aylanadi. Avtonom gaz '
                         'turbinasining FIK odatda 32–38 %, chunki chiqayotgan gazlar hali juda '
                         'issiq (500–600 °C) bo‘ladi.\n'
                         '\n'
                         '3. Bug‘-gaz qurilmasi (BGQ / CCGT — eng zamonaviy yechim): O‘zbekistonda '
                         'so‘nggi yillarda\n'
                         '\n'
                         'qurilgan yangi stansiyalarning (Toshkent IES, Navoiy IES, To‘raqo‘rg‘on, '
                         'Talimarjon, Sirdaryo BGQ) asosini aynan shu sikl tashkil etadi! Bunda '
                         'gaz turbinasidan chiqayotgan 550 °C li issiq gazlar havoga tashlanmaydi, '
                         'balki qozon-utilizatorga yuborilib, bug‘ ishlab chiqaradi va ikkinchi — '
                         'bug‘ turbinasini ham aylantiradi. Natijada umumiy elektr FIK 55–60 % '
                         'gacha ko‘tariladi!\n'
                         '\n'
                         'Sikl / Qurilma turi Ishchi jism Kirish harorati (t1) Real elektr FIK '
                         'Asosiy afzalligi Renkin sikli (IES) Suv va suv bug‘i 500–565 °C 35–42 % '
                         'Ko‘mir, mazut va gazda ishlay oladi, ishonchli Brayton sikli (GTQ) Havo '
                         '+ yonish gazi 1000–1300 °C 32–38 % Tez ishga tushadi (10–15 daqiqa), suv '
                         'kam sarflaydi Kombinatsiyalangan BGQ Gaz + Suv bug‘i 1200–1400 °C 55–60 '
                         '% Eng yuqori samaradorlik, tabiiy gazni 30–35 % tejaydi Kogeneratsiya '
                         '(IEM) Suv bug‘i + tarmoq suvi 500–540 °C Umumiy 75–85 % Elektr bilan '
                         'birga shahar isitish issiqligini ham beradi\n'
                         '\n'
                         '## 3.1-amaliy masala. Karno chegarasi va real bug‘ stansiyasini '
                         'solishtirish\n'
                         '\n'
                         '> **Sharti:** Bug‘ elektr stansiyasida qozondan chiqayotgan bug‘ '
                         'harorati t1 = 540 °C, kondensatordagi sovutish harorati esa t2 = 30 °C. '
                         '1) Ushbu haroratlar orasida nazariy maksimal (Karno) FIK ni toping; 2) '
                         'Agar stansiyaning real elektr FIK 38 % bo‘lsa va u 100 MW elektr quvvati '
                         'bersa, qozonda yoqilg‘idan sekundiga qancha issiqlik quvvati olinishi va '
                         'kondensatorda qancha issiqlik yo‘qotilishini hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlarni Kelvinga o‘tkazamiz: T1 = 540 + 273 = 813 K; T2 = 30 + '
                         '273 = 303 K.\n'
                         '>\n'
                         '> 2. Karno maksimal FIK:\n'
                         '>\n'
                         '> ηK = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7 %).\n'
                         '>\n'
                         '> 3. Real stansiyada yoqilg‘idan olinadigan issiqlik quvvati:\n'
                         '>\n'
                         '> Q1 = Ne / ηe = 100 MW / 0,38 = 263,2 MW.\n'
                         '>\n'
                         '> 4. Sovuq manbaga va boshqa yo‘qotishlarga ketadigan issiqlik quvvati:\n'
                         '>\n'
                         '> Qyo‘q = 263,2 − 100 = 163,2 MW.\n'
                         '\n'
                         '**Xulosa:** Karno chegarasi 62,7 % bo‘lsa-da, real bug‘ IES da yoqilg‘i '
                         'energiyasining qariyb 62 % i yo‘qoladi. Agar bu stansiya IEM '
                         '(kogeneratsiya) rejimida ishlasa, o‘sha 163 MW ning katta qismi shaharni '
                         'isitishga yo‘naltiriladi!\n'
                         '\n'
                         '## 3.2-amaliy masala. Eski IES o‘rniga zamonaviy BGQ qurilganda gaz '
                         'tejami\n'
                         '\n'
                         '> **Sharti:** O‘zbekistondagi 450 MW quvvatli eski bug‘ IES (η1 = 36 %) '
                         'o‘rniga xuddi shu quvvatli zamonaviy bug‘-gaz qurilmasi — BGQ (η2 = 58 '
                         '%) ishga tushirildi. Tabiiy gazning yonish issiqligi Qir = 34 MJ/m³. Har '
                         '1 soatda qancha tabiiy gaz tejalishini hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Eski IES ga kerakli issiqlik quvvati: Q1 = 450 / 0,36 = 1250 MJ/s → '
                         'soatlik gaz sarfi: (1250 /\n'
                         '>\n'
                         '> 34) · 3600 ≈ 132 353 m³/soat.\n'
                         '>\n'
                         '> 2. Yangi BGQ ga kerakli issiqlik quvvati: Q2 = 450 / 0,58 = 775,9 MJ/s '
                         '→ soatlik gaz sarfi: (775,9\n'
                         '>\n'
                         '> / 34) · 3600 ≈ 82 154 m³/soat.\n'
                         '>\n'
                         '> 3. Soatlik tabiiy gaz tejami: 132 353 − 82 154 = 50 199 m³/soat '
                         '(qariyb 38 % gaz tejami!).\n'
                         '>\n'
                         '> 3-dars bo‘yicha esda tuting Karno FIK (ηK = 1 − T2/T1) — har qanday '
                         'issiqlik dvigateli uchun tabiat belgilagan eng yuqori nazariy '
                         'chegaradir. Renkin sikli — bug‘ turbinalari, Brayton sikli — gaz '
                         'turbinalari asosidir; ularning birlashuvi (BGQ) FIK ni 55–60 % ga olib '
                         'chiqadi. Issiq haroratni (T1) oshirish va chiqindi issiqlikdan (BGQ yoki '
                         'IEM) foydalanish yoqilg‘ini tejashning eng samarali yo‘lidir. O‘zini '
                         'tekshirish savollari:\n'
                         '>\n'
                         '> 1. Sovuq manba harorati T2 yozda 20 °C dan 40 °C ga ko‘tarilsa, IES '
                         'ning FIK qanday o‘zgaradi?\n'
                         '>\n'
                         '> 2. Renkin siklining 4 ta asosiy qurilmasini ketma-ket sanab bering.\n'
                         '>\n'
                         '> 3. Nega BGQ (bug‘-gaz qurilmasi) oddiy bug‘ IES ga qaraganda ancha '
                         'tejamkor?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         '\\eta_t = \\frac{q_1 - q_2}{q_1} = 1 - \\frac{q_2}{q_1}, \\qquad \\eta_K '
                         '= 1 - \\frac{T_2}{T_1}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '11–14-sahifalar.*'},
  'formulas': [{'symbol': 'η_t',
                'expression': 'η_t = (q_1 − q_2) / q_1 = 1 − q_2 / q_1',
                'unit': '%',
                'description_i18n': {'uz': 'Issiqlik siklining termik FIK',
                                     'ru': 'Issiqlik siklining termik FIK',
                                     'en': 'Issiqlik siklining termik FIK'}},
               {'symbol': 'η_K',
                'expression': 'η_K = 1 − T_2 / T_1',
                'unit': '%',
                'description_i18n': {'uz': 'Karno siklining maksimal nazariy FIK',
                                     'ru': 'Karno siklining maksimal nazariy FIK',
                                     'en': 'Karno siklining maksimal nazariy FIK'}}],
  'quiz_data': [{'id': 'th3_q1',
                 'question_i18n': {'uz': 'Issiq manba harorati 540 °C (813 K) va sovuq manba '
                                         'harorati 30 °C (303 K) bo‘lsa, Karno maksimal FIK '
                                         'taxminan nechaga teng?',
                                   'ru': 'Issiq manba harorati 540 °C (813 K) va sovuq manba '
                                         'harorati 30 °C (303 K) bo‘lsa, Karno maksimal FIK '
                                         'taxminan nechaga teng?',
                                   'en': 'Issiq manba harorati 540 °C (813 K) va sovuq manba '
                                         'harorati 30 °C (303 K) bo‘lsa, Karno maksimal FIK '
                                         'taxminan nechaga teng?'},
                 'options_i18n': {'uz': ['38,0%', '54,0%', '62,7%', '94,4%'],
                                  'ru': ['38,0%', '54,0%', '62,7%', '94,4%'],
                                  'en': ['38,0%', '54,0%', '62,7%', '94,4%']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'η_K = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7%).',
                                      'ru': 'η_K = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7%).',
                                      'en': 'η_K = 1 − (303 / 813) = 1 − 0,373 = 0,627 (62,7%).'}},
                {'id': 'th3_q2',
                 'question_i18n': {'uz': 'Renkin siklining 4 ta asosiy qurilmasi qaysi javobda '
                                         'to‘g‘ri ko‘rsatilgan?',
                                   'ru': 'Renkin siklining 4 ta asosiy qurilmasi qaysi javobda '
                                         'to‘g‘ri ko‘rsatilgan?',
                                   'en': 'Renkin siklining 4 ta asosiy qurilmasi qaysi javobda '
                                         'to‘g‘ri ko‘rsatilgan?'},
                 'options_i18n': {'uz': ['Kompressor, yonish kamerasi, gaz turbinasi, mo‘ri',
                                         'Ta’minlash nasosi, bug‘ qozoni, bug‘ turbinasi, '
                                         'kondensator',
                                         'Nasos, radiator, deaerator, gradirnya',
                                         'Qozon, ekonomayzer, filtr, hisoblagich'],
                                  'ru': ['Kompressor, yonish kamerasi, gaz turbinasi, mo‘ri',
                                         'Ta’minlash nasosi, bug‘ qozoni, bug‘ turbinasi, '
                                         'kondensator',
                                         'Nasos, radiator, deaerator, gradirnya',
                                         'Qozon, ekonomayzer, filtr, hisoblagich'],
                                  'en': ['Kompressor, yonish kamerasi, gaz turbinasi, mo‘ri',
                                         'Ta’minlash nasosi, bug‘ qozoni, bug‘ turbinasi, '
                                         'kondensator',
                                         'Nasos, radiator, deaerator, gradirnya',
                                         'Qozon, ekonomayzer, filtr, hisoblagich']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Renkin sikli ta’minlash nasosi, bug‘ qozoni, bug‘ '
                                            'turbinasi va kondensatordan iborat.',
                                      'ru': 'Renkin sikli ta’minlash nasosi, bug‘ qozoni, bug‘ '
                                            'turbinasi va kondensatordan iborat.',
                                      'en': 'Renkin sikli ta’minlash nasosi, bug‘ qozoni, bug‘ '
                                            'turbinasi va kondensatordan iborat.'}},
                {'id': 'th3_q3',
                 'question_i18n': {'uz': 'Zamonaviy bug‘-gaz qurilmalarining (BGQ / CCGT) real '
                                         'elektr FIK odatda qancha bo‘ladi?',
                                   'ru': 'Zamonaviy bug‘-gaz qurilmalarining (BGQ / CCGT) real '
                                         'elektr FIK odatda qancha bo‘ladi?',
                                   'en': 'Zamonaviy bug‘-gaz qurilmalarining (BGQ / CCGT) real '
                                         'elektr FIK odatda qancha bo‘ladi?'},
                 'options_i18n': {'uz': ['25–30%', '35–42%', '55–60%', '90–95%'],
                                  'ru': ['25–30%', '35–42%', '55–60%', '90–95%'],
                                  'en': ['25–30%', '35–42%', '55–60%', '90–95%']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Gaz turbinasining chiqindi issiqligini '
                                            'qozon-utilizator orqali bug‘ turbinasida ishlatish '
                                            'elektr FIK ni 55–60% ga chiqaradi.',
                                      'ru': 'Gaz turbinasining chiqindi issiqligini '
                                            'qozon-utilizator orqali bug‘ turbinasida ishlatish '
                                            'elektr FIK ni 55–60% ga chiqaradi.',
                                      'en': 'Gaz turbinasining chiqindi issiqligini '
                                            'qozon-utilizator orqali bug‘ turbinasida ishlatish '
                                            'elektr FIK ni 55–60% ga chiqaradi.'}},
                {'id': 'th3_q4',
                 'question_i18n': {'uz': 'Yozda kondensatordagi sovuq manba harorati T2 20 °C dan '
                                         '40 °C ga ko‘tarilsa, IES ning FIK qanday o‘zgaradi?',
                                   'ru': 'Yozda kondensatordagi sovuq manba harorati T2 20 °C dan '
                                         '40 °C ga ko‘tarilsa, IES ning FIK qanday o‘zgaradi?',
                                   'en': 'Yozda kondensatordagi sovuq manba harorati T2 20 °C dan '
                                         '40 °C ga ko‘tarilsa, IES ning FIK qanday o‘zgaradi?'},
                 'options_i18n': {'uz': ['Ortadi',
                                         'Kamayadi',
                                         'O‘zgarmaydi',
                                         'Ikki barobar oshadi'],
                                  'ru': ['Ortadi',
                                         'Kamayadi',
                                         'O‘zgarmaydi',
                                         'Ikki barobar oshadi'],
                                  'en': ['Ortadi',
                                         'Kamayadi',
                                         'O‘zgarmaydi',
                                         'Ikki barobar oshadi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'η_K = 1 − T2/T1 formulasiga ko‘ra T2 oshishi bilan '
                                            'FIK kamayadi.',
                                      'ru': 'η_K = 1 − T2/T1 formulasiga ko‘ra T2 oshishi bilan '
                                            'FIK kamayadi.',
                                      'en': 'η_K = 1 − T2/T1 formulasiga ko‘ra T2 oshishi bilan '
                                            'FIK kamayadi.'}},
                {'id': 'th3_q5',
                 'question_i18n': {'uz': 'Kogeneratsiya (IEM) rejimida yoqilg‘i energiyasidan '
                                         'umumiy foydalanish darajasi nechaga yetadi?',
                                   'ru': 'Kogeneratsiya (IEM) rejimida yoqilg‘i energiyasidan '
                                         'umumiy foydalanish darajasi nechaga yetadi?',
                                   'en': 'Kogeneratsiya (IEM) rejimida yoqilg‘i energiyasidan '
                                         'umumiy foydalanish darajasi nechaga yetadi?'},
                 'options_i18n': {'uz': ['35–42%', '50–55%', '75–85%', '100%'],
                                  'ru': ['35–42%', '50–55%', '75–85%', '100%'],
                                  'en': ['35–42%', '50–55%', '75–85%', '100%']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'IEM elektr bilan birga kondensator/turbinadan olingan '
                                            'issiqlikni shahar isitishiga yo‘naltirib 75–85% '
                                            'samaradorlik beradi.',
                                      'ru': 'IEM elektr bilan birga kondensator/turbinadan olingan '
                                            'issiqlikni shahar isitishiga yo‘naltirib 75–85% '
                                            'samaradorlik beradi.',
                                      'en': 'IEM elektr bilan birga kondensator/turbinadan olingan '
                                            'issiqlikni shahar isitishiga yo‘naltirib 75–85% '
                                            'samaradorlik beradi.'}}]},
 {'order_index': 4,
  'title_i18n': {'uz': '4-dars. Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi',
                 'ru': 'Урок 4. Вода и водяной пар — главное рабочее тело теплоэнергетики',
                 'en': 'Lesson 4. Water & Steam — Primary Working Fluid'},
  'content_i18n': {'uz': 'Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi Dars '
                         'maqsadi: Suvning bosim ostida qaynash qonuniyatini, to‘yingan, nam va '
                         'o‘ta qizdirilgan bug‘ turlarini, bug‘lanish issiqligi va quruqlik '
                         'darajasini hamda qozonxonalarda suv tayyorlash va deaeratsiya nima uchun '
                         'shart ekanligini tushunish.\n'
                         '\n'
                         '## 4.1. Nega aynan suv va suv bug‘i tanlanadi?\n'
                         '\n'
                         'Issiqlik elektr stansiyalari va qozonxonalarning 90 foizdan ortig‘ida '
                         'bosh ishchi jism sifatida suv va suv bug‘i ishlatiladi. Buning to‘rtta '
                         'oddiy sababi bor: suv arzon va hamma yerda mavjud, u zaharli hamda '
                         'yong‘inga xavfli emas, uning issiqlik sig‘imi (4,19 kJ/(kg·K)) va '
                         'bug‘lanish issiqligi (atmosfera bosimida 2257 kJ/kg) juda katta, '
                         'shuningdek bug‘ga aylanganda hajmi keskin kengayib katta mexanik ish '
                         'bajara oladi.\n'
                         '\n'
                         "![4.1-rasm. Suv va suv bug'ining izobarik qizish va fazaviy o'tish T–h "
                         'diagrammasi (S. L. Rivkin)](/lessons/thermal/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. O‘zgarmas bosimda suvning bug‘ga aylanish bosqichlari\n'
                         '\n'
                         'Tasavvur qiling, porshenli silindrda 0 °C haroratli 1 kg suv bor va unga '
                         'o‘zgarmas bosimda (masalan, p = 0,1 MPa) issiqlik beryapmiz. Bu jarayon '
                         'to‘rtta aniq bosqichdan o‘tadi (S. L. Rivkin jadvallari va Alimov '
                         'uslubiy qo‘llanmasi asosida):\n'
                         '\n'
                         '1. Qaynashgacha qizish (to‘yinmagan suv): Suv 0 °C dan qaynash harorati '
                         'ts gacha qiziydi.\n'
                         '\n'
                         '![4.2-rasm. Qozonxona suv tayyorlash (KST) va atmosfera deaeratori '
                         'sxemasi (X. A. Alimov)](/lessons/thermal/dars04_rasm02.png)\n'
                         '\n'
                         'Atmosfera bosimida (0,1 MPa) ts = 99,6 °C (101,3 kPa da 100 °C). Bosim '
                         'qancha yuqori bo‘lsa, qaynash harorati shuncha ko‘tariladi: masalan, 1 '
                         'MPa (10 bar) bosimda suv 179,9 °C da, 10 MPa da esa 311,0 °C da '
                         'qaynaydi!\n'
                         '\n'
                         '2. Qaynash va nam to‘yingan bug‘ (0 < x < 1): Qaynash boshlangach, butun '
                         'suv bug‘ga aylanib\n'
                         '\n'
                         'bo‘lmaguncha harorat o‘zgarmaydi (t = ts = const). Berilayotgan issiqlik '
                         'suv molekulalari orasidagi bog‘lanishni uzishga — yashirin bug‘lanish '
                         'issiqligiga (r) sarflanadi. Bug‘ va suv tomchilari aralashmasidagi quruq '
                         'bug‘ ulushi quruqlik darajasi (x) deyiladi (x = 0 — qaynoq suv, x = 1 — '
                         'quruq to‘yingan bug‘).\n'
                         '\n'
                         '3. Quruq to‘yingan bug‘ (x = 1): Oxirgi suv tomchisi ham bug‘langanda '
                         'hosil bo‘ladigan bug‘. Uning\n'
                         '\n'
                         'entalpiyasi h″ = h′ + r ga teng.\n'
                         '\n'
                         '4. O‘ta qizdirilgan bug‘ (t > ts): Agar quruq bug‘ni qozonning bug‘ o‘ta '
                         'qizdirgichida yana\n'
                         '\n'
                         'qizdirsak, uning harorati qaynash haroratidan oshib ketadi (masalan, 540 '
                         '°C gacha). Bug‘ turbinalarida aynan o‘ta qizdirilgan bug‘ ishlatiladi, '
                         'chunki u turbinaning parraklarini suv tomchilari bilan yemirmaydi va '
                         'yuqori FIK beradi.\n'
                         '\n'
                         'Keltirilgan issiqlik (h t (°C)\n'
                         '\n'
                         '1. Suv qizishi\n'
                         '\n'
                         '(t < t_s)\n'
                         '\n'
                         '2. Qaynash — Nam bug‘\n'
                         '\n'
                         't = t_s = const, issiqlik r sarflanadi x = 0 → x = 1\n'
                         '\n'
                         '3. O‘ta qizdirilgan\n'
                         '\n'
                         'bug‘ (t > t_s) h′ h″ = h′ + r\n'
                         '\n'
                         '### 4.1-formula. Nam to‘yingan bug‘ entalpiyasi va o‘ta qizdirilgan bug‘ '
                         'issiqligi\n'
                         '\n'
                         'ℎ𝑥= ℎ′ + 𝑥· 𝑟 𝑟= ℎ″ −ℎ′ bu yerda: h′ — qaynash haroratidagi suv '
                         'entalpiyasi (kJ/kg); h″ — quruq to‘yingan bug‘ entalpiyasi (kJ/kg); r — '
                         'bug‘lanish issiqligi (kJ/kg); x — quruqlik darajasi (0 dan 1 gacha).\n'
                         '\n'
                         '## 4.3. Suv va to‘yingan bug‘ning amaliy jadvali (S. L. Rivkin\n'
                         '\n'
                         'asosida) Suv bug‘i ideal gaz qonuniga bo‘ysunmaydi, shuning uchun '
                         'muhandislar uning parametrlarini maxsus suv va suv bug‘i jadvallari (S. '
                         'L. Rivkin ma’lumotnomasi) hamda h–s diagramma yordamida aniqlaydilar. '
                         'Quyida amaliy hisoblar uchun eng ko‘p ishlatiladigan bosimlardagi '
                         'tayanch qiymatlar berilgan: Bosim p (MPa) Qaynash ts (°C) Suv '
                         'entalpiyasi h′ (kJ/kg) Bug‘lanish r (kJ/kg) Quruq bug‘ h″ (kJ/kg) 0,10 '
                         '(1 bar) 99,6 417,5 2257,9 2675,4 0,40 (4 bar) 143,6 604,7 2133,4 2738,1 '
                         '1,00 (10 bar) 179,9 762,6 2014,8 2777,4 2,00 (20 bar) 212,4 908,6 1889,8 '
                         '2798,4 4,00 (40 bar) 250,3 1087,4 1713,5 2800,9 10,0 (100 bar) 311,0 '
                         '1407,9 1317,6 2725,5 E’tibor bering: Bosim ortishi bilan qaynash '
                         'harorati (ts) ko‘tariladi, lekin bug‘lanish issiqligi (r) kamayib '
                         'boradi. Kritik nuqtada (pkr = 22,06 MPa, tkr = 374,0 °C) suv va bug‘ '
                         'orasidagi chegara butunlay yo‘qoladi (r = 0).\n'
                         '\n'
                         '## 4.4. Qozonxonalarda suv tayyorlash va deaeratsiya nima\n'
                         '\n'
                         'uchun kerak? X. A. Alimov va N. M. Kurbanova (ToshDTU, 2022) '
                         'qo‘llanmasida alohida ta’kidlanganidek, oddiy vodoprovod yoki ariq '
                         'suvini to‘g‘ridan-to‘g‘ri bug‘ qozoniga yuborish qat’iyan man etiladi. '
                         'Buning ikkita xavfli sababi bor: Qattiqlik tuzlari (quyqa — nakip): '
                         'Suvdagi kalsiy va magniy tuzlari qozon quvurlari devoriga cho‘kib qalin '
                         'qatlam hosil qiladi. Quyqa issiqlikni yomon o‘tkazadi (po‘latdan 40–100 '
                         'barobar yomon), natijada quvur qizib yorilishi va yoqilg‘i sarfi 5–15 % '
                         'ortib ketishi mumkin. Shuning uchun suv kimyoviy suv tozalash (KST) '
                         'sexidan o‘tkaziladi (Alimov me’yoriga ko‘ra kirish harorati 25–30 °C). '
                         'Erigan gazlar (kislorod O2 va CO2) — korroziya: Suvda erigan kislorod '
                         'qizigan po‘lat quvurlarni tezda zanglatib teshadi. Uni chiqarib tashlash '
                         'uchun atmosfera deaeratori (bosim ~0,12 MPa, harorat 104 °C) '
                         'ishlatiladi: suv qaynash darajasigacha qizdirilganda erigan gazlar '
                         'suvdan ajralib chiqib ketadi.\n'
                         '\n'
                         '## 4.1-amaliy masala. Qozonda bug‘ hosil qilish uchun zarur issiqlik\n'
                         '\n'
                         '> **Sharti:** Sanoat qozonxonasiga deaeratordan tsuv = 100 °C haroratli '
                         'suv (hsuv ≈ 419 kJ/kg) kiradi. Qozon p = 1,0 MPa bosimda quruqlik '
                         'darajasi x = 0,95 bo‘lgan nam bug‘ ishlab chiqarmoqda. Bug‘ unumdorligi '
                         'D = 3,6 t/soat (= 1,0 kg/s). Qozonning foydali issiqlik quvvatini (MW) '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. 4.3-jadvaldan p = 1,0 MPa uchun: h′ = 762,6 kJ/kg, r = 2014,8 '
                         'kJ/kg.\n'
                         '>\n'
                         '> 2. Nam bug‘ entalpiyasi (4.1-formula):\n'
                         '>\n'
                         '> hx = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 kJ/kg.\n'
                         '>\n'
                         '> 3. 1 kg suvni shu bug‘ga aylantirish uchun zarur issiqlik:\n'
                         '>\n'
                         '> q = hx − hsuv = 2676,7 − 419,0 = 2257,7 kJ/kg.\n'
                         '>\n'
                         '> 4. Qozonning foydali issiqlik quvvati:\n'
                         '>\n'
                         '> Qf = D · q = 1,0 kg/s · 2257,7 kJ/kg = 2257,7 kW ≈ 2,26 MW.\n'
                         '\n'
                         '## 4.2-amaliy masala. Deaeratsiya uchun zarur bug‘ miqdorini baholash '
                         '(Alimov\n'
                         '\n'
                         '> asosida) Sharti: Atmosfera deaeratoriga (td = 104 °C, hd = 436 kJ/kg) '
                         'kimyoviy tozalangan sovuq suv (tsuv = 25 °C, hsuv = 105 kJ/kg) Gsuv = 5 '
                         'kg/s sarf bilan kirmoqda. Uni qizdirish uchun quruq to‘yingan bug‘ (h″ = '
                         '2700 kJ/kg) beriladi. Qancha bug‘ sarfi (Dd, kg/s) kerak? Yechish:\n'
                         '>\n'
                         '> 1. Deaeratorning issiqlik balansi: Dd · (h″ − hd) = Gsuv · (hd − '
                         'hsuv).\n'
                         '>\n'
                         '> 2. Bug‘ beradigan issiqlik: 2700 − 436 = 2264 kJ/kg; suvga kerakli '
                         'issiqlik: 436 − 105 = 331\n'
                         '>\n'
                         '> kJ/kg.\n'
                         '>\n'
                         '> 3. Bug‘ sarfi: Dd = 5 · 331 / 2264 = 1655 / 2264 ≈ 0,73 kg/s (2,63 '
                         't/soat).\n'
                         '>\n'
                         '> 4-dars bo‘yicha esda tuting Bosim qancha yuqori bo‘lsa, suvning '
                         'qaynash harorati (ts) shuncha yuqori, bug‘lanish issiqligi (r) esa '
                         'shuncha kichik bo‘ladi. Quruqlik darajasi (x) nam bug‘dagi quruq bug‘ '
                         'ulushini ko‘rsatadi; turbinalar uchun o‘ta qizdirilgan bug‘ (t > ts) '
                         'talab qilinadi. Qozon umrini saqlash uchun ikkita himoya shart: quyqaga '
                         'qarshi kimyoviy suv tozalash va kislorod korroziyasiga qarshi deaerator '
                         '(104 °C). O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Nega 10 bar (1 MPa) bosimda suv 100 °C da emas, balki 179,9 °C da '
                         'qaynaydi?\n'
                         '>\n'
                         '> 2. Atmosfera deaeratori qozonxonada qanday vazifani bajaradi?\n'
                         '>\n'
                         '> 3. Nam bug‘ entalpiyasi hx quruq to‘yingan bug‘ entalpiyasi h″ dan '
                         'katta bo‘lishi mumkinmi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         "h_x = h' + x \\cdot r, \\qquad r = h'' - h'\n"
                         '$$\n'
                         '\n'
                         '$$\n'
                         "D_d \\cdot (h'' - h_d) = G_{\\text{suv}} \\cdot (h_d - h_{\\text{suv}})\n"
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '15–18-sahifalar.*',
                   'ru': 'Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi Dars '
                         'maqsadi: Suvning bosim ostida qaynash qonuniyatini, to‘yingan, nam va '
                         'o‘ta qizdirilgan bug‘ turlarini, bug‘lanish issiqligi va quruqlik '
                         'darajasini hamda qozonxonalarda suv tayyorlash va deaeratsiya nima uchun '
                         'shart ekanligini tushunish.\n'
                         '\n'
                         '## 4.1. Nega aynan suv va suv bug‘i tanlanadi?\n'
                         '\n'
                         'Issiqlik elektr stansiyalari va qozonxonalarning 90 foizdan ortig‘ida '
                         'bosh ishchi jism sifatida suv va suv bug‘i ishlatiladi. Buning to‘rtta '
                         'oddiy sababi bor: suv arzon va hamma yerda mavjud, u zaharli hamda '
                         'yong‘inga xavfli emas, uning issiqlik sig‘imi (4,19 kJ/(kg·K)) va '
                         'bug‘lanish issiqligi (atmosfera bosimida 2257 kJ/kg) juda katta, '
                         'shuningdek bug‘ga aylanganda hajmi keskin kengayib katta mexanik ish '
                         'bajara oladi.\n'
                         '\n'
                         "![4.1-rasm. Suv va suv bug'ining izobarik qizish va fazaviy o'tish T–h "
                         'diagrammasi (S. L. Rivkin)](/lessons/thermal/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. O‘zgarmas bosimda suvning bug‘ga aylanish bosqichlari\n'
                         '\n'
                         'Tasavvur qiling, porshenli silindrda 0 °C haroratli 1 kg suv bor va unga '
                         'o‘zgarmas bosimda (masalan, p = 0,1 MPa) issiqlik beryapmiz. Bu jarayon '
                         'to‘rtta aniq bosqichdan o‘tadi (S. L. Rivkin jadvallari va Alimov '
                         'uslubiy qo‘llanmasi asosida):\n'
                         '\n'
                         '1. Qaynashgacha qizish (to‘yinmagan suv): Suv 0 °C dan qaynash harorati '
                         'ts gacha qiziydi.\n'
                         '\n'
                         '![4.2-rasm. Qozonxona suv tayyorlash (KST) va atmosfera deaeratori '
                         'sxemasi (X. A. Alimov)](/lessons/thermal/dars04_rasm02.png)\n'
                         '\n'
                         'Atmosfera bosimida (0,1 MPa) ts = 99,6 °C (101,3 kPa da 100 °C). Bosim '
                         'qancha yuqori bo‘lsa, qaynash harorati shuncha ko‘tariladi: masalan, 1 '
                         'MPa (10 bar) bosimda suv 179,9 °C da, 10 MPa da esa 311,0 °C da '
                         'qaynaydi!\n'
                         '\n'
                         '2. Qaynash va nam to‘yingan bug‘ (0 < x < 1): Qaynash boshlangach, butun '
                         'suv bug‘ga aylanib\n'
                         '\n'
                         'bo‘lmaguncha harorat o‘zgarmaydi (t = ts = const). Berilayotgan issiqlik '
                         'suv molekulalari orasidagi bog‘lanishni uzishga — yashirin bug‘lanish '
                         'issiqligiga (r) sarflanadi. Bug‘ va suv tomchilari aralashmasidagi quruq '
                         'bug‘ ulushi quruqlik darajasi (x) deyiladi (x = 0 — qaynoq suv, x = 1 — '
                         'quruq to‘yingan bug‘).\n'
                         '\n'
                         '3. Quruq to‘yingan bug‘ (x = 1): Oxirgi suv tomchisi ham bug‘langanda '
                         'hosil bo‘ladigan bug‘. Uning\n'
                         '\n'
                         'entalpiyasi h″ = h′ + r ga teng.\n'
                         '\n'
                         '4. O‘ta qizdirilgan bug‘ (t > ts): Agar quruq bug‘ni qozonning bug‘ o‘ta '
                         'qizdirgichida yana\n'
                         '\n'
                         'qizdirsak, uning harorati qaynash haroratidan oshib ketadi (masalan, 540 '
                         '°C gacha). Bug‘ turbinalarida aynan o‘ta qizdirilgan bug‘ ishlatiladi, '
                         'chunki u turbinaning parraklarini suv tomchilari bilan yemirmaydi va '
                         'yuqori FIK beradi.\n'
                         '\n'
                         'Keltirilgan issiqlik (h t (°C)\n'
                         '\n'
                         '1. Suv qizishi\n'
                         '\n'
                         '(t < t_s)\n'
                         '\n'
                         '2. Qaynash — Nam bug‘\n'
                         '\n'
                         't = t_s = const, issiqlik r sarflanadi x = 0 → x = 1\n'
                         '\n'
                         '3. O‘ta qizdirilgan\n'
                         '\n'
                         'bug‘ (t > t_s) h′ h″ = h′ + r\n'
                         '\n'
                         '### 4.1-formula. Nam to‘yingan bug‘ entalpiyasi va o‘ta qizdirilgan bug‘ '
                         'issiqligi\n'
                         '\n'
                         'ℎ𝑥= ℎ′ + 𝑥· 𝑟 𝑟= ℎ″ −ℎ′ bu yerda: h′ — qaynash haroratidagi suv '
                         'entalpiyasi (kJ/kg); h″ — quruq to‘yingan bug‘ entalpiyasi (kJ/kg); r — '
                         'bug‘lanish issiqligi (kJ/kg); x — quruqlik darajasi (0 dan 1 gacha).\n'
                         '\n'
                         '## 4.3. Suv va to‘yingan bug‘ning amaliy jadvali (S. L. Rivkin\n'
                         '\n'
                         'asosida) Suv bug‘i ideal gaz qonuniga bo‘ysunmaydi, shuning uchun '
                         'muhandislar uning parametrlarini maxsus suv va suv bug‘i jadvallari (S. '
                         'L. Rivkin ma’lumotnomasi) hamda h–s diagramma yordamida aniqlaydilar. '
                         'Quyida amaliy hisoblar uchun eng ko‘p ishlatiladigan bosimlardagi '
                         'tayanch qiymatlar berilgan: Bosim p (MPa) Qaynash ts (°C) Suv '
                         'entalpiyasi h′ (kJ/kg) Bug‘lanish r (kJ/kg) Quruq bug‘ h″ (kJ/kg) 0,10 '
                         '(1 bar) 99,6 417,5 2257,9 2675,4 0,40 (4 bar) 143,6 604,7 2133,4 2738,1 '
                         '1,00 (10 bar) 179,9 762,6 2014,8 2777,4 2,00 (20 bar) 212,4 908,6 1889,8 '
                         '2798,4 4,00 (40 bar) 250,3 1087,4 1713,5 2800,9 10,0 (100 bar) 311,0 '
                         '1407,9 1317,6 2725,5 E’tibor bering: Bosim ortishi bilan qaynash '
                         'harorati (ts) ko‘tariladi, lekin bug‘lanish issiqligi (r) kamayib '
                         'boradi. Kritik nuqtada (pkr = 22,06 MPa, tkr = 374,0 °C) suv va bug‘ '
                         'orasidagi chegara butunlay yo‘qoladi (r = 0).\n'
                         '\n'
                         '## 4.4. Qozonxonalarda suv tayyorlash va deaeratsiya nima\n'
                         '\n'
                         'uchun kerak? X. A. Alimov va N. M. Kurbanova (ToshDTU, 2022) '
                         'qo‘llanmasida alohida ta’kidlanganidek, oddiy vodoprovod yoki ariq '
                         'suvini to‘g‘ridan-to‘g‘ri bug‘ qozoniga yuborish qat’iyan man etiladi. '
                         'Buning ikkita xavfli sababi bor: Qattiqlik tuzlari (quyqa — nakip): '
                         'Suvdagi kalsiy va magniy tuzlari qozon quvurlari devoriga cho‘kib qalin '
                         'qatlam hosil qiladi. Quyqa issiqlikni yomon o‘tkazadi (po‘latdan 40–100 '
                         'barobar yomon), natijada quvur qizib yorilishi va yoqilg‘i sarfi 5–15 % '
                         'ortib ketishi mumkin. Shuning uchun suv kimyoviy suv tozalash (KST) '
                         'sexidan o‘tkaziladi (Alimov me’yoriga ko‘ra kirish harorati 25–30 °C). '
                         'Erigan gazlar (kislorod O2 va CO2) — korroziya: Suvda erigan kislorod '
                         'qizigan po‘lat quvurlarni tezda zanglatib teshadi. Uni chiqarib tashlash '
                         'uchun atmosfera deaeratori (bosim ~0,12 MPa, harorat 104 °C) '
                         'ishlatiladi: suv qaynash darajasigacha qizdirilganda erigan gazlar '
                         'suvdan ajralib chiqib ketadi.\n'
                         '\n'
                         '## 4.1-amaliy masala. Qozonda bug‘ hosil qilish uchun zarur issiqlik\n'
                         '\n'
                         '> **Sharti:** Sanoat qozonxonasiga deaeratordan tsuv = 100 °C haroratli '
                         'suv (hsuv ≈ 419 kJ/kg) kiradi. Qozon p = 1,0 MPa bosimda quruqlik '
                         'darajasi x = 0,95 bo‘lgan nam bug‘ ishlab chiqarmoqda. Bug‘ unumdorligi '
                         'D = 3,6 t/soat (= 1,0 kg/s). Qozonning foydali issiqlik quvvatini (MW) '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. 4.3-jadvaldan p = 1,0 MPa uchun: h′ = 762,6 kJ/kg, r = 2014,8 '
                         'kJ/kg.\n'
                         '>\n'
                         '> 2. Nam bug‘ entalpiyasi (4.1-formula):\n'
                         '>\n'
                         '> hx = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 kJ/kg.\n'
                         '>\n'
                         '> 3. 1 kg suvni shu bug‘ga aylantirish uchun zarur issiqlik:\n'
                         '>\n'
                         '> q = hx − hsuv = 2676,7 − 419,0 = 2257,7 kJ/kg.\n'
                         '>\n'
                         '> 4. Qozonning foydali issiqlik quvvati:\n'
                         '>\n'
                         '> Qf = D · q = 1,0 kg/s · 2257,7 kJ/kg = 2257,7 kW ≈ 2,26 MW.\n'
                         '\n'
                         '## 4.2-amaliy masala. Deaeratsiya uchun zarur bug‘ miqdorini baholash '
                         '(Alimov\n'
                         '\n'
                         '> asosida) Sharti: Atmosfera deaeratoriga (td = 104 °C, hd = 436 kJ/kg) '
                         'kimyoviy tozalangan sovuq suv (tsuv = 25 °C, hsuv = 105 kJ/kg) Gsuv = 5 '
                         'kg/s sarf bilan kirmoqda. Uni qizdirish uchun quruq to‘yingan bug‘ (h″ = '
                         '2700 kJ/kg) beriladi. Qancha bug‘ sarfi (Dd, kg/s) kerak? Yechish:\n'
                         '>\n'
                         '> 1. Deaeratorning issiqlik balansi: Dd · (h″ − hd) = Gsuv · (hd − '
                         'hsuv).\n'
                         '>\n'
                         '> 2. Bug‘ beradigan issiqlik: 2700 − 436 = 2264 kJ/kg; suvga kerakli '
                         'issiqlik: 436 − 105 = 331\n'
                         '>\n'
                         '> kJ/kg.\n'
                         '>\n'
                         '> 3. Bug‘ sarfi: Dd = 5 · 331 / 2264 = 1655 / 2264 ≈ 0,73 kg/s (2,63 '
                         't/soat).\n'
                         '>\n'
                         '> 4-dars bo‘yicha esda tuting Bosim qancha yuqori bo‘lsa, suvning '
                         'qaynash harorati (ts) shuncha yuqori, bug‘lanish issiqligi (r) esa '
                         'shuncha kichik bo‘ladi. Quruqlik darajasi (x) nam bug‘dagi quruq bug‘ '
                         'ulushini ko‘rsatadi; turbinalar uchun o‘ta qizdirilgan bug‘ (t > ts) '
                         'talab qilinadi. Qozon umrini saqlash uchun ikkita himoya shart: quyqaga '
                         'qarshi kimyoviy suv tozalash va kislorod korroziyasiga qarshi deaerator '
                         '(104 °C). O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Nega 10 bar (1 MPa) bosimda suv 100 °C da emas, balki 179,9 °C da '
                         'qaynaydi?\n'
                         '>\n'
                         '> 2. Atmosfera deaeratori qozonxonada qanday vazifani bajaradi?\n'
                         '>\n'
                         '> 3. Nam bug‘ entalpiyasi hx quruq to‘yingan bug‘ entalpiyasi h″ dan '
                         'katta bo‘lishi mumkinmi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         "h_x = h' + x \\cdot r, \\qquad r = h'' - h'\n"
                         '$$\n'
                         '\n'
                         '$$\n'
                         "D_d \\cdot (h'' - h_d) = G_{\\text{suv}} \\cdot (h_d - h_{\\text{suv}})\n"
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '15–18-sahifalar.*',
                   'en': 'Suv va suv bug‘i — issiqlik energetikasining bosh ishchi jismi Dars '
                         'maqsadi: Suvning bosim ostida qaynash qonuniyatini, to‘yingan, nam va '
                         'o‘ta qizdirilgan bug‘ turlarini, bug‘lanish issiqligi va quruqlik '
                         'darajasini hamda qozonxonalarda suv tayyorlash va deaeratsiya nima uchun '
                         'shart ekanligini tushunish.\n'
                         '\n'
                         '## 4.1. Nega aynan suv va suv bug‘i tanlanadi?\n'
                         '\n'
                         'Issiqlik elektr stansiyalari va qozonxonalarning 90 foizdan ortig‘ida '
                         'bosh ishchi jism sifatida suv va suv bug‘i ishlatiladi. Buning to‘rtta '
                         'oddiy sababi bor: suv arzon va hamma yerda mavjud, u zaharli hamda '
                         'yong‘inga xavfli emas, uning issiqlik sig‘imi (4,19 kJ/(kg·K)) va '
                         'bug‘lanish issiqligi (atmosfera bosimida 2257 kJ/kg) juda katta, '
                         'shuningdek bug‘ga aylanganda hajmi keskin kengayib katta mexanik ish '
                         'bajara oladi.\n'
                         '\n'
                         "![4.1-rasm. Suv va suv bug'ining izobarik qizish va fazaviy o'tish T–h "
                         'diagrammasi (S. L. Rivkin)](/lessons/thermal/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. O‘zgarmas bosimda suvning bug‘ga aylanish bosqichlari\n'
                         '\n'
                         'Tasavvur qiling, porshenli silindrda 0 °C haroratli 1 kg suv bor va unga '
                         'o‘zgarmas bosimda (masalan, p = 0,1 MPa) issiqlik beryapmiz. Bu jarayon '
                         'to‘rtta aniq bosqichdan o‘tadi (S. L. Rivkin jadvallari va Alimov '
                         'uslubiy qo‘llanmasi asosida):\n'
                         '\n'
                         '1. Qaynashgacha qizish (to‘yinmagan suv): Suv 0 °C dan qaynash harorati '
                         'ts gacha qiziydi.\n'
                         '\n'
                         '![4.2-rasm. Qozonxona suv tayyorlash (KST) va atmosfera deaeratori '
                         'sxemasi (X. A. Alimov)](/lessons/thermal/dars04_rasm02.png)\n'
                         '\n'
                         'Atmosfera bosimida (0,1 MPa) ts = 99,6 °C (101,3 kPa da 100 °C). Bosim '
                         'qancha yuqori bo‘lsa, qaynash harorati shuncha ko‘tariladi: masalan, 1 '
                         'MPa (10 bar) bosimda suv 179,9 °C da, 10 MPa da esa 311,0 °C da '
                         'qaynaydi!\n'
                         '\n'
                         '2. Qaynash va nam to‘yingan bug‘ (0 < x < 1): Qaynash boshlangach, butun '
                         'suv bug‘ga aylanib\n'
                         '\n'
                         'bo‘lmaguncha harorat o‘zgarmaydi (t = ts = const). Berilayotgan issiqlik '
                         'suv molekulalari orasidagi bog‘lanishni uzishga — yashirin bug‘lanish '
                         'issiqligiga (r) sarflanadi. Bug‘ va suv tomchilari aralashmasidagi quruq '
                         'bug‘ ulushi quruqlik darajasi (x) deyiladi (x = 0 — qaynoq suv, x = 1 — '
                         'quruq to‘yingan bug‘).\n'
                         '\n'
                         '3. Quruq to‘yingan bug‘ (x = 1): Oxirgi suv tomchisi ham bug‘langanda '
                         'hosil bo‘ladigan bug‘. Uning\n'
                         '\n'
                         'entalpiyasi h″ = h′ + r ga teng.\n'
                         '\n'
                         '4. O‘ta qizdirilgan bug‘ (t > ts): Agar quruq bug‘ni qozonning bug‘ o‘ta '
                         'qizdirgichida yana\n'
                         '\n'
                         'qizdirsak, uning harorati qaynash haroratidan oshib ketadi (masalan, 540 '
                         '°C gacha). Bug‘ turbinalarida aynan o‘ta qizdirilgan bug‘ ishlatiladi, '
                         'chunki u turbinaning parraklarini suv tomchilari bilan yemirmaydi va '
                         'yuqori FIK beradi.\n'
                         '\n'
                         'Keltirilgan issiqlik (h t (°C)\n'
                         '\n'
                         '1. Suv qizishi\n'
                         '\n'
                         '(t < t_s)\n'
                         '\n'
                         '2. Qaynash — Nam bug‘\n'
                         '\n'
                         't = t_s = const, issiqlik r sarflanadi x = 0 → x = 1\n'
                         '\n'
                         '3. O‘ta qizdirilgan\n'
                         '\n'
                         'bug‘ (t > t_s) h′ h″ = h′ + r\n'
                         '\n'
                         '### 4.1-formula. Nam to‘yingan bug‘ entalpiyasi va o‘ta qizdirilgan bug‘ '
                         'issiqligi\n'
                         '\n'
                         'ℎ𝑥= ℎ′ + 𝑥· 𝑟 𝑟= ℎ″ −ℎ′ bu yerda: h′ — qaynash haroratidagi suv '
                         'entalpiyasi (kJ/kg); h″ — quruq to‘yingan bug‘ entalpiyasi (kJ/kg); r — '
                         'bug‘lanish issiqligi (kJ/kg); x — quruqlik darajasi (0 dan 1 gacha).\n'
                         '\n'
                         '## 4.3. Suv va to‘yingan bug‘ning amaliy jadvali (S. L. Rivkin\n'
                         '\n'
                         'asosida) Suv bug‘i ideal gaz qonuniga bo‘ysunmaydi, shuning uchun '
                         'muhandislar uning parametrlarini maxsus suv va suv bug‘i jadvallari (S. '
                         'L. Rivkin ma’lumotnomasi) hamda h–s diagramma yordamida aniqlaydilar. '
                         'Quyida amaliy hisoblar uchun eng ko‘p ishlatiladigan bosimlardagi '
                         'tayanch qiymatlar berilgan: Bosim p (MPa) Qaynash ts (°C) Suv '
                         'entalpiyasi h′ (kJ/kg) Bug‘lanish r (kJ/kg) Quruq bug‘ h″ (kJ/kg) 0,10 '
                         '(1 bar) 99,6 417,5 2257,9 2675,4 0,40 (4 bar) 143,6 604,7 2133,4 2738,1 '
                         '1,00 (10 bar) 179,9 762,6 2014,8 2777,4 2,00 (20 bar) 212,4 908,6 1889,8 '
                         '2798,4 4,00 (40 bar) 250,3 1087,4 1713,5 2800,9 10,0 (100 bar) 311,0 '
                         '1407,9 1317,6 2725,5 E’tibor bering: Bosim ortishi bilan qaynash '
                         'harorati (ts) ko‘tariladi, lekin bug‘lanish issiqligi (r) kamayib '
                         'boradi. Kritik nuqtada (pkr = 22,06 MPa, tkr = 374,0 °C) suv va bug‘ '
                         'orasidagi chegara butunlay yo‘qoladi (r = 0).\n'
                         '\n'
                         '## 4.4. Qozonxonalarda suv tayyorlash va deaeratsiya nima\n'
                         '\n'
                         'uchun kerak? X. A. Alimov va N. M. Kurbanova (ToshDTU, 2022) '
                         'qo‘llanmasida alohida ta’kidlanganidek, oddiy vodoprovod yoki ariq '
                         'suvini to‘g‘ridan-to‘g‘ri bug‘ qozoniga yuborish qat’iyan man etiladi. '
                         'Buning ikkita xavfli sababi bor: Qattiqlik tuzlari (quyqa — nakip): '
                         'Suvdagi kalsiy va magniy tuzlari qozon quvurlari devoriga cho‘kib qalin '
                         'qatlam hosil qiladi. Quyqa issiqlikni yomon o‘tkazadi (po‘latdan 40–100 '
                         'barobar yomon), natijada quvur qizib yorilishi va yoqilg‘i sarfi 5–15 % '
                         'ortib ketishi mumkin. Shuning uchun suv kimyoviy suv tozalash (KST) '
                         'sexidan o‘tkaziladi (Alimov me’yoriga ko‘ra kirish harorati 25–30 °C). '
                         'Erigan gazlar (kislorod O2 va CO2) — korroziya: Suvda erigan kislorod '
                         'qizigan po‘lat quvurlarni tezda zanglatib teshadi. Uni chiqarib tashlash '
                         'uchun atmosfera deaeratori (bosim ~0,12 MPa, harorat 104 °C) '
                         'ishlatiladi: suv qaynash darajasigacha qizdirilganda erigan gazlar '
                         'suvdan ajralib chiqib ketadi.\n'
                         '\n'
                         '## 4.1-amaliy masala. Qozonda bug‘ hosil qilish uchun zarur issiqlik\n'
                         '\n'
                         '> **Sharti:** Sanoat qozonxonasiga deaeratordan tsuv = 100 °C haroratli '
                         'suv (hsuv ≈ 419 kJ/kg) kiradi. Qozon p = 1,0 MPa bosimda quruqlik '
                         'darajasi x = 0,95 bo‘lgan nam bug‘ ishlab chiqarmoqda. Bug‘ unumdorligi '
                         'D = 3,6 t/soat (= 1,0 kg/s). Qozonning foydali issiqlik quvvatini (MW) '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. 4.3-jadvaldan p = 1,0 MPa uchun: h′ = 762,6 kJ/kg, r = 2014,8 '
                         'kJ/kg.\n'
                         '>\n'
                         '> 2. Nam bug‘ entalpiyasi (4.1-formula):\n'
                         '>\n'
                         '> hx = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 kJ/kg.\n'
                         '>\n'
                         '> 3. 1 kg suvni shu bug‘ga aylantirish uchun zarur issiqlik:\n'
                         '>\n'
                         '> q = hx − hsuv = 2676,7 − 419,0 = 2257,7 kJ/kg.\n'
                         '>\n'
                         '> 4. Qozonning foydali issiqlik quvvati:\n'
                         '>\n'
                         '> Qf = D · q = 1,0 kg/s · 2257,7 kJ/kg = 2257,7 kW ≈ 2,26 MW.\n'
                         '\n'
                         '## 4.2-amaliy masala. Deaeratsiya uchun zarur bug‘ miqdorini baholash '
                         '(Alimov\n'
                         '\n'
                         '> asosida) Sharti: Atmosfera deaeratoriga (td = 104 °C, hd = 436 kJ/kg) '
                         'kimyoviy tozalangan sovuq suv (tsuv = 25 °C, hsuv = 105 kJ/kg) Gsuv = 5 '
                         'kg/s sarf bilan kirmoqda. Uni qizdirish uchun quruq to‘yingan bug‘ (h″ = '
                         '2700 kJ/kg) beriladi. Qancha bug‘ sarfi (Dd, kg/s) kerak? Yechish:\n'
                         '>\n'
                         '> 1. Deaeratorning issiqlik balansi: Dd · (h″ − hd) = Gsuv · (hd − '
                         'hsuv).\n'
                         '>\n'
                         '> 2. Bug‘ beradigan issiqlik: 2700 − 436 = 2264 kJ/kg; suvga kerakli '
                         'issiqlik: 436 − 105 = 331\n'
                         '>\n'
                         '> kJ/kg.\n'
                         '>\n'
                         '> 3. Bug‘ sarfi: Dd = 5 · 331 / 2264 = 1655 / 2264 ≈ 0,73 kg/s (2,63 '
                         't/soat).\n'
                         '>\n'
                         '> 4-dars bo‘yicha esda tuting Bosim qancha yuqori bo‘lsa, suvning '
                         'qaynash harorati (ts) shuncha yuqori, bug‘lanish issiqligi (r) esa '
                         'shuncha kichik bo‘ladi. Quruqlik darajasi (x) nam bug‘dagi quruq bug‘ '
                         'ulushini ko‘rsatadi; turbinalar uchun o‘ta qizdirilgan bug‘ (t > ts) '
                         'talab qilinadi. Qozon umrini saqlash uchun ikkita himoya shart: quyqaga '
                         'qarshi kimyoviy suv tozalash va kislorod korroziyasiga qarshi deaerator '
                         '(104 °C). O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Nega 10 bar (1 MPa) bosimda suv 100 °C da emas, balki 179,9 °C da '
                         'qaynaydi?\n'
                         '>\n'
                         '> 2. Atmosfera deaeratori qozonxonada qanday vazifani bajaradi?\n'
                         '>\n'
                         '> 3. Nam bug‘ entalpiyasi hx quruq to‘yingan bug‘ entalpiyasi h″ dan '
                         'katta bo‘lishi mumkinmi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         "h_x = h' + x \\cdot r, \\qquad r = h'' - h'\n"
                         '$$\n'
                         '\n'
                         '$$\n'
                         "D_d \\cdot (h'' - h_d) = G_{\\text{suv}} \\cdot (h_d - h_{\\text{suv}})\n"
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '15–18-sahifalar.*'},
  'formulas': [{'symbol': 'h_x',
                'expression': "h_x = h' + x · r ; r = h'' − h'",
                'unit': 'kJ/kg',
                'description_i18n': {'uz': 'Nam to‘yingan bug‘ entalpiyasi va bug‘lanish issiqligi',
                                     'ru': 'Nam to‘yingan bug‘ entalpiyasi va bug‘lanish issiqligi',
                                     'en': 'Nam to‘yingan bug‘ entalpiyasi va bug‘lanish '
                                           'issiqligi'}},
               {'symbol': 'D_d',
                'expression': "D_d · (h'' − h_d) = G_suv · (h_d − h_suv)",
                'unit': 'kg/s',
                'description_i18n': {'uz': 'Atmosfera deaeratorining issiqlik balansi',
                                     'ru': 'Atmosfera deaeratorining issiqlik balansi',
                                     'en': 'Atmosfera deaeratorining issiqlik balansi'}}],
  'quiz_data': [{'id': 'th4_q1',
                 'question_i18n': {'uz': '1,0 MPa (10 bar) bosimda suv necha gradusda qaynaydi?',
                                   'ru': '1,0 MPa (10 bar) bosimda suv necha gradusda qaynaydi?',
                                   'en': '1,0 MPa (10 bar) bosimda suv necha gradusda qaynaydi?'},
                 'options_i18n': {'uz': ['99,6 °C', '143,6 °C', '179,9 °C', '311,0 °C'],
                                  'ru': ['99,6 °C', '143,6 °C', '179,9 °C', '311,0 °C'],
                                  'en': ['99,6 °C', '143,6 °C', '179,9 °C', '311,0 °C']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'S. L. Rivkin jadvaliga ko‘ra 1,0 MPa (10 bar) bosimda '
                                            'suv 179,9 °C da qaynaydi.',
                                      'ru': 'S. L. Rivkin jadvaliga ko‘ra 1,0 MPa (10 bar) bosimda '
                                            'suv 179,9 °C da qaynaydi.',
                                      'en': 'S. L. Rivkin jadvaliga ko‘ra 1,0 MPa (10 bar) bosimda '
                                            'suv 179,9 °C da qaynaydi.'}},
                {'id': 'th4_q2',
                 'question_i18n': {'uz': 'Suvning bosimi ortib borishi bilan uning qaynash '
                                         'harorati (t_s) va bug‘lanish issiqligi (r) qanday '
                                         'o‘zgaradi?',
                                   'ru': 'Suvning bosimi ortib borishi bilan uning qaynash '
                                         'harorati (t_s) va bug‘lanish issiqligi (r) qanday '
                                         'o‘zgaradi?',
                                   'en': 'Suvning bosimi ortib borishi bilan uning qaynash '
                                         'harorati (t_s) va bug‘lanish issiqligi (r) qanday '
                                         'o‘zgaradi?'},
                 'options_i18n': {'uz': ['Ikkalasi ham ortadi',
                                         't_s ortadi, r kamayadi',
                                         't_s kamayadi, r ortadi',
                                         'Ikkalasi ham o‘zgarmaydi'],
                                  'ru': ['Ikkalasi ham ortadi',
                                         't_s ortadi, r kamayadi',
                                         't_s kamayadi, r ortadi',
                                         'Ikkalasi ham o‘zgarmaydi'],
                                  'en': ['Ikkalasi ham ortadi',
                                         't_s ortadi, r kamayadi',
                                         't_s kamayadi, r ortadi',
                                         'Ikkalasi ham o‘zgarmaydi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Bosim ortishi bilan t_s ko‘tariladi, r esa kamayib '
                                            'kritik nuqtada (22,06 MPa; 374 °C) nolga tenglashadi.',
                                      'ru': 'Bosim ortishi bilan t_s ko‘tariladi, r esa kamayib '
                                            'kritik nuqtada (22,06 MPa; 374 °C) nolga tenglashadi.',
                                      'en': 'Bosim ortishi bilan t_s ko‘tariladi, r esa kamayib '
                                            'kritik nuqtada (22,06 MPa; 374 °C) nolga '
                                            'tenglashadi.'}},
                {'id': 'th4_q3',
                 'question_i18n': {'uz': 'Atmosfera deaeratori qozonxonada qanday asosiy vazifani '
                                         'bajaradi?',
                                   'ru': 'Atmosfera deaeratori qozonxonada qanday asosiy vazifani '
                                         'bajaradi?',
                                   'en': 'Atmosfera deaeratori qozonxonada qanday asosiy vazifani '
                                         'bajaradi?'},
                 'options_i18n': {'uz': ['Suv bosimini 10 MPa gacha ko‘taradi',
                                         'Suvda erigan kislorod (O2) va CO2 gazlarini chiqarib '
                                         'korroziyaning oldini oladi',
                                         'Tutun gazlarini sovutadi',
                                         'Bug‘ni 540 °C gacha o‘ta qizdiradi'],
                                  'ru': ['Suv bosimini 10 MPa gacha ko‘taradi',
                                         'Suvda erigan kislorod (O2) va CO2 gazlarini chiqarib '
                                         'korroziyaning oldini oladi',
                                         'Tutun gazlarini sovutadi',
                                         'Bug‘ni 540 °C gacha o‘ta qizdiradi'],
                                  'en': ['Suv bosimini 10 MPa gacha ko‘taradi',
                                         'Suvda erigan kislorod (O2) va CO2 gazlarini chiqarib '
                                         'korroziyaning oldini oladi',
                                         'Tutun gazlarini sovutadi',
                                         'Bug‘ni 540 °C gacha o‘ta qizdiradi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Atmosfera deaeratori (~0,12 MPa, 104 °C) suvdan '
                                            'erigan O2 va CO2 gazlarini ajratib, quvurlarni '
                                            'korroziyadan saqlaydi.',
                                      'ru': 'Atmosfera deaeratori (~0,12 MPa, 104 °C) suvdan '
                                            'erigan O2 va CO2 gazlarini ajratib, quvurlarni '
                                            'korroziyadan saqlaydi.',
                                      'en': 'Atmosfera deaeratori (~0,12 MPa, 104 °C) suvdan '
                                            'erigan O2 va CO2 gazlarini ajratib, quvurlarni '
                                            'korroziyadan saqlaydi.'}},
                {'id': 'th4_q4',
                 'question_i18n': {'uz': "p = 1,0 MPa da h' = 762,6 kJ/kg va r = 2014,8 kJ/kg. "
                                         'Quruqlik darajasi x = 0,95 bo‘lgan nam bug‘ entalpiyasi '
                                         'h_x nechaga teng?',
                                   'ru': "p = 1,0 MPa da h' = 762,6 kJ/kg va r = 2014,8 kJ/kg. "
                                         'Quruqlik darajasi x = 0,95 bo‘lgan nam bug‘ entalpiyasi '
                                         'h_x nechaga teng?',
                                   'en': "p = 1,0 MPa da h' = 762,6 kJ/kg va r = 2014,8 kJ/kg. "
                                         'Quruqlik darajasi x = 0,95 bo‘lgan nam bug‘ entalpiyasi '
                                         'h_x nechaga teng?'},
                 'options_i18n': {'uz': ['2014,8 kJ/kg',
                                         '2676,7 kJ/kg',
                                         '2777,4 kJ/kg',
                                         '2910,0 kJ/kg'],
                                  'ru': ['2014,8 kJ/kg',
                                         '2676,7 kJ/kg',
                                         '2777,4 kJ/kg',
                                         '2910,0 kJ/kg'],
                                  'en': ['2014,8 kJ/kg',
                                         '2676,7 kJ/kg',
                                         '2777,4 kJ/kg',
                                         '2910,0 kJ/kg']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'h_x = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 '
                                            'kJ/kg.',
                                      'ru': 'h_x = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 '
                                            'kJ/kg.',
                                      'en': 'h_x = 762,6 + 0,95 · 2014,8 = 762,6 + 1914,1 = 2676,7 '
                                            'kJ/kg.'}},
                {'id': 'th4_q5',
                 'question_i18n': {'uz': 'Nega bug‘ turbinalarida nam bug‘ emas, balki o‘ta '
                                         'qizdirilgan bug‘ (t > t_s) ishlatiladi?',
                                   'ru': 'Nega bug‘ turbinalarida nam bug‘ emas, balki o‘ta '
                                         'qizdirilgan bug‘ (t > t_s) ishlatiladi?',
                                   'en': 'Nega bug‘ turbinalarida nam bug‘ emas, balki o‘ta '
                                         'qizdirilgan bug‘ (t > t_s) ishlatiladi?'},
                 'options_i18n': {'uz': ['Arzonroq bo‘lgani uchun',
                                         'Turbina parraklarini suv tomchilari bilan yemirmasligi '
                                         'va yuqori FIK berishi uchun',
                                         'Bosimi past bo‘lgani uchun',
                                         'Qozonda oson hosil bo‘lgani uchun'],
                                  'ru': ['Arzonroq bo‘lgani uchun',
                                         'Turbina parraklarini suv tomchilari bilan yemirmasligi '
                                         'va yuqori FIK berishi uchun',
                                         'Bosimi past bo‘lgani uchun',
                                         'Qozonda oson hosil bo‘lgani uchun'],
                                  'en': ['Arzonroq bo‘lgani uchun',
                                         'Turbina parraklarini suv tomchilari bilan yemirmasligi '
                                         'va yuqori FIK berishi uchun',
                                         'Bosimi past bo‘lgani uchun',
                                         'Qozonda oson hosil bo‘lgani uchun']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'O‘ta qizdirilgan bug‘da suv tomchilari yo‘q, shu bois '
                                            'parraklar eroziyaga uchramaydi va sikl FIK yuqori '
                                            'bo‘ladi.',
                                      'ru': 'O‘ta qizdirilgan bug‘da suv tomchilari yo‘q, shu bois '
                                            'parraklar eroziyaga uchramaydi va sikl FIK yuqori '
                                            'bo‘ladi.',
                                      'en': 'O‘ta qizdirilgan bug‘da suv tomchilari yo‘q, shu bois '
                                            'parraklar eroziyaga uchramaydi va sikl FIK yuqori '
                                            'bo‘ladi.'}}]},
 {'order_index': 5,
  'title_i18n': {'uz': '5-dars. Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar',
                 'ru': 'Урок 5. Теплопроводность (закон Фурье) и многослойные стенки',
                 'en': "Lesson 5. Thermal Conduction (Fourier's Law) & Multilayer Walls"},
  'content_i18n': {'uz': 'Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar Dars '
                         'maqsadi: Issiqlik uzatishning uchta usulini farqlash, Furye qonuni va '
                         'issiqlik o‘tkazuvchanlik koeffitsiyenti (λ) mohiyatini anglash hamda '
                         'bino devori va quvur izolyatsiyasining termik qarshiligini hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 5.1. Issiqlik uzatishning uchta asosiy usuli\n'
                         '\n'
                         'M. A. Mixeyev va I. M. Mixeyeva (1977) klassik darsligining birinchi '
                         'bobida ta’kidlanganidek, ikki jism yoki muhit o‘rtasida haroratlar farqi '
                         'mavjud bo‘lgan har qanday joyda issiqlik issiqdan sovuqqa tomon oqadi. '
                         'Tabiatda va texnikada issiqlik uzatishning uchta elementar usuli mavjud: '
                         'Issiqlik o‘tkazuvchanlik (konduksiya): Issiqlikning qattiq jism ichida '
                         '(yoki harakatsiz gaz/suyuqlikda) zarrachalarning bevosita to‘qnashuvi '
                         'orqali uzatilishi. Misol: issiq choyga solingan metall qoshiqning '
                         'dastasi qizishi yoki qishda xonadagi issiqlikning g‘isht devor orqali '
                         'ko‘chaga chiqib ketishi. Konveksiya: Issiqlikning harakatlanayotgan '
                         'suyuqlik yoki gaz oqimi bilan birga ko‘chirilishi. Misol: isitish '
                         'radiatoridan ko‘tarilayotgan iliq havo oqimi yoki quvurda oqayotgan '
                         'issiq suv. Issiqlik nurlanishi (radiatsiya): Issiqlikning elektromagnit '
                         'to‘lqinlar orqali hatto bo‘shliqda (vakuumda) ham uzatilishi. Misol: '
                         'Quyoshning Yerni isitishi yoki qozon o‘txonasidagi olovning quvurlarga '
                         'nurlanishi. Vaqt birligida (1 sekundda) biror yuza orqali o‘tadigan '
                         'issiqlik miqdori issiqlik oqimi (Q, W) deyiladi. 1 m² yuzadan o‘tadigan '
                         'issiqlik oqimi esa issiqlik oqimi zichligi (q = Q / F, W/m²) deb '
                         'ataladi.\n'
                         '\n'
                         "![5.1-rasm. 380 mm g'isht devor + 100 mm mineral paxta izolyatsiyasi "
                         "bo'ylab harorat pasayishi "
                         '(Malyavina)](/lessons/thermal/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. Furye qonuni va issiqlik o‘tkazuvchanlik koeffitsiyenti (λ)\n'
                         '\n'
                         'Qalinligi δ (m) bo‘lgan bir jinsli tekis devorning bir tomonida harorat '
                         't1, ikkinchi tomonida t2 (t1 > t2) bo‘lsa, devordan o‘tadigan issiqlik '
                         'oqimi Furye qonuni bilan aniqlanadi. Materialning issiqlikni qanchalik '
                         'yaxshi yoki yomon o‘tkazishini issiqlik o‘tkazuvchanlik koeffitsiyenti '
                         '(λ, W/(m·K)) ko‘rsatadi.\n'
                         '\n'
                         '### 5.1-formula. Bir qatlamli va ko‘p qatlamli tekis devor uchun Furye '
                         'qonuni\n'
                         '\n'
                         '𝑞= 𝜆 𝛿(𝑡1 −𝑡2) = 𝑡1 −𝑡2 𝑅 𝑅um = 𝛿1 𝜆1 + 𝛿2 𝜆2 + … + 𝛿𝑛 𝜆𝑛 bu yerda: q — '
                         'issiqlik oqimi zichligi (W/m²); λ — materialning issiqlik '
                         'o‘tkazuvchanligi (W/(m·K)); δ — qatlam qalinligi (m); R = δ/λ — '
                         'qatlamning termik qarshiligi (m²·K/W). E’tibor bering: λ qancha katta '
                         'bo‘lsa (masalan, mis va po‘lat), material issiqlikni shuncha tez '
                         'o‘tkazadi — bunday materiallar qozon quvurlari va issiqlik '
                         'almashtirgichlar uchun kerak. Aksincha, λ\n'
                         '\n'
                         'qancha kichik bo‘lsa (masalan, mineral paxta, penopolistirol), material '
                         'issiqlikni shuncha yaxshi ushlab qoladi — ular bino va quvurlarni '
                         'izolyatsiyalash uchun ishlatiladi. Material nomi λ, W/(m·K) Issiqlik '
                         'energetikasida qo‘llanilishi Mis (Cu) 380–400 Yuqori samarali issiqlik '
                         'almashtirgichlar, quyosh kollektorlari Uglerodli po‘lat 45–50 Qozon '
                         'quvurlari, issiqlik tarmoqlari, radiatorlar Temir-beton 1,69–2,04 Bino '
                         'konstruksiyalari (issiqlikni tez yo‘qotadi — izolyatsiya shart!) Pishgan '
                         'g‘isht terimi 0,56–0,70 Tashqi devorlar (O‘zbekistonda keng tarqalgan) '
                         'Suv (20 °C) / Havo (harakatsiz) 0,60 / 0,026 Harakatsiz havo eng yaxshi '
                         'tabiiy izolyatordir Mineral paxta / Bazalt tola 0,038–0,048 Quvurlar, '
                         'qozonlar va binolar issiqlik izolyatsiyasi Penopolistirol (EPS / XPS) '
                         '0,032–0,040 Binolarning tashqi devor va poydevor issiqlik himoyasi\n'
                         '\n'
                         '## 5.3. Ko‘p qatlamli devorda harorat taqsimoti\n'
                         '\n'
                         'Zamonaviy binolar va qozon devorlari bir necha qatlamdan iborat bo‘ladi. '
                         'Elektr zanjirida ketma-ket ulangan qarshiliklar qo‘shilganidek, ko‘p '
                         'qatlamli devorda ham har bir qatlamning termik qarshiligi (Ri = δi / λi) '
                         'oddiygina qo‘shiladi. Qaysi qatlamning termik qarshiligi katta bo‘lsa, '
                         'asosiy harorat pasayishi aynan shu qatlamda yuz beradi.\n'
                         '\n'
                         '(Malyavina va Mixeyev metodikasi bo‘yicha).\n'
                         '\n'
                         '## 5.4. Silindrik quvur va izolyatsiya qalinligi\n'
                         '\n'
                         'Issiqlik tarmoqlari va qozon quvurlari tekis emas, balki silindrik '
                         'shaklga ega. Ye. A. Krasnoshchekov (1-bob) va A7 qo‘llanmasiga ko‘ra, '
                         'uzunligi 1 metr bo‘lgan silindrik quvurdan yo‘qoladigan chiziqli '
                         'issiqlik oqimi (ql, W/m) quvurning ichki va tashqi diametrlari '
                         'nisbatining natural logarifmiga bog‘liq:\n'
                         '\n'
                         '### 5.2-formula. Silindrik quvur (yoki izolyatsiya qatlami) orqali '
                         'chiziqli issiqlik\n'
                         '\n'
                         'oqimi 𝑞𝑙= 2𝜋𝜆( 𝑡1 −𝑡2 ) ln ( 𝑑2 / 𝑑1 ) bu yerda: ql — 1 metr quvur '
                         'uzunligidan o‘tadigan issiqlik (W/m); d1 va d2 — qatlamning ichki va '
                         'tashqi diametrlari (m); t1, t2 — ichki va tashqi sirt haroratlari (°C).\n'
                         '\n'
                         '## 5.1-amaliy masala. Izolyatsiya issiqlik yo‘qotishini necha barobar\n'
                         '\n'
                         '> kamaytiradi? Sharti: Qalinligi δ1 = 0,38 m bo‘lgan pishgan g‘isht '
                         'devorning (λ1 = 0,58 W/(m·K)) ichki sirti t1 = 18 °C, tashqi sirti t2 = '
                         '−12 °C. 1) Izolyatsiyasiz devordan o‘tadigan issiqlik oqimi q1 ni '
                         'toping; 2) Devor tashqarisiga qalinligi δ2 = 0,08 m (8 sm) mineral paxta '
                         '(λ2 = 0,040 W/(m·K)) qo‘yilgach, yangi issiqlik oqimi q2 qanchaga '
                         'kamayadi? Yechish:\n'
                         '>\n'
                         '> 1. G‘isht devorning termik qarshiligi: R1 = 0,38 / 0,58 = 0,655 '
                         'm²·K/W.\n'
                         '>\n'
                         '> 2. Izolyatsiyasiz issiqlik oqimi: q1 = (18 − (−12)) / 0,655 = 30 / '
                         '0,655 = 45,8 W/m².\n'
                         '>\n'
                         '> 3. Mineral paxtaning termik qarshiligi: R2 = 0,08 / 0,040 = 2,000 '
                         'm²·K/W.\n'
                         '>\n'
                         '> 4. Umumiy qarshilik: Rum = 0,655 + 2,000 = 2,655 m²·K/W.\n'
                         '>\n'
                         '> 5. Yangi issiqlik oqimi: q2 = 30 / 2,655 = 11,3 W/m².\n'
                         '\n'
                         '**Xulosa:** Bor-yo‘g‘i 8 sm mineral paxta issiqlik yo‘qotishini 4,05 '
                         'barobar (45,8 dan 11,3 W/m² gacha) kamaytirdi!\n'
                         '\n'
                         '## 5.2-amaliy masala. Issiq suv quvurining izolyatsiyadan issiqlik '
                         'yo‘qotishi\n'
                         '\n'
                         '> **Sharti:** Tashqi diametri d1 = 0,108 m (108 mm) bo‘lgan po‘lat '
                         'issiqlik quvuri qalinligi 50 mm bo‘lgan mineral paxta (λ = 0,045 '
                         'W/(m·K)) bilan o‘ralgan (tashqi diametr d2 = 0,208 m). Izolyatsiyaning '
                         'ichki sirti t1 = 90 °C, tashqi sirti t2 = 25 °C. Uzunligi L = 100 m '
                         'quvurdan jami qancha issiqlik yo‘qoladi? Yechish:\n'
                         '>\n'
                         '> 1. Diametrlar nisbati: d2 / d1 = 0,208 / 0,108 = 1,926 → ln(1,926) = '
                         '0,655.\n'
                         '>\n'
                         '> 2. 1 metr quvurdan chiziqli issiqlik yo‘qotishi (5.2-formula):\n'
                         '>\n'
                         '> ql = 2 · 3,1416 · 0,045 · (90 − 25) / 0,655 = 18,38 / 0,655 ≈ 28,1 '
                         'W/m.\n'
                         '>\n'
                         '> 3. 100 metr quvurdan umumiy yo‘qotish: Q = 28,1 · 100 = 2 810 W (2,81 '
                         'kW).\n'
                         '>\n'
                         '> **Taqqoslash:** Xuddi shu quvur izolyatsiyasiz bo‘lganida 100 metrdan '
                         '20–25 kW atrofida (deyarli 8 barobar ko‘p!) issiqlik havoga uchib ketar '
                         'edi. 5-dars bo‘yicha esda tuting Issiqlik uch usulda uzatiladi: issiqlik '
                         'o‘tkazuvchanlik (qattiq jismlar), konveksiya (oqayotgan suyuqlik/gaz) va '
                         'nurlanish (to‘lqinlar). Ko‘p qatlamli devorning umumiy termik qarshiligi '
                         'qatlamlar qarshiliklari yig‘indisiga teng: Rum = Σ(δi / λi). Issiqlik '
                         'izolyatsiyasida asosiy maqsad λ ni kamaytirish (0,035–0,045 W/(m·K)), '
                         'issiqlik almashtirgichlarda esa λ ni oshirishdir. O‘zini tekshirish '
                         'savollari:\n'
                         '>\n'
                         '> 1. 50 mm mineral paxta (λ = 0,04) termik qarshiligi jihatidan necha '
                         'millimetr g‘isht devorga (λ = 0,60)\n'
                         '>\n'
                         '> teng?\n'
                         '>\n'
                         '> 2. Nega bino izolyatsiyasini ichkaridan emas, tashqaridan qo‘yish '
                         'tavsiya etiladi (5.1-rasmga qarang)?\n'
                         '>\n'
                         '> 3. Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning λ qiymati nima uchun '
                         'keskin ortib ketadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\frac{\\lambda}{\\delta}(t_1 - t_2) = \\frac{t_1 - t_2}{R}, \\qquad '
                         'R_{\\text{um}} = \\sum_{i=1}^{n} \\frac{\\delta_i}{\\lambda_i}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'q_l = \\frac{2\\pi\\lambda (t_1 - t_2)}{\\ln(d_2 / d_1)} \\quad '
                         '[\\text{W/m}]\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '19–22-sahifalar.*',
                   'ru': 'Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar Dars '
                         'maqsadi: Issiqlik uzatishning uchta usulini farqlash, Furye qonuni va '
                         'issiqlik o‘tkazuvchanlik koeffitsiyenti (λ) mohiyatini anglash hamda '
                         'bino devori va quvur izolyatsiyasining termik qarshiligini hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 5.1. Issiqlik uzatishning uchta asosiy usuli\n'
                         '\n'
                         'M. A. Mixeyev va I. M. Mixeyeva (1977) klassik darsligining birinchi '
                         'bobida ta’kidlanganidek, ikki jism yoki muhit o‘rtasida haroratlar farqi '
                         'mavjud bo‘lgan har qanday joyda issiqlik issiqdan sovuqqa tomon oqadi. '
                         'Tabiatda va texnikada issiqlik uzatishning uchta elementar usuli mavjud: '
                         'Issiqlik o‘tkazuvchanlik (konduksiya): Issiqlikning qattiq jism ichida '
                         '(yoki harakatsiz gaz/suyuqlikda) zarrachalarning bevosita to‘qnashuvi '
                         'orqali uzatilishi. Misol: issiq choyga solingan metall qoshiqning '
                         'dastasi qizishi yoki qishda xonadagi issiqlikning g‘isht devor orqali '
                         'ko‘chaga chiqib ketishi. Konveksiya: Issiqlikning harakatlanayotgan '
                         'suyuqlik yoki gaz oqimi bilan birga ko‘chirilishi. Misol: isitish '
                         'radiatoridan ko‘tarilayotgan iliq havo oqimi yoki quvurda oqayotgan '
                         'issiq suv. Issiqlik nurlanishi (radiatsiya): Issiqlikning elektromagnit '
                         'to‘lqinlar orqali hatto bo‘shliqda (vakuumda) ham uzatilishi. Misol: '
                         'Quyoshning Yerni isitishi yoki qozon o‘txonasidagi olovning quvurlarga '
                         'nurlanishi. Vaqt birligida (1 sekundda) biror yuza orqali o‘tadigan '
                         'issiqlik miqdori issiqlik oqimi (Q, W) deyiladi. 1 m² yuzadan o‘tadigan '
                         'issiqlik oqimi esa issiqlik oqimi zichligi (q = Q / F, W/m²) deb '
                         'ataladi.\n'
                         '\n'
                         "![5.1-rasm. 380 mm g'isht devor + 100 mm mineral paxta izolyatsiyasi "
                         "bo'ylab harorat pasayishi "
                         '(Malyavina)](/lessons/thermal/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. Furye qonuni va issiqlik o‘tkazuvchanlik koeffitsiyenti (λ)\n'
                         '\n'
                         'Qalinligi δ (m) bo‘lgan bir jinsli tekis devorning bir tomonida harorat '
                         't1, ikkinchi tomonida t2 (t1 > t2) bo‘lsa, devordan o‘tadigan issiqlik '
                         'oqimi Furye qonuni bilan aniqlanadi. Materialning issiqlikni qanchalik '
                         'yaxshi yoki yomon o‘tkazishini issiqlik o‘tkazuvchanlik koeffitsiyenti '
                         '(λ, W/(m·K)) ko‘rsatadi.\n'
                         '\n'
                         '### 5.1-formula. Bir qatlamli va ko‘p qatlamli tekis devor uchun Furye '
                         'qonuni\n'
                         '\n'
                         '𝑞= 𝜆 𝛿(𝑡1 −𝑡2) = 𝑡1 −𝑡2 𝑅 𝑅um = 𝛿1 𝜆1 + 𝛿2 𝜆2 + … + 𝛿𝑛 𝜆𝑛 bu yerda: q — '
                         'issiqlik oqimi zichligi (W/m²); λ — materialning issiqlik '
                         'o‘tkazuvchanligi (W/(m·K)); δ — qatlam qalinligi (m); R = δ/λ — '
                         'qatlamning termik qarshiligi (m²·K/W). E’tibor bering: λ qancha katta '
                         'bo‘lsa (masalan, mis va po‘lat), material issiqlikni shuncha tez '
                         'o‘tkazadi — bunday materiallar qozon quvurlari va issiqlik '
                         'almashtirgichlar uchun kerak. Aksincha, λ\n'
                         '\n'
                         'qancha kichik bo‘lsa (masalan, mineral paxta, penopolistirol), material '
                         'issiqlikni shuncha yaxshi ushlab qoladi — ular bino va quvurlarni '
                         'izolyatsiyalash uchun ishlatiladi. Material nomi λ, W/(m·K) Issiqlik '
                         'energetikasida qo‘llanilishi Mis (Cu) 380–400 Yuqori samarali issiqlik '
                         'almashtirgichlar, quyosh kollektorlari Uglerodli po‘lat 45–50 Qozon '
                         'quvurlari, issiqlik tarmoqlari, radiatorlar Temir-beton 1,69–2,04 Bino '
                         'konstruksiyalari (issiqlikni tez yo‘qotadi — izolyatsiya shart!) Pishgan '
                         'g‘isht terimi 0,56–0,70 Tashqi devorlar (O‘zbekistonda keng tarqalgan) '
                         'Suv (20 °C) / Havo (harakatsiz) 0,60 / 0,026 Harakatsiz havo eng yaxshi '
                         'tabiiy izolyatordir Mineral paxta / Bazalt tola 0,038–0,048 Quvurlar, '
                         'qozonlar va binolar issiqlik izolyatsiyasi Penopolistirol (EPS / XPS) '
                         '0,032–0,040 Binolarning tashqi devor va poydevor issiqlik himoyasi\n'
                         '\n'
                         '## 5.3. Ko‘p qatlamli devorda harorat taqsimoti\n'
                         '\n'
                         'Zamonaviy binolar va qozon devorlari bir necha qatlamdan iborat bo‘ladi. '
                         'Elektr zanjirida ketma-ket ulangan qarshiliklar qo‘shilganidek, ko‘p '
                         'qatlamli devorda ham har bir qatlamning termik qarshiligi (Ri = δi / λi) '
                         'oddiygina qo‘shiladi. Qaysi qatlamning termik qarshiligi katta bo‘lsa, '
                         'asosiy harorat pasayishi aynan shu qatlamda yuz beradi.\n'
                         '\n'
                         '(Malyavina va Mixeyev metodikasi bo‘yicha).\n'
                         '\n'
                         '## 5.4. Silindrik quvur va izolyatsiya qalinligi\n'
                         '\n'
                         'Issiqlik tarmoqlari va qozon quvurlari tekis emas, balki silindrik '
                         'shaklga ega. Ye. A. Krasnoshchekov (1-bob) va A7 qo‘llanmasiga ko‘ra, '
                         'uzunligi 1 metr bo‘lgan silindrik quvurdan yo‘qoladigan chiziqli '
                         'issiqlik oqimi (ql, W/m) quvurning ichki va tashqi diametrlari '
                         'nisbatining natural logarifmiga bog‘liq:\n'
                         '\n'
                         '### 5.2-formula. Silindrik quvur (yoki izolyatsiya qatlami) orqali '
                         'chiziqli issiqlik\n'
                         '\n'
                         'oqimi 𝑞𝑙= 2𝜋𝜆( 𝑡1 −𝑡2 ) ln ( 𝑑2 / 𝑑1 ) bu yerda: ql — 1 metr quvur '
                         'uzunligidan o‘tadigan issiqlik (W/m); d1 va d2 — qatlamning ichki va '
                         'tashqi diametrlari (m); t1, t2 — ichki va tashqi sirt haroratlari (°C).\n'
                         '\n'
                         '## 5.1-amaliy masala. Izolyatsiya issiqlik yo‘qotishini necha barobar\n'
                         '\n'
                         '> kamaytiradi? Sharti: Qalinligi δ1 = 0,38 m bo‘lgan pishgan g‘isht '
                         'devorning (λ1 = 0,58 W/(m·K)) ichki sirti t1 = 18 °C, tashqi sirti t2 = '
                         '−12 °C. 1) Izolyatsiyasiz devordan o‘tadigan issiqlik oqimi q1 ni '
                         'toping; 2) Devor tashqarisiga qalinligi δ2 = 0,08 m (8 sm) mineral paxta '
                         '(λ2 = 0,040 W/(m·K)) qo‘yilgach, yangi issiqlik oqimi q2 qanchaga '
                         'kamayadi? Yechish:\n'
                         '>\n'
                         '> 1. G‘isht devorning termik qarshiligi: R1 = 0,38 / 0,58 = 0,655 '
                         'm²·K/W.\n'
                         '>\n'
                         '> 2. Izolyatsiyasiz issiqlik oqimi: q1 = (18 − (−12)) / 0,655 = 30 / '
                         '0,655 = 45,8 W/m².\n'
                         '>\n'
                         '> 3. Mineral paxtaning termik qarshiligi: R2 = 0,08 / 0,040 = 2,000 '
                         'm²·K/W.\n'
                         '>\n'
                         '> 4. Umumiy qarshilik: Rum = 0,655 + 2,000 = 2,655 m²·K/W.\n'
                         '>\n'
                         '> 5. Yangi issiqlik oqimi: q2 = 30 / 2,655 = 11,3 W/m².\n'
                         '\n'
                         '**Xulosa:** Bor-yo‘g‘i 8 sm mineral paxta issiqlik yo‘qotishini 4,05 '
                         'barobar (45,8 dan 11,3 W/m² gacha) kamaytirdi!\n'
                         '\n'
                         '## 5.2-amaliy masala. Issiq suv quvurining izolyatsiyadan issiqlik '
                         'yo‘qotishi\n'
                         '\n'
                         '> **Sharti:** Tashqi diametri d1 = 0,108 m (108 mm) bo‘lgan po‘lat '
                         'issiqlik quvuri qalinligi 50 mm bo‘lgan mineral paxta (λ = 0,045 '
                         'W/(m·K)) bilan o‘ralgan (tashqi diametr d2 = 0,208 m). Izolyatsiyaning '
                         'ichki sirti t1 = 90 °C, tashqi sirti t2 = 25 °C. Uzunligi L = 100 m '
                         'quvurdan jami qancha issiqlik yo‘qoladi? Yechish:\n'
                         '>\n'
                         '> 1. Diametrlar nisbati: d2 / d1 = 0,208 / 0,108 = 1,926 → ln(1,926) = '
                         '0,655.\n'
                         '>\n'
                         '> 2. 1 metr quvurdan chiziqli issiqlik yo‘qotishi (5.2-formula):\n'
                         '>\n'
                         '> ql = 2 · 3,1416 · 0,045 · (90 − 25) / 0,655 = 18,38 / 0,655 ≈ 28,1 '
                         'W/m.\n'
                         '>\n'
                         '> 3. 100 metr quvurdan umumiy yo‘qotish: Q = 28,1 · 100 = 2 810 W (2,81 '
                         'kW).\n'
                         '>\n'
                         '> **Taqqoslash:** Xuddi shu quvur izolyatsiyasiz bo‘lganida 100 metrdan '
                         '20–25 kW atrofida (deyarli 8 barobar ko‘p!) issiqlik havoga uchib ketar '
                         'edi. 5-dars bo‘yicha esda tuting Issiqlik uch usulda uzatiladi: issiqlik '
                         'o‘tkazuvchanlik (qattiq jismlar), konveksiya (oqayotgan suyuqlik/gaz) va '
                         'nurlanish (to‘lqinlar). Ko‘p qatlamli devorning umumiy termik qarshiligi '
                         'qatlamlar qarshiliklari yig‘indisiga teng: Rum = Σ(δi / λi). Issiqlik '
                         'izolyatsiyasida asosiy maqsad λ ni kamaytirish (0,035–0,045 W/(m·K)), '
                         'issiqlik almashtirgichlarda esa λ ni oshirishdir. O‘zini tekshirish '
                         'savollari:\n'
                         '>\n'
                         '> 1. 50 mm mineral paxta (λ = 0,04) termik qarshiligi jihatidan necha '
                         'millimetr g‘isht devorga (λ = 0,60)\n'
                         '>\n'
                         '> teng?\n'
                         '>\n'
                         '> 2. Nega bino izolyatsiyasini ichkaridan emas, tashqaridan qo‘yish '
                         'tavsiya etiladi (5.1-rasmga qarang)?\n'
                         '>\n'
                         '> 3. Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning λ qiymati nima uchun '
                         'keskin ortib ketadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\frac{\\lambda}{\\delta}(t_1 - t_2) = \\frac{t_1 - t_2}{R}, \\qquad '
                         'R_{\\text{um}} = \\sum_{i=1}^{n} \\frac{\\delta_i}{\\lambda_i}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'q_l = \\frac{2\\pi\\lambda (t_1 - t_2)}{\\ln(d_2 / d_1)} \\quad '
                         '[\\text{W/m}]\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '19–22-sahifalar.*',
                   'en': 'Issiqlik o‘tkazuvchanlik (Furye qonuni) va ko‘p qatlamli devorlar Dars '
                         'maqsadi: Issiqlik uzatishning uchta usulini farqlash, Furye qonuni va '
                         'issiqlik o‘tkazuvchanlik koeffitsiyenti (λ) mohiyatini anglash hamda '
                         'bino devori va quvur izolyatsiyasining termik qarshiligini hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 5.1. Issiqlik uzatishning uchta asosiy usuli\n'
                         '\n'
                         'M. A. Mixeyev va I. M. Mixeyeva (1977) klassik darsligining birinchi '
                         'bobida ta’kidlanganidek, ikki jism yoki muhit o‘rtasida haroratlar farqi '
                         'mavjud bo‘lgan har qanday joyda issiqlik issiqdan sovuqqa tomon oqadi. '
                         'Tabiatda va texnikada issiqlik uzatishning uchta elementar usuli mavjud: '
                         'Issiqlik o‘tkazuvchanlik (konduksiya): Issiqlikning qattiq jism ichida '
                         '(yoki harakatsiz gaz/suyuqlikda) zarrachalarning bevosita to‘qnashuvi '
                         'orqali uzatilishi. Misol: issiq choyga solingan metall qoshiqning '
                         'dastasi qizishi yoki qishda xonadagi issiqlikning g‘isht devor orqali '
                         'ko‘chaga chiqib ketishi. Konveksiya: Issiqlikning harakatlanayotgan '
                         'suyuqlik yoki gaz oqimi bilan birga ko‘chirilishi. Misol: isitish '
                         'radiatoridan ko‘tarilayotgan iliq havo oqimi yoki quvurda oqayotgan '
                         'issiq suv. Issiqlik nurlanishi (radiatsiya): Issiqlikning elektromagnit '
                         'to‘lqinlar orqali hatto bo‘shliqda (vakuumda) ham uzatilishi. Misol: '
                         'Quyoshning Yerni isitishi yoki qozon o‘txonasidagi olovning quvurlarga '
                         'nurlanishi. Vaqt birligida (1 sekundda) biror yuza orqali o‘tadigan '
                         'issiqlik miqdori issiqlik oqimi (Q, W) deyiladi. 1 m² yuzadan o‘tadigan '
                         'issiqlik oqimi esa issiqlik oqimi zichligi (q = Q / F, W/m²) deb '
                         'ataladi.\n'
                         '\n'
                         "![5.1-rasm. 380 mm g'isht devor + 100 mm mineral paxta izolyatsiyasi "
                         "bo'ylab harorat pasayishi "
                         '(Malyavina)](/lessons/thermal/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. Furye qonuni va issiqlik o‘tkazuvchanlik koeffitsiyenti (λ)\n'
                         '\n'
                         'Qalinligi δ (m) bo‘lgan bir jinsli tekis devorning bir tomonida harorat '
                         't1, ikkinchi tomonida t2 (t1 > t2) bo‘lsa, devordan o‘tadigan issiqlik '
                         'oqimi Furye qonuni bilan aniqlanadi. Materialning issiqlikni qanchalik '
                         'yaxshi yoki yomon o‘tkazishini issiqlik o‘tkazuvchanlik koeffitsiyenti '
                         '(λ, W/(m·K)) ko‘rsatadi.\n'
                         '\n'
                         '### 5.1-formula. Bir qatlamli va ko‘p qatlamli tekis devor uchun Furye '
                         'qonuni\n'
                         '\n'
                         '𝑞= 𝜆 𝛿(𝑡1 −𝑡2) = 𝑡1 −𝑡2 𝑅 𝑅um = 𝛿1 𝜆1 + 𝛿2 𝜆2 + … + 𝛿𝑛 𝜆𝑛 bu yerda: q — '
                         'issiqlik oqimi zichligi (W/m²); λ — materialning issiqlik '
                         'o‘tkazuvchanligi (W/(m·K)); δ — qatlam qalinligi (m); R = δ/λ — '
                         'qatlamning termik qarshiligi (m²·K/W). E’tibor bering: λ qancha katta '
                         'bo‘lsa (masalan, mis va po‘lat), material issiqlikni shuncha tez '
                         'o‘tkazadi — bunday materiallar qozon quvurlari va issiqlik '
                         'almashtirgichlar uchun kerak. Aksincha, λ\n'
                         '\n'
                         'qancha kichik bo‘lsa (masalan, mineral paxta, penopolistirol), material '
                         'issiqlikni shuncha yaxshi ushlab qoladi — ular bino va quvurlarni '
                         'izolyatsiyalash uchun ishlatiladi. Material nomi λ, W/(m·K) Issiqlik '
                         'energetikasida qo‘llanilishi Mis (Cu) 380–400 Yuqori samarali issiqlik '
                         'almashtirgichlar, quyosh kollektorlari Uglerodli po‘lat 45–50 Qozon '
                         'quvurlari, issiqlik tarmoqlari, radiatorlar Temir-beton 1,69–2,04 Bino '
                         'konstruksiyalari (issiqlikni tez yo‘qotadi — izolyatsiya shart!) Pishgan '
                         'g‘isht terimi 0,56–0,70 Tashqi devorlar (O‘zbekistonda keng tarqalgan) '
                         'Suv (20 °C) / Havo (harakatsiz) 0,60 / 0,026 Harakatsiz havo eng yaxshi '
                         'tabiiy izolyatordir Mineral paxta / Bazalt tola 0,038–0,048 Quvurlar, '
                         'qozonlar va binolar issiqlik izolyatsiyasi Penopolistirol (EPS / XPS) '
                         '0,032–0,040 Binolarning tashqi devor va poydevor issiqlik himoyasi\n'
                         '\n'
                         '## 5.3. Ko‘p qatlamli devorda harorat taqsimoti\n'
                         '\n'
                         'Zamonaviy binolar va qozon devorlari bir necha qatlamdan iborat bo‘ladi. '
                         'Elektr zanjirida ketma-ket ulangan qarshiliklar qo‘shilganidek, ko‘p '
                         'qatlamli devorda ham har bir qatlamning termik qarshiligi (Ri = δi / λi) '
                         'oddiygina qo‘shiladi. Qaysi qatlamning termik qarshiligi katta bo‘lsa, '
                         'asosiy harorat pasayishi aynan shu qatlamda yuz beradi.\n'
                         '\n'
                         '(Malyavina va Mixeyev metodikasi bo‘yicha).\n'
                         '\n'
                         '## 5.4. Silindrik quvur va izolyatsiya qalinligi\n'
                         '\n'
                         'Issiqlik tarmoqlari va qozon quvurlari tekis emas, balki silindrik '
                         'shaklga ega. Ye. A. Krasnoshchekov (1-bob) va A7 qo‘llanmasiga ko‘ra, '
                         'uzunligi 1 metr bo‘lgan silindrik quvurdan yo‘qoladigan chiziqli '
                         'issiqlik oqimi (ql, W/m) quvurning ichki va tashqi diametrlari '
                         'nisbatining natural logarifmiga bog‘liq:\n'
                         '\n'
                         '### 5.2-formula. Silindrik quvur (yoki izolyatsiya qatlami) orqali '
                         'chiziqli issiqlik\n'
                         '\n'
                         'oqimi 𝑞𝑙= 2𝜋𝜆( 𝑡1 −𝑡2 ) ln ( 𝑑2 / 𝑑1 ) bu yerda: ql — 1 metr quvur '
                         'uzunligidan o‘tadigan issiqlik (W/m); d1 va d2 — qatlamning ichki va '
                         'tashqi diametrlari (m); t1, t2 — ichki va tashqi sirt haroratlari (°C).\n'
                         '\n'
                         '## 5.1-amaliy masala. Izolyatsiya issiqlik yo‘qotishini necha barobar\n'
                         '\n'
                         '> kamaytiradi? Sharti: Qalinligi δ1 = 0,38 m bo‘lgan pishgan g‘isht '
                         'devorning (λ1 = 0,58 W/(m·K)) ichki sirti t1 = 18 °C, tashqi sirti t2 = '
                         '−12 °C. 1) Izolyatsiyasiz devordan o‘tadigan issiqlik oqimi q1 ni '
                         'toping; 2) Devor tashqarisiga qalinligi δ2 = 0,08 m (8 sm) mineral paxta '
                         '(λ2 = 0,040 W/(m·K)) qo‘yilgach, yangi issiqlik oqimi q2 qanchaga '
                         'kamayadi? Yechish:\n'
                         '>\n'
                         '> 1. G‘isht devorning termik qarshiligi: R1 = 0,38 / 0,58 = 0,655 '
                         'm²·K/W.\n'
                         '>\n'
                         '> 2. Izolyatsiyasiz issiqlik oqimi: q1 = (18 − (−12)) / 0,655 = 30 / '
                         '0,655 = 45,8 W/m².\n'
                         '>\n'
                         '> 3. Mineral paxtaning termik qarshiligi: R2 = 0,08 / 0,040 = 2,000 '
                         'm²·K/W.\n'
                         '>\n'
                         '> 4. Umumiy qarshilik: Rum = 0,655 + 2,000 = 2,655 m²·K/W.\n'
                         '>\n'
                         '> 5. Yangi issiqlik oqimi: q2 = 30 / 2,655 = 11,3 W/m².\n'
                         '\n'
                         '**Xulosa:** Bor-yo‘g‘i 8 sm mineral paxta issiqlik yo‘qotishini 4,05 '
                         'barobar (45,8 dan 11,3 W/m² gacha) kamaytirdi!\n'
                         '\n'
                         '## 5.2-amaliy masala. Issiq suv quvurining izolyatsiyadan issiqlik '
                         'yo‘qotishi\n'
                         '\n'
                         '> **Sharti:** Tashqi diametri d1 = 0,108 m (108 mm) bo‘lgan po‘lat '
                         'issiqlik quvuri qalinligi 50 mm bo‘lgan mineral paxta (λ = 0,045 '
                         'W/(m·K)) bilan o‘ralgan (tashqi diametr d2 = 0,208 m). Izolyatsiyaning '
                         'ichki sirti t1 = 90 °C, tashqi sirti t2 = 25 °C. Uzunligi L = 100 m '
                         'quvurdan jami qancha issiqlik yo‘qoladi? Yechish:\n'
                         '>\n'
                         '> 1. Diametrlar nisbati: d2 / d1 = 0,208 / 0,108 = 1,926 → ln(1,926) = '
                         '0,655.\n'
                         '>\n'
                         '> 2. 1 metr quvurdan chiziqli issiqlik yo‘qotishi (5.2-formula):\n'
                         '>\n'
                         '> ql = 2 · 3,1416 · 0,045 · (90 − 25) / 0,655 = 18,38 / 0,655 ≈ 28,1 '
                         'W/m.\n'
                         '>\n'
                         '> 3. 100 metr quvurdan umumiy yo‘qotish: Q = 28,1 · 100 = 2 810 W (2,81 '
                         'kW).\n'
                         '>\n'
                         '> **Taqqoslash:** Xuddi shu quvur izolyatsiyasiz bo‘lganida 100 metrdan '
                         '20–25 kW atrofida (deyarli 8 barobar ko‘p!) issiqlik havoga uchib ketar '
                         'edi. 5-dars bo‘yicha esda tuting Issiqlik uch usulda uzatiladi: issiqlik '
                         'o‘tkazuvchanlik (qattiq jismlar), konveksiya (oqayotgan suyuqlik/gaz) va '
                         'nurlanish (to‘lqinlar). Ko‘p qatlamli devorning umumiy termik qarshiligi '
                         'qatlamlar qarshiliklari yig‘indisiga teng: Rum = Σ(δi / λi). Issiqlik '
                         'izolyatsiyasida asosiy maqsad λ ni kamaytirish (0,035–0,045 W/(m·K)), '
                         'issiqlik almashtirgichlarda esa λ ni oshirishdir. O‘zini tekshirish '
                         'savollari:\n'
                         '>\n'
                         '> 1. 50 mm mineral paxta (λ = 0,04) termik qarshiligi jihatidan necha '
                         'millimetr g‘isht devorga (λ = 0,60)\n'
                         '>\n'
                         '> teng?\n'
                         '>\n'
                         '> 2. Nega bino izolyatsiyasini ichkaridan emas, tashqaridan qo‘yish '
                         'tavsiya etiladi (5.1-rasmga qarang)?\n'
                         '>\n'
                         '> 3. Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning λ qiymati nima uchun '
                         'keskin ortib ketadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\frac{\\lambda}{\\delta}(t_1 - t_2) = \\frac{t_1 - t_2}{R}, \\qquad '
                         'R_{\\text{um}} = \\sum_{i=1}^{n} \\frac{\\delta_i}{\\lambda_i}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'q_l = \\frac{2\\pi\\lambda (t_1 - t_2)}{\\ln(d_2 / d_1)} \\quad '
                         '[\\text{W/m}]\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '19–22-sahifalar.*'},
  'formulas': [{'symbol': 'q (Furye)',
                'expression': 'q = (t_1 − t_2) / R_um ; R_um = Σ(δ_i / λ_i)',
                'unit': 'W/m²',
                'description_i18n': {'uz': 'Ko‘p qatlamli tekis devor uchun Furye qonuni',
                                     'ru': 'Ko‘p qatlamli tekis devor uchun Furye qonuni',
                                     'en': 'Ko‘p qatlamli tekis devor uchun Furye qonuni'}},
               {'symbol': 'q_l',
                'expression': 'q_l = 2πλ(t_1 − t_2) / ln(d_2 / d_1)',
                'unit': 'W/m',
                'description_i18n': {'uz': 'Silindrik quvur va izolyatsiya orqali chiziqli '
                                           'issiqlik oqimi',
                                     'ru': 'Silindrik quvur va izolyatsiya orqali chiziqli '
                                           'issiqlik oqimi',
                                     'en': 'Silindrik quvur va izolyatsiya orqali chiziqli '
                                           'issiqlik oqimi'}}],
  'quiz_data': [{'id': 'th5_q1',
                 'question_i18n': {'uz': '50 mm mineral paxta (λ = 0,04 W/(m·K)) termik qarshiligi '
                                         'jihatidan necha millimetr g‘isht devorga (λ = 0,60 '
                                         'W/(m·K)) teng?',
                                   'ru': '50 mm mineral paxta (λ = 0,04 W/(m·K)) termik qarshiligi '
                                         'jihatidan necha millimetr g‘isht devorga (λ = 0,60 '
                                         'W/(m·K)) teng?',
                                   'en': '50 mm mineral paxta (λ = 0,04 W/(m·K)) termik qarshiligi '
                                         'jihatidan necha millimetr g‘isht devorga (λ = 0,60 '
                                         'W/(m·K)) teng?'},
                 'options_i18n': {'uz': ['150 mm', '380 mm', '500 mm', '750 mm'],
                                  'ru': ['150 mm', '380 mm', '500 mm', '750 mm'],
                                  'en': ['150 mm', '380 mm', '500 mm', '750 mm']},
                 'correct_index': 3,
                 'explanation_i18n': {'uz': 'R = 0,05 / 0,04 = 1,25 m²·K/W; g‘isht qalinligi δ = R '
                                            '· λ = 1,25 · 0,60 = 0,75 m = 750 mm.',
                                      'ru': 'R = 0,05 / 0,04 = 1,25 m²·K/W; g‘isht qalinligi δ = R '
                                            '· λ = 1,25 · 0,60 = 0,75 m = 750 mm.',
                                      'en': 'R = 0,05 / 0,04 = 1,25 m²·K/W; g‘isht qalinligi δ = R '
                                            '· λ = 1,25 · 0,60 = 0,75 m = 750 mm.'}},
                {'id': 'th5_q2',
                 'question_i18n': {'uz': 'Issiqlik izolyatsiyasi materiallari uchun λ '
                                         'koeffitsiyenti qanday bo‘lishi talab qilinadi?',
                                   'ru': 'Issiqlik izolyatsiyasi materiallari uchun λ '
                                         'koeffitsiyenti qanday bo‘lishi talab qilinadi?',
                                   'en': 'Issiqlik izolyatsiyasi materiallari uchun λ '
                                         'koeffitsiyenti qanday bo‘lishi talab qilinadi?'},
                 'options_i18n': {'uz': ['Imkon qadar katta (300–400)',
                                         'Imkon qadar kichik (0,032–0,048 W/(m·K))',
                                         'Aynan 1,0 ga teng',
                                         'Haroratga bog‘liq emas'],
                                  'ru': ['Imkon qadar katta (300–400)',
                                         'Imkon qadar kichik (0,032–0,048 W/(m·K))',
                                         'Aynan 1,0 ga teng',
                                         'Haroratga bog‘liq emas'],
                                  'en': ['Imkon qadar katta (300–400)',
                                         'Imkon qadar kichik (0,032–0,048 W/(m·K))',
                                         'Aynan 1,0 ga teng',
                                         'Haroratga bog‘liq emas']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'λ qancha kichik bo‘lsa, material issiqlikni shuncha '
                                            'yaxshi ushlab qoladi.',
                                      'ru': 'λ qancha kichik bo‘lsa, material issiqlikni shuncha '
                                            'yaxshi ushlab qoladi.',
                                      'en': 'λ qancha kichik bo‘lsa, material issiqlikni shuncha '
                                            'yaxshi ushlab qoladi.'}},
                {'id': 'th5_q3',
                 'question_i18n': {'uz': 'Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning issiqlik '
                                         'o‘tkazuvchanligi λ nima uchun keskin ortib ketadi?',
                                   'ru': 'Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning issiqlik '
                                         'o‘tkazuvchanligi λ nima uchun keskin ortib ketadi?',
                                   'en': 'Quvur izolyatsiyasi ho‘l bo‘lib qolsa, uning issiqlik '
                                         'o‘tkazuvchanligi λ nima uchun keskin ortib ketadi?'},
                 'options_i18n': {'uz': ['Suvning λ (0,60) harakatsiz havo λ (0,026) dan ~23 '
                                         'barobar katta bo‘lgani uchun',
                                         'Suv quvurni sovutgani uchun',
                                         'Mineral paxta erib ketgani uchun',
                                         'Bosim oshgani uchun'],
                                  'ru': ['Suvning λ (0,60) harakatsiz havo λ (0,026) dan ~23 '
                                         'barobar katta bo‘lgani uchun',
                                         'Suv quvurni sovutgani uchun',
                                         'Mineral paxta erib ketgani uchun',
                                         'Bosim oshgani uchun'],
                                  'en': ['Suvning λ (0,60) harakatsiz havo λ (0,026) dan ~23 '
                                         'barobar katta bo‘lgani uchun',
                                         'Suv quvurni sovutgani uchun',
                                         'Mineral paxta erib ketgani uchun',
                                         'Bosim oshgani uchun']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Izolyatsiya g‘ovaklaridagi harakatsiz havo (λ = '
                                            '0,026) o‘rnini suv (λ = 0,60) egallashi natijasida '
                                            'izolyatsiya xususiyati keskin yomonlashadi.',
                                      'ru': 'Izolyatsiya g‘ovaklaridagi harakatsiz havo (λ = '
                                            '0,026) o‘rnini suv (λ = 0,60) egallashi natijasida '
                                            'izolyatsiya xususiyati keskin yomonlashadi.',
                                      'en': 'Izolyatsiya g‘ovaklaridagi harakatsiz havo (λ = '
                                            '0,026) o‘rnini suv (λ = 0,60) egallashi natijasida '
                                            'izolyatsiya xususiyati keskin yomonlashadi.'}},
                {'id': 'th5_q4',
                 'question_i18n': {'uz': 'Silindrik quvur izolyatsiyasidan 1 metr uzunlikdagi '
                                         'issiqlik oqimi q_l qaysi kattalikka teskari '
                                         'proporsional?',
                                   'ru': 'Silindrik quvur izolyatsiyasidan 1 metr uzunlikdagi '
                                         'issiqlik oqimi q_l qaysi kattalikka teskari '
                                         'proporsional?',
                                   'en': 'Silindrik quvur izolyatsiyasidan 1 metr uzunlikdagi '
                                         'issiqlik oqimi q_l qaysi kattalikka teskari '
                                         'proporsional?'},
                 'options_i18n': {'uz': ['λ ga', 'ln(d2 / d1) ga', '(t1 − t2) ga', '2π ga'],
                                  'ru': ['λ ga', 'ln(d2 / d1) ga', '(t1 − t2) ga', '2π ga'],
                                  'en': ['λ ga', 'ln(d2 / d1) ga', '(t1 − t2) ga', '2π ga']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'q_l = 2πλ(t1 − t2) / ln(d2 / d1) formulasida ln(d2 / '
                                            'd1) maxrajda turadi.',
                                      'ru': 'q_l = 2πλ(t1 − t2) / ln(d2 / d1) formulasida ln(d2 / '
                                            'd1) maxrajda turadi.',
                                      'en': 'q_l = 2πλ(t1 − t2) / ln(d2 / d1) formulasida ln(d2 / '
                                            'd1) maxrajda turadi.'}},
                {'id': 'th5_q5',
                 'question_i18n': {'uz': '380 mm g‘isht devorga 80 mm mineral paxta (λ = 0,040) '
                                         'qo‘shilganda umumiy issiqlik yo‘qotishi taxminan necha '
                                         'barobar kamayadi?',
                                   'ru': '380 mm g‘isht devorga 80 mm mineral paxta (λ = 0,040) '
                                         'qo‘shilganda umumiy issiqlik yo‘qotishi taxminan necha '
                                         'barobar kamayadi?',
                                   'en': '380 mm g‘isht devorga 80 mm mineral paxta (λ = 0,040) '
                                         'qo‘shilganda umumiy issiqlik yo‘qotishi taxminan necha '
                                         'barobar kamayadi?'},
                 'options_i18n': {'uz': ['1,5 barobar', '2 barobar', '4 barobar', '10 barobar'],
                                  'ru': ['1,5 barobar', '2 barobar', '4 barobar', '10 barobar'],
                                  'en': ['1,5 barobar', '2 barobar', '4 barobar', '10 barobar']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'R1 = 0,655 va R2 = 2,000 → R_um = 2,655 m²·K/W; 2,655 '
                                            '/ 0,655 ≈ 4,05 barobar kamayadi.',
                                      'ru': 'R1 = 0,655 va R2 = 2,000 → R_um = 2,655 m²·K/W; 2,655 '
                                            '/ 0,655 ≈ 4,05 barobar kamayadi.',
                                      'en': 'R1 = 0,655 va R2 = 2,000 → R_um = 2,655 m²·K/W; 2,655 '
                                            '/ 0,655 ≈ 4,05 barobar kamayadi.'}}]},
 {'order_index': 6,
  'title_i18n': {'uz': '6-dars. Konveksiya, nurlanish va murakkab issiqlik almashinuvi',
                 'ru': 'Урок 6. Конвекция, излучение и сложный теплообмен',
                 'en': 'Lesson 6. Convection, Radiation & Overall Heat Transfer'},
  'content_i18n': {'uz': 'Konveksiya, nurlanish va murakkab issiqlik almashinuvi Dars maqsadi: '
                         'Nyuton–Rixman va Stefan–Bolsman qonunlarini bilish, o‘xshashlik '
                         'sonlarining (Re, Pr, Nu) fizik ma’nosini sodda tilda tushunish hamda '
                         'umumiy issiqlik uzatish koeffitsiyenti (k) ni hisoblash.\n'
                         '\n'
                         '## 6.1. Konvektiv issiqlik almashinuvi (Nyuton–Rixman qonuni)\n'
                         '\n'
                         'Qattiq devor yuzasi (masalan, isitish radiatori, qozon quvuri yoki bino '
                         'devori) bilan uning yonidan oqib o‘tayotgan suyuqlik yoki gaz '
                         'o‘rtasidagi issiqlik almashinuvi issiqlik berish (konveksiya) deyiladi. '
                         'Mixeyev darsligining 2–4-boblarida ko‘rsatilganidek, bu jarayonning '
                         'jadalligi issiqlik berish koeffitsiyenti (α, W/(m²·K)) bilan '
                         'baholanadi.\n'
                         '\n'
                         '### 6.1-formula. Nyuton–Rixman qonuni\n'
                         '\n'
                         '𝑞= 𝛼· ( 𝑡dev −𝑡suy ) 𝑄= 𝛼· 𝐹· Δ 𝑡 bu yerda: α — issiqlik berish '
                         'koeffitsiyenti (W/(m²·K)); tdev — devor sirti harorati (°C); tsuy — '
                         'suyuqlik/gaz harorati (°C); F — issiqlik almashish yuzasi (m²). '
                         'Konveksiya ikki turga bo‘linadi: tabiiy (erkin) konveksiya — issiq havo '
                         'yengillashib o‘z- o‘zidan yuqoriga ko‘tariladi (radiator, bino '
                         'devorlari); majburiy konveksiya — suyuqlik yoki gaz nasos yoxud '
                         'ventilyator yordamida majburan haydaladi (quvurlar, issiqlik '
                         'almashtirgichlar). Majburiy konveksiyada oqim tezligi yuqori bo‘lgani '
                         'uchun α qiymati o‘nlab barobar katta bo‘ladi! Issiqlik almashinuv '
                         'sharoiti α, W/(m²·K) Amaliy izoh Xona ichki devori (tabiiy havo + '
                         'nurlanish) 8,7 ShNQ / Malyavina hisobiy qiymati Bino tashqi devori '
                         '(qishki shamol ta’sirida) 23,0 ShNQ / Malyavina hisobiy qiymati '
                         'Quvurlarda majburiy havo/gaz oqimi 15 – 150 Qozon tutun gazlari, havo '
                         'isitgichlar Quvurlarda majburiy suv oqimi 1 000 – 10 000 Issiqlik '
                         'almashtirgichlar, qozon ekonomayzeri Suvning qaynashi va bug‘ning '
                         'kondensatsiyasi 4 000 – 20 000 Eng jadal issiqlik almashinuv (qozon va '
                         'kondensator)\n'
                         '\n'
                         '![6.1-rasm. Umumiy issiqlik uzatish (k) va 3 mm quyqaning termik '
                         "qarshilikka ta'siri](/lessons/thermal/dars06_rasm01.png)\n"
                         '\n'
                         '## 6.2. O‘xshashlik sonlari (Re, Pr, Nu) — oddiy ma’nosi\n'
                         '\n'
                         'Mixeyev va Krasnoshchekov darsliklarida konvektiv α ni topish uchun '
                         'uchta o‘lchamsiz son (o‘xshashlik mezonlari) ko‘p uchraydi. Ularni '
                         'murakkab formula sifatida emas, oddiy fizik ko‘rsatkich\n'
                         '\n'
                         'sifatida eslab qoling: Reynolds soni (Re = w·d / ν): Oqimning tinch '
                         '(laminar, Re < 2300) yoki girdobli (turbulent, Re > 10 000) ekanini '
                         'ko‘rsatadi. Turbulent oqimda suyuqlik yaxshi aralashadi va issiqlik '
                         'uzatish keskin kuchayadi. Prandtl soni (Pr): Suyuqlikning o‘z fizik '
                         'xossalarini (qovushqoqlik va issiqlik o‘tkazuvchanlik nisbatini) '
                         'tavsiflaydi (havo uchun Pr ≈ 0,7, suv uchun haroratga qarab Pr ≈ 2–7). '
                         'Nusselt soni (Nu = α·d / λ): Konvektiv issiqlik almashinuvi jadalligini '
                         'ko‘rsatadi. Muhandis avval Re va Pr orqali Nu ni topadi, so‘ngra undan α '
                         '= Nu·λ / d ni hisoblab chiqaradi.\n'
                         '\n'
                         '## 6.3. Issiqlik nurlanishi (Stefan–Bolsman qonuni)\n'
                         '\n'
                         'Harorati absolyut noldan yuqori bo‘lgan har qanday jism atrofiga '
                         'issiqlik nurlari tarqatadi. Nurlanish quvvati haroratning to‘rtinchi '
                         'darajasiga (T⁴) proporsionaldir! Shu sababli past haroratlarda (20–60 '
                         '°C) nurlanish uncha sezilmasa-da, qozon o‘txonasida (1200–1600 °C) '
                         'issiqlikning 80–90 foizi aynan nurlanish orqali uzatiladi.\n'
                         '\n'
                         '### 6.2-formula. Real jism uchun Stefan–Bolsman qonuni\n'
                         '\n'
                         '𝑞= 𝜀· 𝜎0 · 𝑇4 = 𝜀· 5,67 · ( 𝑇 100) bu yerda: ε — jismning qoralik '
                         'darajasi (0 dan 1 gacha; g‘isht/bo‘yoq ≈ 0,90–0,94; yaltiroq alyuminiy '
                         'folga ≈ 0,05–0,10); σ0 = 5,67·10⁻⁸ W/(m²·K⁴) — Stefan–Bolsman doimiysi; '
                         'T — absolyut harorat (K).\n'
                         '\n'
                         '## 6.4. Umumiy issiqlik uzatish koeffitsiyenti (k)\n'
                         '\n'
                         'Real qurilmalarda (bino devori, radiator, issiqlik almashtirgich) '
                         'issiqlik bir suyuqlikdan devorga (konveksiya α1), devor ichidan '
                         '(issiqlik o‘tkazuvchanlik δ/λ) va devordan ikkinchi suyuqlikka '
                         '(konveksiya α2) ketma-ket o‘tadi. Bu yaxlit jarayon issiqlik uzatish '
                         'deyiladi va uning bosh ko‘rsatkichi — issiqlik uzatish koeffitsiyenti '
                         '(k, W/(m²·K)).\n'
                         '\n'
                         '### 6.3-formula. Tekis devor orqali umumiy issiqlik uzatish (asosiy '
                         'formula)\n'
                         '\n'
                         '𝑅0 = 1 𝛼1 + ∑𝛿𝑖 𝜆𝑖 + 1 𝛼2 𝑘= 1 𝑅0 𝑄= 𝑘· 𝐹· (𝑡f1 −𝑡f2) bu yerda: R0 — '
                         'umumiy issiqlik uzatish qarshiligi (m²·K/W); k — issiqlik uzatish '
                         'koeffitsiyenti (W/(m²·K)); tf1 va tf2 — issiq va sovuq muhit haroratlari '
                         '(°C).\n'
                         '\n'
                         '## 6.1-amaliy masala. Qozon quvuridagi quyqaning (nakip) zarari\n'
                         '\n'
                         '> **Sharti:** Qalinligi δp = 4 mm (0,004 m) po‘lat devor (λp = 45 '
                         'W/(m·K)) bir tomondan issiq gazlar (α1 = 60 W/(m²·K)), ikkinchi tomondan '
                         'qaynayotgan suv (α2 = 5000 W/(m²·K)) bilan yuviladi. 1)\n'
                         '>\n'
                         '> Toza devor uchun k1 ni; 2) Suv tomonida bor-yo‘g‘i 3 mm quyqa (λq = '
                         '1,0 W/(m·K)) yig‘ilganda k2 ni toping. Yechish:\n'
                         '>\n'
                         '> 1. Toza devor qarshiligi: R01 = 1/60 + 0,004/45 + 1/5000 = 0,01667 + '
                         '0,00009 + 0,00020 =\n'
                         '>\n'
                         '> 0,01696 m²·K/W → k1 = 1 / 0,01696 = 59,0 W/(m²·K).\n'
                         '>\n'
                         '> 2. 3 mm quyqaning qarshiligi: Rq = 0,003 / 1,0 = 0,00300 m²·K/W '
                         '(po‘lat devor qarshiligidan 33\n'
                         '>\n'
                         '> marta katta!).\n'
                         '>\n'
                         '> 3. Quyqa bilan umumiy qarshilik: R02 = 0,01696 + 0,00300 = 0,01996 '
                         'm²·K/W → k2 = 1 /\n'
                         '>\n'
                         '> 0,01996 = 50,1 W/(m²·K).\n'
                         '\n'
                         '**Xulosa:** 3 mm quyqa issiqlik uzatishni 15 % pasaytirdi; gaz '
                         'tomonidagi kichik α1 esa umumiy k ni cheklab turgan asosiy omildir!\n'
                         '\n'
                         '## 6.2-amaliy masala. Quvur sirtidan nurlanish orqali issiqlik '
                         'yo‘qotishni\n'
                         '\n'
                         '> kamaytirish Sharti: Yuzasi F = 10 m² bo‘lgan issiq metall sirtning '
                         'harorati t = 127 °C (T = 400 K). 1) Sirt oddiy qora bo‘yoq bilan '
                         'bo‘yalgan (ε1 = 0,90); 2) Sirt yaltiroq alyuminiy folga bilan qoplangan '
                         '(ε2 = 0,10). Har ikki holda nurlanish quvvatini solishtiring '
                         '(Stefan–Bolsman qonuni). Yechish:\n'
                         '>\n'
                         '> 1. (T / 100)⁴ = (400 / 100)⁴ = 4⁴ = 256.\n'
                         '>\n'
                         '> 2. Qora sirt nurlanishi: q1 = 0,90 · 5,67 · 256 = 1 306 W/m² → 10 m² '
                         'da 13,06 kW.\n'
                         '>\n'
                         '> 3. Alyuminiy folga bilan: q2 = 0,10 · 5,67 · 256 = 145 W/m² → 10 m² da '
                         '1,45 kW.\n'
                         '\n'
                         '**Xulosa:** Yaltiroq alyuminiy qoplama nurlanish yo‘qotishini 9 barobar '
                         'kamaytiradi! 6-dars bo‘yicha esda tuting Umumiy issiqlik uzatish '
                         'koeffitsiyenti k har doim eng kichik α dan kichik bo‘ladi — '
                         'samaradorlikni oshirish uchun aynan eng sust tomondagi α ni (masalan, '
                         'qovurg‘alash orqali) kuchaytirish kerak. Nurlanish T⁴ ga proporsional '
                         'bo‘lgani uchun yuqori haroratli qozon o‘txonalarida hal qiluvchi rol '
                         'o‘ynaydi. Qattiq quyqa qatlami (λ ≈ 1 W/(m·K)) qozon samaradorligini '
                         'keskin tushiradi va devor qizishiga olib keladi. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Agar α1 = 50 W/(m²·K) va α2 = 5000 W/(m²·K) bo‘lsa, k ni oshirish '
                         'uchun qaysi tomonni kuchaytirish\n'
                         '\n'
                         'foydali?\n'
                         '\n'
                         '2. Reynolds soni Re nimani bildiradi va qaysi oqimda issiqlik yaxshiroq '
                         'uzatiladi?\n'
                         '\n'
                         '3. Nega issiq quvurlar usti yaltiroq alyuminiy folga bilan qoplanadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\alpha \\cdot (t_{\\text{dev}} - t_{\\text{suy}}), \\qquad q = '
                         '\\varepsilon \\cdot \\sigma_0 \\cdot T^4 = \\varepsilon \\cdot 5{,}67 '
                         '\\cdot \\left(\\frac{T}{100}\\right)^4\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'R_0 = \\frac{1}{\\alpha_1} + \\sum \\frac{\\delta_i}{\\lambda_i} + '
                         '\\frac{1}{\\alpha_2}, \\qquad k = \\frac{1}{R_0}, \\qquad Q = k \\cdot F '
                         '\\cdot (t_{f1} - t_{f2})\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '23–26-sahifalar.*',
                   'ru': 'Konveksiya, nurlanish va murakkab issiqlik almashinuvi Dars maqsadi: '
                         'Nyuton–Rixman va Stefan–Bolsman qonunlarini bilish, o‘xshashlik '
                         'sonlarining (Re, Pr, Nu) fizik ma’nosini sodda tilda tushunish hamda '
                         'umumiy issiqlik uzatish koeffitsiyenti (k) ni hisoblash.\n'
                         '\n'
                         '## 6.1. Konvektiv issiqlik almashinuvi (Nyuton–Rixman qonuni)\n'
                         '\n'
                         'Qattiq devor yuzasi (masalan, isitish radiatori, qozon quvuri yoki bino '
                         'devori) bilan uning yonidan oqib o‘tayotgan suyuqlik yoki gaz '
                         'o‘rtasidagi issiqlik almashinuvi issiqlik berish (konveksiya) deyiladi. '
                         'Mixeyev darsligining 2–4-boblarida ko‘rsatilganidek, bu jarayonning '
                         'jadalligi issiqlik berish koeffitsiyenti (α, W/(m²·K)) bilan '
                         'baholanadi.\n'
                         '\n'
                         '### 6.1-formula. Nyuton–Rixman qonuni\n'
                         '\n'
                         '𝑞= 𝛼· ( 𝑡dev −𝑡suy ) 𝑄= 𝛼· 𝐹· Δ 𝑡 bu yerda: α — issiqlik berish '
                         'koeffitsiyenti (W/(m²·K)); tdev — devor sirti harorati (°C); tsuy — '
                         'suyuqlik/gaz harorati (°C); F — issiqlik almashish yuzasi (m²). '
                         'Konveksiya ikki turga bo‘linadi: tabiiy (erkin) konveksiya — issiq havo '
                         'yengillashib o‘z- o‘zidan yuqoriga ko‘tariladi (radiator, bino '
                         'devorlari); majburiy konveksiya — suyuqlik yoki gaz nasos yoxud '
                         'ventilyator yordamida majburan haydaladi (quvurlar, issiqlik '
                         'almashtirgichlar). Majburiy konveksiyada oqim tezligi yuqori bo‘lgani '
                         'uchun α qiymati o‘nlab barobar katta bo‘ladi! Issiqlik almashinuv '
                         'sharoiti α, W/(m²·K) Amaliy izoh Xona ichki devori (tabiiy havo + '
                         'nurlanish) 8,7 ShNQ / Malyavina hisobiy qiymati Bino tashqi devori '
                         '(qishki shamol ta’sirida) 23,0 ShNQ / Malyavina hisobiy qiymati '
                         'Quvurlarda majburiy havo/gaz oqimi 15 – 150 Qozon tutun gazlari, havo '
                         'isitgichlar Quvurlarda majburiy suv oqimi 1 000 – 10 000 Issiqlik '
                         'almashtirgichlar, qozon ekonomayzeri Suvning qaynashi va bug‘ning '
                         'kondensatsiyasi 4 000 – 20 000 Eng jadal issiqlik almashinuv (qozon va '
                         'kondensator)\n'
                         '\n'
                         '![6.1-rasm. Umumiy issiqlik uzatish (k) va 3 mm quyqaning termik '
                         "qarshilikka ta'siri](/lessons/thermal/dars06_rasm01.png)\n"
                         '\n'
                         '## 6.2. O‘xshashlik sonlari (Re, Pr, Nu) — oddiy ma’nosi\n'
                         '\n'
                         'Mixeyev va Krasnoshchekov darsliklarida konvektiv α ni topish uchun '
                         'uchta o‘lchamsiz son (o‘xshashlik mezonlari) ko‘p uchraydi. Ularni '
                         'murakkab formula sifatida emas, oddiy fizik ko‘rsatkich\n'
                         '\n'
                         'sifatida eslab qoling: Reynolds soni (Re = w·d / ν): Oqimning tinch '
                         '(laminar, Re < 2300) yoki girdobli (turbulent, Re > 10 000) ekanini '
                         'ko‘rsatadi. Turbulent oqimda suyuqlik yaxshi aralashadi va issiqlik '
                         'uzatish keskin kuchayadi. Prandtl soni (Pr): Suyuqlikning o‘z fizik '
                         'xossalarini (qovushqoqlik va issiqlik o‘tkazuvchanlik nisbatini) '
                         'tavsiflaydi (havo uchun Pr ≈ 0,7, suv uchun haroratga qarab Pr ≈ 2–7). '
                         'Nusselt soni (Nu = α·d / λ): Konvektiv issiqlik almashinuvi jadalligini '
                         'ko‘rsatadi. Muhandis avval Re va Pr orqali Nu ni topadi, so‘ngra undan α '
                         '= Nu·λ / d ni hisoblab chiqaradi.\n'
                         '\n'
                         '## 6.3. Issiqlik nurlanishi (Stefan–Bolsman qonuni)\n'
                         '\n'
                         'Harorati absolyut noldan yuqori bo‘lgan har qanday jism atrofiga '
                         'issiqlik nurlari tarqatadi. Nurlanish quvvati haroratning to‘rtinchi '
                         'darajasiga (T⁴) proporsionaldir! Shu sababli past haroratlarda (20–60 '
                         '°C) nurlanish uncha sezilmasa-da, qozon o‘txonasida (1200–1600 °C) '
                         'issiqlikning 80–90 foizi aynan nurlanish orqali uzatiladi.\n'
                         '\n'
                         '### 6.2-formula. Real jism uchun Stefan–Bolsman qonuni\n'
                         '\n'
                         '𝑞= 𝜀· 𝜎0 · 𝑇4 = 𝜀· 5,67 · ( 𝑇 100) bu yerda: ε — jismning qoralik '
                         'darajasi (0 dan 1 gacha; g‘isht/bo‘yoq ≈ 0,90–0,94; yaltiroq alyuminiy '
                         'folga ≈ 0,05–0,10); σ0 = 5,67·10⁻⁸ W/(m²·K⁴) — Stefan–Bolsman doimiysi; '
                         'T — absolyut harorat (K).\n'
                         '\n'
                         '## 6.4. Umumiy issiqlik uzatish koeffitsiyenti (k)\n'
                         '\n'
                         'Real qurilmalarda (bino devori, radiator, issiqlik almashtirgich) '
                         'issiqlik bir suyuqlikdan devorga (konveksiya α1), devor ichidan '
                         '(issiqlik o‘tkazuvchanlik δ/λ) va devordan ikkinchi suyuqlikka '
                         '(konveksiya α2) ketma-ket o‘tadi. Bu yaxlit jarayon issiqlik uzatish '
                         'deyiladi va uning bosh ko‘rsatkichi — issiqlik uzatish koeffitsiyenti '
                         '(k, W/(m²·K)).\n'
                         '\n'
                         '### 6.3-formula. Tekis devor orqali umumiy issiqlik uzatish (asosiy '
                         'formula)\n'
                         '\n'
                         '𝑅0 = 1 𝛼1 + ∑𝛿𝑖 𝜆𝑖 + 1 𝛼2 𝑘= 1 𝑅0 𝑄= 𝑘· 𝐹· (𝑡f1 −𝑡f2) bu yerda: R0 — '
                         'umumiy issiqlik uzatish qarshiligi (m²·K/W); k — issiqlik uzatish '
                         'koeffitsiyenti (W/(m²·K)); tf1 va tf2 — issiq va sovuq muhit haroratlari '
                         '(°C).\n'
                         '\n'
                         '## 6.1-amaliy masala. Qozon quvuridagi quyqaning (nakip) zarari\n'
                         '\n'
                         '> **Sharti:** Qalinligi δp = 4 mm (0,004 m) po‘lat devor (λp = 45 '
                         'W/(m·K)) bir tomondan issiq gazlar (α1 = 60 W/(m²·K)), ikkinchi tomondan '
                         'qaynayotgan suv (α2 = 5000 W/(m²·K)) bilan yuviladi. 1)\n'
                         '>\n'
                         '> Toza devor uchun k1 ni; 2) Suv tomonida bor-yo‘g‘i 3 mm quyqa (λq = '
                         '1,0 W/(m·K)) yig‘ilganda k2 ni toping. Yechish:\n'
                         '>\n'
                         '> 1. Toza devor qarshiligi: R01 = 1/60 + 0,004/45 + 1/5000 = 0,01667 + '
                         '0,00009 + 0,00020 =\n'
                         '>\n'
                         '> 0,01696 m²·K/W → k1 = 1 / 0,01696 = 59,0 W/(m²·K).\n'
                         '>\n'
                         '> 2. 3 mm quyqaning qarshiligi: Rq = 0,003 / 1,0 = 0,00300 m²·K/W '
                         '(po‘lat devor qarshiligidan 33\n'
                         '>\n'
                         '> marta katta!).\n'
                         '>\n'
                         '> 3. Quyqa bilan umumiy qarshilik: R02 = 0,01696 + 0,00300 = 0,01996 '
                         'm²·K/W → k2 = 1 /\n'
                         '>\n'
                         '> 0,01996 = 50,1 W/(m²·K).\n'
                         '\n'
                         '**Xulosa:** 3 mm quyqa issiqlik uzatishni 15 % pasaytirdi; gaz '
                         'tomonidagi kichik α1 esa umumiy k ni cheklab turgan asosiy omildir!\n'
                         '\n'
                         '## 6.2-amaliy masala. Quvur sirtidan nurlanish orqali issiqlik '
                         'yo‘qotishni\n'
                         '\n'
                         '> kamaytirish Sharti: Yuzasi F = 10 m² bo‘lgan issiq metall sirtning '
                         'harorati t = 127 °C (T = 400 K). 1) Sirt oddiy qora bo‘yoq bilan '
                         'bo‘yalgan (ε1 = 0,90); 2) Sirt yaltiroq alyuminiy folga bilan qoplangan '
                         '(ε2 = 0,10). Har ikki holda nurlanish quvvatini solishtiring '
                         '(Stefan–Bolsman qonuni). Yechish:\n'
                         '>\n'
                         '> 1. (T / 100)⁴ = (400 / 100)⁴ = 4⁴ = 256.\n'
                         '>\n'
                         '> 2. Qora sirt nurlanishi: q1 = 0,90 · 5,67 · 256 = 1 306 W/m² → 10 m² '
                         'da 13,06 kW.\n'
                         '>\n'
                         '> 3. Alyuminiy folga bilan: q2 = 0,10 · 5,67 · 256 = 145 W/m² → 10 m² da '
                         '1,45 kW.\n'
                         '\n'
                         '**Xulosa:** Yaltiroq alyuminiy qoplama nurlanish yo‘qotishini 9 barobar '
                         'kamaytiradi! 6-dars bo‘yicha esda tuting Umumiy issiqlik uzatish '
                         'koeffitsiyenti k har doim eng kichik α dan kichik bo‘ladi — '
                         'samaradorlikni oshirish uchun aynan eng sust tomondagi α ni (masalan, '
                         'qovurg‘alash orqali) kuchaytirish kerak. Nurlanish T⁴ ga proporsional '
                         'bo‘lgani uchun yuqori haroratli qozon o‘txonalarida hal qiluvchi rol '
                         'o‘ynaydi. Qattiq quyqa qatlami (λ ≈ 1 W/(m·K)) qozon samaradorligini '
                         'keskin tushiradi va devor qizishiga olib keladi. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Agar α1 = 50 W/(m²·K) va α2 = 5000 W/(m²·K) bo‘lsa, k ni oshirish '
                         'uchun qaysi tomonni kuchaytirish\n'
                         '\n'
                         'foydali?\n'
                         '\n'
                         '2. Reynolds soni Re nimani bildiradi va qaysi oqimda issiqlik yaxshiroq '
                         'uzatiladi?\n'
                         '\n'
                         '3. Nega issiq quvurlar usti yaltiroq alyuminiy folga bilan qoplanadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\alpha \\cdot (t_{\\text{dev}} - t_{\\text{suy}}), \\qquad q = '
                         '\\varepsilon \\cdot \\sigma_0 \\cdot T^4 = \\varepsilon \\cdot 5{,}67 '
                         '\\cdot \\left(\\frac{T}{100}\\right)^4\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'R_0 = \\frac{1}{\\alpha_1} + \\sum \\frac{\\delta_i}{\\lambda_i} + '
                         '\\frac{1}{\\alpha_2}, \\qquad k = \\frac{1}{R_0}, \\qquad Q = k \\cdot F '
                         '\\cdot (t_{f1} - t_{f2})\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '23–26-sahifalar.*',
                   'en': 'Konveksiya, nurlanish va murakkab issiqlik almashinuvi Dars maqsadi: '
                         'Nyuton–Rixman va Stefan–Bolsman qonunlarini bilish, o‘xshashlik '
                         'sonlarining (Re, Pr, Nu) fizik ma’nosini sodda tilda tushunish hamda '
                         'umumiy issiqlik uzatish koeffitsiyenti (k) ni hisoblash.\n'
                         '\n'
                         '## 6.1. Konvektiv issiqlik almashinuvi (Nyuton–Rixman qonuni)\n'
                         '\n'
                         'Qattiq devor yuzasi (masalan, isitish radiatori, qozon quvuri yoki bino '
                         'devori) bilan uning yonidan oqib o‘tayotgan suyuqlik yoki gaz '
                         'o‘rtasidagi issiqlik almashinuvi issiqlik berish (konveksiya) deyiladi. '
                         'Mixeyev darsligining 2–4-boblarida ko‘rsatilganidek, bu jarayonning '
                         'jadalligi issiqlik berish koeffitsiyenti (α, W/(m²·K)) bilan '
                         'baholanadi.\n'
                         '\n'
                         '### 6.1-formula. Nyuton–Rixman qonuni\n'
                         '\n'
                         '𝑞= 𝛼· ( 𝑡dev −𝑡suy ) 𝑄= 𝛼· 𝐹· Δ 𝑡 bu yerda: α — issiqlik berish '
                         'koeffitsiyenti (W/(m²·K)); tdev — devor sirti harorati (°C); tsuy — '
                         'suyuqlik/gaz harorati (°C); F — issiqlik almashish yuzasi (m²). '
                         'Konveksiya ikki turga bo‘linadi: tabiiy (erkin) konveksiya — issiq havo '
                         'yengillashib o‘z- o‘zidan yuqoriga ko‘tariladi (radiator, bino '
                         'devorlari); majburiy konveksiya — suyuqlik yoki gaz nasos yoxud '
                         'ventilyator yordamida majburan haydaladi (quvurlar, issiqlik '
                         'almashtirgichlar). Majburiy konveksiyada oqim tezligi yuqori bo‘lgani '
                         'uchun α qiymati o‘nlab barobar katta bo‘ladi! Issiqlik almashinuv '
                         'sharoiti α, W/(m²·K) Amaliy izoh Xona ichki devori (tabiiy havo + '
                         'nurlanish) 8,7 ShNQ / Malyavina hisobiy qiymati Bino tashqi devori '
                         '(qishki shamol ta’sirida) 23,0 ShNQ / Malyavina hisobiy qiymati '
                         'Quvurlarda majburiy havo/gaz oqimi 15 – 150 Qozon tutun gazlari, havo '
                         'isitgichlar Quvurlarda majburiy suv oqimi 1 000 – 10 000 Issiqlik '
                         'almashtirgichlar, qozon ekonomayzeri Suvning qaynashi va bug‘ning '
                         'kondensatsiyasi 4 000 – 20 000 Eng jadal issiqlik almashinuv (qozon va '
                         'kondensator)\n'
                         '\n'
                         '![6.1-rasm. Umumiy issiqlik uzatish (k) va 3 mm quyqaning termik '
                         "qarshilikka ta'siri](/lessons/thermal/dars06_rasm01.png)\n"
                         '\n'
                         '## 6.2. O‘xshashlik sonlari (Re, Pr, Nu) — oddiy ma’nosi\n'
                         '\n'
                         'Mixeyev va Krasnoshchekov darsliklarida konvektiv α ni topish uchun '
                         'uchta o‘lchamsiz son (o‘xshashlik mezonlari) ko‘p uchraydi. Ularni '
                         'murakkab formula sifatida emas, oddiy fizik ko‘rsatkich\n'
                         '\n'
                         'sifatida eslab qoling: Reynolds soni (Re = w·d / ν): Oqimning tinch '
                         '(laminar, Re < 2300) yoki girdobli (turbulent, Re > 10 000) ekanini '
                         'ko‘rsatadi. Turbulent oqimda suyuqlik yaxshi aralashadi va issiqlik '
                         'uzatish keskin kuchayadi. Prandtl soni (Pr): Suyuqlikning o‘z fizik '
                         'xossalarini (qovushqoqlik va issiqlik o‘tkazuvchanlik nisbatini) '
                         'tavsiflaydi (havo uchun Pr ≈ 0,7, suv uchun haroratga qarab Pr ≈ 2–7). '
                         'Nusselt soni (Nu = α·d / λ): Konvektiv issiqlik almashinuvi jadalligini '
                         'ko‘rsatadi. Muhandis avval Re va Pr orqali Nu ni topadi, so‘ngra undan α '
                         '= Nu·λ / d ni hisoblab chiqaradi.\n'
                         '\n'
                         '## 6.3. Issiqlik nurlanishi (Stefan–Bolsman qonuni)\n'
                         '\n'
                         'Harorati absolyut noldan yuqori bo‘lgan har qanday jism atrofiga '
                         'issiqlik nurlari tarqatadi. Nurlanish quvvati haroratning to‘rtinchi '
                         'darajasiga (T⁴) proporsionaldir! Shu sababli past haroratlarda (20–60 '
                         '°C) nurlanish uncha sezilmasa-da, qozon o‘txonasida (1200–1600 °C) '
                         'issiqlikning 80–90 foizi aynan nurlanish orqali uzatiladi.\n'
                         '\n'
                         '### 6.2-formula. Real jism uchun Stefan–Bolsman qonuni\n'
                         '\n'
                         '𝑞= 𝜀· 𝜎0 · 𝑇4 = 𝜀· 5,67 · ( 𝑇 100) bu yerda: ε — jismning qoralik '
                         'darajasi (0 dan 1 gacha; g‘isht/bo‘yoq ≈ 0,90–0,94; yaltiroq alyuminiy '
                         'folga ≈ 0,05–0,10); σ0 = 5,67·10⁻⁸ W/(m²·K⁴) — Stefan–Bolsman doimiysi; '
                         'T — absolyut harorat (K).\n'
                         '\n'
                         '## 6.4. Umumiy issiqlik uzatish koeffitsiyenti (k)\n'
                         '\n'
                         'Real qurilmalarda (bino devori, radiator, issiqlik almashtirgich) '
                         'issiqlik bir suyuqlikdan devorga (konveksiya α1), devor ichidan '
                         '(issiqlik o‘tkazuvchanlik δ/λ) va devordan ikkinchi suyuqlikka '
                         '(konveksiya α2) ketma-ket o‘tadi. Bu yaxlit jarayon issiqlik uzatish '
                         'deyiladi va uning bosh ko‘rsatkichi — issiqlik uzatish koeffitsiyenti '
                         '(k, W/(m²·K)).\n'
                         '\n'
                         '### 6.3-formula. Tekis devor orqali umumiy issiqlik uzatish (asosiy '
                         'formula)\n'
                         '\n'
                         '𝑅0 = 1 𝛼1 + ∑𝛿𝑖 𝜆𝑖 + 1 𝛼2 𝑘= 1 𝑅0 𝑄= 𝑘· 𝐹· (𝑡f1 −𝑡f2) bu yerda: R0 — '
                         'umumiy issiqlik uzatish qarshiligi (m²·K/W); k — issiqlik uzatish '
                         'koeffitsiyenti (W/(m²·K)); tf1 va tf2 — issiq va sovuq muhit haroratlari '
                         '(°C).\n'
                         '\n'
                         '## 6.1-amaliy masala. Qozon quvuridagi quyqaning (nakip) zarari\n'
                         '\n'
                         '> **Sharti:** Qalinligi δp = 4 mm (0,004 m) po‘lat devor (λp = 45 '
                         'W/(m·K)) bir tomondan issiq gazlar (α1 = 60 W/(m²·K)), ikkinchi tomondan '
                         'qaynayotgan suv (α2 = 5000 W/(m²·K)) bilan yuviladi. 1)\n'
                         '>\n'
                         '> Toza devor uchun k1 ni; 2) Suv tomonida bor-yo‘g‘i 3 mm quyqa (λq = '
                         '1,0 W/(m·K)) yig‘ilganda k2 ni toping. Yechish:\n'
                         '>\n'
                         '> 1. Toza devor qarshiligi: R01 = 1/60 + 0,004/45 + 1/5000 = 0,01667 + '
                         '0,00009 + 0,00020 =\n'
                         '>\n'
                         '> 0,01696 m²·K/W → k1 = 1 / 0,01696 = 59,0 W/(m²·K).\n'
                         '>\n'
                         '> 2. 3 mm quyqaning qarshiligi: Rq = 0,003 / 1,0 = 0,00300 m²·K/W '
                         '(po‘lat devor qarshiligidan 33\n'
                         '>\n'
                         '> marta katta!).\n'
                         '>\n'
                         '> 3. Quyqa bilan umumiy qarshilik: R02 = 0,01696 + 0,00300 = 0,01996 '
                         'm²·K/W → k2 = 1 /\n'
                         '>\n'
                         '> 0,01996 = 50,1 W/(m²·K).\n'
                         '\n'
                         '**Xulosa:** 3 mm quyqa issiqlik uzatishni 15 % pasaytirdi; gaz '
                         'tomonidagi kichik α1 esa umumiy k ni cheklab turgan asosiy omildir!\n'
                         '\n'
                         '## 6.2-amaliy masala. Quvur sirtidan nurlanish orqali issiqlik '
                         'yo‘qotishni\n'
                         '\n'
                         '> kamaytirish Sharti: Yuzasi F = 10 m² bo‘lgan issiq metall sirtning '
                         'harorati t = 127 °C (T = 400 K). 1) Sirt oddiy qora bo‘yoq bilan '
                         'bo‘yalgan (ε1 = 0,90); 2) Sirt yaltiroq alyuminiy folga bilan qoplangan '
                         '(ε2 = 0,10). Har ikki holda nurlanish quvvatini solishtiring '
                         '(Stefan–Bolsman qonuni). Yechish:\n'
                         '>\n'
                         '> 1. (T / 100)⁴ = (400 / 100)⁴ = 4⁴ = 256.\n'
                         '>\n'
                         '> 2. Qora sirt nurlanishi: q1 = 0,90 · 5,67 · 256 = 1 306 W/m² → 10 m² '
                         'da 13,06 kW.\n'
                         '>\n'
                         '> 3. Alyuminiy folga bilan: q2 = 0,10 · 5,67 · 256 = 145 W/m² → 10 m² da '
                         '1,45 kW.\n'
                         '\n'
                         '**Xulosa:** Yaltiroq alyuminiy qoplama nurlanish yo‘qotishini 9 barobar '
                         'kamaytiradi! 6-dars bo‘yicha esda tuting Umumiy issiqlik uzatish '
                         'koeffitsiyenti k har doim eng kichik α dan kichik bo‘ladi — '
                         'samaradorlikni oshirish uchun aynan eng sust tomondagi α ni (masalan, '
                         'qovurg‘alash orqali) kuchaytirish kerak. Nurlanish T⁴ ga proporsional '
                         'bo‘lgani uchun yuqori haroratli qozon o‘txonalarida hal qiluvchi rol '
                         'o‘ynaydi. Qattiq quyqa qatlami (λ ≈ 1 W/(m·K)) qozon samaradorligini '
                         'keskin tushiradi va devor qizishiga olib keladi. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Agar α1 = 50 W/(m²·K) va α2 = 5000 W/(m²·K) bo‘lsa, k ni oshirish '
                         'uchun qaysi tomonni kuchaytirish\n'
                         '\n'
                         'foydali?\n'
                         '\n'
                         '2. Reynolds soni Re nimani bildiradi va qaysi oqimda issiqlik yaxshiroq '
                         'uzatiladi?\n'
                         '\n'
                         '3. Nega issiq quvurlar usti yaltiroq alyuminiy folga bilan qoplanadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'q = \\alpha \\cdot (t_{\\text{dev}} - t_{\\text{suy}}), \\qquad q = '
                         '\\varepsilon \\cdot \\sigma_0 \\cdot T^4 = \\varepsilon \\cdot 5{,}67 '
                         '\\cdot \\left(\\frac{T}{100}\\right)^4\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'R_0 = \\frac{1}{\\alpha_1} + \\sum \\frac{\\delta_i}{\\lambda_i} + '
                         '\\frac{1}{\\alpha_2}, \\qquad k = \\frac{1}{R_0}, \\qquad Q = k \\cdot F '
                         '\\cdot (t_{f1} - t_{f2})\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '23–26-sahifalar.*'},
  'formulas': [{'symbol': 'q (konv)',
                'expression': 'q = α · (t_dev − t_suy)',
                'unit': 'W/m²',
                'description_i18n': {'uz': 'Nyuton–Rixman konveksiya qonuni',
                                     'ru': 'Nyuton–Rixman konveksiya qonuni',
                                     'en': 'Nyuton–Rixman konveksiya qonuni'}},
               {'symbol': 'q (nurl)',
                'expression': 'q = ε · 5,67 · (T / 100)⁴',
                'unit': 'W/m²',
                'description_i18n': {'uz': 'Stefan–Bolsman nurlanish qonuni',
                                     'ru': 'Stefan–Bolsman nurlanish qonuni',
                                     'en': 'Stefan–Bolsman nurlanish qonuni'}},
               {'symbol': 'R_0, k',
                'expression': 'R_0 = 1/α_1 + Σ(δ_i/λ_i) + 1/α_2 ; k = 1 / R_0',
                'unit': 'W/(m²·K)',
                'description_i18n': {'uz': 'Umumiy issiqlik uzatish qarshiligi va koeffitsiyenti',
                                     'ru': 'Umumiy issiqlik uzatish qarshiligi va koeffitsiyenti',
                                     'en': 'Umumiy issiqlik uzatish qarshiligi va '
                                           'koeffitsiyenti'}}],
  'quiz_data': [{'id': 'th6_q1',
                 'question_i18n': {'uz': 'Agar α1 = 50 W/(m²·K) (gaz) va α2 = 5000 W/(m²·K) (suv) '
                                         'bo‘lsa, umumiy k ni oshirish uchun qaysi tomonni '
                                         'kuchaytirish foydali?',
                                   'ru': 'Agar α1 = 50 W/(m²·K) (gaz) va α2 = 5000 W/(m²·K) (suv) '
                                         'bo‘lsa, umumiy k ni oshirish uchun qaysi tomonni '
                                         'kuchaytirish foydali?',
                                   'en': 'Agar α1 = 50 W/(m²·K) (gaz) va α2 = 5000 W/(m²·K) (suv) '
                                         'bo‘lsa, umumiy k ni oshirish uchun qaysi tomonni '
                                         'kuchaytirish foydali?'},
                 'options_i18n': {'uz': ['Suv tomonini (α2)',
                                         'Gaz tomonini (α1)',
                                         'Po‘lat devor qalinligini oshirish',
                                         'Har ikkisining ahamiyati bir xil'],
                                  'ru': ['Suv tomonini (α2)',
                                         'Gaz tomonini (α1)',
                                         'Po‘lat devor qalinligini oshirish',
                                         'Har ikkisining ahamiyati bir xil'],
                                  'en': ['Suv tomonini (α2)',
                                         'Gaz tomonini (α1)',
                                         'Po‘lat devor qalinligini oshirish',
                                         'Har ikkisining ahamiyati bir xil']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'k doim eng kichik α bilan cheklanadi; 1/50 qarshiligi '
                                            '1/5000 dan 100 barobar katta, shuning uchun gaz '
                                            'tomonini kuchaytirish (qovurg‘alash) zarur.',
                                      'ru': 'k doim eng kichik α bilan cheklanadi; 1/50 qarshiligi '
                                            '1/5000 dan 100 barobar katta, shuning uchun gaz '
                                            'tomonini kuchaytirish (qovurg‘alash) zarur.',
                                      'en': 'k doim eng kichik α bilan cheklanadi; 1/50 qarshiligi '
                                            '1/5000 dan 100 barobar katta, shuning uchun gaz '
                                            'tomonini kuchaytirish (qovurg‘alash) zarur.'}},
                {'id': 'th6_q2',
                 'question_i18n': {'uz': 'ShNQ va Malyavina bo‘yicha bino ichki va tashqi '
                                         'devorlari uchun standart α qiymatlari qanday?',
                                   'ru': 'ShNQ va Malyavina bo‘yicha bino ichki va tashqi '
                                         'devorlari uchun standart α qiymatlari qanday?',
                                   'en': 'ShNQ va Malyavina bo‘yicha bino ichki va tashqi '
                                         'devorlari uchun standart α qiymatlari qanday?'},
                 'options_i18n': {'uz': ['Ichki 23,0; tashqi 8,7 W/(m²·K)',
                                         'Ichki 8,7; tashqi 23,0 W/(m²·K)',
                                         'Ikkalasi ham 10,0 W/(m²·K)',
                                         'Ichki 100; tashqi 500 W/(m²·K)'],
                                  'ru': ['Ichki 23,0; tashqi 8,7 W/(m²·K)',
                                         'Ichki 8,7; tashqi 23,0 W/(m²·K)',
                                         'Ikkalasi ham 10,0 W/(m²·K)',
                                         'Ichki 100; tashqi 500 W/(m²·K)'],
                                  'en': ['Ichki 23,0; tashqi 8,7 W/(m²·K)',
                                         'Ichki 8,7; tashqi 23,0 W/(m²·K)',
                                         'Ikkalasi ham 10,0 W/(m²·K)',
                                         'Ichki 100; tashqi 500 W/(m²·K)']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Tashqi devorda qishki shamol ta’siri tufayli α_tash = '
                                            '23,0, xona ichida esa α_ich = 8,7 W/(m²·K) olinadi.',
                                      'ru': 'Tashqi devorda qishki shamol ta’siri tufayli α_tash = '
                                            '23,0, xona ichida esa α_ich = 8,7 W/(m²·K) olinadi.',
                                      'en': 'Tashqi devorda qishki shamol ta’siri tufayli α_tash = '
                                            '23,0, xona ichida esa α_ich = 8,7 W/(m²·K) olinadi.'}},
                {'id': 'th6_q3',
                 'question_i18n': {'uz': 'Reynolds soni Re > 10 000 bo‘lganda oqim rejimi qanday '
                                         'bo‘ladi?',
                                   'ru': 'Reynolds soni Re > 10 000 bo‘lganda oqim rejimi qanday '
                                         'bo‘ladi?',
                                   'en': 'Reynolds soni Re > 10 000 bo‘lganda oqim rejimi qanday '
                                         'bo‘ladi?'},
                 'options_i18n': {'uz': ['Laminar (tinch)',
                                         'Turbulent (girdobli, issiqlik uzatish kuchli)',
                                         'Harakatsiz',
                                         'Vakuum'],
                                  'ru': ['Laminar (tinch)',
                                         'Turbulent (girdobli, issiqlik uzatish kuchli)',
                                         'Harakatsiz',
                                         'Vakuum'],
                                  'en': ['Laminar (tinch)',
                                         'Turbulent (girdobli, issiqlik uzatish kuchli)',
                                         'Harakatsiz',
                                         'Vakuum']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Re < 2300 — laminar, Re > 10 000 — turbulent oqim '
                                            'bo‘lib, suyuqlik faol aralashgani uchun issiqlik '
                                            'uzatish keskin kuchayadi.',
                                      'ru': 'Re < 2300 — laminar, Re > 10 000 — turbulent oqim '
                                            'bo‘lib, suyuqlik faol aralashgani uchun issiqlik '
                                            'uzatish keskin kuchayadi.',
                                      'en': 'Re < 2300 — laminar, Re > 10 000 — turbulent oqim '
                                            'bo‘lib, suyuqlik faol aralashgani uchun issiqlik '
                                            'uzatish keskin kuchayadi.'}},
                {'id': 'th6_q4',
                 'question_i18n': {'uz': 'Issiq quvur sirti qora bo‘yoq (ε = 0,90) o‘rniga '
                                         'yaltiroq alyuminiy folga (ε = 0,10) bilan qoplansa, '
                                         'nurlanish yo‘qotishi necha barobar kamayadi?',
                                   'ru': 'Issiq quvur sirti qora bo‘yoq (ε = 0,90) o‘rniga '
                                         'yaltiroq alyuminiy folga (ε = 0,10) bilan qoplansa, '
                                         'nurlanish yo‘qotishi necha barobar kamayadi?',
                                   'en': 'Issiq quvur sirti qora bo‘yoq (ε = 0,90) o‘rniga '
                                         'yaltiroq alyuminiy folga (ε = 0,10) bilan qoplansa, '
                                         'nurlanish yo‘qotishi necha barobar kamayadi?'},
                 'options_i18n': {'uz': ['2 barobar', '4 barobar', '9 barobar', '16 barobar'],
                                  'ru': ['2 barobar', '4 barobar', '9 barobar', '16 barobar'],
                                  'en': ['2 barobar', '4 barobar', '9 barobar', '16 barobar']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Stefan–Bolsman qonunida q ~ ε, shuning uchun 0,90 / '
                                            '0,10 = 9 barobar kamayadi.',
                                      'ru': 'Stefan–Bolsman qonunida q ~ ε, shuning uchun 0,90 / '
                                            '0,10 = 9 barobar kamayadi.',
                                      'en': 'Stefan–Bolsman qonunida q ~ ε, shuning uchun 0,90 / '
                                            '0,10 = 9 barobar kamayadi.'}},
                {'id': 'th6_q5',
                 'question_i18n': {'uz': 'Qozon o‘txonasida (1200–1600 °C) issiqlikning 80–90% '
                                         'qismi qaysi usulda ekran quvurlariga uzatiladi?',
                                   'ru': 'Qozon o‘txonasida (1200–1600 °C) issiqlikning 80–90% '
                                         'qismi qaysi usulda ekran quvurlariga uzatiladi?',
                                   'en': 'Qozon o‘txonasida (1200–1600 °C) issiqlikning 80–90% '
                                         'qismi qaysi usulda ekran quvurlariga uzatiladi?'},
                 'options_i18n': {'uz': ['Konduksiya orqali',
                                         'Tabiiy konveksiya orqali',
                                         'Issiqlik nurlanishi (T⁴) orqali',
                                         'Drossellash orqali'],
                                  'ru': ['Konduksiya orqali',
                                         'Tabiiy konveksiya orqali',
                                         'Issiqlik nurlanishi (T⁴) orqali',
                                         'Drossellash orqali'],
                                  'en': ['Konduksiya orqali',
                                         'Tabiiy konveksiya orqali',
                                         'Issiqlik nurlanishi (T⁴) orqali',
                                         'Drossellash orqali']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Nurlanish T⁴ ga proporsional bo‘lgani uchun yuqori '
                                            'haroratli o‘txonada asosiy (80–90%) ulushni '
                                            'egallaydi.',
                                      'ru': 'Nurlanish T⁴ ga proporsional bo‘lgani uchun yuqori '
                                            'haroratli o‘txonada asosiy (80–90%) ulushni '
                                            'egallaydi.',
                                      'en': 'Nurlanish T⁴ ga proporsional bo‘lgani uchun yuqori '
                                            'haroratli o‘txonada asosiy (80–90%) ulushni '
                                            'egallaydi.'}}]},
 {'order_index': 7,
  'title_i18n': {'uz': '7-dars. Issiqlik almashtirish apparatlari (IAA) va ularning hisobi',
                 'ru': 'Урок 7. Теплообменные аппараты (ТОА) и их расчёт',
                 'en': 'Lesson 7. Heat Exchangers & LMTD Design'},
  'content_i18n': {'uz': 'Issiqlik almashtirish apparatlari (IAA) va ularning hisobi Dars maqsadi: '
                         'Issiqlik almashtirgichlarning asosiy turlarini bilish, to‘g‘ri va '
                         'qarama- qarshi oqim afzalligini tushunish hamda issiqlik balansi va '
                         'o‘rtacha logarifmik harorat bosimi yordamida apparat yuzasini '
                         'hisoblash.\n'
                         '\n'
                         '## 7.1. Issiqlik almashtirish apparati nima va qanday turlari bor?\n'
                         '\n'
                         'Issiqlik almashtirish apparati (IAA) — bu bir issiq muhitdan ikkinchi '
                         'sovuq muhitga issiqlik uzatuvchi qurilmadir. Uyimizdagi isitish '
                         'radiatori, avtomobil radiatori, issiq suv tayyorlaydigan plastinkali '
                         'boyler, IES kondensatori va qozon ekonomayzeri — bularning barchasi IAA '
                         'hisoblanadi. Mixeyev (7-bob) va Krasnoshchekov (12-bob) tasnifiga ko‘ra, '
                         'ular ishlash prinsipiga qarab uch guruhga bo‘linadi: Rekuperativ '
                         '(sirtli) apparatlar (eng keng tarqalgan): Issiq va sovuq muhitlar '
                         'bir-biridan qattiq metall devor (quvur yoki yupqa plastinka) bilan '
                         'ajratilgan bo‘lib, o‘zaro aralashmaydi. Misol: qobiq- quvurli va '
                         'plastinkali issiqlik almashtirgichlar. Aralashtiruvchi (kontaktli) '
                         'apparatlar: Issiq va sovuq muhitlar bevosita qo‘shilib issiqlik '
                         'almashadi. Misol: qozonxona deaeratori va IES gradirnyasi (sovutish '
                         'minorasi). Regenerativ apparatlar: Maxsus to‘ldirgich (g‘isht yoki '
                         'metall g‘ildirak) navbatma-navbat avval issiq gazdan qiziydi, keyin esa '
                         'sovuq havoga issiqligini beradi. Misol: katta IES qozonlarining aylanma '
                         'havo qizdirgichlari.\n'
                         '\n'
                         "![7.1-rasm. To'g'ri va qarama-qarshi oqimli issiqlik almashtirgichlarda "
                         "harorat o'zgarishi (Mixeyev)](/lessons/thermal/dars07_rasm01.png)\n"
                         '\n'
                         '## 7.2. To‘g‘ri oqim va qarama-qarshi oqim: qaysi biri\n'
                         '\n'
                         'samaraliroq? Rekuperativ apparatda issiq va sovuq suyuqliklar bir '
                         'yo‘nalishda (to‘g‘ri oqim) yoki bir-biriga teskari yo‘nalishda '
                         '(qarama-qarshi oqim) harakatlanishi mumkin. Quyidagi grafikdan ko‘rinib '
                         'turibdiki, qarama-qarshi oqim har doim ustunlikka ega: unda haroratlar '
                         'farqi apparatning butun uzunligi bo‘ylab bir tekis saqlanadi, sovuq '
                         'suyuqlikni hatto issiq suyuqlikning chiqish haroratidan ham balandroq '
                         'qizdirish mumkin, natijada talab qilinadigan metall yuzasi (F) 15–30 % '
                         'kichikroq chiqadi!\n'
                         '\n'
                         'asosida).\n'
                         '\n'
                         '## 7.3. Issiqlik almashtirgichni hisoblashning ikki asosiy\n'
                         '\n'
                         'tenglamasi Har qanday IAA ni hisoblash (loyihalash yoki tekshirish) '
                         'bor-yo‘g‘i ikkita fundamental tenglamaga tayanadi: issiqlik balansi '
                         'tenglamasi (issiqlik qancha berilsa, shuncha olinadi) va issiqlik '
                         'uzatish tenglamasi.\n'
                         '\n'
                         '### 7.1-formula. Issiqlik balansi va issiqlik uzatish asosiy '
                         'tenglamalari\n'
                         '\n'
                         '𝑄= 𝐺1𝑐𝑝1 (𝑡1 ′ −𝑡1 ″ ) = 𝐺2𝑐𝑝2 (𝑡2 ″ −𝑡2 ′ ) = 𝑘· 𝐹· Δ 𝑡o‘rt bu yerda: '
                         'G1, G2 — issiq va sovuq muhit massaviy sarflari (kg/s); t′ — kirish, t″ '
                         '— chiqish haroratlari (°C); k — issiqlik uzatish koeffitsiyenti '
                         '(W/(m²·K)); F — issiqlik almashish yuzasi (m²); Δto‘rt — o‘rtacha '
                         'logarifmik harorat bosimi (°C).\n'
                         '\n'
                         '### 7.2-formula. O‘rtacha logarifmik harorat bosimi (Δto‘rt)\n'
                         '\n'
                         'Δ 𝑡o‘rt = Δ 𝑡katta −Δ 𝑡kichik ln ( Δ 𝑡katta / Δ 𝑡kichik ) bu yerda: '
                         'Δtkatta va Δtkichik — apparatning ikki uchidagi issiq va sovuq suyuqlik '
                         'haroratlari farqining kattasi va kichigi. Qulay qoida: agar Δtkatta / '
                         'Δtkichik ≤ 1,7 bo‘lsa, oddiy o‘rtacha arifmetik (Δtkatta + Δtkichik)/2 '
                         'ni olish ham 2 % aniqlik beradi!\n'
                         '\n'
                         '## 7.4. Qobiq-quvurli va plastinkali apparatlar taqqoslovi\n'
                         '\n'
                         'Ko‘rsatkich Qobiq-quvurli IAA Plastinkali IAA (zamonaviy ITP) Issiqlik '
                         'uzatish (k, suv-suv) 800 – 1 500 W/(m²·K) 3 000 – 6 000 W/(m²·K) (3–4 '
                         'barobar yuqori) O‘lchami va vazni Katta, uzun, ko‘p joy egallaydi Juda '
                         'ixcham, qobiq-quvurlidan 4– 5 marta kichik Bosim va harorat chegarasi '
                         'Yuqori bosim va bug‘ uchun juda chidamli Odatda 1,6–2,5 MPa va 150–180 '
                         '°C gacha Tozalash va xizmat ko‘rsatish Ichki quvurlarni mexanik tozalash '
                         'qiyinroq Yig‘ma turlari oson ochilib yuviladi, quvvat qo‘shish mumkin\n'
                         '\n'
                         '## 7.1-amaliy masala (Krasnoshchekov 12-bob asosida). Issiq suv boyleri\n'
                         '\n'
                         '> yuzasini hisoblash Sharti: Bino issiqlik punktida (ITP) plastinkali '
                         'qarama-qarshi oqimli suv-suv issiqlik almashtirgich sovuq vodoprovod '
                         'suvini t2′ = 10 °C dan t2″ = 60 °C gacha qizdiradi (sarfi G2 = 1,0 kg/s, '
                         'cp = 4,19 kJ/(kg·K)). Isituvchi tarmoq suvi t1′ = 95 °C da kirib, t1″ = '
                         '45 °C da chiqadi. Issiqlik uzatish koeffitsiyenti k = 3500 W/(m²·K). '
                         'Kerakli issiqlik almashish yuzasi F ni toping. Yechish:\n'
                         '>\n'
                         '> 1. Issiqlik yuklamasi (7.1-formula):\n'
                         '>\n'
                         '> Q = 1,0 · 4190 · (60 − 10) = 209 500 W (209,5 kW).\n'
                         '>\n'
                         '> 2. Qarama-qarshi oqimda ikki uchdagi harorat farqlari:\n'
                         '>\n'
                         '> 1-uch (issiq kirish / sovuq chiqish): Δt1 = 95 − 60 = 35 °C; 2-uch '
                         '(issiq chiqish / sovuq kirish): Δt2 = 45 − 10 = 35 °C.\n'
                         '>\n'
                         '> 3. Ikkala uchdagi farq teng bo‘lgani uchun: Δto‘rt = 35 °C.\n'
                         '>\n'
                         '> 4. Kerakli issiqlik almashish yuzasi:\n'
                         '>\n'
                         '> F = Q / (k · Δto‘rt) = 209 500 / (3500 · 35) = 209 500 / 122 500 ≈ '
                         '1,71 m². Javob: Taxminan 1,71 m² yuzali ixcham plastinkali apparat '
                         'yetarli (zaxira 15 % bilan ~2,0 m² tanlanadi).\n'
                         '\n'
                         '## 7.2-amaliy masala. To‘g‘ri va qarama-qarshi oqimda Δto‘rt ni '
                         'taqqoslash\n'
                         '\n'
                         '> **Sharti:** Issiq suv 110 °C dan 70 °C gacha soviydi, sovuq suv esa 20 '
                         '°C dan 60 °C gacha qiziydi. Qarama-qarshi oqim va to‘g‘ri oqim uchun '
                         'o‘rtacha logarifmik harorat bosimini (Δto‘rt) hisoblab solishtiring.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '>\n'
                         '> 1. Qarama-qarshi oqimda: 1-uchda 110 − 60 = 50 °C; 2-uchda 70 − 20 = '
                         '50 °C → Δto‘rt = 50,0\n'
                         '>\n'
                         '> °C.\n'
                         '>\n'
                         '> 2. To‘g‘ri oqimda: kirishda Δtkatta = 110 − 20 = 90 °C; chiqishda '
                         'Δtkichik = 70 − 60 = 10 °C.\n'
                         '>\n'
                         '> Δto‘rt = (90 − 10) / ln(90 / 10) = 80 / 2,197 = 36,4 °C.\n'
                         '\n'
                         '**Xulosa:** Xuddi shu issiqlikni uzatish uchun to‘g‘ri oqimli apparat '
                         'qarama-qarshi oqimlisidan 50 / 36,4 = 1,37 barobar (37 %) kattaroq va '
                         'qimmatroq bo‘lishi kerak! 7-dars bo‘yicha esda tuting Har qanday IAA '
                         'hisobi Q = G·cp·Δt va Q = k·F·Δto‘rt tenglamalariga asoslanadi. '
                         'Qarama-qarshi oqim har doim to‘g‘ri oqimdan samaraliroq bo‘lib, '
                         'kichikroq yuzada ko‘proq issiqlik uzatadi. O‘zbekistondagi zamonaviy '
                         'binolarning issiqlik punktlarida yuqori k tufayli plastinkali apparatlar '
                         'standartga aylangan. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Rekuperativ va aralashtiruvchi issiqlik almashtirgichlar bir-biridan '
                         'nimasi bilan farq qiladi?\n'
                         '\n'
                         '2. Nega to‘g‘ri oqimda sovuq suyuqlikni issiq suyuqlikning chiqish '
                         'haroratidan baland qizdirib bo‘lmaydi?\n'
                         '\n'
                         '3. Apparat ichida quyqa yig‘ilib k ikki barobar kamaysa, uning issiqlik '
                         'quvvati qanday o‘zgaradi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         "Q = k \\cdot F \\cdot \\Delta t_{\\text{o'rt}}, \\qquad \\Delta "
                         "t_{\\text{o'rt}} = \\frac{\\Delta t_{\\max} - \\Delta "
                         't_{\\min}}{\\ln(\\Delta t_{\\max} / \\Delta t_{\\min})}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '27–30-sahifalar.*',
                   'ru': 'Issiqlik almashtirish apparatlari (IAA) va ularning hisobi Dars maqsadi: '
                         'Issiqlik almashtirgichlarning asosiy turlarini bilish, to‘g‘ri va '
                         'qarama- qarshi oqim afzalligini tushunish hamda issiqlik balansi va '
                         'o‘rtacha logarifmik harorat bosimi yordamida apparat yuzasini '
                         'hisoblash.\n'
                         '\n'
                         '## 7.1. Issiqlik almashtirish apparati nima va qanday turlari bor?\n'
                         '\n'
                         'Issiqlik almashtirish apparati (IAA) — bu bir issiq muhitdan ikkinchi '
                         'sovuq muhitga issiqlik uzatuvchi qurilmadir. Uyimizdagi isitish '
                         'radiatori, avtomobil radiatori, issiq suv tayyorlaydigan plastinkali '
                         'boyler, IES kondensatori va qozon ekonomayzeri — bularning barchasi IAA '
                         'hisoblanadi. Mixeyev (7-bob) va Krasnoshchekov (12-bob) tasnifiga ko‘ra, '
                         'ular ishlash prinsipiga qarab uch guruhga bo‘linadi: Rekuperativ '
                         '(sirtli) apparatlar (eng keng tarqalgan): Issiq va sovuq muhitlar '
                         'bir-biridan qattiq metall devor (quvur yoki yupqa plastinka) bilan '
                         'ajratilgan bo‘lib, o‘zaro aralashmaydi. Misol: qobiq- quvurli va '
                         'plastinkali issiqlik almashtirgichlar. Aralashtiruvchi (kontaktli) '
                         'apparatlar: Issiq va sovuq muhitlar bevosita qo‘shilib issiqlik '
                         'almashadi. Misol: qozonxona deaeratori va IES gradirnyasi (sovutish '
                         'minorasi). Regenerativ apparatlar: Maxsus to‘ldirgich (g‘isht yoki '
                         'metall g‘ildirak) navbatma-navbat avval issiq gazdan qiziydi, keyin esa '
                         'sovuq havoga issiqligini beradi. Misol: katta IES qozonlarining aylanma '
                         'havo qizdirgichlari.\n'
                         '\n'
                         "![7.1-rasm. To'g'ri va qarama-qarshi oqimli issiqlik almashtirgichlarda "
                         "harorat o'zgarishi (Mixeyev)](/lessons/thermal/dars07_rasm01.png)\n"
                         '\n'
                         '## 7.2. To‘g‘ri oqim va qarama-qarshi oqim: qaysi biri\n'
                         '\n'
                         'samaraliroq? Rekuperativ apparatda issiq va sovuq suyuqliklar bir '
                         'yo‘nalishda (to‘g‘ri oqim) yoki bir-biriga teskari yo‘nalishda '
                         '(qarama-qarshi oqim) harakatlanishi mumkin. Quyidagi grafikdan ko‘rinib '
                         'turibdiki, qarama-qarshi oqim har doim ustunlikka ega: unda haroratlar '
                         'farqi apparatning butun uzunligi bo‘ylab bir tekis saqlanadi, sovuq '
                         'suyuqlikni hatto issiq suyuqlikning chiqish haroratidan ham balandroq '
                         'qizdirish mumkin, natijada talab qilinadigan metall yuzasi (F) 15–30 % '
                         'kichikroq chiqadi!\n'
                         '\n'
                         'asosida).\n'
                         '\n'
                         '## 7.3. Issiqlik almashtirgichni hisoblashning ikki asosiy\n'
                         '\n'
                         'tenglamasi Har qanday IAA ni hisoblash (loyihalash yoki tekshirish) '
                         'bor-yo‘g‘i ikkita fundamental tenglamaga tayanadi: issiqlik balansi '
                         'tenglamasi (issiqlik qancha berilsa, shuncha olinadi) va issiqlik '
                         'uzatish tenglamasi.\n'
                         '\n'
                         '### 7.1-formula. Issiqlik balansi va issiqlik uzatish asosiy '
                         'tenglamalari\n'
                         '\n'
                         '𝑄= 𝐺1𝑐𝑝1 (𝑡1 ′ −𝑡1 ″ ) = 𝐺2𝑐𝑝2 (𝑡2 ″ −𝑡2 ′ ) = 𝑘· 𝐹· Δ 𝑡o‘rt bu yerda: '
                         'G1, G2 — issiq va sovuq muhit massaviy sarflari (kg/s); t′ — kirish, t″ '
                         '— chiqish haroratlari (°C); k — issiqlik uzatish koeffitsiyenti '
                         '(W/(m²·K)); F — issiqlik almashish yuzasi (m²); Δto‘rt — o‘rtacha '
                         'logarifmik harorat bosimi (°C).\n'
                         '\n'
                         '### 7.2-formula. O‘rtacha logarifmik harorat bosimi (Δto‘rt)\n'
                         '\n'
                         'Δ 𝑡o‘rt = Δ 𝑡katta −Δ 𝑡kichik ln ( Δ 𝑡katta / Δ 𝑡kichik ) bu yerda: '
                         'Δtkatta va Δtkichik — apparatning ikki uchidagi issiq va sovuq suyuqlik '
                         'haroratlari farqining kattasi va kichigi. Qulay qoida: agar Δtkatta / '
                         'Δtkichik ≤ 1,7 bo‘lsa, oddiy o‘rtacha arifmetik (Δtkatta + Δtkichik)/2 '
                         'ni olish ham 2 % aniqlik beradi!\n'
                         '\n'
                         '## 7.4. Qobiq-quvurli va plastinkali apparatlar taqqoslovi\n'
                         '\n'
                         'Ko‘rsatkich Qobiq-quvurli IAA Plastinkali IAA (zamonaviy ITP) Issiqlik '
                         'uzatish (k, suv-suv) 800 – 1 500 W/(m²·K) 3 000 – 6 000 W/(m²·K) (3–4 '
                         'barobar yuqori) O‘lchami va vazni Katta, uzun, ko‘p joy egallaydi Juda '
                         'ixcham, qobiq-quvurlidan 4– 5 marta kichik Bosim va harorat chegarasi '
                         'Yuqori bosim va bug‘ uchun juda chidamli Odatda 1,6–2,5 MPa va 150–180 '
                         '°C gacha Tozalash va xizmat ko‘rsatish Ichki quvurlarni mexanik tozalash '
                         'qiyinroq Yig‘ma turlari oson ochilib yuviladi, quvvat qo‘shish mumkin\n'
                         '\n'
                         '## 7.1-amaliy masala (Krasnoshchekov 12-bob asosida). Issiq suv boyleri\n'
                         '\n'
                         '> yuzasini hisoblash Sharti: Bino issiqlik punktida (ITP) plastinkali '
                         'qarama-qarshi oqimli suv-suv issiqlik almashtirgich sovuq vodoprovod '
                         'suvini t2′ = 10 °C dan t2″ = 60 °C gacha qizdiradi (sarfi G2 = 1,0 kg/s, '
                         'cp = 4,19 kJ/(kg·K)). Isituvchi tarmoq suvi t1′ = 95 °C da kirib, t1″ = '
                         '45 °C da chiqadi. Issiqlik uzatish koeffitsiyenti k = 3500 W/(m²·K). '
                         'Kerakli issiqlik almashish yuzasi F ni toping. Yechish:\n'
                         '>\n'
                         '> 1. Issiqlik yuklamasi (7.1-formula):\n'
                         '>\n'
                         '> Q = 1,0 · 4190 · (60 − 10) = 209 500 W (209,5 kW).\n'
                         '>\n'
                         '> 2. Qarama-qarshi oqimda ikki uchdagi harorat farqlari:\n'
                         '>\n'
                         '> 1-uch (issiq kirish / sovuq chiqish): Δt1 = 95 − 60 = 35 °C; 2-uch '
                         '(issiq chiqish / sovuq kirish): Δt2 = 45 − 10 = 35 °C.\n'
                         '>\n'
                         '> 3. Ikkala uchdagi farq teng bo‘lgani uchun: Δto‘rt = 35 °C.\n'
                         '>\n'
                         '> 4. Kerakli issiqlik almashish yuzasi:\n'
                         '>\n'
                         '> F = Q / (k · Δto‘rt) = 209 500 / (3500 · 35) = 209 500 / 122 500 ≈ '
                         '1,71 m². Javob: Taxminan 1,71 m² yuzali ixcham plastinkali apparat '
                         'yetarli (zaxira 15 % bilan ~2,0 m² tanlanadi).\n'
                         '\n'
                         '## 7.2-amaliy masala. To‘g‘ri va qarama-qarshi oqimda Δto‘rt ni '
                         'taqqoslash\n'
                         '\n'
                         '> **Sharti:** Issiq suv 110 °C dan 70 °C gacha soviydi, sovuq suv esa 20 '
                         '°C dan 60 °C gacha qiziydi. Qarama-qarshi oqim va to‘g‘ri oqim uchun '
                         'o‘rtacha logarifmik harorat bosimini (Δto‘rt) hisoblab solishtiring.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '>\n'
                         '> 1. Qarama-qarshi oqimda: 1-uchda 110 − 60 = 50 °C; 2-uchda 70 − 20 = '
                         '50 °C → Δto‘rt = 50,0\n'
                         '>\n'
                         '> °C.\n'
                         '>\n'
                         '> 2. To‘g‘ri oqimda: kirishda Δtkatta = 110 − 20 = 90 °C; chiqishda '
                         'Δtkichik = 70 − 60 = 10 °C.\n'
                         '>\n'
                         '> Δto‘rt = (90 − 10) / ln(90 / 10) = 80 / 2,197 = 36,4 °C.\n'
                         '\n'
                         '**Xulosa:** Xuddi shu issiqlikni uzatish uchun to‘g‘ri oqimli apparat '
                         'qarama-qarshi oqimlisidan 50 / 36,4 = 1,37 barobar (37 %) kattaroq va '
                         'qimmatroq bo‘lishi kerak! 7-dars bo‘yicha esda tuting Har qanday IAA '
                         'hisobi Q = G·cp·Δt va Q = k·F·Δto‘rt tenglamalariga asoslanadi. '
                         'Qarama-qarshi oqim har doim to‘g‘ri oqimdan samaraliroq bo‘lib, '
                         'kichikroq yuzada ko‘proq issiqlik uzatadi. O‘zbekistondagi zamonaviy '
                         'binolarning issiqlik punktlarida yuqori k tufayli plastinkali apparatlar '
                         'standartga aylangan. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Rekuperativ va aralashtiruvchi issiqlik almashtirgichlar bir-biridan '
                         'nimasi bilan farq qiladi?\n'
                         '\n'
                         '2. Nega to‘g‘ri oqimda sovuq suyuqlikni issiq suyuqlikning chiqish '
                         'haroratidan baland qizdirib bo‘lmaydi?\n'
                         '\n'
                         '3. Apparat ichida quyqa yig‘ilib k ikki barobar kamaysa, uning issiqlik '
                         'quvvati qanday o‘zgaradi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         "Q = k \\cdot F \\cdot \\Delta t_{\\text{o'rt}}, \\qquad \\Delta "
                         "t_{\\text{o'rt}} = \\frac{\\Delta t_{\\max} - \\Delta "
                         't_{\\min}}{\\ln(\\Delta t_{\\max} / \\Delta t_{\\min})}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '27–30-sahifalar.*',
                   'en': 'Issiqlik almashtirish apparatlari (IAA) va ularning hisobi Dars maqsadi: '
                         'Issiqlik almashtirgichlarning asosiy turlarini bilish, to‘g‘ri va '
                         'qarama- qarshi oqim afzalligini tushunish hamda issiqlik balansi va '
                         'o‘rtacha logarifmik harorat bosimi yordamida apparat yuzasini '
                         'hisoblash.\n'
                         '\n'
                         '## 7.1. Issiqlik almashtirish apparati nima va qanday turlari bor?\n'
                         '\n'
                         'Issiqlik almashtirish apparati (IAA) — bu bir issiq muhitdan ikkinchi '
                         'sovuq muhitga issiqlik uzatuvchi qurilmadir. Uyimizdagi isitish '
                         'radiatori, avtomobil radiatori, issiq suv tayyorlaydigan plastinkali '
                         'boyler, IES kondensatori va qozon ekonomayzeri — bularning barchasi IAA '
                         'hisoblanadi. Mixeyev (7-bob) va Krasnoshchekov (12-bob) tasnifiga ko‘ra, '
                         'ular ishlash prinsipiga qarab uch guruhga bo‘linadi: Rekuperativ '
                         '(sirtli) apparatlar (eng keng tarqalgan): Issiq va sovuq muhitlar '
                         'bir-biridan qattiq metall devor (quvur yoki yupqa plastinka) bilan '
                         'ajratilgan bo‘lib, o‘zaro aralashmaydi. Misol: qobiq- quvurli va '
                         'plastinkali issiqlik almashtirgichlar. Aralashtiruvchi (kontaktli) '
                         'apparatlar: Issiq va sovuq muhitlar bevosita qo‘shilib issiqlik '
                         'almashadi. Misol: qozonxona deaeratori va IES gradirnyasi (sovutish '
                         'minorasi). Regenerativ apparatlar: Maxsus to‘ldirgich (g‘isht yoki '
                         'metall g‘ildirak) navbatma-navbat avval issiq gazdan qiziydi, keyin esa '
                         'sovuq havoga issiqligini beradi. Misol: katta IES qozonlarining aylanma '
                         'havo qizdirgichlari.\n'
                         '\n'
                         "![7.1-rasm. To'g'ri va qarama-qarshi oqimli issiqlik almashtirgichlarda "
                         "harorat o'zgarishi (Mixeyev)](/lessons/thermal/dars07_rasm01.png)\n"
                         '\n'
                         '## 7.2. To‘g‘ri oqim va qarama-qarshi oqim: qaysi biri\n'
                         '\n'
                         'samaraliroq? Rekuperativ apparatda issiq va sovuq suyuqliklar bir '
                         'yo‘nalishda (to‘g‘ri oqim) yoki bir-biriga teskari yo‘nalishda '
                         '(qarama-qarshi oqim) harakatlanishi mumkin. Quyidagi grafikdan ko‘rinib '
                         'turibdiki, qarama-qarshi oqim har doim ustunlikka ega: unda haroratlar '
                         'farqi apparatning butun uzunligi bo‘ylab bir tekis saqlanadi, sovuq '
                         'suyuqlikni hatto issiq suyuqlikning chiqish haroratidan ham balandroq '
                         'qizdirish mumkin, natijada talab qilinadigan metall yuzasi (F) 15–30 % '
                         'kichikroq chiqadi!\n'
                         '\n'
                         'asosida).\n'
                         '\n'
                         '## 7.3. Issiqlik almashtirgichni hisoblashning ikki asosiy\n'
                         '\n'
                         'tenglamasi Har qanday IAA ni hisoblash (loyihalash yoki tekshirish) '
                         'bor-yo‘g‘i ikkita fundamental tenglamaga tayanadi: issiqlik balansi '
                         'tenglamasi (issiqlik qancha berilsa, shuncha olinadi) va issiqlik '
                         'uzatish tenglamasi.\n'
                         '\n'
                         '### 7.1-formula. Issiqlik balansi va issiqlik uzatish asosiy '
                         'tenglamalari\n'
                         '\n'
                         '𝑄= 𝐺1𝑐𝑝1 (𝑡1 ′ −𝑡1 ″ ) = 𝐺2𝑐𝑝2 (𝑡2 ″ −𝑡2 ′ ) = 𝑘· 𝐹· Δ 𝑡o‘rt bu yerda: '
                         'G1, G2 — issiq va sovuq muhit massaviy sarflari (kg/s); t′ — kirish, t″ '
                         '— chiqish haroratlari (°C); k — issiqlik uzatish koeffitsiyenti '
                         '(W/(m²·K)); F — issiqlik almashish yuzasi (m²); Δto‘rt — o‘rtacha '
                         'logarifmik harorat bosimi (°C).\n'
                         '\n'
                         '### 7.2-formula. O‘rtacha logarifmik harorat bosimi (Δto‘rt)\n'
                         '\n'
                         'Δ 𝑡o‘rt = Δ 𝑡katta −Δ 𝑡kichik ln ( Δ 𝑡katta / Δ 𝑡kichik ) bu yerda: '
                         'Δtkatta va Δtkichik — apparatning ikki uchidagi issiq va sovuq suyuqlik '
                         'haroratlari farqining kattasi va kichigi. Qulay qoida: agar Δtkatta / '
                         'Δtkichik ≤ 1,7 bo‘lsa, oddiy o‘rtacha arifmetik (Δtkatta + Δtkichik)/2 '
                         'ni olish ham 2 % aniqlik beradi!\n'
                         '\n'
                         '## 7.4. Qobiq-quvurli va plastinkali apparatlar taqqoslovi\n'
                         '\n'
                         'Ko‘rsatkich Qobiq-quvurli IAA Plastinkali IAA (zamonaviy ITP) Issiqlik '
                         'uzatish (k, suv-suv) 800 – 1 500 W/(m²·K) 3 000 – 6 000 W/(m²·K) (3–4 '
                         'barobar yuqori) O‘lchami va vazni Katta, uzun, ko‘p joy egallaydi Juda '
                         'ixcham, qobiq-quvurlidan 4– 5 marta kichik Bosim va harorat chegarasi '
                         'Yuqori bosim va bug‘ uchun juda chidamli Odatda 1,6–2,5 MPa va 150–180 '
                         '°C gacha Tozalash va xizmat ko‘rsatish Ichki quvurlarni mexanik tozalash '
                         'qiyinroq Yig‘ma turlari oson ochilib yuviladi, quvvat qo‘shish mumkin\n'
                         '\n'
                         '## 7.1-amaliy masala (Krasnoshchekov 12-bob asosida). Issiq suv boyleri\n'
                         '\n'
                         '> yuzasini hisoblash Sharti: Bino issiqlik punktida (ITP) plastinkali '
                         'qarama-qarshi oqimli suv-suv issiqlik almashtirgich sovuq vodoprovod '
                         'suvini t2′ = 10 °C dan t2″ = 60 °C gacha qizdiradi (sarfi G2 = 1,0 kg/s, '
                         'cp = 4,19 kJ/(kg·K)). Isituvchi tarmoq suvi t1′ = 95 °C da kirib, t1″ = '
                         '45 °C da chiqadi. Issiqlik uzatish koeffitsiyenti k = 3500 W/(m²·K). '
                         'Kerakli issiqlik almashish yuzasi F ni toping. Yechish:\n'
                         '>\n'
                         '> 1. Issiqlik yuklamasi (7.1-formula):\n'
                         '>\n'
                         '> Q = 1,0 · 4190 · (60 − 10) = 209 500 W (209,5 kW).\n'
                         '>\n'
                         '> 2. Qarama-qarshi oqimda ikki uchdagi harorat farqlari:\n'
                         '>\n'
                         '> 1-uch (issiq kirish / sovuq chiqish): Δt1 = 95 − 60 = 35 °C; 2-uch '
                         '(issiq chiqish / sovuq kirish): Δt2 = 45 − 10 = 35 °C.\n'
                         '>\n'
                         '> 3. Ikkala uchdagi farq teng bo‘lgani uchun: Δto‘rt = 35 °C.\n'
                         '>\n'
                         '> 4. Kerakli issiqlik almashish yuzasi:\n'
                         '>\n'
                         '> F = Q / (k · Δto‘rt) = 209 500 / (3500 · 35) = 209 500 / 122 500 ≈ '
                         '1,71 m². Javob: Taxminan 1,71 m² yuzali ixcham plastinkali apparat '
                         'yetarli (zaxira 15 % bilan ~2,0 m² tanlanadi).\n'
                         '\n'
                         '## 7.2-amaliy masala. To‘g‘ri va qarama-qarshi oqimda Δto‘rt ni '
                         'taqqoslash\n'
                         '\n'
                         '> **Sharti:** Issiq suv 110 °C dan 70 °C gacha soviydi, sovuq suv esa 20 '
                         '°C dan 60 °C gacha qiziydi. Qarama-qarshi oqim va to‘g‘ri oqim uchun '
                         'o‘rtacha logarifmik harorat bosimini (Δto‘rt) hisoblab solishtiring.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '>\n'
                         '> 1. Qarama-qarshi oqimda: 1-uchda 110 − 60 = 50 °C; 2-uchda 70 − 20 = '
                         '50 °C → Δto‘rt = 50,0\n'
                         '>\n'
                         '> °C.\n'
                         '>\n'
                         '> 2. To‘g‘ri oqimda: kirishda Δtkatta = 110 − 20 = 90 °C; chiqishda '
                         'Δtkichik = 70 − 60 = 10 °C.\n'
                         '>\n'
                         '> Δto‘rt = (90 − 10) / ln(90 / 10) = 80 / 2,197 = 36,4 °C.\n'
                         '\n'
                         '**Xulosa:** Xuddi shu issiqlikni uzatish uchun to‘g‘ri oqimli apparat '
                         'qarama-qarshi oqimlisidan 50 / 36,4 = 1,37 barobar (37 %) kattaroq va '
                         'qimmatroq bo‘lishi kerak! 7-dars bo‘yicha esda tuting Har qanday IAA '
                         'hisobi Q = G·cp·Δt va Q = k·F·Δto‘rt tenglamalariga asoslanadi. '
                         'Qarama-qarshi oqim har doim to‘g‘ri oqimdan samaraliroq bo‘lib, '
                         'kichikroq yuzada ko‘proq issiqlik uzatadi. O‘zbekistondagi zamonaviy '
                         'binolarning issiqlik punktlarida yuqori k tufayli plastinkali apparatlar '
                         'standartga aylangan. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Rekuperativ va aralashtiruvchi issiqlik almashtirgichlar bir-biridan '
                         'nimasi bilan farq qiladi?\n'
                         '\n'
                         '2. Nega to‘g‘ri oqimda sovuq suyuqlikni issiq suyuqlikning chiqish '
                         'haroratidan baland qizdirib bo‘lmaydi?\n'
                         '\n'
                         '3. Apparat ichida quyqa yig‘ilib k ikki barobar kamaysa, uning issiqlik '
                         'quvvati qanday o‘zgaradi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         "Q = k \\cdot F \\cdot \\Delta t_{\\text{o'rt}}, \\qquad \\Delta "
                         "t_{\\text{o'rt}} = \\frac{\\Delta t_{\\max} - \\Delta "
                         't_{\\min}}{\\ln(\\Delta t_{\\max} / \\Delta t_{\\min})}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '27–30-sahifalar.*'},
  'formulas': [{'symbol': 'Q (IAA)',
                'expression': 'Q = G·c_p·Δt = k · F · Δt_o‘rt',
                'unit': 'W (kW)',
                'description_i18n': {'uz': 'IAA issiqlik balansi va issiqlik uzatish tenglamalari',
                                     'ru': 'IAA issiqlik balansi va issiqlik uzatish tenglamalari',
                                     'en': 'IAA issiqlik balansi va issiqlik uzatish '
                                           'tenglamalari'}},
               {'symbol': 'Δt_o‘rt',
                'expression': 'Δt_o‘rt = (Δt_katta − Δt_kichik) / ln(Δt_katta / Δt_kichik)',
                'unit': '°C (K)',
                'description_i18n': {'uz': 'O‘rtacha logarifmik harorat bosimi (LMTD)',
                                     'ru': 'O‘rtacha logarifmik harorat bosimi (LMTD)',
                                     'en': 'O‘rtacha logarifmik harorat bosimi (LMTD)'}}],
  'quiz_data': [{'id': 'th7_q1',
                 'question_i18n': {'uz': 'Qozonxona deaeratori va IES gradirnyasi issiqlik '
                                         'almashtirish apparatlarining qaysi turiga kiradi?',
                                   'ru': 'Qozonxona deaeratori va IES gradirnyasi issiqlik '
                                         'almashtirish apparatlarining qaysi turiga kiradi?',
                                   'en': 'Qozonxona deaeratori va IES gradirnyasi issiqlik '
                                         'almashtirish apparatlarining qaysi turiga kiradi?'},
                 'options_i18n': {'uz': ['Rekuperativ (sirtli)',
                                         'Aralashtiruvchi (kontaktli)',
                                         'Regenerativ',
                                         'Plastinkali'],
                                  'ru': ['Rekuperativ (sirtli)',
                                         'Aralashtiruvchi (kontaktli)',
                                         'Regenerativ',
                                         'Plastinkali'],
                                  'en': ['Rekuperativ (sirtli)',
                                         'Aralashtiruvchi (kontaktli)',
                                         'Regenerativ',
                                         'Plastinkali']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Deaerator va gradirnyada issiq hamda sovuq muhitlar '
                                            'bevosita qo‘shilib issiqlik almashadi '
                                            '(aralashtiruvchi IAA).',
                                      'ru': 'Deaerator va gradirnyada issiq hamda sovuq muhitlar '
                                            'bevosita qo‘shilib issiqlik almashadi '
                                            '(aralashtiruvchi IAA).',
                                      'en': 'Deaerator va gradirnyada issiq hamda sovuq muhitlar '
                                            'bevosita qo‘shilib issiqlik almashadi '
                                            '(aralashtiruvchi IAA).'}},
                {'id': 'th7_q2',
                 'question_i18n': {'uz': 'Nega qarama-qarshi oqimli IAA to‘g‘ri oqimlisidan '
                                         'samaraliroq hisoblanadi?',
                                   'ru': 'Nega qarama-qarshi oqimli IAA to‘g‘ri oqimlisidan '
                                         'samaraliroq hisoblanadi?',
                                   'en': 'Nega qarama-qarshi oqimli IAA to‘g‘ri oqimlisidan '
                                         'samaraliroq hisoblanadi?'},
                 'options_i18n': {'uz': ['Suv sarfini ikki barobar oshiradi',
                                         'O‘rtacha harorat bosimi katta bo‘lib, kerakli metall '
                                         'yuzasi 15–30% kichik chiqadi',
                                         'Faqat bug‘da ishlaydi',
                                         'Quvur diametri kattaroq bo‘ladi'],
                                  'ru': ['Suv sarfini ikki barobar oshiradi',
                                         'O‘rtacha harorat bosimi katta bo‘lib, kerakli metall '
                                         'yuzasi 15–30% kichik chiqadi',
                                         'Faqat bug‘da ishlaydi',
                                         'Quvur diametri kattaroq bo‘ladi'],
                                  'en': ['Suv sarfini ikki barobar oshiradi',
                                         'O‘rtacha harorat bosimi katta bo‘lib, kerakli metall '
                                         'yuzasi 15–30% kichik chiqadi',
                                         'Faqat bug‘da ishlaydi',
                                         'Quvur diametri kattaroq bo‘ladi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Qarama-qarshi oqimda Δt_o‘rt yuqori bo‘ladi va sovuq '
                                            'suyuqlikni issiq suyuqlik chiqish haroratidan ham '
                                            'balandroq qizdirish mumkin.',
                                      'ru': 'Qarama-qarshi oqimda Δt_o‘rt yuqori bo‘ladi va sovuq '
                                            'suyuqlikni issiq suyuqlik chiqish haroratidan ham '
                                            'balandroq qizdirish mumkin.',
                                      'en': 'Qarama-qarshi oqimda Δt_o‘rt yuqori bo‘ladi va sovuq '
                                            'suyuqlikni issiq suyuqlik chiqish haroratidan ham '
                                            'balandroq qizdirish mumkin.'}},
                {'id': 'th7_q3',
                 'question_i18n': {'uz': 'Zamonaviy bino ITP larida suv-suv plastinkali IAA ning '
                                         'issiqlik uzatish koeffitsiyenti k odatda qancha bo‘ladi?',
                                   'ru': 'Zamonaviy bino ITP larida suv-suv plastinkali IAA ning '
                                         'issiqlik uzatish koeffitsiyenti k odatda qancha bo‘ladi?',
                                   'en': 'Zamonaviy bino ITP larida suv-suv plastinkali IAA ning '
                                         'issiqlik uzatish koeffitsiyenti k odatda qancha '
                                         'bo‘ladi?'},
                 'options_i18n': {'uz': ['100–300 W/(m²·K)',
                                         '800–1500 W/(m²·K)',
                                         '3000–6000 W/(m²·K)',
                                         '20 000–50 000 W/(m²·K)'],
                                  'ru': ['100–300 W/(m²·K)',
                                         '800–1500 W/(m²·K)',
                                         '3000–6000 W/(m²·K)',
                                         '20 000–50 000 W/(m²·K)'],
                                  'en': ['100–300 W/(m²·K)',
                                         '800–1500 W/(m²·K)',
                                         '3000–6000 W/(m²·K)',
                                         '20 000–50 000 W/(m²·K)']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Plastinkali IAA da k = 3000–6000 W/(m²·K), bu '
                                            'qobiq-quvurlidan 3–4 barobar yuqori.',
                                      'ru': 'Plastinkali IAA da k = 3000–6000 W/(m²·K), bu '
                                            'qobiq-quvurlidan 3–4 barobar yuqori.',
                                      'en': 'Plastinkali IAA da k = 3000–6000 W/(m²·K), bu '
                                            'qobiq-quvurlidan 3–4 barobar yuqori.'}},
                {'id': 'th7_q4',
                 'question_i18n': {'uz': 'Issiqlik almashtirgichda Q = 209 500 W, k = 3500 '
                                         'W/(m²·K) va Δt_o‘rt = 35 °C bo‘lsa, kerakli yuza F '
                                         'taxminan nechaga teng?',
                                   'ru': 'Issiqlik almashtirgichda Q = 209 500 W, k = 3500 '
                                         'W/(m²·K) va Δt_o‘rt = 35 °C bo‘lsa, kerakli yuza F '
                                         'taxminan nechaga teng?',
                                   'en': 'Issiqlik almashtirgichda Q = 209 500 W, k = 3500 '
                                         'W/(m²·K) va Δt_o‘rt = 35 °C bo‘lsa, kerakli yuza F '
                                         'taxminan nechaga teng?'},
                 'options_i18n': {'uz': ['0,85 m²', '1,71 m²', '3,50 m²', '5,98 m²'],
                                  'ru': ['0,85 m²', '1,71 m²', '3,50 m²', '5,98 m²'],
                                  'en': ['0,85 m²', '1,71 m²', '3,50 m²', '5,98 m²']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'F = Q / (k · Δt_o‘rt) = 209 500 / (3500 · 35) = 209 '
                                            '500 / 122 500 ≈ 1,71 m².',
                                      'ru': 'F = Q / (k · Δt_o‘rt) = 209 500 / (3500 · 35) = 209 '
                                            '500 / 122 500 ≈ 1,71 m².',
                                      'en': 'F = Q / (k · Δt_o‘rt) = 209 500 / (3500 · 35) = 209 '
                                            '500 / 122 500 ≈ 1,71 m².'}},
                {'id': 'th7_q5',
                 'question_i18n': {'uz': 'Agar apparat ichida quyqa yig‘ilib k ikki barobar '
                                         'kamaysa (F va Δt_o‘rt o‘zgarmasa), issiqlik quvvati Q '
                                         'qanday o‘zgaradi?',
                                   'ru': 'Agar apparat ichida quyqa yig‘ilib k ikki barobar '
                                         'kamaysa (F va Δt_o‘rt o‘zgarmasa), issiqlik quvvati Q '
                                         'qanday o‘zgaradi?',
                                   'en': 'Agar apparat ichida quyqa yig‘ilib k ikki barobar '
                                         'kamaysa (F va Δt_o‘rt o‘zgarmasa), issiqlik quvvati Q '
                                         'qanday o‘zgaradi?'},
                 'options_i18n': {'uz': ['Ikki barobar ortadi',
                                         'Ikki barobar kamayadi',
                                         'O‘zgarmaydi',
                                         'To‘rt barobar ortadi'],
                                  'ru': ['Ikki barobar ortadi',
                                         'Ikki barobar kamayadi',
                                         'O‘zgarmaydi',
                                         'To‘rt barobar ortadi'],
                                  'en': ['Ikki barobar ortadi',
                                         'Ikki barobar kamayadi',
                                         'O‘zgarmaydi',
                                         'To‘rt barobar ortadi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Q = k · F · Δt_o‘rt bo‘lgani uchun k ikki barobar '
                                            'tushsa, uzatiladigan issiqlik quvvati ham ikki '
                                            'barobar kamayadi.',
                                      'ru': 'Q = k · F · Δt_o‘rt bo‘lgani uchun k ikki barobar '
                                            'tushsa, uzatiladigan issiqlik quvvati ham ikki '
                                            'barobar kamayadi.',
                                      'en': 'Q = k · F · Δt_o‘rt bo‘lgani uchun k ikki barobar '
                                            'tushsa, uzatiladigan issiqlik quvvati ham ikki '
                                            'barobar kamayadi.'}}]},
 {'order_index': 8,
  'title_i18n': {'uz': '8-dars. Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari',
                 'ru': 'Урок 8. Котельные установки, ПГУ, ТЭС и ТЭЦ',
                 'en': 'Lesson 8. Boilers, CCGT & Power/CHP Plants'},
  'content_i18n': {'uz': 'Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari Dars '
                         'maqsadi: Bug‘ va suv isitish qozonlarining tuzilishini, yoqilg‘i yonish '
                         'issiqligi va qozonning issiqlik balansini (FIK), qozonxona yordamchi '
                         'tugunlarini hamda IES va IEM (kogeneratsiya) farqini aniq bilish.\n'
                         '\n'
                         '## 8.1. Qozon qurilmasi qanday ishlaydi?\n'
                         '\n'
                         'X. A. Alimov (ToshDTU, 2022) va G. P. Pankratov (2-bob) darsliklariga '
                         'ko‘ra, qozon qurilmasi — bu organik yoqilg‘ining kimyoviy energiyasini '
                         'yonish orqali suvga (suv isitish qozoni) yoki yuqori bosimli bug‘ga '
                         '(bug‘ qozoni) o‘tkazib beradigan issiqlik generatoridir. Zamonaviy '
                         'energetik qozon quyidagi asosiy qizish yuzalaridan tashkil topadi: '
                         'O‘txona va ekran quvurlari: Yoqilg‘i (tabiiy gaz, ko‘mir) yonadigan '
                         'kamera; olovning nurlanish issiqligi devorlardagi suvli ekran '
                         'quvurlariga o‘tadi va suv qaynaydi. Baraban (yoki to‘g‘ri oqimli '
                         'kontur): Suv va bug‘ aralashmasini ajratib, quruq bug‘ni yuqoriga '
                         'yo‘naltiradi. Bug‘ o‘ta qizdirgich: Quruq to‘yingan bug‘ni 400–565 °C '
                         'gacha qizdiradi (faqat bug‘ qozonlarida). Suv ekonomayzeri va havo '
                         'qizdirgich («dum» yuzalari): Mo‘ridan chiqib ketayotgan tutun '
                         'gazlarining qoldiq issiqligini ushlab qolib, qozonga kirayotgan suvni va '
                         'yonish havosini oldindan isitadi — bu qozon FIK ni 8–12 % oshiradi! '
                         'O‘txona Nurlanish (qaynash) O‘ta qizdirgich Bug‘: 500–565 °C Ekonomayzer '
                         'Suvni oldindan isitish Havo qizdirgich → Mo‘ri Chiqish gazi: 120–150 °C\n'
                         '\n'
                         'gacha tushadi).\n'
                         '\n'
                         '![8.1-rasm. Gaz qozonining teskari issiqlik balansi: η_q = 100 − (q₂ + '
                         'q₃ + q₄ + q₅ + q₆)](/lessons/thermal/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Yoqilg‘i yonish issiqligi va qozonning issiqlik balansi\n'
                         '\n'
                         '1 kg qattiq/suyuq yoqilg‘i yoki 1 m³ tabiiy gaz to‘liq yonganda ajralib '
                         'chiqadigan issiqlik miqdori quyi yonish issiqligi (Qir) deyiladi. '
                         'O‘zbekistondagi tabiiy gaz uchun o‘rtacha Qir ≈ 33,5– 35,5 MJ/m³ '
                         '(8000–8500 kkal/m³), Angren qo‘ng‘ir ko‘miri uchun ~12–15 MJ/kg, mazut '
                         'uchun ~40 MJ/kg. Taqqoslash uchun shartli yoqilg‘i tushunchasi '
                         'ishlatiladi: 1 kg shartli yoqilg‘i (sh.y.) = 29,31 MJ = 7000 kkal. '
                         'Qozonning foydali ish koeffitsiyenti (ηq) odatda teskari issiqlik '
                         'balansi orqali — barcha issiqlik yo‘qotishlarini 100 % dan ayirish yo‘li '
                         'bilan aniqlanadi (Pankratov 2-bob):\n'
                         '\n'
                         '### 8.1-formula. Qozonning teskari issiqlik balansi va yoqilg‘i sarfi\n'
                         '\n'
                         '𝜂𝑞= 100 −(𝑞2 + 𝑞3 + 𝑞4 + 𝑞5 + 𝑞6) 𝐵= 𝑄𝑓 𝑄𝑖 𝑟· 𝜂𝑞 bu yerda: q2 — chiqib '
                         'ketayotgan tutun gazlari bilan yo‘qotish (eng kattasi: 4–8 %); q3 — '
                         'kimyoviy chala yonish (CO, 0–1 %); q4 — mexanik chala yonish (ko‘mirda '
                         '1–4 %, gazda 0 %); q5 — tashqi muhitga nurlanish/konveksiya (0,5–2 %); '
                         'q6 — shlak issiqligi (gazda 0 %); B — yoqilg‘i sarfi (m³/s yoki kg/s).\n'
                         '\n'
                         '## 8.3. Qozonxonaning muhim yordamchi tugunlari (Alimov,\n'
                         '\n'
                         '2022) Qozonxona faqat qozonning o‘zidan iborat emas. X. A. Alimov '
                         'qo‘llanmasiga muvofiq, barqaror ishlash uchun quyidagi uchta yordamchi '
                         'tugun bo‘lishi shart: (1) Reduksion-sovutish qurilmasi (RSQ) — yuqori '
                         'bosimli va haroratli bug‘ni texnologik iste’molchi talab qilgan pastroq '
                         'bosim/haroratga tushirib beradi; (2) Uzluksiz puflash separatori — qozon '
                         'barabanidan tuzli suvni chiqarib tashlashda hosil bo‘ladigan ikkilamchi '
                         'bug‘ni ajratib olib deaeratorga qaytaradi (issiqlikni tejaydi); (3) '
                         'Kondensat baki va deaerator — qaytib kelgan toza kondensatni yig‘ib, '
                         'yangi tozalangan suv bilan aralashtirib gazsizlantiradi.\n'
                         '\n'
                         '## 8.4. IES va IEM (kogeneratsiya) o‘rtasidagi asosiy farq\n'
                         '\n'
                         'Mezon IES (Kondensatsion elektr stansiya) IEM (Issiqlik elektr markazi) '
                         'Asosiy mahsuloti Faqat elektr energiyasi Bir vaqtning o‘zida elektr + '
                         'issiqlik Ishlatilgan bug‘ taqdiri Kondensatorda sovutilib, issiqligi '
                         'suvga/havoga chiqariladi Turbinadan olingan bug‘ shahar isitish tarmog‘i '
                         'suvini qizdiradi Yoqilg‘idan foydalanish 35–42 % (BGQ da 55–60 %) 75–85 '
                         '% (eng yuqori yoqilg‘i samaradorligi) Joylashuv talabi Yoqilg‘i va katta '
                         'suv manbai yonida Issiqlik iste’molchilariga (shahar, zavod) yaqin '
                         'joyda\n'
                         '\n'
                         '## 8.1-amaliy masala. Tabiiy gaz qozonining FIK va soatlik gaz sarfini '
                         'topish\n'
                         '\n'
                         '> **Sharti:** Tabiiy gazda (Qir = 34,0 MJ/m³) ishlaydigan suv isitish '
                         'qozonining foydali issiqlik quvvati Qf = 2,0 MW (= 2,0 MJ/s). O‘lchovlar '
                         'natijasida yo‘qotishlar aniqlandi: q2 = 6,2 %, q3 = 0,3 %, q5 = 1,5 % '
                         '(gazda q4 = q6 = 0). Qozon FIK ni va soatlik tabiiy gaz sarfini '
                         '(m³/soat) toping. Yechish:\n'
                         '>\n'
                         '> 1. Qozonning foydali ish koeffitsiyenti (8.1-formula):\n'
                         '>\n'
                         '> ηq = 100 − (6,2 + 0,3 + 1,5) = 92,0 % (0,92).\n'
                         '>\n'
                         '> 2. Sekundlik gaz sarfi:\n'
                         '>\n'
                         '> B = 2,0 / (34,0 · 0,92) = 2,0 / 31,28 = 0,06394 m³/s.\n'
                         '>\n'
                         '> 3. Soatlik gaz sarfi:\n'
                         '>\n'
                         '> Bsoat = 0,06394 · 3600 ≈ 230,2 m³/soat. Amaliy eslatma: Agar mo‘ridan '
                         'chiqayotgan tutun gazi harorati 20 °C ga oshib ketsa, q2 taxminan 1 % ga '
                         'ko‘payadi — bu esa yiliga minglab kub metr ortiqcha gaz sarfi demakdir! '
                         'Qozonxona ishlatishda 3 ta amaliy oltin qoida 1) Chiqish tutun gazi '
                         'haroratini kuzating: gaz qozonlarida me’yor 110–145 °C; har 15–20 °C '
                         'oshish ~1 % ortiqcha gaz sarfiga olib keladi. 2) Ortiqcha havo (αhavo) '
                         'balansi: havo kam bo‘lsa chala yonish (CO) va qurum hosil bo‘ladi, havo '
                         'haddan ko‘p bo‘lsa ortiqcha havo issiqlikni mo‘ridan olib chiqib ketadi '
                         '(gaz gorelkasi uchun optimal αhavo = 1,05–1,15). 3) Kondensatni albatta '
                         'qaytaring: 80–90 °C li toza kondensatni qozonga qaytarish ham suv '
                         'tozalash xarajatini, ham gaz sarfini 10–15 % kamaytiradi. 8-dars '
                         'bo‘yicha esda tuting Qozon FIK ni aniqlashda eng katta yo‘qotish — '
                         'mo‘ridan chiqib ketayotgan tutun gazlari issiqligi (q2). Zamonaviy gaz '
                         'qozonlarining me’yoriy FIK 90–94 % ni tashkil etadi (kondensatsion '
                         'qozonlarda yanada yuqori). IEM (kogeneratsiya) kondensator yo‘qotishini '
                         'shahar isitishiga yo‘naltirib, yoqilg‘idan foydalanishni 75–85 % ga '
                         'yetkazadi. O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Qozonda ekonomayzer nima vazifani bajaradi va u qayerda '
                         'joylashadi?\n'
                         '>\n'
                         '> 2. Nega tabiiy gazda ishlaydigan qozonlarda q4 va q6 nolga teng '
                         'bo‘ladi?\n'
                         '>\n'
                         '> 3. IES va IEM o‘rtasidagi asosiy texnik-iqtisodiy farq nimada?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         '\\eta_q = 100 - (q_2 + q_3 + q_4 + q_5 + q_6), \\qquad B = '
                         '\\frac{Q_q}{Q_i^r \\cdot \\eta_q}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '31–33-sahifalar.*',
                   'ru': 'Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari Dars '
                         'maqsadi: Bug‘ va suv isitish qozonlarining tuzilishini, yoqilg‘i yonish '
                         'issiqligi va qozonning issiqlik balansini (FIK), qozonxona yordamchi '
                         'tugunlarini hamda IES va IEM (kogeneratsiya) farqini aniq bilish.\n'
                         '\n'
                         '## 8.1. Qozon qurilmasi qanday ishlaydi?\n'
                         '\n'
                         'X. A. Alimov (ToshDTU, 2022) va G. P. Pankratov (2-bob) darsliklariga '
                         'ko‘ra, qozon qurilmasi — bu organik yoqilg‘ining kimyoviy energiyasini '
                         'yonish orqali suvga (suv isitish qozoni) yoki yuqori bosimli bug‘ga '
                         '(bug‘ qozoni) o‘tkazib beradigan issiqlik generatoridir. Zamonaviy '
                         'energetik qozon quyidagi asosiy qizish yuzalaridan tashkil topadi: '
                         'O‘txona va ekran quvurlari: Yoqilg‘i (tabiiy gaz, ko‘mir) yonadigan '
                         'kamera; olovning nurlanish issiqligi devorlardagi suvli ekran '
                         'quvurlariga o‘tadi va suv qaynaydi. Baraban (yoki to‘g‘ri oqimli '
                         'kontur): Suv va bug‘ aralashmasini ajratib, quruq bug‘ni yuqoriga '
                         'yo‘naltiradi. Bug‘ o‘ta qizdirgich: Quruq to‘yingan bug‘ni 400–565 °C '
                         'gacha qizdiradi (faqat bug‘ qozonlarida). Suv ekonomayzeri va havo '
                         'qizdirgich («dum» yuzalari): Mo‘ridan chiqib ketayotgan tutun '
                         'gazlarining qoldiq issiqligini ushlab qolib, qozonga kirayotgan suvni va '
                         'yonish havosini oldindan isitadi — bu qozon FIK ni 8–12 % oshiradi! '
                         'O‘txona Nurlanish (qaynash) O‘ta qizdirgich Bug‘: 500–565 °C Ekonomayzer '
                         'Suvni oldindan isitish Havo qizdirgich → Mo‘ri Chiqish gazi: 120–150 °C\n'
                         '\n'
                         'gacha tushadi).\n'
                         '\n'
                         '![8.1-rasm. Gaz qozonining teskari issiqlik balansi: η_q = 100 − (q₂ + '
                         'q₃ + q₄ + q₅ + q₆)](/lessons/thermal/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Yoqilg‘i yonish issiqligi va qozonning issiqlik balansi\n'
                         '\n'
                         '1 kg qattiq/suyuq yoqilg‘i yoki 1 m³ tabiiy gaz to‘liq yonganda ajralib '
                         'chiqadigan issiqlik miqdori quyi yonish issiqligi (Qir) deyiladi. '
                         'O‘zbekistondagi tabiiy gaz uchun o‘rtacha Qir ≈ 33,5– 35,5 MJ/m³ '
                         '(8000–8500 kkal/m³), Angren qo‘ng‘ir ko‘miri uchun ~12–15 MJ/kg, mazut '
                         'uchun ~40 MJ/kg. Taqqoslash uchun shartli yoqilg‘i tushunchasi '
                         'ishlatiladi: 1 kg shartli yoqilg‘i (sh.y.) = 29,31 MJ = 7000 kkal. '
                         'Qozonning foydali ish koeffitsiyenti (ηq) odatda teskari issiqlik '
                         'balansi orqali — barcha issiqlik yo‘qotishlarini 100 % dan ayirish yo‘li '
                         'bilan aniqlanadi (Pankratov 2-bob):\n'
                         '\n'
                         '### 8.1-formula. Qozonning teskari issiqlik balansi va yoqilg‘i sarfi\n'
                         '\n'
                         '𝜂𝑞= 100 −(𝑞2 + 𝑞3 + 𝑞4 + 𝑞5 + 𝑞6) 𝐵= 𝑄𝑓 𝑄𝑖 𝑟· 𝜂𝑞 bu yerda: q2 — chiqib '
                         'ketayotgan tutun gazlari bilan yo‘qotish (eng kattasi: 4–8 %); q3 — '
                         'kimyoviy chala yonish (CO, 0–1 %); q4 — mexanik chala yonish (ko‘mirda '
                         '1–4 %, gazda 0 %); q5 — tashqi muhitga nurlanish/konveksiya (0,5–2 %); '
                         'q6 — shlak issiqligi (gazda 0 %); B — yoqilg‘i sarfi (m³/s yoki kg/s).\n'
                         '\n'
                         '## 8.3. Qozonxonaning muhim yordamchi tugunlari (Alimov,\n'
                         '\n'
                         '2022) Qozonxona faqat qozonning o‘zidan iborat emas. X. A. Alimov '
                         'qo‘llanmasiga muvofiq, barqaror ishlash uchun quyidagi uchta yordamchi '
                         'tugun bo‘lishi shart: (1) Reduksion-sovutish qurilmasi (RSQ) — yuqori '
                         'bosimli va haroratli bug‘ni texnologik iste’molchi talab qilgan pastroq '
                         'bosim/haroratga tushirib beradi; (2) Uzluksiz puflash separatori — qozon '
                         'barabanidan tuzli suvni chiqarib tashlashda hosil bo‘ladigan ikkilamchi '
                         'bug‘ni ajratib olib deaeratorga qaytaradi (issiqlikni tejaydi); (3) '
                         'Kondensat baki va deaerator — qaytib kelgan toza kondensatni yig‘ib, '
                         'yangi tozalangan suv bilan aralashtirib gazsizlantiradi.\n'
                         '\n'
                         '## 8.4. IES va IEM (kogeneratsiya) o‘rtasidagi asosiy farq\n'
                         '\n'
                         'Mezon IES (Kondensatsion elektr stansiya) IEM (Issiqlik elektr markazi) '
                         'Asosiy mahsuloti Faqat elektr energiyasi Bir vaqtning o‘zida elektr + '
                         'issiqlik Ishlatilgan bug‘ taqdiri Kondensatorda sovutilib, issiqligi '
                         'suvga/havoga chiqariladi Turbinadan olingan bug‘ shahar isitish tarmog‘i '
                         'suvini qizdiradi Yoqilg‘idan foydalanish 35–42 % (BGQ da 55–60 %) 75–85 '
                         '% (eng yuqori yoqilg‘i samaradorligi) Joylashuv talabi Yoqilg‘i va katta '
                         'suv manbai yonida Issiqlik iste’molchilariga (shahar, zavod) yaqin '
                         'joyda\n'
                         '\n'
                         '## 8.1-amaliy masala. Tabiiy gaz qozonining FIK va soatlik gaz sarfini '
                         'topish\n'
                         '\n'
                         '> **Sharti:** Tabiiy gazda (Qir = 34,0 MJ/m³) ishlaydigan suv isitish '
                         'qozonining foydali issiqlik quvvati Qf = 2,0 MW (= 2,0 MJ/s). O‘lchovlar '
                         'natijasida yo‘qotishlar aniqlandi: q2 = 6,2 %, q3 = 0,3 %, q5 = 1,5 % '
                         '(gazda q4 = q6 = 0). Qozon FIK ni va soatlik tabiiy gaz sarfini '
                         '(m³/soat) toping. Yechish:\n'
                         '>\n'
                         '> 1. Qozonning foydali ish koeffitsiyenti (8.1-formula):\n'
                         '>\n'
                         '> ηq = 100 − (6,2 + 0,3 + 1,5) = 92,0 % (0,92).\n'
                         '>\n'
                         '> 2. Sekundlik gaz sarfi:\n'
                         '>\n'
                         '> B = 2,0 / (34,0 · 0,92) = 2,0 / 31,28 = 0,06394 m³/s.\n'
                         '>\n'
                         '> 3. Soatlik gaz sarfi:\n'
                         '>\n'
                         '> Bsoat = 0,06394 · 3600 ≈ 230,2 m³/soat. Amaliy eslatma: Agar mo‘ridan '
                         'chiqayotgan tutun gazi harorati 20 °C ga oshib ketsa, q2 taxminan 1 % ga '
                         'ko‘payadi — bu esa yiliga minglab kub metr ortiqcha gaz sarfi demakdir! '
                         'Qozonxona ishlatishda 3 ta amaliy oltin qoida 1) Chiqish tutun gazi '
                         'haroratini kuzating: gaz qozonlarida me’yor 110–145 °C; har 15–20 °C '
                         'oshish ~1 % ortiqcha gaz sarfiga olib keladi. 2) Ortiqcha havo (αhavo) '
                         'balansi: havo kam bo‘lsa chala yonish (CO) va qurum hosil bo‘ladi, havo '
                         'haddan ko‘p bo‘lsa ortiqcha havo issiqlikni mo‘ridan olib chiqib ketadi '
                         '(gaz gorelkasi uchun optimal αhavo = 1,05–1,15). 3) Kondensatni albatta '
                         'qaytaring: 80–90 °C li toza kondensatni qozonga qaytarish ham suv '
                         'tozalash xarajatini, ham gaz sarfini 10–15 % kamaytiradi. 8-dars '
                         'bo‘yicha esda tuting Qozon FIK ni aniqlashda eng katta yo‘qotish — '
                         'mo‘ridan chiqib ketayotgan tutun gazlari issiqligi (q2). Zamonaviy gaz '
                         'qozonlarining me’yoriy FIK 90–94 % ni tashkil etadi (kondensatsion '
                         'qozonlarda yanada yuqori). IEM (kogeneratsiya) kondensator yo‘qotishini '
                         'shahar isitishiga yo‘naltirib, yoqilg‘idan foydalanishni 75–85 % ga '
                         'yetkazadi. O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Qozonda ekonomayzer nima vazifani bajaradi va u qayerda '
                         'joylashadi?\n'
                         '>\n'
                         '> 2. Nega tabiiy gazda ishlaydigan qozonlarda q4 va q6 nolga teng '
                         'bo‘ladi?\n'
                         '>\n'
                         '> 3. IES va IEM o‘rtasidagi asosiy texnik-iqtisodiy farq nimada?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         '\\eta_q = 100 - (q_2 + q_3 + q_4 + q_5 + q_6), \\qquad B = '
                         '\\frac{Q_q}{Q_i^r \\cdot \\eta_q}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '31–33-sahifalar.*',
                   'en': 'Qozon qurilmalari, bug‘-gaz turbinalari hamda IES va IEM asoslari Dars '
                         'maqsadi: Bug‘ va suv isitish qozonlarining tuzilishini, yoqilg‘i yonish '
                         'issiqligi va qozonning issiqlik balansini (FIK), qozonxona yordamchi '
                         'tugunlarini hamda IES va IEM (kogeneratsiya) farqini aniq bilish.\n'
                         '\n'
                         '## 8.1. Qozon qurilmasi qanday ishlaydi?\n'
                         '\n'
                         'X. A. Alimov (ToshDTU, 2022) va G. P. Pankratov (2-bob) darsliklariga '
                         'ko‘ra, qozon qurilmasi — bu organik yoqilg‘ining kimyoviy energiyasini '
                         'yonish orqali suvga (suv isitish qozoni) yoki yuqori bosimli bug‘ga '
                         '(bug‘ qozoni) o‘tkazib beradigan issiqlik generatoridir. Zamonaviy '
                         'energetik qozon quyidagi asosiy qizish yuzalaridan tashkil topadi: '
                         'O‘txona va ekran quvurlari: Yoqilg‘i (tabiiy gaz, ko‘mir) yonadigan '
                         'kamera; olovning nurlanish issiqligi devorlardagi suvli ekran '
                         'quvurlariga o‘tadi va suv qaynaydi. Baraban (yoki to‘g‘ri oqimli '
                         'kontur): Suv va bug‘ aralashmasini ajratib, quruq bug‘ni yuqoriga '
                         'yo‘naltiradi. Bug‘ o‘ta qizdirgich: Quruq to‘yingan bug‘ni 400–565 °C '
                         'gacha qizdiradi (faqat bug‘ qozonlarida). Suv ekonomayzeri va havo '
                         'qizdirgich («dum» yuzalari): Mo‘ridan chiqib ketayotgan tutun '
                         'gazlarining qoldiq issiqligini ushlab qolib, qozonga kirayotgan suvni va '
                         'yonish havosini oldindan isitadi — bu qozon FIK ni 8–12 % oshiradi! '
                         'O‘txona Nurlanish (qaynash) O‘ta qizdirgich Bug‘: 500–565 °C Ekonomayzer '
                         'Suvni oldindan isitish Havo qizdirgich → Mo‘ri Chiqish gazi: 120–150 °C\n'
                         '\n'
                         'gacha tushadi).\n'
                         '\n'
                         '![8.1-rasm. Gaz qozonining teskari issiqlik balansi: η_q = 100 − (q₂ + '
                         'q₃ + q₄ + q₅ + q₆)](/lessons/thermal/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Yoqilg‘i yonish issiqligi va qozonning issiqlik balansi\n'
                         '\n'
                         '1 kg qattiq/suyuq yoqilg‘i yoki 1 m³ tabiiy gaz to‘liq yonganda ajralib '
                         'chiqadigan issiqlik miqdori quyi yonish issiqligi (Qir) deyiladi. '
                         'O‘zbekistondagi tabiiy gaz uchun o‘rtacha Qir ≈ 33,5– 35,5 MJ/m³ '
                         '(8000–8500 kkal/m³), Angren qo‘ng‘ir ko‘miri uchun ~12–15 MJ/kg, mazut '
                         'uchun ~40 MJ/kg. Taqqoslash uchun shartli yoqilg‘i tushunchasi '
                         'ishlatiladi: 1 kg shartli yoqilg‘i (sh.y.) = 29,31 MJ = 7000 kkal. '
                         'Qozonning foydali ish koeffitsiyenti (ηq) odatda teskari issiqlik '
                         'balansi orqali — barcha issiqlik yo‘qotishlarini 100 % dan ayirish yo‘li '
                         'bilan aniqlanadi (Pankratov 2-bob):\n'
                         '\n'
                         '### 8.1-formula. Qozonning teskari issiqlik balansi va yoqilg‘i sarfi\n'
                         '\n'
                         '𝜂𝑞= 100 −(𝑞2 + 𝑞3 + 𝑞4 + 𝑞5 + 𝑞6) 𝐵= 𝑄𝑓 𝑄𝑖 𝑟· 𝜂𝑞 bu yerda: q2 — chiqib '
                         'ketayotgan tutun gazlari bilan yo‘qotish (eng kattasi: 4–8 %); q3 — '
                         'kimyoviy chala yonish (CO, 0–1 %); q4 — mexanik chala yonish (ko‘mirda '
                         '1–4 %, gazda 0 %); q5 — tashqi muhitga nurlanish/konveksiya (0,5–2 %); '
                         'q6 — shlak issiqligi (gazda 0 %); B — yoqilg‘i sarfi (m³/s yoki kg/s).\n'
                         '\n'
                         '## 8.3. Qozonxonaning muhim yordamchi tugunlari (Alimov,\n'
                         '\n'
                         '2022) Qozonxona faqat qozonning o‘zidan iborat emas. X. A. Alimov '
                         'qo‘llanmasiga muvofiq, barqaror ishlash uchun quyidagi uchta yordamchi '
                         'tugun bo‘lishi shart: (1) Reduksion-sovutish qurilmasi (RSQ) — yuqori '
                         'bosimli va haroratli bug‘ni texnologik iste’molchi talab qilgan pastroq '
                         'bosim/haroratga tushirib beradi; (2) Uzluksiz puflash separatori — qozon '
                         'barabanidan tuzli suvni chiqarib tashlashda hosil bo‘ladigan ikkilamchi '
                         'bug‘ni ajratib olib deaeratorga qaytaradi (issiqlikni tejaydi); (3) '
                         'Kondensat baki va deaerator — qaytib kelgan toza kondensatni yig‘ib, '
                         'yangi tozalangan suv bilan aralashtirib gazsizlantiradi.\n'
                         '\n'
                         '## 8.4. IES va IEM (kogeneratsiya) o‘rtasidagi asosiy farq\n'
                         '\n'
                         'Mezon IES (Kondensatsion elektr stansiya) IEM (Issiqlik elektr markazi) '
                         'Asosiy mahsuloti Faqat elektr energiyasi Bir vaqtning o‘zida elektr + '
                         'issiqlik Ishlatilgan bug‘ taqdiri Kondensatorda sovutilib, issiqligi '
                         'suvga/havoga chiqariladi Turbinadan olingan bug‘ shahar isitish tarmog‘i '
                         'suvini qizdiradi Yoqilg‘idan foydalanish 35–42 % (BGQ da 55–60 %) 75–85 '
                         '% (eng yuqori yoqilg‘i samaradorligi) Joylashuv talabi Yoqilg‘i va katta '
                         'suv manbai yonida Issiqlik iste’molchilariga (shahar, zavod) yaqin '
                         'joyda\n'
                         '\n'
                         '## 8.1-amaliy masala. Tabiiy gaz qozonining FIK va soatlik gaz sarfini '
                         'topish\n'
                         '\n'
                         '> **Sharti:** Tabiiy gazda (Qir = 34,0 MJ/m³) ishlaydigan suv isitish '
                         'qozonining foydali issiqlik quvvati Qf = 2,0 MW (= 2,0 MJ/s). O‘lchovlar '
                         'natijasida yo‘qotishlar aniqlandi: q2 = 6,2 %, q3 = 0,3 %, q5 = 1,5 % '
                         '(gazda q4 = q6 = 0). Qozon FIK ni va soatlik tabiiy gaz sarfini '
                         '(m³/soat) toping. Yechish:\n'
                         '>\n'
                         '> 1. Qozonning foydali ish koeffitsiyenti (8.1-formula):\n'
                         '>\n'
                         '> ηq = 100 − (6,2 + 0,3 + 1,5) = 92,0 % (0,92).\n'
                         '>\n'
                         '> 2. Sekundlik gaz sarfi:\n'
                         '>\n'
                         '> B = 2,0 / (34,0 · 0,92) = 2,0 / 31,28 = 0,06394 m³/s.\n'
                         '>\n'
                         '> 3. Soatlik gaz sarfi:\n'
                         '>\n'
                         '> Bsoat = 0,06394 · 3600 ≈ 230,2 m³/soat. Amaliy eslatma: Agar mo‘ridan '
                         'chiqayotgan tutun gazi harorati 20 °C ga oshib ketsa, q2 taxminan 1 % ga '
                         'ko‘payadi — bu esa yiliga minglab kub metr ortiqcha gaz sarfi demakdir! '
                         'Qozonxona ishlatishda 3 ta amaliy oltin qoida 1) Chiqish tutun gazi '
                         'haroratini kuzating: gaz qozonlarida me’yor 110–145 °C; har 15–20 °C '
                         'oshish ~1 % ortiqcha gaz sarfiga olib keladi. 2) Ortiqcha havo (αhavo) '
                         'balansi: havo kam bo‘lsa chala yonish (CO) va qurum hosil bo‘ladi, havo '
                         'haddan ko‘p bo‘lsa ortiqcha havo issiqlikni mo‘ridan olib chiqib ketadi '
                         '(gaz gorelkasi uchun optimal αhavo = 1,05–1,15). 3) Kondensatni albatta '
                         'qaytaring: 80–90 °C li toza kondensatni qozonga qaytarish ham suv '
                         'tozalash xarajatini, ham gaz sarfini 10–15 % kamaytiradi. 8-dars '
                         'bo‘yicha esda tuting Qozon FIK ni aniqlashda eng katta yo‘qotish — '
                         'mo‘ridan chiqib ketayotgan tutun gazlari issiqligi (q2). Zamonaviy gaz '
                         'qozonlarining me’yoriy FIK 90–94 % ni tashkil etadi (kondensatsion '
                         'qozonlarda yanada yuqori). IEM (kogeneratsiya) kondensator yo‘qotishini '
                         'shahar isitishiga yo‘naltirib, yoqilg‘idan foydalanishni 75–85 % ga '
                         'yetkazadi. O‘zini tekshirish savollari:\n'
                         '>\n'
                         '> 1. Qozonda ekonomayzer nima vazifani bajaradi va u qayerda '
                         'joylashadi?\n'
                         '>\n'
                         '> 2. Nega tabiiy gazda ishlaydigan qozonlarda q4 va q6 nolga teng '
                         'bo‘ladi?\n'
                         '>\n'
                         '> 3. IES va IEM o‘rtasidagi asosiy texnik-iqtisodiy farq nimada?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         '\\eta_q = 100 - (q_2 + q_3 + q_4 + q_5 + q_6), \\qquad B = '
                         '\\frac{Q_q}{Q_i^r \\cdot \\eta_q}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '31–33-sahifalar.*'},
  'formulas': [{'symbol': 'η_q',
                'expression': 'η_q = 100 − (q_2 + q_3 + q_4 + q_5 + q_6)',
                'unit': '%',
                'description_i18n': {'uz': 'Qozonning teskari issiqlik balansi',
                                     'ru': 'Qozonning teskari issiqlik balansi',
                                     'en': 'Qozonning teskari issiqlik balansi'}},
               {'symbol': 'B',
                'expression': 'B = Q_f / (Q_i^r · η_q)',
                'unit': 'm³/s (kg/s)',
                'description_i18n': {'uz': 'Qozonning yoqilg‘i sarfi',
                                     'ru': 'Qozonning yoqilg‘i sarfi',
                                     'en': 'Qozonning yoqilg‘i sarfi'}}],
  'quiz_data': [{'id': 'th8_q1',
                 'question_i18n': {'uz': 'Qozonda suv ekonomayzeri qanday vazifani bajaradi?',
                                   'ru': 'Qozonda suv ekonomayzeri qanday vazifani bajaradi?',
                                   'en': 'Qozonda suv ekonomayzeri qanday vazifani bajaradi?'},
                 'options_i18n': {'uz': ['Yoqilg‘ini maydalaydi',
                                         'Chiqib ketayotgan tutun gazlari issiqligi hisobiga '
                                         'qozonga kirayotgan suvni oldindan isitadi',
                                         'Bug‘ bosimini tushiradi',
                                         'Suvdan kislorodni chiqaradi'],
                                  'ru': ['Yoqilg‘ini maydalaydi',
                                         'Chiqib ketayotgan tutun gazlari issiqligi hisobiga '
                                         'qozonga kirayotgan suvni oldindan isitadi',
                                         'Bug‘ bosimini tushiradi',
                                         'Suvdan kislorodni chiqaradi'],
                                  'en': ['Yoqilg‘ini maydalaydi',
                                         'Chiqib ketayotgan tutun gazlari issiqligi hisobiga '
                                         'qozonga kirayotgan suvni oldindan isitadi',
                                         'Bug‘ bosimini tushiradi',
                                         'Suvdan kislorodni chiqaradi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Ekonomayzer «dum» yuzasi bo‘lib, tutun gazlari '
                                            'issiqligidan foydalanib qozon FIK ni oshiradi.',
                                      'ru': 'Ekonomayzer «dum» yuzasi bo‘lib, tutun gazlari '
                                            'issiqligidan foydalanib qozon FIK ni oshiradi.',
                                      'en': 'Ekonomayzer «dum» yuzasi bo‘lib, tutun gazlari '
                                            'issiqligidan foydalanib qozon FIK ni oshiradi.'}},
                {'id': 'th8_q2',
                 'question_i18n': {'uz': 'Tabiiy gazda ishlaydigan qozonda qaysi issiqlik '
                                         'yo‘qotishlari nolga teng bo‘ladi?',
                                   'ru': 'Tabiiy gazda ishlaydigan qozonda qaysi issiqlik '
                                         'yo‘qotishlari nolga teng bo‘ladi?',
                                   'en': 'Tabiiy gazda ishlaydigan qozonda qaysi issiqlik '
                                         'yo‘qotishlari nolga teng bo‘ladi?'},
                 'options_i18n': {'uz': ['q2 va q5',
                                         'q3 va q5',
                                         'q4 (mexanik chala yonish) va q6 (shlak issiqligi)',
                                         'q2 va q3'],
                                  'ru': ['q2 va q5',
                                         'q3 va q5',
                                         'q4 (mexanik chala yonish) va q6 (shlak issiqligi)',
                                         'q2 va q3'],
                                  'en': ['q2 va q5',
                                         'q3 va q5',
                                         'q4 (mexanik chala yonish) va q6 (shlak issiqligi)',
                                         'q2 va q3']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Tabiiy gazda qattiq qoldiq va shlak bo‘lmagani uchun '
                                            'q4 = 0 va q6 = 0.',
                                      'ru': 'Tabiiy gazda qattiq qoldiq va shlak bo‘lmagani uchun '
                                            'q4 = 0 va q6 = 0.',
                                      'en': 'Tabiiy gazda qattiq qoldiq va shlak bo‘lmagani uchun '
                                            'q4 = 0 va q6 = 0.'}},
                {'id': 'th8_q3',
                 'question_i18n': {'uz': 'Gaz qozonida q2 = 6,2%, q3 = 0,3%, q5 = 1,5% (q4 = q6 = '
                                         '0). Qozonning foydali ish koeffitsiyenti η_q nechaga '
                                         'teng?',
                                   'ru': 'Gaz qozonida q2 = 6,2%, q3 = 0,3%, q5 = 1,5% (q4 = q6 = '
                                         '0). Qozonning foydali ish koeffitsiyenti η_q nechaga '
                                         'teng?',
                                   'en': 'Gaz qozonida q2 = 6,2%, q3 = 0,3%, q5 = 1,5% (q4 = q6 = '
                                         '0). Qozonning foydali ish koeffitsiyenti η_q nechaga '
                                         'teng?'},
                 'options_i18n': {'uz': ['88,0%', '90,5%', '92,0%', '93,8%'],
                                  'ru': ['88,0%', '90,5%', '92,0%', '93,8%'],
                                  'en': ['88,0%', '90,5%', '92,0%', '93,8%']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'η_q = 100 − (6,2 + 0,3 + 1,5) = 92,0%.',
                                      'ru': 'η_q = 100 − (6,2 + 0,3 + 1,5) = 92,0%.',
                                      'en': 'η_q = 100 − (6,2 + 0,3 + 1,5) = 92,0%.'}},
                {'id': 'th8_q4',
                 'question_i18n': {'uz': 'Gaz gorelkasi uchun optimal ortiqcha havo koeffitsiyenti '
                                         '(α_havo) qaysi oraliqda bo‘lishi kerak?',
                                   'ru': 'Gaz gorelkasi uchun optimal ortiqcha havo koeffitsiyenti '
                                         '(α_havo) qaysi oraliqda bo‘lishi kerak?',
                                   'en': 'Gaz gorelkasi uchun optimal ortiqcha havo koeffitsiyenti '
                                         '(α_havo) qaysi oraliqda bo‘lishi kerak?'},
                 'options_i18n': {'uz': ['0,70–0,85', '1,05–1,15', '1,80–2,20', '3,0–4,0'],
                                  'ru': ['0,70–0,85', '1,05–1,15', '1,80–2,20', '3,0–4,0'],
                                  'en': ['0,70–0,85', '1,05–1,15', '1,80–2,20', '3,0–4,0']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'α_havo = 1,05–1,15 bo‘lganda ham kimyoviy chala '
                                            'yonish (CO), ham ortiqcha havo bilan issiqlik chiqib '
                                            'ketishi minimal bo‘ladi.',
                                      'ru': 'α_havo = 1,05–1,15 bo‘lganda ham kimyoviy chala '
                                            'yonish (CO), ham ortiqcha havo bilan issiqlik chiqib '
                                            'ketishi minimal bo‘ladi.',
                                      'en': 'α_havo = 1,05–1,15 bo‘lganda ham kimyoviy chala '
                                            'yonish (CO), ham ortiqcha havo bilan issiqlik chiqib '
                                            'ketishi minimal bo‘ladi.'}},
                {'id': 'th8_q5',
                 'question_i18n': {'uz': '1 kg shartli yoqilg‘ining (sh.y.) yonish issiqligi SI '
                                         'tizimida nechaga teng?',
                                   'ru': '1 kg shartli yoqilg‘ining (sh.y.) yonish issiqligi SI '
                                         'tizimida nechaga teng?',
                                   'en': '1 kg shartli yoqilg‘ining (sh.y.) yonish issiqligi SI '
                                         'tizimida nechaga teng?'},
                 'options_i18n': {'uz': ['14,5 MJ', '29,31 MJ (7000 kkal)', '34,0 MJ', '41,87 MJ'],
                                  'ru': ['14,5 MJ', '29,31 MJ (7000 kkal)', '34,0 MJ', '41,87 MJ'],
                                  'en': ['14,5 MJ', '29,31 MJ (7000 kkal)', '34,0 MJ', '41,87 MJ']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Xalqaro va milliy energetik hisobda 1 kg shartli '
                                            'yoqilg‘i = 29,31 MJ = 7000 kkal.',
                                      'ru': 'Xalqaro va milliy energetik hisobda 1 kg shartli '
                                            'yoqilg‘i = 29,31 MJ = 7000 kkal.',
                                      'en': 'Xalqaro va milliy energetik hisobda 1 kg shartli '
                                            'yoqilg‘i = 29,31 MJ = 7000 kkal.'}}]},
 {'order_index': 9,
  'title_i18n': {'uz': '9-dars. Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ '
                       'me’yorlari',
                 'ru': 'Урок 9. Тепловые сети, теплопотери зданий и нормы ШНК',
                 'en': 'Lesson 9. District Heating Networks, Building Heat Loss & ShNQ Standards'},
  'content_i18n': {'uz': 'Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
                         'Dars maqsadi: O‘zbekistonning ShNQ 2.04.07-22 («Issiqlik tarmoqlari») va '
                         'ShNQ 2.01.18-24 me’yoriy talablarini bilish, issiqlik tarmoqlarining '
                         'tuzilishini tushunish hamda bino issiqlik yo‘qotishlarini hisoblash '
                         'asoslarini egallash.\n'
                         '\n'
                         '## 9.1. Issiqlik tarmoqlari tasnifi (ShNQ 2.04.07-22 bo‘yicha)\n'
                         '\n'
                         'Qozonxona yoki IEM da ishlab chiqarilgan issiqlik energiyasini turar joy '
                         'va korxonalarga yetkazib beruvchi quvurlar, nasos stansiyalari va '
                         'issiqlik punktlari majmui issiqlik tarmog‘i deyiladi. O‘zbekiston '
                         'Respublikasida ushbu soha ShNQ 2.04.07-22 «Issiqlik tarmoqlari» '
                         '(Qurilish vazirining 10.11.2022 yildagi 198-son buyrug‘i, Adliya '
                         'vazirligi hisob raqami №125) bilan tartibga solinadi. ShNQ 2.04.07-22 '
                         'qo‘llanish doirasi: harorati 200 °C gacha va bosimi Py = 2,5 MPa gacha '
                         'bo‘lgan issiq suv hamda harorati 350 °C gacha va bosimi Py = 4,0 MPa '
                         'gacha bo‘lgan suv bug‘ini tashuvchi tarmoqlarni loyihalash qoidalarini '
                         'belgilaydi. Vazifasiga ko‘ra tarmoqlar uch bosqichga bo‘linadi:\n'
                         '\n'
                         '1. Magistral issiqlik tarmoqlari: Issiqlik manbaidan (IEM/qozonxona) '
                         'turar joy mavzelari va yirik\n'
                         '\n'
                         'korxonalarga kirish joyigacha bo‘lgan katta diametrli asosiy quvurlar.\n'
                         '\n'
                         '2. Taqsimlovchi tarmoqlar: Mavze va korxona hududi ichida markaziy '
                         'issiqlik punktidan (MIP)\n'
                         '\n'
                         'tarqaluvchi quvurlar.\n'
                         '\n'
                         '3. Tarmoqlanish (ulash liniyasi): Alohida bino va inshootning individual '
                         'issiqlik punktigacha (ITP)\n'
                         '\n'
                         'keladigan uchastka. IEM / Qozonxona Ta’minlovchi: 95–130 °C Qaytuvchi: '
                         '50–70 °C Magistral (issiq) ITP / ABT tuguni IAA + Avtomatika + Issiqlik '
                         'hisoblagichi 70–85 °C Bino isitish tizimi Radiatorlar, iliq pol va issiq '
                         'suv (IGT)\n'
                         '\n'
                         'ShNQ 2.04.07-22 da zamonaviy binolar uchun avtomatlashtirilgan boshqaruv '
                         'tuguni (ABT) tushunchasi kiritilgan: u binoning issiqlik tizimini '
                         'tarmoqqa ulash nuqtasida o‘rnatilib, tashqi havo haroratiga qarab '
                         'harorat va gidravlik rejimni avtomatik rostlaydi hamda issiqlik '
                         'energiyasini aniq hisobga oladi. O‘zbekistonda hozirda ochiq tizimlardan '
                         '(radiator suvi jo‘mrakdan oqadigan eski tizim) yopiq tizimlarga (ITP da '
                         'plastinkali boyler orqali toza ichimlik suvini qizdirish) o‘tish ustuvor '
                         'hisoblanadi.\n'
                         '\n'
                         "![9.1-rasm. Binoning issiqlik yo'qotish tuzilmasi va ShNQ 2.01.18-24 "
                         "qavatlar bo'yicha solishtirma "
                         'sarfi](/lessons/thermal/dars09_rasm01.png)\n'
                         '\n'
                         '## 9.2. Binolarning issiqlik yo‘qotishlari (Malyavina, 2007)\n'
                         '\n'
                         'Isitish tizimi to‘g‘ri ishlashi uchun qishda binodan qancha issiqlik '
                         'tashqariga chiqib ketayotganini bilish kerak. Ye. G. Malyavina '
                         '(*Binolarning issiqlik yo‘qotishlari*) qo‘llanmasiga ko‘ra, binoning '
                         'umumiy issiqlik yo‘qotishi ikkita asosiy tarkibiy qismdan iborat: '
                         'Transmissiya issiqlik yo‘qotishi (Qtr): Tashqi devorlar, derazalar, tom, '
                         'eshiklar va poydevor orqali issiqlik uzatish yo‘li bilan chiqib '
                         'ketadigan issiqlik. Infiltratsiya (shamollatish) issiqlik yo‘qotishi '
                         '(Qinf): Deraza tirqishlari va shamollatish kanallari orqali xonaga '
                         'kiradigan sovuq tashqi havoni xona haroratigacha (+20 °C) isitishga '
                         'sarflanadigan issiqlik.\n'
                         '\n'
                         '### 9.1-formula. Bino to‘suvchi konstruksiyalaridan transmissiya '
                         'issiqlik yo‘qotishi\n'
                         '\n'
                         '𝑄tr = ∑𝐹𝑖 𝑅0𝑖 · (𝑡ichki −𝑡tashqi) · 𝑛 bu yerda: Fi — har bir '
                         'konstruksiya (devor, deraza, tom) yuzasi (m²); R0i — uning umumiy '
                         'issiqlik uzatish qarshiligi (m²·K/W); tichki — xona hisobiy harorati '
                         '(odatda +20 °C); ttashqi — hududning eng sovuq 5 kunlik harorati '
                         '(Toshkent uchun −15 °C atrofida); n — tashqi muhitga nisbatan tuzatish '
                         'koeffitsiyenti (tashqi devor/deraza uchun n = 1,0).\n'
                         '\n'
                         '## 9.3. ShNQ 2.01.18-24 bo‘yicha energiya sarfi normalari\n'
                         '\n'
                         'O‘zbekistonda binolarni isitish va shamollatishga sarflanadigan energiya '
                         'miqdori ShNQ 2.01.18-24 (Qurilish va uy-joy kommunal xo‘jaligi '
                         'vazirining 14.01.2025 yildagi 01/2-4-son buyrug‘i, Adliya vazirligi '
                         '№330) bilan me’yorlanadi. Normativ ko‘rsatkich hududning isitish mavsumi '
                         'gradus- sutkasi (Dd, °C·sutka) ga qarab belgilanadi. Quyida hujjatning '
                         '2-jadvalidan amaliy misollar keltirilgan: Bino turi (ShNQ 2.01.18-24, 2- '
                         'jadval) Dd ≤ 2000 (W/m²) 2000 < Dd ≤ 3000 (W/m²) Dd > 3000 (W/m²) '
                         'Maktabgacha ta’lim tashkilotlari (1 qavatli) 100 110 Maktabgacha ta’lim '
                         'tashkilotlari (2 qavatli) Umumta’lim maktablari (2 qavatli) Umumta’lim '
                         'maktablari (3 qavatli) Akademik litsey va kollejlar (2 qavatli) Akademik '
                         'litsey va kollejlar (3 qavatli)\n'
                         '\n'
                         '**Xulosa:** Qavatlar soni ortishi bilan binoning ixchamligi oshadi va 1 '
                         'm² maydonga to‘g‘ri keladigan normativ issiqlik sarfi (qov) sezilarli '
                         'kamayadi.\n'
                         '\n'
                         '## 9.1-amaliy masala. 3 qavatli maktabning normativ isitish quvvatini '
                         'baholash\n'
                         '\n'
                         '> **Sharti:** Toshkent shahrida (Dd ≈ 2000–2500 °C·sutka, ya’ni 2-ustun: '
                         '2000 < Dd ≤ 3000) joylashgan 3 qavatli umumta’lim maktabining umumiy '
                         'isitiladigan maydoni A = 3 200 m². 1) ShNQ 2.01.18-24 bo‘yicha '
                         'maktabning isitish va tabiiy shamollatish uchun normativ maksimal '
                         'issiqlik quvvatini (kW) toping; 2) Agar isitish tizimidagi harorat '
                         'grafigi 80/60 °C (Δt = 20 °C) bo‘lsa, kirish quvuridagi issiq suv '
                         'sarfini (t/soat) hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. 9.3-jadvaldan 3 qavatli maktab uchun (2000 < Dd ≤ 3000): qov = 50 '
                         'W/m².\n'
                         '>\n'
                         '> 2. Normativ issiqlik quvvati: Q = qov · A = 50 · 3200 = 160 000 W = '
                         '160 kW (0,16 MW).\n'
                         '>\n'
                         '> 3. Issiq suv massaviy sarfi (7.1-formuladan):\n'
                         '>\n'
                         '> G = Q / (cp · Δt) = 160 / (4,19 · 20) = 160 / 83,8 = 1,91 kg/s.\n'
                         '>\n'
                         '> 4. Soatlik sarf: Gsoat = 1,91 · 3,6 ≈ 6,87 t/soat.\n'
                         '\n'
                         '## 9.2-amaliy masala. Xonaning transmissiya issiqlik yo‘qotishini '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkentdagi burchak xonasining tashqi g‘isht devori '
                         'yuzasi Fdev = 18 m² (R0,dev = 1,20 m²·K/W), ikki qavatli oynali derazasi '
                         'yuzasi Fder = 4 m² (R0,der = 0,42 m²·K/W). Ichki harorat tichki = +20 '
                         '°C, tashqi hisobiy harorat ttashqi = −15 °C (n = 1,0). Xonaning '
                         'transmissiya issiqlik yo‘qotishini (W) toping. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: Δt = 20 − (−15) = 35 °C.\n'
                         '>\n'
                         '> 2. Devor orqali yo‘qotish: Qdev = (18 / 1,20) · 35 = 15 · 35 = 525 W.\n'
                         '>\n'
                         '> 3. Deraza orqali yo‘qotish: Qder = (4 / 0,42) · 35 = 9,52 · 35 ≈ 333 '
                         'W.\n'
                         '>\n'
                         '> 4. Jami transmissiya yo‘qotishi: Qtr = 525 + 333 = 858 W.\n'
                         '>\n'
                         '> **E’tibor bering:** Deraza yuzasi devordan 4,5 marta kichik bo‘lsa '
                         'ham, umumiy yo‘qotishning qariyb 39 % i aynan derazaga to‘g‘ri kelmoqda! '
                         '9-dars bo‘yicha esda tuting ShNQ 2.04.07-22 O‘zbekistonda 200 °C / 2,5 '
                         'MPa gacha suv va 350 °C / 4,0 MPa gacha bug‘ tarmoqlarini loyihalashni '
                         'belgilaydi.\n'
                         '>\n'
                         '> Binoning issiqlik yo‘qotishi transmissiya (devor/deraza/tom) va '
                         'infiltratsiya (sovuq havo kirishi) yig‘indisidan iborat. ShNQ 2.01.18-24 '
                         'bo‘yicha binoning solishtirma issiqlik sarfi (W/m²) uning turi, '
                         'qavatliligi va iqlim zonasi (Dd) ga bog‘liq. O‘zini tekshirish '
                         'savollari:\n'
                         '>\n'
                         '> 1. Magistral, taqsimlovchi va tarmoqlanish issiqlik tarmoqlari '
                         'bir-biridan nimasi bilan farq qiladi?\n'
                         '>\n'
                         '> 2. Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 m² uchun '
                         'ko‘proq issiqlik sarflaydi?\n'
                         '>\n'
                         '> 3. Ochiq va yopiq issiqlik ta’minoti tizimlarining farqini tushuntirib '
                         'bering.\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'Q_{\\text{um}} = Q_{\\text{trans}} + Q_{\\text{inf}}, \\qquad '
                         'Q_{\\text{trans}} = \\sum \\frac{F_i}{R_{0,i}}(t_{\\text{ich}} - '
                         't_{\\text{tash}})\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '34–37-sahifalar.*',
                   'ru': 'Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
                         'Dars maqsadi: O‘zbekistonning ShNQ 2.04.07-22 («Issiqlik tarmoqlari») va '
                         'ShNQ 2.01.18-24 me’yoriy talablarini bilish, issiqlik tarmoqlarining '
                         'tuzilishini tushunish hamda bino issiqlik yo‘qotishlarini hisoblash '
                         'asoslarini egallash.\n'
                         '\n'
                         '## 9.1. Issiqlik tarmoqlari tasnifi (ShNQ 2.04.07-22 bo‘yicha)\n'
                         '\n'
                         'Qozonxona yoki IEM da ishlab chiqarilgan issiqlik energiyasini turar joy '
                         'va korxonalarga yetkazib beruvchi quvurlar, nasos stansiyalari va '
                         'issiqlik punktlari majmui issiqlik tarmog‘i deyiladi. O‘zbekiston '
                         'Respublikasida ushbu soha ShNQ 2.04.07-22 «Issiqlik tarmoqlari» '
                         '(Qurilish vazirining 10.11.2022 yildagi 198-son buyrug‘i, Adliya '
                         'vazirligi hisob raqami №125) bilan tartibga solinadi. ShNQ 2.04.07-22 '
                         'qo‘llanish doirasi: harorati 200 °C gacha va bosimi Py = 2,5 MPa gacha '
                         'bo‘lgan issiq suv hamda harorati 350 °C gacha va bosimi Py = 4,0 MPa '
                         'gacha bo‘lgan suv bug‘ini tashuvchi tarmoqlarni loyihalash qoidalarini '
                         'belgilaydi. Vazifasiga ko‘ra tarmoqlar uch bosqichga bo‘linadi:\n'
                         '\n'
                         '1. Magistral issiqlik tarmoqlari: Issiqlik manbaidan (IEM/qozonxona) '
                         'turar joy mavzelari va yirik\n'
                         '\n'
                         'korxonalarga kirish joyigacha bo‘lgan katta diametrli asosiy quvurlar.\n'
                         '\n'
                         '2. Taqsimlovchi tarmoqlar: Mavze va korxona hududi ichida markaziy '
                         'issiqlik punktidan (MIP)\n'
                         '\n'
                         'tarqaluvchi quvurlar.\n'
                         '\n'
                         '3. Tarmoqlanish (ulash liniyasi): Alohida bino va inshootning individual '
                         'issiqlik punktigacha (ITP)\n'
                         '\n'
                         'keladigan uchastka. IEM / Qozonxona Ta’minlovchi: 95–130 °C Qaytuvchi: '
                         '50–70 °C Magistral (issiq) ITP / ABT tuguni IAA + Avtomatika + Issiqlik '
                         'hisoblagichi 70–85 °C Bino isitish tizimi Radiatorlar, iliq pol va issiq '
                         'suv (IGT)\n'
                         '\n'
                         'ShNQ 2.04.07-22 da zamonaviy binolar uchun avtomatlashtirilgan boshqaruv '
                         'tuguni (ABT) tushunchasi kiritilgan: u binoning issiqlik tizimini '
                         'tarmoqqa ulash nuqtasida o‘rnatilib, tashqi havo haroratiga qarab '
                         'harorat va gidravlik rejimni avtomatik rostlaydi hamda issiqlik '
                         'energiyasini aniq hisobga oladi. O‘zbekistonda hozirda ochiq tizimlardan '
                         '(radiator suvi jo‘mrakdan oqadigan eski tizim) yopiq tizimlarga (ITP da '
                         'plastinkali boyler orqali toza ichimlik suvini qizdirish) o‘tish ustuvor '
                         'hisoblanadi.\n'
                         '\n'
                         "![9.1-rasm. Binoning issiqlik yo'qotish tuzilmasi va ShNQ 2.01.18-24 "
                         "qavatlar bo'yicha solishtirma "
                         'sarfi](/lessons/thermal/dars09_rasm01.png)\n'
                         '\n'
                         '## 9.2. Binolarning issiqlik yo‘qotishlari (Malyavina, 2007)\n'
                         '\n'
                         'Isitish tizimi to‘g‘ri ishlashi uchun qishda binodan qancha issiqlik '
                         'tashqariga chiqib ketayotganini bilish kerak. Ye. G. Malyavina '
                         '(*Binolarning issiqlik yo‘qotishlari*) qo‘llanmasiga ko‘ra, binoning '
                         'umumiy issiqlik yo‘qotishi ikkita asosiy tarkibiy qismdan iborat: '
                         'Transmissiya issiqlik yo‘qotishi (Qtr): Tashqi devorlar, derazalar, tom, '
                         'eshiklar va poydevor orqali issiqlik uzatish yo‘li bilan chiqib '
                         'ketadigan issiqlik. Infiltratsiya (shamollatish) issiqlik yo‘qotishi '
                         '(Qinf): Deraza tirqishlari va shamollatish kanallari orqali xonaga '
                         'kiradigan sovuq tashqi havoni xona haroratigacha (+20 °C) isitishga '
                         'sarflanadigan issiqlik.\n'
                         '\n'
                         '### 9.1-formula. Bino to‘suvchi konstruksiyalaridan transmissiya '
                         'issiqlik yo‘qotishi\n'
                         '\n'
                         '𝑄tr = ∑𝐹𝑖 𝑅0𝑖 · (𝑡ichki −𝑡tashqi) · 𝑛 bu yerda: Fi — har bir '
                         'konstruksiya (devor, deraza, tom) yuzasi (m²); R0i — uning umumiy '
                         'issiqlik uzatish qarshiligi (m²·K/W); tichki — xona hisobiy harorati '
                         '(odatda +20 °C); ttashqi — hududning eng sovuq 5 kunlik harorati '
                         '(Toshkent uchun −15 °C atrofida); n — tashqi muhitga nisbatan tuzatish '
                         'koeffitsiyenti (tashqi devor/deraza uchun n = 1,0).\n'
                         '\n'
                         '## 9.3. ShNQ 2.01.18-24 bo‘yicha energiya sarfi normalari\n'
                         '\n'
                         'O‘zbekistonda binolarni isitish va shamollatishga sarflanadigan energiya '
                         'miqdori ShNQ 2.01.18-24 (Qurilish va uy-joy kommunal xo‘jaligi '
                         'vazirining 14.01.2025 yildagi 01/2-4-son buyrug‘i, Adliya vazirligi '
                         '№330) bilan me’yorlanadi. Normativ ko‘rsatkich hududning isitish mavsumi '
                         'gradus- sutkasi (Dd, °C·sutka) ga qarab belgilanadi. Quyida hujjatning '
                         '2-jadvalidan amaliy misollar keltirilgan: Bino turi (ShNQ 2.01.18-24, 2- '
                         'jadval) Dd ≤ 2000 (W/m²) 2000 < Dd ≤ 3000 (W/m²) Dd > 3000 (W/m²) '
                         'Maktabgacha ta’lim tashkilotlari (1 qavatli) 100 110 Maktabgacha ta’lim '
                         'tashkilotlari (2 qavatli) Umumta’lim maktablari (2 qavatli) Umumta’lim '
                         'maktablari (3 qavatli) Akademik litsey va kollejlar (2 qavatli) Akademik '
                         'litsey va kollejlar (3 qavatli)\n'
                         '\n'
                         '**Xulosa:** Qavatlar soni ortishi bilan binoning ixchamligi oshadi va 1 '
                         'm² maydonga to‘g‘ri keladigan normativ issiqlik sarfi (qov) sezilarli '
                         'kamayadi.\n'
                         '\n'
                         '## 9.1-amaliy masala. 3 qavatli maktabning normativ isitish quvvatini '
                         'baholash\n'
                         '\n'
                         '> **Sharti:** Toshkent shahrida (Dd ≈ 2000–2500 °C·sutka, ya’ni 2-ustun: '
                         '2000 < Dd ≤ 3000) joylashgan 3 qavatli umumta’lim maktabining umumiy '
                         'isitiladigan maydoni A = 3 200 m². 1) ShNQ 2.01.18-24 bo‘yicha '
                         'maktabning isitish va tabiiy shamollatish uchun normativ maksimal '
                         'issiqlik quvvatini (kW) toping; 2) Agar isitish tizimidagi harorat '
                         'grafigi 80/60 °C (Δt = 20 °C) bo‘lsa, kirish quvuridagi issiq suv '
                         'sarfini (t/soat) hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. 9.3-jadvaldan 3 qavatli maktab uchun (2000 < Dd ≤ 3000): qov = 50 '
                         'W/m².\n'
                         '>\n'
                         '> 2. Normativ issiqlik quvvati: Q = qov · A = 50 · 3200 = 160 000 W = '
                         '160 kW (0,16 MW).\n'
                         '>\n'
                         '> 3. Issiq suv massaviy sarfi (7.1-formuladan):\n'
                         '>\n'
                         '> G = Q / (cp · Δt) = 160 / (4,19 · 20) = 160 / 83,8 = 1,91 kg/s.\n'
                         '>\n'
                         '> 4. Soatlik sarf: Gsoat = 1,91 · 3,6 ≈ 6,87 t/soat.\n'
                         '\n'
                         '## 9.2-amaliy masala. Xonaning transmissiya issiqlik yo‘qotishini '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkentdagi burchak xonasining tashqi g‘isht devori '
                         'yuzasi Fdev = 18 m² (R0,dev = 1,20 m²·K/W), ikki qavatli oynali derazasi '
                         'yuzasi Fder = 4 m² (R0,der = 0,42 m²·K/W). Ichki harorat tichki = +20 '
                         '°C, tashqi hisobiy harorat ttashqi = −15 °C (n = 1,0). Xonaning '
                         'transmissiya issiqlik yo‘qotishini (W) toping. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: Δt = 20 − (−15) = 35 °C.\n'
                         '>\n'
                         '> 2. Devor orqali yo‘qotish: Qdev = (18 / 1,20) · 35 = 15 · 35 = 525 W.\n'
                         '>\n'
                         '> 3. Deraza orqali yo‘qotish: Qder = (4 / 0,42) · 35 = 9,52 · 35 ≈ 333 '
                         'W.\n'
                         '>\n'
                         '> 4. Jami transmissiya yo‘qotishi: Qtr = 525 + 333 = 858 W.\n'
                         '>\n'
                         '> **E’tibor bering:** Deraza yuzasi devordan 4,5 marta kichik bo‘lsa '
                         'ham, umumiy yo‘qotishning qariyb 39 % i aynan derazaga to‘g‘ri kelmoqda! '
                         '9-dars bo‘yicha esda tuting ShNQ 2.04.07-22 O‘zbekistonda 200 °C / 2,5 '
                         'MPa gacha suv va 350 °C / 4,0 MPa gacha bug‘ tarmoqlarini loyihalashni '
                         'belgilaydi.\n'
                         '>\n'
                         '> Binoning issiqlik yo‘qotishi transmissiya (devor/deraza/tom) va '
                         'infiltratsiya (sovuq havo kirishi) yig‘indisidan iborat. ShNQ 2.01.18-24 '
                         'bo‘yicha binoning solishtirma issiqlik sarfi (W/m²) uning turi, '
                         'qavatliligi va iqlim zonasi (Dd) ga bog‘liq. O‘zini tekshirish '
                         'savollari:\n'
                         '>\n'
                         '> 1. Magistral, taqsimlovchi va tarmoqlanish issiqlik tarmoqlari '
                         'bir-biridan nimasi bilan farq qiladi?\n'
                         '>\n'
                         '> 2. Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 m² uchun '
                         'ko‘proq issiqlik sarflaydi?\n'
                         '>\n'
                         '> 3. Ochiq va yopiq issiqlik ta’minoti tizimlarining farqini tushuntirib '
                         'bering.\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'Q_{\\text{um}} = Q_{\\text{trans}} + Q_{\\text{inf}}, \\qquad '
                         'Q_{\\text{trans}} = \\sum \\frac{F_i}{R_{0,i}}(t_{\\text{ich}} - '
                         't_{\\text{tash}})\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '34–37-sahifalar.*',
                   'en': 'Issiqlik tarmoqlari, binolar issiqlik yo‘qotishlari va ShNQ me’yorlari '
                         'Dars maqsadi: O‘zbekistonning ShNQ 2.04.07-22 («Issiqlik tarmoqlari») va '
                         'ShNQ 2.01.18-24 me’yoriy talablarini bilish, issiqlik tarmoqlarining '
                         'tuzilishini tushunish hamda bino issiqlik yo‘qotishlarini hisoblash '
                         'asoslarini egallash.\n'
                         '\n'
                         '## 9.1. Issiqlik tarmoqlari tasnifi (ShNQ 2.04.07-22 bo‘yicha)\n'
                         '\n'
                         'Qozonxona yoki IEM da ishlab chiqarilgan issiqlik energiyasini turar joy '
                         'va korxonalarga yetkazib beruvchi quvurlar, nasos stansiyalari va '
                         'issiqlik punktlari majmui issiqlik tarmog‘i deyiladi. O‘zbekiston '
                         'Respublikasida ushbu soha ShNQ 2.04.07-22 «Issiqlik tarmoqlari» '
                         '(Qurilish vazirining 10.11.2022 yildagi 198-son buyrug‘i, Adliya '
                         'vazirligi hisob raqami №125) bilan tartibga solinadi. ShNQ 2.04.07-22 '
                         'qo‘llanish doirasi: harorati 200 °C gacha va bosimi Py = 2,5 MPa gacha '
                         'bo‘lgan issiq suv hamda harorati 350 °C gacha va bosimi Py = 4,0 MPa '
                         'gacha bo‘lgan suv bug‘ini tashuvchi tarmoqlarni loyihalash qoidalarini '
                         'belgilaydi. Vazifasiga ko‘ra tarmoqlar uch bosqichga bo‘linadi:\n'
                         '\n'
                         '1. Magistral issiqlik tarmoqlari: Issiqlik manbaidan (IEM/qozonxona) '
                         'turar joy mavzelari va yirik\n'
                         '\n'
                         'korxonalarga kirish joyigacha bo‘lgan katta diametrli asosiy quvurlar.\n'
                         '\n'
                         '2. Taqsimlovchi tarmoqlar: Mavze va korxona hududi ichida markaziy '
                         'issiqlik punktidan (MIP)\n'
                         '\n'
                         'tarqaluvchi quvurlar.\n'
                         '\n'
                         '3. Tarmoqlanish (ulash liniyasi): Alohida bino va inshootning individual '
                         'issiqlik punktigacha (ITP)\n'
                         '\n'
                         'keladigan uchastka. IEM / Qozonxona Ta’minlovchi: 95–130 °C Qaytuvchi: '
                         '50–70 °C Magistral (issiq) ITP / ABT tuguni IAA + Avtomatika + Issiqlik '
                         'hisoblagichi 70–85 °C Bino isitish tizimi Radiatorlar, iliq pol va issiq '
                         'suv (IGT)\n'
                         '\n'
                         'ShNQ 2.04.07-22 da zamonaviy binolar uchun avtomatlashtirilgan boshqaruv '
                         'tuguni (ABT) tushunchasi kiritilgan: u binoning issiqlik tizimini '
                         'tarmoqqa ulash nuqtasida o‘rnatilib, tashqi havo haroratiga qarab '
                         'harorat va gidravlik rejimni avtomatik rostlaydi hamda issiqlik '
                         'energiyasini aniq hisobga oladi. O‘zbekistonda hozirda ochiq tizimlardan '
                         '(radiator suvi jo‘mrakdan oqadigan eski tizim) yopiq tizimlarga (ITP da '
                         'plastinkali boyler orqali toza ichimlik suvini qizdirish) o‘tish ustuvor '
                         'hisoblanadi.\n'
                         '\n'
                         "![9.1-rasm. Binoning issiqlik yo'qotish tuzilmasi va ShNQ 2.01.18-24 "
                         "qavatlar bo'yicha solishtirma "
                         'sarfi](/lessons/thermal/dars09_rasm01.png)\n'
                         '\n'
                         '## 9.2. Binolarning issiqlik yo‘qotishlari (Malyavina, 2007)\n'
                         '\n'
                         'Isitish tizimi to‘g‘ri ishlashi uchun qishda binodan qancha issiqlik '
                         'tashqariga chiqib ketayotganini bilish kerak. Ye. G. Malyavina '
                         '(*Binolarning issiqlik yo‘qotishlari*) qo‘llanmasiga ko‘ra, binoning '
                         'umumiy issiqlik yo‘qotishi ikkita asosiy tarkibiy qismdan iborat: '
                         'Transmissiya issiqlik yo‘qotishi (Qtr): Tashqi devorlar, derazalar, tom, '
                         'eshiklar va poydevor orqali issiqlik uzatish yo‘li bilan chiqib '
                         'ketadigan issiqlik. Infiltratsiya (shamollatish) issiqlik yo‘qotishi '
                         '(Qinf): Deraza tirqishlari va shamollatish kanallari orqali xonaga '
                         'kiradigan sovuq tashqi havoni xona haroratigacha (+20 °C) isitishga '
                         'sarflanadigan issiqlik.\n'
                         '\n'
                         '### 9.1-formula. Bino to‘suvchi konstruksiyalaridan transmissiya '
                         'issiqlik yo‘qotishi\n'
                         '\n'
                         '𝑄tr = ∑𝐹𝑖 𝑅0𝑖 · (𝑡ichki −𝑡tashqi) · 𝑛 bu yerda: Fi — har bir '
                         'konstruksiya (devor, deraza, tom) yuzasi (m²); R0i — uning umumiy '
                         'issiqlik uzatish qarshiligi (m²·K/W); tichki — xona hisobiy harorati '
                         '(odatda +20 °C); ttashqi — hududning eng sovuq 5 kunlik harorati '
                         '(Toshkent uchun −15 °C atrofida); n — tashqi muhitga nisbatan tuzatish '
                         'koeffitsiyenti (tashqi devor/deraza uchun n = 1,0).\n'
                         '\n'
                         '## 9.3. ShNQ 2.01.18-24 bo‘yicha energiya sarfi normalari\n'
                         '\n'
                         'O‘zbekistonda binolarni isitish va shamollatishga sarflanadigan energiya '
                         'miqdori ShNQ 2.01.18-24 (Qurilish va uy-joy kommunal xo‘jaligi '
                         'vazirining 14.01.2025 yildagi 01/2-4-son buyrug‘i, Adliya vazirligi '
                         '№330) bilan me’yorlanadi. Normativ ko‘rsatkich hududning isitish mavsumi '
                         'gradus- sutkasi (Dd, °C·sutka) ga qarab belgilanadi. Quyida hujjatning '
                         '2-jadvalidan amaliy misollar keltirilgan: Bino turi (ShNQ 2.01.18-24, 2- '
                         'jadval) Dd ≤ 2000 (W/m²) 2000 < Dd ≤ 3000 (W/m²) Dd > 3000 (W/m²) '
                         'Maktabgacha ta’lim tashkilotlari (1 qavatli) 100 110 Maktabgacha ta’lim '
                         'tashkilotlari (2 qavatli) Umumta’lim maktablari (2 qavatli) Umumta’lim '
                         'maktablari (3 qavatli) Akademik litsey va kollejlar (2 qavatli) Akademik '
                         'litsey va kollejlar (3 qavatli)\n'
                         '\n'
                         '**Xulosa:** Qavatlar soni ortishi bilan binoning ixchamligi oshadi va 1 '
                         'm² maydonga to‘g‘ri keladigan normativ issiqlik sarfi (qov) sezilarli '
                         'kamayadi.\n'
                         '\n'
                         '## 9.1-amaliy masala. 3 qavatli maktabning normativ isitish quvvatini '
                         'baholash\n'
                         '\n'
                         '> **Sharti:** Toshkent shahrida (Dd ≈ 2000–2500 °C·sutka, ya’ni 2-ustun: '
                         '2000 < Dd ≤ 3000) joylashgan 3 qavatli umumta’lim maktabining umumiy '
                         'isitiladigan maydoni A = 3 200 m². 1) ShNQ 2.01.18-24 bo‘yicha '
                         'maktabning isitish va tabiiy shamollatish uchun normativ maksimal '
                         'issiqlik quvvatini (kW) toping; 2) Agar isitish tizimidagi harorat '
                         'grafigi 80/60 °C (Δt = 20 °C) bo‘lsa, kirish quvuridagi issiq suv '
                         'sarfini (t/soat) hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. 9.3-jadvaldan 3 qavatli maktab uchun (2000 < Dd ≤ 3000): qov = 50 '
                         'W/m².\n'
                         '>\n'
                         '> 2. Normativ issiqlik quvvati: Q = qov · A = 50 · 3200 = 160 000 W = '
                         '160 kW (0,16 MW).\n'
                         '>\n'
                         '> 3. Issiq suv massaviy sarfi (7.1-formuladan):\n'
                         '>\n'
                         '> G = Q / (cp · Δt) = 160 / (4,19 · 20) = 160 / 83,8 = 1,91 kg/s.\n'
                         '>\n'
                         '> 4. Soatlik sarf: Gsoat = 1,91 · 3,6 ≈ 6,87 t/soat.\n'
                         '\n'
                         '## 9.2-amaliy masala. Xonaning transmissiya issiqlik yo‘qotishini '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkentdagi burchak xonasining tashqi g‘isht devori '
                         'yuzasi Fdev = 18 m² (R0,dev = 1,20 m²·K/W), ikki qavatli oynali derazasi '
                         'yuzasi Fder = 4 m² (R0,der = 0,42 m²·K/W). Ichki harorat tichki = +20 '
                         '°C, tashqi hisobiy harorat ttashqi = −15 °C (n = 1,0). Xonaning '
                         'transmissiya issiqlik yo‘qotishini (W) toping. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: Δt = 20 − (−15) = 35 °C.\n'
                         '>\n'
                         '> 2. Devor orqali yo‘qotish: Qdev = (18 / 1,20) · 35 = 15 · 35 = 525 W.\n'
                         '>\n'
                         '> 3. Deraza orqali yo‘qotish: Qder = (4 / 0,42) · 35 = 9,52 · 35 ≈ 333 '
                         'W.\n'
                         '>\n'
                         '> 4. Jami transmissiya yo‘qotishi: Qtr = 525 + 333 = 858 W.\n'
                         '>\n'
                         '> **E’tibor bering:** Deraza yuzasi devordan 4,5 marta kichik bo‘lsa '
                         'ham, umumiy yo‘qotishning qariyb 39 % i aynan derazaga to‘g‘ri kelmoqda! '
                         '9-dars bo‘yicha esda tuting ShNQ 2.04.07-22 O‘zbekistonda 200 °C / 2,5 '
                         'MPa gacha suv va 350 °C / 4,0 MPa gacha bug‘ tarmoqlarini loyihalashni '
                         'belgilaydi.\n'
                         '>\n'
                         '> Binoning issiqlik yo‘qotishi transmissiya (devor/deraza/tom) va '
                         'infiltratsiya (sovuq havo kirishi) yig‘indisidan iborat. ShNQ 2.01.18-24 '
                         'bo‘yicha binoning solishtirma issiqlik sarfi (W/m²) uning turi, '
                         'qavatliligi va iqlim zonasi (Dd) ga bog‘liq. O‘zini tekshirish '
                         'savollari:\n'
                         '>\n'
                         '> 1. Magistral, taqsimlovchi va tarmoqlanish issiqlik tarmoqlari '
                         'bir-biridan nimasi bilan farq qiladi?\n'
                         '>\n'
                         '> 2. Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 m² uchun '
                         'ko‘proq issiqlik sarflaydi?\n'
                         '>\n'
                         '> 3. Ochiq va yopiq issiqlik ta’minoti tizimlarining farqini tushuntirib '
                         'bering.\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'Q_{\\text{um}} = Q_{\\text{trans}} + Q_{\\text{inf}}, \\qquad '
                         'Q_{\\text{trans}} = \\sum \\frac{F_i}{R_{0,i}}(t_{\\text{ich}} - '
                         't_{\\text{tash}})\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '34–37-sahifalar.*'},
  'formulas': [{'symbol': 'Q_tr',
                'expression': 'Q_tr = Σ(F_i / R_0i) · (t_ichki − t_tashqi) · n',
                'unit': 'W (kW)',
                'description_i18n': {'uz': 'Bino to‘suvchi konstruksiyalaridan transmissiya '
                                           'issiqlik yo‘qotishi',
                                     'ru': 'Bino to‘suvchi konstruksiyalaridan transmissiya '
                                           'issiqlik yo‘qotishi',
                                     'en': 'Bino to‘suvchi konstruksiyalaridan transmissiya '
                                           'issiqlik yo‘qotishi'}},
               {'symbol': 'Q (ShNQ)',
                'expression': 'Q = q_ov · A ; G = Q / (c_p · Δt)',
                'unit': 'W, kg/s',
                'description_i18n': {'uz': 'Normativ isitish quvvati va tarmoq suvi sarfi',
                                     'ru': 'Normativ isitish quvvati va tarmoq suvi sarfi',
                                     'en': 'Normativ isitish quvvati va tarmoq suvi sarfi'}}],
  'quiz_data': [{'id': 'th9_q1',
                 'question_i18n': {'uz': 'ShNQ 2.04.07-22 bo‘yicha issiq suv tarmoqlarining '
                                         'qo‘llanish chegarasi qanday?',
                                   'ru': 'ShNQ 2.04.07-22 bo‘yicha issiq suv tarmoqlarining '
                                         'qo‘llanish chegarasi qanday?',
                                   'en': 'ShNQ 2.04.07-22 bo‘yicha issiq suv tarmoqlarining '
                                         'qo‘llanish chegarasi qanday?'},
                 'options_i18n': {'uz': ['100 °C va 1,0 MPa gacha',
                                         '200 °C va 2,5 MPa gacha',
                                         '350 °C va 4,0 MPa gacha',
                                         '540 °C va 10 MPa gacha'],
                                  'ru': ['100 °C va 1,0 MPa gacha',
                                         '200 °C va 2,5 MPa gacha',
                                         '350 °C va 4,0 MPa gacha',
                                         '540 °C va 10 MPa gacha'],
                                  'en': ['100 °C va 1,0 MPa gacha',
                                         '200 °C va 2,5 MPa gacha',
                                         '350 °C va 4,0 MPa gacha',
                                         '540 °C va 10 MPa gacha']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ShNQ 2.04.07-22 issiq suv uchun 200 °C / 2,5 MPa '
                                            'gacha, bug‘ uchun esa 350 °C / 4,0 MPa gacha '
                                            'tarmoqlarni qamrab oladi.',
                                      'ru': 'ShNQ 2.04.07-22 issiq suv uchun 200 °C / 2,5 MPa '
                                            'gacha, bug‘ uchun esa 350 °C / 4,0 MPa gacha '
                                            'tarmoqlarni qamrab oladi.',
                                      'en': 'ShNQ 2.04.07-22 issiq suv uchun 200 °C / 2,5 MPa '
                                            'gacha, bug‘ uchun esa 350 °C / 4,0 MPa gacha '
                                            'tarmoqlarni qamrab oladi.'}},
                {'id': 'th9_q2',
                 'question_i18n': {'uz': 'Yopiq issiqlik ta’minoti tizimining ochiq tizimdan '
                                         'asosiy farqi nimada?',
                                   'ru': 'Yopiq issiqlik ta’minoti tizimining ochiq tizimdan '
                                         'asosiy farqi nimada?',
                                   'en': 'Yopiq issiqlik ta’minoti tizimining ochiq tizimdan '
                                         'asosiy farqi nimada?'},
                 'options_i18n': {'uz': ['Radiator suvi to‘g‘ridan-to‘g‘ri jo‘mrakdan oqadi',
                                         'Ichimlik suvi ITP da plastinkali boyler orqali tarmoq '
                                         'suviga aralashmasdan qizdiriladi',
                                         'Faqat ko‘mir qozonlarida ishlaydi',
                                         'Issiqlik hisoblagichi o‘rnatilmaydi'],
                                  'ru': ['Radiator suvi to‘g‘ridan-to‘g‘ri jo‘mrakdan oqadi',
                                         'Ichimlik suvi ITP da plastinkali boyler orqali tarmoq '
                                         'suviga aralashmasdan qizdiriladi',
                                         'Faqat ko‘mir qozonlarida ishlaydi',
                                         'Issiqlik hisoblagichi o‘rnatilmaydi'],
                                  'en': ['Radiator suvi to‘g‘ridan-to‘g‘ri jo‘mrakdan oqadi',
                                         'Ichimlik suvi ITP da plastinkali boyler orqali tarmoq '
                                         'suviga aralashmasdan qizdiriladi',
                                         'Faqat ko‘mir qozonlarida ishlaydi',
                                         'Issiqlik hisoblagichi o‘rnatilmaydi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Yopiq tizimda tarmoq suvi aylanma konturda qoladi, '
                                            'issiq suv (IGT) esa ITP boylerida toza ichimlik '
                                            'suvidan tayyorlanadi.',
                                      'ru': 'Yopiq tizimda tarmoq suvi aylanma konturda qoladi, '
                                            'issiq suv (IGT) esa ITP boylerida toza ichimlik '
                                            'suvidan tayyorlanadi.',
                                      'en': 'Yopiq tizimda tarmoq suvi aylanma konturda qoladi, '
                                            'issiq suv (IGT) esa ITP boylerida toza ichimlik '
                                            'suvidan tayyorlanadi.'}},
                {'id': 'th9_q3',
                 'question_i18n': {'uz': 'ShNQ 2.01.18-24 bo‘yicha Toshkent zonasida (2000 < D_d ≤ '
                                         '3000) 3 qavatli maktab (A = 3200 m², q_ov = 50 W/m²) '
                                         'ning normativ isitish quvvati qancha?',
                                   'ru': 'ShNQ 2.01.18-24 bo‘yicha Toshkent zonasida (2000 < D_d ≤ '
                                         '3000) 3 qavatli maktab (A = 3200 m², q_ov = 50 W/m²) '
                                         'ning normativ isitish quvvati qancha?',
                                   'en': 'ShNQ 2.01.18-24 bo‘yicha Toshkent zonasida (2000 < D_d ≤ '
                                         '3000) 3 qavatli maktab (A = 3200 m², q_ov = 50 W/m²) '
                                         'ning normativ isitish quvvati qancha?'},
                 'options_i18n': {'uz': ['100 kW', '160 kW', '230 kW', '320 kW'],
                                  'ru': ['100 kW', '160 kW', '230 kW', '320 kW'],
                                  'en': ['100 kW', '160 kW', '230 kW', '320 kW']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Q = q_ov · A = 50 · 3200 = 160 000 W = 160 kW.',
                                      'ru': 'Q = q_ov · A = 50 · 3200 = 160 000 W = 160 kW.',
                                      'en': 'Q = q_ov · A = 50 · 3200 = 160 000 W = 160 kW.'}},
                {'id': 'th9_q4',
                 'question_i18n': {'uz': 'Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 '
                                         'm² uchun ko‘proq issiqlik sarflaydi?',
                                   'ru': 'Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 '
                                         'm² uchun ko‘proq issiqlik sarflaydi?',
                                   'en': 'Nega 1 qavatli bog‘cha binosi 2 qavatlisiga qaraganda 1 '
                                         'm² uchun ko‘proq issiqlik sarflaydi?'},
                 'options_i18n': {'uz': ['1 qavatli binoda derazalar bo‘lmaydi',
                                         'Qavatlar soni kam bo‘lganda 1 m² maydonga to‘g‘ri '
                                         'keladigan tashqi devor va tom yuzasi kattaroq bo‘ladi',
                                         '2 qavatli binoda harorat past ushlanadi',
                                         'ShNQ faqat 2 qavatli binolarga amal qiladi'],
                                  'ru': ['1 qavatli binoda derazalar bo‘lmaydi',
                                         'Qavatlar soni kam bo‘lganda 1 m² maydonga to‘g‘ri '
                                         'keladigan tashqi devor va tom yuzasi kattaroq bo‘ladi',
                                         '2 qavatli binoda harorat past ushlanadi',
                                         'ShNQ faqat 2 qavatli binolarga amal qiladi'],
                                  'en': ['1 qavatli binoda derazalar bo‘lmaydi',
                                         'Qavatlar soni kam bo‘lganda 1 m² maydonga to‘g‘ri '
                                         'keladigan tashqi devor va tom yuzasi kattaroq bo‘ladi',
                                         '2 qavatli binoda harorat past ushlanadi',
                                         'ShNQ faqat 2 qavatli binolarga amal qiladi']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Qavatlar soni ortishi bilan binoning ixchamligi '
                                            'oshadi va solishtirma issiqlik yo‘qotishi kamayadi.',
                                      'ru': 'Qavatlar soni ortishi bilan binoning ixchamligi '
                                            'oshadi va solishtirma issiqlik yo‘qotishi kamayadi.',
                                      'en': 'Qavatlar soni ortishi bilan binoning ixchamligi '
                                            'oshadi va solishtirma issiqlik yo‘qotishi kamayadi.'}},
                {'id': 'th9_q5',
                 'question_i18n': {'uz': 'Bino umumiy issiqlik yo‘qotishining ikki asosiy tarkibiy '
                                         'qismi qaysilar?',
                                   'ru': 'Bino umumiy issiqlik yo‘qotishining ikki asosiy tarkibiy '
                                         'qismi qaysilar?',
                                   'en': 'Bino umumiy issiqlik yo‘qotishining ikki asosiy tarkibiy '
                                         'qismi qaysilar?'},
                 'options_i18n': {'uz': ['Nurlanish va bug‘lanish',
                                         'Transmissiya (Q_tr) va infiltratsiya (Q_inf)',
                                         'Korroziya va quyqa',
                                         'Deaeratsiya va kondensatsiya'],
                                  'ru': ['Nurlanish va bug‘lanish',
                                         'Transmissiya (Q_tr) va infiltratsiya (Q_inf)',
                                         'Korroziya va quyqa',
                                         'Deaeratsiya va kondensatsiya'],
                                  'en': ['Nurlanish va bug‘lanish',
                                         'Transmissiya (Q_tr) va infiltratsiya (Q_inf)',
                                         'Korroziya va quyqa',
                                         'Deaeratsiya va kondensatsiya']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Malyavina metodikasiga ko‘ra bino issiqlik yo‘qotishi '
                                            'to‘suvchi konstruksiyalar (transmissiya) va sovuq '
                                            'havo kirishi (infiltratsiya) yig‘indisidan iborat.',
                                      'ru': 'Malyavina metodikasiga ko‘ra bino issiqlik yo‘qotishi '
                                            'to‘suvchi konstruksiyalar (transmissiya) va sovuq '
                                            'havo kirishi (infiltratsiya) yig‘indisidan iborat.',
                                      'en': 'Malyavina metodikasiga ko‘ra bino issiqlik yo‘qotishi '
                                            'to‘suvchi konstruksiyalar (transmissiya) va sovuq '
                                            'havo kirishi (infiltratsiya) yig‘indisidan '
                                            'iborat.'}}]},
 {'order_index': 10,
  'title_i18n': {'uz': '10-dars. Issiqlik energiyasini hisobga olish (EN 1434) va energiya '
                       'tejamkorligi',
                 'ru': 'Урок 10. Учёт тепловой энергии (EN 1434) и энергосбережение',
                 'en': 'Lesson 10. Heat Metering (EN 1434) & Energy Efficiency'},
  'content_i18n': {'uz': 'Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
                         'Dars maqsadi: Issiqlik energiyasi hisoblagichining ishlash prinsipini, '
                         'EN 1434 / MID standartlari talablarini (aniqlik sinflari, 5DN/10DN '
                         'montaj qoidasi), past-ΔT muammosini hamda issiqlik tizimlarida energiya '
                         'tejashning 5 ta asosiy chorasini o‘zlashtirish.\n'
                         '\n'
                         '## 10.1. Issiqlik hisoblagichi qanday ishlaydi?\n'
                         '\n'
                         '«O‘lchanmagan energiyani boshqarib bo‘lmaydi» — bu issiqlik energetikasi '
                         'va energiya auditining oltin qoidasidir. Zamonaviy issiqlik energiyasi '
                         'hisoblagichi (EN 1434-1:2022 va Yevropa MID 2014/32/EU MI-004 '
                         'direktivasi asosida) uchta tarkibiy qismdan iborat yagona o‘lchov '
                         'majmuasidir:\n'
                         '\n'
                         '1. Oqim datchigi (sarf o‘lchagich): Quvurdan o‘tayotgan suv hajmini (m³) '
                         'o‘lchaydi (ultratovushli,\n'
                         '\n'
                         'elektromagnit yoki mexanik-qanotchali).\n'
                         '\n'
                         '2. Juftlangan harorat datchiklari (Pt500 / Pt100, EN 60751): Biri '
                         'ta’minlovchi (issiq, θ1),\n'
                         '\n'
                         'ikkinchisi qaytuvchi (sovigan, θ2) quvurga o‘rnatilib, aniq haroratlar '
                         'farqini (Δθ = θ1 − θ2) o‘lchaydi.\n'
                         '\n'
                         '3. Elektron hisoblagich (kalkulyator): Oqim va harorat signallarini '
                         'qabul qilib, suvning zichligi va\n'
                         '\n'
                         'issiqlik sig‘imini (k-koeffitsiyent) hisobga olgan holda iste’mol '
                         'qilingan issiqlik energiyasini (kVt·soat, MWh yoki GJ) uzluksiz '
                         'jamlaydi.\n'
                         '\n'
                         '### 10.1-formula. Yopiq tizimda issiqlik hisoblagichining asosiy '
                         'hisoblash tenglamasi\n'
                         '\n'
                         '𝑄= ∫𝐺· (ℎ1 −ℎ2) 𝑑𝜏≈𝑉· 𝑘𝑡· (𝜃1 −𝜃2) bu yerda: Q — o‘lchangan issiqlik '
                         'energiyasi (kJ yoki kVt·soat); V — o‘tgan suv hajmi (m³); kt — issiqlik '
                         'koeffitsiyenti (harorat va bosimga bog‘liq, kJ/(m³·K)); θ1, θ2 — kirish '
                         'va chiqish haroratlari (°C).\n'
                         '\n'
                         '![10.1-rasm. Issiqlik energiyasini hisobga olish tuguni (EN 1434 / MID '
                         'MI-004) va ABT avtomatikasi](/lessons/thermal/dars10_rasm01.png)\n'
                         '\n'
                         '## 10.2. EN 1434 aniqlik sinflari va montaj qoidalari\n'
                         '\n'
                         'EN 1434 va MID (MI-004) standartlari issiqlik hisoblagichlarini uchta '
                         'aniqlik sinfiga ajratadi: 1- sinf (eng yuqori aniqlik — magistral '
                         'tarmoqlar va IEM chiqishi uchun), 2-sinf (eng keng tarqalgan — ko‘p '
                         'qavatli uylar va korxonalar ITP si uchun) va 3-sinf (xonadon '
                         'darajasidagi hisoblagichlar uchun). Ruxsat etilgan maksimal nisbiy '
                         'xatoliklar (MPE) quyidagicha belgilanadi: Tarkibiy qism 1-sinf / 2-sinf '
                         'MPE formulasi (MID MI-004) Amaliy talab va chegara Oqim datchigi (Ef) '
                         '1-sinf: ±(1 + 0,01·qp/q); 2-sinf: ± (2 + 0,02·qp/q) Har qanday holatda '
                         '±5 % dan oshmasligi shart; qp/qi ≥ 10\n'
                         '\n'
                         'Tarkibiy qism 1-sinf / 2-sinf MPE formulasi (MID MI-004) Amaliy talab va '
                         'chegara Harorat juftligi (Et) ±(0,5 + 3·Δθmin / Δθ) % Isitish tizimlari '
                         'uchun afzal Δθmin = 3 K; Δθmax/Δθmin ≥ 10 Kalkulyator (Ec) ±(0,5 + Δθmin '
                         '/ Δθ) % Harorat farqi qancha kichik bo‘lsa, xatolik shuncha ortadi '
                         'Kirish to‘g‘ri uchastkasi: ≥ 5DN–10DN Oqim datchigi Chiqish: ≥ 3DN–5DN '
                         'Oqim yo‘nalishi (filtr oldinda) Tirsak va zadvijkalar datchikdan '
                         'uzoqda!\n'
                         '\n'
                         'Past-ΔT sindromi (Low-ΔT) nima va nega xavfli? Agar binoda radiatorlar '
                         'noto‘g‘ri sozlangan yoki ortiqcha suv aylanayotgan bo‘lsa, ta’minlovchi '
                         'va qaytuvchi suv haroratlari farqi (Δθ) 20–25 °C o‘rniga 3–5 °C gacha '
                         'tushib ketadi. Natijada: (1) nasoslar keragidan 3–4 barobar ko‘p elektr '
                         'sarflaydi; (2) issiqlik hisoblagichining nisbiy xatoligi keskin ortadi; '
                         '(3) IEM va qozonxona samaradorligi tushib ketadi.\n'
                         '\n'
                         '## 10.3. Issiqlik energetikasida tejamkorlikning 5 ta eng samarali\n'
                         '\n'
                         'chorasi ShNQ 2.01.18-24, A2 (ob-havoga bog‘liq avtomatika) va A7/A8 '
                         '(quvur izolyatsiyasi) qo‘llanmalari asosida amaliyotda eng tez o‘zini '
                         'oqlaydigan 5 ta chora quyidagilardir:\n'
                         '\n'
                         '1. Ob-havoga bog‘liq avtomatik boshqaruv (ABT): Tashqi havo iliganda '
                         '(kuz/bahor) tarmoq suvi\n'
                         '\n'
                         'haroratini avtomatik pasaytirish — binoni ortiqcha qizdirishni («deraza '
                         'ochib isitish») yo‘qotib, 15– 25 % issiqlik tejaydi.\n'
                         '\n'
                         '2. Quvurlarni to‘liq issiqlik izolyatsiyasi qilish: Yerto‘la va '
                         'cherdakdagi yalang‘och issiq quvurlarni\n'
                         '\n'
                         'mineral paxta yoki ko‘piklangan kauchuk bilan qoplash issiqlik '
                         'yo‘qotishini 75–85 % kamaytiradi (o‘zini oqlash muddati 1 yildan kam).\n'
                         '\n'
                         '3. Ikki quvurli tizimda gidravlik balanslash va termoregulyatorlar: Har '
                         'bir xonada kerakli\n'
                         '\n'
                         'haroratni saqlash va past-ΔT muammosini bartaraf etish (10–15 % tejam).\n'
                         '\n'
                         '4. Qozonlarda tutun gazlari tarkibi va haroratini nazorat qilish: '
                         'Ortiqcha havo koeffitsiyentini\n'
                         '\n'
                         '(αhavo) me’yorida ushlash va ekonomayzerni toza tutish (3–7 % gaz '
                         'tejami).\n'
                         '\n'
                         '5. Tashqi devor va derazalarni issiqlik himoyasi bilan mustahkamlash: '
                         '5-darsda\n'
                         '\n'
                         'hisoblaganimizdek, sifatli izolyatsiya va energiya tejovchi oynalar '
                         'binoning umumiy issiqlik yuklamasini 35–50 % gacha pasaytiradi.\n'
                         '\n'
                         '## 10.1-amaliy masala. Issiqlik hisoblagichi o‘lchovi va xatolik '
                         'tahlili\n'
                         '\n'
                         '> **Sharti:** Ko‘p qavatli uy ITP siga o‘rnatilgan 2-sinf issiqlik '
                         'hisoblagichi 1 sutkada (24 soat) V = 120 m³ suv o‘tganini qayd etdi. '
                         'O‘rtacha kirish harorati θ1 = 75 °C, qaytish harorati θ2 = 55 °C (kt ≈ '
                         '1,145 kVt·soat/(m³·K)). 1) Sutkalik issiqlik energiyasini (kVt·soat va '
                         'Gkal) toping; 2) Δθmin = 3 K bo‘lganda harorat juftligining ruxsat '
                         'etilgan maksimal xatoligini (Et) hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: Δθ = 75 − 55 = 20 K.\n'
                         '>\n'
                         '> 2. Sutkalik issiqlik energiyasi:\n'
                         '>\n'
                         '> Q = 120 · 1,145 · 20 = 2 748 kVt·soat. Gkal ga o‘tkazamiz (1 Gkal = '
                         '1163 kVt·soat): 2748 / 1163 ≈ 2,36 Gkal.\n'
                         '>\n'
                         '> 3. Harorat juftligi xatoligi (MID MI-004):\n'
                         '>\n'
                         '> Et = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95 % (juda yuqori '
                         'aniqlik!). Taqqoslash: Agar Δθ = 20 K o‘rniga 4 K bo‘lganida edi, Et = '
                         '±(0,5 + 9/4) = ±2,75 % ga chiqib, o‘lchov aniqligi deyarli 3 barobar '
                         'yomonlashardi.\n'
                         '\n'
                         '## 10.2-amaliy masala. ABT avtomatikasi o‘rnatishning o‘zini oqlash '
                         'muddati\n'
                         '\n'
                         '> **Sharti:** 4 qavatli jamoat binosi bir isitish mavsumida 400 Gkal '
                         'issiqlik energiyasi sarflaydi. 1 Gkal issiqlik tarifi shartli ravishda '
                         '350 000 so‘m deb olinsin. Binoning ITP siga ob-havoga bog‘liq avtomatik '
                         'boshqaruv tuguni (ABT) o‘rnatish xarajati 42 mln so‘m bo‘lib, u issiqlik '
                         'sarfini 20 % kamaytiradi. Oddiy o‘zini oqlash muddatini (SPB) hisoblang. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Mavsumiy issiqlik tejami: ΔQ = 400 · 0,20 = 80 Gkal/yil.\n'
                         '>\n'
                         '> 2. Yillik pul tejami: 80 · 350 000 = 28 000 000 so‘m/yil (28 mln '
                         'so‘m).\n'
                         '>\n'
                         '> 3. Oddiy o‘zini oqlash muddati: SPB = 42 / 28 = 1,5 yil (1,5 isitish '
                         'mavsumi!).\n'
                         '\n'
                         '**Xulosa:** ABT avtomatikasi va quvur izolyatsiyasi O‘zbekiston '
                         'sharoitida eng tez o‘zini oqlaydigan muhandislik yechimlaridir. 10-dars '
                         'bo‘yicha esda tuting Issiqlik hisoblagichi 3 qismdan iborat: oqim '
                         'datchigi, juftlangan harorat datchiklari (Pt500) va elektron '
                         'kalkulyator. To‘g‘ri o‘lchov uchun 5DN/10DN to‘g‘ri quvur uchastkalari, '
                         'kirish filtri va yetarli Δθ (≥ 15–20 °C) bo‘lishi shart.\n'
                         '\n'
                         'ABT avtomatikasi va quvur izolyatsiyasi issiqlik energetikasida eng tez '
                         'samara beradigan tejamkorlik choralaridir. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega oqim datchigining oldidan kamida 5DN–10DN to‘g‘ri quvur '
                         'qoldiriladi?\n'
                         '\n'
                         '2. Past-ΔT sindromi issiqlik hisoblagichi aniqligi va nasos elektr '
                         'sarfiga qanday ta’sir qiladi?\n'
                         '\n'
                         '3. Ob-havoga bog‘liq avtomatik boshqaruv (ABT) qaysi mavsumlarda eng '
                         'ko‘p issiqlik tejaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'Q = V \\cdot k_t \\cdot (t_1 - t_2), \\qquad E_f = \\pm\\left(2 + '
                         '0{,}02\\frac{q_p}{q}\\right)\\%\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '38–41-sahifalar.*',
                   'ru': 'Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
                         'Dars maqsadi: Issiqlik energiyasi hisoblagichining ishlash prinsipini, '
                         'EN 1434 / MID standartlari talablarini (aniqlik sinflari, 5DN/10DN '
                         'montaj qoidasi), past-ΔT muammosini hamda issiqlik tizimlarida energiya '
                         'tejashning 5 ta asosiy chorasini o‘zlashtirish.\n'
                         '\n'
                         '## 10.1. Issiqlik hisoblagichi qanday ishlaydi?\n'
                         '\n'
                         '«O‘lchanmagan energiyani boshqarib bo‘lmaydi» — bu issiqlik energetikasi '
                         'va energiya auditining oltin qoidasidir. Zamonaviy issiqlik energiyasi '
                         'hisoblagichi (EN 1434-1:2022 va Yevropa MID 2014/32/EU MI-004 '
                         'direktivasi asosida) uchta tarkibiy qismdan iborat yagona o‘lchov '
                         'majmuasidir:\n'
                         '\n'
                         '1. Oqim datchigi (sarf o‘lchagich): Quvurdan o‘tayotgan suv hajmini (m³) '
                         'o‘lchaydi (ultratovushli,\n'
                         '\n'
                         'elektromagnit yoki mexanik-qanotchali).\n'
                         '\n'
                         '2. Juftlangan harorat datchiklari (Pt500 / Pt100, EN 60751): Biri '
                         'ta’minlovchi (issiq, θ1),\n'
                         '\n'
                         'ikkinchisi qaytuvchi (sovigan, θ2) quvurga o‘rnatilib, aniq haroratlar '
                         'farqini (Δθ = θ1 − θ2) o‘lchaydi.\n'
                         '\n'
                         '3. Elektron hisoblagich (kalkulyator): Oqim va harorat signallarini '
                         'qabul qilib, suvning zichligi va\n'
                         '\n'
                         'issiqlik sig‘imini (k-koeffitsiyent) hisobga olgan holda iste’mol '
                         'qilingan issiqlik energiyasini (kVt·soat, MWh yoki GJ) uzluksiz '
                         'jamlaydi.\n'
                         '\n'
                         '### 10.1-formula. Yopiq tizimda issiqlik hisoblagichining asosiy '
                         'hisoblash tenglamasi\n'
                         '\n'
                         '𝑄= ∫𝐺· (ℎ1 −ℎ2) 𝑑𝜏≈𝑉· 𝑘𝑡· (𝜃1 −𝜃2) bu yerda: Q — o‘lchangan issiqlik '
                         'energiyasi (kJ yoki kVt·soat); V — o‘tgan suv hajmi (m³); kt — issiqlik '
                         'koeffitsiyenti (harorat va bosimga bog‘liq, kJ/(m³·K)); θ1, θ2 — kirish '
                         'va chiqish haroratlari (°C).\n'
                         '\n'
                         '![10.1-rasm. Issiqlik energiyasini hisobga olish tuguni (EN 1434 / MID '
                         'MI-004) va ABT avtomatikasi](/lessons/thermal/dars10_rasm01.png)\n'
                         '\n'
                         '## 10.2. EN 1434 aniqlik sinflari va montaj qoidalari\n'
                         '\n'
                         'EN 1434 va MID (MI-004) standartlari issiqlik hisoblagichlarini uchta '
                         'aniqlik sinfiga ajratadi: 1- sinf (eng yuqori aniqlik — magistral '
                         'tarmoqlar va IEM chiqishi uchun), 2-sinf (eng keng tarqalgan — ko‘p '
                         'qavatli uylar va korxonalar ITP si uchun) va 3-sinf (xonadon '
                         'darajasidagi hisoblagichlar uchun). Ruxsat etilgan maksimal nisbiy '
                         'xatoliklar (MPE) quyidagicha belgilanadi: Tarkibiy qism 1-sinf / 2-sinf '
                         'MPE formulasi (MID MI-004) Amaliy talab va chegara Oqim datchigi (Ef) '
                         '1-sinf: ±(1 + 0,01·qp/q); 2-sinf: ± (2 + 0,02·qp/q) Har qanday holatda '
                         '±5 % dan oshmasligi shart; qp/qi ≥ 10\n'
                         '\n'
                         'Tarkibiy qism 1-sinf / 2-sinf MPE formulasi (MID MI-004) Amaliy talab va '
                         'chegara Harorat juftligi (Et) ±(0,5 + 3·Δθmin / Δθ) % Isitish tizimlari '
                         'uchun afzal Δθmin = 3 K; Δθmax/Δθmin ≥ 10 Kalkulyator (Ec) ±(0,5 + Δθmin '
                         '/ Δθ) % Harorat farqi qancha kichik bo‘lsa, xatolik shuncha ortadi '
                         'Kirish to‘g‘ri uchastkasi: ≥ 5DN–10DN Oqim datchigi Chiqish: ≥ 3DN–5DN '
                         'Oqim yo‘nalishi (filtr oldinda) Tirsak va zadvijkalar datchikdan '
                         'uzoqda!\n'
                         '\n'
                         'Past-ΔT sindromi (Low-ΔT) nima va nega xavfli? Agar binoda radiatorlar '
                         'noto‘g‘ri sozlangan yoki ortiqcha suv aylanayotgan bo‘lsa, ta’minlovchi '
                         'va qaytuvchi suv haroratlari farqi (Δθ) 20–25 °C o‘rniga 3–5 °C gacha '
                         'tushib ketadi. Natijada: (1) nasoslar keragidan 3–4 barobar ko‘p elektr '
                         'sarflaydi; (2) issiqlik hisoblagichining nisbiy xatoligi keskin ortadi; '
                         '(3) IEM va qozonxona samaradorligi tushib ketadi.\n'
                         '\n'
                         '## 10.3. Issiqlik energetikasida tejamkorlikning 5 ta eng samarali\n'
                         '\n'
                         'chorasi ShNQ 2.01.18-24, A2 (ob-havoga bog‘liq avtomatika) va A7/A8 '
                         '(quvur izolyatsiyasi) qo‘llanmalari asosida amaliyotda eng tez o‘zini '
                         'oqlaydigan 5 ta chora quyidagilardir:\n'
                         '\n'
                         '1. Ob-havoga bog‘liq avtomatik boshqaruv (ABT): Tashqi havo iliganda '
                         '(kuz/bahor) tarmoq suvi\n'
                         '\n'
                         'haroratini avtomatik pasaytirish — binoni ortiqcha qizdirishni («deraza '
                         'ochib isitish») yo‘qotib, 15– 25 % issiqlik tejaydi.\n'
                         '\n'
                         '2. Quvurlarni to‘liq issiqlik izolyatsiyasi qilish: Yerto‘la va '
                         'cherdakdagi yalang‘och issiq quvurlarni\n'
                         '\n'
                         'mineral paxta yoki ko‘piklangan kauchuk bilan qoplash issiqlik '
                         'yo‘qotishini 75–85 % kamaytiradi (o‘zini oqlash muddati 1 yildan kam).\n'
                         '\n'
                         '3. Ikki quvurli tizimda gidravlik balanslash va termoregulyatorlar: Har '
                         'bir xonada kerakli\n'
                         '\n'
                         'haroratni saqlash va past-ΔT muammosini bartaraf etish (10–15 % tejam).\n'
                         '\n'
                         '4. Qozonlarda tutun gazlari tarkibi va haroratini nazorat qilish: '
                         'Ortiqcha havo koeffitsiyentini\n'
                         '\n'
                         '(αhavo) me’yorida ushlash va ekonomayzerni toza tutish (3–7 % gaz '
                         'tejami).\n'
                         '\n'
                         '5. Tashqi devor va derazalarni issiqlik himoyasi bilan mustahkamlash: '
                         '5-darsda\n'
                         '\n'
                         'hisoblaganimizdek, sifatli izolyatsiya va energiya tejovchi oynalar '
                         'binoning umumiy issiqlik yuklamasini 35–50 % gacha pasaytiradi.\n'
                         '\n'
                         '## 10.1-amaliy masala. Issiqlik hisoblagichi o‘lchovi va xatolik '
                         'tahlili\n'
                         '\n'
                         '> **Sharti:** Ko‘p qavatli uy ITP siga o‘rnatilgan 2-sinf issiqlik '
                         'hisoblagichi 1 sutkada (24 soat) V = 120 m³ suv o‘tganini qayd etdi. '
                         'O‘rtacha kirish harorati θ1 = 75 °C, qaytish harorati θ2 = 55 °C (kt ≈ '
                         '1,145 kVt·soat/(m³·K)). 1) Sutkalik issiqlik energiyasini (kVt·soat va '
                         'Gkal) toping; 2) Δθmin = 3 K bo‘lganda harorat juftligining ruxsat '
                         'etilgan maksimal xatoligini (Et) hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: Δθ = 75 − 55 = 20 K.\n'
                         '>\n'
                         '> 2. Sutkalik issiqlik energiyasi:\n'
                         '>\n'
                         '> Q = 120 · 1,145 · 20 = 2 748 kVt·soat. Gkal ga o‘tkazamiz (1 Gkal = '
                         '1163 kVt·soat): 2748 / 1163 ≈ 2,36 Gkal.\n'
                         '>\n'
                         '> 3. Harorat juftligi xatoligi (MID MI-004):\n'
                         '>\n'
                         '> Et = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95 % (juda yuqori '
                         'aniqlik!). Taqqoslash: Agar Δθ = 20 K o‘rniga 4 K bo‘lganida edi, Et = '
                         '±(0,5 + 9/4) = ±2,75 % ga chiqib, o‘lchov aniqligi deyarli 3 barobar '
                         'yomonlashardi.\n'
                         '\n'
                         '## 10.2-amaliy masala. ABT avtomatikasi o‘rnatishning o‘zini oqlash '
                         'muddati\n'
                         '\n'
                         '> **Sharti:** 4 qavatli jamoat binosi bir isitish mavsumida 400 Gkal '
                         'issiqlik energiyasi sarflaydi. 1 Gkal issiqlik tarifi shartli ravishda '
                         '350 000 so‘m deb olinsin. Binoning ITP siga ob-havoga bog‘liq avtomatik '
                         'boshqaruv tuguni (ABT) o‘rnatish xarajati 42 mln so‘m bo‘lib, u issiqlik '
                         'sarfini 20 % kamaytiradi. Oddiy o‘zini oqlash muddatini (SPB) hisoblang. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Mavsumiy issiqlik tejami: ΔQ = 400 · 0,20 = 80 Gkal/yil.\n'
                         '>\n'
                         '> 2. Yillik pul tejami: 80 · 350 000 = 28 000 000 so‘m/yil (28 mln '
                         'so‘m).\n'
                         '>\n'
                         '> 3. Oddiy o‘zini oqlash muddati: SPB = 42 / 28 = 1,5 yil (1,5 isitish '
                         'mavsumi!).\n'
                         '\n'
                         '**Xulosa:** ABT avtomatikasi va quvur izolyatsiyasi O‘zbekiston '
                         'sharoitida eng tez o‘zini oqlaydigan muhandislik yechimlaridir. 10-dars '
                         'bo‘yicha esda tuting Issiqlik hisoblagichi 3 qismdan iborat: oqim '
                         'datchigi, juftlangan harorat datchiklari (Pt500) va elektron '
                         'kalkulyator. To‘g‘ri o‘lchov uchun 5DN/10DN to‘g‘ri quvur uchastkalari, '
                         'kirish filtri va yetarli Δθ (≥ 15–20 °C) bo‘lishi shart.\n'
                         '\n'
                         'ABT avtomatikasi va quvur izolyatsiyasi issiqlik energetikasida eng tez '
                         'samara beradigan tejamkorlik choralaridir. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega oqim datchigining oldidan kamida 5DN–10DN to‘g‘ri quvur '
                         'qoldiriladi?\n'
                         '\n'
                         '2. Past-ΔT sindromi issiqlik hisoblagichi aniqligi va nasos elektr '
                         'sarfiga qanday ta’sir qiladi?\n'
                         '\n'
                         '3. Ob-havoga bog‘liq avtomatik boshqaruv (ABT) qaysi mavsumlarda eng '
                         'ko‘p issiqlik tejaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'Q = V \\cdot k_t \\cdot (t_1 - t_2), \\qquad E_f = \\pm\\left(2 + '
                         '0{,}02\\frac{q_p}{q}\\right)\\%\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '38–41-sahifalar.*',
                   'en': 'Issiqlik energiyasini hisobga olish (EN 1434) va energiya tejamkorligi '
                         'Dars maqsadi: Issiqlik energiyasi hisoblagichining ishlash prinsipini, '
                         'EN 1434 / MID standartlari talablarini (aniqlik sinflari, 5DN/10DN '
                         'montaj qoidasi), past-ΔT muammosini hamda issiqlik tizimlarida energiya '
                         'tejashning 5 ta asosiy chorasini o‘zlashtirish.\n'
                         '\n'
                         '## 10.1. Issiqlik hisoblagichi qanday ishlaydi?\n'
                         '\n'
                         '«O‘lchanmagan energiyani boshqarib bo‘lmaydi» — bu issiqlik energetikasi '
                         'va energiya auditining oltin qoidasidir. Zamonaviy issiqlik energiyasi '
                         'hisoblagichi (EN 1434-1:2022 va Yevropa MID 2014/32/EU MI-004 '
                         'direktivasi asosida) uchta tarkibiy qismdan iborat yagona o‘lchov '
                         'majmuasidir:\n'
                         '\n'
                         '1. Oqim datchigi (sarf o‘lchagich): Quvurdan o‘tayotgan suv hajmini (m³) '
                         'o‘lchaydi (ultratovushli,\n'
                         '\n'
                         'elektromagnit yoki mexanik-qanotchali).\n'
                         '\n'
                         '2. Juftlangan harorat datchiklari (Pt500 / Pt100, EN 60751): Biri '
                         'ta’minlovchi (issiq, θ1),\n'
                         '\n'
                         'ikkinchisi qaytuvchi (sovigan, θ2) quvurga o‘rnatilib, aniq haroratlar '
                         'farqini (Δθ = θ1 − θ2) o‘lchaydi.\n'
                         '\n'
                         '3. Elektron hisoblagich (kalkulyator): Oqim va harorat signallarini '
                         'qabul qilib, suvning zichligi va\n'
                         '\n'
                         'issiqlik sig‘imini (k-koeffitsiyent) hisobga olgan holda iste’mol '
                         'qilingan issiqlik energiyasini (kVt·soat, MWh yoki GJ) uzluksiz '
                         'jamlaydi.\n'
                         '\n'
                         '### 10.1-formula. Yopiq tizimda issiqlik hisoblagichining asosiy '
                         'hisoblash tenglamasi\n'
                         '\n'
                         '𝑄= ∫𝐺· (ℎ1 −ℎ2) 𝑑𝜏≈𝑉· 𝑘𝑡· (𝜃1 −𝜃2) bu yerda: Q — o‘lchangan issiqlik '
                         'energiyasi (kJ yoki kVt·soat); V — o‘tgan suv hajmi (m³); kt — issiqlik '
                         'koeffitsiyenti (harorat va bosimga bog‘liq, kJ/(m³·K)); θ1, θ2 — kirish '
                         'va chiqish haroratlari (°C).\n'
                         '\n'
                         '![10.1-rasm. Issiqlik energiyasini hisobga olish tuguni (EN 1434 / MID '
                         'MI-004) va ABT avtomatikasi](/lessons/thermal/dars10_rasm01.png)\n'
                         '\n'
                         '## 10.2. EN 1434 aniqlik sinflari va montaj qoidalari\n'
                         '\n'
                         'EN 1434 va MID (MI-004) standartlari issiqlik hisoblagichlarini uchta '
                         'aniqlik sinfiga ajratadi: 1- sinf (eng yuqori aniqlik — magistral '
                         'tarmoqlar va IEM chiqishi uchun), 2-sinf (eng keng tarqalgan — ko‘p '
                         'qavatli uylar va korxonalar ITP si uchun) va 3-sinf (xonadon '
                         'darajasidagi hisoblagichlar uchun). Ruxsat etilgan maksimal nisbiy '
                         'xatoliklar (MPE) quyidagicha belgilanadi: Tarkibiy qism 1-sinf / 2-sinf '
                         'MPE formulasi (MID MI-004) Amaliy talab va chegara Oqim datchigi (Ef) '
                         '1-sinf: ±(1 + 0,01·qp/q); 2-sinf: ± (2 + 0,02·qp/q) Har qanday holatda '
                         '±5 % dan oshmasligi shart; qp/qi ≥ 10\n'
                         '\n'
                         'Tarkibiy qism 1-sinf / 2-sinf MPE formulasi (MID MI-004) Amaliy talab va '
                         'chegara Harorat juftligi (Et) ±(0,5 + 3·Δθmin / Δθ) % Isitish tizimlari '
                         'uchun afzal Δθmin = 3 K; Δθmax/Δθmin ≥ 10 Kalkulyator (Ec) ±(0,5 + Δθmin '
                         '/ Δθ) % Harorat farqi qancha kichik bo‘lsa, xatolik shuncha ortadi '
                         'Kirish to‘g‘ri uchastkasi: ≥ 5DN–10DN Oqim datchigi Chiqish: ≥ 3DN–5DN '
                         'Oqim yo‘nalishi (filtr oldinda) Tirsak va zadvijkalar datchikdan '
                         'uzoqda!\n'
                         '\n'
                         'Past-ΔT sindromi (Low-ΔT) nima va nega xavfli? Agar binoda radiatorlar '
                         'noto‘g‘ri sozlangan yoki ortiqcha suv aylanayotgan bo‘lsa, ta’minlovchi '
                         'va qaytuvchi suv haroratlari farqi (Δθ) 20–25 °C o‘rniga 3–5 °C gacha '
                         'tushib ketadi. Natijada: (1) nasoslar keragidan 3–4 barobar ko‘p elektr '
                         'sarflaydi; (2) issiqlik hisoblagichining nisbiy xatoligi keskin ortadi; '
                         '(3) IEM va qozonxona samaradorligi tushib ketadi.\n'
                         '\n'
                         '## 10.3. Issiqlik energetikasida tejamkorlikning 5 ta eng samarali\n'
                         '\n'
                         'chorasi ShNQ 2.01.18-24, A2 (ob-havoga bog‘liq avtomatika) va A7/A8 '
                         '(quvur izolyatsiyasi) qo‘llanmalari asosida amaliyotda eng tez o‘zini '
                         'oqlaydigan 5 ta chora quyidagilardir:\n'
                         '\n'
                         '1. Ob-havoga bog‘liq avtomatik boshqaruv (ABT): Tashqi havo iliganda '
                         '(kuz/bahor) tarmoq suvi\n'
                         '\n'
                         'haroratini avtomatik pasaytirish — binoni ortiqcha qizdirishni («deraza '
                         'ochib isitish») yo‘qotib, 15– 25 % issiqlik tejaydi.\n'
                         '\n'
                         '2. Quvurlarni to‘liq issiqlik izolyatsiyasi qilish: Yerto‘la va '
                         'cherdakdagi yalang‘och issiq quvurlarni\n'
                         '\n'
                         'mineral paxta yoki ko‘piklangan kauchuk bilan qoplash issiqlik '
                         'yo‘qotishini 75–85 % kamaytiradi (o‘zini oqlash muddati 1 yildan kam).\n'
                         '\n'
                         '3. Ikki quvurli tizimda gidravlik balanslash va termoregulyatorlar: Har '
                         'bir xonada kerakli\n'
                         '\n'
                         'haroratni saqlash va past-ΔT muammosini bartaraf etish (10–15 % tejam).\n'
                         '\n'
                         '4. Qozonlarda tutun gazlari tarkibi va haroratini nazorat qilish: '
                         'Ortiqcha havo koeffitsiyentini\n'
                         '\n'
                         '(αhavo) me’yorida ushlash va ekonomayzerni toza tutish (3–7 % gaz '
                         'tejami).\n'
                         '\n'
                         '5. Tashqi devor va derazalarni issiqlik himoyasi bilan mustahkamlash: '
                         '5-darsda\n'
                         '\n'
                         'hisoblaganimizdek, sifatli izolyatsiya va energiya tejovchi oynalar '
                         'binoning umumiy issiqlik yuklamasini 35–50 % gacha pasaytiradi.\n'
                         '\n'
                         '## 10.1-amaliy masala. Issiqlik hisoblagichi o‘lchovi va xatolik '
                         'tahlili\n'
                         '\n'
                         '> **Sharti:** Ko‘p qavatli uy ITP siga o‘rnatilgan 2-sinf issiqlik '
                         'hisoblagichi 1 sutkada (24 soat) V = 120 m³ suv o‘tganini qayd etdi. '
                         'O‘rtacha kirish harorati θ1 = 75 °C, qaytish harorati θ2 = 55 °C (kt ≈ '
                         '1,145 kVt·soat/(m³·K)). 1) Sutkalik issiqlik energiyasini (kVt·soat va '
                         'Gkal) toping; 2) Δθmin = 3 K bo‘lganda harorat juftligining ruxsat '
                         'etilgan maksimal xatoligini (Et) hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. Haroratlar farqi: Δθ = 75 − 55 = 20 K.\n'
                         '>\n'
                         '> 2. Sutkalik issiqlik energiyasi:\n'
                         '>\n'
                         '> Q = 120 · 1,145 · 20 = 2 748 kVt·soat. Gkal ga o‘tkazamiz (1 Gkal = '
                         '1163 kVt·soat): 2748 / 1163 ≈ 2,36 Gkal.\n'
                         '>\n'
                         '> 3. Harorat juftligi xatoligi (MID MI-004):\n'
                         '>\n'
                         '> Et = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95 % (juda yuqori '
                         'aniqlik!). Taqqoslash: Agar Δθ = 20 K o‘rniga 4 K bo‘lganida edi, Et = '
                         '±(0,5 + 9/4) = ±2,75 % ga chiqib, o‘lchov aniqligi deyarli 3 barobar '
                         'yomonlashardi.\n'
                         '\n'
                         '## 10.2-amaliy masala. ABT avtomatikasi o‘rnatishning o‘zini oqlash '
                         'muddati\n'
                         '\n'
                         '> **Sharti:** 4 qavatli jamoat binosi bir isitish mavsumida 400 Gkal '
                         'issiqlik energiyasi sarflaydi. 1 Gkal issiqlik tarifi shartli ravishda '
                         '350 000 so‘m deb olinsin. Binoning ITP siga ob-havoga bog‘liq avtomatik '
                         'boshqaruv tuguni (ABT) o‘rnatish xarajati 42 mln so‘m bo‘lib, u issiqlik '
                         'sarfini 20 % kamaytiradi. Oddiy o‘zini oqlash muddatini (SPB) hisoblang. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Mavsumiy issiqlik tejami: ΔQ = 400 · 0,20 = 80 Gkal/yil.\n'
                         '>\n'
                         '> 2. Yillik pul tejami: 80 · 350 000 = 28 000 000 so‘m/yil (28 mln '
                         'so‘m).\n'
                         '>\n'
                         '> 3. Oddiy o‘zini oqlash muddati: SPB = 42 / 28 = 1,5 yil (1,5 isitish '
                         'mavsumi!).\n'
                         '\n'
                         '**Xulosa:** ABT avtomatikasi va quvur izolyatsiyasi O‘zbekiston '
                         'sharoitida eng tez o‘zini oqlaydigan muhandislik yechimlaridir. 10-dars '
                         'bo‘yicha esda tuting Issiqlik hisoblagichi 3 qismdan iborat: oqim '
                         'datchigi, juftlangan harorat datchiklari (Pt500) va elektron '
                         'kalkulyator. To‘g‘ri o‘lchov uchun 5DN/10DN to‘g‘ri quvur uchastkalari, '
                         'kirish filtri va yetarli Δθ (≥ 15–20 °C) bo‘lishi shart.\n'
                         '\n'
                         'ABT avtomatikasi va quvur izolyatsiyasi issiqlik energetikasida eng tez '
                         'samara beradigan tejamkorlik choralaridir. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega oqim datchigining oldidan kamida 5DN–10DN to‘g‘ri quvur '
                         'qoldiriladi?\n'
                         '\n'
                         '2. Past-ΔT sindromi issiqlik hisoblagichi aniqligi va nasos elektr '
                         'sarfiga qanday ta’sir qiladi?\n'
                         '\n'
                         '3. Ob-havoga bog‘liq avtomatik boshqaruv (ABT) qaysi mavsumlarda eng '
                         'ko‘p issiqlik tejaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI tizimida)\n'
                         '\n'
                         '$$\n'
                         'Q = V \\cdot k_t \\cdot (t_1 - t_2), \\qquad E_f = \\pm\\left(2 + '
                         '0{,}02\\frac{q_p}{q}\\right)\\%\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Issiqlik energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '38–41-sahifalar.*'},
  'formulas': [{'symbol': 'Q (EN 1434)',
                'expression': 'Q ≈ V · k_t · (θ_1 − θ_2)',
                'unit': 'kVt·soat (GJ)',
                'description_i18n': {'uz': 'Yopiq tizimda issiqlik hisoblagichining hisoblash '
                                           'tenglamasi',
                                     'ru': 'Yopiq tizimda issiqlik hisoblagichining hisoblash '
                                           'tenglamasi',
                                     'en': 'Yopiq tizimda issiqlik hisoblagichining hisoblash '
                                           'tenglamasi'}},
               {'symbol': 'E_t (MID)',
                'expression': 'E_t = ±(0,5 + 3 · Δθ_min / Δθ) %',
                'unit': '%',
                'description_i18n': {'uz': 'Harorat datchiklari juftligining ruxsat etilgan '
                                           'xatoligi',
                                     'ru': 'Harorat datchiklari juftligining ruxsat etilgan '
                                           'xatoligi',
                                     'en': 'Harorat datchiklari juftligining ruxsat etilgan '
                                           'xatoligi'}}],
  'quiz_data': [{'id': 'th10_q1',
                 'question_i18n': {'uz': 'Zamonaviy issiqlik energiyasi hisoblagichi (EN 1434) '
                                         'qaysi 3 asosiy qismdan iborat?',
                                   'ru': 'Zamonaviy issiqlik energiyasi hisoblagichi (EN 1434) '
                                         'qaysi 3 asosiy qismdan iborat?',
                                   'en': 'Zamonaviy issiqlik energiyasi hisoblagichi (EN 1434) '
                                         'qaysi 3 asosiy qismdan iborat?'},
                 'options_i18n': {'uz': ['Nasos, radiator, zadvijka',
                                         'Oqim datchigi, juftlangan harorat datchiklari (Pt500) va '
                                         'elektron kalkulyator',
                                         'Manometr, termometr, baraban',
                                         'Deaerator, filtr, ekonomayzer'],
                                  'ru': ['Nasos, radiator, zadvijka',
                                         'Oqim datchigi, juftlangan harorat datchiklari (Pt500) va '
                                         'elektron kalkulyator',
                                         'Manometr, termometr, baraban',
                                         'Deaerator, filtr, ekonomayzer'],
                                  'en': ['Nasos, radiator, zadvijka',
                                         'Oqim datchigi, juftlangan harorat datchiklari (Pt500) va '
                                         'elektron kalkulyator',
                                         'Manometr, termometr, baraban',
                                         'Deaerator, filtr, ekonomayzer']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'EN 1434 bo‘yicha hisoblagich oqim datchigi, '
                                            'juftlangan harorat datchiklari va kalkulyatordan '
                                            'iborat.',
                                      'ru': 'EN 1434 bo‘yicha hisoblagich oqim datchigi, '
                                            'juftlangan harorat datchiklari va kalkulyatordan '
                                            'iborat.',
                                      'en': 'EN 1434 bo‘yicha hisoblagich oqim datchigi, '
                                            'juftlangan harorat datchiklari va kalkulyatordan '
                                            'iborat.'}},
                {'id': 'th10_q2',
                 'question_i18n': {'uz': 'Oqim datchigini montaj qilishda uning oldidan kamida '
                                         'qancha to‘g‘ri quvur uchastkasi qoldirilishi shart?',
                                   'ru': 'Oqim datchigini montaj qilishda uning oldidan kamida '
                                         'qancha to‘g‘ri quvur uchastkasi qoldirilishi shart?',
                                   'en': 'Oqim datchigini montaj qilishda uning oldidan kamida '
                                         'qancha to‘g‘ri quvur uchastkasi qoldirilishi shart?'},
                 'options_i18n': {'uz': ['1DN', '5DN–10DN', '50DN', 'To‘g‘ri uchastka shart emas'],
                                  'ru': ['1DN', '5DN–10DN', '50DN', 'To‘g‘ri uchastka shart emas'],
                                  'en': ['1DN', '5DN–10DN', '50DN', 'To‘g‘ri uchastka shart emas']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Oqim profilini tekislash va o‘lchov xatoligini '
                                            'kamaytirish uchun kirishda ≥ 5DN–10DN, chiqishda ≥ '
                                            '3DN–5DN talab etiladi.',
                                      'ru': 'Oqim profilini tekislash va o‘lchov xatoligini '
                                            'kamaytirish uchun kirishda ≥ 5DN–10DN, chiqishda ≥ '
                                            '3DN–5DN talab etiladi.',
                                      'en': 'Oqim profilini tekislash va o‘lchov xatoligini '
                                            'kamaytirish uchun kirishda ≥ 5DN–10DN, chiqishda ≥ '
                                            '3DN–5DN talab etiladi.'}},
                {'id': 'th10_q3',
                 'question_i18n': {'uz': 'Past-ΔT sindromi (Δθ = 3–5 °C) tizimda qanday salbiy '
                                         'oqibatga olib keladi?',
                                   'ru': 'Past-ΔT sindromi (Δθ = 3–5 °C) tizimda qanday salbiy '
                                         'oqibatga olib keladi?',
                                   'en': 'Past-ΔT sindromi (Δθ = 3–5 °C) tizimda qanday salbiy '
                                         'oqibatga olib keladi?'},
                 'options_i18n': {'uz': ['Nasos elektr sarfi 3–4 barobar oshadi va hisoblagich '
                                         'xatoligi keskin kuchayadi',
                                         'Issiqlik tejaladi',
                                         'Hisoblagich aniqligi 10 barobar oshadi',
                                         'Qozon FIK 100% ga yetadi'],
                                  'ru': ['Nasos elektr sarfi 3–4 barobar oshadi va hisoblagich '
                                         'xatoligi keskin kuchayadi',
                                         'Issiqlik tejaladi',
                                         'Hisoblagich aniqligi 10 barobar oshadi',
                                         'Qozon FIK 100% ga yetadi'],
                                  'en': ['Nasos elektr sarfi 3–4 barobar oshadi va hisoblagich '
                                         'xatoligi keskin kuchayadi',
                                         'Issiqlik tejaladi',
                                         'Hisoblagich aniqligi 10 barobar oshadi',
                                         'Qozon FIK 100% ga yetadi']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Past-ΔT holatida kerakli issiqlikni uzatish uchun '
                                            'ortiqcha suv haydaladi (nasos sarfi 3–4×) va Δθ '
                                            'kichikligi sababli E_t xatoligi keskin ortadi.',
                                      'ru': 'Past-ΔT holatida kerakli issiqlikni uzatish uchun '
                                            'ortiqcha suv haydaladi (nasos sarfi 3–4×) va Δθ '
                                            'kichikligi sababli E_t xatoligi keskin ortadi.',
                                      'en': 'Past-ΔT holatida kerakli issiqlikni uzatish uchun '
                                            'ortiqcha suv haydaladi (nasos sarfi 3–4×) va Δθ '
                                            'kichikligi sababli E_t xatoligi keskin ortadi.'}},
                {'id': 'th10_q4',
                 'question_i18n': {'uz': 'V = 120 m³, k_t = 1,145 kVt·soat/(m³·K), θ1 = 75 °C, θ2 '
                                         '= 55 °C bo‘lsa, sutkalik issiqlik energiyasi Q qancha?',
                                   'ru': 'V = 120 m³, k_t = 1,145 kVt·soat/(m³·K), θ1 = 75 °C, θ2 '
                                         '= 55 °C bo‘lsa, sutkalik issiqlik energiyasi Q qancha?',
                                   'en': 'V = 120 m³, k_t = 1,145 kVt·soat/(m³·K), θ1 = 75 °C, θ2 '
                                         '= 55 °C bo‘lsa, sutkalik issiqlik energiyasi Q qancha?'},
                 'options_i18n': {'uz': ['1374 kVt·soat',
                                         '2748 kVt·soat',
                                         '5496 kVt·soat',
                                         '860 kVt·soat'],
                                  'ru': ['1374 kVt·soat',
                                         '2748 kVt·soat',
                                         '5496 kVt·soat',
                                         '860 kVt·soat'],
                                  'en': ['1374 kVt·soat',
                                         '2748 kVt·soat',
                                         '5496 kVt·soat',
                                         '860 kVt·soat']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Q = 120 · 1,145 · (75 − 55) = 120 · 1,145 · 20 = 2748 '
                                            'kVt·soat (≈ 2,36 Gkal).',
                                      'ru': 'Q = 120 · 1,145 · (75 − 55) = 120 · 1,145 · 20 = 2748 '
                                            'kVt·soat (≈ 2,36 Gkal).',
                                      'en': 'Q = 120 · 1,145 · (75 − 55) = 120 · 1,145 · 20 = 2748 '
                                            'kVt·soat (≈ 2,36 Gkal).'}},
                {'id': 'th10_q5',
                 'question_i18n': {'uz': 'ABT o‘rnatish xarajati 42 mln so‘m va yillik issiqlik '
                                         'tejami 28 mln so‘m/yil bo‘lsa, oddiy o‘zini oqlash '
                                         'muddati (SPB) qancha?',
                                   'ru': 'ABT o‘rnatish xarajati 42 mln so‘m va yillik issiqlik '
                                         'tejami 28 mln so‘m/yil bo‘lsa, oddiy o‘zini oqlash '
                                         'muddati (SPB) qancha?',
                                   'en': 'ABT o‘rnatish xarajati 42 mln so‘m va yillik issiqlik '
                                         'tejami 28 mln so‘m/yil bo‘lsa, oddiy o‘zini oqlash '
                                         'muddati (SPB) qancha?'},
                 'options_i18n': {'uz': ['0,67 yil', '1,5 yil', '3,0 yil', '4,2 yil'],
                                  'ru': ['0,67 yil', '1,5 yil', '3,0 yil', '4,2 yil'],
                                  'en': ['0,67 yil', '1,5 yil', '3,0 yil', '4,2 yil']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'SPB = 42 / 28 = 1,5 yil (1,5 isitish mavsumi).',
                                      'ru': 'SPB = 42 / 28 = 1,5 yil (1,5 isitish mavsumi).',
                                      'en': 'SPB = 42 / 28 = 1,5 yil (1,5 isitish mavsumi).'}}]}]

THERMAL_FINAL_EXAM: list[dict[str, Any]] = [{'id': 'th_ex_01',
  'question_i18n': {'uz': 'Quvur manometri p_ort = 0,9 MPa ko‘rsatmoqda, barometrik bosim p_bar = '
                          '0,1 MPa. Klapeyron–Mendeleyev tenglamasiga qaysi absolyut bosim '
                          'qo‘yiladi?',
                    'ru': 'Quvur manometri p_ort = 0,9 MPa ko‘rsatmoqda, barometrik bosim p_bar = '
                          '0,1 MPa. Klapeyron–Mendeleyev tenglamasiga qaysi absolyut bosim '
                          'qo‘yiladi?',
                    'en': 'Quvur manometri p_ort = 0,9 MPa ko‘rsatmoqda, barometrik bosim p_bar = '
                          '0,1 MPa. Klapeyron–Mendeleyev tenglamasiga qaysi absolyut bosim '
                          'qo‘yiladi?'},
  'options_i18n': {'uz': ['0,8 MPa', '0,9 MPa', '1,0 MPa (1 000 000 Pa)', '10,0 MPa'],
                   'ru': ['0,8 MPa', '0,9 MPa', '1,0 MPa (1 000 000 Pa)', '10,0 MPa'],
                   'en': ['0,8 MPa', '0,9 MPa', '1,0 MPa (1 000 000 Pa)', '10,0 MPa']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'p_abs = p_bar + p_ort = 0,1 + 0,9 = 1,0 MPa = 10⁶ Pa.',
                       'ru': 'p_abs = p_bar + p_ort = 0,1 + 0,9 = 1,0 MPa = 10⁶ Pa.',
                       'en': 'p_abs = p_bar + p_ort = 0,1 + 0,9 = 1,0 MPa = 10⁶ Pa.'},
  'lesson_order': 1},
 {'id': 'th_ex_02',
  'question_i18n': {'uz': 'Tuman qozonxonasining quvvati 8,6 Gkal/soat. Bu SI tizimida necha '
                          'megavatt (MW) ga teng?',
                    'ru': 'Tuman qozonxonasining quvvati 8,6 Gkal/soat. Bu SI tizimida necha '
                          'megavatt (MW) ga teng?',
                    'en': 'Tuman qozonxonasining quvvati 8,6 Gkal/soat. Bu SI tizimida necha '
                          'megavatt (MW) ga teng?'},
  'options_i18n': {'uz': ['7,4 MW', '8,6 MW', '10,0 MW', '11,6 MW'],
                   'ru': ['7,4 MW', '8,6 MW', '10,0 MW', '11,6 MW'],
                   'en': ['7,4 MW', '8,6 MW', '10,0 MW', '11,6 MW']},
  'correct_index': 2,
  'explanation_i18n': {'uz': '1 Gkal/soat = 1,163 MW → 8,6 · 1,163 = 10,0 MW.',
                       'ru': '1 Gkal/soat = 1,163 MW → 8,6 · 1,163 = 10,0 MW.',
                       'en': '1 Gkal/soat = 1,163 MW → 8,6 · 1,163 = 10,0 MW.'},
  'lesson_order': 1},
 {'id': 'th_ex_03',
  'question_i18n': {'uz': 'O‘zgarmas bosimda 2 kg havo (c_p = 1,005 kJ/(kg·K)) 20 °C dan 120 °C '
                          'gacha qizdirilganda unga qancha issiqlik beriladi?',
                    'ru': 'O‘zgarmas bosimda 2 kg havo (c_p = 1,005 kJ/(kg·K)) 20 °C dan 120 °C '
                          'gacha qizdirilganda unga qancha issiqlik beriladi?',
                    'en': 'O‘zgarmas bosimda 2 kg havo (c_p = 1,005 kJ/(kg·K)) 20 °C dan 120 °C '
                          'gacha qizdirilganda unga qancha issiqlik beriladi?'},
  'options_i18n': {'uz': ['100,5 kJ', '143,6 kJ', '201,0 kJ', '419,0 kJ'],
                   'ru': ['100,5 kJ', '143,6 kJ', '201,0 kJ', '419,0 kJ'],
                   'en': ['100,5 kJ', '143,6 kJ', '201,0 kJ', '419,0 kJ']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'Q = m · c_p · ΔT = 2 · 1,005 · 100 = 201,0 kJ.',
                       'ru': 'Q = m · c_p · ΔT = 2 · 1,005 · 100 = 201,0 kJ.',
                       'en': 'Q = m · c_p · ΔT = 2 · 1,005 · 100 = 201,0 kJ.'},
  'lesson_order': 2},
 {'id': 'th_ex_04',
  'question_i18n': {'uz': 'Termodinamikaning 2-qonuni (Kelvin–Plank ta’rifi) nimani qat’iyan '
                          'cheklaydi?',
                    'ru': 'Termodinamikaning 2-qonuni (Kelvin–Plank ta’rifi) nimani qat’iyan '
                          'cheklaydi?',
                    'en': 'Termodinamikaning 2-qonuni (Kelvin–Plank ta’rifi) nimani qat’iyan '
                          'cheklaydi?'},
  'options_i18n': {'uz': ['Energiyaning saqlanishini',
                          'Issiqlikni 100% mexanik ishga aylantiruvchi davriy dvigatel yaratishni',
                          'Bug‘ning bosim ostida qaynashini',
                          'Konveksiya orqali issiqlik uzatishni'],
                   'ru': ['Energiyaning saqlanishini',
                          'Issiqlikni 100% mexanik ishga aylantiruvchi davriy dvigatel yaratishni',
                          'Bug‘ning bosim ostida qaynashini',
                          'Konveksiya orqali issiqlik uzatishni'],
                   'en': ['Energiyaning saqlanishini',
                          'Issiqlikni 100% mexanik ishga aylantiruvchi davriy dvigatel yaratishni',
                          'Bug‘ning bosim ostida qaynashini',
                          'Konveksiya orqali issiqlik uzatishni']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'Issiqlikning bir qismi albatta sovuq manbaga chiqarilishi shart; '
                             '100% FIK li issiqlik dvigateli mavjud emas.',
                       'ru': 'Issiqlikning bir qismi albatta sovuq manbaga chiqarilishi shart; '
                             '100% FIK li issiqlik dvigateli mavjud emas.',
                       'en': 'Issiqlikning bir qismi albatta sovuq manbaga chiqarilishi shart; '
                             '100% FIK li issiqlik dvigateli mavjud emas.'},
  'lesson_order': 2},
 {'id': 'th_ex_05',
  'question_i18n': {'uz': 'Nega zamonaviy bug‘-gaz qurilmasi (BGQ) an’anaviy bug‘ IES ga qaraganda '
                          '30–38% kamroq tabiiy gaz sarflaydi?',
                    'ru': 'Nega zamonaviy bug‘-gaz qurilmasi (BGQ) an’anaviy bug‘ IES ga qaraganda '
                          '30–38% kamroq tabiiy gaz sarflaydi?',
                    'en': 'Nega zamonaviy bug‘-gaz qurilmasi (BGQ) an’anaviy bug‘ IES ga qaraganda '
                          '30–38% kamroq tabiiy gaz sarflaydi?'},
  'options_i18n': {'uz': ['Chunki suv ishlatmaydi',
                          'Gaz turbinasining 550 °C chiqindi gazlari qozon-utilizatorda bug‘ hosil '
                          'qilib 2-turbinani aylantiradi (FIK 55–60%)',
                          'Faqat ko‘mirda ishlaydi',
                          'Kondensator harorati 0 °C bo‘ladi'],
                   'ru': ['Chunki suv ishlatmaydi',
                          'Gaz turbinasining 550 °C chiqindi gazlari qozon-utilizatorda bug‘ hosil '
                          'qilib 2-turbinani aylantiradi (FIK 55–60%)',
                          'Faqat ko‘mirda ishlaydi',
                          'Kondensator harorati 0 °C bo‘ladi'],
                   'en': ['Chunki suv ishlatmaydi',
                          'Gaz turbinasining 550 °C chiqindi gazlari qozon-utilizatorda bug‘ hosil '
                          'qilib 2-turbinani aylantiradi (FIK 55–60%)',
                          'Faqat ko‘mirda ishlaydi',
                          'Kondensator harorati 0 °C bo‘ladi']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'BGQ Brayton va Renkin sikllarini birlashtirib, umumiy elektr FIK ni '
                             '55–60% ga chiqaradi.',
                       'ru': 'BGQ Brayton va Renkin sikllarini birlashtirib, umumiy elektr FIK ni '
                             '55–60% ga chiqaradi.',
                       'en': 'BGQ Brayton va Renkin sikllarini birlashtirib, umumiy elektr FIK ni '
                             '55–60% ga chiqaradi.'},
  'lesson_order': 3},
 {'id': 'th_ex_06',
  'question_i18n': {'uz': 'Bug‘ IES da qozon bug‘i 540 °C (813 K), kondensator 30 °C (303 K). Real '
                          'elektr FIK 38% bo‘lib 100 MW elektr berayotgan bo‘lsa, qozonda '
                          'sekundiga qancha issiqlik quvvati olinmoqda?',
                    'ru': 'Bug‘ IES da qozon bug‘i 540 °C (813 K), kondensator 30 °C (303 K). Real '
                          'elektr FIK 38% bo‘lib 100 MW elektr berayotgan bo‘lsa, qozonda '
                          'sekundiga qancha issiqlik quvvati olinmoqda?',
                    'en': 'Bug‘ IES da qozon bug‘i 540 °C (813 K), kondensator 30 °C (303 K). Real '
                          'elektr FIK 38% bo‘lib 100 MW elektr berayotgan bo‘lsa, qozonda '
                          'sekundiga qancha issiqlik quvvati olinmoqda?'},
  'options_i18n': {'uz': ['100,0 MW', '163,2 MW', '263,2 MW', '380,0 MW'],
                   'ru': ['100,0 MW', '163,2 MW', '263,2 MW', '380,0 MW'],
                   'en': ['100,0 MW', '163,2 MW', '263,2 MW', '380,0 MW']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'Q1 = N_e / η_e = 100 / 0,38 = 263,2 MW.',
                       'ru': 'Q1 = N_e / η_e = 100 / 0,38 = 263,2 MW.',
                       'en': 'Q1 = N_e / η_e = 100 / 0,38 = 263,2 MW.'},
  'lesson_order': 3},
 {'id': 'th_ex_07',
  'question_i18n': {'uz': 'Suv va bug‘ orasidagi chegara yo‘qolib, yashirin bug‘lanish issiqligi r '
                          '= 0 ga teng bo‘ladigan kritik nuqta parametrlari qaysilar?',
                    'ru': 'Suv va bug‘ orasidagi chegara yo‘qolib, yashirin bug‘lanish issiqligi r '
                          '= 0 ga teng bo‘ladigan kritik nuqta parametrlari qaysilar?',
                    'en': 'Suv va bug‘ orasidagi chegara yo‘qolib, yashirin bug‘lanish issiqligi r '
                          '= 0 ga teng bo‘ladigan kritik nuqta parametrlari qaysilar?'},
  'options_i18n': {'uz': ['p = 1,0 MPa, t = 179,9 °C',
                          'p = 10,0 MPa, t = 311,0 °C',
                          'p = 22,06 MPa, t = 374,0 °C',
                          'p = 0,1 MPa, t = 100,0 °C'],
                   'ru': ['p = 1,0 MPa, t = 179,9 °C',
                          'p = 10,0 MPa, t = 311,0 °C',
                          'p = 22,06 MPa, t = 374,0 °C',
                          'p = 0,1 MPa, t = 100,0 °C'],
                   'en': ['p = 1,0 MPa, t = 179,9 °C',
                          'p = 10,0 MPa, t = 311,0 °C',
                          'p = 22,06 MPa, t = 374,0 °C',
                          'p = 0,1 MPa, t = 100,0 °C']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'Suvning kritik nuqtasi p_kr = 22,06 MPa va t_kr = 374,0 °C.',
                       'ru': 'Suvning kritik nuqtasi p_kr = 22,06 MPa va t_kr = 374,0 °C.',
                       'en': 'Suvning kritik nuqtasi p_kr = 22,06 MPa va t_kr = 374,0 °C.'},
  'lesson_order': 4},
 {'id': 'th_ex_08',
  'question_i18n': {'uz': 'Qozon quvurlarini kalsiy/magniy quyqasi va kislorod korroziyasidan '
                          'himoya qilish uchun qaysi ikki texnologik bosqich shart?',
                    'ru': 'Qozon quvurlarini kalsiy/magniy quyqasi va kislorod korroziyasidan '
                          'himoya qilish uchun qaysi ikki texnologik bosqich shart?',
                    'en': 'Qozon quvurlarini kalsiy/magniy quyqasi va kislorod korroziyasidan '
                          'himoya qilish uchun qaysi ikki texnologik bosqich shart?'},
  'options_i18n': {'uz': ['Filtrlash va bo‘yash',
                          'Kimyoviy suv tozalash (KST) va atmosfera deaeratsiyasi (104 °C)',
                          'Faqat sovutish va bosim oshirish',
                          'Drossellash va kondensatsiya'],
                   'ru': ['Filtrlash va bo‘yash',
                          'Kimyoviy suv tozalash (KST) va atmosfera deaeratsiyasi (104 °C)',
                          'Faqat sovutish va bosim oshirish',
                          'Drossellash va kondensatsiya'],
                   'en': ['Filtrlash va bo‘yash',
                          'Kimyoviy suv tozalash (KST) va atmosfera deaeratsiyasi (104 °C)',
                          'Faqat sovutish va bosim oshirish',
                          'Drossellash va kondensatsiya']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'KST qattiqlik tuzlarini, deaerator (104 °C) esa erigan O2 va CO2 '
                             'gazlarini yo‘qotadi.',
                       'ru': 'KST qattiqlik tuzlarini, deaerator (104 °C) esa erigan O2 va CO2 '
                             'gazlarini yo‘qotadi.',
                       'en': 'KST qattiqlik tuzlarini, deaerator (104 °C) esa erigan O2 va CO2 '
                             'gazlarini yo‘qotadi.'},
  'lesson_order': 4},
 {'id': 'th_ex_09',
  'question_i18n': {'uz': 'Ko‘p qatlamli devorda (g‘isht 380 mm, R1 = 0,655 + mineral paxta 80 mm, '
                          'R2 = 2,000) asosiy harorat pasayishi qaysi qatlamda sodir bo‘ladi?',
                    'ru': 'Ko‘p qatlamli devorda (g‘isht 380 mm, R1 = 0,655 + mineral paxta 80 mm, '
                          'R2 = 2,000) asosiy harorat pasayishi qaysi qatlamda sodir bo‘ladi?',
                    'en': 'Ko‘p qatlamli devorda (g‘isht 380 mm, R1 = 0,655 + mineral paxta 80 mm, '
                          'R2 = 2,000) asosiy harorat pasayishi qaysi qatlamda sodir bo‘ladi?'},
  'options_i18n': {'uz': ['G‘isht devorda',
                          'Termik qarshiligi eng katta bo‘lgan mineral paxta izolyatsiyasida',
                          'Har ikki qatlamda teng',
                          'Faqat ichki havo qatlamida'],
                   'ru': ['G‘isht devorda',
                          'Termik qarshiligi eng katta bo‘lgan mineral paxta izolyatsiyasida',
                          'Har ikki qatlamda teng',
                          'Faqat ichki havo qatlamida'],
                   'en': ['G‘isht devorda',
                          'Termik qarshiligi eng katta bo‘lgan mineral paxta izolyatsiyasida',
                          'Har ikki qatlamda teng',
                          'Faqat ichki havo qatlamida']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'Harorat pasayishi qatlamning termik qarshiligiga (R_i = δ_i/λ_i) '
                             'proporsional bo‘ladi.',
                       'ru': 'Harorat pasayishi qatlamning termik qarshiligiga (R_i = δ_i/λ_i) '
                             'proporsional bo‘ladi.',
                       'en': 'Harorat pasayishi qatlamning termik qarshiligiga (R_i = δ_i/λ_i) '
                             'proporsional bo‘ladi.'},
  'lesson_order': 5},
 {'id': 'th_ex_10',
  'question_i18n': {'uz': 'Po‘lat quvur devorida (λ = 45) suv tomonidan 3 mm quyqa (λ = 1,0) hosil '
                          'bo‘lganda umumiy issiqlik uzatish koeffitsiyenti k qanday o‘zgaradi?',
                    'ru': 'Po‘lat quvur devorida (λ = 45) suv tomonidan 3 mm quyqa (λ = 1,0) hosil '
                          'bo‘lganda umumiy issiqlik uzatish koeffitsiyenti k qanday o‘zgaradi?',
                    'en': 'Po‘lat quvur devorida (λ = 45) suv tomonidan 3 mm quyqa (λ = 1,0) hosil '
                          'bo‘lganda umumiy issiqlik uzatish koeffitsiyenti k qanday o‘zgaradi?'},
  'options_i18n': {'uz': ['15% atrofida pasayadi va devor qizish xavfi ortadi',
                          'O‘zgarmaydi',
                          '2 barobar ortadi',
                          'Faqat bosim pasayadi'],
                   'ru': ['15% atrofida pasayadi va devor qizish xavfi ortadi',
                          'O‘zgarmaydi',
                          '2 barobar ortadi',
                          'Faqat bosim pasayadi'],
                   'en': ['15% atrofida pasayadi va devor qizish xavfi ortadi',
                          'O‘zgarmaydi',
                          '2 barobar ortadi',
                          'Faqat bosim pasayadi']},
  'correct_index': 0,
  'explanation_i18n': {'uz': '3 mm quyqaning termik qarshiligi (0,003) 4 mm po‘lat devor '
                             'qarshiligidan (0,00009) 33 marta katta.',
                       'ru': '3 mm quyqaning termik qarshiligi (0,003) 4 mm po‘lat devor '
                             'qarshiligidan (0,00009) 33 marta katta.',
                       'en': '3 mm quyqaning termik qarshiligi (0,003) 4 mm po‘lat devor '
                             'qarshiligidan (0,00009) 33 marta katta.'},
  'lesson_order': 6},
 {'id': 'th_ex_11',
  'question_i18n': {'uz': 'Issiq suv 110 °C → 70 °C, sovuq suv 20 °C → 60 °C bo‘lganda '
                          'qarama-qarshi oqimli IAA ning o‘rtacha logarifmik harorat bosimi '
                          'Δt_o‘rt qancha?',
                    'ru': 'Issiq suv 110 °C → 70 °C, sovuq suv 20 °C → 60 °C bo‘lganda '
                          'qarama-qarshi oqimli IAA ning o‘rtacha logarifmik harorat bosimi '
                          'Δt_o‘rt qancha?',
                    'en': 'Issiq suv 110 °C → 70 °C, sovuq suv 20 °C → 60 °C bo‘lganda '
                          'qarama-qarshi oqimli IAA ning o‘rtacha logarifmik harorat bosimi '
                          'Δt_o‘rt qancha?'},
  'options_i18n': {'uz': ['36,4 °C', '40,0 °C', '50,0 °C', '90,0 °C'],
                   'ru': ['36,4 °C', '40,0 °C', '50,0 °C', '90,0 °C'],
                   'en': ['36,4 °C', '40,0 °C', '50,0 °C', '90,0 °C']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'Qarama-qarshi oqimda har ikki uchda Δt1 = 110−60 = 50 °C va Δt2 = '
                             '70−20 = 50 °C → Δt_o‘rt = 50,0 °C.',
                       'ru': 'Qarama-qarshi oqimda har ikki uchda Δt1 = 110−60 = 50 °C va Δt2 = '
                             '70−20 = 50 °C → Δt_o‘rt = 50,0 °C.',
                       'en': 'Qarama-qarshi oqimda har ikki uchda Δt1 = 110−60 = 50 °C va Δt2 = '
                             '70−20 = 50 °C → Δt_o‘rt = 50,0 °C.'},
  'lesson_order': 7},
 {'id': 'th_ex_12',
  'question_i18n': {'uz': 'Tabiiy gaz qozonida (Q_i^r = 34 MJ/m³, η_q = 0,92) foydali quvvat Q_f = '
                          '2,0 MW bo‘lsa, soatlik gaz sarfi taxminan qancha?',
                    'ru': 'Tabiiy gaz qozonida (Q_i^r = 34 MJ/m³, η_q = 0,92) foydali quvvat Q_f = '
                          '2,0 MW bo‘lsa, soatlik gaz sarfi taxminan qancha?',
                    'en': 'Tabiiy gaz qozonida (Q_i^r = 34 MJ/m³, η_q = 0,92) foydali quvvat Q_f = '
                          '2,0 MW bo‘lsa, soatlik gaz sarfi taxminan qancha?'},
  'options_i18n': {'uz': ['64 m³/soat', '115 m³/soat', '230 m³/soat', '460 m³/soat'],
                   'ru': ['64 m³/soat', '115 m³/soat', '230 m³/soat', '460 m³/soat'],
                   'en': ['64 m³/soat', '115 m³/soat', '230 m³/soat', '460 m³/soat']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'B = 2,0 / (34 · 0,92) = 0,06394 m³/s → B_soat = 0,06394 · 3600 ≈ '
                             '230,2 m³/soat.',
                       'ru': 'B = 2,0 / (34 · 0,92) = 0,06394 m³/s → B_soat = 0,06394 · 3600 ≈ '
                             '230,2 m³/soat.',
                       'en': 'B = 2,0 / (34 · 0,92) = 0,06394 m³/s → B_soat = 0,06394 · 3600 ≈ '
                             '230,2 m³/soat.'},
  'lesson_order': 8},
 {'id': 'th_ex_13',
  'question_i18n': {'uz': 'Qozonxona ishlatishda mo‘ridan chiqayotgan tutun gazi harorati '
                          'me’yordan 20 °C ga oshib ketsa, bu qanday oqibat beradi?',
                    'ru': 'Qozonxona ishlatishda mo‘ridan chiqayotgan tutun gazi harorati '
                          'me’yordan 20 °C ga oshib ketsa, bu qanday oqibat beradi?',
                    'en': 'Qozonxona ishlatishda mo‘ridan chiqayotgan tutun gazi harorati '
                          'me’yordan 20 °C ga oshib ketsa, bu qanday oqibat beradi?'},
  'options_i18n': {'uz': ['Qozon FIK 5% ortadi',
                          'Tutun gazi yo‘qotishi q2 taxminan 1% ga ortib, ortiqcha gaz sarflanadi',
                          'Korroziya to‘xtaydi',
                          'Deaerator bug‘ sarfi nolga tushadi'],
                   'ru': ['Qozon FIK 5% ortadi',
                          'Tutun gazi yo‘qotishi q2 taxminan 1% ga ortib, ortiqcha gaz sarflanadi',
                          'Korroziya to‘xtaydi',
                          'Deaerator bug‘ sarfi nolga tushadi'],
                   'en': ['Qozon FIK 5% ortadi',
                          'Tutun gazi yo‘qotishi q2 taxminan 1% ga ortib, ortiqcha gaz sarflanadi',
                          'Korroziya to‘xtaydi',
                          'Deaerator bug‘ sarfi nolga tushadi']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'Chiqish tutun gazi haroratining har 15–20 °C oshishi q2 ni ~1% ga '
                             'ko‘paytiradi.',
                       'ru': 'Chiqish tutun gazi haroratining har 15–20 °C oshishi q2 ni ~1% ga '
                             'ko‘paytiradi.',
                       'en': 'Chiqish tutun gazi haroratining har 15–20 °C oshishi q2 ni ~1% ga '
                             'ko‘paytiradi.'},
  'lesson_order': 8},
 {'id': 'th_ex_14',
  'question_i18n': {'uz': 'Toshkentdagi burchak xonasida devor (F = 18 m², R0 = 1,20) va deraza (F '
                          '= 4 m², R0 = 0,42), Δt = 35 °C (n = 1,0). Jami transmissiya issiqlik '
                          'yo‘qotishi qancha?',
                    'ru': 'Toshkentdagi burchak xonasida devor (F = 18 m², R0 = 1,20) va deraza (F '
                          '= 4 m², R0 = 0,42), Δt = 35 °C (n = 1,0). Jami transmissiya issiqlik '
                          'yo‘qotishi qancha?',
                    'en': 'Toshkentdagi burchak xonasida devor (F = 18 m², R0 = 1,20) va deraza (F '
                          '= 4 m², R0 = 0,42), Δt = 35 °C (n = 1,0). Jami transmissiya issiqlik '
                          'yo‘qotishi qancha?'},
  'options_i18n': {'uz': ['525 W', '333 W', '858 W', '1240 W'],
                   'ru': ['525 W', '333 W', '858 W', '1240 W'],
                   'en': ['525 W', '333 W', '858 W', '1240 W']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'Q_dev = (18/1,20)·35 = 525 W; Q_der = (4/0,42)·35 ≈ 333 W; Q_tr = '
                             '525 + 333 = 858 W.',
                       'ru': 'Q_dev = (18/1,20)·35 = 525 W; Q_der = (4/0,42)·35 ≈ 333 W; Q_tr = '
                             '525 + 333 = 858 W.',
                       'en': 'Q_dev = (18/1,20)·35 = 525 W; Q_der = (4/0,42)·35 ≈ 333 W; Q_tr = '
                             '525 + 333 = 858 W.'},
  'lesson_order': 9},
 {'id': 'th_ex_15',
  'question_i18n': {'uz': 'MID MI-004 bo‘yicha issiqlik hisoblagichining harorat juftligi xatoligi '
                          'E_t = ±(0,5 + 3·Δθ_min/Δθ)%. Δθ_min = 3 K va ishchi Δθ = 20 K bo‘lsa, '
                          'E_t qancha?',
                    'ru': 'MID MI-004 bo‘yicha issiqlik hisoblagichining harorat juftligi xatoligi '
                          'E_t = ±(0,5 + 3·Δθ_min/Δθ)%. Δθ_min = 3 K va ishchi Δθ = 20 K bo‘lsa, '
                          'E_t qancha?',
                    'en': 'MID MI-004 bo‘yicha issiqlik hisoblagichining harorat juftligi xatoligi '
                          'E_t = ±(0,5 + 3·Δθ_min/Δθ)%. Δθ_min = 3 K va ishchi Δθ = 20 K bo‘lsa, '
                          'E_t qancha?'},
  'options_i18n': {'uz': ['±0,50%', '±0,95%', '±2,75%', '±5,00%'],
                   'ru': ['±0,50%', '±0,95%', '±2,75%', '±5,00%'],
                   'en': ['±0,50%', '±0,95%', '±2,75%', '±5,00%']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'E_t = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95%.',
                       'ru': 'E_t = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95%.',
                       'en': 'E_t = ±(0,5 + 3 · 3 / 20) = ±(0,5 + 0,45) = ±0,95%.'},
  'lesson_order': 10}]
