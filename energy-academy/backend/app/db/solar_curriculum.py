"""Authoritative 10-lesson curriculum, 50 topic quizzes (5 per lesson), and 15-question
final engineering exam for Module 2: Quyosh energetikasi.

Rebuilt directly from the 33-page official Uzbek handbook
`Quyosh_Energetikasi_10_Dars_Qollanma.pdf` with full Markdown sections,
LaTeX formulas, embedded 200-DPI diagrams, and solved engineering problems.
"""

from typing import Any

SOLAR_LESSONS: list[dict[str, Any]] = [{'order_index': 1,
  'title_i18n': {'uz': '1-dars. Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston '
                       'salohiyati',
                 'ru': 'Урок 1. Что такое солнечная энергетика? Солнечная радиация и потенциал '
                       'Узбекистана',
                 'en': "Lesson 1. What is Solar Energy? Solar Radiation and Uzbekistan's "
                       'Potential'},
  'content_i18n': {'uz': 'Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati '
                         'Dars maqsadi: Quyosh energiyasining ikki asosiy yo‘nalishini (PV va '
                         'issiqlik/CSP) farqlash, nurlanish turlarini (GHI, DNI, DHI, POA) '
                         'tushunish hamda O‘zbekiston hududlarining quyosh generatsiya '
                         'salohiyatini hisoblash.\n'
                         '\n'
                         '## 1.1. Quyosh energetikasining asosiy yo‘nalishlari\n'
                         '\n'
                         'Quyosh — Yer yuzidagi eng ulkan qayta tiklanuvchi energiya manbaidir. '
                         'Delft Texnologiya Universiteti (2014) va I. Moukhtar (Springer, 2021) '
                         'darsliklarida ko‘rsatilganidek, quyosh nuridan foydalanish ikki yirik '
                         'yo‘nalishga bo‘linadi: Fotoelektrik energetika (PV / FES — eng ommabop): '
                         'Yarimo‘tkazgichli quyosh panellari yorug‘lik energiyasini '
                         'harakatlanuvchi qismlarsiz, shovqinsiz va yoqilg‘isiz to‘g‘ridan-to‘g‘ri '
                         'elektr energiyasiga aylantiradi. Xonadon tomida (3–15 kW) ham, yirik '
                         'sanoat stansiyalarida (5–500 MW) ham keng qo‘llaniladi. Quyosh issiqlik '
                         'energetikasi (Kollektorlar va CSP): Quyosh nuri suvni isitish (uy-joy '
                         'quyosh kollektorlari) yoki ko‘zgular yordamida bir nuqtaga jamlab bug‘ '
                         'hosil qilish va bug‘ turbinasini aylantirish (CSP — konsentratsiyalangan '
                         'quyosh stansiyalari) uchun ishlatiladi. Ushbu qo‘llanmada asosiy e’tibor '
                         'O‘zbekistonda eng jadal rivojlanayotgan quyosh fotoelektrik stansiyalari '
                         '(FES) va ularning energiya saqlash tizimlariga (BESS) qaratiladi.\n'
                         '\n'
                         "![1.1-rasm. O'zbekiston hududlari bo'yicha quyosh radiatsiyasi va PSH "
                         "ko'rsatkichlari](/lessons/solar/dars01_rasm01.png)\n"
                         '\n'
                         '## 1.2. Quyosh nurlanishi va uning tarkibiy qismlari\n'
                         '\n'
                         'Yer atmosferasi chegarasiga yetib keladigan quyosh nurlanishi o‘rtacha '
                         '1361 W/m² (quyosh doimiysi) ni tashkil etadi. Nurlar atmosferadan '
                         'o‘tayotganda bulutlar, chang va gazlar tomonidan qisman yutiladi hamda '
                         'sochiladi. Natijada ochiq kunda Yer yuzasiga maksimal ~1000 W/m² quvvat '
                         'yetib keladi. Aynan shu qiymat (1000 W/m², havo massasi AM 1,5, harorat '
                         '25 °C) butun dunyoda quyosh panellarini sinashning standart sharoiti '
                         '(STC) qilib olingan. Muhandislik hisoblarida va PVsyst dasturida ikkita '
                         'tushunchani aniq ajratish shart: nurlanish quvvati (Irradiance, W/m²) — '
                         'ayni lahzadagi quvvat zichligi; insolyatsiya / nurlanish energiyasi '
                         '(Irradiation, kVt·soat/m²) — ma’lum vaqt (kun yoki yil) davomida '
                         'to‘plangan jami energiya. Belgi To‘liq nomi Oddiy tushuntirish va '
                         'qayerda ishlatiladi? GHI Global Horizontal Irradiation Gorizontal (tekis '
                         'yer) yuzaga tushadigan umumiy quyosh energiyasi (to‘g‘ri + sochilgan). '
                         'Hududning umumiy iqlim pasporti. DNI Direct Normal Irradiation Quyosh '
                         'diskidan to‘g‘ri (sochilmasdan) keladigan tik nur. Trekkerli FES va CSP '
                         'stansiyalari uchun asosiy ko‘rsatkich.\n'
                         '\n'
                         'Belgi To‘liq nomi Oddiy tushuntirish va qayerda ishlatiladi? DHI Diffuse '
                         'Horizontal Irradiation Osmon va bulutlardan sochilib keladigan '
                         'yorug‘lik. Bulutli kunlarda panel faqat DHI hisobiga ishlaydi. POA '
                         '(HPOA) Plane of Array Irradiation Qiya o‘rnatilgan panel tekisligiga '
                         'tushadigan real jami nurlanish (to‘g‘ri + sochilgan + yerdan qaytgan '
                         'albedo). FES hisobida aynan POA ishlatiladi!\n'
                         '\n'
                         '## 1.3. O‘zbekistonning quyosh salohiyati\n'
                         '\n'
                         'O‘zbekiston yiliga 300 dan ortiq quyoshli kunga ega bo‘lib, quyosh '
                         'energetikasi uchun dunyodagi eng qulay hududlardan biridir. Z. T. '
                         'Kenjayev (ToshDTU REM, 2026) va Global Solar Atlas ma’lumotlariga ko‘ra, '
                         'O‘zbekiston hududlarida 1 kWp o‘rnatilgan quyosh stansiyasi yiliga '
                         'o‘rtacha 1 360 dan 1 666 kVt·soatgacha elektr energiyasi ishlab '
                         'chiqaradi (Toshkent shahrida optimal 33° qiyalik va 180° janubiy '
                         'yo‘nalishda — 1 542 kVt·soat/kWp·yil).\n'
                         '\n'
                         'chiqarishi.\n'
                         '\n'
                         '## 1.4. «Pik quyosh soatlari» (PSH) tushunchasi\n'
                         '\n'
                         'Boshlovchilar uchun eng qulay hisob usuli — pik quyosh soatlari (PSH — '
                         'Peak Sun Hours). Agar bir kun davomida panel tekisligiga jami 5,2 '
                         'kVt·soat/m² quyosh energiyasi tushsa, bu panel xuddi 5,2 soat davomida '
                         '1000 W/m² (1 kW/m²) maksimal nurlanish ostida ishlagandek bo‘ladi. Ya’ni '
                         'PSH (soat/kun) = HPOA (kVt·soat/m²·kun)!\n'
                         '\n'
                         '### 1.1-formula. FES ning taxminiy kunlik va yillik elektr energiyasi '
                         'ishlab chiqarishi\n'
                         '\n'
                         '𝐸kun = 𝑃nom · PSH · PR 𝐸yil = 𝑃nom · 𝑌sol bu yerda: Pnom — o‘rnatilgan '
                         'FES quvvati (kWp); PSH — kunlik pik quyosh soatlari (soat/kun); PR — '
                         'tizim unumdorlik koeffitsiyenti (O‘zbekiston issiq iqlimida odatda '
                         '0,78–0,82); Ysol — hududning yillik solishtirma generatsiyasi '
                         '(Toshkentda ≈ 1542 kVt·soat/kWp·yil).\n'
                         '\n'
                         '## 1.1-amaliy masala. Toshkentdagi 10 kWp xonadon FES ning yillik\n'
                         '\n'
                         '> generatsiyasi Sharti: Toshkent shahridagi xonadon tomiga quvvati Pnom '
                         '= 10 kWp bo‘lgan quyosh stansiyasi optimal burchakda (33°, janub) '
                         'o‘rnatildi. 1) Stansiya bir yilda o‘rtacha qancha elektr energiyasi '
                         'ishlab chiqaradi? 2) Yozgi kunda PSH = 6,8 soat va PR = 0,78 bo‘lsa, bir '
                         'kunlik ishlab chiqarish qancha bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. Yillik ishlab chiqarish (Toshkent Ysol = 1542 kVt·soat/kWp·yil):\n'
                         '>\n'
                         '> Eyil = 10 · 1542 = 15 420 kVt·soat/yil (oyiga o‘rtacha ~1 285 '
                         'kVt·soat).\n'
                         '>\n'
                         '> 2. Yozgi bir kunlik ishlab chiqarish:\n'
                         '>\n'
                         '> Ekun = 10 · 6,8 · 0,78 = 53,0 kVt·soat/kun.\n'
                         '\n'
                         '## 1.2-amaliy masala. Oylik elektr iste’moliga qarab kerakli FES '
                         'quvvatini topish\n'
                         '\n'
                         '> **Sharti:** Samarqanddagi kichik korxona yiliga E = 38 000 kVt·soat '
                         'elektr energiyasi iste’mol qiladi. Hududning solishtirma generatsiyasi '
                         'Ysol = 1 585 kVt·soat/kWp·yil. Yillik iste’molni to‘liq qoplash uchun '
                         'qancha quvvatli FES kerak? Yechish:\n'
                         '>\n'
                         '> 1. Kerakli nominal quvvat: Pnom = E / Ysol = 38 000 / 1 585 ≈ 23,97 '
                         'kWp.\n'
                         '>\n'
                         '> 2. Amaliy tanlov: standart 25 kWp quvvatli tarmoqqa ulangan FES '
                         'loyihalanadi.\n'
                         '\n'
                         '## 1-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Nurlanish quvvati (W/m²) — oniy kattalik, insolyatsiya (kVt·soat/m²) — '
                         'ma’lum vaqtdagi jami energiyadir. FES hisobida gorizontal GHI emas, '
                         'balki qiya panel tekisligiga tushadigan HPOA ishlatiladi. O‘zbekistonda '
                         '1 kWp FES yiliga hududga qarab 1 360–1 666 kVt·soat (Toshkentda 1 542 '
                         'kVt·soat) energiya beradi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. GHI va POA nurlanishlari bir-biridan nimasi bilan farq qiladi?\n'
                         '\n'
                         '2. Nega yozgi kunda 10 kWp stansiya 10 × 6,8 = 68 kVt·soat emas, balki '
                         '~53 kVt·soat beradi?\n'
                         '\n'
                         '3. Buxoroda o‘rnatilgan 20 kWp FES bir yilda taxminan qancha elektr '
                         'ishlab chiqaradi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'E_{\\text{yil}} = P_{\\text{kWp}} \\cdot H_{\\text{yil}} \\cdot PR, '
                         '\\qquad PSH = \\frac{H_{\\text{kun}}}{1000\\;\\text{W/m}^2}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '3–5-sahifalar.*',
                   'ru': 'Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati '
                         'Dars maqsadi: Quyosh energiyasining ikki asosiy yo‘nalishini (PV va '
                         'issiqlik/CSP) farqlash, nurlanish turlarini (GHI, DNI, DHI, POA) '
                         'tushunish hamda O‘zbekiston hududlarining quyosh generatsiya '
                         'salohiyatini hisoblash.\n'
                         '\n'
                         '## 1.1. Quyosh energetikasining asosiy yo‘nalishlari\n'
                         '\n'
                         'Quyosh — Yer yuzidagi eng ulkan qayta tiklanuvchi energiya manbaidir. '
                         'Delft Texnologiya Universiteti (2014) va I. Moukhtar (Springer, 2021) '
                         'darsliklarida ko‘rsatilganidek, quyosh nuridan foydalanish ikki yirik '
                         'yo‘nalishga bo‘linadi: Fotoelektrik energetika (PV / FES — eng ommabop): '
                         'Yarimo‘tkazgichli quyosh panellari yorug‘lik energiyasini '
                         'harakatlanuvchi qismlarsiz, shovqinsiz va yoqilg‘isiz to‘g‘ridan-to‘g‘ri '
                         'elektr energiyasiga aylantiradi. Xonadon tomida (3–15 kW) ham, yirik '
                         'sanoat stansiyalarida (5–500 MW) ham keng qo‘llaniladi. Quyosh issiqlik '
                         'energetikasi (Kollektorlar va CSP): Quyosh nuri suvni isitish (uy-joy '
                         'quyosh kollektorlari) yoki ko‘zgular yordamida bir nuqtaga jamlab bug‘ '
                         'hosil qilish va bug‘ turbinasini aylantirish (CSP — konsentratsiyalangan '
                         'quyosh stansiyalari) uchun ishlatiladi. Ushbu qo‘llanmada asosiy e’tibor '
                         'O‘zbekistonda eng jadal rivojlanayotgan quyosh fotoelektrik stansiyalari '
                         '(FES) va ularning energiya saqlash tizimlariga (BESS) qaratiladi.\n'
                         '\n'
                         "![1.1-rasm. O'zbekiston hududlari bo'yicha quyosh radiatsiyasi va PSH "
                         "ko'rsatkichlari](/lessons/solar/dars01_rasm01.png)\n"
                         '\n'
                         '## 1.2. Quyosh nurlanishi va uning tarkibiy qismlari\n'
                         '\n'
                         'Yer atmosferasi chegarasiga yetib keladigan quyosh nurlanishi o‘rtacha '
                         '1361 W/m² (quyosh doimiysi) ni tashkil etadi. Nurlar atmosferadan '
                         'o‘tayotganda bulutlar, chang va gazlar tomonidan qisman yutiladi hamda '
                         'sochiladi. Natijada ochiq kunda Yer yuzasiga maksimal ~1000 W/m² quvvat '
                         'yetib keladi. Aynan shu qiymat (1000 W/m², havo massasi AM 1,5, harorat '
                         '25 °C) butun dunyoda quyosh panellarini sinashning standart sharoiti '
                         '(STC) qilib olingan. Muhandislik hisoblarida va PVsyst dasturida ikkita '
                         'tushunchani aniq ajratish shart: nurlanish quvvati (Irradiance, W/m²) — '
                         'ayni lahzadagi quvvat zichligi; insolyatsiya / nurlanish energiyasi '
                         '(Irradiation, kVt·soat/m²) — ma’lum vaqt (kun yoki yil) davomida '
                         'to‘plangan jami energiya. Belgi To‘liq nomi Oddiy tushuntirish va '
                         'qayerda ishlatiladi? GHI Global Horizontal Irradiation Gorizontal (tekis '
                         'yer) yuzaga tushadigan umumiy quyosh energiyasi (to‘g‘ri + sochilgan). '
                         'Hududning umumiy iqlim pasporti. DNI Direct Normal Irradiation Quyosh '
                         'diskidan to‘g‘ri (sochilmasdan) keladigan tik nur. Trekkerli FES va CSP '
                         'stansiyalari uchun asosiy ko‘rsatkich.\n'
                         '\n'
                         'Belgi To‘liq nomi Oddiy tushuntirish va qayerda ishlatiladi? DHI Diffuse '
                         'Horizontal Irradiation Osmon va bulutlardan sochilib keladigan '
                         'yorug‘lik. Bulutli kunlarda panel faqat DHI hisobiga ishlaydi. POA '
                         '(HPOA) Plane of Array Irradiation Qiya o‘rnatilgan panel tekisligiga '
                         'tushadigan real jami nurlanish (to‘g‘ri + sochilgan + yerdan qaytgan '
                         'albedo). FES hisobida aynan POA ishlatiladi!\n'
                         '\n'
                         '## 1.3. O‘zbekistonning quyosh salohiyati\n'
                         '\n'
                         'O‘zbekiston yiliga 300 dan ortiq quyoshli kunga ega bo‘lib, quyosh '
                         'energetikasi uchun dunyodagi eng qulay hududlardan biridir. Z. T. '
                         'Kenjayev (ToshDTU REM, 2026) va Global Solar Atlas ma’lumotlariga ko‘ra, '
                         'O‘zbekiston hududlarida 1 kWp o‘rnatilgan quyosh stansiyasi yiliga '
                         'o‘rtacha 1 360 dan 1 666 kVt·soatgacha elektr energiyasi ishlab '
                         'chiqaradi (Toshkent shahrida optimal 33° qiyalik va 180° janubiy '
                         'yo‘nalishda — 1 542 kVt·soat/kWp·yil).\n'
                         '\n'
                         'chiqarishi.\n'
                         '\n'
                         '## 1.4. «Pik quyosh soatlari» (PSH) tushunchasi\n'
                         '\n'
                         'Boshlovchilar uchun eng qulay hisob usuli — pik quyosh soatlari (PSH — '
                         'Peak Sun Hours). Agar bir kun davomida panel tekisligiga jami 5,2 '
                         'kVt·soat/m² quyosh energiyasi tushsa, bu panel xuddi 5,2 soat davomida '
                         '1000 W/m² (1 kW/m²) maksimal nurlanish ostida ishlagandek bo‘ladi. Ya’ni '
                         'PSH (soat/kun) = HPOA (kVt·soat/m²·kun)!\n'
                         '\n'
                         '### 1.1-formula. FES ning taxminiy kunlik va yillik elektr energiyasi '
                         'ishlab chiqarishi\n'
                         '\n'
                         '𝐸kun = 𝑃nom · PSH · PR 𝐸yil = 𝑃nom · 𝑌sol bu yerda: Pnom — o‘rnatilgan '
                         'FES quvvati (kWp); PSH — kunlik pik quyosh soatlari (soat/kun); PR — '
                         'tizim unumdorlik koeffitsiyenti (O‘zbekiston issiq iqlimida odatda '
                         '0,78–0,82); Ysol — hududning yillik solishtirma generatsiyasi '
                         '(Toshkentda ≈ 1542 kVt·soat/kWp·yil).\n'
                         '\n'
                         '## 1.1-amaliy masala. Toshkentdagi 10 kWp xonadon FES ning yillik\n'
                         '\n'
                         '> generatsiyasi Sharti: Toshkent shahridagi xonadon tomiga quvvati Pnom '
                         '= 10 kWp bo‘lgan quyosh stansiyasi optimal burchakda (33°, janub) '
                         'o‘rnatildi. 1) Stansiya bir yilda o‘rtacha qancha elektr energiyasi '
                         'ishlab chiqaradi? 2) Yozgi kunda PSH = 6,8 soat va PR = 0,78 bo‘lsa, bir '
                         'kunlik ishlab chiqarish qancha bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. Yillik ishlab chiqarish (Toshkent Ysol = 1542 kVt·soat/kWp·yil):\n'
                         '>\n'
                         '> Eyil = 10 · 1542 = 15 420 kVt·soat/yil (oyiga o‘rtacha ~1 285 '
                         'kVt·soat).\n'
                         '>\n'
                         '> 2. Yozgi bir kunlik ishlab chiqarish:\n'
                         '>\n'
                         '> Ekun = 10 · 6,8 · 0,78 = 53,0 kVt·soat/kun.\n'
                         '\n'
                         '## 1.2-amaliy masala. Oylik elektr iste’moliga qarab kerakli FES '
                         'quvvatini topish\n'
                         '\n'
                         '> **Sharti:** Samarqanddagi kichik korxona yiliga E = 38 000 kVt·soat '
                         'elektr energiyasi iste’mol qiladi. Hududning solishtirma generatsiyasi '
                         'Ysol = 1 585 kVt·soat/kWp·yil. Yillik iste’molni to‘liq qoplash uchun '
                         'qancha quvvatli FES kerak? Yechish:\n'
                         '>\n'
                         '> 1. Kerakli nominal quvvat: Pnom = E / Ysol = 38 000 / 1 585 ≈ 23,97 '
                         'kWp.\n'
                         '>\n'
                         '> 2. Amaliy tanlov: standart 25 kWp quvvatli tarmoqqa ulangan FES '
                         'loyihalanadi.\n'
                         '\n'
                         '## 1-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Nurlanish quvvati (W/m²) — oniy kattalik, insolyatsiya (kVt·soat/m²) — '
                         'ma’lum vaqtdagi jami energiyadir. FES hisobida gorizontal GHI emas, '
                         'balki qiya panel tekisligiga tushadigan HPOA ishlatiladi. O‘zbekistonda '
                         '1 kWp FES yiliga hududga qarab 1 360–1 666 kVt·soat (Toshkentda 1 542 '
                         'kVt·soat) energiya beradi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. GHI va POA nurlanishlari bir-biridan nimasi bilan farq qiladi?\n'
                         '\n'
                         '2. Nega yozgi kunda 10 kWp stansiya 10 × 6,8 = 68 kVt·soat emas, balki '
                         '~53 kVt·soat beradi?\n'
                         '\n'
                         '3. Buxoroda o‘rnatilgan 20 kWp FES bir yilda taxminan qancha elektr '
                         'ishlab chiqaradi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'E_{\\text{yil}} = P_{\\text{kWp}} \\cdot H_{\\text{yil}} \\cdot PR, '
                         '\\qquad PSH = \\frac{H_{\\text{kun}}}{1000\\;\\text{W/m}^2}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '3–5-sahifalar.*',
                   'en': 'Quyosh energetikasi nima? Quyosh radiatsiyasi va O‘zbekiston salohiyati '
                         'Dars maqsadi: Quyosh energiyasining ikki asosiy yo‘nalishini (PV va '
                         'issiqlik/CSP) farqlash, nurlanish turlarini (GHI, DNI, DHI, POA) '
                         'tushunish hamda O‘zbekiston hududlarining quyosh generatsiya '
                         'salohiyatini hisoblash.\n'
                         '\n'
                         '## 1.1. Quyosh energetikasining asosiy yo‘nalishlari\n'
                         '\n'
                         'Quyosh — Yer yuzidagi eng ulkan qayta tiklanuvchi energiya manbaidir. '
                         'Delft Texnologiya Universiteti (2014) va I. Moukhtar (Springer, 2021) '
                         'darsliklarida ko‘rsatilganidek, quyosh nuridan foydalanish ikki yirik '
                         'yo‘nalishga bo‘linadi: Fotoelektrik energetika (PV / FES — eng ommabop): '
                         'Yarimo‘tkazgichli quyosh panellari yorug‘lik energiyasini '
                         'harakatlanuvchi qismlarsiz, shovqinsiz va yoqilg‘isiz to‘g‘ridan-to‘g‘ri '
                         'elektr energiyasiga aylantiradi. Xonadon tomida (3–15 kW) ham, yirik '
                         'sanoat stansiyalarida (5–500 MW) ham keng qo‘llaniladi. Quyosh issiqlik '
                         'energetikasi (Kollektorlar va CSP): Quyosh nuri suvni isitish (uy-joy '
                         'quyosh kollektorlari) yoki ko‘zgular yordamida bir nuqtaga jamlab bug‘ '
                         'hosil qilish va bug‘ turbinasini aylantirish (CSP — konsentratsiyalangan '
                         'quyosh stansiyalari) uchun ishlatiladi. Ushbu qo‘llanmada asosiy e’tibor '
                         'O‘zbekistonda eng jadal rivojlanayotgan quyosh fotoelektrik stansiyalari '
                         '(FES) va ularning energiya saqlash tizimlariga (BESS) qaratiladi.\n'
                         '\n'
                         "![1.1-rasm. O'zbekiston hududlari bo'yicha quyosh radiatsiyasi va PSH "
                         "ko'rsatkichlari](/lessons/solar/dars01_rasm01.png)\n"
                         '\n'
                         '## 1.2. Quyosh nurlanishi va uning tarkibiy qismlari\n'
                         '\n'
                         'Yer atmosferasi chegarasiga yetib keladigan quyosh nurlanishi o‘rtacha '
                         '1361 W/m² (quyosh doimiysi) ni tashkil etadi. Nurlar atmosferadan '
                         'o‘tayotganda bulutlar, chang va gazlar tomonidan qisman yutiladi hamda '
                         'sochiladi. Natijada ochiq kunda Yer yuzasiga maksimal ~1000 W/m² quvvat '
                         'yetib keladi. Aynan shu qiymat (1000 W/m², havo massasi AM 1,5, harorat '
                         '25 °C) butun dunyoda quyosh panellarini sinashning standart sharoiti '
                         '(STC) qilib olingan. Muhandislik hisoblarida va PVsyst dasturida ikkita '
                         'tushunchani aniq ajratish shart: nurlanish quvvati (Irradiance, W/m²) — '
                         'ayni lahzadagi quvvat zichligi; insolyatsiya / nurlanish energiyasi '
                         '(Irradiation, kVt·soat/m²) — ma’lum vaqt (kun yoki yil) davomida '
                         'to‘plangan jami energiya. Belgi To‘liq nomi Oddiy tushuntirish va '
                         'qayerda ishlatiladi? GHI Global Horizontal Irradiation Gorizontal (tekis '
                         'yer) yuzaga tushadigan umumiy quyosh energiyasi (to‘g‘ri + sochilgan). '
                         'Hududning umumiy iqlim pasporti. DNI Direct Normal Irradiation Quyosh '
                         'diskidan to‘g‘ri (sochilmasdan) keladigan tik nur. Trekkerli FES va CSP '
                         'stansiyalari uchun asosiy ko‘rsatkich.\n'
                         '\n'
                         'Belgi To‘liq nomi Oddiy tushuntirish va qayerda ishlatiladi? DHI Diffuse '
                         'Horizontal Irradiation Osmon va bulutlardan sochilib keladigan '
                         'yorug‘lik. Bulutli kunlarda panel faqat DHI hisobiga ishlaydi. POA '
                         '(HPOA) Plane of Array Irradiation Qiya o‘rnatilgan panel tekisligiga '
                         'tushadigan real jami nurlanish (to‘g‘ri + sochilgan + yerdan qaytgan '
                         'albedo). FES hisobida aynan POA ishlatiladi!\n'
                         '\n'
                         '## 1.3. O‘zbekistonning quyosh salohiyati\n'
                         '\n'
                         'O‘zbekiston yiliga 300 dan ortiq quyoshli kunga ega bo‘lib, quyosh '
                         'energetikasi uchun dunyodagi eng qulay hududlardan biridir. Z. T. '
                         'Kenjayev (ToshDTU REM, 2026) va Global Solar Atlas ma’lumotlariga ko‘ra, '
                         'O‘zbekiston hududlarida 1 kWp o‘rnatilgan quyosh stansiyasi yiliga '
                         'o‘rtacha 1 360 dan 1 666 kVt·soatgacha elektr energiyasi ishlab '
                         'chiqaradi (Toshkent shahrida optimal 33° qiyalik va 180° janubiy '
                         'yo‘nalishda — 1 542 kVt·soat/kWp·yil).\n'
                         '\n'
                         'chiqarishi.\n'
                         '\n'
                         '## 1.4. «Pik quyosh soatlari» (PSH) tushunchasi\n'
                         '\n'
                         'Boshlovchilar uchun eng qulay hisob usuli — pik quyosh soatlari (PSH — '
                         'Peak Sun Hours). Agar bir kun davomida panel tekisligiga jami 5,2 '
                         'kVt·soat/m² quyosh energiyasi tushsa, bu panel xuddi 5,2 soat davomida '
                         '1000 W/m² (1 kW/m²) maksimal nurlanish ostida ishlagandek bo‘ladi. Ya’ni '
                         'PSH (soat/kun) = HPOA (kVt·soat/m²·kun)!\n'
                         '\n'
                         '### 1.1-formula. FES ning taxminiy kunlik va yillik elektr energiyasi '
                         'ishlab chiqarishi\n'
                         '\n'
                         '𝐸kun = 𝑃nom · PSH · PR 𝐸yil = 𝑃nom · 𝑌sol bu yerda: Pnom — o‘rnatilgan '
                         'FES quvvati (kWp); PSH — kunlik pik quyosh soatlari (soat/kun); PR — '
                         'tizim unumdorlik koeffitsiyenti (O‘zbekiston issiq iqlimida odatda '
                         '0,78–0,82); Ysol — hududning yillik solishtirma generatsiyasi '
                         '(Toshkentda ≈ 1542 kVt·soat/kWp·yil).\n'
                         '\n'
                         '## 1.1-amaliy masala. Toshkentdagi 10 kWp xonadon FES ning yillik\n'
                         '\n'
                         '> generatsiyasi Sharti: Toshkent shahridagi xonadon tomiga quvvati Pnom '
                         '= 10 kWp bo‘lgan quyosh stansiyasi optimal burchakda (33°, janub) '
                         'o‘rnatildi. 1) Stansiya bir yilda o‘rtacha qancha elektr energiyasi '
                         'ishlab chiqaradi? 2) Yozgi kunda PSH = 6,8 soat va PR = 0,78 bo‘lsa, bir '
                         'kunlik ishlab chiqarish qancha bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. Yillik ishlab chiqarish (Toshkent Ysol = 1542 kVt·soat/kWp·yil):\n'
                         '>\n'
                         '> Eyil = 10 · 1542 = 15 420 kVt·soat/yil (oyiga o‘rtacha ~1 285 '
                         'kVt·soat).\n'
                         '>\n'
                         '> 2. Yozgi bir kunlik ishlab chiqarish:\n'
                         '>\n'
                         '> Ekun = 10 · 6,8 · 0,78 = 53,0 kVt·soat/kun.\n'
                         '\n'
                         '## 1.2-amaliy masala. Oylik elektr iste’moliga qarab kerakli FES '
                         'quvvatini topish\n'
                         '\n'
                         '> **Sharti:** Samarqanddagi kichik korxona yiliga E = 38 000 kVt·soat '
                         'elektr energiyasi iste’mol qiladi. Hududning solishtirma generatsiyasi '
                         'Ysol = 1 585 kVt·soat/kWp·yil. Yillik iste’molni to‘liq qoplash uchun '
                         'qancha quvvatli FES kerak? Yechish:\n'
                         '>\n'
                         '> 1. Kerakli nominal quvvat: Pnom = E / Ysol = 38 000 / 1 585 ≈ 23,97 '
                         'kWp.\n'
                         '>\n'
                         '> 2. Amaliy tanlov: standart 25 kWp quvvatli tarmoqqa ulangan FES '
                         'loyihalanadi.\n'
                         '\n'
                         '## 1-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Nurlanish quvvati (W/m²) — oniy kattalik, insolyatsiya (kVt·soat/m²) — '
                         'ma’lum vaqtdagi jami energiyadir. FES hisobida gorizontal GHI emas, '
                         'balki qiya panel tekisligiga tushadigan HPOA ishlatiladi. O‘zbekistonda '
                         '1 kWp FES yiliga hududga qarab 1 360–1 666 kVt·soat (Toshkentda 1 542 '
                         'kVt·soat) energiya beradi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. GHI va POA nurlanishlari bir-biridan nimasi bilan farq qiladi?\n'
                         '\n'
                         '2. Nega yozgi kunda 10 kWp stansiya 10 × 6,8 = 68 kVt·soat emas, balki '
                         '~53 kVt·soat beradi?\n'
                         '\n'
                         '3. Buxoroda o‘rnatilgan 20 kWp FES bir yilda taxminan qancha elektr '
                         'ishlab chiqaradi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'E_{\\text{yil}} = P_{\\text{kWp}} \\cdot H_{\\text{yil}} \\cdot PR, '
                         '\\qquad PSH = \\frac{H_{\\text{kun}}}{1000\\;\\text{W/m}^2}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '3–5-sahifalar.*'},
  'quiz_data': [{'id': 's1_q1',
                 'question_i18n': {'uz': 'Quyosh panellarini sinashning standart sharoiti (STC) '
                                         'qaysi parametrlardan iborat?',
                                   'ru': 'Какие параметры определяют стандартные условия испытаний '
                                         '(STC) солнечных панелей?',
                                   'en': 'Which parameters define Standard Test Conditions (STC) '
                                         'for solar panels?'},
                 'options_i18n': {'uz': ['800 W/m², AM 1,0, 20 °C',
                                         '1000 W/m², AM 1,5, 25 °C',
                                         '1361 W/m², AM 1,5, 25 °C',
                                         '1000 W/m², AM 2,0, 45 °C'],
                                  'ru': ['800 Вт/м², AM 1.0, 20 °C',
                                         '1000 Вт/м², AM 1.5, 25 °C',
                                         '1361 Вт/м², AM 1.5, 25 °C',
                                         '1000 Вт/м², AM 2.0, 45 °C'],
                                  'en': ['800 W/m², AM 1.0, 20 °C',
                                         '1000 W/m², AM 1.5, 25 °C',
                                         '1361 W/m², AM 1.5, 25 °C',
                                         '1000 W/m², AM 2.0, 45 °C']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'STC — 1000 W/m² nurlanish, AM 1,5 havo massasi va 25 '
                                            '°C element harorati.',
                                      'ru': 'STC соответствует 1000 Вт/м², AM 1.5 и температуре '
                                            'элемента 25 °C.',
                                      'en': 'STC is defined as 1000 W/m² irradiance, AM 1.5 '
                                            'spectrum, and 25 °C cell temperature.'}},
                {'id': 's1_q2',
                 'question_i18n': {'uz': 'Qiya o‘rnatilgan quyosh paneli tekisligiga tushadigan '
                                         'real jami nurlanish qaysi belgi bilan ifodalanadi?',
                                   'ru': 'Каким обозначением выражается реальная суммарная '
                                         'радиация на наклонную плоскость панели?',
                                   'en': 'Which metric represents total real solar irradiation '
                                         'incident on the tilted panel plane?'},
                 'options_i18n': {'uz': ['GHI', 'DNI', 'DHI', 'POA (H_POA)'],
                                  'ru': ['GHI', 'DNI', 'DHI', 'POA (H_POA)'],
                                  'en': ['GHI', 'DNI', 'DHI', 'POA (H_POA)']},
                 'correct_index': 3,
                 'explanation_i18n': {'uz': 'POA (Plane of Array) to‘g‘ri, sochilgan va yerdan '
                                            'qaytgan (albedo) nurlanish yig‘indisidir.',
                                      'ru': 'POA (Plane of Array) учитывает прямую, рассеянную и '
                                            'отражённую (альбедо) радиацию.',
                                      'en': 'POA (Plane of Array) combines direct, diffuse, and '
                                            'ground-reflected (albedo) irradiation on the tilted '
                                            'surface.'}},
                {'id': 's1_q3',
                 'question_i18n': {'uz': 'Toshkent shahrida optimal 33° qiyalik va 180° janubiy '
                                         'yo‘nalishda 1 kWp FES yiliga o‘rtacha qancha elektr '
                                         'beradi?',
                                   'ru': 'Сколько электроэнергии в год в среднем вырабатывает 1 '
                                         'кВтp ФЭС в Ташкенте (33°, юг 180°)?',
                                   'en': 'What is the average annual specific yield of 1 kWp PV in '
                                         'Tashkent (33° tilt, 180° south)?'},
                 'options_i18n': {'uz': ['950 kVt·soat',
                                         '1 200 kVt·soat',
                                         '1 542 kVt·soat',
                                         '2 300 kVt·soat'],
                                  'ru': ['950 кВт·ч', '1 200 кВт·ч', '1 542 кВт·ч', '2 300 кВт·ч'],
                                  'en': ['950 kWh', '1,200 kWh', '1,542 kWh', '2,300 kWh']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Toshkentda 33°/180° optimal holatda 1 kWp FES yiliga '
                                            '~1 542 kVt·soat ishlab chiqaradi.',
                                      'ru': 'В Ташкенте при оптимальном угле 33° на юг удельная '
                                            'выработка составляет ~1 542 кВт·ч/кВтp·год.',
                                      'en': 'In Tashkent at optimal 33° south tilt, specific yield '
                                            'is ~1,542 kWh/kWp·yr.'}},
                {'id': 's1_q4',
                 'question_i18n': {'uz': '10 kWp stansiya yozgi kunda PSH = 6,8 soat va PR = 0,78 '
                                         'bo‘lsa, taxminan qancha elektr ishlab chiqaradi?',
                                   'ru': 'Сколько электроэнергии выработает ФЭС 10 кВтp за летний '
                                         'день при PSH = 6,8 ч и PR = 0,78?',
                                   'en': 'How much energy does a 10 kWp PV system produce on a '
                                         'summer day with PSH = 6.8 h and PR = 0.78?'},
                 'options_i18n': {'uz': ['68,0 kVt·soat',
                                         '53,0 kVt·soat',
                                         '41,2 kVt·soat',
                                         '78,0 kVt·soat'],
                                  'ru': ['68,0 кВт·ч', '53,0 кВт·ч', '41,2 кВт·ч', '78,0 кВт·ч'],
                                  'en': ['68.0 kWh', '53.0 kWh', '41.2 kWh', '78.0 kWh']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'E_kun = P_nom · PSH · PR = 10 · 6,8 · 0,78 = 53,0 '
                                            'kVt·soat.',
                                      'ru': 'E_сут = 10 · 6,8 · 0,78 = 53,0 кВт·ч.',
                                      'en': 'E_day = 10 × 6.8 × 0.78 = 53.0 kWh.'}},
                {'id': 's1_q5',
                 'question_i18n': {'uz': 'Nurlanish quvvati (Irradiance) va insolyatsiya '
                                         '(Irradiation) o‘lchov birliklari qaysi qatorda to‘g‘ri '
                                         'berilgan?',
                                   'ru': 'В какой строке правильно указаны единицы измерения '
                                         'мощности излучения (Irradiance) и инсоляции '
                                         '(Irradiation)?',
                                   'en': 'Which row correctly pairs the units of Irradiance and '
                                         'Irradiation?'},
                 'options_i18n': {'uz': ['kVt·soat/m² va W/m²',
                                         'W/m² va kVt·soat/m²',
                                         'V/m² va A/m²',
                                         'J/kg va W/m'],
                                  'ru': ['кВт·ч/м² и Вт/м²',
                                         'Вт/м² и кВт·ч/м²',
                                         'В/м² и А/м²',
                                         'Дж/кг и Вт/м'],
                                  'en': ['kWh/m² and W/m²',
                                         'W/m² and kWh/m²',
                                         'V/m² and A/m²',
                                         'J/kg and W/m']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Nurlanish quvvati (oniy) W/m², insolyatsiya (vaqt '
                                            'bo‘yicha energiya) esa kVt·soat/m² bilan o‘lchanadi.',
                                      'ru': 'Irradiance измеряется в Вт/м², а Irradiation '
                                            '(накопленная энергия) — в кВт·ч/м².',
                                      'en': 'Instantaneous irradiance is measured in W/m², while '
                                            'accumulated irradiation is in kWh/m².'}}]},
 {'order_index': 2,
  'title_i18n': {'uz': '2-dars. Quyosh elementining ishlashi: fotoeffekt, p-n o‘tish va I–V '
                       'xarakteristika',
                 'ru': 'Урок 2. Работа солнечного элемента: фотоэффект, p-n переход и ВАХ (I–V)',
                 'en': 'Lesson 2. Solar Cell Physics: Photoelectric Effect, p-n Junction, and I–V '
                       'Curve'},
  'content_i18n': {'uz': '**Quyosh elementining ishlashi:** fotoeffekt, p-n o‘tish va I–V '
                         'xarakteristika Dars maqsadi: Quyosh nuri kremniy plastinkasida qanday '
                         'qilib doimiy tok (DC) hosil qilishini, I–V va P–V egri chiziqlarining '
                         'asosiy nuqtalarini (Voc, Isc, MPP, FF, η) hamda haroratning panel '
                         'kuchlanishiga ta’sirini tushunish.\n'
                         '\n'
                         '## 2.1. Quyosh nuri qanday qilib elektr tokiga aylanadi?\n'
                         '\n'
                         'Zamonaviy quyosh panellarining 95 foizdan ortig‘i kremniy (Si) '
                         'yarimo‘tkazgichidan tayyorlanadi (Delft TU, 2014). Oddiy qilib '
                         'tushuntirganda, bitta quyosh elementi (yacheyka) ikki yupqa qatlamning '
                         'birlashmasidan — p–n o‘tishdan iborat: yuqori qatlam ortiqcha '
                         'elektronlarga ega (n-tur, fosfor qo‘shilgan), pastki qatlam esa bo‘sh '
                         'o‘rinlar — kovaklarga ega (p-tur, bor qo‘shilgan). Quyosh nuri zarralari '
                         '(fotonlar) kremniyga urilganda elektronlarni atomdan uzib chiqaradi '
                         '(ichki fotoeffekt). Ikki qatlam chegarasidagi ichki elektr maydon '
                         'elektronlarni bir tomonga (yuqoriga), kovaklarni ikkinchi tomonga '
                         '(pastga) ajratib yuboradi. Agar yuqori va pastki metall kontaktlarni '
                         'tashqi yuklamaga (masalan, lampochka yoki invertorga) ulasak, zanjir '
                         'bo‘ylab doimiy elektr toki (DC) oqa boshlaydi! Bitta kremniy elementi '
                         'atigi 0,55–0,68 V kuchlanish beradi, shuning uchun 60, 72 yoki 144 ta '
                         'element ketma-ket ulanib bitta quyosh panelini (40–50 V) hosil qiladi. '
                         'Quyosh fotonlari n-qatlam (− elektronlar) p-qatlam (+ kovaklar) Tashqi '
                         'yuklama (DC tok oqimi) e⁻ → 1 ta kremniy element ≈ 0,6 V\n'
                         '\n'
                         '![2.1-rasm. Quyosh panelining I–V va P–V xarakteristikasi hamda MPP '
                         'nuqtasi](/lessons/solar/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.2. I–V va P–V xarakteristika: 4 ta asosiy nuqta\n'
                         '\n'
                         'Quyosh panelining «pasport yuragi» — uning tok-kuchlanish (I–V) va '
                         'quvvat-kuchlanish (P– V) egri chiziqlaridir. Har bir quyosh panelida '
                         'to‘rtta asosiy elektr kattalik mavjud: Salt yurish kuchlanishi (Voc, V): '
                         'Panelga hech narsa ulanmagan (ochiq zanjir, I = 0) holatdagi eng katta '
                         'kuchlanish. Invertorning maksimal kirish kuchlanishini tekshirishda '
                         'ishlatiladi! Qisqa tutashuv toki (Isc, A): Panelning plyus va minus '
                         'simlari bevosita tutashtirilgandagi (V = 0) eng katta tok. Saqlagich va '
                         'kabellarni tanlashda ishlatiladi. Maksimal quvvat nuqtasi (MPP — Vmp, '
                         'Imp): Panel eng ko‘p quvvat (Pmax = Vmp · Imp) beradigan oltin nuqta. '
                         'Zamonaviy invertorlar ichidagi MPPT kontrolleri panelni doim aynan shu '
                         'nuqtada ushlab turadi. To‘ldirish koeffitsiyenti (FF) va FIK (η): FF '
                         'panel sifatini ko‘rsatadi (sifatli kremniy panellarda 0,76–0,83), η esa '
                         'panelga tushgan quyosh nurining necha foizi elektrga aylanganini '
                         'bildiradi\n'
                         '\n'
                         '(zamonaviy panellarda 21–23,5 %).\n'
                         '\n'
                         '![2.2-rasm. Kremniyli p–n fotoelement tuzilishi va fotoeffekt '
                         'mexanizmi](/lessons/solar/dars02_rasm02.png)\n'
                         '\n'
                         '### 2.1-formula. To‘ldirish koeffitsiyenti (FF), FIK (η) va harorat '
                         'tuzatmasi\n'
                         '\n'
                         'FF = 𝑉𝑚𝑝· 𝐼𝑚𝑝 𝑉𝑜𝑐· 𝐼𝑠𝑐 𝜂= 𝑃max 𝑆· 𝐸· 100 % 𝑉𝑜𝑐(𝑇) = 𝑉𝑜𝑐[1 + ( 𝑇−25 ) 𝛽𝑇 '
                         '100 ] bu yerda: S — panel yuzasi (m²); E = 1000 W/m² (STC nurlanish); T '
                         '— element harorati (°C); βT — kuchlanishning harorat koeffitsiyenti '
                         '(manfiy qiymat, odatda −0,25 dan −0,30 %/°C gacha).\n'
                         '\n'
                         '## 2.3. Nega yozda issiq havoda quyosh paneli quvvati pasayadi?\n'
                         '\n'
                         'Boshlovchilar ko‘pincha «havo qancha issiq bo‘lsa, quyosh paneli shuncha '
                         'ko‘p tok beradi» deb o‘ylashadi. Aslida buning aksi! Quyosh paneliga '
                         'issiqlik emas, yorug‘lik kerak. Harorat 25 °C dan har +1 °C ga oshganda '
                         'panelning kuchlanishi (Voc) taxminan 0,26–0,30 % ga, quvvati (Pmax) esa '
                         '0,30– 0,36 % ga pasayadi. O‘zbekistonning yozgi jaziramasida havo +42 °C '
                         'bo‘lganda, tomdagi qora panel 65–70 °C gacha qiziydi va uning quvvati '
                         'pasportdagidan 12–16 % kamayadi. Aksincha, qishki sovuqda (−15 °C) '
                         'kuchlanish keskin ko‘tariladi — agar loyihachi buni hisobga olmasa, '
                         'qishki sovuq tongda invertor yonib ketishi mumkin!\n'
                         '\n'
                         'chiziqlari.\n'
                         '\n'
                         '## 2.1-amaliy masala (Kenjayev kursi asosida). Panel FIK va FF ni '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 550 Wp quyosh panelining pasport ko‘rsatkichlari: Voc = '
                         '49,83 V, Isc = 13,80 A, Vmp = 41,80 V, Imp = 13,16 A. Panel o‘lchamlari '
                         '2,278 m × 1,134 m. To‘ldirish koeffitsiyenti (FF) va FIK (η) ni '
                         'hisoblang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '>\n'
                         '> 1. Nominal quvvatni tekshiramiz: Pmax = 41,80 · 13,16 = 550,1 W.\n'
                         '>\n'
                         '> 2. To‘ldirish koeffitsiyenti: FF = 550,1 / (49,83 · 13,80) = 550,1 / '
                         '687,65 = 0,800 (80,0 %) — juda\n'
                         '>\n'
                         '> sifatli ko‘rsatkich.\n'
                         '>\n'
                         '> 3. Panel yuzasi: S = 2,278 · 1,134 = 2,583 m².\n'
                         '>\n'
                         '> 4. FIK (STC, E = 1000 W/m²): η = 550,1 / (2,583 · 1000) · 100 % = 21,3 '
                         '%.\n'
                         '\n'
                         '## 2.2-amaliy masala. Qishki sovuqda (−15 °C) kuchlanish o‘sishini '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Yuqoridagi panel uchun Voc = 49,83 V (25 °C da) va harorat '
                         'koeffitsiyenti βT = −0,28 %/ °C. Qishda T = −15 °C sovuqda bitta '
                         'panelning salt yurish kuchlanishi qanchaga ko‘tariladi? Yechish:\n'
                         '>\n'
                         '> 1. Harorat farqi: T − 25 = −15 − 25 = −40 °C.\n'
                         '>\n'
                         '> 2. 2.1-formuladan: Voc(−15 °C) = 49,83 · [1 + (−40 · (−0,28)) / 100] = '
                         '49,83 · (1 + 0,112) = 55,41\n'
                         '>\n'
                         '> V. Xulosa: Qishki sovuqda bitta panel kuchlanishi +5,58 V ga (11,2 % '
                         'ga) oshdi! 18 ta panel ketma- ket ulangan stringda bu +100 V ortiqcha '
                         'kuchlanish deganidir.\n'
                         '\n'
                         '## 2-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Quyosh paneli ichki fotoeffekt hisobiga doimiy tok (DC) ishlab '
                         'chiqaradi; yorug‘lik kuchi tokni (I), harorat esa kuchlanishni (V) '
                         'boshqaradi. Issiq havoda panel kuchlanishi va quvvati pasayadi, qishki '
                         'sovuqda esa Voc ko‘tariladi. Sifatli zamonaviy panelda FF ≈ 0,78–0,82 va '
                         'η ≈ 21–23 % bo‘ladi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Voc va Vmp kuchlanishlari qaysi ish rejimlarida o‘lchanadi?\n'
                         '\n'
                         '2. Nega yozda +42 °C issiqda panel quvvati bahordagi +20 °C quyoshli '
                         'kundan kamroq bo‘lishi mumkin?\n'
                         '\n'
                         '3. Agar panel yuzasi 2,6 m² va quvvati 585 Wp bo‘lsa, uning FIK nechaga '
                         'teng?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'FF = \\frac{V_{mp} \\cdot I_{mp}}{V_{oc} \\cdot I_{sc}}, \\qquad \\eta = '
                         '\\frac{P_{\\max}}{G_{\\text{STC}} \\cdot A_{\\text{panel}}}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'P(T) = P_{\\text{STC}} \\cdot \\left[1 + \\gamma_P \\cdot '
                         '(T_{\\text{cell}} - 25)\\right]\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '6–8-sahifalar.*',
                   'ru': '**Quyosh elementining ishlashi:** fotoeffekt, p-n o‘tish va I–V '
                         'xarakteristika Dars maqsadi: Quyosh nuri kremniy plastinkasida qanday '
                         'qilib doimiy tok (DC) hosil qilishini, I–V va P–V egri chiziqlarining '
                         'asosiy nuqtalarini (Voc, Isc, MPP, FF, η) hamda haroratning panel '
                         'kuchlanishiga ta’sirini tushunish.\n'
                         '\n'
                         '## 2.1. Quyosh nuri qanday qilib elektr tokiga aylanadi?\n'
                         '\n'
                         'Zamonaviy quyosh panellarining 95 foizdan ortig‘i kremniy (Si) '
                         'yarimo‘tkazgichidan tayyorlanadi (Delft TU, 2014). Oddiy qilib '
                         'tushuntirganda, bitta quyosh elementi (yacheyka) ikki yupqa qatlamning '
                         'birlashmasidan — p–n o‘tishdan iborat: yuqori qatlam ortiqcha '
                         'elektronlarga ega (n-tur, fosfor qo‘shilgan), pastki qatlam esa bo‘sh '
                         'o‘rinlar — kovaklarga ega (p-tur, bor qo‘shilgan). Quyosh nuri zarralari '
                         '(fotonlar) kremniyga urilganda elektronlarni atomdan uzib chiqaradi '
                         '(ichki fotoeffekt). Ikki qatlam chegarasidagi ichki elektr maydon '
                         'elektronlarni bir tomonga (yuqoriga), kovaklarni ikkinchi tomonga '
                         '(pastga) ajratib yuboradi. Agar yuqori va pastki metall kontaktlarni '
                         'tashqi yuklamaga (masalan, lampochka yoki invertorga) ulasak, zanjir '
                         'bo‘ylab doimiy elektr toki (DC) oqa boshlaydi! Bitta kremniy elementi '
                         'atigi 0,55–0,68 V kuchlanish beradi, shuning uchun 60, 72 yoki 144 ta '
                         'element ketma-ket ulanib bitta quyosh panelini (40–50 V) hosil qiladi. '
                         'Quyosh fotonlari n-qatlam (− elektronlar) p-qatlam (+ kovaklar) Tashqi '
                         'yuklama (DC tok oqimi) e⁻ → 1 ta kremniy element ≈ 0,6 V\n'
                         '\n'
                         '![2.1-rasm. Quyosh panelining I–V va P–V xarakteristikasi hamda MPP '
                         'nuqtasi](/lessons/solar/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.2. I–V va P–V xarakteristika: 4 ta asosiy nuqta\n'
                         '\n'
                         'Quyosh panelining «pasport yuragi» — uning tok-kuchlanish (I–V) va '
                         'quvvat-kuchlanish (P– V) egri chiziqlaridir. Har bir quyosh panelida '
                         'to‘rtta asosiy elektr kattalik mavjud: Salt yurish kuchlanishi (Voc, V): '
                         'Panelga hech narsa ulanmagan (ochiq zanjir, I = 0) holatdagi eng katta '
                         'kuchlanish. Invertorning maksimal kirish kuchlanishini tekshirishda '
                         'ishlatiladi! Qisqa tutashuv toki (Isc, A): Panelning plyus va minus '
                         'simlari bevosita tutashtirilgandagi (V = 0) eng katta tok. Saqlagich va '
                         'kabellarni tanlashda ishlatiladi. Maksimal quvvat nuqtasi (MPP — Vmp, '
                         'Imp): Panel eng ko‘p quvvat (Pmax = Vmp · Imp) beradigan oltin nuqta. '
                         'Zamonaviy invertorlar ichidagi MPPT kontrolleri panelni doim aynan shu '
                         'nuqtada ushlab turadi. To‘ldirish koeffitsiyenti (FF) va FIK (η): FF '
                         'panel sifatini ko‘rsatadi (sifatli kremniy panellarda 0,76–0,83), η esa '
                         'panelga tushgan quyosh nurining necha foizi elektrga aylanganini '
                         'bildiradi\n'
                         '\n'
                         '(zamonaviy panellarda 21–23,5 %).\n'
                         '\n'
                         '![2.2-rasm. Kremniyli p–n fotoelement tuzilishi va fotoeffekt '
                         'mexanizmi](/lessons/solar/dars02_rasm02.png)\n'
                         '\n'
                         '### 2.1-formula. To‘ldirish koeffitsiyenti (FF), FIK (η) va harorat '
                         'tuzatmasi\n'
                         '\n'
                         'FF = 𝑉𝑚𝑝· 𝐼𝑚𝑝 𝑉𝑜𝑐· 𝐼𝑠𝑐 𝜂= 𝑃max 𝑆· 𝐸· 100 % 𝑉𝑜𝑐(𝑇) = 𝑉𝑜𝑐[1 + ( 𝑇−25 ) 𝛽𝑇 '
                         '100 ] bu yerda: S — panel yuzasi (m²); E = 1000 W/m² (STC nurlanish); T '
                         '— element harorati (°C); βT — kuchlanishning harorat koeffitsiyenti '
                         '(manfiy qiymat, odatda −0,25 dan −0,30 %/°C gacha).\n'
                         '\n'
                         '## 2.3. Nega yozda issiq havoda quyosh paneli quvvati pasayadi?\n'
                         '\n'
                         'Boshlovchilar ko‘pincha «havo qancha issiq bo‘lsa, quyosh paneli shuncha '
                         'ko‘p tok beradi» deb o‘ylashadi. Aslida buning aksi! Quyosh paneliga '
                         'issiqlik emas, yorug‘lik kerak. Harorat 25 °C dan har +1 °C ga oshganda '
                         'panelning kuchlanishi (Voc) taxminan 0,26–0,30 % ga, quvvati (Pmax) esa '
                         '0,30– 0,36 % ga pasayadi. O‘zbekistonning yozgi jaziramasida havo +42 °C '
                         'bo‘lganda, tomdagi qora panel 65–70 °C gacha qiziydi va uning quvvati '
                         'pasportdagidan 12–16 % kamayadi. Aksincha, qishki sovuqda (−15 °C) '
                         'kuchlanish keskin ko‘tariladi — agar loyihachi buni hisobga olmasa, '
                         'qishki sovuq tongda invertor yonib ketishi mumkin!\n'
                         '\n'
                         'chiziqlari.\n'
                         '\n'
                         '## 2.1-amaliy masala (Kenjayev kursi asosida). Panel FIK va FF ni '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 550 Wp quyosh panelining pasport ko‘rsatkichlari: Voc = '
                         '49,83 V, Isc = 13,80 A, Vmp = 41,80 V, Imp = 13,16 A. Panel o‘lchamlari '
                         '2,278 m × 1,134 m. To‘ldirish koeffitsiyenti (FF) va FIK (η) ni '
                         'hisoblang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '>\n'
                         '> 1. Nominal quvvatni tekshiramiz: Pmax = 41,80 · 13,16 = 550,1 W.\n'
                         '>\n'
                         '> 2. To‘ldirish koeffitsiyenti: FF = 550,1 / (49,83 · 13,80) = 550,1 / '
                         '687,65 = 0,800 (80,0 %) — juda\n'
                         '>\n'
                         '> sifatli ko‘rsatkich.\n'
                         '>\n'
                         '> 3. Panel yuzasi: S = 2,278 · 1,134 = 2,583 m².\n'
                         '>\n'
                         '> 4. FIK (STC, E = 1000 W/m²): η = 550,1 / (2,583 · 1000) · 100 % = 21,3 '
                         '%.\n'
                         '\n'
                         '## 2.2-amaliy masala. Qishki sovuqda (−15 °C) kuchlanish o‘sishini '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Yuqoridagi panel uchun Voc = 49,83 V (25 °C da) va harorat '
                         'koeffitsiyenti βT = −0,28 %/ °C. Qishda T = −15 °C sovuqda bitta '
                         'panelning salt yurish kuchlanishi qanchaga ko‘tariladi? Yechish:\n'
                         '>\n'
                         '> 1. Harorat farqi: T − 25 = −15 − 25 = −40 °C.\n'
                         '>\n'
                         '> 2. 2.1-formuladan: Voc(−15 °C) = 49,83 · [1 + (−40 · (−0,28)) / 100] = '
                         '49,83 · (1 + 0,112) = 55,41\n'
                         '>\n'
                         '> V. Xulosa: Qishki sovuqda bitta panel kuchlanishi +5,58 V ga (11,2 % '
                         'ga) oshdi! 18 ta panel ketma- ket ulangan stringda bu +100 V ortiqcha '
                         'kuchlanish deganidir.\n'
                         '\n'
                         '## 2-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Quyosh paneli ichki fotoeffekt hisobiga doimiy tok (DC) ishlab '
                         'chiqaradi; yorug‘lik kuchi tokni (I), harorat esa kuchlanishni (V) '
                         'boshqaradi. Issiq havoda panel kuchlanishi va quvvati pasayadi, qishki '
                         'sovuqda esa Voc ko‘tariladi. Sifatli zamonaviy panelda FF ≈ 0,78–0,82 va '
                         'η ≈ 21–23 % bo‘ladi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Voc va Vmp kuchlanishlari qaysi ish rejimlarida o‘lchanadi?\n'
                         '\n'
                         '2. Nega yozda +42 °C issiqda panel quvvati bahordagi +20 °C quyoshli '
                         'kundan kamroq bo‘lishi mumkin?\n'
                         '\n'
                         '3. Agar panel yuzasi 2,6 m² va quvvati 585 Wp bo‘lsa, uning FIK nechaga '
                         'teng?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'FF = \\frac{V_{mp} \\cdot I_{mp}}{V_{oc} \\cdot I_{sc}}, \\qquad \\eta = '
                         '\\frac{P_{\\max}}{G_{\\text{STC}} \\cdot A_{\\text{panel}}}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'P(T) = P_{\\text{STC}} \\cdot \\left[1 + \\gamma_P \\cdot '
                         '(T_{\\text{cell}} - 25)\\right]\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '6–8-sahifalar.*',
                   'en': '**Quyosh elementining ishlashi:** fotoeffekt, p-n o‘tish va I–V '
                         'xarakteristika Dars maqsadi: Quyosh nuri kremniy plastinkasida qanday '
                         'qilib doimiy tok (DC) hosil qilishini, I–V va P–V egri chiziqlarining '
                         'asosiy nuqtalarini (Voc, Isc, MPP, FF, η) hamda haroratning panel '
                         'kuchlanishiga ta’sirini tushunish.\n'
                         '\n'
                         '## 2.1. Quyosh nuri qanday qilib elektr tokiga aylanadi?\n'
                         '\n'
                         'Zamonaviy quyosh panellarining 95 foizdan ortig‘i kremniy (Si) '
                         'yarimo‘tkazgichidan tayyorlanadi (Delft TU, 2014). Oddiy qilib '
                         'tushuntirganda, bitta quyosh elementi (yacheyka) ikki yupqa qatlamning '
                         'birlashmasidan — p–n o‘tishdan iborat: yuqori qatlam ortiqcha '
                         'elektronlarga ega (n-tur, fosfor qo‘shilgan), pastki qatlam esa bo‘sh '
                         'o‘rinlar — kovaklarga ega (p-tur, bor qo‘shilgan). Quyosh nuri zarralari '
                         '(fotonlar) kremniyga urilganda elektronlarni atomdan uzib chiqaradi '
                         '(ichki fotoeffekt). Ikki qatlam chegarasidagi ichki elektr maydon '
                         'elektronlarni bir tomonga (yuqoriga), kovaklarni ikkinchi tomonga '
                         '(pastga) ajratib yuboradi. Agar yuqori va pastki metall kontaktlarni '
                         'tashqi yuklamaga (masalan, lampochka yoki invertorga) ulasak, zanjir '
                         'bo‘ylab doimiy elektr toki (DC) oqa boshlaydi! Bitta kremniy elementi '
                         'atigi 0,55–0,68 V kuchlanish beradi, shuning uchun 60, 72 yoki 144 ta '
                         'element ketma-ket ulanib bitta quyosh panelini (40–50 V) hosil qiladi. '
                         'Quyosh fotonlari n-qatlam (− elektronlar) p-qatlam (+ kovaklar) Tashqi '
                         'yuklama (DC tok oqimi) e⁻ → 1 ta kremniy element ≈ 0,6 V\n'
                         '\n'
                         '![2.1-rasm. Quyosh panelining I–V va P–V xarakteristikasi hamda MPP '
                         'nuqtasi](/lessons/solar/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.2. I–V va P–V xarakteristika: 4 ta asosiy nuqta\n'
                         '\n'
                         'Quyosh panelining «pasport yuragi» — uning tok-kuchlanish (I–V) va '
                         'quvvat-kuchlanish (P– V) egri chiziqlaridir. Har bir quyosh panelida '
                         'to‘rtta asosiy elektr kattalik mavjud: Salt yurish kuchlanishi (Voc, V): '
                         'Panelga hech narsa ulanmagan (ochiq zanjir, I = 0) holatdagi eng katta '
                         'kuchlanish. Invertorning maksimal kirish kuchlanishini tekshirishda '
                         'ishlatiladi! Qisqa tutashuv toki (Isc, A): Panelning plyus va minus '
                         'simlari bevosita tutashtirilgandagi (V = 0) eng katta tok. Saqlagich va '
                         'kabellarni tanlashda ishlatiladi. Maksimal quvvat nuqtasi (MPP — Vmp, '
                         'Imp): Panel eng ko‘p quvvat (Pmax = Vmp · Imp) beradigan oltin nuqta. '
                         'Zamonaviy invertorlar ichidagi MPPT kontrolleri panelni doim aynan shu '
                         'nuqtada ushlab turadi. To‘ldirish koeffitsiyenti (FF) va FIK (η): FF '
                         'panel sifatini ko‘rsatadi (sifatli kremniy panellarda 0,76–0,83), η esa '
                         'panelga tushgan quyosh nurining necha foizi elektrga aylanganini '
                         'bildiradi\n'
                         '\n'
                         '(zamonaviy panellarda 21–23,5 %).\n'
                         '\n'
                         '![2.2-rasm. Kremniyli p–n fotoelement tuzilishi va fotoeffekt '
                         'mexanizmi](/lessons/solar/dars02_rasm02.png)\n'
                         '\n'
                         '### 2.1-formula. To‘ldirish koeffitsiyenti (FF), FIK (η) va harorat '
                         'tuzatmasi\n'
                         '\n'
                         'FF = 𝑉𝑚𝑝· 𝐼𝑚𝑝 𝑉𝑜𝑐· 𝐼𝑠𝑐 𝜂= 𝑃max 𝑆· 𝐸· 100 % 𝑉𝑜𝑐(𝑇) = 𝑉𝑜𝑐[1 + ( 𝑇−25 ) 𝛽𝑇 '
                         '100 ] bu yerda: S — panel yuzasi (m²); E = 1000 W/m² (STC nurlanish); T '
                         '— element harorati (°C); βT — kuchlanishning harorat koeffitsiyenti '
                         '(manfiy qiymat, odatda −0,25 dan −0,30 %/°C gacha).\n'
                         '\n'
                         '## 2.3. Nega yozda issiq havoda quyosh paneli quvvati pasayadi?\n'
                         '\n'
                         'Boshlovchilar ko‘pincha «havo qancha issiq bo‘lsa, quyosh paneli shuncha '
                         'ko‘p tok beradi» deb o‘ylashadi. Aslida buning aksi! Quyosh paneliga '
                         'issiqlik emas, yorug‘lik kerak. Harorat 25 °C dan har +1 °C ga oshganda '
                         'panelning kuchlanishi (Voc) taxminan 0,26–0,30 % ga, quvvati (Pmax) esa '
                         '0,30– 0,36 % ga pasayadi. O‘zbekistonning yozgi jaziramasida havo +42 °C '
                         'bo‘lganda, tomdagi qora panel 65–70 °C gacha qiziydi va uning quvvati '
                         'pasportdagidan 12–16 % kamayadi. Aksincha, qishki sovuqda (−15 °C) '
                         'kuchlanish keskin ko‘tariladi — agar loyihachi buni hisobga olmasa, '
                         'qishki sovuq tongda invertor yonib ketishi mumkin!\n'
                         '\n'
                         'chiziqlari.\n'
                         '\n'
                         '## 2.1-amaliy masala (Kenjayev kursi asosida). Panel FIK va FF ni '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 550 Wp quyosh panelining pasport ko‘rsatkichlari: Voc = '
                         '49,83 V, Isc = 13,80 A, Vmp = 41,80 V, Imp = 13,16 A. Panel o‘lchamlari '
                         '2,278 m × 1,134 m. To‘ldirish koeffitsiyenti (FF) va FIK (η) ni '
                         'hisoblang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '>\n'
                         '> 1. Nominal quvvatni tekshiramiz: Pmax = 41,80 · 13,16 = 550,1 W.\n'
                         '>\n'
                         '> 2. To‘ldirish koeffitsiyenti: FF = 550,1 / (49,83 · 13,80) = 550,1 / '
                         '687,65 = 0,800 (80,0 %) — juda\n'
                         '>\n'
                         '> sifatli ko‘rsatkich.\n'
                         '>\n'
                         '> 3. Panel yuzasi: S = 2,278 · 1,134 = 2,583 m².\n'
                         '>\n'
                         '> 4. FIK (STC, E = 1000 W/m²): η = 550,1 / (2,583 · 1000) · 100 % = 21,3 '
                         '%.\n'
                         '\n'
                         '## 2.2-amaliy masala. Qishki sovuqda (−15 °C) kuchlanish o‘sishini '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Yuqoridagi panel uchun Voc = 49,83 V (25 °C da) va harorat '
                         'koeffitsiyenti βT = −0,28 %/ °C. Qishda T = −15 °C sovuqda bitta '
                         'panelning salt yurish kuchlanishi qanchaga ko‘tariladi? Yechish:\n'
                         '>\n'
                         '> 1. Harorat farqi: T − 25 = −15 − 25 = −40 °C.\n'
                         '>\n'
                         '> 2. 2.1-formuladan: Voc(−15 °C) = 49,83 · [1 + (−40 · (−0,28)) / 100] = '
                         '49,83 · (1 + 0,112) = 55,41\n'
                         '>\n'
                         '> V. Xulosa: Qishki sovuqda bitta panel kuchlanishi +5,58 V ga (11,2 % '
                         'ga) oshdi! 18 ta panel ketma- ket ulangan stringda bu +100 V ortiqcha '
                         'kuchlanish deganidir.\n'
                         '\n'
                         '## 2-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Quyosh paneli ichki fotoeffekt hisobiga doimiy tok (DC) ishlab '
                         'chiqaradi; yorug‘lik kuchi tokni (I), harorat esa kuchlanishni (V) '
                         'boshqaradi. Issiq havoda panel kuchlanishi va quvvati pasayadi, qishki '
                         'sovuqda esa Voc ko‘tariladi. Sifatli zamonaviy panelda FF ≈ 0,78–0,82 va '
                         'η ≈ 21–23 % bo‘ladi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Voc va Vmp kuchlanishlari qaysi ish rejimlarida o‘lchanadi?\n'
                         '\n'
                         '2. Nega yozda +42 °C issiqda panel quvvati bahordagi +20 °C quyoshli '
                         'kundan kamroq bo‘lishi mumkin?\n'
                         '\n'
                         '3. Agar panel yuzasi 2,6 m² va quvvati 585 Wp bo‘lsa, uning FIK nechaga '
                         'teng?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'FF = \\frac{V_{mp} \\cdot I_{mp}}{V_{oc} \\cdot I_{sc}}, \\qquad \\eta = '
                         '\\frac{P_{\\max}}{G_{\\text{STC}} \\cdot A_{\\text{panel}}}\n'
                         '$$\n'
                         '\n'
                         '$$\n'
                         'P(T) = P_{\\text{STC}} \\cdot \\left[1 + \\gamma_P \\cdot '
                         '(T_{\\text{cell}} - 25)\\right]\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '6–8-sahifalar.*'},
  'quiz_data': [{'id': 's2_q1',
                 'question_i18n': {'uz': 'Bitta kremniy (Si) quyosh elementi taxminan qancha '
                                         'kuchlanish hosil qiladi?',
                                   'ru': 'Какое напряжение примерно создаёт один кремниевый (Si) '
                                         'солнечный элемент?',
                                   'en': 'Approximately what voltage does a single silicon (Si) '
                                         'solar cell generate?'},
                 'options_i18n': {'uz': ['0,55–0,68 V', '3,2–3,7 V', '12,0 V', '40–50 V'],
                                  'ru': ['0,55–0,68 В', '3,2–3,7 В', '12,0 В', '40–50 В'],
                                  'en': ['0.55–0.68 V', '3.2–3.7 V', '12.0 V', '40–50 V']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Bitta kremniy elementi 0,55–0,68 V beradi; 60–144 ta '
                                            'element ketma-ket ulanib panel (40–50 V) hosil '
                                            'qiladi.',
                                      'ru': 'Один кремниевый элемент даёт 0,55–0,68 В; 60–144 '
                                            'элемента соединяются последовательно в панель.',
                                      'en': 'A single silicon cell generates ~0.55–0.68 V; 60–144 '
                                            'cells in series form a 40–50 V module.'}},
                {'id': 's2_q2',
                 'question_i18n': {'uz': 'Yozda panel harorati 25 °C dan 65 °C ga ko‘tarilganda '
                                         'uning quvvati va kuchlanishi qanday o‘zgaradi?',
                                   'ru': 'Как изменяются мощность и напряжение панели при нагреве '
                                         'с 25 °C до 65 °C летом?',
                                   'en': 'How do panel voltage and power change when cell '
                                         'temperature rises from 25 °C to 65 °C?'},
                 'options_i18n': {'uz': ['Ikkalasi ham ortadi',
                                         'Kuchlanish ortadi, quvvat kamayadi',
                                         'Kuchlanish ham, quvvat ham pasayadi',
                                         'O‘zgarmaydi'],
                                  'ru': ['Оба возрастают',
                                         'Напряжение растёт, мощность падает',
                                         'Снижаются и напряжение, и мощность',
                                         'Не изменяются'],
                                  'en': ['Both increase',
                                         'Voltage rises, power drops',
                                         'Both voltage and power decrease',
                                         'Remain unchanged']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Harorat koeffitsiyenti manfiy bo‘lgani uchun issiqda '
                                            'Voc ham, Pmax ham 12–16% gacha pasayadi.',
                                      'ru': 'Из-за отрицательного температурного коэффициента при '
                                            'нагреве снижаются и Voc, и Pmax (на 12–16%).',
                                      'en': 'Because temperature coefficients are negative, both '
                                            'Voc and Pmax drop (by ~12–16% in summer).'}},
                {'id': 's2_q3',
                 'question_i18n': {'uz': '550 Wp panelda Voc = 49,83 V (25 °C) va β_T = −0,28 '
                                         '%/°C. Qishda −15 °C da Voc nechaga yetadi?',
                                   'ru': 'Для панели 550 Втp (Voc = 49,83 В при 25 °C, β_T = −0,28 '
                                         '%/°C) чему равно Voc при −15 °C?',
                                   'en': 'For a 550 Wp panel (Voc = 49.83 V at 25 °C, β_T = −0.28 '
                                         '%/°C), what is Voc at −15 °C?'},
                 'options_i18n': {'uz': ['44,25 V', '49,83 V', '55,41 V', '61,20 V'],
                                  'ru': ['44,25 В', '49,83 В', '55,41 В', '61,20 В'],
                                  'en': ['44.25 V', '49.83 V', '55.41 V', '61.20 V']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'ΔT = −40 °C; Voc(−15) = 49,83 · [1 + (−40 · '
                                            '−0,28)/100] = 49,83 · 1,112 = 55,41 V.',
                                      'ru': 'ΔT = −40 °C; Voc(−15) = 49,83 · 1,112 = 55,41 В.',
                                      'en': 'ΔT = −40 °C; Voc(−15) = 49.83 × (1 + 0.112) = 55.41 '
                                            'V.'}},
                {'id': 's2_q4',
                 'question_i18n': {'uz': 'To‘ldirish koeffitsiyenti (FF) qaysi formula bilan '
                                         'hisoblanadi?',
                                   'ru': 'По какой формуле рассчитывается коэффициент заполнения '
                                         '(FF)?',
                                   'en': 'Which formula calculates the Fill Factor (FF) of a PV '
                                         'module?'},
                 'options_i18n': {'uz': ['FF = (Voc · Isc) / (Vmp · Imp)',
                                         'FF = (Vmp · Imp) / (Voc · Isc)',
                                         'FF = Pmax / (S · E)',
                                         'FF = Vmp / Voc'],
                                  'ru': ['FF = (Voc · Isc) / (Vmp · Imp)',
                                         'FF = (Vmp · Imp) / (Voc · Isc)',
                                         'FF = Pmax / (S · E)',
                                         'FF = Vmp / Voc'],
                                  'en': ['FF = (Voc · Isc) / (Vmp · Imp)',
                                         'FF = (Vmp · Imp) / (Voc · Isc)',
                                         'FF = Pmax / (S · E)',
                                         'FF = Vmp / Voc']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'FF = (Vmp · Imp) / (Voc · Isc); sifatli kremniy '
                                            'panellarda 0,76–0,83 atrofida bo‘ladi.',
                                      'ru': 'FF = (Vmp · Imp) / (Voc · Isc); у качественных '
                                            'панелей составляет 0,76–0,83.',
                                      'en': 'FF = (Vmp × Imp) / (Voc × Isc), typically 0.76–0.83 '
                                            'for high-quality silicon modules.'}},
                {'id': 's2_q5',
                 'question_i18n': {'uz': 'Invertor ichidagi MPPT kontrollerining asosiy vazifasi '
                                         'nima?',
                                   'ru': 'Какова основная задача MPPT-контроллера внутри '
                                         'инвертора?',
                                   'en': 'What is the primary role of the MPPT controller inside a '
                                         'solar inverter?'},
                 'options_i18n': {'uz': ['Panelni qizishdan sovutish',
                                         'Panelni doim maksimal quvvat nuqtasida (Vmp, Imp) ushlab '
                                         'turish',
                                         'Chastotani 60 Hz ga oshirish',
                                         'Faqat akkumulyatorni o‘chirish'],
                                  'ru': ['Охлаждать панели',
                                         'Удерживать панель в точке максимальной мощности (Vmp, '
                                         'Imp)',
                                         'Повышать частоту до 60 Гц',
                                         'Только отключать аккумулятор'],
                                  'en': ['Cool the solar panels',
                                         'Continuously track and hold the maximum power point '
                                         '(Vmp, Imp)',
                                         'Raise frequency to 60 Hz',
                                         'Only disconnect batteries']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'MPPT (Maximum Power Point Tracking) har soniyada Pmax '
                                            '= Vmp · Imp oltin nuqtasini ushlab turadi.',
                                      'ru': 'MPPT каждую секунду отслеживает точку максимальной '
                                            'мощности Pmax = Vmp · Imp.',
                                      'en': 'MPPT continuously tracks the optimal operating point '
                                            'where Pmax = Vmp × Imp.'}}]},
 {'order_index': 3,
  'title_i18n': {'uz': '3-dars. Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish',
                 'ru': 'Урок 3. Типы солнечных панелей и чтение технического паспорта (datasheet)',
                 'en': 'Lesson 3. Solar Panel Technologies and Reading Module Datasheets'},
  'content_i18n': {'uz': 'Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish Dars '
                         'maqsadi: Zamonaviy quyosh panellari texnologiyalarini (PERC, N-type '
                         'TOPCon, HJT, Bifacial, Half-Cut) farqlash, STC va NOCT sharoitlari '
                         'farqini bilish hamda har qanday panel pasportini mustaqil o‘qiy olish.\n'
                         '\n'
                         '## 3.1. Zamonaviy quyosh panellari texnologiyalari\n'
                         '\n'
                         'Bozorda 10 yil oldin ko‘k rangli polikristall panellar hukmron bo‘lgan '
                         'bo‘lsa, bugungi kunda O‘zbekiston bozorida deyarli to‘liq yuqori '
                         'samarali monokristall panellar (550–710 Wp) ishlatilmoqda. Ularni '
                         'tanlashda 4 ta asosiy atamani bilish kifoya: PERC (P-type): Yaqin '
                         'yillargacha eng keng tarqalgan monokristall texnologiya (FIK 20,5–21,5 '
                         '%). Narxi arzonroq, lekin dastlabki yilda degradatsiyasi (LID) biroz '
                         'yuqoriroq (2 %). N-type TOPCon (bugungi asosiy standart): Fosforli n-tur '
                         'kremniy asosida yaratilgan zamonaviy panellar (FIK 22,0–23,2 %). Harorat '
                         'koeffitsiyenti yaxshiroq (−0,29 %/°C), birinchi yilgi yo‘qotishi atigi 1 '
                         '%, 30 yillik kafolatga ega va O‘zbekistonning issiq iqlimida yiliga 3–5 '
                         '% ko‘proq energiya beradi. HJT (Getero-o‘tish): Eng past harorat '
                         'yo‘qotishi (−0,24 %/°C) va eng yuqori FIK (23–24 %), lekin narxi '
                         'qimmatroq. Half-Cut (yarim kesilgan) va Bifacial (ikki tomonlama): '
                         'Half-Cut texnologiyasida har bir yacheyka ikkiga bo‘linadi — bu ichki '
                         'qarshilik va qizishni 4 barobar kamaytiradi, soya tushganda esa '
                         'panelning faqat yarmi o‘chadi. Bifacial (ikki oynali) panellar esa orqa '
                         'tomoni bilan ham yerdan qaytgan nur (albedo) hisobiga +5 dan +15 % gacha '
                         'qo‘shimcha elektr ishlab chiqaradi! Texnologiya FIK (η) Harorat (γP) '
                         'Degradatsiya O‘zbekiston sharoitida tavsiya Polikristall (eski) 16–18 % '
                         '−0,40 %/°C 0,7 %/yil Yangi loyihalarda qo‘llanilmaydi Mono PERC (P-type) '
                         '20,5–21,5 % −0,35 %/°C 0,55 %/yil Byudjet loyihalar uchun maqbul N-type '
                         'TOPCon 22,0–23,2 % −0,29 %/°C 0,40 %/yil Eng optimal tanlov (narx / '
                         'sifat) Bifacial TOPCon 22,5–23,5 % −0,29 %/°C 0,40 %/yil Ochiq yer, '
                         'tekis oq tom va naveslar uchun eng yaxshi\n'
                         '\n'
                         '![3.1-rasm. Zamonaviy quyosh panellari texnologiyalari taqqoslovi (PERC, '
                         'TOPCon, HJT, Bifacial)](/lessons/solar/dars03_rasm01.png)\n'
                         '\n'
                         '## 3.2. STC va NOCT (NMOT) — pasportdagi ikki ustun nimani\n'
                         '\n'
                         'anglatadi? Har bir quyosh panelining texnik pasportida (datasheet) '
                         'elektr parametrlari ikkita ustunda beriladi: STC va NOCT (yoki NMOT). '
                         'STC (Standard Test Conditions): Laboratoriya sharoiti — nurlanish 1000 '
                         'W/m², element harorati 25 °C, AM 1,5. Panelning «550 Wp» yoki «600 Wp» '
                         'nomi aynan STC bo‘yicha beriladi. NOCT / NMOT (Nominal Operating Cell '
                         'Temperature): Real tabiat sharoitiga yaqin ko‘rsatkich — nurlanish 800 '
                         'W/m², havo harorati 20 °C, shamol 1 m/s. Bu sharoitda 600 Wp panel real '
                         'ravishda taxminan 450–455 W beradi. Shuning uchun hech qachon STC '
                         'quvvatini real doimiy quvvat deb adashtirmang!\n'
                         '\n'
                         '## 3.3. Panel pasportidagi muhim mexanik va himoya\n'
                         '\n'
                         'parametrlari Elektr parametrlaridan tashqari, pasportning pastki '
                         'qismidagi 4 ta parametrni tekshirish xavfsizlik uchun juda muhim (O‘z '
                         'DSt/IEC 61215 va 61730):\n'
                         '\n'
                         '1. Maksimal tizim kuchlanishi (Vsys): Zamonaviy panellarda 1500 V DC '
                         '(eski modellarda 1000 V).\n'
                         '\n'
                         'String kuchlanishi qishda ham bundan oshmasligi shart.\n'
                         '\n'
                         '2. Maksimal ketma-ket saqlagich nominali (Imax_fuse): Odatda 25 A yoki '
                         '30 A — parallel\n'
                         '\n'
                         'stringlar soni 3 tadan oshganda har bir stringga shu qiymatdan '
                         'oshmaydigan gPV saqlagich qo‘yiladi.\n'
                         '\n'
                         '3. Baypas diodlar soni: Standart panellarda 3 ta (ulash qutisida — '
                         'junction box). Soya tushgan qismni\n'
                         '\n'
                         'chetlab o‘tib, panel qizib kuyishini (hot-spot) oldini oladi.\n'
                         '\n'
                         '4. Mexanik yuklama va himoya darajasi: Old yuza (qor) 5400 Pa, orqa yuza '
                         '(shamol) 2400 Pa; ulash\n'
                         '\n'
                         'qutisi IP68 (chang va suvdan to‘liq himoya). Bifacial panelni qachon '
                         'olish foydasiz? Agar panel qora shifer yoki profnastil tomga bor-yo‘g‘i '
                         '5–10 sm balandlikda yopishtirib o‘rnatilsa, uning orqa tomoniga '
                         'yorug‘lik tushmaydi va bifacial qo‘shimcha effekti 0–1 % ga tushib '
                         'qoladi. Ikki tomonlama panel faqat yerdan kamida 0,8–1,2 m balandda '
                         '(ochiq maydon, naves, oq membrana tom) o‘rnatilganda o‘zini to‘liq '
                         'oqlaydi.\n'
                         '\n'
                         '## 3.1-amaliy masala. 25 yillik degradatsiya hisobi (PERC vs N-type '
                         'TOPCon)\n'
                         '\n'
                         '> **Sharti:** Ikkita 600 Wp panelni solishtiramiz: A — P-type PERC '
                         '(1-yil −2 %, keyingi yillar −0,55 %/yil); B — N-type TOPCon (1-yil −1 %, '
                         'keyingi yillar −0,40 %/yil). 25-yil oxirida har bir panelning qoldiq '
                         'quvvati necha foiz va necha vatt bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. PERC (A): Jami pasayish = 2 % + 24 · 0,55 % = 2 + 13,2 = 15,2 % → '
                         'Qoldiq: 84,8 % (600 ·\n'
                         '>\n'
                         '> 0,848 = 508,8 W).\n'
                         '>\n'
                         '> 2. TOPCon (B): Jami pasayish = 1 % + 24 · 0,40 % = 1 + 9,6 = 10,6 % → '
                         'Qoldiq: 89,4 % (600 ·\n'
                         '>\n'
                         '> 0,894 = 536,4 W). Xulosa: 25-yilga kelib N-type TOPCon paneli PERC dan '
                         'qariyb 28 W (5,4 %) ko‘proq quvvat saqlab qoladi.\n'
                         '\n'
                         '## 3.2-amaliy masala. Tom maydoniga nechta panel sig‘ishini hisoblash\n'
                         '\n'
                         '> **Sharti:** Tekis qiya tomning foydali o‘lchami 12 m × 6 m (72 m²). '
                         'Tanlangan 585 Wp panel o‘lchami 2,278 m × 1,134 m. Panellar orasida 2 sm '
                         'montaj oralig‘i va chetlardan 0,5 m xavfsizlik zonasi qoldiriladi. Tomga '
                         'nechta panel sig‘adi va jami quvvat qancha bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. Foydali uzunlik: 12 − 2·0,5 = 11,0 m; foydali eni: 6 − 2·0,5 = 5,0 '
                         'm.\n'
                         '>\n'
                         '> 2. Panellarni vertikal (portret) joylashtirsak: eni bo‘ylab 5,0 / '
                         '(2,278 + 0,02) = 2 qator; uzunlik\n'
                         '>\n'
                         '> bo‘ylab 11,0 / (1,134 + 0,02) = 9 ta panel.\n'
                         '>\n'
                         '> 3. Jami panellar soni: 2 · 9 = 18 ta panel.\n'
                         '>\n'
                         '> 4. Jami o‘rnatilgan quvvat: 18 · 585 W = 10 530 W = 10,53 kWp.\n'
                         '\n'
                         '## 3-dars bo‘yicha esda tuting\n'
                         '\n'
                         'O‘zbekistonning issiq iqlimi uchun bugungi kunda eng maqbul texnologiya '
                         '— N-type TOPCon Half-Cut panellaridir. STC (1000 W/m², 25 °C) — '
                         'solishtirish uchun laboratoriya quvvati; NOCT (800 W/m², 20 °C) — real '
                         'ishlashga yaqin quvvat. Har doim pasportdan Vsys (1500 V), Imax_fuse, '
                         'baypas diodlar (3 ta) va IP68 himoya darajasini tekshiring. O‘zini '
                         'tekshirish savollari:\n'
                         '\n'
                         '1. Half-Cut (yarim kesilgan) panelning oddiy panelga nisbatan asosiy '
                         'afzalligi nimada?\n'
                         '\n'
                         '2. Nega 600 Wp panel NOCT ustunida 450 W atrofida ko‘rsatiladi?\n'
                         '\n'
                         '3. Baypas diodlar buzilsa, panelda qanday xavfli hodisa yuz berishi '
                         'mumkin?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'T_{\\text{cell}} = T_{\\text{amb}} + \\frac{NOCT - 20}{800} \\cdot G, '
                         '\\qquad P_n = P_0 \\cdot (1 - d_1) \\cdot (1 - d_{\\text{yil}})^{n-1}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '9–11-sahifalar.*',
                   'ru': 'Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish Dars '
                         'maqsadi: Zamonaviy quyosh panellari texnologiyalarini (PERC, N-type '
                         'TOPCon, HJT, Bifacial, Half-Cut) farqlash, STC va NOCT sharoitlari '
                         'farqini bilish hamda har qanday panel pasportini mustaqil o‘qiy olish.\n'
                         '\n'
                         '## 3.1. Zamonaviy quyosh panellari texnologiyalari\n'
                         '\n'
                         'Bozorda 10 yil oldin ko‘k rangli polikristall panellar hukmron bo‘lgan '
                         'bo‘lsa, bugungi kunda O‘zbekiston bozorida deyarli to‘liq yuqori '
                         'samarali monokristall panellar (550–710 Wp) ishlatilmoqda. Ularni '
                         'tanlashda 4 ta asosiy atamani bilish kifoya: PERC (P-type): Yaqin '
                         'yillargacha eng keng tarqalgan monokristall texnologiya (FIK 20,5–21,5 '
                         '%). Narxi arzonroq, lekin dastlabki yilda degradatsiyasi (LID) biroz '
                         'yuqoriroq (2 %). N-type TOPCon (bugungi asosiy standart): Fosforli n-tur '
                         'kremniy asosida yaratilgan zamonaviy panellar (FIK 22,0–23,2 %). Harorat '
                         'koeffitsiyenti yaxshiroq (−0,29 %/°C), birinchi yilgi yo‘qotishi atigi 1 '
                         '%, 30 yillik kafolatga ega va O‘zbekistonning issiq iqlimida yiliga 3–5 '
                         '% ko‘proq energiya beradi. HJT (Getero-o‘tish): Eng past harorat '
                         'yo‘qotishi (−0,24 %/°C) va eng yuqori FIK (23–24 %), lekin narxi '
                         'qimmatroq. Half-Cut (yarim kesilgan) va Bifacial (ikki tomonlama): '
                         'Half-Cut texnologiyasida har bir yacheyka ikkiga bo‘linadi — bu ichki '
                         'qarshilik va qizishni 4 barobar kamaytiradi, soya tushganda esa '
                         'panelning faqat yarmi o‘chadi. Bifacial (ikki oynali) panellar esa orqa '
                         'tomoni bilan ham yerdan qaytgan nur (albedo) hisobiga +5 dan +15 % gacha '
                         'qo‘shimcha elektr ishlab chiqaradi! Texnologiya FIK (η) Harorat (γP) '
                         'Degradatsiya O‘zbekiston sharoitida tavsiya Polikristall (eski) 16–18 % '
                         '−0,40 %/°C 0,7 %/yil Yangi loyihalarda qo‘llanilmaydi Mono PERC (P-type) '
                         '20,5–21,5 % −0,35 %/°C 0,55 %/yil Byudjet loyihalar uchun maqbul N-type '
                         'TOPCon 22,0–23,2 % −0,29 %/°C 0,40 %/yil Eng optimal tanlov (narx / '
                         'sifat) Bifacial TOPCon 22,5–23,5 % −0,29 %/°C 0,40 %/yil Ochiq yer, '
                         'tekis oq tom va naveslar uchun eng yaxshi\n'
                         '\n'
                         '![3.1-rasm. Zamonaviy quyosh panellari texnologiyalari taqqoslovi (PERC, '
                         'TOPCon, HJT, Bifacial)](/lessons/solar/dars03_rasm01.png)\n'
                         '\n'
                         '## 3.2. STC va NOCT (NMOT) — pasportdagi ikki ustun nimani\n'
                         '\n'
                         'anglatadi? Har bir quyosh panelining texnik pasportida (datasheet) '
                         'elektr parametrlari ikkita ustunda beriladi: STC va NOCT (yoki NMOT). '
                         'STC (Standard Test Conditions): Laboratoriya sharoiti — nurlanish 1000 '
                         'W/m², element harorati 25 °C, AM 1,5. Panelning «550 Wp» yoki «600 Wp» '
                         'nomi aynan STC bo‘yicha beriladi. NOCT / NMOT (Nominal Operating Cell '
                         'Temperature): Real tabiat sharoitiga yaqin ko‘rsatkich — nurlanish 800 '
                         'W/m², havo harorati 20 °C, shamol 1 m/s. Bu sharoitda 600 Wp panel real '
                         'ravishda taxminan 450–455 W beradi. Shuning uchun hech qachon STC '
                         'quvvatini real doimiy quvvat deb adashtirmang!\n'
                         '\n'
                         '## 3.3. Panel pasportidagi muhim mexanik va himoya\n'
                         '\n'
                         'parametrlari Elektr parametrlaridan tashqari, pasportning pastki '
                         'qismidagi 4 ta parametrni tekshirish xavfsizlik uchun juda muhim (O‘z '
                         'DSt/IEC 61215 va 61730):\n'
                         '\n'
                         '1. Maksimal tizim kuchlanishi (Vsys): Zamonaviy panellarda 1500 V DC '
                         '(eski modellarda 1000 V).\n'
                         '\n'
                         'String kuchlanishi qishda ham bundan oshmasligi shart.\n'
                         '\n'
                         '2. Maksimal ketma-ket saqlagich nominali (Imax_fuse): Odatda 25 A yoki '
                         '30 A — parallel\n'
                         '\n'
                         'stringlar soni 3 tadan oshganda har bir stringga shu qiymatdan '
                         'oshmaydigan gPV saqlagich qo‘yiladi.\n'
                         '\n'
                         '3. Baypas diodlar soni: Standart panellarda 3 ta (ulash qutisida — '
                         'junction box). Soya tushgan qismni\n'
                         '\n'
                         'chetlab o‘tib, panel qizib kuyishini (hot-spot) oldini oladi.\n'
                         '\n'
                         '4. Mexanik yuklama va himoya darajasi: Old yuza (qor) 5400 Pa, orqa yuza '
                         '(shamol) 2400 Pa; ulash\n'
                         '\n'
                         'qutisi IP68 (chang va suvdan to‘liq himoya). Bifacial panelni qachon '
                         'olish foydasiz? Agar panel qora shifer yoki profnastil tomga bor-yo‘g‘i '
                         '5–10 sm balandlikda yopishtirib o‘rnatilsa, uning orqa tomoniga '
                         'yorug‘lik tushmaydi va bifacial qo‘shimcha effekti 0–1 % ga tushib '
                         'qoladi. Ikki tomonlama panel faqat yerdan kamida 0,8–1,2 m balandda '
                         '(ochiq maydon, naves, oq membrana tom) o‘rnatilganda o‘zini to‘liq '
                         'oqlaydi.\n'
                         '\n'
                         '## 3.1-amaliy masala. 25 yillik degradatsiya hisobi (PERC vs N-type '
                         'TOPCon)\n'
                         '\n'
                         '> **Sharti:** Ikkita 600 Wp panelni solishtiramiz: A — P-type PERC '
                         '(1-yil −2 %, keyingi yillar −0,55 %/yil); B — N-type TOPCon (1-yil −1 %, '
                         'keyingi yillar −0,40 %/yil). 25-yil oxirida har bir panelning qoldiq '
                         'quvvati necha foiz va necha vatt bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. PERC (A): Jami pasayish = 2 % + 24 · 0,55 % = 2 + 13,2 = 15,2 % → '
                         'Qoldiq: 84,8 % (600 ·\n'
                         '>\n'
                         '> 0,848 = 508,8 W).\n'
                         '>\n'
                         '> 2. TOPCon (B): Jami pasayish = 1 % + 24 · 0,40 % = 1 + 9,6 = 10,6 % → '
                         'Qoldiq: 89,4 % (600 ·\n'
                         '>\n'
                         '> 0,894 = 536,4 W). Xulosa: 25-yilga kelib N-type TOPCon paneli PERC dan '
                         'qariyb 28 W (5,4 %) ko‘proq quvvat saqlab qoladi.\n'
                         '\n'
                         '## 3.2-amaliy masala. Tom maydoniga nechta panel sig‘ishini hisoblash\n'
                         '\n'
                         '> **Sharti:** Tekis qiya tomning foydali o‘lchami 12 m × 6 m (72 m²). '
                         'Tanlangan 585 Wp panel o‘lchami 2,278 m × 1,134 m. Panellar orasida 2 sm '
                         'montaj oralig‘i va chetlardan 0,5 m xavfsizlik zonasi qoldiriladi. Tomga '
                         'nechta panel sig‘adi va jami quvvat qancha bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. Foydali uzunlik: 12 − 2·0,5 = 11,0 m; foydali eni: 6 − 2·0,5 = 5,0 '
                         'm.\n'
                         '>\n'
                         '> 2. Panellarni vertikal (portret) joylashtirsak: eni bo‘ylab 5,0 / '
                         '(2,278 + 0,02) = 2 qator; uzunlik\n'
                         '>\n'
                         '> bo‘ylab 11,0 / (1,134 + 0,02) = 9 ta panel.\n'
                         '>\n'
                         '> 3. Jami panellar soni: 2 · 9 = 18 ta panel.\n'
                         '>\n'
                         '> 4. Jami o‘rnatilgan quvvat: 18 · 585 W = 10 530 W = 10,53 kWp.\n'
                         '\n'
                         '## 3-dars bo‘yicha esda tuting\n'
                         '\n'
                         'O‘zbekistonning issiq iqlimi uchun bugungi kunda eng maqbul texnologiya '
                         '— N-type TOPCon Half-Cut panellaridir. STC (1000 W/m², 25 °C) — '
                         'solishtirish uchun laboratoriya quvvati; NOCT (800 W/m², 20 °C) — real '
                         'ishlashga yaqin quvvat. Har doim pasportdan Vsys (1500 V), Imax_fuse, '
                         'baypas diodlar (3 ta) va IP68 himoya darajasini tekshiring. O‘zini '
                         'tekshirish savollari:\n'
                         '\n'
                         '1. Half-Cut (yarim kesilgan) panelning oddiy panelga nisbatan asosiy '
                         'afzalligi nimada?\n'
                         '\n'
                         '2. Nega 600 Wp panel NOCT ustunida 450 W atrofida ko‘rsatiladi?\n'
                         '\n'
                         '3. Baypas diodlar buzilsa, panelda qanday xavfli hodisa yuz berishi '
                         'mumkin?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'T_{\\text{cell}} = T_{\\text{amb}} + \\frac{NOCT - 20}{800} \\cdot G, '
                         '\\qquad P_n = P_0 \\cdot (1 - d_1) \\cdot (1 - d_{\\text{yil}})^{n-1}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '9–11-sahifalar.*',
                   'en': 'Quyosh panellari turlari va texnik pasportini (datasheet) o‘qish Dars '
                         'maqsadi: Zamonaviy quyosh panellari texnologiyalarini (PERC, N-type '
                         'TOPCon, HJT, Bifacial, Half-Cut) farqlash, STC va NOCT sharoitlari '
                         'farqini bilish hamda har qanday panel pasportini mustaqil o‘qiy olish.\n'
                         '\n'
                         '## 3.1. Zamonaviy quyosh panellari texnologiyalari\n'
                         '\n'
                         'Bozorda 10 yil oldin ko‘k rangli polikristall panellar hukmron bo‘lgan '
                         'bo‘lsa, bugungi kunda O‘zbekiston bozorida deyarli to‘liq yuqori '
                         'samarali monokristall panellar (550–710 Wp) ishlatilmoqda. Ularni '
                         'tanlashda 4 ta asosiy atamani bilish kifoya: PERC (P-type): Yaqin '
                         'yillargacha eng keng tarqalgan monokristall texnologiya (FIK 20,5–21,5 '
                         '%). Narxi arzonroq, lekin dastlabki yilda degradatsiyasi (LID) biroz '
                         'yuqoriroq (2 %). N-type TOPCon (bugungi asosiy standart): Fosforli n-tur '
                         'kremniy asosida yaratilgan zamonaviy panellar (FIK 22,0–23,2 %). Harorat '
                         'koeffitsiyenti yaxshiroq (−0,29 %/°C), birinchi yilgi yo‘qotishi atigi 1 '
                         '%, 30 yillik kafolatga ega va O‘zbekistonning issiq iqlimida yiliga 3–5 '
                         '% ko‘proq energiya beradi. HJT (Getero-o‘tish): Eng past harorat '
                         'yo‘qotishi (−0,24 %/°C) va eng yuqori FIK (23–24 %), lekin narxi '
                         'qimmatroq. Half-Cut (yarim kesilgan) va Bifacial (ikki tomonlama): '
                         'Half-Cut texnologiyasida har bir yacheyka ikkiga bo‘linadi — bu ichki '
                         'qarshilik va qizishni 4 barobar kamaytiradi, soya tushganda esa '
                         'panelning faqat yarmi o‘chadi. Bifacial (ikki oynali) panellar esa orqa '
                         'tomoni bilan ham yerdan qaytgan nur (albedo) hisobiga +5 dan +15 % gacha '
                         'qo‘shimcha elektr ishlab chiqaradi! Texnologiya FIK (η) Harorat (γP) '
                         'Degradatsiya O‘zbekiston sharoitida tavsiya Polikristall (eski) 16–18 % '
                         '−0,40 %/°C 0,7 %/yil Yangi loyihalarda qo‘llanilmaydi Mono PERC (P-type) '
                         '20,5–21,5 % −0,35 %/°C 0,55 %/yil Byudjet loyihalar uchun maqbul N-type '
                         'TOPCon 22,0–23,2 % −0,29 %/°C 0,40 %/yil Eng optimal tanlov (narx / '
                         'sifat) Bifacial TOPCon 22,5–23,5 % −0,29 %/°C 0,40 %/yil Ochiq yer, '
                         'tekis oq tom va naveslar uchun eng yaxshi\n'
                         '\n'
                         '![3.1-rasm. Zamonaviy quyosh panellari texnologiyalari taqqoslovi (PERC, '
                         'TOPCon, HJT, Bifacial)](/lessons/solar/dars03_rasm01.png)\n'
                         '\n'
                         '## 3.2. STC va NOCT (NMOT) — pasportdagi ikki ustun nimani\n'
                         '\n'
                         'anglatadi? Har bir quyosh panelining texnik pasportida (datasheet) '
                         'elektr parametrlari ikkita ustunda beriladi: STC va NOCT (yoki NMOT). '
                         'STC (Standard Test Conditions): Laboratoriya sharoiti — nurlanish 1000 '
                         'W/m², element harorati 25 °C, AM 1,5. Panelning «550 Wp» yoki «600 Wp» '
                         'nomi aynan STC bo‘yicha beriladi. NOCT / NMOT (Nominal Operating Cell '
                         'Temperature): Real tabiat sharoitiga yaqin ko‘rsatkich — nurlanish 800 '
                         'W/m², havo harorati 20 °C, shamol 1 m/s. Bu sharoitda 600 Wp panel real '
                         'ravishda taxminan 450–455 W beradi. Shuning uchun hech qachon STC '
                         'quvvatini real doimiy quvvat deb adashtirmang!\n'
                         '\n'
                         '## 3.3. Panel pasportidagi muhim mexanik va himoya\n'
                         '\n'
                         'parametrlari Elektr parametrlaridan tashqari, pasportning pastki '
                         'qismidagi 4 ta parametrni tekshirish xavfsizlik uchun juda muhim (O‘z '
                         'DSt/IEC 61215 va 61730):\n'
                         '\n'
                         '1. Maksimal tizim kuchlanishi (Vsys): Zamonaviy panellarda 1500 V DC '
                         '(eski modellarda 1000 V).\n'
                         '\n'
                         'String kuchlanishi qishda ham bundan oshmasligi shart.\n'
                         '\n'
                         '2. Maksimal ketma-ket saqlagich nominali (Imax_fuse): Odatda 25 A yoki '
                         '30 A — parallel\n'
                         '\n'
                         'stringlar soni 3 tadan oshganda har bir stringga shu qiymatdan '
                         'oshmaydigan gPV saqlagich qo‘yiladi.\n'
                         '\n'
                         '3. Baypas diodlar soni: Standart panellarda 3 ta (ulash qutisida — '
                         'junction box). Soya tushgan qismni\n'
                         '\n'
                         'chetlab o‘tib, panel qizib kuyishini (hot-spot) oldini oladi.\n'
                         '\n'
                         '4. Mexanik yuklama va himoya darajasi: Old yuza (qor) 5400 Pa, orqa yuza '
                         '(shamol) 2400 Pa; ulash\n'
                         '\n'
                         'qutisi IP68 (chang va suvdan to‘liq himoya). Bifacial panelni qachon '
                         'olish foydasiz? Agar panel qora shifer yoki profnastil tomga bor-yo‘g‘i '
                         '5–10 sm balandlikda yopishtirib o‘rnatilsa, uning orqa tomoniga '
                         'yorug‘lik tushmaydi va bifacial qo‘shimcha effekti 0–1 % ga tushib '
                         'qoladi. Ikki tomonlama panel faqat yerdan kamida 0,8–1,2 m balandda '
                         '(ochiq maydon, naves, oq membrana tom) o‘rnatilganda o‘zini to‘liq '
                         'oqlaydi.\n'
                         '\n'
                         '## 3.1-amaliy masala. 25 yillik degradatsiya hisobi (PERC vs N-type '
                         'TOPCon)\n'
                         '\n'
                         '> **Sharti:** Ikkita 600 Wp panelni solishtiramiz: A — P-type PERC '
                         '(1-yil −2 %, keyingi yillar −0,55 %/yil); B — N-type TOPCon (1-yil −1 %, '
                         'keyingi yillar −0,40 %/yil). 25-yil oxirida har bir panelning qoldiq '
                         'quvvati necha foiz va necha vatt bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. PERC (A): Jami pasayish = 2 % + 24 · 0,55 % = 2 + 13,2 = 15,2 % → '
                         'Qoldiq: 84,8 % (600 ·\n'
                         '>\n'
                         '> 0,848 = 508,8 W).\n'
                         '>\n'
                         '> 2. TOPCon (B): Jami pasayish = 1 % + 24 · 0,40 % = 1 + 9,6 = 10,6 % → '
                         'Qoldiq: 89,4 % (600 ·\n'
                         '>\n'
                         '> 0,894 = 536,4 W). Xulosa: 25-yilga kelib N-type TOPCon paneli PERC dan '
                         'qariyb 28 W (5,4 %) ko‘proq quvvat saqlab qoladi.\n'
                         '\n'
                         '## 3.2-amaliy masala. Tom maydoniga nechta panel sig‘ishini hisoblash\n'
                         '\n'
                         '> **Sharti:** Tekis qiya tomning foydali o‘lchami 12 m × 6 m (72 m²). '
                         'Tanlangan 585 Wp panel o‘lchami 2,278 m × 1,134 m. Panellar orasida 2 sm '
                         'montaj oralig‘i va chetlardan 0,5 m xavfsizlik zonasi qoldiriladi. Tomga '
                         'nechta panel sig‘adi va jami quvvat qancha bo‘ladi? Yechish:\n'
                         '>\n'
                         '> 1. Foydali uzunlik: 12 − 2·0,5 = 11,0 m; foydali eni: 6 − 2·0,5 = 5,0 '
                         'm.\n'
                         '>\n'
                         '> 2. Panellarni vertikal (portret) joylashtirsak: eni bo‘ylab 5,0 / '
                         '(2,278 + 0,02) = 2 qator; uzunlik\n'
                         '>\n'
                         '> bo‘ylab 11,0 / (1,134 + 0,02) = 9 ta panel.\n'
                         '>\n'
                         '> 3. Jami panellar soni: 2 · 9 = 18 ta panel.\n'
                         '>\n'
                         '> 4. Jami o‘rnatilgan quvvat: 18 · 585 W = 10 530 W = 10,53 kWp.\n'
                         '\n'
                         '## 3-dars bo‘yicha esda tuting\n'
                         '\n'
                         'O‘zbekistonning issiq iqlimi uchun bugungi kunda eng maqbul texnologiya '
                         '— N-type TOPCon Half-Cut panellaridir. STC (1000 W/m², 25 °C) — '
                         'solishtirish uchun laboratoriya quvvati; NOCT (800 W/m², 20 °C) — real '
                         'ishlashga yaqin quvvat. Har doim pasportdan Vsys (1500 V), Imax_fuse, '
                         'baypas diodlar (3 ta) va IP68 himoya darajasini tekshiring. O‘zini '
                         'tekshirish savollari:\n'
                         '\n'
                         '1. Half-Cut (yarim kesilgan) panelning oddiy panelga nisbatan asosiy '
                         'afzalligi nimada?\n'
                         '\n'
                         '2. Nega 600 Wp panel NOCT ustunida 450 W atrofida ko‘rsatiladi?\n'
                         '\n'
                         '3. Baypas diodlar buzilsa, panelda qanday xavfli hodisa yuz berishi '
                         'mumkin?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'T_{\\text{cell}} = T_{\\text{amb}} + \\frac{NOCT - 20}{800} \\cdot G, '
                         '\\qquad P_n = P_0 \\cdot (1 - d_1) \\cdot (1 - d_{\\text{yil}})^{n-1}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '9–11-sahifalar.*'},
  'quiz_data': [{'id': 's3_q1',
                 'question_i18n': {'uz': 'O‘zbekistonning issiq iqlimida narx/sifat nisbati '
                                         'bo‘yicha eng maqbul zamonaviy panel texnologiyasi qaysi?',
                                   'ru': 'Какая современная технология панелей наиболее оптимальна '
                                         'по цене/качеству для жаркого климата Узбекистана?',
                                   'en': 'Which modern PV technology offers the best '
                                         "price-to-performance ratio for Uzbekistan's hot "
                                         'climate?'},
                 'options_i18n': {'uz': ['Polikristall',
                                         'N-type TOPCon Half-Cut',
                                         'Amorf kremniy',
                                         'Eski 1000 V P-type'],
                                  'ru': ['Поликристалл',
                                         'N-type TOPCon Half-Cut',
                                         'Аморфный кремний',
                                         'Старый 1000 В P-type'],
                                  'en': ['Polycrystalline',
                                         'N-type TOPCon Half-Cut',
                                         'Amorphous silicon',
                                         'Legacy 1000 V P-type']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'N-type TOPCon FIK 22–23,2%, harorat koeffitsiyenti '
                                            '−0,29%/°C va 0,40%/yil past degradatsiyaga ega.',
                                      'ru': 'N-type TOPCon имеет КПД 22–23,2%, низкий '
                                            'температурный коэффициент (−0,29%/°C) и деградацию '
                                            '0,40%/год.',
                                      'en': 'N-type TOPCon delivers 22–23.2% efficiency, −0.29%/°C '
                                            'temp coefficient, and 0.40%/yr degradation.'}},
                {'id': 's3_q2',
                 'question_i18n': {'uz': 'Half-Cut (yarim kesilgan) texnologiyasi yacheykadagi '
                                         'ichki qarshilik va qizish yo‘qotishini necha barobar '
                                         'kamaytiradi?',
                                   'ru': 'Во сколько раз технология Half-Cut снижает внутренние '
                                         'резистивные потери и нагрев?',
                                   'en': 'By what factor does Half-Cut cell technology reduce '
                                         'internal resistive losses and heating?'},
                 'options_i18n': {'uz': ['2 barobar', '4 barobar', '8 barobar', 'O‘zgartirmaydi'],
                                  'ru': ['В 2 раза', 'В 4 раза', 'В 8 раз', 'Не изменяет'],
                                  'en': ['2 times', '4 times', '8 times', 'No change']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Tok ikki barobar kamaygani uchun P = I²R yo‘qotishi 4 '
                                            'barobar qisqaradi.',
                                      'ru': 'Поскольку ток уменьшается вдвое, потери P = I²R '
                                            'снижаются в 4 раза.',
                                      'en': 'Halving cell current reduces I²R resistive power loss '
                                            'by a factor of 4.'}},
                {'id': 's3_q3',
                 'question_i18n': {'uz': 'NOCT / NMOT ustunida sinov qaysi sharoitlarda '
                                         'o‘tkaziladi?',
                                   'ru': 'При каких условиях проводятся испытания для столбца NOCT '
                                         '/ NMOT?',
                                   'en': 'Under what conditions are NOCT / NMOT datasheet ratings '
                                         'measured?'},
                 'options_i18n': {'uz': ['1000 W/m², 25 °C',
                                         '800 W/m², havo 20 °C, shamol 1 m/s',
                                         '500 W/m², 40 °C',
                                         '1361 W/m², 0 °C'],
                                  'ru': ['1000 Вт/м², 25 °C',
                                         '800 Вт/м², воздух 20 °C, ветер 1 м/с',
                                         '500 Вт/м², 40 °C',
                                         '1361 Вт/м², 0 °C'],
                                  'en': ['1000 W/m², 25 °C',
                                         '800 W/m², 20 °C ambient, 1 m/s wind',
                                         '500 W/m², 40 °C',
                                         '1361 W/m², 0 °C']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'NOCT real ishlashga yaqin sharoit: 800 W/m², havo 20 '
                                            '°C, shamol 1 m/s.',
                                      'ru': 'NOCT имитирует реальные условия: 800 Вт/м², воздух 20 '
                                            '°C, ветер 1 м/с.',
                                      'en': 'NOCT approximates real field operation at 800 W/m², '
                                            '20 °C ambient air, and 1 m/s wind.'}},
                {'id': 's3_q4',
                 'question_i18n': {'uz': 'Standart quyosh panelining ulash qutisida (junction box) '
                                         'nechta baypas diod bo‘ladi va ularning vazifasi nima?',
                                   'ru': 'Сколько байпасных диодов в стандартной клеммной коробке '
                                         'панели и какова их функция?',
                                   'en': 'How many bypass diodes are in a standard PV junction '
                                         'box, and what is their purpose?'},
                 'options_i18n': {'uz': ['1 ta — kuchlanishni oshirish',
                                         '3 ta — soya tushgan qismni chetlab o‘tib hot-spot oldini '
                                         'olish',
                                         '6 ta — AC tokka aylantirish',
                                         'Baypas diod bo‘lmaydi'],
                                  'ru': ['1 — повышение напряжения',
                                         '3 — обход затенённого участка и защита от hot-spot',
                                         '6 — преобразование в AC',
                                         'Диодов нет'],
                                  'en': ['1 — boost voltage',
                                         '3 — bypass shaded sub-strings and prevent hot-spots',
                                         '6 — convert to AC',
                                         'None']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '3 ta baypas diod soya tushgan qatorni chetlab o‘tib '
                                            'panelning qizib kuyishini (hot-spot) oldini oladi.',
                                      'ru': '3 байпасных диода обходят затенённую секцию, '
                                            'предотвращая перегрев (hot-spot).',
                                      'en': '3 bypass diodes route current around shaded '
                                            'sub-strings to prevent destructive hot-spot '
                                            'heating.'}},
                {'id': 's3_q5',
                 'question_i18n': {'uz': 'Bifacial (ikki tomonlama) panel qaysi holda o‘zini '
                                         'to‘liq oqlaydi?',
                                   'ru': 'В каком случае двусторонняя (Bifacial) панель полностью '
                                         'себя оправдывает?',
                                   'en': 'When does a Bifacial solar panel fully justify its '
                                         'rear-side energy gain?'},
                 'options_i18n': {'uz': ['Qora shifer tomga 5 sm balandlikda yopishtirilsa',
                                         'Yerdan kamida 0,8–1,2 m balandda (ochiq maydon, naves, '
                                         'oq tom) o‘rnatilsa',
                                         'Shimolga qaratib o‘rnatilsa',
                                         'Faqat yopiq xonada'],
                                  'ru': ['При монтаже вплотную (5 см) на чёрный шифер',
                                         'При установке на высоте ≥0,8–1,2 м (навес, белая кровля, '
                                         'земля)',
                                         'При ориентации на север',
                                         'Только в помещении'],
                                  'en': ['Flush-mounted 5 cm above dark metal roof',
                                         'Mounted ≥0.8–1.2 m high over open ground, carports, or '
                                         'white roofs',
                                         'Facing north',
                                         'Indoors only']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Orqa tomonga albedo nuri yetib borishi uchun kamida '
                                            '0,8–1,2 m balandlik zarur (+5–15% qo‘shimcha '
                                            'energiya).',
                                      'ru': 'Для попадания отражённого света (альбедо) на тыльную '
                                            'сторону требуется высота не менее 0,8–1,2 м.',
                                      'en': 'Mounting ≥0.8–1.2 m above reflective ground/white '
                                            'membranes enables +5–15% rear-side albedo gain.'}}]},
 {'order_index': 4,
  'title_i18n': {'uz': '4-dars. Panel joylashuvi: qiyalik burchagi, azimut va soya hisobi',
                 'ru': 'Урок 4. Размещение панелей: угол наклона, азимут и расчёт затенения',
                 'en': 'Lesson 4. Array Geometry: Tilt Angle, Azimuth, and Inter-Row Shading'},
  'content_i18n': {'uz': '**Panel joylashuvi:** qiyalik burchagi, azimut va soya hisobi Dars '
                         'maqsadi: O‘zbekiston hududlari uchun optimal qiyalik burchagi va janubiy '
                         'azimutni hisoblash, qatorlararo soya tushmaslik masofasini (21-dekabr '
                         'qoidasi) aniqlash hamda soyaning stringga ta’sirini tushunish.\n'
                         '\n'
                         '## 4.1. Azimut va optimal qiyalik burchagi (βopt)\n'
                         '\n'
                         'Quyosh paneli yil davomida eng ko‘p energiya yig‘ishi uchun u quyosh '
                         'nurlariga imkon qadar tik qaragan bo‘lishi kerak. Buni ikkita burchak '
                         'belgilaydi: Azimut (yo‘nalish): O‘zbekiston Shimoliy yarimsharda '
                         'joylashgani uchun panellar qat’iy janubga (180°) qaratib o‘rnatiladi. '
                         'Agar tom konstruksiyasi tufayli janubdan ±20°–30° chetga chiqilsa, '
                         'yillik yo‘qotish bor-yo‘g‘i 2–4 % ni tashkil etadi; lekin shimolga (0°) '
                         'o‘rnatish 35–45 % yo‘qotishga olib keladi. Qiyalik burchagi (β): '
                         'Panelning gorizontal yuzaga nisbatan egilish burchagi. Z. T. Kenjayev '
                         'kursida O‘zbekiston kengliklari (φ = 37°–44°) uchun yillik maksimal '
                         'generatsiya beradigan empirik formula keltirilgan:\n'
                         '\n'
                         '### 4.1-formula. Yillik optimal qiyalik burchagi va qatorlararo soya '
                         'masofasi\n'
                         '\n'
                         '𝛽opt = 0,568 · 𝜑+ 14,5° 𝑑= ℎ tan𝛼+ 𝐿· cos𝛽 bu yerda: φ — joyning '
                         'geografik kengligi (Toshkent uchun 41,3°); h = L · sin β — qatorning '
                         'vertikal balandligi (m); L — panel (yoki stol) uzunligi (m); α — '
                         '21-dekabr soat 09:00 yoki 15:00 dagi quyosh balandlik burchagi (°); d — '
                         'bir qator boshidan keyingi qator boshigacha masofa (qadam, m). '
                         'Amaliyotda qiyalik burchagi stansiyaning maqsadiga qarab ham tanlanadi: '
                         '(1) Yillik maksimal energiya (tarmoqqa ulangan On-Grid FES) uchun β ≈ '
                         '30°–35° (Toshkentda 33°); (2) Faqat yozgi yuklama (konditsioner, '
                         'sug‘orish nasoslari) uchun β ≈ 15°–20°; (3) Avtonom qishki tizimlar '
                         '(Off- Grid) uchun β ≈ φ + 15° ≈ 55°–60° (qor ham tez sirpanib tushadi).\n'
                         '\n'
                         '![4.1-rasm. Quyosh panellari qiyalik burchagi (β), qishki soya masofasi '
                         '(D) va azimut](/lessons/solar/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. Qatorlararo masofa va 21-dekabr qoidasi\n'
                         '\n'
                         'Yerga yoki tekis tomga bir necha qator panellar o‘rnatilganda, oldingi '
                         'qator orqadagi qatorga soya solmasligi kerak. Eng uzun soya yilning eng '
                         'qisqa kuni — 21-dekabrda tushadi. Muhandislik standartlariga ko‘ra, '
                         '21-dekabr soat 09:00 dan 15:00 gacha (quyoshning asosiy ish soatlarida) '
                         'qatorlar bir-biriga umuman soya solmasligi kerak.\n'
                         '\n'
                         '21-dekabr quyosh nuri (burchak α) L β h = L·sinβ 2-qator Qator qadami d '
                         '= L·cosβ + h/tanα Soya uzunligi = h / tanα\n'
                         '\n'
                         '## 4.3. Soyaning halokatli ta’siri va oldini olish\n'
                         '\n'
                         'Ko‘pchilik «10 ta paneldan bittasining 10 foiziga soya tushsa, quvvat '
                         'ham 10 foiz kamayadi» deb o‘ylaydi. Bu katta xato! Panellar ketma-ket '
                         '(string) ulangani uchun bitta soyaga tushgan element butun zanjir tokini '
                         'bo‘g‘ib qo‘yadi — xuddi bog‘ shlangini bir joydan bosib qo‘ygandek! '
                         'Natijada bitta daraxt yoki mo‘ri soyasi butun string quvvatini 30–60 % '
                         'ga tushirib yuborishi va soyali yacheykani qizdirib (hot-spot) '
                         'shikastlashi mumkin. O‘zbekiston shahri Kenglik φ (°) Optimal βopt (°) '
                         'Amaliy montaj tavsiyasi Termiz (Surxondaryo) 37,2° 35,6° (amaliy 30– '
                         '33°) Yozgi yuklama ko‘p bo‘lsa 25– 30° Buxoro / Samarqand 39,7° 37,0° '
                         '(amaliy 30– 35°) Janub (180°), changga qarshi ≥ 20° Toshkent / Farg‘ona '
                         '41,3° 38,0° (amaliy 33– 35°) Global Solar Atlas bo‘yicha 33° optimal '
                         'Nukus (Qoraqalpog‘iston) 42,5° 38,6° (amaliy 35– 38°) Kuchli shamol '
                         'yuklamasini hisobga olish shart\n'
                         '\n'
                         '## 4.1-amaliy masala. Tekis tomda 2 qator panel orasidagi masofani '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkentdagi tekis tomga uzunligi L = 2,28 m bo‘lgan '
                         'panellar β = 30° burchakda o‘rnatilmoqda. 21-dekabr soat 10:00 (va '
                         '14:00) da quyosh balandligi α = 20° (tan 20° = 0,364; sin 30° = 0,50; '
                         'cos 30° = 0,866). Qatorlararo minimal qadam d va sof bo‘sh oraliqni '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. Panelning vertikal balandligi: h = 2,28 · sin 30° = 2,28 · 0,50 = '
                         '1,14 m.\n'
                         '>\n'
                         '> 2. Panelning gorizontal proyeksiyasi: L · cos 30° = 2,28 · 0,866 = '
                         '1,97 m.\n'
                         '>\n'
                         '> 3. Soya uzunligi (sof bo‘sh oraliq): h / tan 20° = 1,14 / 0,364 = 3,13 '
                         'm.\n'
                         '>\n'
                         '> 4. Qatorlararo umumiy qadam: d = 1,97 + 3,13 = 5,10 m.\n'
                         '>\n'
                         '> **Amaliy maslahat:** Agar tom kichik bo‘lsa, qiyalikni 30° dan 15° ga '
                         'tushirish orqali (yoki Sharq– G‘arb «chodir» sxemasida) maydonga 40–50 % '
                         'ko‘proq quvvat sig‘dirish mumkin!\n'
                         '\n'
                         '## 4.2-amaliy masala. Toshkent uchun formula bo‘yicha βopt ni hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkent shahrining kengligi φ = 41,3°. 4.1-formula '
                         'yordamida nazariy optimal burchakni toping va nima uchun amalda '
                         'ko‘pincha 30°–33° olinishini tushuntiring. Yechish:\n'
                         '>\n'
                         '> 1. βopt = 0,568 · 41,3 + 14,5 = 23,46 + 14,5 = 37,96° ≈ 38°.\n'
                         '>\n'
                         '> 2. Amaliy izoh: O‘zbekistonda yoz oylarida quyosh juda baland va '
                         'bulutsiz bo‘lgani hamda\n'
                         '>\n'
                         '> shamol yuklamasi + qatorlararo soya masofasini tejash zarurati tufayli '
                         'amalda 30°–33° tanlanadi (yillik energiya farqi 1 % dan kam, lekin '
                         'yer/tom maydoni 15 % tejaladi).\n'
                         '\n'
                         '## 4-dars bo‘yicha esda tuting\n'
                         '\n'
                         'O‘zbekistonda panellar qat’iy janubga (180°) va odatda 30°–35° (tekis '
                         'tomda 15°–20°) qiyalikda o‘rnatiladi. Qatorlararo masofa 21-dekabr '
                         'quyosh balandligi bo‘yicha d = L·cosβ + h/tanα formulasidan topiladi. '
                         'Kichik soya ham ketma-ket ulangan butun string quvvatini keskin '
                         'tushiradi — loyihalashda daraxt, mo‘ri va parapet soyasini albatta '
                         'tekshiring. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega qatorlararo masofa hisobida aynan 21-dekabr kuni tanlanadi?\n'
                         '\n'
                         '2. Qiyalik burchagini 35° dan 15° ga kamaytirsak, qatorlararo soya '
                         'uzunligi qanday o‘zgaradi?\n'
                         '\n'
                         '3. Nega panellarni 10° dan ham yassi (tekis) o‘rnatish O‘zbekiston '
                         'changli iqlimida tavsiya etilmaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         '\\beta_{\\text{opt}} \\approx \\varphi - (5\\dots 8)^\\circ, \\qquad H = '
                         'L \\cdot \\sin\\beta, \\qquad D = '
                         '\\frac{H}{\\tan\\alpha_{\\text{qish}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '12–14-sahifalar.*',
                   'ru': '**Panel joylashuvi:** qiyalik burchagi, azimut va soya hisobi Dars '
                         'maqsadi: O‘zbekiston hududlari uchun optimal qiyalik burchagi va janubiy '
                         'azimutni hisoblash, qatorlararo soya tushmaslik masofasini (21-dekabr '
                         'qoidasi) aniqlash hamda soyaning stringga ta’sirini tushunish.\n'
                         '\n'
                         '## 4.1. Azimut va optimal qiyalik burchagi (βopt)\n'
                         '\n'
                         'Quyosh paneli yil davomida eng ko‘p energiya yig‘ishi uchun u quyosh '
                         'nurlariga imkon qadar tik qaragan bo‘lishi kerak. Buni ikkita burchak '
                         'belgilaydi: Azimut (yo‘nalish): O‘zbekiston Shimoliy yarimsharda '
                         'joylashgani uchun panellar qat’iy janubga (180°) qaratib o‘rnatiladi. '
                         'Agar tom konstruksiyasi tufayli janubdan ±20°–30° chetga chiqilsa, '
                         'yillik yo‘qotish bor-yo‘g‘i 2–4 % ni tashkil etadi; lekin shimolga (0°) '
                         'o‘rnatish 35–45 % yo‘qotishga olib keladi. Qiyalik burchagi (β): '
                         'Panelning gorizontal yuzaga nisbatan egilish burchagi. Z. T. Kenjayev '
                         'kursida O‘zbekiston kengliklari (φ = 37°–44°) uchun yillik maksimal '
                         'generatsiya beradigan empirik formula keltirilgan:\n'
                         '\n'
                         '### 4.1-formula. Yillik optimal qiyalik burchagi va qatorlararo soya '
                         'masofasi\n'
                         '\n'
                         '𝛽opt = 0,568 · 𝜑+ 14,5° 𝑑= ℎ tan𝛼+ 𝐿· cos𝛽 bu yerda: φ — joyning '
                         'geografik kengligi (Toshkent uchun 41,3°); h = L · sin β — qatorning '
                         'vertikal balandligi (m); L — panel (yoki stol) uzunligi (m); α — '
                         '21-dekabr soat 09:00 yoki 15:00 dagi quyosh balandlik burchagi (°); d — '
                         'bir qator boshidan keyingi qator boshigacha masofa (qadam, m). '
                         'Amaliyotda qiyalik burchagi stansiyaning maqsadiga qarab ham tanlanadi: '
                         '(1) Yillik maksimal energiya (tarmoqqa ulangan On-Grid FES) uchun β ≈ '
                         '30°–35° (Toshkentda 33°); (2) Faqat yozgi yuklama (konditsioner, '
                         'sug‘orish nasoslari) uchun β ≈ 15°–20°; (3) Avtonom qishki tizimlar '
                         '(Off- Grid) uchun β ≈ φ + 15° ≈ 55°–60° (qor ham tez sirpanib tushadi).\n'
                         '\n'
                         '![4.1-rasm. Quyosh panellari qiyalik burchagi (β), qishki soya masofasi '
                         '(D) va azimut](/lessons/solar/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. Qatorlararo masofa va 21-dekabr qoidasi\n'
                         '\n'
                         'Yerga yoki tekis tomga bir necha qator panellar o‘rnatilganda, oldingi '
                         'qator orqadagi qatorga soya solmasligi kerak. Eng uzun soya yilning eng '
                         'qisqa kuni — 21-dekabrda tushadi. Muhandislik standartlariga ko‘ra, '
                         '21-dekabr soat 09:00 dan 15:00 gacha (quyoshning asosiy ish soatlarida) '
                         'qatorlar bir-biriga umuman soya solmasligi kerak.\n'
                         '\n'
                         '21-dekabr quyosh nuri (burchak α) L β h = L·sinβ 2-qator Qator qadami d '
                         '= L·cosβ + h/tanα Soya uzunligi = h / tanα\n'
                         '\n'
                         '## 4.3. Soyaning halokatli ta’siri va oldini olish\n'
                         '\n'
                         'Ko‘pchilik «10 ta paneldan bittasining 10 foiziga soya tushsa, quvvat '
                         'ham 10 foiz kamayadi» deb o‘ylaydi. Bu katta xato! Panellar ketma-ket '
                         '(string) ulangani uchun bitta soyaga tushgan element butun zanjir tokini '
                         'bo‘g‘ib qo‘yadi — xuddi bog‘ shlangini bir joydan bosib qo‘ygandek! '
                         'Natijada bitta daraxt yoki mo‘ri soyasi butun string quvvatini 30–60 % '
                         'ga tushirib yuborishi va soyali yacheykani qizdirib (hot-spot) '
                         'shikastlashi mumkin. O‘zbekiston shahri Kenglik φ (°) Optimal βopt (°) '
                         'Amaliy montaj tavsiyasi Termiz (Surxondaryo) 37,2° 35,6° (amaliy 30– '
                         '33°) Yozgi yuklama ko‘p bo‘lsa 25– 30° Buxoro / Samarqand 39,7° 37,0° '
                         '(amaliy 30– 35°) Janub (180°), changga qarshi ≥ 20° Toshkent / Farg‘ona '
                         '41,3° 38,0° (amaliy 33– 35°) Global Solar Atlas bo‘yicha 33° optimal '
                         'Nukus (Qoraqalpog‘iston) 42,5° 38,6° (amaliy 35– 38°) Kuchli shamol '
                         'yuklamasini hisobga olish shart\n'
                         '\n'
                         '## 4.1-amaliy masala. Tekis tomda 2 qator panel orasidagi masofani '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkentdagi tekis tomga uzunligi L = 2,28 m bo‘lgan '
                         'panellar β = 30° burchakda o‘rnatilmoqda. 21-dekabr soat 10:00 (va '
                         '14:00) da quyosh balandligi α = 20° (tan 20° = 0,364; sin 30° = 0,50; '
                         'cos 30° = 0,866). Qatorlararo minimal qadam d va sof bo‘sh oraliqni '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. Panelning vertikal balandligi: h = 2,28 · sin 30° = 2,28 · 0,50 = '
                         '1,14 m.\n'
                         '>\n'
                         '> 2. Panelning gorizontal proyeksiyasi: L · cos 30° = 2,28 · 0,866 = '
                         '1,97 m.\n'
                         '>\n'
                         '> 3. Soya uzunligi (sof bo‘sh oraliq): h / tan 20° = 1,14 / 0,364 = 3,13 '
                         'm.\n'
                         '>\n'
                         '> 4. Qatorlararo umumiy qadam: d = 1,97 + 3,13 = 5,10 m.\n'
                         '>\n'
                         '> **Amaliy maslahat:** Agar tom kichik bo‘lsa, qiyalikni 30° dan 15° ga '
                         'tushirish orqali (yoki Sharq– G‘arb «chodir» sxemasida) maydonga 40–50 % '
                         'ko‘proq quvvat sig‘dirish mumkin!\n'
                         '\n'
                         '## 4.2-amaliy masala. Toshkent uchun formula bo‘yicha βopt ni hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkent shahrining kengligi φ = 41,3°. 4.1-formula '
                         'yordamida nazariy optimal burchakni toping va nima uchun amalda '
                         'ko‘pincha 30°–33° olinishini tushuntiring. Yechish:\n'
                         '>\n'
                         '> 1. βopt = 0,568 · 41,3 + 14,5 = 23,46 + 14,5 = 37,96° ≈ 38°.\n'
                         '>\n'
                         '> 2. Amaliy izoh: O‘zbekistonda yoz oylarida quyosh juda baland va '
                         'bulutsiz bo‘lgani hamda\n'
                         '>\n'
                         '> shamol yuklamasi + qatorlararo soya masofasini tejash zarurati tufayli '
                         'amalda 30°–33° tanlanadi (yillik energiya farqi 1 % dan kam, lekin '
                         'yer/tom maydoni 15 % tejaladi).\n'
                         '\n'
                         '## 4-dars bo‘yicha esda tuting\n'
                         '\n'
                         'O‘zbekistonda panellar qat’iy janubga (180°) va odatda 30°–35° (tekis '
                         'tomda 15°–20°) qiyalikda o‘rnatiladi. Qatorlararo masofa 21-dekabr '
                         'quyosh balandligi bo‘yicha d = L·cosβ + h/tanα formulasidan topiladi. '
                         'Kichik soya ham ketma-ket ulangan butun string quvvatini keskin '
                         'tushiradi — loyihalashda daraxt, mo‘ri va parapet soyasini albatta '
                         'tekshiring. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega qatorlararo masofa hisobida aynan 21-dekabr kuni tanlanadi?\n'
                         '\n'
                         '2. Qiyalik burchagini 35° dan 15° ga kamaytirsak, qatorlararo soya '
                         'uzunligi qanday o‘zgaradi?\n'
                         '\n'
                         '3. Nega panellarni 10° dan ham yassi (tekis) o‘rnatish O‘zbekiston '
                         'changli iqlimida tavsiya etilmaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         '\\beta_{\\text{opt}} \\approx \\varphi - (5\\dots 8)^\\circ, \\qquad H = '
                         'L \\cdot \\sin\\beta, \\qquad D = '
                         '\\frac{H}{\\tan\\alpha_{\\text{qish}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '12–14-sahifalar.*',
                   'en': '**Panel joylashuvi:** qiyalik burchagi, azimut va soya hisobi Dars '
                         'maqsadi: O‘zbekiston hududlari uchun optimal qiyalik burchagi va janubiy '
                         'azimutni hisoblash, qatorlararo soya tushmaslik masofasini (21-dekabr '
                         'qoidasi) aniqlash hamda soyaning stringga ta’sirini tushunish.\n'
                         '\n'
                         '## 4.1. Azimut va optimal qiyalik burchagi (βopt)\n'
                         '\n'
                         'Quyosh paneli yil davomida eng ko‘p energiya yig‘ishi uchun u quyosh '
                         'nurlariga imkon qadar tik qaragan bo‘lishi kerak. Buni ikkita burchak '
                         'belgilaydi: Azimut (yo‘nalish): O‘zbekiston Shimoliy yarimsharda '
                         'joylashgani uchun panellar qat’iy janubga (180°) qaratib o‘rnatiladi. '
                         'Agar tom konstruksiyasi tufayli janubdan ±20°–30° chetga chiqilsa, '
                         'yillik yo‘qotish bor-yo‘g‘i 2–4 % ni tashkil etadi; lekin shimolga (0°) '
                         'o‘rnatish 35–45 % yo‘qotishga olib keladi. Qiyalik burchagi (β): '
                         'Panelning gorizontal yuzaga nisbatan egilish burchagi. Z. T. Kenjayev '
                         'kursida O‘zbekiston kengliklari (φ = 37°–44°) uchun yillik maksimal '
                         'generatsiya beradigan empirik formula keltirilgan:\n'
                         '\n'
                         '### 4.1-formula. Yillik optimal qiyalik burchagi va qatorlararo soya '
                         'masofasi\n'
                         '\n'
                         '𝛽opt = 0,568 · 𝜑+ 14,5° 𝑑= ℎ tan𝛼+ 𝐿· cos𝛽 bu yerda: φ — joyning '
                         'geografik kengligi (Toshkent uchun 41,3°); h = L · sin β — qatorning '
                         'vertikal balandligi (m); L — panel (yoki stol) uzunligi (m); α — '
                         '21-dekabr soat 09:00 yoki 15:00 dagi quyosh balandlik burchagi (°); d — '
                         'bir qator boshidan keyingi qator boshigacha masofa (qadam, m). '
                         'Amaliyotda qiyalik burchagi stansiyaning maqsadiga qarab ham tanlanadi: '
                         '(1) Yillik maksimal energiya (tarmoqqa ulangan On-Grid FES) uchun β ≈ '
                         '30°–35° (Toshkentda 33°); (2) Faqat yozgi yuklama (konditsioner, '
                         'sug‘orish nasoslari) uchun β ≈ 15°–20°; (3) Avtonom qishki tizimlar '
                         '(Off- Grid) uchun β ≈ φ + 15° ≈ 55°–60° (qor ham tez sirpanib tushadi).\n'
                         '\n'
                         '![4.1-rasm. Quyosh panellari qiyalik burchagi (β), qishki soya masofasi '
                         '(D) va azimut](/lessons/solar/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. Qatorlararo masofa va 21-dekabr qoidasi\n'
                         '\n'
                         'Yerga yoki tekis tomga bir necha qator panellar o‘rnatilganda, oldingi '
                         'qator orqadagi qatorga soya solmasligi kerak. Eng uzun soya yilning eng '
                         'qisqa kuni — 21-dekabrda tushadi. Muhandislik standartlariga ko‘ra, '
                         '21-dekabr soat 09:00 dan 15:00 gacha (quyoshning asosiy ish soatlarida) '
                         'qatorlar bir-biriga umuman soya solmasligi kerak.\n'
                         '\n'
                         '21-dekabr quyosh nuri (burchak α) L β h = L·sinβ 2-qator Qator qadami d '
                         '= L·cosβ + h/tanα Soya uzunligi = h / tanα\n'
                         '\n'
                         '## 4.3. Soyaning halokatli ta’siri va oldini olish\n'
                         '\n'
                         'Ko‘pchilik «10 ta paneldan bittasining 10 foiziga soya tushsa, quvvat '
                         'ham 10 foiz kamayadi» deb o‘ylaydi. Bu katta xato! Panellar ketma-ket '
                         '(string) ulangani uchun bitta soyaga tushgan element butun zanjir tokini '
                         'bo‘g‘ib qo‘yadi — xuddi bog‘ shlangini bir joydan bosib qo‘ygandek! '
                         'Natijada bitta daraxt yoki mo‘ri soyasi butun string quvvatini 30–60 % '
                         'ga tushirib yuborishi va soyali yacheykani qizdirib (hot-spot) '
                         'shikastlashi mumkin. O‘zbekiston shahri Kenglik φ (°) Optimal βopt (°) '
                         'Amaliy montaj tavsiyasi Termiz (Surxondaryo) 37,2° 35,6° (amaliy 30– '
                         '33°) Yozgi yuklama ko‘p bo‘lsa 25– 30° Buxoro / Samarqand 39,7° 37,0° '
                         '(amaliy 30– 35°) Janub (180°), changga qarshi ≥ 20° Toshkent / Farg‘ona '
                         '41,3° 38,0° (amaliy 33– 35°) Global Solar Atlas bo‘yicha 33° optimal '
                         'Nukus (Qoraqalpog‘iston) 42,5° 38,6° (amaliy 35– 38°) Kuchli shamol '
                         'yuklamasini hisobga olish shart\n'
                         '\n'
                         '## 4.1-amaliy masala. Tekis tomda 2 qator panel orasidagi masofani '
                         'hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkentdagi tekis tomga uzunligi L = 2,28 m bo‘lgan '
                         'panellar β = 30° burchakda o‘rnatilmoqda. 21-dekabr soat 10:00 (va '
                         '14:00) da quyosh balandligi α = 20° (tan 20° = 0,364; sin 30° = 0,50; '
                         'cos 30° = 0,866). Qatorlararo minimal qadam d va sof bo‘sh oraliqni '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. Panelning vertikal balandligi: h = 2,28 · sin 30° = 2,28 · 0,50 = '
                         '1,14 m.\n'
                         '>\n'
                         '> 2. Panelning gorizontal proyeksiyasi: L · cos 30° = 2,28 · 0,866 = '
                         '1,97 m.\n'
                         '>\n'
                         '> 3. Soya uzunligi (sof bo‘sh oraliq): h / tan 20° = 1,14 / 0,364 = 3,13 '
                         'm.\n'
                         '>\n'
                         '> 4. Qatorlararo umumiy qadam: d = 1,97 + 3,13 = 5,10 m.\n'
                         '>\n'
                         '> **Amaliy maslahat:** Agar tom kichik bo‘lsa, qiyalikni 30° dan 15° ga '
                         'tushirish orqali (yoki Sharq– G‘arb «chodir» sxemasida) maydonga 40–50 % '
                         'ko‘proq quvvat sig‘dirish mumkin!\n'
                         '\n'
                         '## 4.2-amaliy masala. Toshkent uchun formula bo‘yicha βopt ni hisoblash\n'
                         '\n'
                         '> **Sharti:** Toshkent shahrining kengligi φ = 41,3°. 4.1-formula '
                         'yordamida nazariy optimal burchakni toping va nima uchun amalda '
                         'ko‘pincha 30°–33° olinishini tushuntiring. Yechish:\n'
                         '>\n'
                         '> 1. βopt = 0,568 · 41,3 + 14,5 = 23,46 + 14,5 = 37,96° ≈ 38°.\n'
                         '>\n'
                         '> 2. Amaliy izoh: O‘zbekistonda yoz oylarida quyosh juda baland va '
                         'bulutsiz bo‘lgani hamda\n'
                         '>\n'
                         '> shamol yuklamasi + qatorlararo soya masofasini tejash zarurati tufayli '
                         'amalda 30°–33° tanlanadi (yillik energiya farqi 1 % dan kam, lekin '
                         'yer/tom maydoni 15 % tejaladi).\n'
                         '\n'
                         '## 4-dars bo‘yicha esda tuting\n'
                         '\n'
                         'O‘zbekistonda panellar qat’iy janubga (180°) va odatda 30°–35° (tekis '
                         'tomda 15°–20°) qiyalikda o‘rnatiladi. Qatorlararo masofa 21-dekabr '
                         'quyosh balandligi bo‘yicha d = L·cosβ + h/tanα formulasidan topiladi. '
                         'Kichik soya ham ketma-ket ulangan butun string quvvatini keskin '
                         'tushiradi — loyihalashda daraxt, mo‘ri va parapet soyasini albatta '
                         'tekshiring. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Nega qatorlararo masofa hisobida aynan 21-dekabr kuni tanlanadi?\n'
                         '\n'
                         '2. Qiyalik burchagini 35° dan 15° ga kamaytirsak, qatorlararo soya '
                         'uzunligi qanday o‘zgaradi?\n'
                         '\n'
                         '3. Nega panellarni 10° dan ham yassi (tekis) o‘rnatish O‘zbekiston '
                         'changli iqlimida tavsiya etilmaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         '\\beta_{\\text{opt}} \\approx \\varphi - (5\\dots 8)^\\circ, \\qquad H = '
                         'L \\cdot \\sin\\beta, \\qquad D = '
                         '\\frac{H}{\\tan\\alpha_{\\text{qish}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '12–14-sahifalar.*'},
  'quiz_data': [{'id': 's4_q1',
                 'question_i18n': {'uz': 'O‘zbekistonda quyosh panellari qaysi azimutga qaratib '
                                         'o‘rnatilishi kerak?',
                                   'ru': 'На какой азимут следует ориентировать солнечные панели в '
                                         'Узбекистане?',
                                   'en': 'Which azimuth direction should solar panels face in '
                                         'Uzbekistan?'},
                 'options_i18n': {'uz': ['Shimol (0°)',
                                         'Sharq (90°)',
                                         'Janub (180°)',
                                         'G‘arb (270°)'],
                                  'ru': ['Север (0°)', 'Восток (90°)', 'Юг (180°)', 'Запад (270°)'],
                                  'en': ['North (0°)',
                                         'East (90°)',
                                         'South (180°)',
                                         'West (270°)']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'O‘zbekiston Shimoliy yarimsharda joylashgani uchun '
                                            'panellar qat’iy janubga (180°) qaratiladi.',
                                      'ru': 'Узбекистан расположен в Северном полушарии, поэтому '
                                            'панели ориентируются строго на юг (180°).',
                                      'en': 'Uzbekistan is in the Northern Hemisphere, so fixed '
                                            'arrays must face true south (180°).'}},
                {'id': 's4_q2',
                 'question_i18n': {'uz': 'Qatorlararo soya tushmaslik masofasi hisobida qaysi sana '
                                         'va vaqt oralig‘i standart mezon sifatida olinadi?',
                                   'ru': 'Какая дата и интервал времени приняты стандартом при '
                                         'расчёте межрядного затенения?',
                                   'en': 'Which date and time window are used as the standard '
                                         'design criterion for inter-row shading?'},
                 'options_i18n': {'uz': ['21-iyun, 12:00–14:00',
                                         '21-mart, 08:00–16:00',
                                         '21-dekabr, 09:00–15:00',
                                         '1-yanvar, 10:00–12:00'],
                                  'ru': ['21 июня, 12:00–14:00',
                                         '21 марта, 08:00–16:00',
                                         '21 декабря, 09:00–15:00',
                                         '1 января, 10:00–12:00'],
                                  'en': ['June 21, 12:00–14:00',
                                         'March 21, 08:00–16:00',
                                         'December 21, 09:00–15:00',
                                         'January 1, 10:00–12:00']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Yilning eng qisqa kuni — 21-dekabrda soya eng uzun '
                                            'bo‘ladi (09:00–15:00 oralig‘ida soyasiz).',
                                      'ru': 'Самые длинные тени бывают 21 декабря (расчёт ведётся '
                                            'для окна 09:00–15:00).',
                                      'en': 'Shadows are longest on the winter solstice, December '
                                            '21 (no mutual shading between 09:00 and 15:00).'}},
                {'id': 's4_q3',
                 'question_i18n': {'uz': 'Toshkent (φ = 41,3°) uchun β_opt = 0,568·φ + 14,5° '
                                         'formulasidan nazariy optimal qiyalik nechaga teng?',
                                   'ru': 'Чему равен теоретический оптимальный угол для Ташкента '
                                         '(φ = 41,3°) по формуле β_opt = 0,568·φ + 14,5°?',
                                   'en': 'What is the theoretical optimal tilt for Tashkent (φ = '
                                         '41.3°) using β_opt = 0.568·φ + 14.5°?'},
                 'options_i18n': {'uz': ['25°', '38°', '48°', '55°'],
                                  'ru': ['25°', '38°', '48°', '55°'],
                                  'en': ['25°', '38°', '48°', '55°']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '0,568 · 41,3 + 14,5 = 23,46 + 14,5 = 37,96° ≈ 38° '
                                            '(amalda 30°–33° olinadi).',
                                      'ru': '0,568 · 41,3 + 14,5 ≈ 38° (на практике берут '
                                            '30°–33°).',
                                      'en': '0.568 × 41.3 + 14.5 = 37.96° ≈ 38° (30°–33° in '
                                            'practice).'}},
                {'id': 's4_q4',
                 'question_i18n': {'uz': 'Bitta daraxt yoki mo‘ri soyasi ketma-ket ulangan string '
                                         'quvvatini taxminan necha foizga tushirib yuborishi '
                                         'mumkin?',
                                   'ru': 'На сколько процентов тень от дерева или трубы может '
                                         'снизить мощность всего последовательного стринга?',
                                   'en': 'By roughly how much can a single tree or chimney shadow '
                                         "reduce an entire series string's power?"},
                 'options_i18n': {'uz': ['Faqat 1–2%', '5–8%', '30–60%', 'Soya ta’sir qilmaydi'],
                                  'ru': ['Только 1–2%', '5–8%', '30–60%', 'Тень не влияет'],
                                  'en': ['Only 1–2%', '5–8%', '30–60%', 'No impact']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Ketma-ket zanjirda bitta soyali element butun string '
                                            'tokini bo‘g‘adi va quvvatni 30–60% ga tushiradi.',
                                      'ru': 'В последовательной цепи один затенённый элемент '
                                            'ограничивает ток всего стринга, снижая мощность на '
                                            '30–60%.',
                                      'en': 'In a series string, one shaded cell bottlenecks the '
                                            'entire string current, cutting power by 30–60%.'}},
                {'id': 's4_q5',
                 'question_i18n': {'uz': 'Avtonom qishki yuklamali Off-Grid tizimlar uchun qiyalik '
                                         'burchagi odatda qanday tanlanadi?',
                                   'ru': 'Какой угол наклона обычно выбирают для автономных '
                                         'Off-Grid систем с зимней нагрузкой?',
                                   'en': 'What tilt angle is typically chosen for winter-critical '
                                         'Off-Grid PV systems?'},
                 'options_i18n': {'uz': ['5°–10°', '15°–20°', '30°–33°', 'φ + 15° ≈ 55°–60°'],
                                  'ru': ['5°–10°', '15°–20°', '30°–33°', 'φ + 15° ≈ 55°–60°'],
                                  'en': ['5°–10°', '15°–20°', '30°–33°', 'φ + 15° ≈ 55°–60°']},
                 'correct_index': 3,
                 'explanation_i18n': {'uz': 'Qishda quyosh past bo‘lgani va qor tez sirpanib '
                                            'tushishi uchun β ≈ φ + 15° ≈ 55°–60° olinadi.',
                                      'ru': 'Зимой солнце низко, и для схода снега выбирают крутой '
                                            'угол β ≈ φ + 15° ≈ 55°–60°.',
                                      'en': 'Steep tilt β ≈ φ + 15° ≈ 55°–60° maximizes low winter '
                                            'sun capture and sheds snow.'}}]},
 {'order_index': 5,
  'title_i18n': {'uz': '5-dars. Invertorlar va FES tizimlari: On-Grid, Off-Grid, Gibrid va string '
                       'hisobi',
                 'ru': 'Урок 5. Инверторы и типы ФЭС: On-Grid, Off-Grid, Гибрид и расчёт стрингов',
                 'en': 'Lesson 5. Inverters and PV Architectures: On-Grid, Off-Grid, Hybrid, and '
                       'String Sizing'},
  'content_i18n': {'uz': '**Invertorlar va FES tizimlari:** On-Grid, Off-Grid, Gibrid va string '
                         'hisobi Dars maqsadi: Invertorning vazifasini (DC→AC va MPPT), FES ning '
                         'uchta tizim turini farqlash hamda har qanday invertor uchun stringdagi '
                         'maksimal va minimal panellar sonini xatosiz hisoblash.\n'
                         '\n'
                         '## 5.1. Invertor — quyosh stansiyasining «miyasi»\n'
                         '\n'
                         'Quyosh panellari doimiy tok (DC) ishlab chiqaradi, uyimizdagi jihozlar '
                         'va O‘zbekiston elektr tarmog‘i esa o‘zgaruvchan tokda (AC, 220/380 V, 50 '
                         'Hz) ishlaydi. Invertor — bu panellardan kelgan DC tokni toza sinusoidali '
                         'AC tokka aylantirib beruvchi bosh elektron qurilmadir. Zamonaviy '
                         'invertorlarning FIK 97–98,8 % ga yetadi va ular quyidagi 4 ta vazifani '
                         'bir vaqtda bajaradi:\n'
                         '\n'
                         '1. DC → AC o‘zgartirish va tarmoq bilan sinxronlash (kuchlanish, '
                         'chastota 50 Hz va faza\n'
                         '\n'
                         'bo‘yicha).\n'
                         '\n'
                         '2. MPPT (Maximum Power Point Tracking): Har soniyada panellarning '
                         'maksimal quvvat nuqtasini\n'
                         '\n'
                         'qidirib topish (ko‘p invertorlarda 2 dan 12 tagacha mustaqil MPPT '
                         'kirishi bo‘ladi).\n'
                         '\n'
                         '3. Xavfsizlik va himoya: Tarmoqda elektr o‘chganda avariya oldini olish '
                         'uchun anti-islanding\n'
                         '\n'
                         '(tarmoqqa tok bermaslik), izolyatsiya nazorati va ortiqcha kuchlanishdan '
                         'himoya.\n'
                         '\n'
                         '4. Monitoring: Wi-Fi / 4G orqali telefonda (FusionSolar, Solarman, '
                         'iSolarCloud) kunlik generatsiyani\n'
                         '\n'
                         'kuzatish.\n'
                         '\n'
                         '![5.1-rasm. On-Grid va Gibrid FES tizimi arxitekturasi (MPPT string + '
                         'Invertor + BESS)](/lessons/solar/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. FES tizimlarining uchta asosiy turi\n'
                         '\n'
                         'Tizim turi Asosiy tarkibi Elektr o‘chganda nima bo‘ladi? Qayerda '
                         'qo‘llaniladi? On-Grid (Tarmoqqa ulangan) Panellar + Tarmoq invertori + '
                         'Ikki tomonlama hisoblagich Xavfsizlik uchun o‘chadi (akkumulyator yo‘q) '
                         'Eng arzon va tez o‘zini oqlaydigan — shahar uylari, zavodlar, «Quyoshli '
                         'xonadon» Off-Grid (Avtonom) Panellar + Avtonom invertor + '
                         'Akkumulyatorlar Tarmoqqa umuman ulanmaydi, doim akkumulyatordan ishlaydi '
                         'Elektr liniyasi yetib bormagan cho‘l, ferma, dala hovli, baza Gibrid '
                         '(Hybrid) Panellar + Gibrid invertor + LiFePO4 BESS + Tarmoq 10–20 '
                         'millisekundda avtomatik akkumulyatorga o‘tadi (UPS kabi) Elektr tez-tez '
                         'o‘chadigan hududlar, klinika, ofis va zamonaviy uylar\n'
                         '\n'
                         'PV Stringlar DC (400–850 V) Gibrid Invertor MPPT + DC/AC + BMS ↔ BESS '
                         '(48 V / HV) Bino yuklamasi (AC) Ikki tomonlama hisoblagich ↔ HET '
                         'tarmog‘i\n'
                         '\n'
                         '## 5.3. Stringdagi panellar soni va DC/AC nisbati\n'
                         '\n'
                         'Panellarni ketma-ket ulaganda kuchlanish qo‘shiladi, tok esa o‘zgarmaydi '
                         '— bu zanjir string deyiladi. Kenjayev (12-mavzu) va PVsyst qoidalariga '
                         'ko‘ra, string loyihalashda 3 ta oltin qoidaga qat’iy amal qilinadi:\n'
                         '\n'
                         '1. Maksimal panellar soni (Nmax): Eng sovuq qishki tongda (−15 °C) '
                         'stringning umumiy salt yurish\n'
                         '\n'
                         'kuchlanishi invertorning ruxsat etilgan maksimal DC kuchlanishidan '
                         '(Vmax_inv, masalan 1000 V yoki 1100 V) oshmasligi shart!\n'
                         '\n'
                         '2. DC/AC nisbati (Overloading): Panellar jami DC quvvati invertor AC '
                         'quvvatidan odatda 115–130\n'
                         '\n'
                         '% (maksimal 150 %) katta olinadi, chunki panellar O‘zbekiston issig‘ida '
                         'kamdan-kam hollarda 100 % STC quvvatiga chiqadi.\n'
                         '\n'
                         '3. MPPT muvozanati: Bitta MPPT kirishiga parallel ulanadigan stringlarda '
                         'panellar soni bir xil va bir\n'
                         '\n'
                         'xil qiyalikda bo‘lishi shart (farq 5 % dan oshmasligi kerak).\n'
                         '\n'
                         '### 5.1-formula. Stringdagi maksimal va minimal panellar soni\n'
                         '\n'
                         '𝑁max = ⌊ 𝑉max_inv 𝑉𝑜𝑐( 𝑇min ) ⌋ 𝑁min = ⌈𝑉MPPT_min 𝑉𝑚𝑝( 𝑇max ) ⌉ bu '
                         'yerda: Vmax_inv — invertorning maksimal DC kirish kuchlanishi (V); '
                         'Voc(Tmin) — qishki sovuqdagi bitta panel kuchlanishi (V); VMPPT_min — '
                         'invertor MPPT quyi chegarasi (V); Vmp(Tmax) — yozgi issiqdagi (+65 °C) '
                         'ishchi kuchlanish (V).\n'
                         '\n'
                         '## 5.1-amaliy masala. 50 kW invertor uchun stringdagi maksimal panellar '
                         'soni\n'
                         '\n'
                         '> **Sharti:** 50 kW uch fazali invertorning Vmax_inv = 1100 V, MPPT '
                         'diapazoni 200–1000 V. 2-darsdagi 550 Wp panel ishlatilmoqda: qishda (−15 '
                         '°C) Voc = 55,41 V; yozda (+65 °C) Vmp = 37,1 V. Bitta stringga nechta '
                         'panel ulash mumkin? Yechish:\n'
                         '>\n'
                         '> 1. Maksimal soni (pastga yaxlitlanadi): Nmax = ⌊1100 / 55,41⌋ = '
                         '⌊19,85⌋ = 19 ta panel.\n'
                         '>\n'
                         '> 2. Minimal soni (yuqoriga yaxlitlanadi): Nmin = ⌈200 / 37,1⌉ = ⌈5,39⌉ '
                         '= 6 ta panel.\n'
                         '>\n'
                         '> 3. Optimal ish nuqtasi (invertorning nominal 600–650 V kuchlanishi '
                         'atrofida): 650 / 41,8 ≈ 15–16\n'
                         '>\n'
                         '> ta panel har bir stringda!\n'
                         '\n'
                         '## 5.2-amaliy masala. 20 kW invertor uchun DC/AC nisbatini tekshirish\n'
                         '\n'
                         '> **Sharti:** 20 kW uch fazali invertorga 42 ta 585 Wp panel (2 ta MPPT '
                         '× 21 ta? Yo‘q — 14 tadan 3 ta string!) ulandi. DC/AC nisbatini toping. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Jami DC quvvat: 42 · 585 W = 24 570 W = 24,57 kWp.\n'
                         '>\n'
                         '> 2. DC/AC nisbati: 24,57 / 20,0 = 1,23 (123 %) — me’yoriy 120–130 % '
                         'ichida, juda optimal!\n'
                         '\n'
                         '## 5-dars bo‘yicha esda tuting\n'
                         '\n'
                         'On-Grid — eng tejamkor, Off-Grid — tarmoqsiz joylar uchun, Gibrid — '
                         'elektr uzilishlaridan himoyalangan universal tizim. Stringdagi Nmax doim '
                         'qishki sovuq (Tmin) bo‘yicha, Nmin esa yozgi issiq (Tmax) bo‘yicha '
                         'hisoblanadi. O‘zbekistonda maqbul DC/AC nisbati 120–130 % ni tashkil '
                         'etadi; bitta MPPT dagi parallel stringlar bir xil bo‘lishi shart. O‘zini '
                         'tekshirish savollari:\n'
                         '\n'
                         '1. Nega On-Grid invertor tarmoqda elektr o‘chganda avtomatik to‘xtaydi?\n'
                         '\n'
                         '2. Agar string kuchlanishi qishda invertorning Vmax_inv chegarasidan '
                         'oshsa nima sodir bo‘ladi?\n'
                         '\n'
                         '3. Bitta MPPT kirishiga 10 ta panelli va 14 ta panelli ikki stringni '
                         'parallel ulash mumkinmi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'N_{\\max} \\le \\left\\lfloor '
                         '\\frac{V_{\\max,\\text{inv}}}{V_{oc}(T_{\\min})} \\right\\rfloor, '
                         '\\qquad \\frac{P_{\\text{DC}}}{P_{\\text{AC}}} = 1{,}10 \\dots 1{,}25\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '15–17-sahifalar.*',
                   'ru': '**Invertorlar va FES tizimlari:** On-Grid, Off-Grid, Gibrid va string '
                         'hisobi Dars maqsadi: Invertorning vazifasini (DC→AC va MPPT), FES ning '
                         'uchta tizim turini farqlash hamda har qanday invertor uchun stringdagi '
                         'maksimal va minimal panellar sonini xatosiz hisoblash.\n'
                         '\n'
                         '## 5.1. Invertor — quyosh stansiyasining «miyasi»\n'
                         '\n'
                         'Quyosh panellari doimiy tok (DC) ishlab chiqaradi, uyimizdagi jihozlar '
                         'va O‘zbekiston elektr tarmog‘i esa o‘zgaruvchan tokda (AC, 220/380 V, 50 '
                         'Hz) ishlaydi. Invertor — bu panellardan kelgan DC tokni toza sinusoidali '
                         'AC tokka aylantirib beruvchi bosh elektron qurilmadir. Zamonaviy '
                         'invertorlarning FIK 97–98,8 % ga yetadi va ular quyidagi 4 ta vazifani '
                         'bir vaqtda bajaradi:\n'
                         '\n'
                         '1. DC → AC o‘zgartirish va tarmoq bilan sinxronlash (kuchlanish, '
                         'chastota 50 Hz va faza\n'
                         '\n'
                         'bo‘yicha).\n'
                         '\n'
                         '2. MPPT (Maximum Power Point Tracking): Har soniyada panellarning '
                         'maksimal quvvat nuqtasini\n'
                         '\n'
                         'qidirib topish (ko‘p invertorlarda 2 dan 12 tagacha mustaqil MPPT '
                         'kirishi bo‘ladi).\n'
                         '\n'
                         '3. Xavfsizlik va himoya: Tarmoqda elektr o‘chganda avariya oldini olish '
                         'uchun anti-islanding\n'
                         '\n'
                         '(tarmoqqa tok bermaslik), izolyatsiya nazorati va ortiqcha kuchlanishdan '
                         'himoya.\n'
                         '\n'
                         '4. Monitoring: Wi-Fi / 4G orqali telefonda (FusionSolar, Solarman, '
                         'iSolarCloud) kunlik generatsiyani\n'
                         '\n'
                         'kuzatish.\n'
                         '\n'
                         '![5.1-rasm. On-Grid va Gibrid FES tizimi arxitekturasi (MPPT string + '
                         'Invertor + BESS)](/lessons/solar/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. FES tizimlarining uchta asosiy turi\n'
                         '\n'
                         'Tizim turi Asosiy tarkibi Elektr o‘chganda nima bo‘ladi? Qayerda '
                         'qo‘llaniladi? On-Grid (Tarmoqqa ulangan) Panellar + Tarmoq invertori + '
                         'Ikki tomonlama hisoblagich Xavfsizlik uchun o‘chadi (akkumulyator yo‘q) '
                         'Eng arzon va tez o‘zini oqlaydigan — shahar uylari, zavodlar, «Quyoshli '
                         'xonadon» Off-Grid (Avtonom) Panellar + Avtonom invertor + '
                         'Akkumulyatorlar Tarmoqqa umuman ulanmaydi, doim akkumulyatordan ishlaydi '
                         'Elektr liniyasi yetib bormagan cho‘l, ferma, dala hovli, baza Gibrid '
                         '(Hybrid) Panellar + Gibrid invertor + LiFePO4 BESS + Tarmoq 10–20 '
                         'millisekundda avtomatik akkumulyatorga o‘tadi (UPS kabi) Elektr tez-tez '
                         'o‘chadigan hududlar, klinika, ofis va zamonaviy uylar\n'
                         '\n'
                         'PV Stringlar DC (400–850 V) Gibrid Invertor MPPT + DC/AC + BMS ↔ BESS '
                         '(48 V / HV) Bino yuklamasi (AC) Ikki tomonlama hisoblagich ↔ HET '
                         'tarmog‘i\n'
                         '\n'
                         '## 5.3. Stringdagi panellar soni va DC/AC nisbati\n'
                         '\n'
                         'Panellarni ketma-ket ulaganda kuchlanish qo‘shiladi, tok esa o‘zgarmaydi '
                         '— bu zanjir string deyiladi. Kenjayev (12-mavzu) va PVsyst qoidalariga '
                         'ko‘ra, string loyihalashda 3 ta oltin qoidaga qat’iy amal qilinadi:\n'
                         '\n'
                         '1. Maksimal panellar soni (Nmax): Eng sovuq qishki tongda (−15 °C) '
                         'stringning umumiy salt yurish\n'
                         '\n'
                         'kuchlanishi invertorning ruxsat etilgan maksimal DC kuchlanishidan '
                         '(Vmax_inv, masalan 1000 V yoki 1100 V) oshmasligi shart!\n'
                         '\n'
                         '2. DC/AC nisbati (Overloading): Panellar jami DC quvvati invertor AC '
                         'quvvatidan odatda 115–130\n'
                         '\n'
                         '% (maksimal 150 %) katta olinadi, chunki panellar O‘zbekiston issig‘ida '
                         'kamdan-kam hollarda 100 % STC quvvatiga chiqadi.\n'
                         '\n'
                         '3. MPPT muvozanati: Bitta MPPT kirishiga parallel ulanadigan stringlarda '
                         'panellar soni bir xil va bir\n'
                         '\n'
                         'xil qiyalikda bo‘lishi shart (farq 5 % dan oshmasligi kerak).\n'
                         '\n'
                         '### 5.1-formula. Stringdagi maksimal va minimal panellar soni\n'
                         '\n'
                         '𝑁max = ⌊ 𝑉max_inv 𝑉𝑜𝑐( 𝑇min ) ⌋ 𝑁min = ⌈𝑉MPPT_min 𝑉𝑚𝑝( 𝑇max ) ⌉ bu '
                         'yerda: Vmax_inv — invertorning maksimal DC kirish kuchlanishi (V); '
                         'Voc(Tmin) — qishki sovuqdagi bitta panel kuchlanishi (V); VMPPT_min — '
                         'invertor MPPT quyi chegarasi (V); Vmp(Tmax) — yozgi issiqdagi (+65 °C) '
                         'ishchi kuchlanish (V).\n'
                         '\n'
                         '## 5.1-amaliy masala. 50 kW invertor uchun stringdagi maksimal panellar '
                         'soni\n'
                         '\n'
                         '> **Sharti:** 50 kW uch fazali invertorning Vmax_inv = 1100 V, MPPT '
                         'diapazoni 200–1000 V. 2-darsdagi 550 Wp panel ishlatilmoqda: qishda (−15 '
                         '°C) Voc = 55,41 V; yozda (+65 °C) Vmp = 37,1 V. Bitta stringga nechta '
                         'panel ulash mumkin? Yechish:\n'
                         '>\n'
                         '> 1. Maksimal soni (pastga yaxlitlanadi): Nmax = ⌊1100 / 55,41⌋ = '
                         '⌊19,85⌋ = 19 ta panel.\n'
                         '>\n'
                         '> 2. Minimal soni (yuqoriga yaxlitlanadi): Nmin = ⌈200 / 37,1⌉ = ⌈5,39⌉ '
                         '= 6 ta panel.\n'
                         '>\n'
                         '> 3. Optimal ish nuqtasi (invertorning nominal 600–650 V kuchlanishi '
                         'atrofida): 650 / 41,8 ≈ 15–16\n'
                         '>\n'
                         '> ta panel har bir stringda!\n'
                         '\n'
                         '## 5.2-amaliy masala. 20 kW invertor uchun DC/AC nisbatini tekshirish\n'
                         '\n'
                         '> **Sharti:** 20 kW uch fazali invertorga 42 ta 585 Wp panel (2 ta MPPT '
                         '× 21 ta? Yo‘q — 14 tadan 3 ta string!) ulandi. DC/AC nisbatini toping. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Jami DC quvvat: 42 · 585 W = 24 570 W = 24,57 kWp.\n'
                         '>\n'
                         '> 2. DC/AC nisbati: 24,57 / 20,0 = 1,23 (123 %) — me’yoriy 120–130 % '
                         'ichida, juda optimal!\n'
                         '\n'
                         '## 5-dars bo‘yicha esda tuting\n'
                         '\n'
                         'On-Grid — eng tejamkor, Off-Grid — tarmoqsiz joylar uchun, Gibrid — '
                         'elektr uzilishlaridan himoyalangan universal tizim. Stringdagi Nmax doim '
                         'qishki sovuq (Tmin) bo‘yicha, Nmin esa yozgi issiq (Tmax) bo‘yicha '
                         'hisoblanadi. O‘zbekistonda maqbul DC/AC nisbati 120–130 % ni tashkil '
                         'etadi; bitta MPPT dagi parallel stringlar bir xil bo‘lishi shart. O‘zini '
                         'tekshirish savollari:\n'
                         '\n'
                         '1. Nega On-Grid invertor tarmoqda elektr o‘chganda avtomatik to‘xtaydi?\n'
                         '\n'
                         '2. Agar string kuchlanishi qishda invertorning Vmax_inv chegarasidan '
                         'oshsa nima sodir bo‘ladi?\n'
                         '\n'
                         '3. Bitta MPPT kirishiga 10 ta panelli va 14 ta panelli ikki stringni '
                         'parallel ulash mumkinmi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'N_{\\max} \\le \\left\\lfloor '
                         '\\frac{V_{\\max,\\text{inv}}}{V_{oc}(T_{\\min})} \\right\\rfloor, '
                         '\\qquad \\frac{P_{\\text{DC}}}{P_{\\text{AC}}} = 1{,}10 \\dots 1{,}25\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '15–17-sahifalar.*',
                   'en': '**Invertorlar va FES tizimlari:** On-Grid, Off-Grid, Gibrid va string '
                         'hisobi Dars maqsadi: Invertorning vazifasini (DC→AC va MPPT), FES ning '
                         'uchta tizim turini farqlash hamda har qanday invertor uchun stringdagi '
                         'maksimal va minimal panellar sonini xatosiz hisoblash.\n'
                         '\n'
                         '## 5.1. Invertor — quyosh stansiyasining «miyasi»\n'
                         '\n'
                         'Quyosh panellari doimiy tok (DC) ishlab chiqaradi, uyimizdagi jihozlar '
                         'va O‘zbekiston elektr tarmog‘i esa o‘zgaruvchan tokda (AC, 220/380 V, 50 '
                         'Hz) ishlaydi. Invertor — bu panellardan kelgan DC tokni toza sinusoidali '
                         'AC tokka aylantirib beruvchi bosh elektron qurilmadir. Zamonaviy '
                         'invertorlarning FIK 97–98,8 % ga yetadi va ular quyidagi 4 ta vazifani '
                         'bir vaqtda bajaradi:\n'
                         '\n'
                         '1. DC → AC o‘zgartirish va tarmoq bilan sinxronlash (kuchlanish, '
                         'chastota 50 Hz va faza\n'
                         '\n'
                         'bo‘yicha).\n'
                         '\n'
                         '2. MPPT (Maximum Power Point Tracking): Har soniyada panellarning '
                         'maksimal quvvat nuqtasini\n'
                         '\n'
                         'qidirib topish (ko‘p invertorlarda 2 dan 12 tagacha mustaqil MPPT '
                         'kirishi bo‘ladi).\n'
                         '\n'
                         '3. Xavfsizlik va himoya: Tarmoqda elektr o‘chganda avariya oldini olish '
                         'uchun anti-islanding\n'
                         '\n'
                         '(tarmoqqa tok bermaslik), izolyatsiya nazorati va ortiqcha kuchlanishdan '
                         'himoya.\n'
                         '\n'
                         '4. Monitoring: Wi-Fi / 4G orqali telefonda (FusionSolar, Solarman, '
                         'iSolarCloud) kunlik generatsiyani\n'
                         '\n'
                         'kuzatish.\n'
                         '\n'
                         '![5.1-rasm. On-Grid va Gibrid FES tizimi arxitekturasi (MPPT string + '
                         'Invertor + BESS)](/lessons/solar/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. FES tizimlarining uchta asosiy turi\n'
                         '\n'
                         'Tizim turi Asosiy tarkibi Elektr o‘chganda nima bo‘ladi? Qayerda '
                         'qo‘llaniladi? On-Grid (Tarmoqqa ulangan) Panellar + Tarmoq invertori + '
                         'Ikki tomonlama hisoblagich Xavfsizlik uchun o‘chadi (akkumulyator yo‘q) '
                         'Eng arzon va tez o‘zini oqlaydigan — shahar uylari, zavodlar, «Quyoshli '
                         'xonadon» Off-Grid (Avtonom) Panellar + Avtonom invertor + '
                         'Akkumulyatorlar Tarmoqqa umuman ulanmaydi, doim akkumulyatordan ishlaydi '
                         'Elektr liniyasi yetib bormagan cho‘l, ferma, dala hovli, baza Gibrid '
                         '(Hybrid) Panellar + Gibrid invertor + LiFePO4 BESS + Tarmoq 10–20 '
                         'millisekundda avtomatik akkumulyatorga o‘tadi (UPS kabi) Elektr tez-tez '
                         'o‘chadigan hududlar, klinika, ofis va zamonaviy uylar\n'
                         '\n'
                         'PV Stringlar DC (400–850 V) Gibrid Invertor MPPT + DC/AC + BMS ↔ BESS '
                         '(48 V / HV) Bino yuklamasi (AC) Ikki tomonlama hisoblagich ↔ HET '
                         'tarmog‘i\n'
                         '\n'
                         '## 5.3. Stringdagi panellar soni va DC/AC nisbati\n'
                         '\n'
                         'Panellarni ketma-ket ulaganda kuchlanish qo‘shiladi, tok esa o‘zgarmaydi '
                         '— bu zanjir string deyiladi. Kenjayev (12-mavzu) va PVsyst qoidalariga '
                         'ko‘ra, string loyihalashda 3 ta oltin qoidaga qat’iy amal qilinadi:\n'
                         '\n'
                         '1. Maksimal panellar soni (Nmax): Eng sovuq qishki tongda (−15 °C) '
                         'stringning umumiy salt yurish\n'
                         '\n'
                         'kuchlanishi invertorning ruxsat etilgan maksimal DC kuchlanishidan '
                         '(Vmax_inv, masalan 1000 V yoki 1100 V) oshmasligi shart!\n'
                         '\n'
                         '2. DC/AC nisbati (Overloading): Panellar jami DC quvvati invertor AC '
                         'quvvatidan odatda 115–130\n'
                         '\n'
                         '% (maksimal 150 %) katta olinadi, chunki panellar O‘zbekiston issig‘ida '
                         'kamdan-kam hollarda 100 % STC quvvatiga chiqadi.\n'
                         '\n'
                         '3. MPPT muvozanati: Bitta MPPT kirishiga parallel ulanadigan stringlarda '
                         'panellar soni bir xil va bir\n'
                         '\n'
                         'xil qiyalikda bo‘lishi shart (farq 5 % dan oshmasligi kerak).\n'
                         '\n'
                         '### 5.1-formula. Stringdagi maksimal va minimal panellar soni\n'
                         '\n'
                         '𝑁max = ⌊ 𝑉max_inv 𝑉𝑜𝑐( 𝑇min ) ⌋ 𝑁min = ⌈𝑉MPPT_min 𝑉𝑚𝑝( 𝑇max ) ⌉ bu '
                         'yerda: Vmax_inv — invertorning maksimal DC kirish kuchlanishi (V); '
                         'Voc(Tmin) — qishki sovuqdagi bitta panel kuchlanishi (V); VMPPT_min — '
                         'invertor MPPT quyi chegarasi (V); Vmp(Tmax) — yozgi issiqdagi (+65 °C) '
                         'ishchi kuchlanish (V).\n'
                         '\n'
                         '## 5.1-amaliy masala. 50 kW invertor uchun stringdagi maksimal panellar '
                         'soni\n'
                         '\n'
                         '> **Sharti:** 50 kW uch fazali invertorning Vmax_inv = 1100 V, MPPT '
                         'diapazoni 200–1000 V. 2-darsdagi 550 Wp panel ishlatilmoqda: qishda (−15 '
                         '°C) Voc = 55,41 V; yozda (+65 °C) Vmp = 37,1 V. Bitta stringga nechta '
                         'panel ulash mumkin? Yechish:\n'
                         '>\n'
                         '> 1. Maksimal soni (pastga yaxlitlanadi): Nmax = ⌊1100 / 55,41⌋ = '
                         '⌊19,85⌋ = 19 ta panel.\n'
                         '>\n'
                         '> 2. Minimal soni (yuqoriga yaxlitlanadi): Nmin = ⌈200 / 37,1⌉ = ⌈5,39⌉ '
                         '= 6 ta panel.\n'
                         '>\n'
                         '> 3. Optimal ish nuqtasi (invertorning nominal 600–650 V kuchlanishi '
                         'atrofida): 650 / 41,8 ≈ 15–16\n'
                         '>\n'
                         '> ta panel har bir stringda!\n'
                         '\n'
                         '## 5.2-amaliy masala. 20 kW invertor uchun DC/AC nisbatini tekshirish\n'
                         '\n'
                         '> **Sharti:** 20 kW uch fazali invertorga 42 ta 585 Wp panel (2 ta MPPT '
                         '× 21 ta? Yo‘q — 14 tadan 3 ta string!) ulandi. DC/AC nisbatini toping. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Jami DC quvvat: 42 · 585 W = 24 570 W = 24,57 kWp.\n'
                         '>\n'
                         '> 2. DC/AC nisbati: 24,57 / 20,0 = 1,23 (123 %) — me’yoriy 120–130 % '
                         'ichida, juda optimal!\n'
                         '\n'
                         '## 5-dars bo‘yicha esda tuting\n'
                         '\n'
                         'On-Grid — eng tejamkor, Off-Grid — tarmoqsiz joylar uchun, Gibrid — '
                         'elektr uzilishlaridan himoyalangan universal tizim. Stringdagi Nmax doim '
                         'qishki sovuq (Tmin) bo‘yicha, Nmin esa yozgi issiq (Tmax) bo‘yicha '
                         'hisoblanadi. O‘zbekistonda maqbul DC/AC nisbati 120–130 % ni tashkil '
                         'etadi; bitta MPPT dagi parallel stringlar bir xil bo‘lishi shart. O‘zini '
                         'tekshirish savollari:\n'
                         '\n'
                         '1. Nega On-Grid invertor tarmoqda elektr o‘chganda avtomatik to‘xtaydi?\n'
                         '\n'
                         '2. Agar string kuchlanishi qishda invertorning Vmax_inv chegarasidan '
                         'oshsa nima sodir bo‘ladi?\n'
                         '\n'
                         '3. Bitta MPPT kirishiga 10 ta panelli va 14 ta panelli ikki stringni '
                         'parallel ulash mumkinmi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'N_{\\max} \\le \\left\\lfloor '
                         '\\frac{V_{\\max,\\text{inv}}}{V_{oc}(T_{\\min})} \\right\\rfloor, '
                         '\\qquad \\frac{P_{\\text{DC}}}{P_{\\text{AC}}} = 1{,}10 \\dots 1{,}25\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '15–17-sahifalar.*'},
  'quiz_data': [{'id': 's5_q1',
                 'question_i18n': {'uz': 'On-Grid (tarmoqqa ulangan) invertor shahar tarmog‘ida '
                                         'elektr o‘chganda nima uchun avtomatik to‘xtaydi?',
                                   'ru': 'Почему сетевой инвертор On-Grid автоматически '
                                         'отключается при пропадании электричества в сети?',
                                   'en': 'Why does an On-Grid inverter automatically shut down '
                                         'during a grid power outage?'},
                 'options_i18n': {'uz': ['Akkumulyator qizib ketgani uchun',
                                         'Tarmoqda ishlayotgan elektrchilarni tok urmasligi uchun '
                                         '(anti-islanding himoyasi)',
                                         'Panellar quyoshni ko‘rmay qolgani uchun',
                                         'Chastota 100 Hz ga chiqqani uchun'],
                                  'ru': ['Из-за перегрева аккумулятора',
                                         'Для безопасности ремонтного персонала в сети (защита '
                                         'anti-islanding)',
                                         'Панели не видят солнце',
                                         'Частота растёт до 100 Гц'],
                                  'en': ['Battery overheating',
                                         'To protect utility lineworkers from backfeeding '
                                         '(anti-islanding protection)',
                                         'Panels stop seeing sunlight',
                                         'Frequency jumps to 100 Hz']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Anti-islanding himoyasi tarmoqda ta’mirlash olib '
                                            'borayotgan xodimlarni tok urishidan himoya qiladi.',
                                      'ru': 'Защита anti-islanding предотвращает подачу напряжения '
                                            'в обесточенную сеть, защищая персонал.',
                                      'en': 'Anti-islanding stops exporting power to a dead grid '
                                            'so utility workers are not electrocuted.'}},
                {'id': 's5_q2',
                 'question_i18n': {'uz': 'Stringdagi maksimal panellar soni (N_max) qaysi harorat '
                                         'sharoiti bo‘yicha hisoblanadi?',
                                   'ru': 'Для какого температурного режима рассчитывается '
                                         'максимальное число панелей в стринге (N_max)?',
                                   'en': 'At which temperature condition must the maximum number '
                                         'of panels per string (N_max) be calculated?'},
                 'options_i18n': {'uz': ['Yozgi issiq (+65 °C)',
                                         'Standart (25 °C)',
                                         'Eng sovuq qishki tong (T_min, masalan −15 °C)',
                                         'Harorat hisobga olinmaydi'],
                                  'ru': ['Летняя жара (+65 °C)',
                                         'Стандарт (25 °C)',
                                         'Самое холодное зимнее утро (T_min, например −15 °C)',
                                         'Температура не учитывается'],
                                  'en': ['Summer peak (+65 °C)',
                                         'Standard (25 °C)',
                                         'Coldest winter morning (T_min, e.g. −15 °C)',
                                         'Temperature is ignored']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Qishki sovuqda Voc eng yuqori qiymatga chiqadi, '
                                            'shuning uchun N_max doim T_min bo‘yicha pastga '
                                            'yaxlitlanadi.',
                                      'ru': 'На морозе напряжение Voc максимально, поэтому N_max '
                                            'всегда считают при T_min с округлением вниз.',
                                      'en': 'Cold temperatures raise Voc to its highest value, so '
                                            'N_max is always floored at T_min.'}},
                {'id': 's5_q3',
                 'question_i18n': {'uz': 'V_max_inv = 1100 V bo‘lgan invertorga qishda Voc(−15 °C) '
                                         '= 55,41 V beruvchi panellardan bitta stringga maksimal '
                                         'nechta ulash mumkin?',
                                   'ru': 'Сколько панелей (Voc(−15 °C) = 55,41 В) максимум можно '
                                         'соединить в один стринг для инвертора 1100 В?',
                                   'en': 'For a 1100 V max DC inverter and panels with Voc(−15 °C) '
                                         '= 55.41 V, what is N_max per string?'},
                 'options_i18n': {'uz': ['18 ta', '19 ta', '20 ta', '22 ta'],
                                  'ru': ['18 шт', '19 шт', '20 шт', '22 шт'],
                                  'en': ['18', '19', '20', '22']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '1100 / 55,41 = 19,85 → pastga yaxlitlanganda maksimal '
                                            '19 ta panel (20 ta bo‘lsa 1108 V > 1100 V).',
                                      'ru': '1100 / 55,41 = 19,85 → округляем вниз: максимум 19 '
                                            'панелей.',
                                      'en': '1100 / 55.41 = 19.85 → floored to 19 panels (20 would '
                                            'exceed 1100 V).'}},
                {'id': 's5_q4',
                 'question_i18n': {'uz': 'O‘zbekiston iqlimida FES loyihalashda optimal DC/AC '
                                         'nisbati (overloading) odatda necha foiz olinadi?',
                                   'ru': 'Какое соотношение DC/AC (перегрузка инвертора) считается '
                                         'оптимальным в условиях Узбекистана?',
                                   'en': 'What DC/AC overloading ratio is typically optimal for PV '
                                         'systems in Uzbekistan?'},
                 'options_i18n': {'uz': ['70–80%', '90–100%', '115–130%', '180–200%'],
                                  'ru': ['70–80%', '90–100%', '115–130%', '180–200%'],
                                  'en': ['70–80%', '90–100%', '115–130%', '180–200%']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Issiq iqlimda panellar kamdan-kam 100% STC quvvatga '
                                            'chiqqani uchun DC/AC = 115–130% optimal hisoblanadi.',
                                      'ru': 'В жарком климате панели редко достигают 100% STC, '
                                            'поэтому оптимально DC/AC = 115–130%.',
                                      'en': 'Because hot climates rarely reach 100% STC output, a '
                                            '115–130% DC/AC ratio maximizes inverter '
                                            'utilization.'}},
                {'id': 's5_q5',
                 'question_i18n': {'uz': 'Gibrid invertor tarmoqda elektr o‘chganda akkumulyatorga '
                                         '(UPS rejimi) qancha vaqtda avtomatik o‘tadi?',
                                   'ru': 'За какое время гибридный инвертор автоматически '
                                         'переключается на аккумулятор (режим UPS) при отключении '
                                         'сети?',
                                   'en': 'How fast does a hybrid inverter automatically switch to '
                                         'battery backup (UPS mode) during a grid outage?'},
                 'options_i18n': {'uz': ['10–20 millisekundda',
                                         '5–10 soniyada',
                                         '1 daqiqada',
                                         'Faqat qo‘lda o‘tkaziladi'],
                                  'ru': ['За 10–20 миллисекунд',
                                         'За 5–10 секунд',
                                         'За 1 минуту',
                                         'Только вручную'],
                                  'en': ['10–20 milliseconds',
                                         '5–10 seconds',
                                         '1 minute',
                                         'Manual switchover only']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Gibrid invertor 10–20 ms ichida akkumulyatorga o‘tib, '
                                            'kompyuter va tibbiy jihozlarni uzluksiz ta’minlaydi.',
                                      'ru': 'Гибридный инвертор переключается за 10–20 мс, '
                                            'обеспечивая бесперебойное питание как ИБП.',
                                      'en': 'Hybrid inverters switch in 10–20 ms, keeping '
                                            'sensitive loads running seamlessly like a UPS.'}}]},
 {'order_index': 6,
  'title_i18n': {'uz': '6-dars. Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari',
                 'ru': 'Урок 6. Аккумуляторы и основы систем накопления энергии (BESS)',
                 'en': 'Lesson 6. Batteries and BESS (Battery Energy Storage Systems) '
                       'Fundamentals'},
  'content_i18n': {'uz': 'Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari Dars '
                         'maqsadi: GEL/AGM va LiFePO4 akkumulyatorlari farqini, DOD, C-rate, BMS '
                         'va 4S arxitekturasini tushunish hamda xonadon yoki sanoat obyekti uchun '
                         'zarur akkumulyator sig‘imini hisoblash.\n'
                         '\n'
                         '## 6.1. Nega akkumulyator (BESS) kerak?\n'
                         '\n'
                         '**Quyosh faqat kunduzi (soat 08:**00–17:00) elektr beradi, uylarda va '
                         'korxonalarda esa asosiy iste’mol ko‘pincha kechqurun (soat 18:00–23:00) '
                         'yuz beradi. BESS (Battery Energy Storage System) kunduzi ishlab '
                         'chiqarilgan ortiqcha elektrni kimyoviy energiya shaklida saqlab, kechasi '
                         'yoki elektr o‘chgan paytda qayta beradi. Bundan tashqari, O‘zbekistonda '
                         'O‘RQ-1014 qonuniga ko‘ra, quyosh stansiyasining kamida 25 % quvvatiga '
                         'teng BESS o‘rnatgan korxonalarga 10 yilgacha mol-mulk va yer solig‘idan '
                         'imtiyoz beriladi!\n'
                         '\n'
                         '![6.1-rasm. Akkumulyator texnologiyalari va BESS energiya saqlash tizimi '
                         'xarakteristikasi](/lessons/solar/dars06_rasm01.png)\n'
                         '\n'
                         '## 6.2. GEL/AGM va LiFePO4 (LFP) taqqoslovi\n'
                         '\n'
                         'Z. T. Kenjayev (11-mavzu: Akkumulyatorlar, BESS, 2026) va A. I. '
                         'Anarbayev (2015) qo‘llanmalaridan ko‘rinadiki, bugungi kunda eski '
                         'qo‘rg‘oshin-kislotali (AGM/GEL) batareyalardan zamonaviy '
                         'litiy-temir-fosfat (LiFePO4 / LFP) batareyalariga to‘liq o‘tilmoqda:\n'
                         '\n'
                         '(DOD). Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) '
                         'Xizmat sikllari soni 500 – 1 200 sikl (2–4 yil) 5 000 – 6 500+ sikl '
                         '(10–15 yil)\n'
                         '\n'
                         'Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) '
                         'Razryad chuqurligi (DOD) 50–60 % (chuqur tushsa tez buziladi) 80–90 % '
                         '(foydali sig‘imi ancha katta) Zaryad-razryad FIK (η) 80–85 % 95 % Zaryad '
                         'tezligi (C- rate) Sekin (0,1C–0,2C; 6–10 soat) Tez (0,5C–1C; 1–2 soatda '
                         'to‘ladi) Boshqaruv va xavfsizlik BMS yo‘q, balanslash qiyin Ichki BMS '
                         '(CAN/RS485), yong‘inga eng chidamli litiy turi\n'
                         '\n'
                         '## 6.3. Asosiy atamalar: DOD, C-rate, LV vs HV va 4S arxitektura\n'
                         '\n'
                         '**DOD (Depth of Discharge):** Akkumulyator zaryadining necha foizini '
                         'xavfsiz ishlatish mumkinligi (LiFePO4 uchun 80–90 %). C-rate '
                         '(zaryad/razryad tezligi): 100 Ah batareya uchun 0,5C = 50 A (2 soatda '
                         'to‘ladi/bo‘shaydi), 1C = 100 A (1 soatda). Past kuchlanishli (LV — 48 V '
                         '/ 51,2 V) va Yuqori kuchlanishli (HV — 160–800 V): Uy-joy gibrid '
                         'tizimlarida (5–15 kW) odatda xavfsiz 48 V (51,2 V) LiFePO4 modullari '
                         'ishlatiladi. Sanoat va konteynerli BESS (100 kWh – 10 MWh) tizimlarida '
                         'esa kabel kesimini va issiqlik yo‘qotishini kamaytirish uchun HV (yuqori '
                         'kuchlanishli) stoykalar va 4S arxitektura (BMU/BCU → PCS → EMSU → '
                         'EMS/Cloud) qo‘llaniladi.\n'
                         '\n'
                         '## 6.4. Akkumulyator sig‘imi va himoya avtomatini hisoblash\n'
                         '\n'
                         '### 6.1-formula. Kerakli akkumulyator sig‘imi (Ah va kVt·soat) va LV '
                         'avtomat toki\n'
                         '\n'
                         '𝐶kerakli = 𝐸tungi 𝑈· DOD · 𝜂 𝐼avt = 1,25 · 𝑃max 𝑈 bu yerda: Etungi — '
                         'akkumulyatordan talab qilinadigan energiya (W·soat); U — tizim '
                         'kuchlanishi (masalan, 48 V yoki 51,2 V); DOD — razryad chuqurligi '
                         '(0,80–0,90); η — invertor va batareya umumiy FIK (0,90–0,95); Iavt — DC '
                         'himoya avtomati nominal toki (A). LiFePO4 sozlashda muhim amaliy qoida '
                         '(Kenjayev, 11-mavzu) Deye, Auxsol va boshqa gibrid invertorlarni LiFePO4 '
                         'batareyaga ulaganda albatta BMS aloqa kabelini (CAN/RS485) ulang va eski '
                         'qo‘rg‘oshin batareyalariga xos bo‘lgan Float Charge / Equalization '
                         'rejimlarini o‘chirib qo‘ying — aks holda litiy yacheykalarining xizmat '
                         'muddati qisqaradi.\n'
                         '\n'
                         '## 6.1-amaliy masala. Xonadon uchun LiFePO4 BESS sig‘imini hisoblash\n'
                         '\n'
                         '> **Sharti:** Xonadon tungi vaqtda (18:00–07:00) Etungi = 12 kVt·soat '
                         '(12 000 W·soat) elektr energiyasi sarflaydi. Tizim kuchlanishi U = 51,2 '
                         'V (LiFePO4, DOD = 0,85, umumiy η = 0,92). Kerakli batareya sig‘imini (Ah '
                         'va kVt·soat) hamda standart 5,12 kVt·soat (100 Ah) modullar sonini '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. Amper-soat sig‘imi (6.1-formula):\n'
                         '>\n'
                         '> C = 12 000 / (51,2 · 0,85 · 0,92) = 12 000 / 40,04 ≈ 300 Ah.\n'
                         '>\n'
                         '> 2. Nominal energiya sig‘imi: 300 Ah · 51,2 V = 15 360 W·soat = 15,36 '
                         'kVt·soat.\n'
                         '>\n'
                         '> 3. Standart 5,12 kVt·soat (100 Ah) modullar soni: 300 / 100 = 3 ta '
                         'modul (parallel ulanadi).\n'
                         '\n'
                         '## 6.2-amaliy masala. 48 V tizimda DC avtomat va kabel tokini aniqlash\n'
                         '\n'
                         '> **Sharti:** 5 kW quvvatli gibrid invertor 48 V akkumulyator bankiga '
                         'ulangan. Maksimal razryad tokini va DC avtomat nominalini hisoblang. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Maksimal ishchi tok: Imax = 5 000 W / 48 V = 104,2 A.\n'
                         '>\n'
                         '> 2. Himoya avtomati (1,25 zaxira koeffitsiyenti bilan): Iavt = 1,25 · '
                         '104,2 = 130,2 A → standart\n'
                         '>\n'
                         '> 125 A yoki 160 A DC MCCB tanlanadi (kabel kesimi kamida 35 mm² mis!).\n'
                         '\n'
                         '## 6-dars bo‘yicha esda tuting\n'
                         '\n'
                         'LiFePO4 batareyasi 6000+ sikl, 80–90 % DOD, 95 % FIK va BMS himoyasi '
                         'bilan GEL/AGM dan har tomonlama ustun. Akkumulyator sig‘imi C = E / (U · '
                         'DOD · η) formulasidan, DC avtomat esa 1,25 · Imax qoidasidan topiladi. '
                         '48 V tizimlarda tok juda katta (100–200 A) bo‘lgani uchun qalin mis '
                         'kabellar va sifatli DC MCCB avtomat shart. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. 10 kVt·soat nominal LiFePO4 (DOD 85 %) va 10 kVt·soat GEL (DOD 50 %) '
                         'batareyalardan qancha real\n'
                         '\n'
                         'energiya olish mumkin?\n'
                         '\n'
                         '2. Nega yirik (MW darajadagi) BESS tizimlari 48 V emas, balki 800–1500 V '
                         '(HV) kuchlanishda quriladi?\n'
                         '\n'
                         '3. BMS (Battery Management System) batareyani qaysi xavflardan himoya '
                         'qiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'E_{\\text{BESS}} = \\frac{E_{\\text{yuk}} \\cdot n_{\\text{avt}}}{DoD '
                         '\\cdot \\eta_{\\text{bat}} \\cdot \\eta_{\\text{inv}}}, \\qquad '
                         'C_{\\text{Ah}} = \\frac{E_{\\text{BESS}} \\cdot 1000}{U_{\\text{bat}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '18–20-sahifalar.*',
                   'ru': 'Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari Dars '
                         'maqsadi: GEL/AGM va LiFePO4 akkumulyatorlari farqini, DOD, C-rate, BMS '
                         'va 4S arxitekturasini tushunish hamda xonadon yoki sanoat obyekti uchun '
                         'zarur akkumulyator sig‘imini hisoblash.\n'
                         '\n'
                         '## 6.1. Nega akkumulyator (BESS) kerak?\n'
                         '\n'
                         '**Quyosh faqat kunduzi (soat 08:**00–17:00) elektr beradi, uylarda va '
                         'korxonalarda esa asosiy iste’mol ko‘pincha kechqurun (soat 18:00–23:00) '
                         'yuz beradi. BESS (Battery Energy Storage System) kunduzi ishlab '
                         'chiqarilgan ortiqcha elektrni kimyoviy energiya shaklida saqlab, kechasi '
                         'yoki elektr o‘chgan paytda qayta beradi. Bundan tashqari, O‘zbekistonda '
                         'O‘RQ-1014 qonuniga ko‘ra, quyosh stansiyasining kamida 25 % quvvatiga '
                         'teng BESS o‘rnatgan korxonalarga 10 yilgacha mol-mulk va yer solig‘idan '
                         'imtiyoz beriladi!\n'
                         '\n'
                         '![6.1-rasm. Akkumulyator texnologiyalari va BESS energiya saqlash tizimi '
                         'xarakteristikasi](/lessons/solar/dars06_rasm01.png)\n'
                         '\n'
                         '## 6.2. GEL/AGM va LiFePO4 (LFP) taqqoslovi\n'
                         '\n'
                         'Z. T. Kenjayev (11-mavzu: Akkumulyatorlar, BESS, 2026) va A. I. '
                         'Anarbayev (2015) qo‘llanmalaridan ko‘rinadiki, bugungi kunda eski '
                         'qo‘rg‘oshin-kislotali (AGM/GEL) batareyalardan zamonaviy '
                         'litiy-temir-fosfat (LiFePO4 / LFP) batareyalariga to‘liq o‘tilmoqda:\n'
                         '\n'
                         '(DOD). Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) '
                         'Xizmat sikllari soni 500 – 1 200 sikl (2–4 yil) 5 000 – 6 500+ sikl '
                         '(10–15 yil)\n'
                         '\n'
                         'Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) '
                         'Razryad chuqurligi (DOD) 50–60 % (chuqur tushsa tez buziladi) 80–90 % '
                         '(foydali sig‘imi ancha katta) Zaryad-razryad FIK (η) 80–85 % 95 % Zaryad '
                         'tezligi (C- rate) Sekin (0,1C–0,2C; 6–10 soat) Tez (0,5C–1C; 1–2 soatda '
                         'to‘ladi) Boshqaruv va xavfsizlik BMS yo‘q, balanslash qiyin Ichki BMS '
                         '(CAN/RS485), yong‘inga eng chidamli litiy turi\n'
                         '\n'
                         '## 6.3. Asosiy atamalar: DOD, C-rate, LV vs HV va 4S arxitektura\n'
                         '\n'
                         '**DOD (Depth of Discharge):** Akkumulyator zaryadining necha foizini '
                         'xavfsiz ishlatish mumkinligi (LiFePO4 uchun 80–90 %). C-rate '
                         '(zaryad/razryad tezligi): 100 Ah batareya uchun 0,5C = 50 A (2 soatda '
                         'to‘ladi/bo‘shaydi), 1C = 100 A (1 soatda). Past kuchlanishli (LV — 48 V '
                         '/ 51,2 V) va Yuqori kuchlanishli (HV — 160–800 V): Uy-joy gibrid '
                         'tizimlarida (5–15 kW) odatda xavfsiz 48 V (51,2 V) LiFePO4 modullari '
                         'ishlatiladi. Sanoat va konteynerli BESS (100 kWh – 10 MWh) tizimlarida '
                         'esa kabel kesimini va issiqlik yo‘qotishini kamaytirish uchun HV (yuqori '
                         'kuchlanishli) stoykalar va 4S arxitektura (BMU/BCU → PCS → EMSU → '
                         'EMS/Cloud) qo‘llaniladi.\n'
                         '\n'
                         '## 6.4. Akkumulyator sig‘imi va himoya avtomatini hisoblash\n'
                         '\n'
                         '### 6.1-formula. Kerakli akkumulyator sig‘imi (Ah va kVt·soat) va LV '
                         'avtomat toki\n'
                         '\n'
                         '𝐶kerakli = 𝐸tungi 𝑈· DOD · 𝜂 𝐼avt = 1,25 · 𝑃max 𝑈 bu yerda: Etungi — '
                         'akkumulyatordan talab qilinadigan energiya (W·soat); U — tizim '
                         'kuchlanishi (masalan, 48 V yoki 51,2 V); DOD — razryad chuqurligi '
                         '(0,80–0,90); η — invertor va batareya umumiy FIK (0,90–0,95); Iavt — DC '
                         'himoya avtomati nominal toki (A). LiFePO4 sozlashda muhim amaliy qoida '
                         '(Kenjayev, 11-mavzu) Deye, Auxsol va boshqa gibrid invertorlarni LiFePO4 '
                         'batareyaga ulaganda albatta BMS aloqa kabelini (CAN/RS485) ulang va eski '
                         'qo‘rg‘oshin batareyalariga xos bo‘lgan Float Charge / Equalization '
                         'rejimlarini o‘chirib qo‘ying — aks holda litiy yacheykalarining xizmat '
                         'muddati qisqaradi.\n'
                         '\n'
                         '## 6.1-amaliy masala. Xonadon uchun LiFePO4 BESS sig‘imini hisoblash\n'
                         '\n'
                         '> **Sharti:** Xonadon tungi vaqtda (18:00–07:00) Etungi = 12 kVt·soat '
                         '(12 000 W·soat) elektr energiyasi sarflaydi. Tizim kuchlanishi U = 51,2 '
                         'V (LiFePO4, DOD = 0,85, umumiy η = 0,92). Kerakli batareya sig‘imini (Ah '
                         'va kVt·soat) hamda standart 5,12 kVt·soat (100 Ah) modullar sonini '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. Amper-soat sig‘imi (6.1-formula):\n'
                         '>\n'
                         '> C = 12 000 / (51,2 · 0,85 · 0,92) = 12 000 / 40,04 ≈ 300 Ah.\n'
                         '>\n'
                         '> 2. Nominal energiya sig‘imi: 300 Ah · 51,2 V = 15 360 W·soat = 15,36 '
                         'kVt·soat.\n'
                         '>\n'
                         '> 3. Standart 5,12 kVt·soat (100 Ah) modullar soni: 300 / 100 = 3 ta '
                         'modul (parallel ulanadi).\n'
                         '\n'
                         '## 6.2-amaliy masala. 48 V tizimda DC avtomat va kabel tokini aniqlash\n'
                         '\n'
                         '> **Sharti:** 5 kW quvvatli gibrid invertor 48 V akkumulyator bankiga '
                         'ulangan. Maksimal razryad tokini va DC avtomat nominalini hisoblang. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Maksimal ishchi tok: Imax = 5 000 W / 48 V = 104,2 A.\n'
                         '>\n'
                         '> 2. Himoya avtomati (1,25 zaxira koeffitsiyenti bilan): Iavt = 1,25 · '
                         '104,2 = 130,2 A → standart\n'
                         '>\n'
                         '> 125 A yoki 160 A DC MCCB tanlanadi (kabel kesimi kamida 35 mm² mis!).\n'
                         '\n'
                         '## 6-dars bo‘yicha esda tuting\n'
                         '\n'
                         'LiFePO4 batareyasi 6000+ sikl, 80–90 % DOD, 95 % FIK va BMS himoyasi '
                         'bilan GEL/AGM dan har tomonlama ustun. Akkumulyator sig‘imi C = E / (U · '
                         'DOD · η) formulasidan, DC avtomat esa 1,25 · Imax qoidasidan topiladi. '
                         '48 V tizimlarda tok juda katta (100–200 A) bo‘lgani uchun qalin mis '
                         'kabellar va sifatli DC MCCB avtomat shart. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. 10 kVt·soat nominal LiFePO4 (DOD 85 %) va 10 kVt·soat GEL (DOD 50 %) '
                         'batareyalardan qancha real\n'
                         '\n'
                         'energiya olish mumkin?\n'
                         '\n'
                         '2. Nega yirik (MW darajadagi) BESS tizimlari 48 V emas, balki 800–1500 V '
                         '(HV) kuchlanishda quriladi?\n'
                         '\n'
                         '3. BMS (Battery Management System) batareyani qaysi xavflardan himoya '
                         'qiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'E_{\\text{BESS}} = \\frac{E_{\\text{yuk}} \\cdot n_{\\text{avt}}}{DoD '
                         '\\cdot \\eta_{\\text{bat}} \\cdot \\eta_{\\text{inv}}}, \\qquad '
                         'C_{\\text{Ah}} = \\frac{E_{\\text{BESS}} \\cdot 1000}{U_{\\text{bat}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '18–20-sahifalar.*',
                   'en': 'Akkumulyatorlar va BESS (energiya saqlash tizimlari) asoslari Dars '
                         'maqsadi: GEL/AGM va LiFePO4 akkumulyatorlari farqini, DOD, C-rate, BMS '
                         'va 4S arxitekturasini tushunish hamda xonadon yoki sanoat obyekti uchun '
                         'zarur akkumulyator sig‘imini hisoblash.\n'
                         '\n'
                         '## 6.1. Nega akkumulyator (BESS) kerak?\n'
                         '\n'
                         '**Quyosh faqat kunduzi (soat 08:**00–17:00) elektr beradi, uylarda va '
                         'korxonalarda esa asosiy iste’mol ko‘pincha kechqurun (soat 18:00–23:00) '
                         'yuz beradi. BESS (Battery Energy Storage System) kunduzi ishlab '
                         'chiqarilgan ortiqcha elektrni kimyoviy energiya shaklida saqlab, kechasi '
                         'yoki elektr o‘chgan paytda qayta beradi. Bundan tashqari, O‘zbekistonda '
                         'O‘RQ-1014 qonuniga ko‘ra, quyosh stansiyasining kamida 25 % quvvatiga '
                         'teng BESS o‘rnatgan korxonalarga 10 yilgacha mol-mulk va yer solig‘idan '
                         'imtiyoz beriladi!\n'
                         '\n'
                         '![6.1-rasm. Akkumulyator texnologiyalari va BESS energiya saqlash tizimi '
                         'xarakteristikasi](/lessons/solar/dars06_rasm01.png)\n'
                         '\n'
                         '## 6.2. GEL/AGM va LiFePO4 (LFP) taqqoslovi\n'
                         '\n'
                         'Z. T. Kenjayev (11-mavzu: Akkumulyatorlar, BESS, 2026) va A. I. '
                         'Anarbayev (2015) qo‘llanmalaridan ko‘rinadiki, bugungi kunda eski '
                         'qo‘rg‘oshin-kislotali (AGM/GEL) batareyalardan zamonaviy '
                         'litiy-temir-fosfat (LiFePO4 / LFP) batareyalariga to‘liq o‘tilmoqda:\n'
                         '\n'
                         '(DOD). Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) '
                         'Xizmat sikllari soni 500 – 1 200 sikl (2–4 yil) 5 000 – 6 500+ sikl '
                         '(10–15 yil)\n'
                         '\n'
                         'Parametr GEL / AGM (qo‘rg‘oshinli) LiFePO4 (LFP — zamonaviy BESS) '
                         'Razryad chuqurligi (DOD) 50–60 % (chuqur tushsa tez buziladi) 80–90 % '
                         '(foydali sig‘imi ancha katta) Zaryad-razryad FIK (η) 80–85 % 95 % Zaryad '
                         'tezligi (C- rate) Sekin (0,1C–0,2C; 6–10 soat) Tez (0,5C–1C; 1–2 soatda '
                         'to‘ladi) Boshqaruv va xavfsizlik BMS yo‘q, balanslash qiyin Ichki BMS '
                         '(CAN/RS485), yong‘inga eng chidamli litiy turi\n'
                         '\n'
                         '## 6.3. Asosiy atamalar: DOD, C-rate, LV vs HV va 4S arxitektura\n'
                         '\n'
                         '**DOD (Depth of Discharge):** Akkumulyator zaryadining necha foizini '
                         'xavfsiz ishlatish mumkinligi (LiFePO4 uchun 80–90 %). C-rate '
                         '(zaryad/razryad tezligi): 100 Ah batareya uchun 0,5C = 50 A (2 soatda '
                         'to‘ladi/bo‘shaydi), 1C = 100 A (1 soatda). Past kuchlanishli (LV — 48 V '
                         '/ 51,2 V) va Yuqori kuchlanishli (HV — 160–800 V): Uy-joy gibrid '
                         'tizimlarida (5–15 kW) odatda xavfsiz 48 V (51,2 V) LiFePO4 modullari '
                         'ishlatiladi. Sanoat va konteynerli BESS (100 kWh – 10 MWh) tizimlarida '
                         'esa kabel kesimini va issiqlik yo‘qotishini kamaytirish uchun HV (yuqori '
                         'kuchlanishli) stoykalar va 4S arxitektura (BMU/BCU → PCS → EMSU → '
                         'EMS/Cloud) qo‘llaniladi.\n'
                         '\n'
                         '## 6.4. Akkumulyator sig‘imi va himoya avtomatini hisoblash\n'
                         '\n'
                         '### 6.1-formula. Kerakli akkumulyator sig‘imi (Ah va kVt·soat) va LV '
                         'avtomat toki\n'
                         '\n'
                         '𝐶kerakli = 𝐸tungi 𝑈· DOD · 𝜂 𝐼avt = 1,25 · 𝑃max 𝑈 bu yerda: Etungi — '
                         'akkumulyatordan talab qilinadigan energiya (W·soat); U — tizim '
                         'kuchlanishi (masalan, 48 V yoki 51,2 V); DOD — razryad chuqurligi '
                         '(0,80–0,90); η — invertor va batareya umumiy FIK (0,90–0,95); Iavt — DC '
                         'himoya avtomati nominal toki (A). LiFePO4 sozlashda muhim amaliy qoida '
                         '(Kenjayev, 11-mavzu) Deye, Auxsol va boshqa gibrid invertorlarni LiFePO4 '
                         'batareyaga ulaganda albatta BMS aloqa kabelini (CAN/RS485) ulang va eski '
                         'qo‘rg‘oshin batareyalariga xos bo‘lgan Float Charge / Equalization '
                         'rejimlarini o‘chirib qo‘ying — aks holda litiy yacheykalarining xizmat '
                         'muddati qisqaradi.\n'
                         '\n'
                         '## 6.1-amaliy masala. Xonadon uchun LiFePO4 BESS sig‘imini hisoblash\n'
                         '\n'
                         '> **Sharti:** Xonadon tungi vaqtda (18:00–07:00) Etungi = 12 kVt·soat '
                         '(12 000 W·soat) elektr energiyasi sarflaydi. Tizim kuchlanishi U = 51,2 '
                         'V (LiFePO4, DOD = 0,85, umumiy η = 0,92). Kerakli batareya sig‘imini (Ah '
                         'va kVt·soat) hamda standart 5,12 kVt·soat (100 Ah) modullar sonini '
                         'toping. Yechish:\n'
                         '>\n'
                         '> 1. Amper-soat sig‘imi (6.1-formula):\n'
                         '>\n'
                         '> C = 12 000 / (51,2 · 0,85 · 0,92) = 12 000 / 40,04 ≈ 300 Ah.\n'
                         '>\n'
                         '> 2. Nominal energiya sig‘imi: 300 Ah · 51,2 V = 15 360 W·soat = 15,36 '
                         'kVt·soat.\n'
                         '>\n'
                         '> 3. Standart 5,12 kVt·soat (100 Ah) modullar soni: 300 / 100 = 3 ta '
                         'modul (parallel ulanadi).\n'
                         '\n'
                         '## 6.2-amaliy masala. 48 V tizimda DC avtomat va kabel tokini aniqlash\n'
                         '\n'
                         '> **Sharti:** 5 kW quvvatli gibrid invertor 48 V akkumulyator bankiga '
                         'ulangan. Maksimal razryad tokini va DC avtomat nominalini hisoblang. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Maksimal ishchi tok: Imax = 5 000 W / 48 V = 104,2 A.\n'
                         '>\n'
                         '> 2. Himoya avtomati (1,25 zaxira koeffitsiyenti bilan): Iavt = 1,25 · '
                         '104,2 = 130,2 A → standart\n'
                         '>\n'
                         '> 125 A yoki 160 A DC MCCB tanlanadi (kabel kesimi kamida 35 mm² mis!).\n'
                         '\n'
                         '## 6-dars bo‘yicha esda tuting\n'
                         '\n'
                         'LiFePO4 batareyasi 6000+ sikl, 80–90 % DOD, 95 % FIK va BMS himoyasi '
                         'bilan GEL/AGM dan har tomonlama ustun. Akkumulyator sig‘imi C = E / (U · '
                         'DOD · η) formulasidan, DC avtomat esa 1,25 · Imax qoidasidan topiladi. '
                         '48 V tizimlarda tok juda katta (100–200 A) bo‘lgani uchun qalin mis '
                         'kabellar va sifatli DC MCCB avtomat shart. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. 10 kVt·soat nominal LiFePO4 (DOD 85 %) va 10 kVt·soat GEL (DOD 50 %) '
                         'batareyalardan qancha real\n'
                         '\n'
                         'energiya olish mumkin?\n'
                         '\n'
                         '2. Nega yirik (MW darajadagi) BESS tizimlari 48 V emas, balki 800–1500 V '
                         '(HV) kuchlanishda quriladi?\n'
                         '\n'
                         '3. BMS (Battery Management System) batareyani qaysi xavflardan himoya '
                         'qiladi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'E_{\\text{BESS}} = \\frac{E_{\\text{yuk}} \\cdot n_{\\text{avt}}}{DoD '
                         '\\cdot \\eta_{\\text{bat}} \\cdot \\eta_{\\text{inv}}}, \\qquad '
                         'C_{\\text{Ah}} = \\frac{E_{\\text{BESS}} \\cdot 1000}{U_{\\text{bat}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '18–20-sahifalar.*'},
  'quiz_data': [{'id': 's6_q1',
                 'question_i18n': {'uz': 'Zamonaviy LiFePO4 (LFP) akkumulyatorlarining tavsiya '
                                         'etilgan razryad chuqurligi (DOD) va xizmat sikllari '
                                         'qancha?',
                                   'ru': 'Каковы рекомендуемая глубина разряда (DOD) и ресурс '
                                         'циклов современных батарей LiFePO4?',
                                   'en': 'What are the typical recommended DOD and cycle life of '
                                         'modern LiFePO4 (LFP) batteries?'},
                 'options_i18n': {'uz': ['DOD 50%, 500 sikl',
                                         'DOD 60%, 1 000 sikl',
                                         'DOD 80–90%, 5 000–6 500+ sikl',
                                         'DOD 100%, 200 sikl'],
                                  'ru': ['DOD 50%, 500 циклов',
                                         'DOD 60%, 1 000 циклов',
                                         'DOD 80–90%, 5 000–6 500+ циклов',
                                         'DOD 100%, 200 циклов'],
                                  'en': ['50% DOD, 500 cycles',
                                         '60% DOD, 1,000 cycles',
                                         '80–90% DOD, 5,000–6,500+ cycles',
                                         '100% DOD, 200 cycles']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'LiFePO4 80–90% DOD, 95% FIK va 5 000–6 500+ sikl '
                                            '(10–15 yil) xizmat muddatiga ega.',
                                      'ru': 'LiFePO4 обеспечивает 80–90% DOD, КПД 95% и 5 000–6 '
                                            '500+ циклов (10–15 лет).',
                                      'en': 'LiFePO4 offers 80–90% DOD, 95% efficiency, and '
                                            '5,000–6,500+ cycles (10–15 years).'}},
                {'id': 's6_q2',
                 'question_i18n': {'uz': '100 Ah batareya uchun 0,5C zaryad tezligi qancha tokni '
                                         'va to‘lish vaqtini bildiradi?',
                                   'ru': 'Какому току и времени заряда соответствует скорость 0,5C '
                                         'для батареи 100 А·ч?',
                                   'en': 'For a 100 Ah battery, what current and charge time does '
                                         'a 0.5C rate represent?'},
                 'options_i18n': {'uz': ['50 A, 2 soat',
                                         '100 A, 1 soat',
                                         '10 A, 10 soat',
                                         '200 A, 0,5 soat'],
                                  'ru': ['50 А, 2 часа',
                                         '100 А, 1 час',
                                         '10 А, 10 часов',
                                         '200 А, 0,5 часа'],
                                  'en': ['50 A, 2 hours',
                                         '100 A, 1 hour',
                                         '10 A, 10 hours',
                                         '200 A, 0.5 hours']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '0,5C = 0,5 · 100 Ah = 50 A (2 soatda to‘ladi yoki '
                                            'bo‘shaydi).',
                                      'ru': '0,5C = 0,5 · 100 А·ч = 50 А (полный заряд/разряд за 2 '
                                            'часа).',
                                      'en': '0.5C × 100 Ah = 50 A, taking 2 hours to fully charge '
                                            'or discharge.'}},
                {'id': 's6_q3',
                 'question_i18n': {'uz': 'Gibrid invertorni LiFePO4 batareyaga ulaganda qaysi eski '
                                         'rejimlar qat’iyan o‘chirilishi kerak?',
                                   'ru': 'Какие режимы старых свинцовых батарей необходимо '
                                         'отключить при подключении LiFePO4 к гибридному '
                                         'инвертору?',
                                   'en': 'Which legacy lead-acid charging modes must be disabled '
                                         'when connecting LiFePO4 to a hybrid inverter?'},
                 'options_i18n': {'uz': ['MPPT va Wi-Fi',
                                         'Float Charge va Equalization',
                                         'UPS va Anti-islanding',
                                         'BMS CAN aloqasi'],
                                  'ru': ['MPPT и Wi-Fi',
                                         'Float Charge и Equalization',
                                         'UPS и Anti-islanding',
                                         'Связь BMS CAN'],
                                  'en': ['MPPT and Wi-Fi',
                                         'Float Charge and Equalization',
                                         'UPS and Anti-islanding',
                                         'BMS CAN communication']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Float Charge va Equalization qo‘rg‘oshin '
                                            'batareyalariga xos bo‘lib, LiFePO4 yacheykalarini tez '
                                            'ishdan chiqaradi.',
                                      'ru': 'Float Charge и Equalization предназначены для '
                                            'свинцовых АКБ и сокращают срок службы LiFePO4.',
                                      'en': 'Float Charge and Equalization are for lead-acid '
                                            'batteries and degrade LiFePO4 cells.'}},
                {'id': 's6_q4',
                 'question_i18n': {'uz': '5 kW gibrid invertor 48 V akkumulyatorga ulangan. 1,25 '
                                         'zaxira koeffitsiyenti bilan DC himoya avtomati hisobiy '
                                         'toki qancha?',
                                   'ru': 'Гибридный инвертор 5 кВт подключён к батарее 48 В. Чему '
                                         'равен расчётный ток DC-автомата с коэффициентом 1,25?',
                                   'en': 'A 5 kW hybrid inverter connects to a 48 V battery bank. '
                                         'What is the calculated DC breaker current (1.25 '
                                         'factor)?'},
                 'options_i18n': {'uz': ['62,5 A', '104,2 A', '130,2 A', '250,0 A'],
                                  'ru': ['62,5 А', '104,2 А', '130,2 А', '250,0 А'],
                                  'en': ['62.5 A', '104.2 A', '130.2 A', '250.0 A']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'I_max = 5000 / 48 = 104,2 A; I_avt = 1,25 · 104,2 = '
                                            '130,2 A (standart 125 A yoki 160 A DC MCCB).',
                                      'ru': 'I_max = 5000 / 48 = 104,2 А; I_авт = 1,25 · 104,2 = '
                                            '130,2 А.',
                                      'en': 'I_max = 5000 / 48 = 104.2 A; I_breaker = 1.25 × 104.2 '
                                            '= 130.2 A.'}},
                {'id': 's6_q5',
                 'question_i18n': {'uz': 'Yirik sanoat BESS (100 kWh – 10 MWh) tizimlarida nima '
                                         'uchun 48 V (LV) emas, balki HV (800–1500 V) kuchlanish '
                                         'qo‘llaniladi?',
                                   'ru': 'Почему в промышленных BESS (100 кВт·ч – 10 МВт·ч) '
                                         'используют высокое напряжение HV (800–1500 В), а не 48 '
                                         'В?',
                                   'en': 'Why do utility-scale BESS (100 kWh–10 MWh) use HV '
                                         '(800–1500 V) instead of 48 V?'},
                 'options_i18n': {'uz': ['Faqat arzonroq bo‘lgani uchun',
                                         'Tok kuchini, kabel kesimini va I²R issiqlik yo‘qotishini '
                                         'keskin kamaytirish uchun',
                                         '48 V da LiFePO4 ishlamaydi',
                                         'BMS faqat HV da mavjud'],
                                  'ru': ['Только ради экономии',
                                         'Чтобы резко снизить ток, сечение кабелей и тепловые '
                                         'потери I²R',
                                         'LiFePO4 не работает на 48 В',
                                         'BMS бывает только на HV'],
                                  'en': ['Purely for lower battery cost',
                                         'To drastically reduce current, cable cross-section, and '
                                         'I²R thermal losses',
                                         'LiFePO4 cannot run at 48 V',
                                         'BMS only exists for HV']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Yuqori kuchlanish tokni o‘nlab marta kamaytirib, '
                                            'kabel kesimi va issiqlik yo‘qotishini minimal qiladi.',
                                      'ru': 'Высокое напряжение снижает ток в десятки раз, '
                                            'уменьшая сечение кабелей и потери энергии.',
                                      'en': 'Higher voltage slashes current, minimizing copper '
                                            'cable cross-sections and I²R losses.'}}]},
 {'order_index': 7,
  'title_i18n': {'uz': '7-dars. Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712)',
                 'ru': 'Урок 7. Кабели, электрозащита и заземление (ПУЭ и IEC 60364-7-712)',
                 'en': 'Lesson 7. Solar Cabling, Electrical Protection, and Grounding (PUE & IEC '
                       '60364-7-712)'},
  'content_i18n': {'uz': 'Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712) Dars '
                         'maqsadi: Quyosh kabellarini (DC va AC) kuchlanish tushishi bo‘yicha '
                         'hisoblash, gPV saqlagich, DC/AC avtomat va SPD chaqmoqdan himoyani '
                         'to‘g‘ri tanlash hamda PUE talabi bo‘yicha yerga ulash (R ≤ 4 Ω) '
                         'qoidasini bilish.\n'
                         '\n'
                         '## 7.1. Quyosh kabeli (PV1-F / H1Z2Z2-K) va kuchlanish tushishi\n'
                         '\n'
                         'Quyosh panellaridan invertorgacha tortiladigan doimiy tok (DC) '
                         'liniyasida oddiy maishiy sim ishlatish qat’iyan man etiladi! Faqat '
                         'maxsus IEC 62930 / EN 50618 standartidagi ikki qavatli izolyatsiyali, '
                         'ultrabinafsha nurlarga (UV), −40 °C dan +90 °C haroratga va 1500 V DC ga '
                         'chidamli qalaylangan mis quyosh kabeli (4 mm² yoki 6 mm²) ishlatiladi. '
                         'Kabel kesimini tanlashda ikkita shart tekshiriladi: (1) ruxsat etilgan '
                         'qizish toki va (2) kuchlanish tushishi (ΔU). O‘zbekiston PUE va IEC '
                         '60364-7-712 talablariga ko‘ra, kuchlanish yo‘qotishi DC qismda ≤ 2 % '
                         '(eng yaxshisi ≤ 1 %), AC qismda ≤ 3 % va jami tizimda ≤ 5 % dan '
                         'oshmasligi shart.\n'
                         '\n'
                         '### 7.1-formula. DC kabelda kuchlanish tushishi (ΔU) va minimal kesim '
                         '(S)\n'
                         '\n'
                         'Δ 𝑈= 2 · 𝐿· 𝐼· 𝜌 𝑆 Δ 𝑈% = Δ 𝑈 𝑈DC · 100 % 𝑆≥2 · 𝐿· 𝐼· 𝜌 Δ 𝑈rux bu yerda: '
                         'L — paneldan invertorgacha bir tomonlama masofa (m; «2» koeffitsiyenti '
                         'plyus va minus simlarni hisobga oladi); I — string ishchi toki Imp (A); '
                         'ρ — misning solishtirma qarshiligi (60 °C ishchi haroratda ρCu ≈ 0,020 '
                         'Ω·mm²/m); S — kabel kesimi (mm²).\n'
                         '\n'
                         '![7.1-rasm. FES elektr xavfsizligi, DC/AC himoya va yerga ulash sxemasi '
                         '(PUE / IEC 62548)](/lessons/solar/dars07_rasm01.png)\n'
                         '\n'
                         '## 7.2. DC va AC himoya apparatlari (Nima qayerda turadi?)\n'
                         '\n'
                         'Doimiy tok (DC) o‘zgaruvchan tokdan (AC) farqli ravishda nol nuqtadan '
                         'o‘tmaydi, shuning uchun DC zanjirda elektr yoyi (duga) o‘chmay yonib '
                         'turadi va yong‘in chiqaradi! Shuning uchun DC tomonda hech qachon oddiy '
                         'AC avtomat ishlatib bo‘lmaydi — faqat maxsus yoy o‘chiruvchi kamerali DC '
                         'uzgich va gPV saqlagich qo‘yiladi. PV String + / − (DC) DC Himoya Qutisi '
                         'gPV + DC Uzgich + DC SPD (Type II) Invertor DC → AC AC Himoya Qutisi AC '
                         'Avtomat + RCD + AC SPD Tarmoq Umumiy yerga ulash shinasiga (PE, R ≤ 4 '
                         'Ω)\n'
                         '\n'
                         'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) gPV '
                         'saqlagich IEC 60269-6 1,5 · Isc ≤ In ≤ Imax_fuse (odatda 20 A yoki 25 A, '
                         '1000/1500 V DC)\n'
                         '\n'
                         'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) DC '
                         'SPD (chaqmoq) IEC 61643-31 Uc ≥ 1,15 · Voc(Tmin) (masalan, 1000 V yoki '
                         '1200 V DC, Type II) AC avtomat (MCB/MCCB) IEC 60947-2 In = 1,25 · '
                         'Imax_AC (3-fazali invertor chiqishi uchun) Yerga ulash (PE) PUE / IEC '
                         '60364-5-54 Yerga ulash qarshiligi R ≤ 4 Ω; panellar ramasi va metall '
                         'konstruksiya 6–16 mm² PE sim bilan ulanadi\n'
                         '\n'
                         '## 7.1-amaliy masala. DC quyosh kabelida kuchlanish tushishini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 15 ta 550 Wp paneldan iborat string (UDC = 15 · 41,8 = 627 '
                         'V, Imp = 13,16 A) invertordan L = 45 m uzoqlikda joylashgan. Kesimi S = '
                         '4 mm² mis quyosh kabeli (ρ = 0,020 Ω·mm²/m) tanlangan. Kuchlanish '
                         'tushishi ΔU % me’yorga (≤ 2 %) mos keladimi? Yechish:\n'
                         '>\n'
                         '> 1. Kuchlanish tushishi (Volt): ΔU = (2 · 45 · 13,16 · 0,020) / 4 = '
                         '23,69 / 4 = 5,92 V.\n'
                         '>\n'
                         '> 2. Foizda yo‘qotish: ΔU % = (5,92 / 627) · 100 % = 0,94 %.\n'
                         '>\n'
                         '> **Javob:** 0,94 % < 2 % — 4 mm² kabel to‘liq mos keladi va energiya '
                         'yo‘qotishi minimal (1 % dan kam)!\n'
                         '\n'
                         '## 7.2-amaliy masala. gPV saqlagich va DC SPD ni tanlash\n'
                         '\n'
                         '> **Sharti:** Stringda 16 ta panel bor: Isc = 13,8 A, Imax_fuse = 25 A, '
                         'qishki Voc(−15 °C) = 16 · 55,41 = 886,6 V. Mos keladigan gPV saqlagich '
                         'va DC SPD kuchlanishini tanlang. Yechish:\n'
                         '>\n'
                         '> 1. gPV saqlagich toki: 1,5 · 13,8 = 20,7 A; chegara ≤ 25 A → standart '
                         '25 A / 1000 V DC (gPV)\n'
                         '>\n'
                         '> tanlanadi.\n'
                         '>\n'
                         '> 2. DC SPD kuchlanishi: Uc ≥ 1,15 · 886,6 = 1 019,6 V → 1000 V SPD '
                         'yetmaydi, 1100 V yoki\n'
                         '>\n'
                         '> 1200 V DC Type II SPD tanlanadi!\n'
                         '\n'
                         '## 7-dars bo‘yicha esda tuting\n'
                         '\n'
                         'DC qismda faqat UV ga chidamli quyosh kabeli (4–6 mm²), gPV saqlagich va '
                         'DC uzgich ishlatiladi; kuchlanish tushishi DC ≤ 2 %, AC ≤ 3 %. DC SPD '
                         'kuchlanishi qishki maksimal kuchlanishdan kamida 1,15 marta katta '
                         'bo‘lishi shart. Barcha panellar ramasi, metall konstruksiya, invertor va '
                         'SPD yerga ulash konturiga (R ≤ 4 Ω) ulanishi majburiy. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Nega quyosh stansiyasining DC qismiga oddiy maishiy AC avtomat '
                         'qo‘yish yong‘inga olib keladi?\n'
                         '\n'
                         '2. 7.1-masalada masofa 45 m o‘rniga 120 m bo‘lsa, 4 mm² kabel yetadimi '
                         'yoki 6 mm² ga o‘tish kerakmi?\n'
                         '\n'
                         '3. PUE bo‘yicha FES yerga ulash qarshiligi necha Omdan oshmasligi '
                         'kerak?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'S_{\\text{DC}} = \\frac{2 \\cdot L \\cdot I \\cdot \\rho}{\\Delta U}, '
                         '\\qquad \\Delta U_{\\text{DC}}\\% \\le 1{,}5\\%, \\qquad R_{\\text{yer}} '
                         '\\le 4\\;\\Omega\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '21–22-sahifalar.*',
                   'ru': 'Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712) Dars '
                         'maqsadi: Quyosh kabellarini (DC va AC) kuchlanish tushishi bo‘yicha '
                         'hisoblash, gPV saqlagich, DC/AC avtomat va SPD chaqmoqdan himoyani '
                         'to‘g‘ri tanlash hamda PUE talabi bo‘yicha yerga ulash (R ≤ 4 Ω) '
                         'qoidasini bilish.\n'
                         '\n'
                         '## 7.1. Quyosh kabeli (PV1-F / H1Z2Z2-K) va kuchlanish tushishi\n'
                         '\n'
                         'Quyosh panellaridan invertorgacha tortiladigan doimiy tok (DC) '
                         'liniyasida oddiy maishiy sim ishlatish qat’iyan man etiladi! Faqat '
                         'maxsus IEC 62930 / EN 50618 standartidagi ikki qavatli izolyatsiyali, '
                         'ultrabinafsha nurlarga (UV), −40 °C dan +90 °C haroratga va 1500 V DC ga '
                         'chidamli qalaylangan mis quyosh kabeli (4 mm² yoki 6 mm²) ishlatiladi. '
                         'Kabel kesimini tanlashda ikkita shart tekshiriladi: (1) ruxsat etilgan '
                         'qizish toki va (2) kuchlanish tushishi (ΔU). O‘zbekiston PUE va IEC '
                         '60364-7-712 talablariga ko‘ra, kuchlanish yo‘qotishi DC qismda ≤ 2 % '
                         '(eng yaxshisi ≤ 1 %), AC qismda ≤ 3 % va jami tizimda ≤ 5 % dan '
                         'oshmasligi shart.\n'
                         '\n'
                         '### 7.1-formula. DC kabelda kuchlanish tushishi (ΔU) va minimal kesim '
                         '(S)\n'
                         '\n'
                         'Δ 𝑈= 2 · 𝐿· 𝐼· 𝜌 𝑆 Δ 𝑈% = Δ 𝑈 𝑈DC · 100 % 𝑆≥2 · 𝐿· 𝐼· 𝜌 Δ 𝑈rux bu yerda: '
                         'L — paneldan invertorgacha bir tomonlama masofa (m; «2» koeffitsiyenti '
                         'plyus va minus simlarni hisobga oladi); I — string ishchi toki Imp (A); '
                         'ρ — misning solishtirma qarshiligi (60 °C ishchi haroratda ρCu ≈ 0,020 '
                         'Ω·mm²/m); S — kabel kesimi (mm²).\n'
                         '\n'
                         '![7.1-rasm. FES elektr xavfsizligi, DC/AC himoya va yerga ulash sxemasi '
                         '(PUE / IEC 62548)](/lessons/solar/dars07_rasm01.png)\n'
                         '\n'
                         '## 7.2. DC va AC himoya apparatlari (Nima qayerda turadi?)\n'
                         '\n'
                         'Doimiy tok (DC) o‘zgaruvchan tokdan (AC) farqli ravishda nol nuqtadan '
                         'o‘tmaydi, shuning uchun DC zanjirda elektr yoyi (duga) o‘chmay yonib '
                         'turadi va yong‘in chiqaradi! Shuning uchun DC tomonda hech qachon oddiy '
                         'AC avtomat ishlatib bo‘lmaydi — faqat maxsus yoy o‘chiruvchi kamerali DC '
                         'uzgich va gPV saqlagich qo‘yiladi. PV String + / − (DC) DC Himoya Qutisi '
                         'gPV + DC Uzgich + DC SPD (Type II) Invertor DC → AC AC Himoya Qutisi AC '
                         'Avtomat + RCD + AC SPD Tarmoq Umumiy yerga ulash shinasiga (PE, R ≤ 4 '
                         'Ω)\n'
                         '\n'
                         'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) gPV '
                         'saqlagich IEC 60269-6 1,5 · Isc ≤ In ≤ Imax_fuse (odatda 20 A yoki 25 A, '
                         '1000/1500 V DC)\n'
                         '\n'
                         'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) DC '
                         'SPD (chaqmoq) IEC 61643-31 Uc ≥ 1,15 · Voc(Tmin) (masalan, 1000 V yoki '
                         '1200 V DC, Type II) AC avtomat (MCB/MCCB) IEC 60947-2 In = 1,25 · '
                         'Imax_AC (3-fazali invertor chiqishi uchun) Yerga ulash (PE) PUE / IEC '
                         '60364-5-54 Yerga ulash qarshiligi R ≤ 4 Ω; panellar ramasi va metall '
                         'konstruksiya 6–16 mm² PE sim bilan ulanadi\n'
                         '\n'
                         '## 7.1-amaliy masala. DC quyosh kabelida kuchlanish tushishini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 15 ta 550 Wp paneldan iborat string (UDC = 15 · 41,8 = 627 '
                         'V, Imp = 13,16 A) invertordan L = 45 m uzoqlikda joylashgan. Kesimi S = '
                         '4 mm² mis quyosh kabeli (ρ = 0,020 Ω·mm²/m) tanlangan. Kuchlanish '
                         'tushishi ΔU % me’yorga (≤ 2 %) mos keladimi? Yechish:\n'
                         '>\n'
                         '> 1. Kuchlanish tushishi (Volt): ΔU = (2 · 45 · 13,16 · 0,020) / 4 = '
                         '23,69 / 4 = 5,92 V.\n'
                         '>\n'
                         '> 2. Foizda yo‘qotish: ΔU % = (5,92 / 627) · 100 % = 0,94 %.\n'
                         '>\n'
                         '> **Javob:** 0,94 % < 2 % — 4 mm² kabel to‘liq mos keladi va energiya '
                         'yo‘qotishi minimal (1 % dan kam)!\n'
                         '\n'
                         '## 7.2-amaliy masala. gPV saqlagich va DC SPD ni tanlash\n'
                         '\n'
                         '> **Sharti:** Stringda 16 ta panel bor: Isc = 13,8 A, Imax_fuse = 25 A, '
                         'qishki Voc(−15 °C) = 16 · 55,41 = 886,6 V. Mos keladigan gPV saqlagich '
                         'va DC SPD kuchlanishini tanlang. Yechish:\n'
                         '>\n'
                         '> 1. gPV saqlagich toki: 1,5 · 13,8 = 20,7 A; chegara ≤ 25 A → standart '
                         '25 A / 1000 V DC (gPV)\n'
                         '>\n'
                         '> tanlanadi.\n'
                         '>\n'
                         '> 2. DC SPD kuchlanishi: Uc ≥ 1,15 · 886,6 = 1 019,6 V → 1000 V SPD '
                         'yetmaydi, 1100 V yoki\n'
                         '>\n'
                         '> 1200 V DC Type II SPD tanlanadi!\n'
                         '\n'
                         '## 7-dars bo‘yicha esda tuting\n'
                         '\n'
                         'DC qismda faqat UV ga chidamli quyosh kabeli (4–6 mm²), gPV saqlagich va '
                         'DC uzgich ishlatiladi; kuchlanish tushishi DC ≤ 2 %, AC ≤ 3 %. DC SPD '
                         'kuchlanishi qishki maksimal kuchlanishdan kamida 1,15 marta katta '
                         'bo‘lishi shart. Barcha panellar ramasi, metall konstruksiya, invertor va '
                         'SPD yerga ulash konturiga (R ≤ 4 Ω) ulanishi majburiy. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Nega quyosh stansiyasining DC qismiga oddiy maishiy AC avtomat '
                         'qo‘yish yong‘inga olib keladi?\n'
                         '\n'
                         '2. 7.1-masalada masofa 45 m o‘rniga 120 m bo‘lsa, 4 mm² kabel yetadimi '
                         'yoki 6 mm² ga o‘tish kerakmi?\n'
                         '\n'
                         '3. PUE bo‘yicha FES yerga ulash qarshiligi necha Omdan oshmasligi '
                         'kerak?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'S_{\\text{DC}} = \\frac{2 \\cdot L \\cdot I \\cdot \\rho}{\\Delta U}, '
                         '\\qquad \\Delta U_{\\text{DC}}\\% \\le 1{,}5\\%, \\qquad R_{\\text{yer}} '
                         '\\le 4\\;\\Omega\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '21–22-sahifalar.*',
                   'en': 'Kabellar, elektr himoyasi va yerga ulash (PUE va IEC 60364-7-712) Dars '
                         'maqsadi: Quyosh kabellarini (DC va AC) kuchlanish tushishi bo‘yicha '
                         'hisoblash, gPV saqlagich, DC/AC avtomat va SPD chaqmoqdan himoyani '
                         'to‘g‘ri tanlash hamda PUE talabi bo‘yicha yerga ulash (R ≤ 4 Ω) '
                         'qoidasini bilish.\n'
                         '\n'
                         '## 7.1. Quyosh kabeli (PV1-F / H1Z2Z2-K) va kuchlanish tushishi\n'
                         '\n'
                         'Quyosh panellaridan invertorgacha tortiladigan doimiy tok (DC) '
                         'liniyasida oddiy maishiy sim ishlatish qat’iyan man etiladi! Faqat '
                         'maxsus IEC 62930 / EN 50618 standartidagi ikki qavatli izolyatsiyali, '
                         'ultrabinafsha nurlarga (UV), −40 °C dan +90 °C haroratga va 1500 V DC ga '
                         'chidamli qalaylangan mis quyosh kabeli (4 mm² yoki 6 mm²) ishlatiladi. '
                         'Kabel kesimini tanlashda ikkita shart tekshiriladi: (1) ruxsat etilgan '
                         'qizish toki va (2) kuchlanish tushishi (ΔU). O‘zbekiston PUE va IEC '
                         '60364-7-712 talablariga ko‘ra, kuchlanish yo‘qotishi DC qismda ≤ 2 % '
                         '(eng yaxshisi ≤ 1 %), AC qismda ≤ 3 % va jami tizimda ≤ 5 % dan '
                         'oshmasligi shart.\n'
                         '\n'
                         '### 7.1-formula. DC kabelda kuchlanish tushishi (ΔU) va minimal kesim '
                         '(S)\n'
                         '\n'
                         'Δ 𝑈= 2 · 𝐿· 𝐼· 𝜌 𝑆 Δ 𝑈% = Δ 𝑈 𝑈DC · 100 % 𝑆≥2 · 𝐿· 𝐼· 𝜌 Δ 𝑈rux bu yerda: '
                         'L — paneldan invertorgacha bir tomonlama masofa (m; «2» koeffitsiyenti '
                         'plyus va minus simlarni hisobga oladi); I — string ishchi toki Imp (A); '
                         'ρ — misning solishtirma qarshiligi (60 °C ishchi haroratda ρCu ≈ 0,020 '
                         'Ω·mm²/m); S — kabel kesimi (mm²).\n'
                         '\n'
                         '![7.1-rasm. FES elektr xavfsizligi, DC/AC himoya va yerga ulash sxemasi '
                         '(PUE / IEC 62548)](/lessons/solar/dars07_rasm01.png)\n'
                         '\n'
                         '## 7.2. DC va AC himoya apparatlari (Nima qayerda turadi?)\n'
                         '\n'
                         'Doimiy tok (DC) o‘zgaruvchan tokdan (AC) farqli ravishda nol nuqtadan '
                         'o‘tmaydi, shuning uchun DC zanjirda elektr yoyi (duga) o‘chmay yonib '
                         'turadi va yong‘in chiqaradi! Shuning uchun DC tomonda hech qachon oddiy '
                         'AC avtomat ishlatib bo‘lmaydi — faqat maxsus yoy o‘chiruvchi kamerali DC '
                         'uzgich va gPV saqlagich qo‘yiladi. PV String + / − (DC) DC Himoya Qutisi '
                         'gPV + DC Uzgich + DC SPD (Type II) Invertor DC → AC AC Himoya Qutisi AC '
                         'Avtomat + RCD + AC SPD Tarmoq Umumiy yerga ulash shinasiga (PE, R ≤ 4 '
                         'Ω)\n'
                         '\n'
                         'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) gPV '
                         'saqlagich IEC 60269-6 1,5 · Isc ≤ In ≤ Imax_fuse (odatda 20 A yoki 25 A, '
                         '1000/1500 V DC)\n'
                         '\n'
                         'Himoya qurilmasi Standart / Me’yor Tanlash qoidasi (Kenjayev & IEC) DC '
                         'SPD (chaqmoq) IEC 61643-31 Uc ≥ 1,15 · Voc(Tmin) (masalan, 1000 V yoki '
                         '1200 V DC, Type II) AC avtomat (MCB/MCCB) IEC 60947-2 In = 1,25 · '
                         'Imax_AC (3-fazali invertor chiqishi uchun) Yerga ulash (PE) PUE / IEC '
                         '60364-5-54 Yerga ulash qarshiligi R ≤ 4 Ω; panellar ramasi va metall '
                         'konstruksiya 6–16 mm² PE sim bilan ulanadi\n'
                         '\n'
                         '## 7.1-amaliy masala. DC quyosh kabelida kuchlanish tushishini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 15 ta 550 Wp paneldan iborat string (UDC = 15 · 41,8 = 627 '
                         'V, Imp = 13,16 A) invertordan L = 45 m uzoqlikda joylashgan. Kesimi S = '
                         '4 mm² mis quyosh kabeli (ρ = 0,020 Ω·mm²/m) tanlangan. Kuchlanish '
                         'tushishi ΔU % me’yorga (≤ 2 %) mos keladimi? Yechish:\n'
                         '>\n'
                         '> 1. Kuchlanish tushishi (Volt): ΔU = (2 · 45 · 13,16 · 0,020) / 4 = '
                         '23,69 / 4 = 5,92 V.\n'
                         '>\n'
                         '> 2. Foizda yo‘qotish: ΔU % = (5,92 / 627) · 100 % = 0,94 %.\n'
                         '>\n'
                         '> **Javob:** 0,94 % < 2 % — 4 mm² kabel to‘liq mos keladi va energiya '
                         'yo‘qotishi minimal (1 % dan kam)!\n'
                         '\n'
                         '## 7.2-amaliy masala. gPV saqlagich va DC SPD ni tanlash\n'
                         '\n'
                         '> **Sharti:** Stringda 16 ta panel bor: Isc = 13,8 A, Imax_fuse = 25 A, '
                         'qishki Voc(−15 °C) = 16 · 55,41 = 886,6 V. Mos keladigan gPV saqlagich '
                         'va DC SPD kuchlanishini tanlang. Yechish:\n'
                         '>\n'
                         '> 1. gPV saqlagich toki: 1,5 · 13,8 = 20,7 A; chegara ≤ 25 A → standart '
                         '25 A / 1000 V DC (gPV)\n'
                         '>\n'
                         '> tanlanadi.\n'
                         '>\n'
                         '> 2. DC SPD kuchlanishi: Uc ≥ 1,15 · 886,6 = 1 019,6 V → 1000 V SPD '
                         'yetmaydi, 1100 V yoki\n'
                         '>\n'
                         '> 1200 V DC Type II SPD tanlanadi!\n'
                         '\n'
                         '## 7-dars bo‘yicha esda tuting\n'
                         '\n'
                         'DC qismda faqat UV ga chidamli quyosh kabeli (4–6 mm²), gPV saqlagich va '
                         'DC uzgich ishlatiladi; kuchlanish tushishi DC ≤ 2 %, AC ≤ 3 %. DC SPD '
                         'kuchlanishi qishki maksimal kuchlanishdan kamida 1,15 marta katta '
                         'bo‘lishi shart. Barcha panellar ramasi, metall konstruksiya, invertor va '
                         'SPD yerga ulash konturiga (R ≤ 4 Ω) ulanishi majburiy. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Nega quyosh stansiyasining DC qismiga oddiy maishiy AC avtomat '
                         'qo‘yish yong‘inga olib keladi?\n'
                         '\n'
                         '2. 7.1-masalada masofa 45 m o‘rniga 120 m bo‘lsa, 4 mm² kabel yetadimi '
                         'yoki 6 mm² ga o‘tish kerakmi?\n'
                         '\n'
                         '3. PUE bo‘yicha FES yerga ulash qarshiligi necha Omdan oshmasligi '
                         'kerak?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'S_{\\text{DC}} = \\frac{2 \\cdot L \\cdot I \\cdot \\rho}{\\Delta U}, '
                         '\\qquad \\Delta U_{\\text{DC}}\\% \\le 1{,}5\\%, \\qquad R_{\\text{yer}} '
                         '\\le 4\\;\\Omega\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '21–22-sahifalar.*'},
  'quiz_data': [{'id': 's7_q1',
                 'question_i18n': {'uz': 'Nima uchun quyosh stansiyasining DC qismiga oddiy '
                                         'maishiy AC avtomat qo‘yish qat’iyan taqiqlanadi?',
                                   'ru': 'Почему категорически запрещено ставить обычный бытовой '
                                         'AC-автомат в DC-цепь солнечной станции?',
                                   'en': 'Why is it strictly forbidden to install a standard AC '
                                         'breaker in a PV DC circuit?'},
                 'options_i18n': {'uz': ['AC avtomat qimmatroq bo‘lgani uchun',
                                         'Doimiy tok (DC) nol nuqtadan o‘tmagani uchun elektr yoyi '
                                         'o‘chmay yonib yong‘in chiqaradi',
                                         'AC avtomat tokni o‘tkazmaydi',
                                         'Faqat dizayn sababli'],
                                  'ru': ['AC-автомат дороже',
                                         'Постоянный ток не проходит через ноль, дуга не гаснет и '
                                         'вызывает пожар',
                                         'AC-автомат не пропускает ток',
                                         'Только по эстетике'],
                                  'en': ['AC breakers cost more',
                                         'DC never crosses zero, so the electric arc sustains and '
                                         'causes fire',
                                         'AC breakers block DC current',
                                         'Cosmetic reasons only']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'DC tokda nol nuqta bo‘lmagani uchun yoy o‘chmaydi — '
                                            'maxsus yoy o‘chiruvchi DC uzgich va gPV saqlagich '
                                            'shart.',
                                      'ru': 'У DC нет перехода через ноль, поэтому дуга не гаснет '
                                            '— нужны специальные DC-выключатели и gPV '
                                            'предохранители.',
                                      'en': 'DC has no zero-crossing to extinguish an arc, '
                                            'requiring DC-rated switches and gPV fuses.'}},
                {'id': 's7_q2',
                 'question_i18n': {'uz': 'PUE va IEC 60364-7-712 bo‘yicha DC va AC qismlarda '
                                         'ruxsat etilgan maksimal kuchlanish tushishi qancha?',
                                   'ru': 'Каково предельно допустимое падение напряжения на '
                                         'участках DC и AC по ПУЭ и IEC 60364-7-712?',
                                   'en': 'What are the maximum allowable voltage drops on the DC '
                                         'and AC sides per PUE and IEC 60364-7-712?'},
                 'options_i18n': {'uz': ['DC ≤ 5%, AC ≤ 5%',
                                         'DC ≤ 2%, AC ≤ 3% (jami ≤ 5%)',
                                         'DC ≤ 10%, AC ≤ 10%',
                                         'DC ≤ 0,1%, AC ≤ 0,5%'],
                                  'ru': ['DC ≤ 5%, AC ≤ 5%',
                                         'DC ≤ 2%, AC ≤ 3% (всего ≤ 5%)',
                                         'DC ≤ 10%, AC ≤ 10%',
                                         'DC ≤ 0,1%, AC ≤ 0,5%'],
                                  'en': ['DC ≤ 5%, AC ≤ 5%',
                                         'DC ≤ 2%, AC ≤ 3% (total ≤ 5%)',
                                         'DC ≤ 10%, AC ≤ 10%',
                                         'DC ≤ 0.1%, AC ≤ 0.5%']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Me’yor: DC qismda ≤ 2% (eng yaxshisi ≤ 1%), AC qismda '
                                            '≤ 3%, jami tizimda ≤ 5%.',
                                      'ru': 'Норма: DC ≤ 2% (оптимально ≤ 1%), AC ≤ 3%, суммарно ≤ '
                                            '5%.',
                                      'en': 'Limits: DC ≤ 2% (ideally ≤ 1%), AC ≤ 3%, combined ≤ '
                                            '5%.'}},
                {'id': 's7_q3',
                 'question_i18n': {'uz': 'DC SPD (chaqmoqdan himoya) ishchi kuchlanishi U_c qishki '
                                         'maksimal kuchlanishga nisbatan qanday tanlanadi?',
                                   'ru': 'Как выбирается рабочее напряжение U_c для DC SPD (УЗИП) '
                                         'относительно зимнего Voc(T_min)?',
                                   'en': 'How is the DC SPD maximum continuous voltage U_c sized '
                                         'relative to winter Voc(T_min)?'},
                 'options_i18n': {'uz': ['U_c ≥ 0,8 · Voc(T_min)',
                                         'U_c ≥ 1,15 · Voc(T_min)',
                                         'U_c = Vmp(25 °C)',
                                         'U_c = 220 V'],
                                  'ru': ['U_c ≥ 0,8 · Voc(T_min)',
                                         'U_c ≥ 1,15 · Voc(T_min)',
                                         'U_c = Vmp(25 °C)',
                                         'U_c = 220 В'],
                                  'en': ['U_c ≥ 0.8 × Voc(T_min)',
                                         'U_c ≥ 1.15 × Voc(T_min)',
                                         'U_c = Vmp(25 °C)',
                                         'U_c = 220 V']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'IEC 61643-31 bo‘yicha DC SPD kuchlanishi U_c ≥ 1,15 · '
                                            'Voc(T_min) bo‘lishi shart.',
                                      'ru': 'По IEC 61643-31 требуется U_c ≥ 1,15 · Voc(T_min).',
                                      'en': 'Per IEC 61643-31, DC SPD voltage must satisfy U_c ≥ '
                                            '1.15 × Voc(T_min).'}},
                {'id': 's7_q4',
                 'question_i18n': {'uz': 'O‘zbekiston PUE talabiga ko‘ra FES yerga ulash konturi '
                                         'qarshiligi (R_PE) necha Omdan oshmasligi kerak?',
                                   'ru': 'Какое максимальное сопротивление контура заземления '
                                         '(R_PE) допускается для ФЭС по ПУЭ?',
                                   'en': 'What is the maximum allowable earthing resistance (R_PE) '
                                         'for a PV plant under PUE?'},
                 'options_i18n': {'uz': ['R ≤ 4 Ω', 'R ≤ 15 Ω', 'R ≤ 30 Ω', 'R ≤ 100 Ω'],
                                  'ru': ['R ≤ 4 Ом', 'R ≤ 15 Ом', 'R ≤ 30 Ом', 'R ≤ 100 Ом'],
                                  'en': ['R ≤ 4 Ω', 'R ≤ 15 Ω', 'R ≤ 30 Ω', 'R ≤ 100 Ω']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'PUE bo‘yicha yerga ulash qarshiligi R ≤ 4 Ω bo‘lishi '
                                            'majburiy.',
                                      'ru': 'По требованиям ПУЭ сопротивление заземления должно '
                                            'быть R ≤ 4 Ом.',
                                      'en': 'PUE mandates protective grounding resistance R ≤ 4 '
                                            'Ω.'}},
                {'id': 's7_q5',
                 'question_i18n': {'uz': '16 panelli stringda qishki Voc(−15 °C) = 886,6 V. Qaysi '
                                         'DC SPD kuchlanishi to‘g‘ri tanlangan?',
                                   'ru': 'Для стринга из 16 панелей зимнее Voc(−15 °C) = 886,6 В. '
                                         'Какой DC SPD выбран правильно?',
                                   'en': 'A 16-panel string has winter Voc(−15 °C) = 886.6 V. '
                                         'Which DC SPD rating is compliant?'},
                 'options_i18n': {'uz': ['600 V DC SPD',
                                         '800 V DC SPD',
                                         '1000 V DC SPD',
                                         '1100 V yoki 1200 V DC Type II SPD'],
                                  'ru': ['600 В DC SPD',
                                         '800 В DC SPD',
                                         '1000 В DC SPD',
                                         '1100 В или 1200 В DC Type II SPD'],
                                  'en': ['600 V DC SPD',
                                         '800 V DC SPD',
                                         '1000 V DC SPD',
                                         '1100 V or 1200 V DC Type II SPD']},
                 'correct_index': 3,
                 'explanation_i18n': {'uz': '1,15 · 886,6 = 1 019,6 V → 1000 V yetmaydi, 1100 V '
                                            'yoki 1200 V DC Type II SPD shart!',
                                      'ru': '1,15 · 886,6 = 1 019,6 В → 1000 В недостаточно, нужен '
                                            '1100 В или 1200 В DC Type II.',
                                      'en': '1.15 × 886.6 = 1,019.6 V → 1000 V is insufficient; '
                                            '1100 V or 1200 V DC Type II SPD is required.'}}]},
 {'order_index': 8,
  'title_i18n': {'uz': '8-dars. O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va '
                       'tarmoqqa ulash',
                 'ru': 'Урок 8. Законодательство Узбекистана по ФЭС, тарифы, налоговые льготы и '
                       'подключение к сети',
                 'en': 'Lesson 8. Uzbekistan PV Legislation, Tariffs, Tax Incentives, and Grid '
                       'Connection'},
  'content_i18n': {'uz': 'O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa '
                         'ulash Dars maqsadi: O‘zbekistonda quyosh stansiyalarini tartibga '
                         'soluvchi bosh hujjatlar (PQ-57, O‘RQ-1014, VMQ-243, VMQ-247, '
                         'VMQ-610/555), «Quyoshli xonadon» dasturi, yuridik shaxslar sotish narxi, '
                         'soliq imtiyozlari va tarmoqqa ulash chegaralarini aniq bilish.\n'
                         '\n'
                         '## 8.1. «Quyoshli xonadon» va elektr energiyasini tarmoqqa\n'
                         '\n'
                         'sotish qoidalari O‘zbekiston Prezidentining PQ-57 (16.02.2023) qarori va '
                         'Vazirlar Mahkamasining VMQ-247 (14.06.2023) qarori bilan aholi va '
                         'tadbirkorlar uchun quyosh energiyasidan foydalanishning kuchli iqtisodiy '
                         'mexanizmi yaratildi (Kenjayev 1–3 va 13-mavzular, 2026-yilgi '
                         'yangilanishlar bilan): Jismoniy shaxslar («Quyoshli xonadon»): Xonadon '
                         'o‘z ehtiyojidan ortiqcha ishlab chiqarib, umumiy tarmoqqa (HET) uzatgan '
                         'har 1 kVt·soat elektr energiyasi uchun davlat byudjetidan 1 000 so‘m '
                         'miqdorida subsidiya to‘lanadi (Soliq mobil ilovasi orqali karta hisobiga '
                         'o‘tkaziladi va daromad solig‘idan ozod). Yuridik shaxslar (korxona va '
                         'tadbirkorlar): O‘z ehtiyojidan ortiqcha elektrni tarmoqqa sotganda II '
                         'tarif guruhi narxining 80 foizi miqdorida haq oladi. VMQ-243 '
                         '(01.06.2026) bo‘yicha II guruh tarifi 1 100 so‘m/kVt·soat bo‘lgani '
                         'uchun, sotish narxi 880 so‘m/kVt·soat ni tashkil etadi (shartnoma '
                         'muddati kamida 10 yil). Amaldagi elektr tariflari (VMQ-243, 01.06.2026): '
                         'Yuridik shaxslar (I, II, IV guruhlar) — 1 100 so‘m/kVt·soat; aholi (III '
                         'guruh) oylik iste’mol hajmiga qarab tabaqalashtirilgan: 650 / 900 / 1 '
                         '100 / 1 600 / 1 900 / 2 200 so‘m/kVt·soat.\n'
                         '\n'
                         "![8.1-rasm. O'zbekistonda «Quyoshli xonadon» dasturi va FES soliq "
                         'imtiyozlari (PQ-57)](/lessons/solar/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Soliq imtiyozlari (O‘RQ-1014 qonuni)\n'
                         '\n'
                         'O‘RQ-1014 qonuniga muvofiq, qayta tiklanuvchi energiya manbalari '
                         '(jumladan FES) o‘rnatgan yuridik shaxslar tarmoqdan uzilmagan holda ham '
                         'quyidagi soliq imtiyozlaridan foydalanadilar: 3 yil muddatga mol-mulk '
                         'solig‘i va yer solig‘idan ozod etish (100 kW gacha bo‘lgan qurilmalar '
                         'uchun — qurilma o‘rnatilgan qismiga); 10 yil muddatga mol-mulk va yer '
                         'solig‘idan ozod etish — agar o‘rnatilgan quyosh stansiyasi quvvatining '
                         'kamida 25 foiziga teng energiya saqlash tizimi (BESS) bilan birga '
                         'o‘rnatilsa!\n'
                         '\n'
                         '## 8.3. Tarmoqqa ulash kuchlanish darajalari va transformator\n'
                         '\n'
                         'chegarasi VMQ-610 (22.07.2019), VMQ-555 (31.08.2021) va PQ-57 '
                         'hujjatlariga ko‘ra, quyosh stansiyasining quvvatiga qarab u qaysi '
                         'kuchlanish tarmog‘iga ulanishi va qanday ruxsatnoma talab qilinishi aniq '
                         'belgilangan:\n'
                         '\n'
                         'FES quvvati Ulanish kuchlanishi Rasmiylashtirish va texnik talablar ≤ 10 '
                         'kW 0,23 kV (1 faza) Loyiha va «O‘zenergoinspeksiya» xulosasi talab '
                         'etilmaydi (≤ 20 kW) 3 – 100 kW 0,4 kV (3 faza) ≤ 20 kW — '
                         'soddalashtirilgan; > 20 kW — loyiha, texnik shart va sinov protokoli 20 '
                         '– 2 000 kW 6 – 10 kV Transformator punkti (TP) orqali; ≥ 300 kW '
                         'Energetika vazirligi ro‘yxatiga kiradi 1 – 20 MW 35 kV To‘liq loyiha, '
                         'podstansiya, dispetcherlik (SCADA) va rele himoyasi 10 – 40 MW / ≥ 20 MW '
                         '110 kV / 220 kV Magistral elektr tarmoqlari («O‘zbekiston MET» AJ) '
                         'orqali ulanadi\n'
                         '\n'
                         '### 8.1-formula. 6–10/0,4 kV transformatorga ulash mumkin bo‘lgan '
                         'maksimal FES\n'
                         '\n'
                         'quvvati 𝑃FES_max ≤𝑆tr · cos𝜑· 0,40 bu yerda: Str — mahalla yoki korxona '
                         'transformatorining nominal quvvati (kVA); cos φ — quvvat koeffitsiyenti '
                         '(odatda 0,90–0,95); 0,40 — tarmoq barqarorligi va kuchlanish oshib '
                         'ketmasligi uchun 40 % chegara.\n'
                         '\n'
                         '## 8.1-amaliy masala. 630 kVA transformatorga maksimal qancha FES ulash\n'
                         '\n'
                         '> mumkin? Sharti: Mahalla transformatori quvvati Str = 630 kVA (10/0,4 '
                         'kV), cos φ = 0,92. Ushbu transformatorga 40 % qoida bo‘yicha jami qancha '
                         'kW quyosh stansiyalari ulanishi mumkin? Yechish:\n'
                         '>\n'
                         '> 1. 8.1-formuladan: PFES_max = 630 · 0,92 · 0,40 = 231,8 kW.\n'
                         '>\n'
                         '> **Amaliy ma’nosi:** Agar mahallada allaqachon 230 kW FES ulangan '
                         'bo‘lsa, tarmoqda kuchlanish 253 V dan oshib invertorlar o‘chib '
                         'qolmasligi uchun yangi katta FES ni 0,4 kV ga emas, alohida liniya yoki '
                         '10 kV ga ulash talab etiladi.\n'
                         '\n'
                         '## 8.2-amaliy masala. «Quyoshli xonadon» dasturida yillik daromad va '
                         'tejam\n'
                         '\n'
                         '> **Sharti:** 5 kWp FES yiliga 7 700 kVt·soat elektr beradi. Shundan 4 '
                         '500 kVt·soat uyning o‘zida iste’mol qilindi (o‘rtacha tejash tarifi 900 '
                         'so‘m), qolgan 3 200 kVt·soat esa tarmoqqa sotildi (1 000 so‘m/kVt·soat). '
                         'Yillik umumiy iqtisodiy foydani hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. O‘z iste’molidan tejam: 4 500 · 900 = 4 050 000 so‘m.\n'
                         '>\n'
                         '> 2. Tarmoqqa sotishdan subsidiya: 3 200 · 1 000 = 3 200 000 so‘m '
                         '(soliqsiz!).\n'
                         '>\n'
                         '> 3. Jami yillik foyda: 4 050 000 + 3 200 000 = 7 250 000 so‘m/yil.\n'
                         '\n'
                         '## 8-dars bo‘yicha esda tuting\n'
                         '\n'
                         '«Quyoshli xonadon» (VMQ-247) — 1 000 so‘m/kVt·soat (soliqsiz); yuridik '
                         'shaxslar sotish narxi — 880 so‘m/kVt·soat (80 % × 1 100 so‘m). O‘RQ-1014 '
                         'bo‘yicha 25 %+ BESS bilan o‘rnatilgan FES 10 yillik mol-mulk va yer '
                         'solig‘i imtiyozini beradi. 20 kW gacha FES soddalashtirilgan tartibda '
                         'ulanadi; 6–10/0,4 kV transformatorga jami yuklamaning 40 % igacha FES '
                         'ulanadi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Aholi va yuridik shaxslarning ortiqcha elektrni tarmoqqa sotish '
                         'narxida qanday farq bor?\n'
                         '\n'
                         '2. 10 yillik soliq imtiyozini olish uchun 100 kW FES yoniga kamida '
                         'qancha quvvatli BESS o‘rnatish kerak?\n'
                         '\n'
                         '3. Nega bitta transformatorga cheksiz ko‘p quyosh stansiyasi ulab '
                         'bo‘lmaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         "F_{\\text{yil}} = E_{\\text{o'z}} \\cdot T_{\\text{tarif}} + "
                         "E_{\\text{sot}} \\cdot 1000\\;\\text{so'm} + S_{\\text{soliq}}\n"
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '23–25-sahifalar.*',
                   'ru': 'O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa '
                         'ulash Dars maqsadi: O‘zbekistonda quyosh stansiyalarini tartibga '
                         'soluvchi bosh hujjatlar (PQ-57, O‘RQ-1014, VMQ-243, VMQ-247, '
                         'VMQ-610/555), «Quyoshli xonadon» dasturi, yuridik shaxslar sotish narxi, '
                         'soliq imtiyozlari va tarmoqqa ulash chegaralarini aniq bilish.\n'
                         '\n'
                         '## 8.1. «Quyoshli xonadon» va elektr energiyasini tarmoqqa\n'
                         '\n'
                         'sotish qoidalari O‘zbekiston Prezidentining PQ-57 (16.02.2023) qarori va '
                         'Vazirlar Mahkamasining VMQ-247 (14.06.2023) qarori bilan aholi va '
                         'tadbirkorlar uchun quyosh energiyasidan foydalanishning kuchli iqtisodiy '
                         'mexanizmi yaratildi (Kenjayev 1–3 va 13-mavzular, 2026-yilgi '
                         'yangilanishlar bilan): Jismoniy shaxslar («Quyoshli xonadon»): Xonadon '
                         'o‘z ehtiyojidan ortiqcha ishlab chiqarib, umumiy tarmoqqa (HET) uzatgan '
                         'har 1 kVt·soat elektr energiyasi uchun davlat byudjetidan 1 000 so‘m '
                         'miqdorida subsidiya to‘lanadi (Soliq mobil ilovasi orqali karta hisobiga '
                         'o‘tkaziladi va daromad solig‘idan ozod). Yuridik shaxslar (korxona va '
                         'tadbirkorlar): O‘z ehtiyojidan ortiqcha elektrni tarmoqqa sotganda II '
                         'tarif guruhi narxining 80 foizi miqdorida haq oladi. VMQ-243 '
                         '(01.06.2026) bo‘yicha II guruh tarifi 1 100 so‘m/kVt·soat bo‘lgani '
                         'uchun, sotish narxi 880 so‘m/kVt·soat ni tashkil etadi (shartnoma '
                         'muddati kamida 10 yil). Amaldagi elektr tariflari (VMQ-243, 01.06.2026): '
                         'Yuridik shaxslar (I, II, IV guruhlar) — 1 100 so‘m/kVt·soat; aholi (III '
                         'guruh) oylik iste’mol hajmiga qarab tabaqalashtirilgan: 650 / 900 / 1 '
                         '100 / 1 600 / 1 900 / 2 200 so‘m/kVt·soat.\n'
                         '\n'
                         "![8.1-rasm. O'zbekistonda «Quyoshli xonadon» dasturi va FES soliq "
                         'imtiyozlari (PQ-57)](/lessons/solar/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Soliq imtiyozlari (O‘RQ-1014 qonuni)\n'
                         '\n'
                         'O‘RQ-1014 qonuniga muvofiq, qayta tiklanuvchi energiya manbalari '
                         '(jumladan FES) o‘rnatgan yuridik shaxslar tarmoqdan uzilmagan holda ham '
                         'quyidagi soliq imtiyozlaridan foydalanadilar: 3 yil muddatga mol-mulk '
                         'solig‘i va yer solig‘idan ozod etish (100 kW gacha bo‘lgan qurilmalar '
                         'uchun — qurilma o‘rnatilgan qismiga); 10 yil muddatga mol-mulk va yer '
                         'solig‘idan ozod etish — agar o‘rnatilgan quyosh stansiyasi quvvatining '
                         'kamida 25 foiziga teng energiya saqlash tizimi (BESS) bilan birga '
                         'o‘rnatilsa!\n'
                         '\n'
                         '## 8.3. Tarmoqqa ulash kuchlanish darajalari va transformator\n'
                         '\n'
                         'chegarasi VMQ-610 (22.07.2019), VMQ-555 (31.08.2021) va PQ-57 '
                         'hujjatlariga ko‘ra, quyosh stansiyasining quvvatiga qarab u qaysi '
                         'kuchlanish tarmog‘iga ulanishi va qanday ruxsatnoma talab qilinishi aniq '
                         'belgilangan:\n'
                         '\n'
                         'FES quvvati Ulanish kuchlanishi Rasmiylashtirish va texnik talablar ≤ 10 '
                         'kW 0,23 kV (1 faza) Loyiha va «O‘zenergoinspeksiya» xulosasi talab '
                         'etilmaydi (≤ 20 kW) 3 – 100 kW 0,4 kV (3 faza) ≤ 20 kW — '
                         'soddalashtirilgan; > 20 kW — loyiha, texnik shart va sinov protokoli 20 '
                         '– 2 000 kW 6 – 10 kV Transformator punkti (TP) orqali; ≥ 300 kW '
                         'Energetika vazirligi ro‘yxatiga kiradi 1 – 20 MW 35 kV To‘liq loyiha, '
                         'podstansiya, dispetcherlik (SCADA) va rele himoyasi 10 – 40 MW / ≥ 20 MW '
                         '110 kV / 220 kV Magistral elektr tarmoqlari («O‘zbekiston MET» AJ) '
                         'orqali ulanadi\n'
                         '\n'
                         '### 8.1-formula. 6–10/0,4 kV transformatorga ulash mumkin bo‘lgan '
                         'maksimal FES\n'
                         '\n'
                         'quvvati 𝑃FES_max ≤𝑆tr · cos𝜑· 0,40 bu yerda: Str — mahalla yoki korxona '
                         'transformatorining nominal quvvati (kVA); cos φ — quvvat koeffitsiyenti '
                         '(odatda 0,90–0,95); 0,40 — tarmoq barqarorligi va kuchlanish oshib '
                         'ketmasligi uchun 40 % chegara.\n'
                         '\n'
                         '## 8.1-amaliy masala. 630 kVA transformatorga maksimal qancha FES ulash\n'
                         '\n'
                         '> mumkin? Sharti: Mahalla transformatori quvvati Str = 630 kVA (10/0,4 '
                         'kV), cos φ = 0,92. Ushbu transformatorga 40 % qoida bo‘yicha jami qancha '
                         'kW quyosh stansiyalari ulanishi mumkin? Yechish:\n'
                         '>\n'
                         '> 1. 8.1-formuladan: PFES_max = 630 · 0,92 · 0,40 = 231,8 kW.\n'
                         '>\n'
                         '> **Amaliy ma’nosi:** Agar mahallada allaqachon 230 kW FES ulangan '
                         'bo‘lsa, tarmoqda kuchlanish 253 V dan oshib invertorlar o‘chib '
                         'qolmasligi uchun yangi katta FES ni 0,4 kV ga emas, alohida liniya yoki '
                         '10 kV ga ulash talab etiladi.\n'
                         '\n'
                         '## 8.2-amaliy masala. «Quyoshli xonadon» dasturida yillik daromad va '
                         'tejam\n'
                         '\n'
                         '> **Sharti:** 5 kWp FES yiliga 7 700 kVt·soat elektr beradi. Shundan 4 '
                         '500 kVt·soat uyning o‘zida iste’mol qilindi (o‘rtacha tejash tarifi 900 '
                         'so‘m), qolgan 3 200 kVt·soat esa tarmoqqa sotildi (1 000 so‘m/kVt·soat). '
                         'Yillik umumiy iqtisodiy foydani hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. O‘z iste’molidan tejam: 4 500 · 900 = 4 050 000 so‘m.\n'
                         '>\n'
                         '> 2. Tarmoqqa sotishdan subsidiya: 3 200 · 1 000 = 3 200 000 so‘m '
                         '(soliqsiz!).\n'
                         '>\n'
                         '> 3. Jami yillik foyda: 4 050 000 + 3 200 000 = 7 250 000 so‘m/yil.\n'
                         '\n'
                         '## 8-dars bo‘yicha esda tuting\n'
                         '\n'
                         '«Quyoshli xonadon» (VMQ-247) — 1 000 so‘m/kVt·soat (soliqsiz); yuridik '
                         'shaxslar sotish narxi — 880 so‘m/kVt·soat (80 % × 1 100 so‘m). O‘RQ-1014 '
                         'bo‘yicha 25 %+ BESS bilan o‘rnatilgan FES 10 yillik mol-mulk va yer '
                         'solig‘i imtiyozini beradi. 20 kW gacha FES soddalashtirilgan tartibda '
                         'ulanadi; 6–10/0,4 kV transformatorga jami yuklamaning 40 % igacha FES '
                         'ulanadi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Aholi va yuridik shaxslarning ortiqcha elektrni tarmoqqa sotish '
                         'narxida qanday farq bor?\n'
                         '\n'
                         '2. 10 yillik soliq imtiyozini olish uchun 100 kW FES yoniga kamida '
                         'qancha quvvatli BESS o‘rnatish kerak?\n'
                         '\n'
                         '3. Nega bitta transformatorga cheksiz ko‘p quyosh stansiyasi ulab '
                         'bo‘lmaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         "F_{\\text{yil}} = E_{\\text{o'z}} \\cdot T_{\\text{tarif}} + "
                         "E_{\\text{sot}} \\cdot 1000\\;\\text{so'm} + S_{\\text{soliq}}\n"
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '23–25-sahifalar.*',
                   'en': 'O‘zbekistonda FES qonunchiligi, tariflar, soliq imtiyozlari va tarmoqqa '
                         'ulash Dars maqsadi: O‘zbekistonda quyosh stansiyalarini tartibga '
                         'soluvchi bosh hujjatlar (PQ-57, O‘RQ-1014, VMQ-243, VMQ-247, '
                         'VMQ-610/555), «Quyoshli xonadon» dasturi, yuridik shaxslar sotish narxi, '
                         'soliq imtiyozlari va tarmoqqa ulash chegaralarini aniq bilish.\n'
                         '\n'
                         '## 8.1. «Quyoshli xonadon» va elektr energiyasini tarmoqqa\n'
                         '\n'
                         'sotish qoidalari O‘zbekiston Prezidentining PQ-57 (16.02.2023) qarori va '
                         'Vazirlar Mahkamasining VMQ-247 (14.06.2023) qarori bilan aholi va '
                         'tadbirkorlar uchun quyosh energiyasidan foydalanishning kuchli iqtisodiy '
                         'mexanizmi yaratildi (Kenjayev 1–3 va 13-mavzular, 2026-yilgi '
                         'yangilanishlar bilan): Jismoniy shaxslar («Quyoshli xonadon»): Xonadon '
                         'o‘z ehtiyojidan ortiqcha ishlab chiqarib, umumiy tarmoqqa (HET) uzatgan '
                         'har 1 kVt·soat elektr energiyasi uchun davlat byudjetidan 1 000 so‘m '
                         'miqdorida subsidiya to‘lanadi (Soliq mobil ilovasi orqali karta hisobiga '
                         'o‘tkaziladi va daromad solig‘idan ozod). Yuridik shaxslar (korxona va '
                         'tadbirkorlar): O‘z ehtiyojidan ortiqcha elektrni tarmoqqa sotganda II '
                         'tarif guruhi narxining 80 foizi miqdorida haq oladi. VMQ-243 '
                         '(01.06.2026) bo‘yicha II guruh tarifi 1 100 so‘m/kVt·soat bo‘lgani '
                         'uchun, sotish narxi 880 so‘m/kVt·soat ni tashkil etadi (shartnoma '
                         'muddati kamida 10 yil). Amaldagi elektr tariflari (VMQ-243, 01.06.2026): '
                         'Yuridik shaxslar (I, II, IV guruhlar) — 1 100 so‘m/kVt·soat; aholi (III '
                         'guruh) oylik iste’mol hajmiga qarab tabaqalashtirilgan: 650 / 900 / 1 '
                         '100 / 1 600 / 1 900 / 2 200 so‘m/kVt·soat.\n'
                         '\n'
                         "![8.1-rasm. O'zbekistonda «Quyoshli xonadon» dasturi va FES soliq "
                         'imtiyozlari (PQ-57)](/lessons/solar/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Soliq imtiyozlari (O‘RQ-1014 qonuni)\n'
                         '\n'
                         'O‘RQ-1014 qonuniga muvofiq, qayta tiklanuvchi energiya manbalari '
                         '(jumladan FES) o‘rnatgan yuridik shaxslar tarmoqdan uzilmagan holda ham '
                         'quyidagi soliq imtiyozlaridan foydalanadilar: 3 yil muddatga mol-mulk '
                         'solig‘i va yer solig‘idan ozod etish (100 kW gacha bo‘lgan qurilmalar '
                         'uchun — qurilma o‘rnatilgan qismiga); 10 yil muddatga mol-mulk va yer '
                         'solig‘idan ozod etish — agar o‘rnatilgan quyosh stansiyasi quvvatining '
                         'kamida 25 foiziga teng energiya saqlash tizimi (BESS) bilan birga '
                         'o‘rnatilsa!\n'
                         '\n'
                         '## 8.3. Tarmoqqa ulash kuchlanish darajalari va transformator\n'
                         '\n'
                         'chegarasi VMQ-610 (22.07.2019), VMQ-555 (31.08.2021) va PQ-57 '
                         'hujjatlariga ko‘ra, quyosh stansiyasining quvvatiga qarab u qaysi '
                         'kuchlanish tarmog‘iga ulanishi va qanday ruxsatnoma talab qilinishi aniq '
                         'belgilangan:\n'
                         '\n'
                         'FES quvvati Ulanish kuchlanishi Rasmiylashtirish va texnik talablar ≤ 10 '
                         'kW 0,23 kV (1 faza) Loyiha va «O‘zenergoinspeksiya» xulosasi talab '
                         'etilmaydi (≤ 20 kW) 3 – 100 kW 0,4 kV (3 faza) ≤ 20 kW — '
                         'soddalashtirilgan; > 20 kW — loyiha, texnik shart va sinov protokoli 20 '
                         '– 2 000 kW 6 – 10 kV Transformator punkti (TP) orqali; ≥ 300 kW '
                         'Energetika vazirligi ro‘yxatiga kiradi 1 – 20 MW 35 kV To‘liq loyiha, '
                         'podstansiya, dispetcherlik (SCADA) va rele himoyasi 10 – 40 MW / ≥ 20 MW '
                         '110 kV / 220 kV Magistral elektr tarmoqlari («O‘zbekiston MET» AJ) '
                         'orqali ulanadi\n'
                         '\n'
                         '### 8.1-formula. 6–10/0,4 kV transformatorga ulash mumkin bo‘lgan '
                         'maksimal FES\n'
                         '\n'
                         'quvvati 𝑃FES_max ≤𝑆tr · cos𝜑· 0,40 bu yerda: Str — mahalla yoki korxona '
                         'transformatorining nominal quvvati (kVA); cos φ — quvvat koeffitsiyenti '
                         '(odatda 0,90–0,95); 0,40 — tarmoq barqarorligi va kuchlanish oshib '
                         'ketmasligi uchun 40 % chegara.\n'
                         '\n'
                         '## 8.1-amaliy masala. 630 kVA transformatorga maksimal qancha FES ulash\n'
                         '\n'
                         '> mumkin? Sharti: Mahalla transformatori quvvati Str = 630 kVA (10/0,4 '
                         'kV), cos φ = 0,92. Ushbu transformatorga 40 % qoida bo‘yicha jami qancha '
                         'kW quyosh stansiyalari ulanishi mumkin? Yechish:\n'
                         '>\n'
                         '> 1. 8.1-formuladan: PFES_max = 630 · 0,92 · 0,40 = 231,8 kW.\n'
                         '>\n'
                         '> **Amaliy ma’nosi:** Agar mahallada allaqachon 230 kW FES ulangan '
                         'bo‘lsa, tarmoqda kuchlanish 253 V dan oshib invertorlar o‘chib '
                         'qolmasligi uchun yangi katta FES ni 0,4 kV ga emas, alohida liniya yoki '
                         '10 kV ga ulash talab etiladi.\n'
                         '\n'
                         '## 8.2-amaliy masala. «Quyoshli xonadon» dasturida yillik daromad va '
                         'tejam\n'
                         '\n'
                         '> **Sharti:** 5 kWp FES yiliga 7 700 kVt·soat elektr beradi. Shundan 4 '
                         '500 kVt·soat uyning o‘zida iste’mol qilindi (o‘rtacha tejash tarifi 900 '
                         'so‘m), qolgan 3 200 kVt·soat esa tarmoqqa sotildi (1 000 so‘m/kVt·soat). '
                         'Yillik umumiy iqtisodiy foydani hisoblang. Yechish:\n'
                         '>\n'
                         '> 1. O‘z iste’molidan tejam: 4 500 · 900 = 4 050 000 so‘m.\n'
                         '>\n'
                         '> 2. Tarmoqqa sotishdan subsidiya: 3 200 · 1 000 = 3 200 000 so‘m '
                         '(soliqsiz!).\n'
                         '>\n'
                         '> 3. Jami yillik foyda: 4 050 000 + 3 200 000 = 7 250 000 so‘m/yil.\n'
                         '\n'
                         '## 8-dars bo‘yicha esda tuting\n'
                         '\n'
                         '«Quyoshli xonadon» (VMQ-247) — 1 000 so‘m/kVt·soat (soliqsiz); yuridik '
                         'shaxslar sotish narxi — 880 so‘m/kVt·soat (80 % × 1 100 so‘m). O‘RQ-1014 '
                         'bo‘yicha 25 %+ BESS bilan o‘rnatilgan FES 10 yillik mol-mulk va yer '
                         'solig‘i imtiyozini beradi. 20 kW gacha FES soddalashtirilgan tartibda '
                         'ulanadi; 6–10/0,4 kV transformatorga jami yuklamaning 40 % igacha FES '
                         'ulanadi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. Aholi va yuridik shaxslarning ortiqcha elektrni tarmoqqa sotish '
                         'narxida qanday farq bor?\n'
                         '\n'
                         '2. 10 yillik soliq imtiyozini olish uchun 100 kW FES yoniga kamida '
                         'qancha quvvatli BESS o‘rnatish kerak?\n'
                         '\n'
                         '3. Nega bitta transformatorga cheksiz ko‘p quyosh stansiyasi ulab '
                         'bo‘lmaydi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         "F_{\\text{yil}} = E_{\\text{o'z}} \\cdot T_{\\text{tarif}} + "
                         "E_{\\text{sot}} \\cdot 1000\\;\\text{so'm} + S_{\\text{soliq}}\n"
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '23–25-sahifalar.*'},
  'quiz_data': [{'id': 's8_q1',
                 'question_i18n': {'uz': '«Quyoshli xonadon» dasturi (VMQ-247) bo‘yicha aholi '
                                         'tarmoqqa uzatgan har 1 kVt·soat ortiqcha elektr uchun '
                                         'qancha subsidiya oladi?',
                                   'ru': 'Какую субсидию получают физлица за каждый 1 кВт·ч '
                                         'излишков по программе «Солнечный дом» (ПКМ-247)?',
                                   'en': 'How much subsidy do households receive per kWh exported '
                                         'under the «Quyoshli xonadon» program (VMQ-247)?'},
                 'options_i18n': {'uz': ['450 so‘m',
                                         '880 so‘m',
                                         '1 000 so‘m (soliqsiz)',
                                         '1 500 so‘m'],
                                  'ru': ['450 сум',
                                         '880 сум',
                                         '1 000 сум (без налога)',
                                         '1 500 сум'],
                                  'en': ['450 UZS',
                                         '880 UZS',
                                         '1,000 UZS (tax-free)',
                                         '1,500 UZS']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Aholi har 1 kVt·soat ortiqcha elektr uchun 1 000 so‘m '
                                            'soliqsiz subsidiya oladi (Soliq ilovasi orqali).',
                                      'ru': 'Физлица получают 1 000 сум/кВт·ч без подоходного '
                                            'налога через приложение Soliq.',
                                      'en': 'Households receive 1,000 UZS/kWh tax-free via the '
                                            'Soliq mobile app.'}},
                {'id': 's8_q2',
                 'question_i18n': {'uz': 'VMQ-243 (01.06.2026) bo‘yicha yuridik shaxslar ortiqcha '
                                         'elektrni tarmoqqa necha so‘mdan sotadilar (II guruh 1 '
                                         '100 so‘mning 80%)?',
                                   'ru': 'По какой цене юрлица продают излишки в сеть по ПКМ-243 '
                                         '(80% от тарифа II группы 1 100 сум)?',
                                   'en': 'At what price do commercial entities sell excess solar '
                                         'power to the grid under VMQ-243 (80% of 1,100 UZS)?'},
                 'options_i18n': {'uz': ['650 so‘m/kVt·soat',
                                         '880 so‘m/kVt·soat',
                                         '1 000 so‘m/kVt·soat',
                                         '1 100 so‘m/kVt·soat'],
                                  'ru': ['650 сум/кВт·ч',
                                         '880 сум/кВт·ч',
                                         '1 000 сум/кВт·ч',
                                         '1 100 сум/кВт·ч'],
                                  'en': ['650 UZS/kWh',
                                         '880 UZS/kWh',
                                         '1,000 UZS/kWh',
                                         '1,100 UZS/kWh']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '1 100 · 0,80 = 880 so‘m/kVt·soat (kamida 10 yillik '
                                            'shartnoma bilan).',
                                      'ru': '1 100 · 0,80 = 880 сум/кВт·ч (договор минимум на 10 '
                                            'лет).',
                                      'en': '1,100 × 0.80 = 880 UZS/kWh with a minimum 10-year '
                                            'contract.'}},
                {'id': 's8_q3',
                 'question_i18n': {'uz': 'O‘RQ-1014 qonuniga ko‘ra 10 yillik mol-mulk va yer '
                                         'solig‘i imtiyozini olish uchun 100 kW FES yoniga kamida '
                                         'qancha BESS o‘rnatish kerak?',
                                   'ru': 'Какой минимальной мощности BESS нужна к 100 кВт ФЭС для '
                                         'получения 10-летней налоговой льготы по ЗРУ-1014?',
                                   'en': 'Under O‘RQ-1014, what minimum BESS capacity must pair '
                                         'with a 100 kW PV plant for the 10-year tax exemption?'},
                 'options_i18n': {'uz': ['10 kW (10%)',
                                         '25 kW (25%)',
                                         '50 kW (50%)',
                                         '100 kW (100%)'],
                                  'ru': ['10 кВт (10%)',
                                         '25 кВт (25%)',
                                         '50 кВт (50%)',
                                         '100 кВт (100%)'],
                                  'en': ['10 kW (10%)',
                                         '25 kW (25%)',
                                         '50 kW (50%)',
                                         '100 kW (100%)']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'O‘RQ-1014 bo‘yicha kamida 25% quvvatga teng BESS (100 '
                                            'kW uchun ≥ 25 kW) 10 yillik soliq imtiyozini beradi.',
                                      'ru': 'По ЗРУ-1014 требуется BESS мощностью не менее 25% от '
                                            'ФЭС (≥ 25 кВт для 100 кВт).',
                                      'en': 'O‘RQ-1014 requires BESS of at least 25% of PV '
                                            'capacity (≥ 25 kW for 100 kW PV).'}},
                {'id': 's8_q4',
                 'question_i18n': {'uz': 'Qaysi quvvatgacha bo‘lgan FES lar uchun loyiha va '
                                         '«O‘zenergoinspeksiya» xulosasi talab etilmaydi?',
                                   'ru': 'До какой мощности ФЭС не требуются проект и заключение '
                                         '«Узэнергоинспекции»?',
                                   'en': 'Up to what PV capacity are project documentation and '
                                         'Uzenergoinspeksiya approval waived?'},
                 'options_i18n': {'uz': ['≤ 5 kW', '≤ 20 kW', '≤ 100 kW', '≤ 300 kW'],
                                  'ru': ['≤ 5 кВт', '≤ 20 кВт', '≤ 100 кВт', '≤ 300 кВт'],
                                  'en': ['≤ 5 kW', '≤ 20 kW', '≤ 100 kW', '≤ 300 kW']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '20 kW gacha bo‘lgan FES lar soddalashtirilgan '
                                            'tartibda ulanadi.',
                                      'ru': 'ФЭС мощностью до 20 кВт подключаются в упрощённом '
                                            'порядке.',
                                      'en': 'PV installations up to 20 kW qualify for simplified '
                                            'grid connection.'}},
                {'id': 's8_q5',
                 'question_i18n': {'uz': '630 kVA (cos φ = 0,92) transformatorga 40% qoida '
                                         'bo‘yicha jami maksimal qancha kW FES ulash mumkin?',
                                   'ru': 'Какую максимальную суммарную мощность ФЭС можно '
                                         'подключить к трансформатору 630 кВА (cos φ = 0,92) по '
                                         'правилу 40%?',
                                   'en': 'What is the maximum total PV capacity allowed on a 630 '
                                         'kVA (cos φ = 0.92) transformer under the 40% rule?'},
                 'options_i18n': {'uz': ['120,0 kW', '231,8 kW', '350,0 kW', '580,0 kW'],
                                  'ru': ['120,0 кВт', '231,8 кВт', '350,0 кВт', '580,0 кВт'],
                                  'en': ['120.0 kW', '231.8 kW', '350.0 kW', '580.0 kW']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'P_FES_max = 630 · 0,92 · 0,40 = 231,8 kW.',
                                      'ru': 'P_ФЭС_max = 630 · 0,92 · 0,40 = 231,8 кВт.',
                                      'en': 'P_PV_max = 630 × 0.92 × 0.40 = 231.8 kW.'}}]},
 {'order_index': 9,
  'title_i18n': {'uz': '9-dars. FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash '
                       '(LCOE)',
                 'ru': 'Урок 9. Проектирование ФЭС, PVsyst, коэффициент PR и экономическая оценка '
                       '(LCOE)',
                 'en': 'Lesson 9. PV System Design, PVsyst, Performance Ratio (PR), and Economics '
                       '(LCOE)'},
  'content_i18n': {'uz': 'FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) '
                         'Dars maqsadi: FES loyihalashning 5 ta amaliy bosqichini, PVsyst '
                         'dasturining asosiy natijalarini (PR, P50/P75/P90), yo‘qotishlar '
                         'balansini hamda LCOE va o‘zini oqlash muddatini (SPB) hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 9.1. FES loyihalashning 5 ta izchil bosqichi\n'
                         '\n'
                         'Z. T. Kenjayev (12-mavzu) va PVsyst 8 qo‘llanmasiga ko‘ra, sifatli '
                         'quyosh stansiyasi loyihasi quyidagi 5 qadamda tayyorlanadi:\n'
                         '\n'
                         '1. Obyektni o‘rganish (Site Survey): Elektr iste’molining 12 oylik '
                         'grafigini olish, tom/yer maydonini\n'
                         '\n'
                         'o‘lchash, tom mustahkamligini (ShNQ 2.01.07), soya manbalarini va '
                         'ulanish nuqtasini (TP/shchit) tekshirish.\n'
                         '\n'
                         '2. Dastlabki quvvat va uskuna tanlash: Panel turi (masalan, 585 Wp '
                         'TOPCon), invertor quvvati\n'
                         '\n'
                         '(DC/AC 120–130 %), stringlar soni va zarur bo‘lsa BESS hajmini '
                         'aniqlash.\n'
                         '\n'
                         '3. Kompyuter simulyatsiyasi (PVsyst / PV*SOL / Global Solar Atlas): '
                         'Hududning ko‘p yillik\n'
                         '\n'
                         'meteorologik ma’lumotlari (Solargis / Meteonorm / NASA POWER), 3D soya '
                         'modeli va barcha yo‘qotishlarni (harorat, kabel, invertor, changlanish) '
                         'hisobga olib yillik generatsiyani aniqlash.\n'
                         '\n'
                         '4. Ishchi loyiha va Texnik Topshiriq (TZ): Bir chiziqli elektr sxema '
                         '(SLD), joylashuv chizmasi\n'
                         '\n'
                         '(AutoCAD), kabellar va himoya jadvali, yerga ulash va chaqmoqdan himoya '
                         'hisobi.\n'
                         '\n'
                         '5. Texnik-iqtisodiy asoslash (TEA): Umumiy investitsiya (CAPEX), yillik '
                         'xizmat xarajati (OPEX),\n'
                         '\n'
                         'o‘zini oqlash muddati (SPB) va 1 kVt·soat elektr tannarxini (LCOE) '
                         'hisoblash.\n'
                         '\n'
                         '![9.1-rasm. FES samaradorlik koeffitsiyenti (PR = 78–84 %) va '
                         "yo'qotishlar balansi (PVsyst)](/lessons/solar/dars09_rasm01.png)\n"
                         '\n'
                         '## 9.2. Unumdorlik koeffitsiyenti (PR) va P50 / P75 / P90\n'
                         '\n'
                         'Stansiyaning qanchalik sifatli loyihalanganini va ishlayotganini '
                         'baholaydigan eng asosiy xalqaro ko‘rsatkich — Performance Ratio (PR) '
                         '(O‘z DSt/IEC 62446-1 va ShNQ 2.04.15-23). PR — stansiyaning real elektr '
                         'ishlab chiqarishini ideal (yo‘qotishsiz) ishlab chiqarishga nisbatidir.\n'
                         '\n'
                         '### 9.1-formula. Unumdorlik koeffitsiyenti (PR), LCOE va oddiy o‘zini '
                         'oqlash (SPB)\n'
                         '\n'
                         'PR = 𝐸AC 𝑃nom · ( 𝐻POA / 1 ) · 100 % LCOE = CAPEX + ∑OPEX ∑𝐸AC SPB = '
                         'CAPE 𝐹yil bu yerda: EAC — hisoblagich o‘lchagan real elektr energiyasi '
                         '(kVt·soat); Pnom — stansiya nominal quvvati (kWp); HPOA — panel '
                         'tekisligiga tushgan nurlanish energiyasi (kVt·soat/m²; 1 kW/m² '
                         'standartga bo‘linadi); Fyil — yillik sof iqtisodiy foyda (so‘m/yil). PR '
                         'qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 80 – 85 % A’lo / '
                         'Yaxshi Zamonaviy TOPCon + to‘g‘ri loyiha + muntazam yuvish\n'
                         '\n'
                         'PR qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 75 – 80 % '
                         'Me’yoriy (Normal) O‘zbekiston issiq va changli iqlimi uchun standart '
                         'ko‘rsatkich 65 – 75 % Pasaygan Changlanish, qisman soya yoki invertor '
                         'cheklovi (clipping) bor < 65 % Nosozlik! Uzilgan string, kuygan '
                         'saqlagich, tarmoq kuchlanishi oshishi yoki jiddiy nuqson Bank kreditlari '
                         'va yirik investorlar uchun PVsyst hisobotida uchta ehtimollik '
                         'ko‘rsatkichi beriladi: P50 — o‘rtacha kutilayotgan yillik generatsiya '
                         '(50 % ehtimol bilan bundan ko‘p); P75 ≈ 0,96 · P50 — konservativ '
                         'prognoz; P90 ≈ 0,91 · P50 — eng noqulay ob-havo yilida ham 90 % ishonch '
                         'bilan kafolatlanadigan minimal generatsiya.\n'
                         '\n'
                         '## 9.1-amaliy masala. 100 kWp korxona FES ning PR ko‘rsatkichini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 100 kWp quyosh stansiyasi 1 yil davomida EAC = 156 000 '
                         'kVt·soat elektr ishlab chiqardi. Shu yilda panel tekisligiga tushgan '
                         'jami quyosh nurlanishi HPOA = 1 950 kVt·soat/m² bo‘ldi. Stansiyaning PR '
                         'qiymatini hisoblab baho bering. Yechish:\n'
                         '>\n'
                         '> 1. Ideal (yo‘qotishsiz) ishlab chiqarish: 100 · 1 950 = 195 000 '
                         'kVt·soat.\n'
                         '>\n'
                         '> 2. PR = (156 000 / 195 000) · 100 % = 80,0 %.\n'
                         '>\n'
                         '> **Xulosa:** PR = 80,0 % — O‘zbekistonning issiq iqlimi uchun juda '
                         'yaxshi ko‘rsatkich (stansiya sog‘lom ishlamoqda).\n'
                         '\n'
                         '## 9.2-amaliy masala. Korxona uchun 100 kWp On-Grid FES ning o‘zini '
                         'oqlash\n'
                         '\n'
                         '> muddati Sharti: 100 kWp On-Grid FES ni «kalit topshirish» narxi CAPEX '
                         '= 600 mln so‘m. Stansiya yiliga 155 000 kVt·soat beradi va hammasi '
                         'korxonaning kunduzgi iste’molida sarflanadi (VMQ-243 II guruh tarifi 1 '
                         '100 so‘m/kVt·soat). Yillik texnik xizmat OPEX = 10 mln so‘m. Oddiy '
                         'o‘zini oqlash muddati (SPB) va 20 yillik taxminiy LCOE ni toping. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Yillik yalpi tejam: 155 000 · 1 100 = 170,5 mln so‘m/yil.\n'
                         '>\n'
                         '> 2. Yillik sof foyda: Fyil = 170,5 − 10 = 160,5 mln so‘m/yil.\n'
                         '>\n'
                         '> 3. Oddiy o‘zini oqlash: SPB = 600 / 160,5 ≈ 3,74 yil (3 yil 9 oy!).\n'
                         '>\n'
                         '> 4. 20 yillik taxminiy LCOE (o‘rtacha 148 000 kVt·soat/yil × 20 = 2,96 '
                         'mln kVt·soat):\n'
                         '>\n'
                         '> LCOE = (600 mln + 20 · 10 mln) / 2 960 000 = 800 mln / 2,96 mln ≈ 270 '
                         'so‘m/kVt·soat\n'
                         '>\n'
                         '> (tarmoq tarifidan 4 barobar arzon!).\n'
                         '\n'
                         '## 9-dars bo‘yicha esda tuting\n'
                         '\n'
                         '**PR — stansiya sifatining bosh mezoni:** O‘zbekistonda 75–85 % '
                         'normal/yaxshi, 65 % dan past bo‘lsa nosozlik belgisi. P50 o‘rtacha '
                         'prognoz, P90 (~0,91·P50) esa bank va investorlar uchun ishonchli minimal '
                         'prognozdir. O‘zbekiston korxonalari uchun On-Grid FES o‘rtacha 3,5–4,5 '
                         'yilda o‘zini oqlaydi, 20 yillik LCOE esa tarmoq tarifidan 3–4 barobar '
                         'arzon chiqadi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. PR formulasida nima uchun GHI emas, balki HPOA ishlatiladi?\n'
                         '\n'
                         '2. Agar stansiyaning PR ko‘rsatkichi 1 yil ichida 81 % dan 62 % ga '
                         'tushib ketsa, birinchi nimani\n'
                         '\n'
                         'tekshirasiz?\n'
                         '\n'
                         '3. CAPEX va OPEX tushunchalari nimani anglatadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'PR = \\frac{E_{\\text{real}}}{P_{\\text{kWp}} \\cdot H_{\\text{POA}}}, '
                         '\\qquad LCOE = \\frac{CAPEX + \\sum OPEX}{\\sum E_{\\text{yil}}}, '
                         '\\qquad T_{\\text{qopl}} = \\frac{CAPEX}{F_{\\text{yil}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '26–28-sahifalar.*',
                   'ru': 'FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) '
                         'Dars maqsadi: FES loyihalashning 5 ta amaliy bosqichini, PVsyst '
                         'dasturining asosiy natijalarini (PR, P50/P75/P90), yo‘qotishlar '
                         'balansini hamda LCOE va o‘zini oqlash muddatini (SPB) hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 9.1. FES loyihalashning 5 ta izchil bosqichi\n'
                         '\n'
                         'Z. T. Kenjayev (12-mavzu) va PVsyst 8 qo‘llanmasiga ko‘ra, sifatli '
                         'quyosh stansiyasi loyihasi quyidagi 5 qadamda tayyorlanadi:\n'
                         '\n'
                         '1. Obyektni o‘rganish (Site Survey): Elektr iste’molining 12 oylik '
                         'grafigini olish, tom/yer maydonini\n'
                         '\n'
                         'o‘lchash, tom mustahkamligini (ShNQ 2.01.07), soya manbalarini va '
                         'ulanish nuqtasini (TP/shchit) tekshirish.\n'
                         '\n'
                         '2. Dastlabki quvvat va uskuna tanlash: Panel turi (masalan, 585 Wp '
                         'TOPCon), invertor quvvati\n'
                         '\n'
                         '(DC/AC 120–130 %), stringlar soni va zarur bo‘lsa BESS hajmini '
                         'aniqlash.\n'
                         '\n'
                         '3. Kompyuter simulyatsiyasi (PVsyst / PV*SOL / Global Solar Atlas): '
                         'Hududning ko‘p yillik\n'
                         '\n'
                         'meteorologik ma’lumotlari (Solargis / Meteonorm / NASA POWER), 3D soya '
                         'modeli va barcha yo‘qotishlarni (harorat, kabel, invertor, changlanish) '
                         'hisobga olib yillik generatsiyani aniqlash.\n'
                         '\n'
                         '4. Ishchi loyiha va Texnik Topshiriq (TZ): Bir chiziqli elektr sxema '
                         '(SLD), joylashuv chizmasi\n'
                         '\n'
                         '(AutoCAD), kabellar va himoya jadvali, yerga ulash va chaqmoqdan himoya '
                         'hisobi.\n'
                         '\n'
                         '5. Texnik-iqtisodiy asoslash (TEA): Umumiy investitsiya (CAPEX), yillik '
                         'xizmat xarajati (OPEX),\n'
                         '\n'
                         'o‘zini oqlash muddati (SPB) va 1 kVt·soat elektr tannarxini (LCOE) '
                         'hisoblash.\n'
                         '\n'
                         '![9.1-rasm. FES samaradorlik koeffitsiyenti (PR = 78–84 %) va '
                         "yo'qotishlar balansi (PVsyst)](/lessons/solar/dars09_rasm01.png)\n"
                         '\n'
                         '## 9.2. Unumdorlik koeffitsiyenti (PR) va P50 / P75 / P90\n'
                         '\n'
                         'Stansiyaning qanchalik sifatli loyihalanganini va ishlayotganini '
                         'baholaydigan eng asosiy xalqaro ko‘rsatkich — Performance Ratio (PR) '
                         '(O‘z DSt/IEC 62446-1 va ShNQ 2.04.15-23). PR — stansiyaning real elektr '
                         'ishlab chiqarishini ideal (yo‘qotishsiz) ishlab chiqarishga nisbatidir.\n'
                         '\n'
                         '### 9.1-formula. Unumdorlik koeffitsiyenti (PR), LCOE va oddiy o‘zini '
                         'oqlash (SPB)\n'
                         '\n'
                         'PR = 𝐸AC 𝑃nom · ( 𝐻POA / 1 ) · 100 % LCOE = CAPEX + ∑OPEX ∑𝐸AC SPB = '
                         'CAPE 𝐹yil bu yerda: EAC — hisoblagich o‘lchagan real elektr energiyasi '
                         '(kVt·soat); Pnom — stansiya nominal quvvati (kWp); HPOA — panel '
                         'tekisligiga tushgan nurlanish energiyasi (kVt·soat/m²; 1 kW/m² '
                         'standartga bo‘linadi); Fyil — yillik sof iqtisodiy foyda (so‘m/yil). PR '
                         'qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 80 – 85 % A’lo / '
                         'Yaxshi Zamonaviy TOPCon + to‘g‘ri loyiha + muntazam yuvish\n'
                         '\n'
                         'PR qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 75 – 80 % '
                         'Me’yoriy (Normal) O‘zbekiston issiq va changli iqlimi uchun standart '
                         'ko‘rsatkich 65 – 75 % Pasaygan Changlanish, qisman soya yoki invertor '
                         'cheklovi (clipping) bor < 65 % Nosozlik! Uzilgan string, kuygan '
                         'saqlagich, tarmoq kuchlanishi oshishi yoki jiddiy nuqson Bank kreditlari '
                         'va yirik investorlar uchun PVsyst hisobotida uchta ehtimollik '
                         'ko‘rsatkichi beriladi: P50 — o‘rtacha kutilayotgan yillik generatsiya '
                         '(50 % ehtimol bilan bundan ko‘p); P75 ≈ 0,96 · P50 — konservativ '
                         'prognoz; P90 ≈ 0,91 · P50 — eng noqulay ob-havo yilida ham 90 % ishonch '
                         'bilan kafolatlanadigan minimal generatsiya.\n'
                         '\n'
                         '## 9.1-amaliy masala. 100 kWp korxona FES ning PR ko‘rsatkichini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 100 kWp quyosh stansiyasi 1 yil davomida EAC = 156 000 '
                         'kVt·soat elektr ishlab chiqardi. Shu yilda panel tekisligiga tushgan '
                         'jami quyosh nurlanishi HPOA = 1 950 kVt·soat/m² bo‘ldi. Stansiyaning PR '
                         'qiymatini hisoblab baho bering. Yechish:\n'
                         '>\n'
                         '> 1. Ideal (yo‘qotishsiz) ishlab chiqarish: 100 · 1 950 = 195 000 '
                         'kVt·soat.\n'
                         '>\n'
                         '> 2. PR = (156 000 / 195 000) · 100 % = 80,0 %.\n'
                         '>\n'
                         '> **Xulosa:** PR = 80,0 % — O‘zbekistonning issiq iqlimi uchun juda '
                         'yaxshi ko‘rsatkich (stansiya sog‘lom ishlamoqda).\n'
                         '\n'
                         '## 9.2-amaliy masala. Korxona uchun 100 kWp On-Grid FES ning o‘zini '
                         'oqlash\n'
                         '\n'
                         '> muddati Sharti: 100 kWp On-Grid FES ni «kalit topshirish» narxi CAPEX '
                         '= 600 mln so‘m. Stansiya yiliga 155 000 kVt·soat beradi va hammasi '
                         'korxonaning kunduzgi iste’molida sarflanadi (VMQ-243 II guruh tarifi 1 '
                         '100 so‘m/kVt·soat). Yillik texnik xizmat OPEX = 10 mln so‘m. Oddiy '
                         'o‘zini oqlash muddati (SPB) va 20 yillik taxminiy LCOE ni toping. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Yillik yalpi tejam: 155 000 · 1 100 = 170,5 mln so‘m/yil.\n'
                         '>\n'
                         '> 2. Yillik sof foyda: Fyil = 170,5 − 10 = 160,5 mln so‘m/yil.\n'
                         '>\n'
                         '> 3. Oddiy o‘zini oqlash: SPB = 600 / 160,5 ≈ 3,74 yil (3 yil 9 oy!).\n'
                         '>\n'
                         '> 4. 20 yillik taxminiy LCOE (o‘rtacha 148 000 kVt·soat/yil × 20 = 2,96 '
                         'mln kVt·soat):\n'
                         '>\n'
                         '> LCOE = (600 mln + 20 · 10 mln) / 2 960 000 = 800 mln / 2,96 mln ≈ 270 '
                         'so‘m/kVt·soat\n'
                         '>\n'
                         '> (tarmoq tarifidan 4 barobar arzon!).\n'
                         '\n'
                         '## 9-dars bo‘yicha esda tuting\n'
                         '\n'
                         '**PR — stansiya sifatining bosh mezoni:** O‘zbekistonda 75–85 % '
                         'normal/yaxshi, 65 % dan past bo‘lsa nosozlik belgisi. P50 o‘rtacha '
                         'prognoz, P90 (~0,91·P50) esa bank va investorlar uchun ishonchli minimal '
                         'prognozdir. O‘zbekiston korxonalari uchun On-Grid FES o‘rtacha 3,5–4,5 '
                         'yilda o‘zini oqlaydi, 20 yillik LCOE esa tarmoq tarifidan 3–4 barobar '
                         'arzon chiqadi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. PR formulasida nima uchun GHI emas, balki HPOA ishlatiladi?\n'
                         '\n'
                         '2. Agar stansiyaning PR ko‘rsatkichi 1 yil ichida 81 % dan 62 % ga '
                         'tushib ketsa, birinchi nimani\n'
                         '\n'
                         'tekshirasiz?\n'
                         '\n'
                         '3. CAPEX va OPEX tushunchalari nimani anglatadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'PR = \\frac{E_{\\text{real}}}{P_{\\text{kWp}} \\cdot H_{\\text{POA}}}, '
                         '\\qquad LCOE = \\frac{CAPEX + \\sum OPEX}{\\sum E_{\\text{yil}}}, '
                         '\\qquad T_{\\text{qopl}} = \\frac{CAPEX}{F_{\\text{yil}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '26–28-sahifalar.*',
                   'en': 'FES loyihalash, PVsyst, PR koeffitsiyenti va iqtisodiy baholash (LCOE) '
                         'Dars maqsadi: FES loyihalashning 5 ta amaliy bosqichini, PVsyst '
                         'dasturining asosiy natijalarini (PR, P50/P75/P90), yo‘qotishlar '
                         'balansini hamda LCOE va o‘zini oqlash muddatini (SPB) hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 9.1. FES loyihalashning 5 ta izchil bosqichi\n'
                         '\n'
                         'Z. T. Kenjayev (12-mavzu) va PVsyst 8 qo‘llanmasiga ko‘ra, sifatli '
                         'quyosh stansiyasi loyihasi quyidagi 5 qadamda tayyorlanadi:\n'
                         '\n'
                         '1. Obyektni o‘rganish (Site Survey): Elektr iste’molining 12 oylik '
                         'grafigini olish, tom/yer maydonini\n'
                         '\n'
                         'o‘lchash, tom mustahkamligini (ShNQ 2.01.07), soya manbalarini va '
                         'ulanish nuqtasini (TP/shchit) tekshirish.\n'
                         '\n'
                         '2. Dastlabki quvvat va uskuna tanlash: Panel turi (masalan, 585 Wp '
                         'TOPCon), invertor quvvati\n'
                         '\n'
                         '(DC/AC 120–130 %), stringlar soni va zarur bo‘lsa BESS hajmini '
                         'aniqlash.\n'
                         '\n'
                         '3. Kompyuter simulyatsiyasi (PVsyst / PV*SOL / Global Solar Atlas): '
                         'Hududning ko‘p yillik\n'
                         '\n'
                         'meteorologik ma’lumotlari (Solargis / Meteonorm / NASA POWER), 3D soya '
                         'modeli va barcha yo‘qotishlarni (harorat, kabel, invertor, changlanish) '
                         'hisobga olib yillik generatsiyani aniqlash.\n'
                         '\n'
                         '4. Ishchi loyiha va Texnik Topshiriq (TZ): Bir chiziqli elektr sxema '
                         '(SLD), joylashuv chizmasi\n'
                         '\n'
                         '(AutoCAD), kabellar va himoya jadvali, yerga ulash va chaqmoqdan himoya '
                         'hisobi.\n'
                         '\n'
                         '5. Texnik-iqtisodiy asoslash (TEA): Umumiy investitsiya (CAPEX), yillik '
                         'xizmat xarajati (OPEX),\n'
                         '\n'
                         'o‘zini oqlash muddati (SPB) va 1 kVt·soat elektr tannarxini (LCOE) '
                         'hisoblash.\n'
                         '\n'
                         '![9.1-rasm. FES samaradorlik koeffitsiyenti (PR = 78–84 %) va '
                         "yo'qotishlar balansi (PVsyst)](/lessons/solar/dars09_rasm01.png)\n"
                         '\n'
                         '## 9.2. Unumdorlik koeffitsiyenti (PR) va P50 / P75 / P90\n'
                         '\n'
                         'Stansiyaning qanchalik sifatli loyihalanganini va ishlayotganini '
                         'baholaydigan eng asosiy xalqaro ko‘rsatkich — Performance Ratio (PR) '
                         '(O‘z DSt/IEC 62446-1 va ShNQ 2.04.15-23). PR — stansiyaning real elektr '
                         'ishlab chiqarishini ideal (yo‘qotishsiz) ishlab chiqarishga nisbatidir.\n'
                         '\n'
                         '### 9.1-formula. Unumdorlik koeffitsiyenti (PR), LCOE va oddiy o‘zini '
                         'oqlash (SPB)\n'
                         '\n'
                         'PR = 𝐸AC 𝑃nom · ( 𝐻POA / 1 ) · 100 % LCOE = CAPEX + ∑OPEX ∑𝐸AC SPB = '
                         'CAPE 𝐹yil bu yerda: EAC — hisoblagich o‘lchagan real elektr energiyasi '
                         '(kVt·soat); Pnom — stansiya nominal quvvati (kWp); HPOA — panel '
                         'tekisligiga tushgan nurlanish energiyasi (kVt·soat/m²; 1 kW/m² '
                         'standartga bo‘linadi); Fyil — yillik sof iqtisodiy foyda (so‘m/yil). PR '
                         'qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 80 – 85 % A’lo / '
                         'Yaxshi Zamonaviy TOPCon + to‘g‘ri loyiha + muntazam yuvish\n'
                         '\n'
                         'PR qiymati (O‘zbekiston iqlimi) Baho Muhandislik xulosasi 75 – 80 % '
                         'Me’yoriy (Normal) O‘zbekiston issiq va changli iqlimi uchun standart '
                         'ko‘rsatkich 65 – 75 % Pasaygan Changlanish, qisman soya yoki invertor '
                         'cheklovi (clipping) bor < 65 % Nosozlik! Uzilgan string, kuygan '
                         'saqlagich, tarmoq kuchlanishi oshishi yoki jiddiy nuqson Bank kreditlari '
                         'va yirik investorlar uchun PVsyst hisobotida uchta ehtimollik '
                         'ko‘rsatkichi beriladi: P50 — o‘rtacha kutilayotgan yillik generatsiya '
                         '(50 % ehtimol bilan bundan ko‘p); P75 ≈ 0,96 · P50 — konservativ '
                         'prognoz; P90 ≈ 0,91 · P50 — eng noqulay ob-havo yilida ham 90 % ishonch '
                         'bilan kafolatlanadigan minimal generatsiya.\n'
                         '\n'
                         '## 9.1-amaliy masala. 100 kWp korxona FES ning PR ko‘rsatkichini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 100 kWp quyosh stansiyasi 1 yil davomida EAC = 156 000 '
                         'kVt·soat elektr ishlab chiqardi. Shu yilda panel tekisligiga tushgan '
                         'jami quyosh nurlanishi HPOA = 1 950 kVt·soat/m² bo‘ldi. Stansiyaning PR '
                         'qiymatini hisoblab baho bering. Yechish:\n'
                         '>\n'
                         '> 1. Ideal (yo‘qotishsiz) ishlab chiqarish: 100 · 1 950 = 195 000 '
                         'kVt·soat.\n'
                         '>\n'
                         '> 2. PR = (156 000 / 195 000) · 100 % = 80,0 %.\n'
                         '>\n'
                         '> **Xulosa:** PR = 80,0 % — O‘zbekistonning issiq iqlimi uchun juda '
                         'yaxshi ko‘rsatkich (stansiya sog‘lom ishlamoqda).\n'
                         '\n'
                         '## 9.2-amaliy masala. Korxona uchun 100 kWp On-Grid FES ning o‘zini '
                         'oqlash\n'
                         '\n'
                         '> muddati Sharti: 100 kWp On-Grid FES ni «kalit topshirish» narxi CAPEX '
                         '= 600 mln so‘m. Stansiya yiliga 155 000 kVt·soat beradi va hammasi '
                         'korxonaning kunduzgi iste’molida sarflanadi (VMQ-243 II guruh tarifi 1 '
                         '100 so‘m/kVt·soat). Yillik texnik xizmat OPEX = 10 mln so‘m. Oddiy '
                         'o‘zini oqlash muddati (SPB) va 20 yillik taxminiy LCOE ni toping. '
                         'Yechish:\n'
                         '>\n'
                         '> 1. Yillik yalpi tejam: 155 000 · 1 100 = 170,5 mln so‘m/yil.\n'
                         '>\n'
                         '> 2. Yillik sof foyda: Fyil = 170,5 − 10 = 160,5 mln so‘m/yil.\n'
                         '>\n'
                         '> 3. Oddiy o‘zini oqlash: SPB = 600 / 160,5 ≈ 3,74 yil (3 yil 9 oy!).\n'
                         '>\n'
                         '> 4. 20 yillik taxminiy LCOE (o‘rtacha 148 000 kVt·soat/yil × 20 = 2,96 '
                         'mln kVt·soat):\n'
                         '>\n'
                         '> LCOE = (600 mln + 20 · 10 mln) / 2 960 000 = 800 mln / 2,96 mln ≈ 270 '
                         'so‘m/kVt·soat\n'
                         '>\n'
                         '> (tarmoq tarifidan 4 barobar arzon!).\n'
                         '\n'
                         '## 9-dars bo‘yicha esda tuting\n'
                         '\n'
                         '**PR — stansiya sifatining bosh mezoni:** O‘zbekistonda 75–85 % '
                         'normal/yaxshi, 65 % dan past bo‘lsa nosozlik belgisi. P50 o‘rtacha '
                         'prognoz, P90 (~0,91·P50) esa bank va investorlar uchun ishonchli minimal '
                         'prognozdir. O‘zbekiston korxonalari uchun On-Grid FES o‘rtacha 3,5–4,5 '
                         'yilda o‘zini oqlaydi, 20 yillik LCOE esa tarmoq tarifidan 3–4 barobar '
                         'arzon chiqadi. O‘zini tekshirish savollari:\n'
                         '\n'
                         '1. PR formulasida nima uchun GHI emas, balki HPOA ishlatiladi?\n'
                         '\n'
                         '2. Agar stansiyaning PR ko‘rsatkichi 1 yil ichida 81 % dan 62 % ga '
                         'tushib ketsa, birinchi nimani\n'
                         '\n'
                         'tekshirasiz?\n'
                         '\n'
                         '3. CAPEX va OPEX tushunchalari nimani anglatadi?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         'PR = \\frac{E_{\\text{real}}}{P_{\\text{kWp}} \\cdot H_{\\text{POA}}}, '
                         '\\qquad LCOE = \\frac{CAPEX + \\sum OPEX}{\\sum E_{\\text{yil}}}, '
                         '\\qquad T_{\\text{qopl}} = \\frac{CAPEX}{F_{\\text{yil}}}\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '26–28-sahifalar.*'},
  'quiz_data': [{'id': 's9_q1',
                 'question_i18n': {'uz': '100 kWp FES bir yilda E_AC = 156 000 kVt·soat elektr '
                                         'berdi, H_POA = 1 950 kVt·soat/m². PR koeffitsiyenti '
                                         'qancha?',
                                   'ru': 'ФЭС 100 кВтp выработала 156 000 кВт·ч за год при H_POA = '
                                         '1 950 кВт·ч/м². Чему равен PR?',
                                   'en': 'A 100 kWp PV plant generated 156,000 kWh with H_POA = '
                                         '1,950 kWh/m². What is its PR?'},
                 'options_i18n': {'uz': ['65,0%', '72,5%', '80,0%', '91,0%'],
                                  'ru': ['65,0%', '72,5%', '80,0%', '91,0%'],
                                  'en': ['65.0%', '72.5%', '80.0%', '91.0%']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Ideal generatsiya = 100 · 1 950 = 195 000 kVt·soat; '
                                            'PR = (156 000 / 195 000) · 100% = 80,0%.',
                                      'ru': 'Идеальная выработка = 195 000 кВт·ч; PR = (156 000 / '
                                            '195 000) · 100% = 80,0%.',
                                      'en': 'Ideal yield = 195,000 kWh; PR = (156,000 / 195,000) × '
                                            '100% = 80.0%.'}},
                {'id': 's9_q2',
                 'question_i18n': {'uz': 'O‘zbekiston iqlimida stansiyaning PR ko‘rsatkichi 65% '
                                         'dan pastga tushsa, bu nimani anglatadi?',
                                   'ru': 'О чём свидетельствует падение PR солнечной станции ниже '
                                         '65% в климате Узбекистана?',
                                   'en': 'What does a Performance Ratio (PR) below 65% indicate in '
                                         "Uzbekistan's climate?"},
                 'options_i18n': {'uz': ['A’lo ishlash',
                                         'Me’yoriy holat',
                                         'Nosozlik (uzilgan string, kuygan saqlagich yoki tarmoq '
                                         'kuchlanishi oshishi)',
                                         'Kafolat muddati tugagani'],
                                  'ru': ['Отличная работа',
                                         'Нормальный режим',
                                         'Неисправность (обрыв стринга, сгоревший предохранитель '
                                         'или перенапряжение сети)',
                                         'Окончание гарантии'],
                                  'en': ['Excellent operation',
                                         'Normal performance',
                                         'Fault (open string, blown fuse, or grid overvoltage '
                                         'tripping)',
                                         'Warranty expiration']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'PR < 65% jiddiy texnik nosozlik belgisidir va zudlik '
                                            'bilan diagnostika talab qiladi.',
                                      'ru': 'PR < 65% указывает на серьёзную неисправность и '
                                            'требует немедленной диагностики.',
                                      'en': 'PR < 65% signals a serious technical fault requiring '
                                            'immediate inspection.'}},
                {'id': 's9_q3',
                 'question_i18n': {'uz': 'PVsyst hisobotida bank va investorlar uchun eng noqulay '
                                         'yilda ham 90% ishonch bilan kafolatlanadigan minimal '
                                         'generatsiya qaysi ko‘rsatkich?',
                                   'ru': 'Какой показатель PVsyst отражает минимальную выработку с '
                                         '90% вероятностью для банков и инвесторов?',
                                   'en': 'Which PVsyst probability metric represents the '
                                         '90%-confidence bankable minimum annual yield?'},
                 'options_i18n': {'uz': ['P10', 'P50', 'P75', 'P90 (≈ 0,91 · P50)'],
                                  'ru': ['P10', 'P50', 'P75', 'P90 (≈ 0,91 · P50)'],
                                  'en': ['P10', 'P50', 'P75', 'P90 (≈ 0.91 · P50)']},
                 'correct_index': 3,
                 'explanation_i18n': {'uz': 'P90 (≈ 0,91 · P50) — bank kreditlari uchun eng '
                                            'konservativ va ishonchli minimal prognoz.',
                                      'ru': 'P90 (≈ 0,91 · P50) используется банками для оценки '
                                            'гарантированного минимума выработки.',
                                      'en': 'P90 (≈ 0.91 × P50) is the conservative minimum yield '
                                            'banks rely on for project financing.'}},
                {'id': 's9_q4',
                 'question_i18n': {'uz': 'LCOE (Levelized Cost of Electricity) nimani ifodalaydi?',
                                   'ru': 'Что показывает показатель LCOE (нормированная стоимость '
                                         'электроэнергии)?',
                                   'en': 'What does LCOE (Levelized Cost of Electricity) '
                                         'represent?'},
                 'options_i18n': {'uz': ['Stansiyaning faqat 1-yilgi narxi',
                                         'Butun xizmat muddati davomida ishlab chiqarilgan 1 '
                                         'kVt·soat elektr energiyasining o‘rtacha tannarxi',
                                         'Invertor FIK qiymati',
                                         'Yerga ulash qarshiligi'],
                                  'ru': ['Стоимость станции за 1 год',
                                         'Средняя себестоимость 1 кВт·ч электроэнергии за весь '
                                         'срок службы станции',
                                         'КПД инвертора',
                                         'Сопротивление заземления'],
                                  'en': ['First-year equipment cost only',
                                         'Average lifecycle cost per kWh generated over the '
                                         "plant's lifetime",
                                         'Inverter efficiency',
                                         'Grounding resistance']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'LCOE = (CAPEX + ΣOPEX) / ΣE_AC — butun xizmat muddati '
                                            'bo‘yicha 1 kVt·soat elektr tannarxi.',
                                      'ru': 'LCOE = (CAPEX + ΣOPEX) / ΣE_AC — полная себестоимость '
                                            '1 кВт·ч за весь срок службы.',
                                      'en': 'LCOE = (CAPEX + ΣOPEX) / ΣE_AC measures the lifetime '
                                            'cost per kWh produced.'}},
                {'id': 's9_q5',
                 'question_i18n': {'uz': 'CAPEX = 600 mln so‘m va yillik sof foyda F_yil = 160,5 '
                                         'mln so‘m bo‘lsa, oddiy o‘zini oqlash muddati (SPB) '
                                         'qancha?',
                                   'ru': 'При CAPEX = 600 млн сум и чистой годовой выгоде 160,5 '
                                         'млн сум чему равен простой срок окупаемости (SPB)?',
                                   'en': 'With CAPEX = 600M UZS and annual net savings of 160.5M '
                                         'UZS, what is the simple payback period (SPB)?'},
                 'options_i18n': {'uz': ['1,5 yil', '3,74 yil (3 yil 9 oy)', '6,2 yil', '10,0 yil'],
                                  'ru': ['1,5 года',
                                         '3,74 года (3 года 9 месяцев)',
                                         '6,2 года',
                                         '10,0 лет'],
                                  'en': ['1.5 years',
                                         '3.74 years (3 yr 9 mo)',
                                         '6.2 years',
                                         '10.0 years']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'SPB = 600 / 160,5 ≈ 3,74 yil.',
                                      'ru': 'SPB = 600 / 160,5 ≈ 3,74 года.',
                                      'en': 'SPB = 600 / 160.5 ≈ 3.74 years.'}}]},
 {'order_index': 10,
  'title_i18n': {'uz': '10-dars. FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va '
                       'xavfsizlik',
                 'ru': 'Урок 10. Пусконаладка ФЭС (IEC 62446-1), техобслуживание (O&M) и '
                       'электробезопасность',
                 'en': 'Lesson 10. PV Commissioning (IEC 62446-1), O&M Maintenance, and Electrical '
                       'Safety'},
  'content_i18n': {'uz': 'FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va '
                         'xavfsizlik Dars maqsadi: Stansiyani ishga tushirishdan oldingi majburiy '
                         'testlarni (O‘z DSt/IEC 62446-1), panellarni xavfsiz yuvish qoidalarini, '
                         'termografiya va hot-spot aniqlashni hamda invertor xatolarini bartaraf '
                         'etishni o‘rganish.\n'
                         '\n'
                         '## 10.1. Ishga tushirishdan oldingi sinovlar (O‘z DSt/IEC 62446-\n'
                         '\n'
                         '1:2021) Quyosh stansiyasi montaj qilib bo‘lingach, uni shunchaki «yoqib '
                         'qo‘yish» xavfli. O‘z DSt/IEC 62446-1:2021 va Kenjayev (13-mavzu) '
                         'talablariga ko‘ra, har bir FES ishga tushirishdan oldin 5 ta asosiy '
                         'tekshiruvdan o‘tkazilib, sinov protokoli tuzilishi shart:\n'
                         '\n'
                         '1. Vizual tekshiruv: Panellarda yoriq yo‘qligi, MC4 ulagichlarning '
                         'zichligi (turli markadagi MC4\n'
                         '\n'
                         'larni aralashtirmaslik!), kabellar UV himoyasida ekani va '
                         'ogohlantiruvchi belgilar mavjudligi.\n'
                         '\n'
                         '2. Yerga ulash qarshiligi (RPE): Maxsus o‘lchov asbobi bilan '
                         'tekshiriladi — me’yor R ≤ 4 Ω.\n'
                         '\n'
                         '3. Qutblilik va salt yurish kuchlanishi (Voc): Har bir stringning '
                         'plyus/minus qutbi to‘g‘riligi va bir\n'
                         '\n'
                         'xil stringlar kuchlanishi o‘rtasidagi farq ≤ 5 % ekani tekshiriladi.\n'
                         '\n'
                         '4. Izolyatsiya qarshiligi (Riso): Megohmmetr bilan DC kabellar '
                         'izolyatsiyasi o‘lchanadi — me’yor\n'
                         '\n'
                         'Riso > 1 MΩ (agar past bo‘lsa, kabel qirilgan yoki namlik kirgan!).\n'
                         '\n'
                         '5. Ishchi tok va termografiya (Teplovizor): Stansiya yoqilgach, tok '
                         'qisqichi bilan har bir string toki\n'
                         '\n'
                         'tekshiriladi va teplovizor orqali qiziyotgan nuqtalar (hot-spot, bo‘sh '
                         'tortilgan klemmalar) aniqlanadi.\n'
                         '\n'
                         '![10.1-rasm. FES sinov (IEC 62446-1), termografiya diagnostikasi va '
                         'ekspluatatsiya (O&M) sikli](/lessons/solar/dars10_rasm01.png)\n'
                         '\n'
                         '## 10.2. Panellarni yuvish va muntazam texnik xizmat (O&M)\n'
                         '\n'
                         'O‘zbekistonning quruq va changli iqlimida (ayniqsa bahor-yoz oylarida) '
                         'yuvilmagan panellar chang qatlami tufayli 10–25 % gacha energiya '
                         'yo‘qotadi (Kenjayev, 14-mavzu). Ammo panellarni noto‘g‘ri yuvish ularga '
                         'mikro-yoriq tushiradi va shishasini xiralashtiradi! Quyidagi 4 ta qat’iy '
                         'qoidaga amal qiling: Yuvish parametri Ruxsat etilgan me’yor Qoida '
                         'buzilsa nima bo‘ladi? Yuvish vaqti va harorat Erta tong yoki kechqurun; '
                         'ΔT ≤ 10 °C Qizigan (+65 °C) panelga sovuq suv sepilsa termoshok bo‘lib '
                         'oyna darz ketadi! Suv sifati (pH) Yumshoq/toza suv, pH = 6,5 – 8,5 '
                         'Qattiq sho‘r suv oynada oq tuz qatlami qoldirib yorug‘likni to‘sadi Suv '
                         'bosimi ≤ 0,7 MPa (7 bar) Kuchli Karcher bosimi kremniy elementlarda '
                         'ko‘rinmas mikro-yoriqlar hosil qiladi\n'
                         '\n'
                         'Yuvish parametri Ruxsat etilgan me’yor Qoida buzilsa nima bo‘ladi? '
                         'Asbob-uskuna Yumshoq neylon cho‘tka, rezina sidirgich Qattiq cho‘tka va '
                         'abraziv kukun oynaning antirefleks qoplamasini qirib tashlaydi\n'
                         '\n'
                         '## 10.3. Ko‘p uchraydigan nosozliklar va yong‘in xavfsizligi\n'
                         '\n'
                         'Amaliyotda (Kenjayev 14-mavzu) FES dagi uzilishlarning 80 % i uchta '
                         'oddiy sababga borib taqaladi: (1) Tarmoq kuchlanishi oshib ketishi '
                         '(masalan, Deye 3-fazali invertorlarda F41/F45 xatosi — AC kuchlanish '
                         'me’yordan chiqqanda invertor o‘chib-yonib «zig-zag» grafik beradi); (2) '
                         'DC izolyatsiya xatosi (masalan, F24 — yomg‘irda namlangan ulagich yoki '
                         'shikastlangan kabel); (3) Bo‘sh tortilgan MC4 ulagichlar va DC klemmalar '
                         '— FES lardagi yong‘inlarning 1-raqamli sababchisi! Shuning uchun yilda '
                         'kamida 1 marta barcha AC/DC klemmalarni tortib tekshirish va teplovizor '
                         'ko‘rigidan o‘tkazish shart. Elektr xavfsizligi: Quyosh panelini '
                         '«o‘chirib» bo‘lmaydi! Invertor o‘chirilgan bo‘lsa ham, quyosh nuri '
                         'tushib turgan har qanday lahzada panellar va DC kabellarda 600–1000 V '
                         'doimiy kuchlanish mavjud bo‘ladi! Yuklama ostida (tok oqib turganda) MC4 '
                         'ulagichni uzish kuchli elektr yoyi va kuyishga olib keladi — avval '
                         'albatta AC avtomatni, keyin DC uzgichni o‘chiring, faqat shundan so‘ng '
                         'dielektrik qo‘lqop bilan ishlang.\n'
                         '\n'
                         '## 10.1-amaliy masala. Changlanishdan yo‘qotilayotgan pulni hisoblash\n'
                         '\n'
                         '> **Sharti:** 50 kWp korxona FES i yozning 4 oyida (oyiga o‘rtacha 8 500 '
                         'kVt·soat) chang tufayli 15 % kam energiya bermoqda. Tarif 1 100 '
                         'so‘m/kVt·soat. 4 oylik yo‘qotish qancha so‘mni tashkil etadi va oyiga 1 '
                         'marta yuvish (400 000 so‘m/marta) o‘zini oqlaydimi? Yechish:\n'
                         '>\n'
                         '> 1. 4 oylik normal generatsiya: 4 · 8 500 = 34 000 kVt·soat.\n'
                         '>\n'
                         '> 2. 15 % chang yo‘qotishi: 34 000 · 0,15 = 5 100 kVt·soat.\n'
                         '>\n'
                         '> 3. Pul yo‘qotishi: 5 100 · 1 100 = 5 610 000 so‘m.\n'
                         '>\n'
                         '> 4. 4 marta yuvish xarajati: 4 · 400 000 = 1 600 000 so‘m → sof foyda '
                         '+4,01 mln so‘m!\n'
                         '\n'
                         '## 10.2-amaliy masala. Ishga tushirishda stringlar muvozanatini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 3 ta bir xil 16-panelli stringning salt yurish '
                         'kuchlanishlari o‘lchandi: 1-string = 762 V, 2- string = 760 V, 3-string '
                         '= 712 V. Qaysi stringda muammo bor va nima bo‘lgan? Yechish:\n'
                         '>\n'
                         '> 1. 1- va 2-string farqi: (762 − 760) / 762 = 0,26 % (≤ 5 %, normal).\n'
                         '>\n'
                         '> 2. 3-string farqi: 762 − 712 = 50 V (6,6 % > 5 %, nosozlik!).\n'
                         '>\n'
                         '> 3. Diagnostika: Bitta panelning Voc ≈ 48–50 V bo‘lgani uchun, '
                         '3-stringda 1 ta panel ulanmay\n'
                         '>\n'
                         '> qolib ketgan yoki bitta panel butunlay ishdan chiqqan!\n'
                         '\n'
                         '## 10-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Ishga tushirishda O‘z DSt/IEC 62446-1 bo‘yicha RPE ≤ 4 Ω, Riso > 1 MΩ, '
                         'qutblilik va stringlar farqi (≤ 5 %) albatta o‘lchanadi. Panellar faqat '
                         'salqin paytda (ΔT ≤ 10 °C), yumshoq suv (pH 6,5–8,5) va past bosimda (≤ '
                         '0,7 MPa) yuviladi. Yuklama ostida hech qachon MC4 ulagichni uzmang — '
                         'avval AC avtomat, keyin DC uzgich o‘chiriladi. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Nega yozgi peshinda quyosh paneliga sovuq suv sepib yuvish qat’iyan '
                         'taqiqlanadi?\n'
                         '\n'
                         '2. Izolyatsiya qarshiligi Riso 1 MΩ dan past chiqsa, stansiyani ishga '
                         'tushirish mumkinmi?\n'
                         '\n'
                         '3. FES da yong‘in chiqishining eng ko‘p uchraydigan texnik sababi nima?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         '\\Delta V_{oc}\\% = \\frac{|V_{oc,i} - \\bar{V}_{oc}|}{\\bar{V}_{oc}} '
                         '\\cdot 100\\% \\le 5\\%, \\qquad R_{\\text{iso}} \\ge '
                         '1\\;\\text{M}\\Omega\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '29–31-sahifalar.*',
                   'ru': 'FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va '
                         'xavfsizlik Dars maqsadi: Stansiyani ishga tushirishdan oldingi majburiy '
                         'testlarni (O‘z DSt/IEC 62446-1), panellarni xavfsiz yuvish qoidalarini, '
                         'termografiya va hot-spot aniqlashni hamda invertor xatolarini bartaraf '
                         'etishni o‘rganish.\n'
                         '\n'
                         '## 10.1. Ishga tushirishdan oldingi sinovlar (O‘z DSt/IEC 62446-\n'
                         '\n'
                         '1:2021) Quyosh stansiyasi montaj qilib bo‘lingach, uni shunchaki «yoqib '
                         'qo‘yish» xavfli. O‘z DSt/IEC 62446-1:2021 va Kenjayev (13-mavzu) '
                         'talablariga ko‘ra, har bir FES ishga tushirishdan oldin 5 ta asosiy '
                         'tekshiruvdan o‘tkazilib, sinov protokoli tuzilishi shart:\n'
                         '\n'
                         '1. Vizual tekshiruv: Panellarda yoriq yo‘qligi, MC4 ulagichlarning '
                         'zichligi (turli markadagi MC4\n'
                         '\n'
                         'larni aralashtirmaslik!), kabellar UV himoyasida ekani va '
                         'ogohlantiruvchi belgilar mavjudligi.\n'
                         '\n'
                         '2. Yerga ulash qarshiligi (RPE): Maxsus o‘lchov asbobi bilan '
                         'tekshiriladi — me’yor R ≤ 4 Ω.\n'
                         '\n'
                         '3. Qutblilik va salt yurish kuchlanishi (Voc): Har bir stringning '
                         'plyus/minus qutbi to‘g‘riligi va bir\n'
                         '\n'
                         'xil stringlar kuchlanishi o‘rtasidagi farq ≤ 5 % ekani tekshiriladi.\n'
                         '\n'
                         '4. Izolyatsiya qarshiligi (Riso): Megohmmetr bilan DC kabellar '
                         'izolyatsiyasi o‘lchanadi — me’yor\n'
                         '\n'
                         'Riso > 1 MΩ (agar past bo‘lsa, kabel qirilgan yoki namlik kirgan!).\n'
                         '\n'
                         '5. Ishchi tok va termografiya (Teplovizor): Stansiya yoqilgach, tok '
                         'qisqichi bilan har bir string toki\n'
                         '\n'
                         'tekshiriladi va teplovizor orqali qiziyotgan nuqtalar (hot-spot, bo‘sh '
                         'tortilgan klemmalar) aniqlanadi.\n'
                         '\n'
                         '![10.1-rasm. FES sinov (IEC 62446-1), termografiya diagnostikasi va '
                         'ekspluatatsiya (O&M) sikli](/lessons/solar/dars10_rasm01.png)\n'
                         '\n'
                         '## 10.2. Panellarni yuvish va muntazam texnik xizmat (O&M)\n'
                         '\n'
                         'O‘zbekistonning quruq va changli iqlimida (ayniqsa bahor-yoz oylarida) '
                         'yuvilmagan panellar chang qatlami tufayli 10–25 % gacha energiya '
                         'yo‘qotadi (Kenjayev, 14-mavzu). Ammo panellarni noto‘g‘ri yuvish ularga '
                         'mikro-yoriq tushiradi va shishasini xiralashtiradi! Quyidagi 4 ta qat’iy '
                         'qoidaga amal qiling: Yuvish parametri Ruxsat etilgan me’yor Qoida '
                         'buzilsa nima bo‘ladi? Yuvish vaqti va harorat Erta tong yoki kechqurun; '
                         'ΔT ≤ 10 °C Qizigan (+65 °C) panelga sovuq suv sepilsa termoshok bo‘lib '
                         'oyna darz ketadi! Suv sifati (pH) Yumshoq/toza suv, pH = 6,5 – 8,5 '
                         'Qattiq sho‘r suv oynada oq tuz qatlami qoldirib yorug‘likni to‘sadi Suv '
                         'bosimi ≤ 0,7 MPa (7 bar) Kuchli Karcher bosimi kremniy elementlarda '
                         'ko‘rinmas mikro-yoriqlar hosil qiladi\n'
                         '\n'
                         'Yuvish parametri Ruxsat etilgan me’yor Qoida buzilsa nima bo‘ladi? '
                         'Asbob-uskuna Yumshoq neylon cho‘tka, rezina sidirgich Qattiq cho‘tka va '
                         'abraziv kukun oynaning antirefleks qoplamasini qirib tashlaydi\n'
                         '\n'
                         '## 10.3. Ko‘p uchraydigan nosozliklar va yong‘in xavfsizligi\n'
                         '\n'
                         'Amaliyotda (Kenjayev 14-mavzu) FES dagi uzilishlarning 80 % i uchta '
                         'oddiy sababga borib taqaladi: (1) Tarmoq kuchlanishi oshib ketishi '
                         '(masalan, Deye 3-fazali invertorlarda F41/F45 xatosi — AC kuchlanish '
                         'me’yordan chiqqanda invertor o‘chib-yonib «zig-zag» grafik beradi); (2) '
                         'DC izolyatsiya xatosi (masalan, F24 — yomg‘irda namlangan ulagich yoki '
                         'shikastlangan kabel); (3) Bo‘sh tortilgan MC4 ulagichlar va DC klemmalar '
                         '— FES lardagi yong‘inlarning 1-raqamli sababchisi! Shuning uchun yilda '
                         'kamida 1 marta barcha AC/DC klemmalarni tortib tekshirish va teplovizor '
                         'ko‘rigidan o‘tkazish shart. Elektr xavfsizligi: Quyosh panelini '
                         '«o‘chirib» bo‘lmaydi! Invertor o‘chirilgan bo‘lsa ham, quyosh nuri '
                         'tushib turgan har qanday lahzada panellar va DC kabellarda 600–1000 V '
                         'doimiy kuchlanish mavjud bo‘ladi! Yuklama ostida (tok oqib turganda) MC4 '
                         'ulagichni uzish kuchli elektr yoyi va kuyishga olib keladi — avval '
                         'albatta AC avtomatni, keyin DC uzgichni o‘chiring, faqat shundan so‘ng '
                         'dielektrik qo‘lqop bilan ishlang.\n'
                         '\n'
                         '## 10.1-amaliy masala. Changlanishdan yo‘qotilayotgan pulni hisoblash\n'
                         '\n'
                         '> **Sharti:** 50 kWp korxona FES i yozning 4 oyida (oyiga o‘rtacha 8 500 '
                         'kVt·soat) chang tufayli 15 % kam energiya bermoqda. Tarif 1 100 '
                         'so‘m/kVt·soat. 4 oylik yo‘qotish qancha so‘mni tashkil etadi va oyiga 1 '
                         'marta yuvish (400 000 so‘m/marta) o‘zini oqlaydimi? Yechish:\n'
                         '>\n'
                         '> 1. 4 oylik normal generatsiya: 4 · 8 500 = 34 000 kVt·soat.\n'
                         '>\n'
                         '> 2. 15 % chang yo‘qotishi: 34 000 · 0,15 = 5 100 kVt·soat.\n'
                         '>\n'
                         '> 3. Pul yo‘qotishi: 5 100 · 1 100 = 5 610 000 so‘m.\n'
                         '>\n'
                         '> 4. 4 marta yuvish xarajati: 4 · 400 000 = 1 600 000 so‘m → sof foyda '
                         '+4,01 mln so‘m!\n'
                         '\n'
                         '## 10.2-amaliy masala. Ishga tushirishda stringlar muvozanatini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 3 ta bir xil 16-panelli stringning salt yurish '
                         'kuchlanishlari o‘lchandi: 1-string = 762 V, 2- string = 760 V, 3-string '
                         '= 712 V. Qaysi stringda muammo bor va nima bo‘lgan? Yechish:\n'
                         '>\n'
                         '> 1. 1- va 2-string farqi: (762 − 760) / 762 = 0,26 % (≤ 5 %, normal).\n'
                         '>\n'
                         '> 2. 3-string farqi: 762 − 712 = 50 V (6,6 % > 5 %, nosozlik!).\n'
                         '>\n'
                         '> 3. Diagnostika: Bitta panelning Voc ≈ 48–50 V bo‘lgani uchun, '
                         '3-stringda 1 ta panel ulanmay\n'
                         '>\n'
                         '> qolib ketgan yoki bitta panel butunlay ishdan chiqqan!\n'
                         '\n'
                         '## 10-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Ishga tushirishda O‘z DSt/IEC 62446-1 bo‘yicha RPE ≤ 4 Ω, Riso > 1 MΩ, '
                         'qutblilik va stringlar farqi (≤ 5 %) albatta o‘lchanadi. Panellar faqat '
                         'salqin paytda (ΔT ≤ 10 °C), yumshoq suv (pH 6,5–8,5) va past bosimda (≤ '
                         '0,7 MPa) yuviladi. Yuklama ostida hech qachon MC4 ulagichni uzmang — '
                         'avval AC avtomat, keyin DC uzgich o‘chiriladi. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Nega yozgi peshinda quyosh paneliga sovuq suv sepib yuvish qat’iyan '
                         'taqiqlanadi?\n'
                         '\n'
                         '2. Izolyatsiya qarshiligi Riso 1 MΩ dan past chiqsa, stansiyani ishga '
                         'tushirish mumkinmi?\n'
                         '\n'
                         '3. FES da yong‘in chiqishining eng ko‘p uchraydigan texnik sababi nima?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         '\\Delta V_{oc}\\% = \\frac{|V_{oc,i} - \\bar{V}_{oc}|}{\\bar{V}_{oc}} '
                         '\\cdot 100\\% \\le 5\\%, \\qquad R_{\\text{iso}} \\ge '
                         '1\\;\\text{M}\\Omega\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '29–31-sahifalar.*',
                   'en': 'FES ni sinovdan o‘tkazish (IEC 62446-1), texnik xizmat (O&M) va '
                         'xavfsizlik Dars maqsadi: Stansiyani ishga tushirishdan oldingi majburiy '
                         'testlarni (O‘z DSt/IEC 62446-1), panellarni xavfsiz yuvish qoidalarini, '
                         'termografiya va hot-spot aniqlashni hamda invertor xatolarini bartaraf '
                         'etishni o‘rganish.\n'
                         '\n'
                         '## 10.1. Ishga tushirishdan oldingi sinovlar (O‘z DSt/IEC 62446-\n'
                         '\n'
                         '1:2021) Quyosh stansiyasi montaj qilib bo‘lingach, uni shunchaki «yoqib '
                         'qo‘yish» xavfli. O‘z DSt/IEC 62446-1:2021 va Kenjayev (13-mavzu) '
                         'talablariga ko‘ra, har bir FES ishga tushirishdan oldin 5 ta asosiy '
                         'tekshiruvdan o‘tkazilib, sinov protokoli tuzilishi shart:\n'
                         '\n'
                         '1. Vizual tekshiruv: Panellarda yoriq yo‘qligi, MC4 ulagichlarning '
                         'zichligi (turli markadagi MC4\n'
                         '\n'
                         'larni aralashtirmaslik!), kabellar UV himoyasida ekani va '
                         'ogohlantiruvchi belgilar mavjudligi.\n'
                         '\n'
                         '2. Yerga ulash qarshiligi (RPE): Maxsus o‘lchov asbobi bilan '
                         'tekshiriladi — me’yor R ≤ 4 Ω.\n'
                         '\n'
                         '3. Qutblilik va salt yurish kuchlanishi (Voc): Har bir stringning '
                         'plyus/minus qutbi to‘g‘riligi va bir\n'
                         '\n'
                         'xil stringlar kuchlanishi o‘rtasidagi farq ≤ 5 % ekani tekshiriladi.\n'
                         '\n'
                         '4. Izolyatsiya qarshiligi (Riso): Megohmmetr bilan DC kabellar '
                         'izolyatsiyasi o‘lchanadi — me’yor\n'
                         '\n'
                         'Riso > 1 MΩ (agar past bo‘lsa, kabel qirilgan yoki namlik kirgan!).\n'
                         '\n'
                         '5. Ishchi tok va termografiya (Teplovizor): Stansiya yoqilgach, tok '
                         'qisqichi bilan har bir string toki\n'
                         '\n'
                         'tekshiriladi va teplovizor orqali qiziyotgan nuqtalar (hot-spot, bo‘sh '
                         'tortilgan klemmalar) aniqlanadi.\n'
                         '\n'
                         '![10.1-rasm. FES sinov (IEC 62446-1), termografiya diagnostikasi va '
                         'ekspluatatsiya (O&M) sikli](/lessons/solar/dars10_rasm01.png)\n'
                         '\n'
                         '## 10.2. Panellarni yuvish va muntazam texnik xizmat (O&M)\n'
                         '\n'
                         'O‘zbekistonning quruq va changli iqlimida (ayniqsa bahor-yoz oylarida) '
                         'yuvilmagan panellar chang qatlami tufayli 10–25 % gacha energiya '
                         'yo‘qotadi (Kenjayev, 14-mavzu). Ammo panellarni noto‘g‘ri yuvish ularga '
                         'mikro-yoriq tushiradi va shishasini xiralashtiradi! Quyidagi 4 ta qat’iy '
                         'qoidaga amal qiling: Yuvish parametri Ruxsat etilgan me’yor Qoida '
                         'buzilsa nima bo‘ladi? Yuvish vaqti va harorat Erta tong yoki kechqurun; '
                         'ΔT ≤ 10 °C Qizigan (+65 °C) panelga sovuq suv sepilsa termoshok bo‘lib '
                         'oyna darz ketadi! Suv sifati (pH) Yumshoq/toza suv, pH = 6,5 – 8,5 '
                         'Qattiq sho‘r suv oynada oq tuz qatlami qoldirib yorug‘likni to‘sadi Suv '
                         'bosimi ≤ 0,7 MPa (7 bar) Kuchli Karcher bosimi kremniy elementlarda '
                         'ko‘rinmas mikro-yoriqlar hosil qiladi\n'
                         '\n'
                         'Yuvish parametri Ruxsat etilgan me’yor Qoida buzilsa nima bo‘ladi? '
                         'Asbob-uskuna Yumshoq neylon cho‘tka, rezina sidirgich Qattiq cho‘tka va '
                         'abraziv kukun oynaning antirefleks qoplamasini qirib tashlaydi\n'
                         '\n'
                         '## 10.3. Ko‘p uchraydigan nosozliklar va yong‘in xavfsizligi\n'
                         '\n'
                         'Amaliyotda (Kenjayev 14-mavzu) FES dagi uzilishlarning 80 % i uchta '
                         'oddiy sababga borib taqaladi: (1) Tarmoq kuchlanishi oshib ketishi '
                         '(masalan, Deye 3-fazali invertorlarda F41/F45 xatosi — AC kuchlanish '
                         'me’yordan chiqqanda invertor o‘chib-yonib «zig-zag» grafik beradi); (2) '
                         'DC izolyatsiya xatosi (masalan, F24 — yomg‘irda namlangan ulagich yoki '
                         'shikastlangan kabel); (3) Bo‘sh tortilgan MC4 ulagichlar va DC klemmalar '
                         '— FES lardagi yong‘inlarning 1-raqamli sababchisi! Shuning uchun yilda '
                         'kamida 1 marta barcha AC/DC klemmalarni tortib tekshirish va teplovizor '
                         'ko‘rigidan o‘tkazish shart. Elektr xavfsizligi: Quyosh panelini '
                         '«o‘chirib» bo‘lmaydi! Invertor o‘chirilgan bo‘lsa ham, quyosh nuri '
                         'tushib turgan har qanday lahzada panellar va DC kabellarda 600–1000 V '
                         'doimiy kuchlanish mavjud bo‘ladi! Yuklama ostida (tok oqib turganda) MC4 '
                         'ulagichni uzish kuchli elektr yoyi va kuyishga olib keladi — avval '
                         'albatta AC avtomatni, keyin DC uzgichni o‘chiring, faqat shundan so‘ng '
                         'dielektrik qo‘lqop bilan ishlang.\n'
                         '\n'
                         '## 10.1-amaliy masala. Changlanishdan yo‘qotilayotgan pulni hisoblash\n'
                         '\n'
                         '> **Sharti:** 50 kWp korxona FES i yozning 4 oyida (oyiga o‘rtacha 8 500 '
                         'kVt·soat) chang tufayli 15 % kam energiya bermoqda. Tarif 1 100 '
                         'so‘m/kVt·soat. 4 oylik yo‘qotish qancha so‘mni tashkil etadi va oyiga 1 '
                         'marta yuvish (400 000 so‘m/marta) o‘zini oqlaydimi? Yechish:\n'
                         '>\n'
                         '> 1. 4 oylik normal generatsiya: 4 · 8 500 = 34 000 kVt·soat.\n'
                         '>\n'
                         '> 2. 15 % chang yo‘qotishi: 34 000 · 0,15 = 5 100 kVt·soat.\n'
                         '>\n'
                         '> 3. Pul yo‘qotishi: 5 100 · 1 100 = 5 610 000 so‘m.\n'
                         '>\n'
                         '> 4. 4 marta yuvish xarajati: 4 · 400 000 = 1 600 000 so‘m → sof foyda '
                         '+4,01 mln so‘m!\n'
                         '\n'
                         '## 10.2-amaliy masala. Ishga tushirishda stringlar muvozanatini '
                         'tekshirish\n'
                         '\n'
                         '> **Sharti:** 3 ta bir xil 16-panelli stringning salt yurish '
                         'kuchlanishlari o‘lchandi: 1-string = 762 V, 2- string = 760 V, 3-string '
                         '= 712 V. Qaysi stringda muammo bor va nima bo‘lgan? Yechish:\n'
                         '>\n'
                         '> 1. 1- va 2-string farqi: (762 − 760) / 762 = 0,26 % (≤ 5 %, normal).\n'
                         '>\n'
                         '> 2. 3-string farqi: 762 − 712 = 50 V (6,6 % > 5 %, nosozlik!).\n'
                         '>\n'
                         '> 3. Diagnostika: Bitta panelning Voc ≈ 48–50 V bo‘lgani uchun, '
                         '3-stringda 1 ta panel ulanmay\n'
                         '>\n'
                         '> qolib ketgan yoki bitta panel butunlay ishdan chiqqan!\n'
                         '\n'
                         '## 10-dars bo‘yicha esda tuting\n'
                         '\n'
                         'Ishga tushirishda O‘z DSt/IEC 62446-1 bo‘yicha RPE ≤ 4 Ω, Riso > 1 MΩ, '
                         'qutblilik va stringlar farqi (≤ 5 %) albatta o‘lchanadi. Panellar faqat '
                         'salqin paytda (ΔT ≤ 10 °C), yumshoq suv (pH 6,5–8,5) va past bosimda (≤ '
                         '0,7 MPa) yuviladi. Yuklama ostida hech qachon MC4 ulagichni uzmang — '
                         'avval AC avtomat, keyin DC uzgich o‘chiriladi. O‘zini tekshirish '
                         'savollari:\n'
                         '\n'
                         '1. Nega yozgi peshinda quyosh paneliga sovuq suv sepib yuvish qat’iyan '
                         'taqiqlanadi?\n'
                         '\n'
                         '2. Izolyatsiya qarshiligi Riso 1 MΩ dan past chiqsa, stansiyani ishga '
                         'tushirish mumkinmi?\n'
                         '\n'
                         '3. FES da yong‘in chiqishining eng ko‘p uchraydigan texnik sababi nima?\n'
                         '\n'
                         '## Asosiy muhandislik formulalari (SI / IEC)\n'
                         '\n'
                         '$$\n'
                         '\\Delta V_{oc}\\% = \\frac{|V_{oc,i} - \\bar{V}_{oc}|}{\\bar{V}_{oc}} '
                         '\\cdot 100\\% \\le 5\\%, \\qquad R_{\\text{iso}} \\ge '
                         '1\\;\\text{M}\\Omega\n'
                         '$$\n'
                         '\n'
                         '---\n'
                         "*Manba: «Quyosh energetikasi» 10 darslik rasmiy o'quv qo'llanma, "
                         '29–31-sahifalar.*'},
  'quiz_data': [{'id': 's10_q1',
                 'question_i18n': {'uz': 'O‘z DSt/IEC 62446-1:2021 bo‘yicha DC kabellar '
                                         'izolyatsiya qarshiligi (R_iso) kamida qancha bo‘lishi '
                                         'shart?',
                                   'ru': 'Каким должно быть минимальное сопротивление изоляции '
                                         'DC-кабелей (R_iso) по IEC 62446-1:2021?',
                                   'en': 'What is the minimum required DC insulation resistance '
                                         '(R_iso) per IEC 62446-1:2021?'},
                 'options_i18n': {'uz': ['> 4 Ω', '> 100 kΩ', '> 1 MΩ', '> 100 MΩ'],
                                  'ru': ['> 4 Ом', '> 100 кОм', '> 1 МОм', '> 100 МОм'],
                                  'en': ['> 4 Ω', '> 100 kΩ', '> 1 MΩ', '> 100 MΩ']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Megohmmetr bilan o‘lchanganda R_iso > 1 MΩ bo‘lishi '
                                            'shart; past chiqsa kabel shikastlangan yoki '
                                            'namlangan.',
                                      'ru': 'По стандарту R_iso должно превышать 1 МОм; ниже — '
                                            'повреждение или влага в кабеле.',
                                      'en': 'IEC 62446-1 requires R_iso > 1 MΩ; lower readings '
                                            'indicate damaged or wet DC insulation.'}},
                {'id': 's10_q2',
                 'question_i18n': {'uz': 'Panellarni yuvishda ruxsat etilgan maksimal suv bosimi '
                                         'va harorat farqi (ΔT) qancha?',
                                   'ru': 'Каковы предельно допустимое давление воды и перепад '
                                         'температур (ΔT) при мойке панелей?',
                                   'en': 'What are the maximum allowable water pressure and '
                                         'temperature difference (ΔT) when washing PV panels?'},
                 'options_i18n': {'uz': ['≤ 2,0 MPa, ΔT ≤ 30 °C',
                                         '≤ 0,7 MPa (7 bar), ΔT ≤ 10 °C',
                                         '≤ 5,0 MPa, farqi yo‘q',
                                         '≤ 0,1 MPa, ΔT ≤ 50 °C'],
                                  'ru': ['≤ 2,0 МПа, ΔT ≤ 30 °C',
                                         '≤ 0,7 МПа (7 бар), ΔT ≤ 10 °C',
                                         '≤ 5,0 МПа, не важно',
                                         '≤ 0,1 МПа, ΔT ≤ 50 °C'],
                                  'en': ['≤ 2.0 MPa, ΔT ≤ 30 °C',
                                         '≤ 0.7 MPa (7 bar), ΔT ≤ 10 °C',
                                         '≤ 5.0 MPa, any ΔT',
                                         '≤ 0.1 MPa, ΔT ≤ 50 °C']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Bosim ≤ 0,7 MPa (mikro-yoriq bo‘lmasligi uchun) va ΔT '
                                            '≤ 10 °C (termoshok oldini olish uchun) shart.',
                                      'ru': 'Давление ≤ 0,7 МПа (защита от микротрещин) и ΔT ≤ 10 '
                                            '°C (защита от термошока стекла).',
                                      'en': 'Pressure ≤ 0.7 MPa prevents micro-cracks and ΔT ≤ 10 '
                                            '°C prevents glass thermal shock.'}},
                {'id': 's10_q3',
                 'question_i18n': {'uz': 'FES larda yong‘in chiqishining eng ko‘p uchraydigan '
                                         '1-raqamli texnik sababi nima?',
                                   'ru': 'Какова причина №1 возникновения пожаров на солнечных '
                                         'электростанциях?',
                                   'en': 'What is the #1 most common technical cause of fires in '
                                         'PV installations?'},
                 'options_i18n': {'uz': ['Panellarning chang bosishi',
                                         'Bo‘sh tortilgan yoki sifatsiz MC4 ulagichlar va DC '
                                         'klemmalar',
                                         'Wi-Fi monitoring uzilishi',
                                         'Yomg‘ir yog‘ishi'],
                                  'ru': ['Запыление панелей',
                                         'Плохо затянутые или некачественные разъёмы MC4 и '
                                         'DC-клеммы',
                                         'Потеря Wi-Fi мониторинга',
                                         'Дождь'],
                                  'en': ['Dust on panels',
                                         'Loose or poorly crimped/cross-mated MC4 connectors and '
                                         'DC terminals',
                                         'Wi-Fi outage',
                                         'Rain']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Bo‘sh tortilgan yoki turli markadagi MC4 ulagichlar '
                                            'qizib, DC yoy hosil qiladi va yong‘inga olib keladi.',
                                      'ru': 'Слабый контакт в MC4 и DC-клеммах вызывает перегрев, '
                                            'дугу и возгорание.',
                                      'en': 'Loose or cross-mated MC4 connectors overheat and '
                                            'initiate sustained DC arc fires.'}},
                {'id': 's10_q4',
                 'question_i18n': {'uz': '3 ta bir xil stringda Voc mos ravishda 762 V, 760 V va '
                                         '712 V chiqdi. 3-stringda nima muammo bor?',
                                   'ru': 'В трёх одинаковых стрингах измерено Voc: 762 В, 760 В и '
                                         '712 В. В чём проблема 3-го стринга?',
                                   'en': 'Three identical strings measure Voc = 762 V, 760 V, and '
                                         '712 V. What is wrong with String 3?'},
                 'options_i18n': {'uz': ['Hammasi normal',
                                         'Farq 6,6% (> 5%) — taxminan 1 ta panel ulanmay qolgan '
                                         'yoki ishdan chiqqan',
                                         'Invertor sozlamasi noto‘g‘ri',
                                         'Tarmoq chastotasi tushgan'],
                                  'ru': ['Всё в норме',
                                         'Отклонение 6,6% (> 5%) — не подключена или вышла из '
                                         'строя 1 панель',
                                         'Ошибка инвертора',
                                         'Упала частота сети'],
                                  'en': ['All normal',
                                         '6.6% deviation (> 5%) — roughly 1 panel is '
                                         'bypassed/unconnected or failed',
                                         'Inverter setting error',
                                         'Grid frequency drop']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '762 − 712 = 50 V (bitta panel Voc ≈ 48–50 V; farq '
                                            '6,6% > 5% me’yor).',
                                      'ru': '762 − 712 = 50 В (одна панель ≈ 48–50 В; отклонение '
                                            '6,6% превышает норму 5%).',
                                      'en': '762 − 712 = 50 V (~1 module Voc), a 6.6% deviation '
                                            'exceeding the 5% commissioning limit.'}},
                {'id': 's10_q5',
                 'question_i18n': {'uz': 'FES da ta’mirlash ishlaridan oldin xavfsiz o‘chirish '
                                         'tartibi qanday bajariladi?',
                                   'ru': 'Какова правильная последовательность безопасного '
                                         'отключения ФЭС перед обслуживанием?',
                                   'en': 'What is the safe shutdown sequence before servicing a PV '
                                         'system?'},
                 'options_i18n': {'uz': ['To‘g‘ridan-to‘g‘ri MC4 ulagichni uzish',
                                         'Avval AC avtomatni, keyin DC uzgichni o‘chirish',
                                         'Avval yerga ulashni uzish',
                                         'Faqat Wi-Fi ni o‘chirish'],
                                  'ru': ['Сразу разъединить MC4',
                                         'Сначала отключить AC-автомат, затем DC-выключатель',
                                         'Сначала отключить заземление',
                                         'Выключить Wi-Fi'],
                                  'en': ['Unplug MC4 directly',
                                         'Switch off AC breaker first, then DC isolator',
                                         'Disconnect earthing first',
                                         'Turn off Wi-Fi only']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Avval AC avtomat (yuklama uziladi), keyin DC uzgich '
                                            'o‘chiriladi — yuklama ostida MC4 uzish qat’iyan '
                                            'taqiqlanadi!',
                                      'ru': 'Сначала AC-автомат (снятие нагрузки), затем '
                                            'DC-выключатель; разрывать MC4 под нагрузкой '
                                            'запрещено!',
                                      'en': 'Shut off AC breaker first to remove load, then open '
                                            'the DC isolator; never break MC4 under load.'}}]}]

SOLAR_FINAL_EXAM: list[dict[str, Any]] = [{'id': 'sf_01',
  'question_i18n': {'uz': 'FES loyihalashda panel yuzasiga tushadigan real jami nurlanish (to‘g‘ri '
                          '+ sochilgan + albedo) qaysi kattalik bilan o‘lchanadi?',
                    'ru': 'Какой показатель отражает реальную суммарную радиацию (прямую + '
                          'рассеянную + альбедо) в плоскости панели?',
                    'en': 'Which metric captures total incident solar irradiation (direct + '
                          'diffuse + albedo) on the tilted panel plane?'},
  'options_i18n': {'uz': ['GHI', 'DNI', 'DHI', 'POA (H_POA)'],
                   'ru': ['GHI', 'DNI', 'DHI', 'POA (H_POA)'],
                   'en': ['GHI', 'DNI', 'DHI', 'POA (H_POA)']},
  'correct_index': 3,
  'explanation_i18n': {'uz': 'FES generatsiya hisoblarida qiya panel tekisligiga tushadigan H_POA '
                             'ishlatiladi.',
                       'ru': 'В расчётах выработки ФЭС используется радиация в плоскости панели '
                             'H_POA.',
                       'en': 'PV yield calculations always rely on Plane-of-Array irradiation '
                             '(H_POA).'},
  'lesson_order': 1},
 {'id': 'sf_02',
  'question_i18n': {'uz': 'Samarqandda Y_sol = 1 585 kVt·soat/kWp·yil bo‘lgan hududda yillik 38 '
                          '000 kVt·soat iste’molni qoplash uchun qancha quvvatli FES kerak?',
                    'ru': 'Какая мощность ФЭС нужна в Самарканде (Y_уд = 1 585 кВт·ч/кВтp·год) для '
                          'покрытия 38 000 кВт·ч/год?',
                    'en': 'What PV capacity is needed in Samarkand (Y_spec = 1,585 kWh/kWp·yr) to '
                          'cover 38,000 kWh/yr?'},
  'options_i18n': {'uz': ['12 kWp', '24–25 kWp', '40 kWp', '60 kWp'],
                   'ru': ['12 кВтp', '24–25 кВтp', '40 кВтp', '60 кВтp'],
                   'en': ['12 kWp', '24–25 kWp', '40 kWp', '60 kWp']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'P_nom = 38 000 / 1 585 ≈ 23,97 kWp → amalda standart 25 kWp FES '
                             'tanlanadi.',
                       'ru': 'P_ном = 38 000 / 1 585 ≈ 23,97 кВтp → выбирается стандартная 25 '
                             'кВтp.',
                       'en': 'P_nom = 38,000 / 1,585 ≈ 23.97 kWp → standard 25 kWp installation.'},
  'lesson_order': 1},
 {'id': 'sf_03',
  'question_i18n': {'uz': '550 Wp quyosh paneli yuzasi 2,583 m² bo‘lsa, STC (1000 W/m²) sharoitida '
                          'uning FIK (η) nechaga teng?',
                    'ru': 'Каков КПД (η) панели 550 Втp площадью 2,583 м² при стандартных условиях '
                          'STC (1000 Вт/м²)?',
                    'en': 'What is the STC efficiency (η) of a 550 Wp panel with an area of 2.583 '
                          'm² at 1000 W/m²?'},
  'options_i18n': {'uz': ['16,5%', '18,4%', '21,3%', '26,0%'],
                   'ru': ['16,5%', '18,4%', '21,3%', '26,0%'],
                   'en': ['16.5%', '18.4%', '21.3%', '26.0%']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'η = 550 / (2,583 · 1000) · 100% = 21,3%.',
                       'ru': 'η = 550 / (2,583 · 1000) · 100% = 21,3%.',
                       'en': 'η = 550 / (2.583 × 1000) × 100% = 21.3%.'},
  'lesson_order': 2},
 {'id': 'sf_04',
  'question_i18n': {'uz': '600 Wp N-type TOPCon paneli (1-yil −1%, keyingi yillar −0,40%/yil) '
                          '25-yil oxirida boshlang‘ich quvvatining necha foizini saqlab qoladi?',
                    'ru': 'Сколько процентов начальной мощности сохранит панель N-type TOPCon (1-й '
                          'год −1%, далее −0,40%/год) к концу 25-го года?',
                    'en': 'What percentage of initial power does an N-type TOPCon panel (−1% Yr 1, '
                          '−0.40%/yr thereafter) retain after 25 years?'},
  'options_i18n': {'uz': ['78,0%', '84,8%', '89,4%', '95,0%'],
                   'ru': ['78,0%', '84,8%', '89,4%', '95,0%'],
                   'en': ['78.0%', '84.8%', '89.4%', '95.0%']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'Jami pasayish = 1% + 24 · 0,40% = 10,6% → qoldiq 89,4% (536,4 W).',
                       'ru': 'Суммарная деградация = 1% + 24 · 0,40% = 10,6% → остаток 89,4%.',
                       'en': 'Total degradation = 1% + 24 × 0.40% = 10.6% → 89.4% retained.'},
  'lesson_order': 3},
 {'id': 'sf_05',
  'question_i18n': {'uz': 'Tekis tomda uzunligi L = 2,28 m panel β = 30° (sin 30° = 0,5; cos 30° = '
                          '0,866) burchakda, 21-dekabr α = 20° (tan 20° = 0,364) uchun minimal '
                          'qator qadami d qancha?',
                    'ru': 'Чему равен минимальный межрядный шаг d для панели L = 2,28 м (β = 30°, '
                          'α = 20°, tan 20° = 0,364)?',
                    'en': 'What is the minimum row pitch d for L = 2.28 m at β = 30° and winter '
                          'sun α = 20° (tan 20° = 0.364)?'},
  'options_i18n': {'uz': ['2,80 m', '3,95 m', '5,10 m', '7,40 m'],
                   'ru': ['2,80 м', '3,95 м', '5,10 м', '7,40 м'],
                   'en': ['2.80 m', '3.95 m', '5.10 m', '7.40 m']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'h = 1,14 m; soya = 1,14/0,364 = 3,13 m; proyeksiya = 1,97 m; d = '
                             '1,97 + 3,13 = 5,10 m.',
                       'ru': 'h = 1,14 м; тень = 3,13 м; проекция = 1,97 м; d = 5,10 м.',
                       'en': 'h = 1.14 m; shadow = 3.13 m; footprint = 1.97 m; pitch d = 5.10 m.'},
  'lesson_order': 4},
 {'id': 'sf_06',
  'question_i18n': {'uz': 'Bitta MPPT kirishiga parallel ulanadigan ikki string (10 panelli va 14 '
                          'panelli) haqida qaysi fikr to‘g‘ri?',
                    'ru': 'Какое утверждение верно о параллельном подключении стрингов по 10 и 14 '
                          'панелей на один MPPT-вход?',
                    'en': 'Which statement is true about paralleling a 10-panel string and a '
                          '14-panel string into one MPPT input?'},
  'options_i18n': {'uz': ['Muammosiz ishlaydi',
                          'Taqiqlanadi — bitta MPPT dagi parallel stringlarda panellar soni va '
                          'qiyaligi bir xil bo‘lishi shart',
                          'Quvvat 20% ga ortadi',
                          'Faqat yozda ruxsat etiladi'],
                   'ru': ['Работает без проблем',
                          'Запрещено — параллельные стринги на одном MPPT должны иметь одинаковое '
                          'число панелей и наклон',
                          'Мощность растёт на 20%',
                          'Разрешено только летом'],
                   'en': ['Works fine',
                          'Prohibited — parallel strings on one MPPT must have identical panel '
                          'counts and tilt',
                          'Boosts power by 20%',
                          'Allowed in summer only']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'Kuchlanish farqi tufayli uzun string qisqa stringga teskari tok '
                             'beradi va quvvat keskin yo‘qoladi.',
                       'ru': 'Из-за разницы напряжений возникают обратные токи и резкие потери '
                             'мощности.',
                       'en': 'Voltage mismatch causes backfeeding and severe power losses on a '
                             'shared MPPT.'},
  'lesson_order': 5},
 {'id': 'sf_07',
  'question_i18n': {'uz': '20 kW uch fazali invertorga 42 ta 585 Wp panel ulangan. DC/AC nisbati '
                          'nechaga teng?',
                    'ru': 'К трёхфазному инвертору 20 кВт подключено 42 панели по 585 Втp. Чему '
                          'равно соотношение DC/AC?',
                    'en': 'A 20 kW 3-phase inverter has 42 × 585 Wp panels connected. What is the '
                          'DC/AC ratio?'},
  'options_i18n': {'uz': ['95%', '110%', '123%', '155%'],
                   'ru': ['95%', '110%', '123%', '155%'],
                   'en': ['95%', '110%', '123%', '155%']},
  'correct_index': 2,
  'explanation_i18n': {'uz': '42 · 585 W = 24,57 kWp; 24,57 / 20,0 = 1,2285 ≈ 123% (optimal '
                             '120–130% ichida).',
                       'ru': '42 · 585 = 24,57 кВтp; 24,57 / 20,0 = 123% (в оптимальном диапазоне '
                             '120–130%).',
                       'en': '42 × 585 W = 24.57 kWp; 24.57 / 20 = 123% (optimal).'},
  'lesson_order': 5},
 {'id': 'sf_08',
  'question_i18n': {'uz': 'Tungi 12 kVt·soat iste’mol uchun 51,2 V LiFePO4 (DOD = 0,85, η = 0,92) '
                          'tizimiga nechta standart 5,12 kVt·soat (100 Ah) modul kerak?',
                    'ru': 'Сколько модулей 5,12 кВт·ч (100 А·ч, 51,2 В, DOD 0,85, η 0,92) нужно '
                          'для ночного потребления 12 кВт·ч?',
                    'en': 'How many standard 5.12 kWh (100 Ah, 51.2 V, DOD 0.85, η 0.92) LiFePO4 '
                          'modules cover 12 kWh nighttime load?'},
  'options_i18n': {'uz': ['1 ta modul', '2 ta modul', '3 ta modul (300 Ah)', '6 ta modul'],
                   'ru': ['1 модуль', '2 модуля', '3 модуля (300 А·ч)', '6 модулей'],
                   'en': ['1 module', '2 modules', '3 modules (300 Ah)', '6 modules']},
  'correct_index': 2,
  'explanation_i18n': {'uz': 'C = 12 000 / (51,2 · 0,85 · 0,92) ≈ 300 Ah → 300 / 100 = 3 ta 5,12 '
                             'kVt·soat modul.',
                       'ru': 'C = 12 000 / (51,2 · 0,85 · 0,92) ≈ 300 А·ч → 3 модуля по 100 А·ч.',
                       'en': 'C = 12,000 / (51.2 × 0.85 × 0.92) ≈ 300 Ah → 3 × 100 Ah modules.'},
  'lesson_order': 6},
 {'id': 'sf_09',
  'question_i18n': {'uz': '15 panelli string (627 V, 13,16 A) invertordan 45 m uzoqda, 4 mm² mis '
                          'quyosh kabeli (ρ = 0,020) ulangan. Kuchlanish tushishi ΔU% qancha?',
                    'ru': 'Стринг (627 В, 13,16 А) на расстоянии 45 м, медный кабель 4 мм² (ρ = '
                          '0,020). Чему равно падение напряжения ΔU%?',
                    'en': 'A string (627 V, 13.16 A) is 45 m away via 4 mm² copper PV cable (ρ = '
                          '0.020). What is ΔU%?'},
  'options_i18n': {'uz': ['0,94%', '2,40%', '3,80%', '5,92%'],
                   'ru': ['0,94%', '2,40%', '3,80%', '5,92%'],
                   'en': ['0.94%', '2.40%', '3.80%', '5.92%']},
  'correct_index': 0,
  'explanation_i18n': {'uz': 'ΔU = (2 · 45 · 13,16 · 0,020) / 4 = 5,92 V; ΔU% = (5,92 / 627) · '
                             '100% = 0,94% (< 2% me’yor).',
                       'ru': 'ΔU = 5,92 В; ΔU% = (5,92 / 627) · 100% = 0,94% (< 2%).',
                       'en': 'ΔU = 5.92 V; ΔU% = (5.92 / 627) × 100% = 0.94% (< 2% limit).'},
  'lesson_order': 7},
 {'id': 'sf_10',
  'question_i18n': {'uz': 'I_sc = 13,8 A va I_max_fuse = 25 A bo‘lgan string uchun gPV saqlagich '
                          'nominali qaysi shartdan tanlanadi?',
                    'ru': 'Из какого условия выбирается номинал предохранителя gPV для стринга с '
                          'I_sc = 13,8 А и I_max_fuse = 25 А?',
                    'en': 'Which sizing rule determines the gPV fuse rating for a string with I_sc '
                          '= 13.8 A and I_max_fuse = 25 A?'},
  'options_i18n': {'uz': ['1,5 · I_sc ≤ I_n ≤ I_max_fuse → 25 A gPV',
                          '0,5 · I_sc → 10 A AC avtomat',
                          '3 · I_sc → 40 A',
                          'Saqlagich kerak emas'],
                   'ru': ['1,5 · I_sc ≤ I_n ≤ I_max_fuse → 25 А gPV',
                          '0,5 · I_sc → 10 А AC',
                          '3 · I_sc → 40 А',
                          'Предохранитель не нужен'],
                   'en': ['1.5 · I_sc ≤ I_n ≤ I_max_fuse → 25 A gPV',
                          '0.5 · I_sc → 10 A AC',
                          '3 · I_sc → 40 A',
                          'No fuse needed']},
  'correct_index': 0,
  'explanation_i18n': {'uz': '1,5 · 13,8 = 20,7 A va chegara ≤ 25 A → standart 25 A / 1000–1500 V '
                             'DC gPV saqlagich tanlanadi.',
                       'ru': '1,5 · 13,8 = 20,7 А ≤ 25 А → стандартный предохранитель 25 А gPV.',
                       'en': '1.5 × 13.8 = 20.7 A ≤ 25 A → standard 25 A gPV fuse.'},
  'lesson_order': 7},
 {'id': 'sf_11',
  'question_i18n': {'uz': '«Quyoshli xonadon»da 5 kWp FES yiliga 4 500 kVt·soat uy ichida (900 '
                          'so‘m) tejadi va 3 200 kVt·soatni tarmoqqa (1 000 so‘m) sotdi. Yillik '
                          'umumiy foyda qancha?',
                    'ru': 'ФЭС 5 кВтp сэкономила 4 500 кВт·ч дома (по 900 сум) и продала в сеть 3 '
                          '200 кВт·ч (по 1 000 сум). Какова годовая выгода?',
                    'en': 'A 5 kWp home PV system offset 4,500 kWh (900 UZS) and exported 3,200 '
                          'kWh (1,000 UZS). What is total annual benefit?'},
  'options_i18n': {'uz': ['4 050 000 so‘m', '5 500 000 so‘m', '7 250 000 so‘m', '9 000 000 so‘m'],
                   'ru': ['4 050 000 сум', '5 500 000 сум', '7 250 000 сум', '9 000 000 сум'],
                   'en': ['4,050,000 UZS', '5,500,000 UZS', '7,250,000 UZS', '9,000,000 UZS']},
  'correct_index': 2,
  'explanation_i18n': {'uz': '4 500 · 900 + 3 200 · 1 000 = 4 050 000 + 3 200 000 = 7 250 000 '
                             'so‘m/yil.',
                       'ru': '4 500 · 900 + 3 200 · 1 000 = 7 250 000 сум/год.',
                       'en': '4,500 × 900 + 3,200 × 1,000 = 7,250,000 UZS/year.'},
  'lesson_order': 8},
 {'id': 'sf_12',
  'question_i18n': {'uz': 'O‘zbekistonda 6–10/0,4 kV transformatorga jami yuklamaning necha '
                          'foizigacha FES ulashga ruxsat etiladi?',
                    'ru': 'До какого процента от мощности трансформатора 6–10/0,4 кВ разрешено '
                          'подключать ФЭС в Узбекистане?',
                    'en': "Up to what percentage of a 6–10/0.4 kV distribution transformer's "
                          'capacity can PV plants be connected in Uzbekistan?'},
  'options_i18n': {'uz': ['15%', '40%', '75%', '100%'],
                   'ru': ['15%', '40%', '75%', '100%'],
                   'en': ['15%', '40%', '75%', '100%']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'P_FES_max ≤ S_tr · cos φ · 0,40 — tarmoq kuchlanishi 253 V dan oshib '
                             'ketmasligi uchun 40% chegara o‘rnatilgan.',
                       'ru': 'Ограничение 40% защищает сеть 0,4 кВ от перенапряжения (>253 В) и '
                             'отключений инверторов.',
                       'en': 'The 40% cap prevents 0.4 kV grid overvoltage (>253 V) and nuisance '
                             'inverter tripping.'},
  'lesson_order': 8},
 {'id': 'sf_13',
  'question_i18n': {'uz': 'O‘zbekiston korxonasi uchun 100 kWp On-Grid FES ning 20 yillik taxminiy '
                          'LCOE tannarxi (tarmoq 1 100 so‘m bo‘lganda) odatda qancha chiqadi?',
                    'ru': 'Каков ориентировочный 20-летний LCOE для промышленной On-Grid ФЭС 100 '
                          'кВтp в Узбекистане?',
                    'en': 'What is the typical 20-year LCOE for a 100 kWp commercial On-Grid PV '
                          'plant in Uzbekistan?'},
  'options_i18n': {'uz': ['~270 so‘m/kVt·soat (tarmoqdan ~4 barobar arzon)',
                          '~950 so‘m/kVt·soat',
                          '~1 400 so‘m/kVt·soat',
                          '~2 200 so‘m/kVt·soat'],
                   'ru': ['~270 сум/кВт·ч (в ~4 раза дешевле сети)',
                          '~950 сум/кВт·ч',
                          '~1 400 сум/кВт·ч',
                          '~2 200 сум/кВт·ч'],
                   'en': ['~270 UZS/kWh (~4× cheaper than grid)',
                          '~950 UZS/kWh',
                          '~1,400 UZS/kWh',
                          '~2,200 UZS/kWh']},
  'correct_index': 0,
  'explanation_i18n': {'uz': '(600 mln + 20 · 10 mln) / 2 960 000 ≈ 270 so‘m/kVt·soat.',
                       'ru': '(600 млн + 20 · 10 млн) / 2 960 000 ≈ 270 сум/кВт·ч.',
                       'en': '(600M + 20×10M) / 2,960,000 ≈ 270 UZS/kWh (~4× cheaper than 1,100 '
                             'UZS grid tariff).'},
  'lesson_order': 9},
 {'id': 'sf_14',
  'question_i18n': {'uz': 'Yozgi peshinda (+65 °C qizigan panelga) sovuq suv sepib yuvish qanday '
                          'xavf tug‘diradi?',
                    'ru': 'Какую опасность представляет полив раскалённой (+65 °C) солнечной '
                          'панели холодной водой в летний полдень?',
                    'en': 'What hazard occurs if cold water is sprayed on a hot (+65 °C) solar '
                          'panel at midday?'},
  'options_i18n': {'uz': ['Panel quvvati 2 barobar oshadi',
                          'Termoshok tufayli panel oynasi darz ketadi',
                          'Faqat chang yaxshiroq ketadi',
                          'Hech qanday xavf yo‘q'],
                   'ru': ['Мощность вырастет вдвое',
                          'Термошок вызовет растрескивание стекла панели',
                          'Пыль смоется лучше',
                          'Никакой опасности нет'],
                   'en': ['Power doubles',
                          'Thermal shock cracks the panel glass',
                          'Better dust removal only',
                          'No hazard']},
  'correct_index': 1,
  'explanation_i18n': {'uz': 'Yuvish faqat salqin paytda va ΔT ≤ 10 °C bo‘lganda bajarilishi '
                             'shart.',
                       'ru': 'Мойка допускается только в прохладное время при ΔT ≤ 10 °C.',
                       'en': 'Washing must only be done during cool hours with ΔT ≤ 10 °C to avoid '
                             'thermal shock.'},
  'lesson_order': 10},
 {'id': 'sf_15',
  'question_i18n': {'uz': 'O‘z DSt/IEC 62446-1:2021 bo‘yicha FES ni ishga tushirishda qaysi '
                          'me’yorlar majmui to‘g‘ri ko‘rsatilgan?',
                    'ru': 'Какой набор пусконаладочных норм по IEC 62446-1:2021 указан верно?',
                    'en': 'Which set of IEC 62446-1:2021 commissioning limits is completely '
                          'accurate?'},
  'options_i18n': {'uz': ['R_PE ≤ 4 Ω, R_iso > 1 MΩ, stringlar Voc farqi ≤ 5%',
                          'R_PE ≤ 30 Ω, R_iso > 10 kΩ, stringlar farqi ≤ 20%',
                          'R_PE ≤ 10 Ω, R_iso > 0,1 MΩ, farq tekshirilmaydi',
                          'Faqat vizual ko‘rik yetarli'],
                   'ru': ['R_PE ≤ 4 Ом, R_iso > 1 МОм, разброс Voc стрингов ≤ 5%',
                          'R_PE ≤ 30 Ом, R_iso > 10 кОм, разброс ≤ 20%',
                          'R_PE ≤ 10 Ом, R_iso > 0,1 МОм',
                          'Достаточно визуального осмотра'],
                   'en': ['R_PE ≤ 4 Ω, R_iso > 1 MΩ, string Voc deviation ≤ 5%',
                          'R_PE ≤ 30 Ω, R_iso > 10 kΩ, deviation ≤ 20%',
                          'R_PE ≤ 10 Ω, R_iso > 0.1 MΩ',
                          'Visual inspection only']},
  'correct_index': 0,
  'explanation_i18n': {'uz': 'IEC 62446-1 bo‘yicha R_PE ≤ 4 Ω, R_iso > 1 MΩ va bir xil stringlar '
                             'Voc farqi ≤ 5% bo‘lishi shart.',
                       'ru': 'Нормы IEC 62446-1: R_PE ≤ 4 Ом, R_iso > 1 МОм, разброс Voc между '
                             'одинаковыми стрингами ≤ 5%.',
                       'en': 'IEC 62446-1 requires R_PE ≤ 4 Ω, R_iso > 1 MΩ, and identical-string '
                             'Voc deviation ≤ 5%.'},
  'lesson_order': 10}]
