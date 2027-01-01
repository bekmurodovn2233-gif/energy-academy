"""Official 10-lesson curriculum, 50 topic quiz questions, and 15-question final exam
for Module 4: Energiya auditi (Energy Audit).

Strictly grounded in `Energiya_Auditi_10_Dars_Qollanma.pdf` (34 pages, Tashkent 2026):
O'RQ-940, VMQ-690, VMQ-673, VMQ-277, SHNQ 2.01.04-18/25, SHNQ 2.01.18-24, SHNQ 2.01.01-22,
N. V. Pilipenko (ITMO, 2016), Ye. G. Malyavina (AVOK, 2007), ISO 50002-1, DIN EN 16247, ISO 50001.
"""

from __future__ import annotations

from typing import Any


def _q(
    qid: str,
    uz_q: str,
    ru_q: str,
    en_q: str,
    uz_opts: list[str],
    ru_opts: list[str],
    en_opts: list[str],
    correct: int,
    uz_exp: str,
    ru_exp: str,
    en_exp: str,
    lesson_order: int | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "id": qid,
        "question_i18n": {"uz": uz_q, "ru": ru_q, "en": en_q},
        "options_i18n": {"uz": uz_opts, "ru": ru_opts, "en": en_opts},
        "correct_index": correct,
        "explanation_i18n": {"uz": uz_exp, "ru": ru_exp, "en": en_exp},
    }
    if lesson_order is not None:
        item["lesson_order"] = lesson_order
    return item


def _f(symbol: str, expression: str, unit: str, desc_uz: str, desc_ru: str, desc_en: str) -> dict[str, Any]:
    return {
        "symbol": symbol,
        "expression": expression,
        "unit": unit,
        "description_i18n": {"uz": desc_uz, "ru": desc_ru, "en": desc_en},
    }


AUDIT_LESSONS: list[dict[str, Any]] = [{'order_index': 1,
  'title_i18n': {'uz': '1-dars. Energiya auditi nima? Maqsadi, turlari va O‘zbekiston qonunchiligi',
                 'ru': 'Урок 1. Что такое энергоаудит? Цели, виды и законодательство Узбекистана',
                 'en': 'Lesson 1. What Is an Energy Audit? Purpose, Types & Uzbekistan Legislation'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         '**Energiya auditi**ning mohiyati, maqsadi, 4 ta asosiy turi va O‘zbekiston '
                         'Respublikasining **O‘RQ-940**, **VMQ-690** hamda **VMQ-673 / VMQ-277** qonunchilik '
                         'talablarini to‘liq o‘zlashtirish.\n'
                         '\n'
                         '## 1.1. Energiya auditi nima?\n'
                         '**Energiya auditi** — bu bino, inshoot yoki sanoat korxonasida yoqilg‘i-energetika '
                         'resurslari (**YoER**: elektr energiyasi, tabiiy gaz, issiqlik energiyasi, ko‘mir, '
                         'motor yoqilg‘isi va suv) qanday sarflanayotganini instrumental o‘lchov va '
                         'hisob-kitoblar bilan tekshirish, yashirin isroflarni aniqlash, iqtisodiy '
                         'asoslangan energiya tejash tadbirlari (**ECM**) rejasini ishlab chiqish hamda '
                         'obyektga rasmiy **energetika pasporti** berish jarayonidir.\n'
                         '\n'
                         '## 1.2. Energiya auditining 4 ta turi (VMQ-690)\n'
                         'Vazirlar Mahkamasining 2024-yil 19-oktabrdagi **690-son qarori (VMQ-690)** ga '
                         'muvofiq O‘zbekistonda energiya auditining 4 turi mavjud:\n'
                         '\n'
                         '| Audit turi | Qachon va nima maqsadda o‘tkaziladi? | Muddati / Davriyligi |\n'
                         '|---|---|---|\n'
                         '| **1. Dastlabki audit** | Obyektda ilk bor o‘tkaziladi; bazaviy energiya balansi '
                         'va birinchi energetika pasporti tuziladi | Bir marta (boshlang‘ich) |\n'
                         '| **2. Davriy audit** | Avvalgi ECM tadbirlari bajarilishi va energiya '
                         'samaradorligi o‘zgarishini baholash uchun | Har **3–5 yilda** bir marta |\n'
                         '| **3. Navbatdan tashqari** | Yirik rekonstruksiya, texnologik jarayon o‘zgarishi '
                         'yoki keskin ortiqcha sarf aniqlanganda | Zaruratga qarab |\n'
                         '| **4. Ekspress audit** | Alohida muhandislik tizimi yoki tezkor choralar uchun '
                         'qisqartirilgan tekshiruv | **$\\le 2$ oy** ichida |\n'
                         '\n'
                         '![1.1-rasm. O‘zbekiston energiya auditi qonunchiligi (O‘RQ-940, VMQ-690, VMQ-673) '
                         'va 4 audit turi](/lessons/audit/dars01_rasm01.png)\n'
                         '\n'
                         '## 1.3. O‘zbekiston qonunchiligi va majburiy chegaralar\n'
                         '1. **O‘RQ-940 (07.08.2024, 30.12.2025 tahr.):** «Energiyani tejash, undan oqilona '
                         'foydalanish va energiya samaradorligini oshirish to‘g‘risida»gi Qonun. '
                         '**12-modda** energiya servis shartnomasi (**ESKO modeli**) ni belgilaydi — bunda '
                         'investor tadbirlarni o‘z hisobidan bajaradi va xarajatlarni **tejalgan energiya '
                         'pulidan** qoplaydi.\n'
                         '2. **VMQ-690 (19.10.2024):**\n'
                         '   - **Sanoat korxonalari uchun majburiy chegara:** yillik iste’moli **$\\ge '
                         '500\\text{ t.sh.yo.}$** yoki **$\\ge 250\\text{ tonna}$ motor yoqilg‘isi** (Davlat '
                         'energetika reyestriga kiritiladi).\n'
                         '   - **Bino va inshootlar uchun majburiy chegara:** foydalanish maydoni **$> '
                         '200\\text{ m}^2$** bo‘lgan jamoat va ko‘p kvartirali binolar (A–G toifalash va '
                         'energetika pasporti majburiy).\n'
                         '3. **VMQ-673 (24.10.2025) va VMQ-277 (03.06.2026):** Aholi yakka tartibdagi '
                         'uy-joylari uchun ixtiyoriy energiya auditi davlat tomonidan **100% subsidiya** '
                         'qilinadi (15 kun ichida bajariladi, xulosa 3 yil amal qiladi).\n'
                         '\n'
                         '## 1.4. Amaliy masalalar\n'
                         '\n'
                         '> **1.1-amaliy masala. Korxona majburiy energiya auditiga tushadimi?**\n'
                         '> **Sharti:** O‘rta hajmli to‘qimachilik korxonasi yiliga $2\\,400\\text{ ming '
                         'kVt}\\cdot\\text{soat}$ elektr energiyasi va $180\\text{ ming m}^3$ tabiiy gaz '
                         'sarflaydi. Korxona VMQ-690 bo‘yicha majburiy energiya auditidan o‘tishi shartmi? '
                         '($1000\\text{ kVt}\\cdot\\text{soat} \\approx 0{,}1228\\text{ t.sh.yo.}$, '
                         '$1000\\text{ m}^3\\text{ gaz} \\approx 1{,}15\\text{ t.sh.yo.}$).\n'
                         '>\n'
                         '> **Yechish (bevosita issiqlik ekvivalenti bo‘yicha):**\n'
                         '> 1. Elektr energiyasi: $2\\,400 \\times 0{,}1228 = 294{,}7\\text{ t.sh.yo.}$\n'
                         '> 2. Tabiiy gaz: $180 \\times 1{,}15 = 207{,}0\\text{ t.sh.yo.}$\n'
                         '> 3. Jami yillik iste’mol: $294{,}7 + 207{,}0 = \\mathbf{501{,}7\\text{ '
                         't.sh.yo./yil}}$.\n'
                         '>\n'
                         '> **Xulosa:** Yillik iste’mol $500\\text{ t.sh.yo.}$ chegarasidan oshgani sababli '
                         'korxona **Davlat energetika reyestriga** kiritiladi va **majburiy energiya '
                         'auditidan** o‘tishi shart.\n'
                         '\n'
                         '> **1.2-amaliy masala. Turar joy binosida audit majburiymi yoki ixtiyoriymi?**\n'
                         '> **Sharti:** (a) Toshkentdagi $242\\text{ m}^2$ yakka tartibdagi xususiy uy; (b) '
                         '$1\\,850\\text{ m}^2$ yangi 5 qavatli ko‘p kvartirali uy (MKD).\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. **$242\\text{ m}^2$ yakka uy:** VMQ-690 2-ilovasiga ko‘ra **ixtiyoriy**, ammo '
                         'VMQ-673 bo‘yicha audit xarajati davlat tomonidan **100% subsidiya** qilinadi.\n'
                         '> 2. **$1\\,850\\text{ m}^2$ yangi MKD:** Maydoni $> 200\\text{ m}^2$ ko‘p '
                         'kvartirali uy bo‘lgani uchun energetika pasporti va **A–G toifasi** olish '
                         '**majburiy**.\n'
                         '\n'
                         '## 1-dars bo‘yicha xulosa\n'
                         '- Energiya auditi — isrofni aniq o‘lchash, tejash chorasini iqtisodiy asoslash va '
                         'energetika pasporti berish tizimi.\n'
                         '- Majburiy chegara (VMQ-690): korxonalarda **$\\ge 500\\text{ t.sh.yo.}$** yoki '
                         '**$\\ge 250\\text{ t}$** motor yoqilg‘isi; binolarda **$> 200\\text{ m}^2$** '
                         'maydon.\n'
                         '- Aholi uy-joylari uchun **VMQ-673** orqali energiya auditi **100%** '
                         'subsidiyalanadi.',
                   'ru': '## Цель урока\n'
                         'Изучить сущность энергоаудита, 4 вида проверок и требования законодательства '
                         'Узбекистана (**ЗРУ-940**, **ПКМ-690**, **ПКМ-673/277**).\n'
                         '\n'
                         '![Рис. 1.1. Законодательство и 4 вида энергоаудита в '
                         'Узбекистане](/lessons/audit/dars01_rasm01.png)\n'
                         '\n'
                         '- **ПКМ-690:** обязательный энергоаудит для предприятий $\\ge 500\\text{ '
                         'т.у.т./год}$ (или $\\ge 250\\text{ т}$ моторного топлива) и зданий $> 200\\text{ '
                         'м}^2$ (классы A–G).\n'
                         '- **ЗРУ-940 (ст. 12):** модель ЭСКО (оплата за счёт экономии).\n'
                         '- **ПКМ-673:** 100% субсидия на энергоаудит частных домов.\n'
                         '\n'
                         '> **Задача 1.1:** $2\\,400\\text{ тыс. кВт}\\cdot\\text{ч}$ ($294{,}7\\text{ '
                         'т.у.т.}$) + $180\\text{ тыс. м}^3$ газа ($207{,}0\\text{ т.у.т.}$) = '
                         '$501{,}7\\text{ т.у.т./год} > 500 \\rightarrow$ обязательный аудит.',
                   'en': '## Lesson Objective\n'
                         "Understand energy auditing fundamentals, the four audit types, and Uzbekistan's "
                         'legal framework (**Law ZRU-940**, **CM Resolution 690**, **CM Resolution '
                         '673/277**).\n'
                         '\n'
                         '![Figure 1.1. Uzbekistan energy audit legal framework and 4 audit '
                         'types](/lessons/audit/dars01_rasm01.png)\n'
                         '\n'
                         '- **CM-690 thresholds:** Enterprises $\\ge 500\\text{ tce/yr}$ (or $\\ge '
                         '250\\text{ t}$ motor fuel); buildings $> 200\\text{ m}^2$ (mandatory A–G rating & '
                         'energy passport).\n'
                         '- **Law ZRU-940 (Art. 12):** ESCO performance contracting.\n'
                         '- **CM-673:** 100% subsidy for residential home energy audits.'},
  'formulas': [{'symbol': 'E_chegara',
                'expression': 'E_yil ≥ 500 t.sh.yo. (yoki ≥ 250 t motor yoqilg‘isi)',
                'unit': 't.sh.yo./yil',
                'description_i18n': {'uz': 'VMQ-690 bo‘yicha korxonalar uchun majburiy audit chegarasi',
                                     'ru': 'Порог обязательного аудита предприятий (ПКМ-690)',
                                     'en': 'Mandatory enterprise audit threshold (VMQ-690)'}},
               {'symbol': 'A_chegara',
                'expression': 'A_bino > 200 m²',
                'unit': 'm²',
                'description_i18n': {'uz': 'VMQ-690 2-ilovasi bo‘yicha A–G toifalash maydon chegarasi',
                                     'ru': 'Порог площади зданий для класса A–G (ПКМ-690)',
                                     'en': 'Building area threshold for A–G rating (VMQ-690)'}}],
  'quiz_data': [{'id': 'aud-1-1',
                 'question_i18n': {'uz': 'VMQ-690 (1-ilova) ga ko‘ra qaysi korxonalar Davlat energetika '
                                         'reyestriga kiritilib, majburiy energiya auditidan o‘tishi shart?',
                                   'ru': 'Какие предприятия подлежат обязательному энергоаудиту по ПКМ-690 '
                                         '(Прил. 1)?',
                                   'en': 'Which enterprises must undergo mandatory energy audits under '
                                         'VMQ-690 (Annex 1)?'},
                 'options_i18n': {'uz': ['Yillik iste’moli ≥ 500 t.sh.yo. yoki ≥ 250 t motor yoqilg‘isi '
                                         'bo‘lgan yuridik shaxslar',
                                         'Yillik iste’moli ≥ 50 t.sh.yo. bo‘lgan barcha do‘konlar',
                                         'Faqat davlat ulushi 100% bo‘lgan zavodlar',
                                         'Faqat tabiiy gaz iste’mol qilmaydigan korxonalar'],
                                  'ru': ['Юрлица с годовым потреблением ≥ 500 т.у.т. или ≥ 250 т моторного '
                                         'топлива',
                                         'Все магазины с потреблением ≥ 50 т.у.т.',
                                         'Только заводы со 100% госдолей',
                                         'Только предприятия без газа'],
                                  'en': ['Legal entities consuming ≥ 500 tce/yr or ≥ 250 t/yr of motor fuel',
                                         'All shops consuming ≥ 50 tce/yr',
                                         'Only 100% state-owned factories',
                                         'Only non-gas enterprises']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'VMQ-690 1-ilovasida majburiy chegara 500 t.sh.yo. yoki 250 '
                                            'tonna motor yoqilg‘isi etib belgilangan.',
                                      'ru': 'ПКМ-690 устанавливает порог ≥ 500 т.у.т. или ≥ 250 т моторного '
                                            'топлива.',
                                      'en': 'VMQ-690 sets the mandatory enterprise threshold at ≥ 500 tce or '
                                            '≥ 250 t motor fuel.'}},
                {'id': 'aud-1-2',
                 'question_i18n': {'uz': 'VMQ-690 (2-ilova) bo‘yicha A–G energiya samaradorligi toifalash '
                                         'tizimi qaysi maydondan boshlab bino va inshootlarga joriy etilgan?',
                                   'ru': 'С какой площади зданий применяется классификация A–G по ПКМ-690 '
                                         '(Прил. 2)?',
                                   'en': 'From what building floor area does the A–G energy rating apply '
                                         'under VMQ-690?'},
                 'options_i18n': {'uz': ['200 m² dan ortiq',
                                         '50 m² dan ortiq',
                                         '1 000 m² dan ortiq',
                                         '5 000 m² dan ortiq'],
                                  'ru': ['Более 200 м²', 'Более 50 м²', 'Более 1 000 м²', 'Более 5 000 м²'],
                                  'en': ['Over 200 m²', 'Over 50 m²', 'Over 1,000 m²', 'Over 5,000 m²']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '2024-yil 1-noyabrdan foydalanish maydoni 200 m² dan ortiq bino '
                                            'va inshootlar uchun A–G toifalash joriy etilgan.',
                                      'ru': 'С 1 ноября 2024 г. шкала A–G применяется для зданий площадью '
                                            'более 200 м².',
                                      'en': 'Since Nov 1, 2024, A–G rating applies to buildings exceeding '
                                            '200 m².'}},
                {'id': 'aud-1-3',
                 'question_i18n': {'uz': 'Ekspress energiya auditining asosiy cheklovi nimada?',
                                   'ru': 'В чём главное ограничение экспресс-энергоаудита?',
                                   'en': 'What is the key limitation of an express energy audit?'},
                 'options_i18n': {'uz': ['2 oygacha bajariladi va dastlabki yoki davriy audit o‘rnini '
                                         'bosmaydi',
                                         'Faqat yoz oylarida o‘tkaziladi',
                                         'Unda o‘lchov asboblaridan foydalanish taqiqlanadi',
                                         'U faqat turar joy uylarida qo‘llaniladi'],
                                  'ru': ['Выполняется до 2 месяцев и не заменяет первичный или периодический '
                                         'аудит',
                                         'Проводится только летом',
                                         'Запрещено использовать приборы',
                                         'Применяется только для жилых домов'],
                                  'en': ['Takes up to 2 months and does not replace an initial or periodic '
                                         'audit',
                                         'Conducted only in summer',
                                         'Instruments are forbidden',
                                         'Applies only to residential houses']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'VMQ-690 bo‘yicha ekspress audit bitta resurs/agregat uchun '
                                            'qisqa (≤ 2 oy) tekshiruv bo‘lib, to‘liq audit o‘rnini bosmaydi.',
                                      'ru': 'Экспресс-аудит (до 2 мес.) проверяет один ресурс/агрегат и не '
                                            'заменяет полный аудит.',
                                      'en': 'An express audit (≤ 2 months) checks one resource/unit and does '
                                            'not replace a full audit.'}},
                {'id': 'aud-1-4',
                 'question_i18n': {'uz': 'O‘RQ-940 qonunining 12-moddasida belgilangan ESKO modeli qanday '
                                         'ishlaydi?',
                                   'ru': 'Как работает модель ЭСКО согласно ст. 12 Закона ЗРУ-940?',
                                   'en': 'How does the ESCO model under Article 12 of Law O‘RQ-940 operate?'},
                 'options_i18n': {'uz': ['ESKO uskunalarni o‘z hisobidan o‘rnatadi va xizmat haqini '
                                         'kelajakda tejalgan energiya pulidan qaytarib oladi',
                                         'Buyurtmachi 100% oldindan naqd pul to‘laydi',
                                         'Davlat barcha zavodlarga bepul qozon tarqatadi',
                                         'Faqat elektr hisoblagichni almashtirish bilan cheklanadi'],
                                  'ru': ['ЭСКО устанавливает оборудование за свой счёт и возвращает затраты '
                                         'из будущей экономии энергии',
                                         'Заказчик оплачивает 100% авансом',
                                         'Государство бесплатно раздаёт котлы',
                                         'Ограничивается заменой электросчётчика'],
                                  'en': ['The ESCO finances equipment upfront and recovers payment from '
                                         'future energy savings',
                                         'The client pays 100% upfront',
                                         'The state distributes free boilers',
                                         'Limited to replacing electricity meters']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'ESKO modeli buyurtmachiga katta boshlang‘ich mablag‘siz '
                                            'energiya tejovchi modernizatsiya o‘tkazish imkonini beradi.',
                                      'ru': 'Модель ЭСКО позволяет провести модернизацию без крупных '
                                            'начальных вложений заказчика.',
                                      'en': 'ESCO enables energy upgrades without large upfront capital from '
                                            'the client.'}},
                {'id': 'aud-1-5',
                 'question_i18n': {'uz': 'VMQ-673 qaroriga muvofiq aholi uy-joylari energiya auditi xarajati '
                                         'davlat tomonidan necha foiz subsidiya qilinadi?',
                                   'ru': 'Какую долю стоимости энергоаудита жилья субсидирует государство по '
                                         'ПКМ-673?',
                                   'en': 'What percentage of residential energy audit cost is subsidized by '
                                         'the state under VMQ-673?'},
                 'options_i18n': {'uz': ['100%', '50%', '20%', '10%'],
                                  'ru': ['100%', '50%', '20%', '10%'],
                                  'en': ['100%', '50%', '20%', '10%']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'VMQ-673 bo‘yicha aholi uy-joylari energiya auditi 100% davlat '
                                            'tomonidan subsidiya qilinadi (15 kun ichida bajariladi).',
                                      'ru': 'По ПКМ-673 энергоаудит жилья населения субсидируется на 100% '
                                            '(выполняется за 15 дней).',
                                      'en': 'Under VMQ-673, residential energy audits receive a 100% state '
                                            'subsidy (completed within 15 days).'}}]},
 {'order_index': 2,
  'title_i18n': {'uz': '2-dars. Energiya resurslari, o‘lchov birliklari va CO₂ emissiya hisobi',
                 'ru': 'Урок 2. Энергоресурсы, единицы измерения и расчёт выбросов CO₂',
                 'en': 'Lesson 2. Energy Resources, Unit Conversions & CO₂ Emissions'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Elektr, issiqlik va gaz iste’molini yagona o‘lchov birligiga '
                         '($\\text{kVt}\\cdot\\text{soat}$, $\\text{GJ}$, $\\text{t.sh.yo.}$) o‘tkazish, '
                         'quvvat va energiyani farqlash hamda O‘zbekiston tarmog‘i bo‘yicha **$\\text{CO}_2$ '
                         'emissiya** hisobini o‘rganish.\n'
                         '\n'
                         '## 2.1. Quvvat (kVt) va energiya (kVt·soat) farqi\n'
                         '- **Quvvat ($P$, Vt yoki kVt):** Uskuna ayni bir soniyada qancha ish '
                         'bajarayotganini (tezlik — km/soat kabi) ko‘rsatadi.\n'
                         '- **Energiya ($E$, kVt·soat yoki Joul):** Ma’lum vaqt ichida sarflangan jami '
                         'hajmni (masofa — km kabi) bildiradi:\n'
                         '\n'
                         '$$E = P \\cdot t, \\qquad E_{\\text{yil}} = P \\cdot k_{\\text{yuk}} \\cdot '
                         't_{\\text{yil}}$$\n'
                         '\n'
                         'Bu yerda $k_{\\text{yuk}}$ — o‘rtacha yuklanish koeffitsiyenti (odatda '
                         '$0{,}6\\text{--}0{,}85$).\n'
                         '\n'
                         '## 2.2. Har xil resurslarni yagona birlikka o‘tkazish\n'
                         '**Shartli yoqilg‘i (t.sh.yo.)** — yonish issiqligi aniq **$7\\,000\\text{ '
                         'kkal/kg}$ ($29{,}308\\text{ MJ/kg}$)** deb qabul qilingan etalon yoqilg‘idir. Bino '
                         'solishtirma iste’moli (**EUI**) esa '
                         '$\\text{kVt}\\cdot\\text{soat}/(\\text{m}^2\\cdot\\text{yil})$ da yuritiladi.\n'
                         '\n'
                         '| Energiya birligi / Resurs | $\\text{kVt}\\cdot\\text{soat}$ ekvivalenti | '
                         '$\\text{GJ}$ ($\\text{MJ}$) ekvivalenti | $\\text{t.sh.yo.}$ ekvivalenti |\n'
                         '|---|---|---|---|\n'
                         '| **1 kVt·soat** (elektr/issiqlik) | 1,000 | 0,0036 GJ (3,6 MJ) | 0,0001228 '
                         't.sh.yo. |\n'
                         '| **1 Gkal** (issiqlik energiyasi) | 1 163,0 | 4,1868 GJ | 0,14286 t.sh.yo. |\n'
                         '| **1 m³ tabiiy gaz** (O‘zbekiston) | **9,239*** | 0,03326 GJ (33,26 MJ) | '
                         '0,001135 t.sh.yo. |\n'
                         '| **1 t.sh.yo.** (shartli yoqilg‘i) | 8 141,0 | 29,308 GJ | 1,000 t.sh.yo. |\n'
                         '| **1 tonna ko‘mir** (o‘rtacha) | 4 500–6 200 | 16,2–22,3 GJ | 0,55–0,76 t.sh.yo. '
                         '|\n'
                         '\n'
                         '*Izoh:* Barcha boblararo hisoblarda tabiiy gaz uchun yagona **$9{,}239\\text{ '
                         'kVt}\\cdot\\text{soat/m}^3$** ($\\approx 7\\,945\\text{ kkal/m}^3$) ekvivalenti '
                         'ishlatiladi.\n'
                         '\n'
                         '![2.1-rasm. Energiya birliklari konversiyasi va 242 m² uyning yillik energiya + '
                         'CO₂ balansi](/lessons/audit/dars02_rasm01.png)\n'
                         '\n'
                         '## 2.3. Birlamchi energiya va $\\text{CO}_2$ emissiya hisobi (IGES 2024)\n'
                         'Hisoblagichda ko‘rinadigan energiya — **yakuniy energiya**; lekin $1\\text{ '
                         'kVt}\\cdot\\text{soat}$ elektr rozetkaga yetib kelguncha IESda '
                         '**$2{,}5\\text{--}2{,}8\\text{ kVt}\\cdot\\text{soat}$** birlamchi gaz yoqiladi '
                         '(gaz uchun birlamchi koeffitsiyent $\\approx 1{,}1$).\n'
                         '\n'
                         '**IGES 2024** ma’lumotlariga ko‘ra O‘zbekiston elektr tarmog‘i emissiya omili '
                         '**$0{,}577\\text{ kg CO}_2/\\text{kVt}\\cdot\\text{soat}$**, tabiiy gaz uchun '
                         '**$1{,}96\\text{ kg CO}_2/\\text{m}^3$**:\n'
                         '\n'
                         '$$M_{\\text{CO}_2} = \\frac{E_{\\text{el}} \\cdot 0{,}577 + V_{\\text{gaz}} \\cdot '
                         '1{,}96}{1000} \\quad (\\text{tonna CO}_2/\\text{yil})$$\n'
                         '\n'
                         '## 2.4. Amaliy masalalar\n'
                         '\n'
                         '> **2.1-amaliy masala. $242\\text{ m}^2$ uyning umumiy energiya balansi va EUI '
                         'ko‘rsatkichi**\n'
                         '> **Sharti:** Toshkentdagi $242\\text{ m}^2$ turar joy yiliga $8\\,878\\text{ '
                         'kVt}\\cdot\\text{soat}$ elektr va $4\\,200\\text{ m}^3$ tabiiy gaz iste’mol '
                         'qiladi. Jami yakuniy energiya, t.sh.yo. va EUI ni toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Gaz ekvivalenti: $E_{\\text{gaz}} = 4\\,200 \\times 9{,}239 = 38\\,804\\text{ '
                         'kVt}\\cdot\\text{soat/yil}$.\n'
                         '> 2. Jami yakuniy energiya: $E_{\\text{jami}} = 8\\,878 + 38\\,804 = '
                         '\\mathbf{47\\,682\\text{ kVt}\\cdot\\text{soat/yil}}$.\n'
                         '> 3. t.sh.yo. ga o‘tkazish: $47\\,682 / 8\\,141 = \\mathbf{5{,}86\\text{ '
                         't.sh.yo./yil}}$.\n'
                         '> 4. Solishtirma iste’mol (EUI): $47\\,682 / 242 = \\mathbf{197{,}0\\text{ '
                         'kVt}\\cdot\\text{soat}/(\\text{m}^2\\cdot\\text{yil})}$.\n'
                         '\n'
                         '> **2.2-amaliy masala. Yillik $\\text{CO}_2$ tashlamasini hisoblash**\n'
                         '> **Sharti:** Yuqoridagi $242\\text{ m}^2$ uyning yillik $\\text{CO}_2$ '
                         'tashlamasini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Elektrdan: $8\\,878 \\times 0{,}577 = 5\\,123\\text{ kg} = 5{,}12\\text{ t '
                         'CO}_2$.\n'
                         '> 2. Gazdan: $4\\,200 \\times 1{,}96 = 8\\,232\\text{ kg} = 8{,}23\\text{ t '
                         'CO}_2$.\n'
                         '> 3. Jami: $5{,}12 + 8{,}23 = \\mathbf{13{,}35\\text{ tonna CO}_2/\\text{yil}}$.\n'
                         '\n'
                         '## 2-dars bo‘yicha xulosa\n'
                         '- $1\\text{ Gkal} = 1\\,163\\text{ kVt}\\cdot\\text{soat}$; $1\\text{ t.sh.yo.} = '
                         '8\\,141\\text{ kVt}\\cdot\\text{soat} = 29{,}308\\text{ GJ}$; $1\\text{ '
                         'm}^3\\text{ gaz} = 9{,}239\\text{ kVt}\\cdot\\text{soat}$.\n'
                         '- O‘zbekiston elektr tarmog‘i uchun zamonaviy emissiya omili **$0{,}577\\text{ kg '
                         'CO}_2/\\text{kVt}\\cdot\\text{soat}$** (IGES 2024).\n'
                         '- **EUI** ($\\text{kVt}\\cdot\\text{soat}/(\\text{m}^2\\cdot\\text{yil})$) turli '
                         'o‘lchamdagi binolarni adolatli taqqoslashning bosh mezonidir.',
                   'ru': '## Цель урока\n'
                         'Освоить пересчёт энергоресурсов в единые единицы ($\\text{кВт}\\cdot\\text{ч}$, '
                         'ГДж, т.у.т.), расчёт EUI и выбросов $\\text{CO}_2$ для Узбекистана (IGES 2024).\n'
                         '\n'
                         '![Рис. 2.1. Конверсия единиц и баланс дома 242 '
                         'м²](/lessons/audit/dars02_rasm01.png)\n'
                         '\n'
                         '$$M_{\\text{CO}_2} = \\frac{E_{\\text{эл}} \\cdot 0{,}577 + V_{\\text{газ}} \\cdot '
                         '1{,}96}{1000}$$\n'
                         '\n'
                         '> **Задача 2.1–2.2:** Дом $242\\text{ м}^2$ ($8\\,878\\text{ кВт}\\cdot\\text{ч}$ '
                         '+ $4\\,200\\text{ м}^3$ газа): $E_{\\text{итого}} = 47\\,682\\text{ '
                         'кВт}\\cdot\\text{ч/год}$ ($5{,}86\\text{ т.у.т.}$), $\\text{EUI} = 197{,}0\\text{ '
                         'кВт}\\cdot\\text{ч}/(\\text{м}^2\\cdot\\text{год})$, выбросы $13{,}35\\text{ т '
                         'CO}_2/\\text{год}$.',
                   'en': '## Lesson Objective\n'
                         'Convert electricity, natural gas, and district heat into common units '
                         '($\\text{kWh}$, $\\text{GJ}$, $\\text{tce}$), compute EUI, and calculate '
                         "$\\text{CO}_2$ emissions using Uzbekistan's IGES 2024 grid factor.\n"
                         '\n'
                         '![Figure 2.1. Energy unit conversions and 242 m² house energy + CO₂ '
                         'balance](/lessons/audit/dars02_rasm01.png)\n'
                         '\n'
                         '$$M_{\\text{CO}_2} = \\frac{E_{\\text{el}} \\cdot 0.577 + V_{\\text{gas}} \\cdot '
                         '1.96}{1000}$$\n'
                         '\n'
                         '> **Worked Example 2.1–2.2:** A $242\\text{ m}^2$ Tashkent home ($8\\,878\\text{ '
                         'kWh}$ + $4\\,200\\text{ m}^3$ gas) consumes $47\\,682\\text{ kWh/yr}$ '
                         '($5.86\\text{ tce}$, $\\text{EUI} = 197.0\\text{ kWh/(m}^2\\cdot\\text{yr)}$) and '
                         'emits $13.35\\text{ t CO}_2/\\text{yr}$.'},
  'formulas': [{'symbol': 'E',
                'expression': 'E = P · t ; E_yil = P · k_yuk · t_yil',
                'unit': 'kVt·soat',
                'description_i18n': {'uz': 'Quvvat va ishlash vaqti bo‘yicha energiya sarfi',
                                     'ru': 'Потребление энергии по мощности и времени',
                                     'en': 'Energy consumption from power and operating hours'}},
               {'symbol': 'M_CO2',
                'expression': 'M_CO2 = (E_el · 0,577 + V_gaz · 1,96) / 1000',
                'unit': 't CO₂/yil',
                'description_i18n': {'uz': 'O‘zbekiston tarmog‘i bo‘yicha yillik CO₂ tashlamasi (IGES 2024)',
                                     'ru': 'Годовые выбросы CO₂ для сети РУз (IGES 2024)',
                                     'en': 'Annual CO₂ emissions for Uzbekistan grid (IGES 2024)'}}],
  'quiz_data': [{'id': 'aud-2-1',
                 'question_i18n': {'uz': '1 tonna shartli yoqilg‘i (t.sh.yo.) necha kVt·soat va necha GJ ga '
                                         'teng?',
                                   'ru': 'Чему равна 1 тонна условного топлива (т.у.т.) в кВт·ч и ГДж?',
                                   'en': 'How many kWh and GJ equal 1 tonne of coal equivalent (tce)?'},
                 'options_i18n': {'uz': ['8 141 kVt·soat va 29,308 GJ',
                                         '1 163 kVt·soat va 4,1868 GJ',
                                         '1 000 kVt·soat va 3,6 GJ',
                                         '9 239 kVt·soat va 33,26 GJ'],
                                  'ru': ['8 141 кВт·ч и 29,308 ГДж',
                                         '1 163 кВт·ч и 4,1868 ГДж',
                                         '1 000 кВт·ч и 3,6 ГДж',
                                         '9 239 кВт·ч и 33,26 ГДж'],
                                  'en': ['8,141 kWh and 29.308 GJ',
                                         '1,163 kWh and 4.1868 GJ',
                                         '1,000 kWh and 3.6 GJ',
                                         '9,239 kWh and 33.26 GJ']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Etalon shartli yoqilg‘i (7 000 kkal/kg) 29,308 GJ yoki 8 141 '
                                            'kVt·soat ga teng.',
                                      'ru': 'Эталонное условное топливо (7 000 ккал/кг) равно 29,308 ГДж или '
                                            '8 141 кВт·ч.',
                                      'en': '1 tce (7,000 kcal/kg) equals 29.308 GJ or 8,141 kWh.'}},
                {'id': 'aud-2-2',
                 'question_i18n': {'uz': 'O‘zbekiston turar joy binolari energiya balansida 1 m³ tabiiy '
                                         'gazning yagona issiqlik ekvivalenti qancha olinadi?',
                                   'ru': 'Какой единый тепловой эквивалент 1 м³ природного газа принят для '
                                         'баланса зданий в РУз?',
                                   'en': 'What unified thermal equivalent is adopted for 1 m³ of natural gas '
                                         'in Uzbekistan building audits?'},
                 'options_i18n': {'uz': ['9,239 kVt·soat (33,26 MJ)',
                                         '1,163 kVt·soat (4,18 MJ)',
                                         '3,600 kVt·soat (12,96 MJ)',
                                         '15,500 kVt·soat (55,8 MJ)'],
                                  'ru': ['9,239 кВт·ч (33,26 МДж)',
                                         '1,163 кВт·ч (4,18 МДж)',
                                         '3,600 кВт·ч (12,96 МДж)',
                                         '15,500 кВт·ч (55,8 МДж)'],
                                  'en': ['9.239 kWh (33.26 MJ)',
                                         '1.163 kWh (4.18 MJ)',
                                         '3.600 kWh (12.96 MJ)',
                                         '15.500 kWh (55.8 MJ)']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Barcha boblararo jadval uyg‘unligi uchun 1 m³ tabiiy gaz = '
                                            '9,239 kVt·soat (33,26 MJ) qabul qilinadi.',
                                      'ru': 'Для согласованности расчётов принято 1 м³ газа = 9,239 кВт·ч '
                                            '(33,26 МДж).',
                                      'en': 'For consistent calculations across audit tables, 1 m³ natural '
                                            'gas = 9.239 kWh (33.26 MJ).'}},
                {'id': 'aud-2-3',
                 'question_i18n': {'uz': 'IGES 2024 ma’lumotlariga ko‘ra O‘zbekiston elektr tarmog‘i uchun '
                                         'CO₂ emissiya omili qancha?',
                                   'ru': 'Каков фактор выбросов CO₂ для электросети Узбекистана по данным '
                                         'IGES 2024?',
                                   'en': "What is Uzbekistan's grid electricity CO₂ emission factor "
                                         'according to IGES 2024?'},
                 'options_i18n': {'uz': ['0,577 kg CO₂/kVt·soat',
                                         '0,120 kg CO₂/kVt·soat',
                                         '1,960 kg CO₂/kVt·soat',
                                         '0,050 kg CO₂/kVt·soat'],
                                  'ru': ['0,577 кг CO₂/кВт·ч',
                                         '0,120 кг CO₂/кВт·ч',
                                         '1,960 кг CO₂/кВт·ч',
                                         '0,050 кг CO₂/кВт·ч'],
                                  'en': ['0.577 kg CO₂/kWh',
                                         '0.120 kg CO₂/kWh',
                                         '1.960 kg CO₂/kWh',
                                         '0.050 kg CO₂/kWh']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'O‘zbekiston elektr tarmog‘i asosan gazli IESlarga tayanganligi '
                                            'sababli omil 0,577 kg CO₂/kVt·soat.',
                                      'ru': 'Поскольку генерация РУз основана на газовых ТЭС, фактор равен '
                                            '0,577 кг CO₂/кВт·ч.',
                                      'en': 'Because Uzbekistan relies primarily on gas-fired TPPs, the grid '
                                            'factor is 0.577 kg CO₂/kWh.'}},
                {'id': 'aud-2-4',
                 'question_i18n': {'uz': '100 Gkal issiqlik energiyasi necha kVt·soat ga teng?',
                                   'ru': 'Сколько кВт·ч составляет 100 Гкал тепловой энергии?',
                                   'en': 'How many kWh is 100 Gcal of thermal energy?'},
                 'options_i18n': {'uz': ['116 300 kVt·soat',
                                         '11 630 kVt·soat',
                                         '81 410 kVt·soat',
                                         '92 390 kVt·soat'],
                                  'ru': ['116 300 кВт·ч', '11 630 кВт·ч', '81 410 кВт·ч', '92 390 кВт·ч'],
                                  'en': ['116,300 kWh', '11,630 kWh', '81,410 kWh', '92,390 kWh']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '1 Gkal = 1 163 kVt·soat bo‘lgani uchun 100 × 1 163 = 116 300 '
                                            'kVt·soat.',
                                      'ru': 'Поскольку 1 Гкал = 1 163 кВт·ч, 100 × 1 163 = 116 300 кВт·ч.',
                                      'en': 'Since 1 Gcal = 1,163 kWh, 100 × 1,163 = 116,300 kWh.'}},
                {'id': 'aud-2-5',
                 'question_i18n': {'uz': '2 kVt quvvatli elektr isitkich kuniga 5 soat ishlasa, 30 kunda '
                                         'qancha energiya sarflaydi?',
                                   'ru': 'Сколько энергии потребит обогреватель 2 кВт за 30 дней при работе '
                                         '5 ч/день?',
                                   'en': 'How much energy does a 2 kW heater consume in 30 days running 5 '
                                         'hours/day?'},
                 'options_i18n': {'uz': ['300 kVt·soat', '60 kVt·soat', '150 kVt·soat', '600 kVt·soat'],
                                  'ru': ['300 кВт·ч', '60 кВт·ч', '150 кВт·ч', '600 кВт·ч'],
                                  'en': ['300 kWh', '60 kWh', '150 kWh', '600 kWh']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'E = P · t = 2 kVt × (5 soat × 30 kun) = 2 × 150 = 300 kVt·soat.',
                                      'ru': 'E = P · t = 2 кВт × 150 ч = 300 кВт·ч.',
                                      'en': 'E = P · t = 2 kW × 150 h = 300 kWh.'}}]},
 {'order_index': 3,
  'title_i18n': {'uz': '3-dars. Energiya auditi bosqichlari va bazaviy ma’lumotlarni yig‘ish',
                 'ru': 'Урок 3. Этапы энергоаудита и сбор базовых данных',
                 'en': 'Lesson 3. Energy Audit Stages & Baseline Data Collection'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         '**VMQ-690** va **ISO 50002-1 / DIN EN 16247** bo‘yicha audit bosqichlarini '
                         'ketma-ket o‘rganish, hujjatlar ro‘yxatini shakllantirish, so‘rovnoma o‘tkazish va '
                         '**bazaviy chiziqni (Energy Baseline)** to‘g‘ri qurish.\n'
                         '\n'
                         '## 3.1. Energiya auditining 6 bosqichli sikli\n'
                         'VMQ-690 (1-ilova: korxonalar uchun 4 bosqich; 2-ilova: binolar uchun 6 bosqich) '
                         'hamda xalqaro **ISO 50002-1 / DIN EN 16247-1** standartlari o‘zaro to‘liq '
                         'uyg‘unlashgan:\n'
                         '\n'
                         '![3.1-rasm. VMQ-690 va ISO 50002-1 standartlari bo‘yicha energiya auditining 6 '
                         'bosqichli sikli](/lessons/audit/dars03_rasm01.png)\n'
                         '\n'
                         '## 3.2. Dastlabki hujjatlar paketi\n'
                         'VMQ-690 ga ko‘ra, hujjatlarning haqqoniyligiga **buyurtmachi**, tahlil va '
                         'xulosaning to‘g‘riligiga esa **energiya auditori** javobgardir:\n'
                         '1. **Kadastr va arxitektura hujjatlari:** Umumiy va isitiladigan maydon '
                         '($\\text{m}^2$), qavatlar soni, qurilgan yili, devor/tom konstruksiyasi.\n'
                         '2. **Hisoblagich ko‘rsatkichlari va shartnomalar:** Binolar uchun kamida oxirgi '
                         '**3 yil**, sanoat korxonalari uchun oxirgi **5 yil** oylik elektr, gaz, issiqlik '
                         'va suv fakturalari (akt-sverkalar).\n'
                         '3. **Uskunalar inventarizatsiyasi:** Qozonlar, nasoslar, konditsionerlar, liftlar, '
                         'yoritish va elektr motorlarining nominal quvvati va ish rejimi.\n'
                         '4. **Foydalanuvchilar so‘rovnomasi (VMQ-690, 27-band):** Qishda qaysi xonalar '
                         'sovishi yoki yozda qizishi bo‘yicha yashovchi/ishlovchilar fikri.\n'
                         '\n'
                         '## 3.3. Bazaviy chiziq (Baseline), anomaliyalar va normalizatsiya\n'
                         'Oylik ma’lumotlarda ikki qism ajratiladi:\n'
                         '- **Bazaviy yuklama (baseload):** yil davomida ob-havodan qat’i nazar '
                         'sarflanadigan energiya (yoritish, muzlatkich, server, issiq suv);\n'
                         '- **Mavsumiy yuklama:** qishda isitish va yozda sovutish hisobiga keskin ortadigan '
                         'qism.\n'
                         '\n'
                         '> **Amaliyotda ko‘p uchraydigan ma’lumot xatolari:** Real auditlarda (masalan, 12 '
                         'ta TTJ auditida) hisoblagichning ayrim oylarda «0,000 Gkal» ko‘rsatishi, bir '
                         'nechta binoning bitta umumiy hisoblagichga ulanganligi yoki kadastr maydoni bilan '
                         'isitiladigan maydonning farqi ko‘p uchraydi. Auditor bunday anomaliyalarni taxmin '
                         'bilan to‘ldirmasligi, aktda ochiq qayd etishi va o‘lchov asbobi bilan tekshirishi '
                         'shart.\n'
                         '\n'
                         '**Solishtirma energiya ko‘rsatkichi (EnPI) va ob-havo (HDD) bo‘yicha '
                         'normalizatsiya:**\n'
                         '\n'
                         '$$\\text{EnPI} = \\frac{E_{\\text{davr}}}{X}, \\qquad E_{\\text{norm}} = '
                         'E_{\\text{fakt}} \\cdot '
                         '\\frac{\\text{HDD}_{\\text{me’yor}}}{\\text{HDD}_{\\text{fakt}}}$$\n'
                         '\n'
                         'Bu yerda $X$ — ta’sir etuvchi omil (maydon $\\text{m}^2$, mahsulot tonnasi yoki '
                         'talabalar soni); $\\text{HDD}$ — isitish davri daraja-sutkalari '
                         '($^\\circ\\text{C}\\cdot\\text{sutka}$).\n'
                         '\n'
                         '## 3.4. Amaliy masalalar\n'
                         '\n'
                         '> **3.1-amaliy masala. Bazaviy va mavsumiy yuklamani ajratish**\n'
                         '> **Sharti:** O‘quv binosida may–sentabr (isitishsiz) oylarida o‘rtacha oylik gaz '
                         'sarfi issiq suv uchun $450\\text{ m}^3/\\text{oy}$. Yillik jami gaz sarfi '
                         '$18\\,400\\text{ m}^3$. Isitishga va issiq suvga ketgan gaz ulushlarini ajrating.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Yillik bazaviy (issiq suv) gaz sarfi: $450 \\times 12 = 5\\,400\\text{ '
                         'm}^3/\\text{yil}$ (**29,3%**).\n'
                         '> 2. Isitishga sarflangan gaz: $18\\,400 - 5\\,400 = 13\\,000\\text{ '
                         'm}^3/\\text{yil}$ (**70,7%**).\n'
                         '>\n'
                         '> **Xulosa:** Gazning 70% dan ortig‘i isitishga ketmoqda — asosiy e’tibor bino '
                         'qobig‘i va qozonxonaga qaratilishi lozim.\n'
                         '\n'
                         '> **3.2-amaliy masala. Ob-havo bo‘yicha normalizatsiya**\n'
                         '> **Sharti:** Bino 2025-yil qishida ($\\text{HDD}_{\\text{fakt}} = 2\\,100\\ '
                         '^\\circ\\text{C}\\cdot\\text{sutka}$) isitish uchun $63\\,000\\text{ '
                         'kVt}\\cdot\\text{soat}$ sarfladi. Hududning ko‘p yillik me’yori '
                         '$\\text{HDD}_{\\text{me’yor}} = 2\\,400\\ ^\\circ\\text{C}\\cdot\\text{sutka}$. '
                         'Me’yoriy qishda sarf qancha bo‘lardi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> $$E_{\\text{norm}} = 63\\,000 \\times \\frac{2\\,400}{2\\,100} = 63\\,000 '
                         '\\times 1{,}143 = \\mathbf{72\\,000\\text{ kVt}\\cdot\\text{soat/yil}}$$\n'
                         '\n'
                         '## 3-dars bo‘yicha xulosa\n'
                         '- Bino auditida **3 yillik**, sanoat auditida **5 yillik** faktura va hisoblagich '
                         'ma’lumotlari yig‘iladi.\n'
                         '- Bazaviy yuklamani mavsumiy yuklamadan ajratish energiya isrofining haqiqiy '
                         'manbasini darhol ko‘rsatadi.\n'
                         '- Yillararo taqqoslashda albatta ob-havo (**HDD**) yoki ishlab chiqarish hajmi '
                         'bo‘yicha normalizatsiya qilinadi.',
                   'ru': '## Цель урока\n'
                         'Изучить 6 этапов энергоаудита (ПКМ-690 / ISO 50002-1), пакет исходных данных (3 '
                         'года для зданий, 5 лет для предприятий), разделение базовой и сезонной нагрузок и '
                         'нормализацию по HDD.\n'
                         '\n'
                         '![Рис. 3.1. 6-этапный цикл энергоаудита по ПКМ-690 и ISO '
                         '50002-1](/lessons/audit/dars03_rasm01.png)\n'
                         '\n'
                         '$$\\text{EnPI} = \\frac{E_{\\text{пер}}}{X}, \\qquad E_{\\text{норм}} = '
                         'E_{\\text{факт}} \\cdot '
                         '\\frac{\\text{HDD}_{\\text{норм}}}{\\text{HDD}_{\\text{факт}}}$$\n'
                         '\n'
                         '> **Задача 3.2:** $63\\,000 \\times (2400/2100) = 72\\,000\\text{ '
                         'кВт}\\cdot\\text{ч/год}$.',
                   'en': '## Lesson Objective\n'
                         'Master the 6-stage ISO 50002-1 / CM-690 audit workflow, 3–5 year utility bill '
                         'collection, baseload vs seasonal load disaggregation, and HDD weather '
                         'normalization.\n'
                         '\n'
                         '![Figure 3.1. Six-stage energy audit cycle (CM-690 & ISO '
                         '50002-1)](/lessons/audit/dars03_rasm01.png)\n'
                         '\n'
                         '$$\\text{EnPI} = \\frac{E_{\\text{period}}}{X}, \\qquad E_{\\text{norm}} = '
                         'E_{\\text{actual}} \\cdot '
                         '\\frac{\\text{HDD}_{\\text{norm}}}{\\text{HDD}_{\\text{actual}}}$$\n'
                         '\n'
                         '> **Worked Example 3.2:** Normalizing $63\\,000\\text{ kWh}$ from $\\text{HDD} = '
                         '2100$ to $2400$ gives $72\\,000\\text{ kWh/yr}$.'},
  'formulas': [{'symbol': 'EnPI',
                'expression': 'EnPI = E_davr / X',
                'unit': 'kVt·soat/birlik',
                'description_i18n': {'uz': 'Solishtirma energiya samaradorligi ko‘rsatkichi',
                                     'ru': 'Удельный показатель энергоэффективности',
                                     'en': 'Energy Performance Indicator'}},
               {'symbol': 'E_norm',
                'expression': 'E_norm = E_fakt · (HDD_me’yor / HDD_fakt)',
                'unit': 'kVt·soat/yil',
                'description_i18n': {'uz': 'Ob-havo (HDD) bo‘yicha normalizatsiya qilingan iste’mol',
                                     'ru': 'Потребление, нормализованное по HDD',
                                     'en': 'Weather-normalized energy consumption'}}],
  'quiz_data': [{'id': 'aud-3-1',
                 'question_i18n': {'uz': 'Energiya auditida binolar va sanoat korxonalari uchun kamida necha '
                                         'yillik oylik fakturalar yig‘iladi?',
                                   'ru': 'За сколько лет собираются ежемесячные счета при аудите зданий и '
                                         'предприятий?',
                                   'en': 'How many years of monthly utility bills are collected for '
                                         'buildings vs. industrial facilities?'},
                 'options_i18n': {'uz': ['Binolar — 3 yil, sanoat — 5 yil',
                                         'Binolar — 1 oy, sanoat — 6 oy',
                                         'Har ikkisida faqat 1 yil',
                                         'Binolar — 10 yil, sanoat — 1 yil'],
                                  'ru': ['Здания — 3 года, предприятия — 5 лет',
                                         'Здания — 1 мес., предприятия — 6 мес.',
                                         'Для обоих только 1 год',
                                         'Здания — 10 лет, предприятия — 1 год'],
                                  'en': ['Buildings — 3 years, industry — 5 years',
                                         'Buildings — 1 month, industry — 6 months',
                                         'Only 1 year for both',
                                         'Buildings — 10 years, industry — 1 year']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Bino auditida kamida oxirgi 3 yil, sanoat auditida esa 5 yillik '
                                            'statistika yig‘iladi.',
                                      'ru': 'Для зданий требуется статистика минимум за 3 года, для '
                                            'предприятий — за 5 лет.',
                                      'en': 'Building audits require at least 3 years of data; industrial '
                                            'audits require 5 years.'}},
                {'id': 'aud-3-2',
                 'question_i18n': {'uz': 'VMQ-690 ga ko‘ra taqdim etilgan hujjatlarning haqqoniyligiga kim '
                                         'javobgar?',
                                   'ru': 'Кто отвечает за достоверность исходных документов по ПКМ-690?',
                                   'en': 'Who is legally responsible for the accuracy of provided source '
                                         'documents under VMQ-690?'},
                 'options_i18n': {'uz': ['Buyurtmachi (tahlil va xulosaga — energiya auditori)',
                                         'Faqat energiya auditori',
                                         'Faqat kadastr xizmati',
                                         'Hech kim javobgar emas'],
                                  'ru': ['Заказчик (за анализ и выводы — энергоаудитор)',
                                         'Только энергоаудитор',
                                         'Только кадастровая служба',
                                         'Никто не отвечает'],
                                  'en': ['The client (while the energy auditor is responsible for analysis '
                                         'and conclusions)',
                                         'Only the energy auditor',
                                         'Only the cadastre office',
                                         'Nobody']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Hujjatlarning haqqoniyligiga buyurtmachi, muhandislik tahlili '
                                            'va xulosaga auditor javobgar.',
                                      'ru': 'За достоверность данных отвечает заказчик, за расчёты и '
                                            'заключение — аудитор.',
                                      'en': 'The client is responsible for source data accuracy; the auditor '
                                            'for analysis and conclusions.'}},
                {'id': 'aud-3-3',
                 'question_i18n': {'uz': 'Hisoblagich ma’lumotida bir oy «0,000 Gkal» chiqib qolsa, auditor '
                                         'qanday yo‘l tutishi shart?',
                                   'ru': 'Как должен поступить аудитор, если за один месяц в показаниях '
                                         'стоит «0,000 Гкал»?',
                                   'en': "What must an auditor do if a monthly meter reading shows '0.000 "
                                         "Gcal'?"},
                 'options_i18n': {'uz': ['Taxmin bilan to‘ldirmaydi, balki aktda ochiq qayd etadi va o‘lchov '
                                         'asbobi bilan tekshiradi',
                                         'O‘rtacha qiymatni yashirincha yozib qo‘yadi',
                                         'O‘sha oyni hisobotdan butunlay o‘chiradi',
                                         'Bino isitilmagan deb hisoblaydi'],
                                  'ru': ['Не додумывает, а фиксирует в акте и проверяет приборами',
                                         'Тайно подставляет среднее значение',
                                         'Удаляет этот месяц из отчёта',
                                         'Считает, что здание не отапливалось'],
                                  'en': ['Never guess—document the anomaly openly in the protocol and verify '
                                         'with instruments',
                                         'Silently fill in an average value',
                                         'Delete that month from the report',
                                         'Assume the building had no heating']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Anomaliyalarni taxmin bilan to‘ldirish qat’iyan man etiladi — '
                                            'aktda qayd etib instrumental tekshirish shart.',
                                      'ru': 'Запрещено заполнять пробелы догадками — требуется фиксация в '
                                            'акте и проверка.',
                                      'en': 'Anomalies must never be guessed; they must be logged and '
                                            'verified instrumentally.'}},
                {'id': 'aud-3-4',
                 'question_i18n': {'uz': 'Iliq qishda (HDD_fakt = 2 100) bino 63 000 kVt·soat sarfladi. '
                                         'Me’yoriy qishda (HDD_me’yor = 2 400) normalizatsiyalangan sarf '
                                         'qancha?',
                                   'ru': 'В тёплую зиму (HDD=2100) расход составил 63 000 кВт·ч. Каков '
                                         'нормализованный расход при HDD=2400?',
                                   'en': 'In a mild winter (HDD=2,100) heating used 63,000 kWh. What is the '
                                         'normalized demand at standard HDD=2,400?'},
                 'options_i18n': {'uz': ['72 000 kVt·soat/yil',
                                         '55 125 kVt·soat/yil',
                                         '63 000 kVt·soat/yil',
                                         '84 000 kVt·soat/yil'],
                                  'ru': ['72 000 кВт·ч/год',
                                         '55 125 кВт·ч/год',
                                         '63 000 кВт·ч/год',
                                         '84 000 кВт·ч/год'],
                                  'en': ['72,000 kWh/yr', '55,125 kWh/yr', '63,000 kWh/yr', '84,000 kWh/yr']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'E_norm = 63 000 × (2 400 / 2 100) = 72 000 kVt·soat/yil.',
                                      'ru': 'E_норм = 63 000 × (2 400 / 2 100) = 72 000 кВт·ч/год.',
                                      'en': 'E_norm = 63,000 × (2,400 / 2,100) = 72,000 kWh/yr.'}},
                {'id': 'aud-3-5',
                 'question_i18n': {'uz': 'Yozgi (isitishsiz) oylarda oylik gaz sarfi 450 m³/oy, yillik jami '
                                         'gaz esa 18 400 m³ bo‘lsa, isitishga necha m³ gaz ketgan?',
                                   'ru': 'Летом расход газа 450 м³/мес., за год 18 400 м³. Сколько газа ушло '
                                         'на отопление?',
                                   'en': 'If non-heating summer gas use is 450 m³/month and annual total is '
                                         '18,400 m³, how much gas went to heating?'},
                 'options_i18n': {'uz': ['13 000 m³/yil (70,7%)',
                                         '5 400 m³/yil (29,3%)',
                                         '17 950 m³/yil',
                                         '9 200 m³/yil'],
                                  'ru': ['13 000 м³/год (70,7%)',
                                         '5 400 м³/год (29,3%)',
                                         '17 950 м³/год',
                                         '9 200 м³/год'],
                                  'en': ['13,000 m³/yr (70.7%)',
                                         '5,400 m³/yr (29.3%)',
                                         '17,950 m³/yr',
                                         '9,200 m³/yr']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Yillik bazaviy (issiq suv) sarf: 450 × 12 = 5 400 m³; isitish: '
                                            '18 400 − 5 400 = 13 000 m³/yil.',
                                      'ru': 'Базовый расход ГВС: 450 × 12 = 5 400 м³; отопление: 18 400 − 5 '
                                            '400 = 13 000 м³/год.',
                                      'en': 'Annual baseload DHW: 450 × 12 = 5,400 m³; space heating: 18,400 '
                                            '− 5,400 = 13,000 m³/yr.'}}]},
 {'order_index': 4,
  'title_i18n': {'uz': '4-dars. Instrumental tekshiruv va zamonaviy o‘lchov asboblari',
                 'ru': 'Урок 4. Инструментальное обследование и современные приборы',
                 'en': 'Lesson 4. Instrumental Inspection & Modern Measurement Tools'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Energiya auditorining **7 ta asosiy o‘lchov asbobi**ni, teplovizion tekshiruvning '
                         '**4 oltin qoidasi**ni va o‘lchov xatoligini (Pilipenko usuli) baholashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 4.1. Energiya auditorining 7 ta asosiy asbobi\n'
                         'VMQ-690 talabiga ko‘ra, barcha o‘lchov vositalari **davlat metrologik qiyoslovidan '
                         '(kalibrovkadan)** o‘tgan bo‘lishi shart.\n'
                         '\n'
                         '| O‘lchov asbobi | Nimani o‘lchaydi? | Qaysi yashirin nuqsonni fosh qiladi? |\n'
                         '|---|---|---|\n'
                         '| **Teplovizor (IR kamera)** | Sirt harorati taqsimoti ($^\\circ\\text{C}$, '
                         'termogramma) | Issiqlik ko‘priklari, izolyatsiya uzilishi, deraza tirqishlari, '
                         'qizigan elektr kontaktlari |\n'
                         '| **Elektr sifat analizatori** | $U, I, P, Q, S, \\cos\\varphi$, garmonikalar '
                         '(THD) | Fazalar nomutanosibligi, past $\\cos\\varphi$, tungi parazit yuklamalar, '
                         'kuchlanish og‘ishi |\n'
                         '| **Tutun gazi analizatori** | $\\text{O}_2, \\text{CO}, \\text{CO}_2, '
                         '\\text{NO}_x$ va tutun harorati ($^\\circ\\text{C}$) | Qozonda noto‘g‘ri '
                         'yoqilg‘i/havo nisbati, chala yonish va past FIK sababi |\n'
                         '| **Ultratovushli sarf o‘lchagich** | Quvur ichidagi suv tezligi '
                         '($\\text{m}^3/\\text{soat}$) | Quvurni kesmasdan turib nasos unumdorligi va tarmoq '
                         'muvozanatini tekshirish |\n'
                         '| **Pirometr (kontaktsiz)** | Nuqtaviy sirt harorati ($^\\circ\\text{C}$) | '
                         'Quvurlar (uzatish/qaytish), radiatorlar va podshipniklar haroratini tezkor '
                         'o‘lchash |\n'
                         '| **Lyuksmetr** | Yoritilganlik darajasi (Lyuks, lk) | Me’yordan past (ko‘zga '
                         'zararli) yoki ortiqcha (isrofli) yoritish zonalarini aniqlash |\n'
                         '| **Termoanemometr va gigrometr** | Havo harorati, tezligi ($\\text{m/s}$) va '
                         'nisbiy namlik (%) | Ventilyatsiya kanali sarfi, xona mikroiqlimi va kondensat '
                         '(mog‘or) xavfi |\n'
                         '\n'
                         '![4.1-rasm. Energiya auditorining 7 ta o‘lchov asbobi va teploviziya 4 oltin '
                         'qoidasi](/lessons/audit/dars04_rasm01.png)\n'
                         '\n'
                         '## 4.2. Teplovizion tekshiruvning 4 oltin qoidasi (Pilipenko, 2016)\n'
                         '1. **Harorat farqi yetarli bo‘lishi:** Ichki va tashqi harorat farqi kamida '
                         '**$\\Delta T \\ge 10\\text{--}15\\,^\\circ\\text{C}$** (O‘zbekistonda eng qulay '
                         'davr — noyabr–fevral).\n'
                         '2. **To‘g‘ridan-to‘g‘ri quyosh nuri tushmasligi:** Ertalab quyosh chiqishidan '
                         'oldin yoki bulutli kunda o‘tkaziladi.\n'
                         '3. **Kuchli shamol va yog‘ingarchilik yo‘qligi:** Shamol tezligi **$< 5\\text{ '
                         'm/s}$**, devor quruq bo‘lishi lozim.\n'
                         '4. **Nurlanish koeffitsiyentini ($\\varepsilon$) to‘g‘ri kiritish:** G‘isht/suvoq '
                         'uchun $\\varepsilon \\approx 0{,}92\\text{--}0{,}95$; yaltiroq metall uchun '
                         '$\\varepsilon \\approx 0{,}10\\text{--}0{,}25$ (lenta yopishtirib o‘lchanadi).\n'
                         '\n'
                         '**Nisbiy o‘lchov xatoligi va ventilyatsiya havo sarfi formulasi:**\n'
                         '\n'
                         '$$\\delta = \\frac{|X_{\\text{o‘lch}} - X_{\\text{haq}}|}{X_{\\text{haq}}} \\cdot '
                         '100\\%, \\qquad L_{\\text{havo}} = 3600 \\cdot F \\cdot v$$\n'
                         '\n'
                         '## 4.3. Amaliy masalalar\n'
                         '\n'
                         '> **4.1-amaliy masala. Ventilyatsiya kanalidan chiqib ketayotgan havo sarfini '
                         'o‘lchash**\n'
                         '> **Sharti:** Chiqarish ventilyatsiyasi o‘lchamlari $0{,}4\\text{ m} \\times '
                         '0{,}5\\text{ m}$, o‘rtacha havo tezligi $v = 3{,}5\\text{ m/s}$. Soatlik havo '
                         'sarfini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Kanal kesimi: $F = 0{,}4 \\times 0{,}5 = 0{,}20\\text{ m}^2$.\n'
                         '> 2. Havo sarfi: $L_{\\text{havo}} = 3\\,600 \\times 0{,}20 \\times 3{,}5 = '
                         '\\mathbf{2\\,520\\text{ m}^3/\\text{soat}}$.\n'
                         '>\n'
                         '> *Amaliy baho:* Agar loyiha bo‘yicha $1\\,500\\text{ m}^3/\\text{soat}$ yetarli '
                         'bo‘lsa, ortiqcha $1\\,020\\text{ m}^3/\\text{soat}$ iliq havo tashqariga behuda '
                         'haydalmoqda — **VFD** o‘rnatish kerak.\n'
                         '\n'
                         '> **4.2-amaliy masala. Quvur izolyatsiyasiz qismidan issiqlik yo‘qotishini '
                         'pirometr bilan baholash**\n'
                         '> **Sharti:** Qozonxonadagi izolyatsiyasiz quvur sirt harorati $t_{s1} = '
                         '78\\,^\\circ\\text{C}$, xona harorati $t_x = 18\\,^\\circ\\text{C}$, quvur yuzasi '
                         '$A = 12\\text{ m}^2$, $\\alpha \\approx 11\\text{ '
                         'Vt}/(\\text{m}^2\\cdot\\text{K})$. Izolyatsiyadan keyin sirt $t_{s2} = '
                         '28\\,^\\circ\\text{C}$ ga tushsa, qancha issiqlik tejaladi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Hozirgi yo‘qotish: $Q_1 = 11 \\times 12 \\times (78 - 18) = 7\\,920\\text{ '
                         'Vt}$ ($7{,}92\\text{ kVt}$).\n'
                         '> 2. Izolyatsiyadan keyin: $Q_2 = 11 \\times 12 \\times (28 - 18) = 1\\,320\\text{ '
                         'Vt}$ ($1{,}32\\text{ kVt}$).\n'
                         '> 3. Soatlik tejam: $7{,}92 - 1{,}32 = \\mathbf{6{,}60\\text{ kVt}}$ (**83,3% '
                         'kamayish!**).\n'
                         '\n'
                         '## 4-dars bo‘yicha xulosa\n'
                         '- Barcha o‘lchov asboblari davlat metrologik qiyoslovidan o‘tgan bo‘lishi shart.\n'
                         '- Teplovizorda $\\Delta T \\ge 10\\text{--}15\\,^\\circ\\text{C}$, quyoshsiz, '
                         'shamol $< 5\\text{ m/s}$ va to‘g‘ri $\\varepsilon$ kiritish majburiy.\n'
                         '- Har bir nuqtada 3–5 marta o‘lchab o‘rtacha qiymat va nisbiy xatolik ($\\delta$) '
                         'nazorat qilinadi.',
                   'ru': '## Цель урока\n'
                         'Изучить 7 основных приборов энергоаудитора, 4 золотых правила тепловизионного '
                         'обследования и оценку погрешности измерений.\n'
                         '\n'
                         '![Рис. 4.1. Приборы энергоаудитора и 4 правила '
                         'тепловизии](/lessons/audit/dars04_rasm01.png)\n'
                         '\n'
                         '$$\\delta = \\frac{|X_{\\text{изм}} - X_{\\text{ист}}|}{X_{\\text{ист}}} \\cdot '
                         '100\\%, \\qquad L_{\\text{возд}} = 3600 \\cdot F \\cdot v$$\n'
                         '\n'
                         '> **Задача 4.1:** Канал $0{,}4\\times 0{,}5\\text{ м}$ при $v = 3{,}5\\text{ '
                         'м/с}$: $L = 2\\,520\\text{ м}^3/\\text{ч}$.',
                   'en': '## Lesson Objective\n'
                         'Master the 7 core energy audit instruments, the 4 golden rules of infrared '
                         'thermography, and measurement uncertainty analysis.\n'
                         '\n'
                         '![Figure 4.1. Energy audit instruments and 4 golden rules of '
                         'thermography](/lessons/audit/dars04_rasm01.png)\n'
                         '\n'
                         '$$\\delta = \\frac{|X_{\\text{meas}} - X_{\\text{true}}|}{X_{\\text{true}}} \\cdot '
                         '100\\%, \\qquad L_{\\text{air}} = 3600 \\cdot F \\cdot v$$\n'
                         '\n'
                         '> **Worked Example 4.1:** An exhaust duct ($0.4\\times 0.5\\text{ m}$) at $v = '
                         '3.5\\text{ m/s}$ moves $2\\,520\\text{ m}^3/\\text{h}$.'},
  'formulas': [{'symbol': 'δ',
                'expression': 'δ = |X_o‘lch − X_haq| / X_haq · 100%',
                'unit': '%',
                'description_i18n': {'uz': 'Nisbiy o‘lchov xatoligi (Pilipenko usuli)',
                                     'ru': 'Относительная погрешность измерения',
                                     'en': 'Relative measurement error'}},
               {'symbol': 'L_havo',
                'expression': 'L_havo = 3600 · F · v',
                'unit': 'm³/soat',
                'description_i18n': {'uz': 'Ventilyatsiya kanali havo sarfi',
                                     'ru': 'Расход воздуха в вентканале',
                                     'en': 'Ventilation duct airflow rate'}}],
  'quiz_data': [{'id': 'aud-4-1',
                 'question_i18n': {'uz': 'Binoni teplovizorda to‘g‘ri tekshirish uchun ichki va tashqi havo '
                                         'harorati farqi kamida qancha bo‘lishi shart?',
                                   'ru': 'Какова минимальная разница температур ΔT для корректной '
                                         'тепловизионной съёмки здания?',
                                   'en': 'What minimum indoor-outdoor temperature difference ΔT is required '
                                         'for valid building thermography?'},
                 'options_i18n': {'uz': ['ΔT ≥ 10–15 °C',
                                         'ΔT ≥ 1–2 °C',
                                         'ΔT ≥ 40 °C',
                                         'Harorat farqining ahamiyati yo‘q'],
                                  'ru': ['ΔT ≥ 10–15 °C', 'ΔT ≥ 1–2 °C', 'ΔT ≥ 40 °C', 'Разница не важна'],
                                  'en': ['ΔT ≥ 10–15 °C',
                                         'ΔT ≥ 1–2 °C',
                                         'ΔT ≥ 40 °C',
                                         'Temperature difference does not matter']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Issiqlik ko‘priklari aniq ko‘rinishi uchun ΔT ≥ 10–15 °C, '
                                            'shamol < 5 m/s va quyosh nuri tushmasligi kerak.',
                                      'ru': 'Для чёткой термограммы нужны ΔT ≥ 10–15 °C, ветер < 5 м/с и '
                                            'отсутствие солнца.',
                                      'en': 'Clear thermal anomalies require ΔT ≥ 10–15 °C, wind < 5 m/s, '
                                            'and no direct sun.'}},
                {'id': 'aud-4-2',
                 'question_i18n': {'uz': 'Yaltiroq bo‘yalmagan metall (alyuminiy/po‘lat) quvurni pirometr '
                                         'yoki teplovizorda o‘lchashda nima uchun mat lenta yopishtiriladi?',
                                   'ru': 'Зачем на блестящую металлическую трубу клеят матовую ленту перед '
                                         'измерением пирометром?',
                                   'en': 'Why is matte tape applied to a shiny metal pipe before measuring '
                                         'with a pyrometer or thermal camera?'},
                 'options_i18n': {'uz': ['Yaltiroq metallning nurlanish koeffitsiyenti juda past (ε ≈ '
                                         '0,10–0,25) bo‘lib, asbob aks etgan nurni o‘lchab xato ko‘rsatadi',
                                         'Quvurni sovutish uchun',
                                         'Metallni zangdan himoyalash uchun',
                                         'Asbob batareyasini tejash uchun'],
                                  'ru': ['У блестящего металла низкий ε ≈ 0,10–0,25, прибор отражает фон и '
                                         'ошибается',
                                         'Для охлаждения трубы',
                                         'Для защиты от ржавчины',
                                         'Для экономии батареи прибора'],
                                  'en': ['Shiny metal has very low emissivity (ε ≈ 0.10–0.25), causing '
                                         'reflections and false readings',
                                         'To cool the pipe down',
                                         'To prevent corrosion',
                                         'To save instrument battery']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Mat lenta ε ≈ 0,95 berib, aniq haqiqiy sirt haroratini o‘lchash '
                                            'imkonini beradi.',
                                      'ru': 'Матовая лента даёт ε ≈ 0,95 и позволяет измерить истинную '
                                            'температуру.',
                                      'en': 'Matte tape provides ε ≈ 0.95 for accurate surface temperature '
                                            'measurement.'}},
                {'id': 'aud-4-3',
                 'question_i18n': {'uz': 'Quvurni kesmasdan turib ichidagi issiq suv sarfini (m³/soat) qaysi '
                                         'asbob bilan o‘lchash mumkin?',
                                   'ru': 'Каким прибором измеряют расход воды в трубе без её разрезания?',
                                   'en': 'Which instrument measures water flow rate in a pipe without '
                                         'cutting into it?'},
                 'options_i18n': {'uz': ['Ultratovushli sarf o‘lchagich',
                                         'Lyuksmetr',
                                         'Tutun gazi analizatori',
                                         'Gigrometr'],
                                  'ru': ['Ультразвуковой расходомер',
                                         'Люксметр',
                                         'Газоанализатор',
                                         'Гигрометр'],
                                  'en': ['Clamp-on ultrasonic flowmeter',
                                         'Lux meter',
                                         'Flue gas analyzer',
                                         'Hygrometer']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Qisqichli ultratovushli sarf o‘lchagich quvur ustidan '
                                            'o‘rnatilib nasos unumdorligini tekshiradi.',
                                      'ru': 'Накладной ультразвуковой расходомер измеряет поток без врезки в '
                                            'трубопровод.',
                                      'en': 'A clamp-on ultrasonic flowmeter measures flow externally '
                                            'without pipe modification.'}},
                {'id': 'aud-4-4',
                 'question_i18n': {'uz': '0,4 m × 0,5 m o‘lchamli ventilyatsiya kanalida havo tezligi v = '
                                         '3,5 m/s bo‘lsa, soatlik havo sarfi qancha?',
                                   'ru': 'В вентканале 0,4 × 0,5 м скорость воздуха 3,5 м/с. Каков часовой '
                                         'расход?',
                                   'en': 'In a 0.4 m × 0.5 m duct with air velocity v = 3.5 m/s, what is the '
                                         'hourly airflow?'},
                 'options_i18n': {'uz': ['2 520 m³/soat', '700 m³/soat', '1 260 m³/soat', '3 500 m³/soat'],
                                  'ru': ['2 520 м³/ч', '700 м³/ч', '1 260 м³/ч', '3 500 м³/ч'],
                                  'en': ['2,520 m³/h', '700 m³/h', '1,260 m³/h', '3,500 m³/h']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'F = 0,4 × 0,5 = 0,20 m²; L = 3 600 × 0,20 × 3,5 = 2 520 '
                                            'm³/soat.',
                                      'ru': 'F = 0,20 м²; L = 3 600 × 0,20 × 3,5 = 2 520 м³/ч.',
                                      'en': 'F = 0.20 m²; L = 3,600 × 0.20 × 3.5 = 2,520 m³/h.'}},
                {'id': 'aud-4-5',
                 'question_i18n': {'uz': 'Qozonxonada O₂, CO, CO₂, NOₓ va tutun gazi haroratini o‘lchab '
                                         'chala yonishni aniqlaydigan asbob qaysi?',
                                   'ru': 'Какой прибор измеряет O₂, CO, CO₂, NOₓ и температуру дымовых газов '
                                         'котла?',
                                   'en': 'Which instrument measures O₂, CO, CO₂, NOₓ, and flue gas '
                                         'temperature to diagnose boiler efficiency?'},
                 'options_i18n': {'uz': ['Tutun gazi analizatori',
                                         'Elektr sifat analizatori',
                                         'Lyuksmetr',
                                         'Termoanemometr'],
                                  'ru': ['Газоанализатор дымовых газов',
                                         'Анализатор качества электроэнергии',
                                         'Люксметр',
                                         'Термоанемометр'],
                                  'en': ['Flue gas analyzer',
                                         'Power quality analyzer',
                                         'Lux meter',
                                         'Thermo-anemometer']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Tutun gazi analizatori yoqilg‘i/havo nisbatini va qozonning '
                                            'haqiqiy FIKini aniqlaydi.',
                                      'ru': 'Газоанализатор определяет избыток воздуха, неполное сгорание и '
                                            'КПД котла.',
                                      'en': 'A flue gas analyzer determines excess air, incomplete '
                                            'combustion, and boiler efficiency.'}}]},
 {'order_index': 5,
  'title_i18n': {'uz': '5-dars. Bino to‘suvchi konstruksiyalarining issiqlik fizikasi (SHNQ 2.01.04)',
                 'ru': 'Урок 5. Теплофизика ограждающих конструкций (ШНК 2.01.04)',
                 'en': 'Lesson 5. Building Envelope Thermal Physics (ShNQ 2.01.04)'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Bino qobig‘i (devor, tom, pol, deraza) orqali **issiqlik o‘tish qarshiligi '
                         '($R_0$)** va **issiqlik o‘tkazuvchanlik koeffitsiyentini ($U$)** hisoblash, **SHNQ '
                         '2.01.04-18/25** talablari bilan solishtirish hamda issiqlik ko‘priklarini '
                         'aniqlash.\n'
                         '\n'
                         '## 5.1. Issiqlik himoyasining uchta asosiy kattaligi: $\\lambda$, $R_0$ va $U$\n'
                         '- **Issiqlik o‘tkazuvchanlik ($\\lambda$, '
                         '$\\text{Vt}/(\\text{m}\\cdot\\text{K})$):** $\\lambda$ qancha kichik bo‘lsa, '
                         'material shuncha yaxshi izolyator! Temir-beton $\\lambda \\approx 1{,}70$; pishgan '
                         'g‘isht $\\lambda \\approx 0{,}58\\text{--}0{,}70$; bazalt paxta / XPS $\\lambda '
                         '\\approx 0{,}035\\text{--}0{,}042\\text{ Vt}/(\\text{m}\\cdot\\text{K})$.\n'
                         '- **Issiqlik uzatishga qarshilik ($R_0$, $\\text{m}^2\\cdot\\text{K/Vt}$):** $R_0$ '
                         'qancha katta bo‘lsa, bino shuncha issiq!\n'
                         '- **Issiqlik uzatish koeffitsiyenti ($U = 1/R_0$, '
                         '$\\text{Vt}/(\\text{m}^2\\cdot\\text{K})$):** $U$ qancha kichik bo‘lsa, yo‘qotish '
                         'shuncha kam!\n'
                         '\n'
                         '$$R_0 = \\frac{1}{\\alpha_{\\text{ich}}} + \\sum_{i=1}^{n} '
                         '\\frac{\\delta_i}{\\lambda_i} + \\frac{1}{\\alpha_{\\text{tash}}}, \\qquad U = '
                         '\\frac{1}{R_0}$$\n'
                         '\n'
                         'Bu yerda: $\\alpha_{\\text{ich}} = 8{,}7\\text{ Vt}/(\\text{m}^2\\cdot\\text{K})$, '
                         '$\\alpha_{\\text{tash}} = 23\\text{ Vt}/(\\text{m}^2\\cdot\\text{K})$, $\\delta_i$ '
                         '— qatlam qalinligi (**metrda!**).\n'
                         '\n'
                         '## 5.2. SHNQ 2.01.04-18 / SHNQ 2.01.04-25 me’yorlari\n'
                         'Yangi **SHNQ 2.01.04-25** (2027-yil 8-yanvardan kuchga kiradi) zamonaviy '
                         'izolyatsiya materiallari uchun $\\lambda \\le 0{,}06\\text{ '
                         'Vt}/(\\text{m}\\cdot\\text{K})$ hamda 2–3 qavatli Low-E (GOST 24866-2014) '
                         'oynalarni tavsiya etadi.\n'
                         '\n'
                         '| Konstruksiya elementi | Eski binolar (haqiqiy $R_0$) | Tavsiya etilgan me’yor '
                         '(Toshkent, $R_0^{\\text{tal}}$) | Yaxshilash chorasi |\n'
                         '|---|---|---|---|\n'
                         '| **Tashqi devor** (38–40 sm g‘isht) | 0,70–0,85 | 2,20–2,60 '
                         '$\\text{m}^2\\cdot\\text{K/Vt}$ | 8–10 sm bazalt paxta / XPS |\n'
                         '| **Tom / chordoq yopmasi** | 1,10–1,60 | 3,20–3,60 '
                         '$\\text{m}^2\\cdot\\text{K/Vt}$ | 12–15 sm mineral/bazalt paxta |\n'
                         '| **Derazalar** | 0,32–0,42 | 0,55–0,70 $\\text{m}^2\\cdot\\text{K/Vt}$ | 2 '
                         'kamerali Low-E + argon |\n'
                         '| **Pol** (yer/yerto‘la ustida) | 0,60–1,00 | 2,00–2,40 '
                         '$\\text{m}^2\\cdot\\text{K/Vt}$ | 5–8 sm XPS plita |\n'
                         '\n'
                         '## 5.3. Issiqlik ko‘priklari, shudring nuqtasi va tashqi izolyatsiya\n'
                         '**Issiqlik ko‘prigi** (temir-beton ustunlar, balkon plitalari, deraza romi atrofi) '
                         'ichki sirt haroratini **shudring nuqtasi**dan ($20\\,^\\circ\\text{C}$ va $55\\%$ '
                         'namlikda $\\approx 10{,}7\\,^\\circ\\text{C}$) pastga tushirib, mog‘or paydo '
                         'qiladi. Izolyatsiyani **tashqi tomondan** qo‘yish g‘isht devorni iliq zonada '
                         'saqlaydi va shudring nuqtasini xonadan uzoqlashtiradi.\n'
                         '\n'
                         '![5.1-rasm. Tashqi tomondan 10 sm bazalt paxta bilan izolyatsiyalangan g‘isht '
                         'devor kesimi va harorat taqsimoti](/lessons/audit/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.4. Amaliy masalalar\n'
                         '\n'
                         '> **5.1-amaliy masala. 40 sm g‘isht devorning izolyatsiyasiz va izolyatsiyali '
                         '$R_0$ qiymati**\n'
                         '> **Sharti:** $40\\text{ sm}$ ($0{,}40\\text{ m}$) pishgan g‘isht devor ($\\lambda '
                         '= 0{,}64$) va $2\\text{ sm}$ ichki suvoq ($\\lambda = 0{,}80$). (1) Hozirgi $R_0$ '
                         'va $U$ ni toping. (2) Tashqarisiga $10\\text{ sm}$ ($0{,}10\\text{ m}$) bazalt '
                         'paxta ($\\lambda = 0{,}040$) qo‘yilsa, issiqlik yo‘qotilishi necha baravar '
                         'kamayadi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Izolyatsiyasiz: $R_{0,1} = 1/8{,}7 + 0{,}02/0{,}80 + 0{,}40/0{,}64 + 1/23 = '
                         '0{,}115 + 0{,}025 + 0{,}625 + 0{,}043 = \\mathbf{0{,}808\\text{ '
                         'm}^2\\cdot\\text{K/Vt}}$; $U_1 = 1/0{,}808 = 1{,}24\\text{ '
                         'Vt}/(\\text{m}^2\\cdot\\text{K})$.\n'
                         '> 2. $10\\text{ sm}$ bazalt bilan: $R_{\\text{iz}} = 0{,}10/0{,}040 = 2{,}50$; '
                         '$R_{0,2} = 0{,}808 + 2{,}50 = \\mathbf{3{,}308\\text{ m}^2\\cdot\\text{K/Vt}}$; '
                         '$U_2 = 0{,}30\\text{ Vt}/(\\text{m}^2\\cdot\\text{K})$.\n'
                         '> 3. Samara: $3{,}308 / 0{,}808 = \\mathbf{4{,}1\\text{ baravar}}$ (**75% '
                         'kamayish!**).\n'
                         '\n'
                         '> **5.2-amaliy masala. Deraza almashtirishning soatlik quvvat tejami**\n'
                         '> **Sharti:** $242\\text{ m}^2$ uyda derazalar $30{,}72\\text{ m}^2$. Eski '
                         '$R_{0,1} = 0{,}38$, yangi Low-E $R_{0,2} = 0{,}65$. $\\Delta T = 25\\text{ K}$ '
                         '($-5\\,^\\circ\\text{C}$ / $+20\\,^\\circ\\text{C}$) da quvvat tejami?\n'
                         '>\n'
                         '> **Yechish:** $Q_1 = 30{,}72 \\times 25 / 0{,}38 = 2\\,021\\text{ Vt}$; $Q_2 = '
                         '30{,}72 \\times 25 / 0{,}65 = 1\\,182\\text{ Vt}$; tejam $= \\mathbf{839\\text{ '
                         'Vt}}$ (**41,5% kamayish**).\n'
                         '\n'
                         '## 5-dars bo‘yicha xulosa\n'
                         '- $\\lambda$ kichik = yaxshi izolyatsiya; $R_0$ katta = issiq bino; $U = 1/R_0$ '
                         'kichik = kam yo‘qotish.\n'
                         '- **10 sm bazalt paxta ($R = 2{,}50$)** issiqlik saqlash bo‘yicha qariyb **1,6 '
                         'metr** g‘isht devorga teng.',
                   'ru': '## Цель урока\n'
                         'Освоить расчёт сопротивления теплопередаче ($R_0$) и коэффициента $U$ по **ШНК '
                         '2.01.04-18/25**, анализ мостиков холода и точки росы.\n'
                         '\n'
                         '$$R_0 = \\frac{1}{8{,}7} + \\sum_{i=1}^{n} \\frac{\\delta_i}{\\lambda_i} + '
                         '\\frac{1}{23}, \\qquad U = \\frac{1}{R_0}$$\n'
                         '\n'
                         '![Рис. 5.1. Утепление кирпичной стены 10 см базальтовой '
                         'ватой](/lessons/audit/dars05_rasm01.png)\n'
                         '\n'
                         '> **Задача 5.1:** Кирпичная стена 40 см: $R_{0,1} = 0{,}808 \\rightarrow$ с 10 см '
                         'базальтовой ваты $R_{0,2} = 3{,}308\\text{ м}^2\\cdot\\text{К/Вт}$ (снижение '
                         'потерь в 4,1 раза, −75%).',
                   'en': '## Lesson Objective\n'
                         'Calculate thermal resistance ($R_0$) and U-value ($U = 1/R_0$) for building '
                         'envelopes under **SHNQ 2.01.04-18/25**, and diagnose thermal bridges and dew point '
                         'risk.\n'
                         '\n'
                         '$$R_0 = \\frac{1}{8.7} + \\sum_{i=1}^{n} \\frac{\\delta_i}{\\lambda_i} + '
                         '\\frac{1}{23}, \\qquad U = \\frac{1}{R_0}$$\n'
                         '\n'
                         '![Figure 5.1. Brick wall with 10 cm exterior basalt wool insulation and '
                         'temperature profile](/lessons/audit/dars05_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 5.1:** Adding $10\\text{ cm}$ basalt wool ($\\lambda = 0.040$) '
                         'to a $40\\text{ cm}$ brick wall boosts $R_0$ from $0.808$ to $3.308\\text{ '
                         'm}^2\\cdot\\text{K/W}$ ($4.1\\times$ lower heat loss).'},
  'formulas': [{'symbol': 'R_0',
                'expression': 'R_0 = 1/8,7 + Σ(δ_i / λ_i) + 1/23',
                'unit': 'm²·K/Vt',
                'description_i18n': {'uz': 'Ko‘p qatlamli to‘suvchi konstruksiyaning issiqlik qarshiligi',
                                     'ru': 'Сопротивление теплопередаче многослойной стены',
                                     'en': 'Multi-layer thermal resistance'}},
               {'symbol': 'U',
                'expression': 'U = 1 / R_0',
                'unit': 'Vt/(m²·K)',
                'description_i18n': {'uz': 'Issiqlik uzatish koeffitsiyenti',
                                     'ru': 'Коэффициент теплопередачи',
                                     'en': 'Thermal transmittance (U-value)'}}],
  'quiz_data': [{'id': 'aud-5-1',
                 'question_i18n': {'uz': 'SHNQ 2.01.04 bo‘yicha ko‘p qatlamli devor R₀ hisobida ichki va '
                                         'tashqi sirt issiqlik berish koeffitsiyentlari (α_ich va α_tash) '
                                         'nechaga teng?',
                                   'ru': 'Чему равны α_в и α_н в расчёте R₀ по ШНК 2.01.04?',
                                   'en': 'What are the standard indoor (α_in) and outdoor (α_out) surface '
                                         'heat transfer coefficients in ShNQ 2.01.04?'},
                 'options_i18n': {'uz': ['α_ich = 8,7 va α_tash = 23 Vt/(m²·K)',
                                         'α_ich = 23 va α_tash = 8,7 Vt/(m²·K)',
                                         'α_ich = 1,0 va α_tash = 5,0 Vt/(m²·K)',
                                         'α_ich = 50 va α_tash = 100 Vt/(m²·K)'],
                                  'ru': ['α_в = 8,7 и α_н = 23 Вт/(м²·К)',
                                         'α_в = 23 и α_н = 8,7 Вт/(м²·К)',
                                         'α_в = 1,0 и α_н = 5,0 Вт/(м²·К)',
                                         'α_в = 50 и α_н = 100 Вт/(м²·К)'],
                                  'en': ['α_in = 8.7 and α_out = 23 W/(m²·K)',
                                         'α_in = 23 and α_out = 8.7 W/(m²·K)',
                                         'α_in = 1.0 and α_out = 5.0 W/(m²·K)',
                                         'α_in = 50 and α_out = 100 W/(m²·K)']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Tashqi tomonda shamol sababli issiqlik berish yuqori (23), '
                                            'ichkarida tinch havo (8,7 Vt/(m²·K)).',
                                      'ru': 'Снаружи ветер усиливает теплоотдачу (23), внутри спокойный '
                                            'воздух (8,7 Вт/(м²·К)).',
                                      'en': 'Outdoor wind gives higher convection (23) than calm indoor air '
                                            '(8.7 W/(m²·K)).'}},
                {'id': 'aud-5-2',
                 'question_i18n': {'uz': '40 sm g‘isht devorga (R₀ = 0,808 m²·K/Vt) tashqaridan 10 sm bazalt '
                                         'paxta (λ = 0,040) qo‘yilsa, issiqlik yo‘qotilishi taxminan necha '
                                         'baravar kamayadi?',
                                   'ru': 'Во сколько раз снизятся теплопотери кирпичной стены 40 см '
                                         '(R₀=0,808) после утепления 10 см базальтовой ваты (λ=0,040)?',
                                   'en': 'By roughly what factor does 10 cm of basalt wool (λ=0.040) reduce '
                                         'heat loss through a 40 cm brick wall (R₀=0.808)?'},
                 'options_i18n': {'uz': ['4,1 baravar (75% kamayish)',
                                         '1,2 baravar (15% kamayish)',
                                         '10 baravar (90% kamayish)',
                                         'O‘zgarmaydi'],
                                  'ru': ['В 4,1 раза (снижение на 75%)',
                                         'В 1,2 раза (15%)',
                                         'В 10 раз (90%)',
                                         'Не изменится'],
                                  'en': ['4.1× (75% reduction)',
                                         '1.2× (15% reduction)',
                                         '10× (90% reduction)',
                                         'No change']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'R_iz = 0,10/0,040 = 2,50 → R₀,2 = 0,808 + 2,50 = 3,308; 3,308 / '
                                            '0,808 = 4,1 baravar.',
                                      'ru': 'R_ут = 2,50 → R₀,2 = 3,308; 3,308 / 0,808 = 4,1 раза.',
                                      'en': 'R_ins = 2.50 → R₀,2 = 3.308; 3.308 / 0.808 = 4.1×.'}},
                {'id': 'aud-5-3',
                 'question_i18n': {'uz': 'Nima uchun bino devorini ichkaridan emas, tashqi tomondan '
                                         'izolyatsiya qilish afzal?',
                                   'ru': 'Почему наружное утепление стены предпочтительнее внутреннего?',
                                   'en': 'Why is exterior wall insulation superior to interior insulation?'},
                 'options_i18n': {'uz': ['Asosiy g‘isht/beton devor iliq zonada qoladi, muzlamaydi va '
                                         'shudring nuqtasi tashqi qatlamda joylashadi',
                                         'Ichkaridan yopishtirish qimmatroq bo‘lgani uchun',
                                         'Tashqi izolyatsiya deraza maydonini kattalashtiradi',
                                         'Ichki izolyatsiya issiqlikni umuman ushlamaydi'],
                                  'ru': ['Несущая стена остаётся в тёплой зоне, не промерзает, точка росы '
                                         'выносится наружу',
                                         'Внутреннее утепление дороже',
                                         'Наружное увеличивает площадь окон',
                                         'Внутреннее вообще не удерживает тепло'],
                                  'en': ['The structural masonry stays warm, avoids freeze-thaw damage, and '
                                         'keeps the dew point outside',
                                         'Interior insulation is more expensive',
                                         'Exterior insulation enlarges windows',
                                         'Interior insulation blocks zero heat']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Ichki izolyatsiya devorni sovuqda qoldirib, ichki yuzada '
                                            'kondensat va mog‘or xavfini oshiradi.',
                                      'ru': 'Внутреннее утепление оставляет стену на морозе и повышает риск '
                                            'плесени.',
                                      'en': 'Interior insulation leaves the wall cold, increasing '
                                            'condensation and mold risk.'}},
                {'id': 'aud-5-4',
                 'question_i18n': {'uz': '30,72 m² eski deraza (R₀ = 0,38) yangi Low-E derazaga (R₀ = 0,65) '
                                         'almashtirilsa, ΔT = 25 K da soatlik quvvat tejami qancha?',
                                   'ru': 'Замена 30,72 м² окон с R₀=0,38 на Low-E R₀=0,65 при ΔT=25 К. '
                                         'Какова экономия мощности?',
                                   'en': 'Replacing 30.72 m² of windows (R₀=0.38) with Low-E (R₀=0.65) at '
                                         'ΔT=25 K saves how much heat power?'},
                 'options_i18n': {'uz': ['839 Vt (41,5% kamayish)', '2 021 Vt', '1 182 Vt', '250 Vt'],
                                  'ru': ['839 Вт (снижение на 41,5%)', '2 021 Вт', '1 182 Вт', '250 Вт'],
                                  'en': ['839 W (41.5% reduction)', '2,021 W', '1,182 W', '250 W']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Q₁ = 30,72×25/0,38 = 2 021 Vt; Q₂ = 30,72×25/0,65 = 1 182 Vt; '
                                            'tejam = 839 Vt.',
                                      'ru': 'Q₁ = 2 021 Вт; Q₂ = 1 182 Вт; экономия = 839 Вт.',
                                      'en': 'Q₁ = 2,021 W; Q₂ = 1,182 W; savings = 839 W.'}},
                {'id': 'aud-5-5',
                 'question_i18n': {'uz': 'Xona +20 °C va 55% nisbiy namlikda bo‘lganda devor ichki sirti '
                                         'shudring nuqtasidan (~10,7 °C) pastga tushsa nima sodir bo‘ladi?',
                                   'ru': 'Что произойдёт, если при +20 °C и влажности 55% поверхность стены '
                                         'охладится ниже точки росы (~10,7 °C)?',
                                   'en': 'What happens if an interior wall surface drops below the dew point '
                                         '(~10.7 °C at 20 °C, 55% RH)?'},
                 'options_i18n': {'uz': ['Devor sirtida namlik kondensatsiyalanib mog‘or bosadi',
                                         'Devor avtomatik quriydi',
                                         'Xona harorati ko‘tariladi',
                                         'Havo namligi 0% ga tushadi'],
                                  'ru': ['На стене выпадает конденсат и образуется плесень',
                                         'Стена автоматически сохнет',
                                         'Температура комнаты растёт',
                                         'Влажность падает до 0%'],
                                  'en': ['Moisture condenses on the wall surface, causing mold growth',
                                         'The wall dries automatically',
                                         'Room temperature rises',
                                         'Humidity drops to 0%']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Issiqlik ko‘priklarida sirt harorati shudring nuqtasidan '
                                            'tushib, kondensat va mog‘or hosil bo‘ladi.',
                                      'ru': 'На мостиках холода температура падает ниже точки росы, вызывая '
                                            'конденсат и плесень.',
                                      'en': 'Thermal bridges drop surface temperature below dew point, '
                                            'causing condensation and mold.'}}]},
 {'order_index': 6,
  'title_i18n': {'uz': '6-dars. Binoning issiqlik balansi va issiqlik yo‘qotishlarini hisoblash',
                 'ru': 'Урок 6. Тепловой баланс здания и расчёт теплопотерь',
                 'en': 'Lesson 6. Building Heat Balance & Heat Loss Calculations'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Binoning yillik issiqlik balansini — **transmissiya ($H_{\\text{tr}}$)** va '
                         '**ventilyatsiya ($H_{\\text{vent}}$)** issiqlik yo‘qotishlarini, **GSOP** '
                         '(daraja-sutkalar) bo‘yicha isitish ehtiyojini va zarur tabiiy gaz hajmini (**SHNQ '
                         '2.01.18-24**) hisoblashni o‘rganish.\n'
                         '\n'
                         '## 6.1. Bino issiqlik yo‘qotish tuzilmasi\n'
                         'Binodan issiqlik ikki asosiy yo‘l bilan chiqib ketadi: (1) **Transmissiya** — '
                         'devor, tom, deraza, eshik va pol orqali; (2) **Ventilyatsiya / infiltratsiya** — '
                         'havo almashinuvi va tirqishlar orqali.\n'
                         '\n'
                         '![6.1-rasm. Binoning tipik issiqlik yo‘qotish '
                         'balansi](/lessons/audit/dars06_rasm01.png)\n'
                         '\n'
                         '## 6.2. Daraja-sutkalar (GSOP) va yillik isitish balansi\n'
                         '$$\\text{GSOP} = (t_{\\text{ich}} - t_{\\text{is}}) \\cdot z_{\\text{is}}, \\qquad '
                         'Q_{\\text{yil}} = 0{,}024 \\cdot \\text{GSOP} \\cdot (H_{\\text{tr}} + '
                         'H_{\\text{vent}}) - Q_{\\text{tush}}$$\n'
                         '\n'
                         'Bu yerda: $H_{\\text{tr}} = \\sum (A_i / R_{0,i}) \\cdot n_i$ — transmissiya '
                         'o‘tkazuvchanligi ($\\text{Vt/K}$); $H_{\\text{vent}} \\approx 0{,}34 \\cdot n '
                         '\\cdot V$ — ventilyatsiya o‘tkazuvchanligi ($\\text{Vt/K}$); $Q_{\\text{tush}}$ — '
                         'ichki (odamlar ~80–100 Vt/kishi, jihozlar) va quyosh issiqlik tushumlari ($\\eta '
                         '\\approx 0{,}80\\text{--}0{,}85$).\n'
                         '\n'
                         '## 6.3. O‘zbekiston shaharlari iqlimiy parametrlari (SHNQ 2.01.01-22)\n'
                         '\n'
                         '| Shahar | Isitish davri $z_{\\text{is}}$ (sutka) | O‘rtacha harorat '
                         '$t_{\\text{is}}$ ($^\\circ\\text{C}$) | GSOP ($t_{\\text{ich}} = '
                         '20\\,^\\circ\\text{C}$, $^\\circ\\text{C}\\cdot\\text{sutka}$) |\n'
                         '|---|---|---|---|\n'
                         '| **Nukus** (Qoraqalpog‘iston) | 158 | $-1{,}1\\,^\\circ\\text{C}$ | **3 334** |\n'
                         '| **Samarqand** | 136 | $+2{,}2\\,^\\circ\\text{C}$ | **2 421** |\n'
                         '| **Toshkent** | 133 | $+2{,}4\\,^\\circ\\text{C}$ | **2 341** |\n'
                         '| **Buxoro** | 126 | $+2{,}7\\,^\\circ\\text{C}$ | **2 180** |\n'
                         '| **Termiz** (Surxondaryo) | 96 | $+4{,}8\\,^\\circ\\text{C}$ | **1 459** |\n'
                         '\n'
                         '![6.2-rasm. O‘zbekiston shaharlari bo‘yicha isitish daraja-sutkalari '
                         '(GSOP)](/lessons/audit/dars06_rasm02.png)\n'
                         '\n'
                         '## 6.4. Amaliy masalalar\n'
                         '\n'
                         '> **6.1-amaliy masala. $242\\text{ m}^2$ uyning transmissiya issiqlik yo‘qotishini '
                         'hisoblash**\n'
                         '> **Sharti:** Toshkentdagi $242\\text{ m}^2$ uy ($\text{GSOP} = 2\\,341$): devor '
                         '$198\\text{ m}^2$ ($R_0 = 0{,}81$), tom $242\\text{ m}^2$ ($R_0 = 2{,}60$), deraza '
                         '$30{,}72\\text{ m}^2$ ($R_0 = 0{,}48$), tashqi eshik $14{,}76\\text{ m}^2$ ($R_0 = '
                         '0{,}60$), pol $242\\text{ m}^2$ ($R_0 = 1{,}40$, $n = 0{,}6$). $H_{\\text{tr}}$ va '
                         '$Q_{\\text{tr}}$ ni toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Devor: $198 / 0{,}81 = 244{,}4\\text{ Vt/K}$; Tom: $242 / 2{,}60 = '
                         '93{,}1\\text{ Vt/K}$.\n'
                         '> 2. Deraza: $30{,}72 / 0{,}48 = 64{,}0\\text{ Vt/K}$; Eshik: $14{,}76 / 0{,}60 = '
                         '24{,}6\\text{ Vt/K}$; Pol: $(242/1{,}40) \\times 0{,}6 = 103{,}7\\text{ Vt/K}$.\n'
                         '> 3. Jami: $H_{\\text{tr}} = 244{,}4 + 93{,}1 + 64{,}0 + 24{,}6 + 103{,}7 = '
                         '\\mathbf{529{,}8\\text{ Vt/K}}$.\n'
                         '> 4. Yillik transmissiya yo‘qotishi: $Q_{\\text{tr}} = 0{,}024 \\times 2\\,341 '
                         '\\times 529{,}8 = \\mathbf{29\\,766\\text{ kVt}\\cdot\\text{soat/yil}}$.\n'
                         '\n'
                         '> **6.2-amaliy masala. Ventilyatsiya yo‘qotishi va qozon gaz sarfini topish**\n'
                         '> **Sharti:** Uy hajmi $V = 726\\text{ m}^3$, $n = 0{,}5\\text{ soat}^{-1}$, '
                         '$Q_{\\text{tush}} = 6\\,800\\text{ kVt}\\cdot\\text{soat/yil}$, qozon FIKi '
                         '$\\eta_{\\text{qoz}} = 0{,}90$. Sof isitish ehtiyoji va gaz hajmini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. $H_{\\text{vent}} = 0{,}34 \\times 0{,}5 \\times 726 = 123{,}4\\text{ '
                         'Vt/K}$.\n'
                         '> 2. $Q_{\\text{vent}} = 0{,}024 \\times 2\\,341 \\times 123{,}4 = 6\\,933\\text{ '
                         'kVt}\\cdot\\text{soat/yil}$.\n'
                         '> 3. Sof isitish ehtiyoji: $Q_{\\text{is}} = 29\\,766 + 6\\,933 - 6\\,800 = '
                         '\\mathbf{29\\,899\\text{ kVt}\\cdot\\text{soat/yil}}$.\n'
                         '> 4. Zarur tabiiy gaz: $V_{\\text{gaz}} = 29\\,899 / (9{,}239 \\times 0{,}90) = '
                         '\\mathbf{3\\,596\\text{ m}^3/\\text{yil}}$.\n'
                         '\n'
                         '## 6-dars bo‘yicha xulosa\n'
                         '- Binodan issiqlik transmissiya va ventilyatsiya/infiltratsiya orqali yo‘qoladi.\n'
                         '- **GSOP** hudud iqlimini bitta sonda ifodalaydi: Toshkentda **2 341**, Nukusda '
                         '**3 334**, Termizda **1 459** $^\\circ\\text{C}\\cdot\\text{sutka}$.',
                   'ru': '## Цель урока\n'
                         'Научиться составлять тепловой баланс здания (трансмиссия $H_{\\text{тр}}$, '
                         'вентиляция $H_{\\text{вент}}$) по ГСОП (**ШНК 2.01.01-22** и **ШНК 2.01.18-24**).\n'
                         '\n'
                         '![Рис. 6.1. Баланс теплопотерь здания](/lessons/audit/dars06_rasm01.png)\n'
                         '\n'
                         '$$\\text{ГСОП} = (t_{\\text{вн}} - t_{\\text{от}}) \\cdot z_{\\text{от}}, \\qquad '
                         'Q_{\\text{год}} = 0{,}024 \\cdot \\text{ГСОП} \\cdot (H_{\\text{тр}} + '
                         'H_{\\text{вент}}) - Q_{\\text{пост}}$$\n'
                         '\n'
                         '![Рис. 6.2. ГСОП по городам Узбекистана](/lessons/audit/dars06_rasm02.png)\n'
                         '\n'
                         '> **Задача 6.1–6.2:** Для дома $242\\text{ м}^2$ в Ташкенте: $H_{\\text{тр}} = '
                         '529{,}8\\text{ Вт/К}$, $Q_{\\text{ис}} = 29\\,899\\text{ кВт}\\cdot\\text{ч/год}$, '
                         'расход газа $3\\,596\\text{ м}^3/\\text{год}$.',
                   'en': '## Lesson Objective\n'
                         'Compute annual building heat balance (transmission $H_{\\text{tr}}$ and '
                         'ventilation $H_{\\text{vent}}$) using heating degree-days (**GSOP**) for '
                         "Uzbekistan's climate zones (**SHNQ 2.01.01-22 / 2.01.18-24**).\n"
                         '\n'
                         '![Figure 6.1. Typical building heat loss '
                         'balance](/lessons/audit/dars06_rasm01.png)\n'
                         '\n'
                         '$$\\text{GSOP} = (t_{\\text{in}} - t_{\\text{heat}}) \\cdot z_{\\text{heat}}, '
                         '\\qquad Q_{\\text{yr}} = 0.024 \\cdot \\text{GSOP} \\cdot (H_{\\text{tr}} + '
                         'H_{\\text{vent}}) - Q_{\\text{gains}}$$\n'
                         '\n'
                         '![Figure 6.2. Heating degree-days (GSOP) across Uzbekistan '
                         'cities](/lessons/audit/dars06_rasm02.png)\n'
                         '\n'
                         '> **Worked Example 6.1–6.2:** For a $242\\text{ m}^2$ Tashkent home ($\\text{GSOP} '
                         '= 2341$), net heating demand is $29\\,899\\text{ kWh/yr}$, requiring '
                         '$3\\,596\\text{ m}^3/\\text{yr}$ of natural gas at $90\\%$ boiler efficiency.'},
  'formulas': [{'symbol': 'GSOP',
                'expression': 'GSOP = (t_ich − t_is) · z_is',
                'unit': '°C·sutka',
                'description_i18n': {'uz': 'Isitish davri daraja-sutkalari (SHNQ 2.01.01-22)',
                                     'ru': 'Градусо-сутки отопительного периода (ГСОП)',
                                     'en': 'Heating degree-days (GSOP / HDD)'}},
               {'symbol': 'Q_yil',
                'expression': 'Q_yil = 0,024 · GSOP · (H_tr + H_vent) − Q_tush',
                'unit': 'kVt·soat/yil',
                'description_i18n': {'uz': 'Binoning yillik sof isitish energiyasi ehtiyoji',
                                     'ru': 'Годовая потребность в тепле на отопление',
                                     'en': 'Annual net space heating demand'}}],
  'quiz_data': [{'id': 'aud-6-1',
                 'question_i18n': {'uz': 'SHNQ 2.01.01-22 bo‘yicha Toshkent va Nukus shaharlari uchun GSOP '
                                         '(t_ich = 20 °C) qiymatlari nechaga teng?',
                                   'ru': 'Чему равен ГСОП для Ташкента и Нукуса по ШНК 2.01.01-22?',
                                   'en': 'What are the GSOP (heating degree-day) values for Tashkent and '
                                         'Nukus under ShNQ 2.01.01-22?'},
                 'options_i18n': {'uz': ['Toshkent: 2 341; Nukus: 3 334 °C·sutka',
                                         'Toshkent: 1 459; Nukus: 2 180 °C·sutka',
                                         'Toshkent: 5 000; Nukus: 1 000 °C·sutka',
                                         'Har ikkisi 2 000 °C·sutka'],
                                  'ru': ['Ташкент: 2 341; Нукус: 3 334 °С·сут',
                                         'Ташкент: 1 459; Нукус: 2 180 °С·сут',
                                         'Ташкент: 5 000; Нукус: 1 000 °С·сут',
                                         'Оба по 2 000 °С·сут'],
                                  'en': ['Tashkent: 2,341; Nukus: 3,334 °C·days',
                                         'Tashkent: 1,459; Nukus: 2,180 °C·days',
                                         'Tashkent: 5,000; Nukus: 1,000 °C·days',
                                         'Both 2,000 °C·days']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Toshkentda 133 kun (+2,4 °C) → 2 341; Nukusda 158 kun (−1,1 °C) '
                                            '→ 3 334 °C·sutka.',
                                      'ru': 'В Ташкенте 2 341, в Нукусе 3 334 °С·сут.',
                                      'en': 'Tashkent is 2,341 and Nukus is 3,334 °C·days.'}},
                {'id': 'aud-6-2',
                 'question_i18n': {'uz': 'Izolyatsiyalanmagan tipik turar joy binosida eng katta issiqlik '
                                         'yo‘qotish ulushi qaysi elementga to‘g‘ri keladi?',
                                   'ru': 'На какой элемент приходится наибольшая доля теплопотерь '
                                         'неутеплённого жилого дома?',
                                   'en': 'Which envelope element accounts for the largest share of heat loss '
                                         'in an uninsulated house?'},
                 'options_i18n': {'uz': ['Tashqi devorlar (~35%)',
                                         'Pol va poydevor (~10%)',
                                         'Ventilyatsiya (~15%)',
                                         'Tom (~18%)'],
                                  'ru': ['Наружные стены (~35%)',
                                         'Пол и фундамент (~10%)',
                                         'Вентиляция (~15%)',
                                         'Кровля (~18%)'],
                                  'en': ['Exterior walls (~35%)',
                                         'Floor and foundation (~10%)',
                                         'Ventilation (~15%)',
                                         'Roof (~18%)']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Tipik taqsimot: devorlar 35%, deraza/eshik 22%, tom 18%, '
                                            'ventilyatsiya 15%, pol 10%.',
                                      'ru': 'Типовая структура: стены 35%, окна/двери 22%, кровля 18%, '
                                            'вентиляция 15%, пол 10%.',
                                      'en': 'Typical breakdown: walls 35%, windows/doors 22%, roof 18%, '
                                            'ventilation 15%, floor 10%.'}},
                {'id': 'aud-6-3',
                 'question_i18n': {'uz': 'Q_yil = 0,024 · GSOP · (H_tr + H_vent) formulasidagi 0,024 '
                                         'koeffitsiyenti nimani bildiradi?',
                                   'ru': 'Что означает коэффициент 0,024 в формуле годового теплового '
                                         'баланса?',
                                   'en': 'What does the factor 0.024 represent in the annual heating energy '
                                         'formula?'},
                 'options_i18n': {'uz': ['24 soat / 1 000 — Vt·sutka dan kVt·soat ga o‘tkazish '
                                         'koeffitsiyenti',
                                         'Qozon FIKi',
                                         'Havoning zichligi',
                                         'Tabiiy gaz narxi'],
                                  'ru': ['24 ч / 1 000 — перевод из Вт·сут в кВт·ч',
                                         'КПД котла',
                                         'Плотность воздуха',
                                         'Цена газа'],
                                  'en': ['24 hours / 1,000 — unit conversion from W·days to kWh',
                                         'Boiler efficiency',
                                         'Air density',
                                         'Natural gas price']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '24 soat/sutka ni 1 000 Vt/kVt ga bo‘lish 0,024 ni beradi.',
                                      'ru': 'Деление 24 ч/сут на 1 000 Вт/кВт даёт 0,024.',
                                      'en': 'Dividing 24 h/day by 1,000 W/kW yields 0.024.'}},
                {'id': 'aud-6-4',
                 'question_i18n': {'uz': 'Hajmi V = 726 m³ va havo almashinuv karraligi n = 0,5 soat⁻¹ '
                                         'bo‘lgan uyning ventilyatsiya o‘tkazuvchanligi H_vent qancha?',
                                   'ru': 'Чему равна вентиляционная теплопроводность H_vent для дома V=726 '
                                         'м³ и n=0,5 ч⁻¹?',
                                   'en': 'What is the ventilation heat transfer coefficient H_vent for a 726 '
                                         'm³ house with n = 0.5 h⁻¹?'},
                 'options_i18n': {'uz': ['123,4 Vt/K', '363,0 Vt/K', '529,8 Vt/K', '45,0 Vt/K'],
                                  'ru': ['123,4 Вт/К', '363,0 Вт/К', '529,8 Вт/К', '45,0 Вт/К'],
                                  'en': ['123.4 W/K', '363.0 W/K', '529.8 W/K', '45.0 W/K']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'H_vent = 0,34 × 0,5 × 726 = 123,4 Vt/K.',
                                      'ru': 'H_vent = 0,34 × 0,5 × 726 = 123,4 Вт/К.',
                                      'en': 'H_vent = 0.34 × 0.5 × 726 = 123.4 W/K.'}},
                {'id': 'aud-6-5',
                 'question_i18n': {'uz': 'Sof isitish ehtiyoji 29 899 kVt·soat/yil, qozon FIKi 0,90 bo‘lsa, '
                                         'yiliga qancha tabiiy gaz kerak (1 m³ = 9,239 kVt·soat)?',
                                   'ru': 'Потребность в отоплении 29 899 кВт·ч/год, КПД котла 0,90. Сколько '
                                         'нужно газа (9,239 кВт·ч/м³)?',
                                   'en': 'With 29,899 kWh/yr net heating demand and boiler efficiency 0.90, '
                                         'how much gas is needed (9.239 kWh/m³)?'},
                 'options_i18n': {'uz': ['3 596 m³/yil', '2 912 m³/yil', '3 236 m³/yil', '4 500 m³/yil'],
                                  'ru': ['3 596 м³/год', '2 912 м³/год', '3 236 м³/год', '4 500 м³/год'],
                                  'en': ['3,596 m³/yr', '2,912 m³/yr', '3,236 m³/yr', '4,500 m³/yr']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'V_gaz = 29 899 / (9,239 × 0,90) = 3 596 m³/yil.',
                                      'ru': 'V_газ = 29 899 / (9,239 × 0,90) = 3 596 м³/год.',
                                      'en': 'V_gas = 29,899 / (9.239 × 0.90) = 3,596 m³/yr.'}}]},
 {'order_index': 7,
  'title_i18n': {'uz': '7-dars. Elektr ta’minoti, yoritish, elektr motorlar va reaktiv quvvat auditi',
                 'ru': 'Урок 7. Аудит электроснабжения, освещения, двигателей и реактивной мощности',
                 'en': 'Lesson 7. Electrical Systems, Lighting, Motors & Reactive Power Audit'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Elektr yuklama grafigini tahlil qilish, yoritishni **LED** ga o‘tkazish, elektr '
                         'motorlarda **chastota o‘zgartirgich (VFD)** samarasini kubik qonun bilan hisoblash '
                         'hamda **reaktiv quvvat ($\\cos\\varphi$)** kompensatsiyasini tushunish.\n'
                         '\n'
                         '## 7.1. Yoritish tizimi auditi va LED modernizatsiyasi\n'
                         'Sanoatda elektrning **60–70%** i elektr yuritmalarga, jamoat binolarida esa '
                         '**25–40%** i yoritishga ketadi.\n'
                         '\n'
                         '| Chiroq turi | Yorug‘lik unumi (lm/Vt) | Xizmat muddati (soat) | Audit tavsiyasi '
                         '|\n'
                         '|---|---|---|---|\n'
                         '| **Cho‘g‘lanma lampa** | 10–15 | 1 000 | Zudlik bilan LED ga almashtirish (SPP $< '
                         '1$ yil) |\n'
                         '| **Lyuminessent (LBC/T8)** | 55–75 | 8 000–10 000 | LED naycha/panelga o‘tkazish '
                         '(**40–50% tejam**) |\n'
                         '| **DRL / Natriy (ko‘cha)** | 50–90 | 12 000 | Ko‘cha LED + foto-relega '
                         'almashtirish |\n'
                         '| **Zamonaviy LED** | **100–140** | **35 000–50 000** | Harakat/yorug‘lik '
                         'datchiklari bilan qo‘llash |\n'
                         '\n'
                         '## 7.2. Elektr motorlarda kubik qonun (VFD) va $\\cos\\varphi$ kompensatsiyasi\n'
                         'Nasos va ventilyator aylanish tezligini **VFD** yordamida **20%** ga kamaytirish '
                         '(80% tezlik) elektr quvvatini **49%** ga qisqartiradi:\n'
                         '\n'
                         '$$\\frac{P_2}{P_1} = \\left(\\frac{n_2}{n_1}\\right)^3, \\qquad \\cos\\varphi = '
                         '\\frac{P}{S} = \\frac{P}{\\sqrt{P^2 + Q^2}}$$\n'
                         '\n'
                         'Agar $\\cos\\varphi < 0{,}92$ bo‘lsa, energiya ta’minoti korxonasi reaktiv '
                         'energiya uchun jarima qo‘llaydi. **UKRM** (avtomatik kondensator qurilmasi) '
                         '$\\cos\\varphi \\ge 0{,}95$ ga ko‘taradi va **1–1,5 yilda** o‘zini qoplaydi.\n'
                         '\n'
                         '![7.1-rasm. Nasos/ventilyatorlarning kubik qonuni (VFD) va elektr auditi '
                         'tejamlari](/lessons/audit/dars07_rasm01.png)\n'
                         '\n'
                         '## 7.3. Amaliy masalalar\n'
                         '\n'
                         '> **7.1-amaliy masala. O‘quv binosida 200 ta chiroqni LED ga almashtirish**\n'
                         '> **Sharti:** $200$ dona $36\\text{ Vt}$ li eski lyuminessent chiroq (ballast '
                         'bilan **$42\\text{ Vt}$**) kuniga $8\\text{ soat}$, yiliga $260\\text{ kun}$ '
                         'yonadi. Ularni $18\\text{ Vt}$ li LED ga almashtirish ($65\\,000\\text{ '
                         'so‘m/dona}$, tarif $1\\,100\\text{ so‘m/kVt}\\cdot\\text{soat}$) samarasi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Quvvat farqi: $\\Delta P = 200 \\times (42 - 18) = 4\\,800\\text{ Vt} = '
                         '4{,}8\\text{ kVt}$.\n'
                         '> 2. Yillik tejam: $\\Delta E = 4{,}8 \\times 2\\,080 = \\mathbf{9\\,984\\text{ '
                         'kVt}\\cdot\\text{soat/yil}}$ ($10{,}98\\text{ mln so‘m/yil}$).\n'
                         '> 3. Qoplanish: $I_0 = 13{,}0\\text{ mln so‘m}$; $\\text{SPP} = 13{,}0 / 10{,}98 = '
                         '\\mathbf{1{,}18\\text{ yil (14 oy)}}$!\n'
                         '\n'
                         '> **7.2-amaliy masala. $15\\text{ kVt}$ li nasosga chastota o‘zgartirgich (VFD) '
                         'o‘rnatish**\n'
                         '> **Sharti:** $15\\text{ kVt}$ sirkulyatsiya nasosi yiliga $3\\,500\\text{ soat}$ '
                         'ishlaydi. VFD bilan tezlik $80\\%$ ga tushirilsa:\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Yangi quvvat: $P_2 = 15 \\times (0{,}80)^3 = 7{,}68\\text{ kVt}$ (VFD '
                         'samaradorligi bilan $\\approx 8{,}1\\text{ kVt}$).\n'
                         '> 2. Yillik tejam: $(15 - 8{,}1) \\times 3\\,500 = \\mathbf{24\\,150\\text{ '
                         'kVt}\\cdot\\text{soat/yil}}$ ($\\approx 26{,}6\\text{ mln so‘m/yil}$).\n'
                         '\n'
                         '## 7-dars bo‘yicha xulosa\n'
                         '- LED modernizatsiyasi eng tez qoplanadigan (1–1,5 yil) elektr chorasidir.\n'
                         '- **Kubik qonun:** tezlikni $20\\%$ kamaytirish elektr sarfini $45\\text{--}49\\%$ '
                         'qisqartiradi.\n'
                         '- $\\cos\\varphi \\ge 0{,}95$ ushlab turish reaktiv jarima va kabel qizishini '
                         'bartaraf etadi.',
                   'ru': '## Цель урока\n'
                         'Освоить аудит освещения (LED), электроприводов (кубический закон ЧРП/VFD) и '
                         'компенсацию реактивной мощности ($\\cos\\varphi \\ge 0{,}95$).\n'
                         '\n'
                         '$$\\frac{P_2}{P_1} = \\left(\\frac{n_2}{n_1}\\right)^3, \\qquad \\cos\\varphi = '
                         '\\frac{P}{\\sqrt{P^2 + Q^2}}$$\n'
                         '\n'
                         '![Рис. 7.1. Кубический закон ЧРП и меры электрического '
                         'аудита](/lessons/audit/dars07_rasm01.png)\n'
                         '\n'
                         '> **Задача 7.2:** Насос $15\\text{ кВт}$ при $80\\%$ скорости с ЧРП потребляет '
                         '$\\approx 8{,}1\\text{ кВт}$, экономя $24\\,150\\text{ кВт}\\cdot\\text{ч/год}$.',
                   'en': '## Lesson Objective\n'
                         'Audit lighting (LED retrofits), electric motor drives (VFD affinity cubic law), '
                         'and reactive power compensation ($\\cos\\varphi \\ge 0.95$).\n'
                         '\n'
                         '$$\\frac{P_2}{P_1} = \\left(\\frac{n_2}{n_1}\\right)^3, \\qquad \\cos\\varphi = '
                         '\\frac{P}{\\sqrt{P^2 + Q^2}}$$\n'
                         '\n'
                         '![Figure 7.1. VFD cubic affinity law and electrical audit '
                         'savings](/lessons/audit/dars07_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 7.2:** Slowing a $15\\text{ kW}$ pump to $80\\%$ speed with a '
                         'VFD cuts power to $\\approx 8.1\\text{ kW}$, saving $24\\,150\\text{ kWh/yr}$.'},
  'formulas': [{'symbol': 'P_2/P_1',
                'expression': 'P_2 / P_1 = (n_2 / n_1)³',
                'unit': '—',
                'description_i18n': {'uz': 'Nasos va ventilyatorlarning kubik qonuni (VFD)',
                                     'ru': 'Кубический закон насосов и вентиляторов (ЧРП)',
                                     'en': 'Cubic affinity law for pumps and fans (VFD)'}},
               {'symbol': 'cos φ',
                'expression': 'cos φ = P / S = P / √(P² + Q²)',
                'unit': '—',
                'description_i18n': {'uz': 'Quvvat koeffitsiyenti',
                                     'ru': 'Коэффициент мощности',
                                     'en': 'Power factor'}}],
  'quiz_data': [{'id': 'aud-7-1',
                 'question_i18n': {'uz': 'Kubik qonunga ko‘ra nasos aylanish tezligini VFD orqali 20% ga '
                                         'kamaytirsak (80% tezlik), uning nazariy elektr quvvati taxminan '
                                         'necha foizga kamayadi?',
                                   'ru': 'По кубическому закону, на сколько процентов снизится мощность '
                                         'насоса при снижении скорости на 20%?',
                                   'en': "By the cubic affinity law, reducing a pump's speed by 20% (to 80% "
                                         'speed) reduces its theoretical power by roughly what percent?'},
                 'options_i18n': {'uz': ['~49% (0,8³ = 0,512)', '20%', '80%', '10%'],
                                  'ru': ['~49% (0,8³ = 0,512)', '20%', '80%', '10%'],
                                  'en': ['~49% (0.8³ = 0.512)', '20%', '80%', '10%']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '(0,80)³ = 0,512 bo‘lgani uchun quvvat 48,8% ga kamayadi.',
                                      'ru': '(0,80)³ = 0,512 — мощность падает почти на 49%.',
                                      'en': '(0.80)³ = 0.512, cutting power draw by 48.8%.'}},
                {'id': 'aud-7-2',
                 'question_i18n': {'uz': 'Zamonaviy sifatli LED chiroqlarning yorug‘lik unumi (lm/Vt) va '
                                         'xizmat muddati odatda qancha?',
                                   'ru': 'Какова световая отдача (лм/Вт) и срок службы современных '
                                         'качественных LED-светильников?',
                                   'en': 'What are the typical luminous efficacy (lm/W) and lifetime of '
                                         'modern quality LED fixtures?'},
                 'options_i18n': {'uz': ['100–140 lm/Vt va 35 000–50 000 soat',
                                         '10–15 lm/Vt va 1 000 soat',
                                         '55–75 lm/Vt va 8 000 soat',
                                         '300 lm/Vt va 5 000 soat'],
                                  'ru': ['100–140 лм/Вт и 35 000–50 000 ч',
                                         '10–15 лм/Вт и 1 000 ч',
                                         '55–75 лм/Вт и 8 000 ч',
                                         '300 лм/Вт и 5 000 ч'],
                                  'en': ['100–140 lm/W and 35,000–50,000 hours',
                                         '10–15 lm/W and 1,000 hours',
                                         '55–75 lm/W and 8,000 hours',
                                         '300 lm/W and 5,000 hours']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'LED chiroqlar 100–140 lm/Vt va 35 000–50 000 soat xizmat '
                                            'muddatiga ega.',
                                      'ru': 'LED обеспечивают 100–140 лм/Вт и служат 35 000–50 000 часов.',
                                      'en': 'Quality LEDs deliver 100–140 lm/W and last 35,000–50,000 '
                                            'hours.'}},
                {'id': 'aud-7-3',
                 'question_i18n': {'uz': 'Korxonada 200 ta 42 Vt (ballast bilan) lyuminessent chiroq 18 Vt '
                                         'LED ga almashtirilsa, umumiy quvvat qanchaga kamayadi?',
                                   'ru': 'На сколько снизится мощность при замене 200 ламп 42 Вт (с '
                                         'балластом) на LED 18 Вт?',
                                   'en': 'How much total power is saved by replacing 200 fluorescent '
                                         'fixtures (42 W with ballast) with 18 W LEDs?'},
                 'options_i18n': {'uz': ['4,8 kVt', '3,6 kVt', '8,4 kVt', '2,4 kVt'],
                                  'ru': ['4,8 кВт', '3,6 кВт', '8,4 кВт', '2,4 кВт'],
                                  'en': ['4.8 kW', '3.6 kW', '8.4 kW', '2.4 kW']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'ΔP = 200 × (42 − 18) = 4 800 Vt = 4,8 kVt.',
                                      'ru': 'ΔP = 200 × (42 − 18) = 4 800 Вт = 4,8 кВт.',
                                      'en': 'ΔP = 200 × (42 − 18) = 4,800 W = 4.8 kW.'}},
                {'id': 'aud-7-4',
                 'question_i18n': {'uz': 'Quvvat koeffitsiyenti cos φ qaysi chegaradan pastga tushganda '
                                         'reaktiv energiya uchun jarima (ustama) xavfi yuzaga keladi?',
                                   'ru': 'Ниже какого значения cos φ возникает риск штрафов за реактивную '
                                         'энергию?',
                                   'en': 'Below what power factor (cos φ) do utility reactive power '
                                         'penalties typically apply?'},
                 'options_i18n': {'uz': ['cos φ < 0,92', 'cos φ < 0,99', 'cos φ < 0,50', 'cos φ > 0,95'],
                                  'ru': ['cos φ < 0,92', 'cos φ < 0,99', 'cos φ < 0,50', 'cos φ > 0,95'],
                                  'en': ['cos φ < 0.92', 'cos φ < 0.99', 'cos φ < 0.50', 'cos φ > 0.95']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'cos φ < 0,92 bo‘lganda tarmoqda qo‘shimcha isrof va jarimalar '
                                            'yuzaga keladi; UKRM orqali ≥ 0,95 ga ko‘tariladi.',
                                      'ru': 'При cos φ < 0,92 растут потери и штрафы; УКРМ поднимает его до '
                                            '≥ 0,95.',
                                      'en': 'Below 0.92, losses and penalties apply; UKRM restores cos φ to '
                                            '≥ 0.95.'}},
                {'id': 'aud-7-5',
                 'question_i18n': {'uz': 'Sanoat korxonalarida elektr energiyasining eng katta ulushi '
                                         '(60–70%) qaysi yo‘nalishga sarflanadi?',
                                   'ru': 'На что приходится наибольшая доля (60–70%) электроэнергии в '
                                         'промышленности?',
                                   'en': 'What end-use consumes the largest share (60–70%) of electricity in '
                                         'industrial plants?'},
                 'options_i18n': {'uz': ['Elektr yuritmalar (nasos, ventilyator, kompressor)',
                                         'Ofis yoritishi',
                                         'Choynak va maishiy jihozlar',
                                         'Qo‘riqlash kameralari'],
                                  'ru': ['Электроприводы (насосы, вентиляторы, компрессоры)',
                                         'Офисное освещение',
                                         'Бытовые приборы',
                                         'Камеры охраны'],
                                  'en': ['Electric motor drives (pumps, fans, compressors)',
                                         'Office lighting',
                                         'Household appliances',
                                         'Security cameras']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Sanoatda elektrning 60–70% i elektr yuritmalarga, jamoat '
                                            'binolarida 25–40% i yoritishga ketadi.',
                                      'ru': 'В промышленности 60–70% потребляют электроприводы.',
                                      'en': 'Motor-driven systems account for 60–70% of industrial '
                                            'electricity use.'}}]},
 {'order_index': 8,
  'title_i18n': {'uz': '8-dars. Isitish, shamollatish, konditsiyalash (HVAC) va qozonxona auditi',
                 'ru': 'Урок 8. Аудит систем ОВК (HVAC) и котельных',
                 'en': 'Lesson 8. HVAC & Boiler Plant Energy Audit'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Isitish qozonlarining FIKini baholash, isitish tizimidagi eng arzon tejash '
                         'usullarini (ob-havo avtomatikasi, gidravlik balanslash, quvur izolyatsiyasi) hamda '
                         '**issiqlik nasoslari (COP/EER)** ni O‘zbekiston tariflari bilan solishtirishni '
                         'o‘rganish.\n'
                         '\n'
                         '## 8.1. Qozonxona auditi va tutun gazi tahlili\n'
                         '| Qozon turi | O‘rtacha FIK | Tutun harorati | Auditda tekshiriladigan asosiy '
                         'nuqta |\n'
                         '|---|---|---|---|\n'
                         '| **Eski cho‘yan / po‘lat qozon** | 72–80% | 200–280 $^\\circ\\text{C}$ | Quyqa '
                         '(nakip), ortiqcha havo ($\\text{O}_2 > 7\\%$), izolyatsiya |\n'
                         '| **Zamonaviy an’anaviy gaz qozoni** | 88–92% | 120–160 $^\\circ\\text{C}$ | '
                         'Gorelka sozlashi ($\\text{O}_2 = 2\\text{--}4\\%$), ob-havo avtomatikasi |\n'
                         '| **Kondensatsion gaz qozoni** | **95–98%*** | **45–65 $^\\circ\\text{C}$** | '
                         'Qaytish suvi **$< 55\\,^\\circ\\text{C}$** bo‘lishi (kondensatsiya rejimi) |\n'
                         '\n'
                         '*Pastki yonish issiqligi bo‘yicha shartli FIK 102–107% deb yoziladi; yuqori yonish '
                         'issiqligi bo‘yicha esa fizik chegarada 95–98%.*\n'
                         '\n'
                         '## 8.2. Isitish tizimidagi eng arzon 4 tejash usuli\n'
                         '1. **Ob-havoga bog‘liq avtomatika (pogodozavisimiy regulyator):** Tashqi haroratga '
                         'qarab suv haroratini pasaytiradi (**10–15% gaz tejami**).\n'
                         '2. **Gidravlik balanslash va termostatik klapanlar:** Barcha qavat va xonalarga '
                         'issiqlikni teng taqsimlaydi.\n'
                         '3. **Quvur va armatura izolyatsiyasi:** 30–50 mm mineral paxta/kauchuk — **1–2 '
                         'yilda** qoplanadi.\n'
                         '4. **Quyqa (nakip) tozalash:** Atigi **1 mm quyqa** yoqilg‘i sarfini **3–5%** ga '
                         'oshiradi! Tutun haroratini $20\\,^\\circ\\text{C}$ pasaytirish FIKni **~1%** '
                         'oshiradi.\n'
                         '\n'
                         '![8.1-rasm. Qozonxona auditi (FIK va tutun harorati) hamda issiqlik nasosi COP '
                         'sxemasi](/lessons/audit/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.3. Konditsioner va issiqlik nasoslari: COP va EER\n'
                         '$$\\text{COP} = \\frac{Q_{\\text{issiq}}}{E_{\\text{elektr}}}, \\qquad C_{1\\text{ '
                         'kVt}\\cdot\\text{s}} = \\frac{T_{\\text{elektr}}}{\\text{COP}}$$\n'
                         '\n'
                         '> **O‘zbekiston tariflarida muhim ogohlantirish:** Aholi uy-joylarida progressiv '
                         '(bosqichli) elektr tariflari ($1\\,600\\text{--}2\\,200\\text{ '
                         'so‘m/kVt}\\cdot\\text{soat}$) qo‘llaniladi. Shu bois issiqlik nasosini **quyosh '
                         'FES bilan birgalikda** yoki gazsiz hududlarda (**VMQ-673 40% subsidiyasi** bilan) '
                         'o‘rnatish eng to‘g‘ri yechimdir.\n'
                         '\n'
                         '## 8.4. Amaliy masalalar\n'
                         '\n'
                         '> **8.1-amaliy masala. Eski qozonni kondensatsion qozonga almashtirish tejami**\n'
                         '> **Sharti:** Bino isitish ehtiyoji $Q_{\\text{is}} = 120\\,000\\text{ '
                         'kVt}\\cdot\\text{soat/yil}$. Eski qozon $\\eta_1 = 0{,}78$, kondensatsion $\\eta_2 '
                         '= 0{,}95$. Yiliga necha $\\text{m}^3$ gaz tejaladi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Eski qozon: $V_1 = 120\\,000 / (9{,}239 \\times 0{,}78) = 16\\,652\\text{ '
                         'm}^3/\\text{yil}$.\n'
                         '> 2. Yangi qozon: $V_2 = 120\\,000 / (9{,}239 \\times 0{,}95) = 13\\,672\\text{ '
                         'm}^3/\\text{yil}$.\n'
                         '> 3. Tejam: $16\\,652 - 13\\,672 = \\mathbf{2\\,980\\text{ m}^3/\\text{yil}}$ '
                         '(**17,9% tejam!**).\n'
                         '\n'
                         '> **8.2-amaliy masala. Issiqlik nasosi va elektr qozonni taqqoslash**\n'
                         '> **Sharti:** Gazsiz hududda $30\\,000\\text{ kVt}\\cdot\\text{soat/yil}$ issiqlik '
                         'kerak. Elektr qozon ($\\eta = 0{,}98$) vs issiqlik nasosi ($\\text{SCOP} = '
                         '3{,}0$):\n'
                         '>\n'
                         '> **Yechish:** Elektr qozon $30\\,612\\text{ kVt}\\cdot\\text{soat/yil}$; issiqlik '
                         'nasosi $10\\,000\\text{ kVt}\\cdot\\text{soat/yil}$; tejam $= '
                         '\\mathbf{20\\,612\\text{ kVt}\\cdot\\text{soat/yil}}$ (**3 baravar kam '
                         'elektr!**).\n'
                         '\n'
                         '## 8-dars bo‘yicha xulosa\n'
                         '- Tutun haroratini $20\\,^\\circ\\text{C}$ pasaytirish FIKni ~1% oshiradi; '
                         '$1\\text{ mm}$ quyqa $3\\text{--}5\\%$ gaz isrofiga olib keladi.\n'
                         '- Issiqlik nasosi oddiy elektr isitkichdan 3 baravar tejamkor, lekin O‘zbekistonda '
                         'progressiv tarifni hisobga oling.',
                   'ru': '## Цель урока\n'
                         'Изучить аудит котельных (КПД, температура дымовых газов, накипь), балансировку '
                         'систем отопления и эффективность тепловых насосов (COP/EER).\n'
                         '\n'
                         '![Рис. 8.1. КПД газовых котлов и принцип теплового насоса '
                         'COP](/lessons/audit/dars08_rasm01.png)\n'
                         '\n'
                         '$$\\text{COP} = \\frac{Q_{\\text{тепл}}}{E_{\\text{эл}}}, \\qquad C_{1\\text{ '
                         'кВт}\\cdot\\text{ч}} = \\frac{T_{\\text{эл}}}{\\text{COP}}$$\n'
                         '\n'
                         '> **Задача 8.1:** Замена котла ($\\eta = 0{,}78 \\rightarrow 0{,}95$) при '
                         '$120\\,000\\text{ кВт}\\cdot\\text{ч/год}$ экономит $2\\,980\\text{ м}^3$ газа/год '
                         '($17{,}9\\%$).',
                   'en': '## Lesson Objective\n'
                         'Audit boilers (flue gas losses, scale deposits, condensing return $< '
                         '55\\,^\\circ\\text{C}$), hydronic heating controls, and heat pumps (COP/EER) under '
                         "Uzbekistan's tiered electricity tariffs.\n"
                         '\n'
                         '![Figure 8.1. Gas boiler efficiency comparison and heat pump '
                         'COP](/lessons/audit/dars08_rasm01.png)\n'
                         '\n'
                         '$$\\text{COP} = \\frac{Q_{\\text{heat}}}{E_{\\text{elec}}}, \\qquad C_{1\\text{ '
                         'kWh}} = \\frac{T_{\\text{elec}}}{\\text{COP}}$$\n'
                         '\n'
                         '> **Worked Example 8.1:** Upgrading from $78\\%$ to $95\\%$ condensing boiler '
                         'efficiency for $120\\,000\\text{ kWh/yr}$ saves $2\\,980\\text{ m}^3/\\text{yr}$ '
                         '($17.9\\%$).'},
  'formulas': [{'symbol': 'COP',
                'expression': 'COP = Q_issiq / E_elektr',
                'unit': '—',
                'description_i18n': {'uz': 'Issiqlik nasosining isitish samaradorlik koeffitsiyenti',
                                     'ru': 'Коэффициент преобразования теплового насоса',
                                     'en': 'Heat pump Coefficient of Performance'}},
               {'symbol': 'C_1kWh',
                'expression': 'C_1kVt·s = T_elektr / COP',
                'unit': 'so‘m/kVt·soat',
                'description_i18n': {'uz': 'Issiqlik nasosida 1 kVt·soat issiqlik tannarxi',
                                     'ru': 'Себестоимость 1 кВт·ч тепла от теплового насоса',
                                     'en': 'Unit heat cost from a heat pump'}}],
  'quiz_data': [{'id': 'aud-8-1',
                 'question_i18n': {'uz': 'Kondensatsion gaz qozoni yuqori FIK (95–98%) bilan ishlashi uchun '
                                         'qaytish suvi harorati necha gradusdan past bo‘lishi shart?',
                                   'ru': 'Ниже какой температуры должна быть обратная вода для '
                                         'конденсационного режима котла?',
                                   'en': 'Below what return water temperature must a condensing gas boiler '
                                         'operate to achieve 95–98% efficiency?'},
                 'options_i18n': {'uz': ['< 55 °C', '< 95 °C', '> 80 °C', 'Haroratning ahamiyati yo‘q'],
                                  'ru': ['< 55 °C', '< 95 °C', '> 80 °C', 'Температура не важна'],
                                  'en': ['< 55 °C',
                                         '< 95 °C',
                                         '> 80 °C',
                                         'Return temperature does not matter']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Suv bug‘i kondensatsiyalanishi uchun qaytish suvi harorati 55 '
                                            '°C dan past bo‘lishi kerak.',
                                      'ru': 'Для конденсации паров в дымовых газах обратка должна быть ниже '
                                            '55 °C.',
                                      'en': 'Flue gas water vapor condenses effectively only when return '
                                            'water is below 55 °C.'}},
                {'id': 'aud-8-2',
                 'question_i18n': {'uz': 'Qozon tutun gazi haroratini 20 °C ga pasaytirish uning FIKini '
                                         'taxminan qanchaga oshiradi?',
                                   'ru': 'На сколько повышается КПД котла при снижении температуры дымовых '
                                         'газов на 20 °C?',
                                   'en': 'Lowering boiler flue gas temperature by 20 °C increases boiler '
                                         'efficiency by roughly how much?'},
                 'options_i18n': {'uz': ['~1% ga', '~15% ga', '~0,01% ga', 'Kamaytiradi'],
                                  'ru': ['На ~1%', 'На ~15%', 'На ~0,01%', 'Снижает'],
                                  'en': ['By ~1%', 'By ~15%', 'By ~0.01%', 'It lowers efficiency']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Amaliy muhandislik qoidasi: har 20 °C pasayish ≈ +1% qozon '
                                            'FIKi.',
                                      'ru': 'Инженерное правило: каждые −20 °C дымовых газов дают ≈ +1% КПД.',
                                      'en': 'Rule of thumb: every 20 °C drop in flue temperature yields ~1% '
                                            'higher efficiency.'}},
                {'id': 'aud-8-3',
                 'question_i18n': {'uz': 'Qozon ichki yuzasidagi atigi 1 mm quyqa (nakip) qatlami yoqilg‘i '
                                         'sarfini necha foizga oshirib yuboradi?',
                                   'ru': 'На сколько процентов увеличивает расход топлива слой накипи '
                                         'толщиной всего 1 мм?',
                                   'en': 'Just 1 mm of mineral scale inside a boiler increases fuel '
                                         'consumption by what percentage?'},
                 'options_i18n': {'uz': ['3–5%', '0,1%', '40–50%', 'Ta’sir qilmaydi'],
                                  'ru': ['3–5%', '0,1%', '40–50%', 'Не влияет'],
                                  'en': ['3–5%', '0.1%', '40–50%', 'No impact']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Quyqa issiqlik o‘tkazuvchanligi juda past bo‘lib, 1 mm qatlam '
                                            '3–5% ortiqcha gaz sarflatadi.',
                                      'ru': '1 мм накипи резко ухудшает теплопередачу, давая 3–5% '
                                            'перерасхода топлива.',
                                      'en': '1 mm of scale impedes heat transfer and wastes 3–5% extra '
                                            'fuel.'}},
                {'id': 'aud-8-4',
                 'question_i18n': {'uz': 'Issiqlik nasosining COP = 3,5 degani fizik jihatdan nimani '
                                         'anglatadi?',
                                   'ru': 'Что физически означает COP = 3,5 теплового насоса?',
                                   'en': 'What does a heat pump COP of 3.5 physically mean?'},
                 'options_i18n': {'uz': ['1 kVt·soat elektr energiyasi sarflab binoga 3,5 kVt·soat issiqlik '
                                         'olib kiradi',
                                         'Elektrning 35% ini issiqlikka aylantiradi',
                                         '3,5 kVt elektr sarflab 1 kVt issiqlik beradi',
                                         'Qozon FIKi 350% degani (energiya yaratadi)'],
                                  'ru': ['Затрачивая 1 кВт·ч электроэнергии, переносит в дом 3,5 кВт·ч тепла',
                                         'Превращает 35% электричества в тепло',
                                         'Тратит 3,5 кВт на 1 кВт тепла',
                                         'Создаёт энергию из ничего'],
                                  'en': ['Consuming 1 kWh of electricity, it transfers 3.5 kWh of heat into '
                                         'the building',
                                         'Converts 35% of electricity to heat',
                                         'Uses 3.5 kW to make 1 kW of heat',
                                         'Creates energy from nothing']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Issiqlik nasosi issiqlikni yaratmaydi, balki tashqi muhitdan '
                                            'ichkariga ko‘chiradi.',
                                      'ru': 'Тепловой насос переносит тепло из окружающей среды, а не '
                                            'создаёт его.',
                                      'en': 'A heat pump moves ambient heat indoors rather than generating '
                                            'it directly.'}},
                {'id': 'aud-8-5',
                 'question_i18n': {'uz': '30 000 kVt·soat/yil issiqlik ehtiyojida havo-suv issiqlik nasosi '
                                         '(SCOP = 3,0) oddiy elektr qozonga (FIK = 0,98) nisbatan yiliga '
                                         'qancha elektr tejaydi?',
                                   'ru': 'Сколько электроэнергии экономит тепловой насос (SCOP=3,0) против '
                                         'электрокотла (КПД 0,98) при потребности 30 000 кВт·ч/год?',
                                   'en': 'For 30,000 kWh/yr heating demand, how much electricity does a heat '
                                         'pump (SCOP=3.0) save vs. an electric boiler (η=0.98)?'},
                 'options_i18n': {'uz': ['20 612 kVt·soat/yil',
                                         '10 000 kVt·soat/yil',
                                         '30 612 kVt·soat/yil',
                                         '5 000 kVt·soat/yil'],
                                  'ru': ['20 612 кВт·ч/год',
                                         '10 000 кВт·ч/год',
                                         '30 612 кВт·ч/год',
                                         '5 000 кВт·ч/год'],
                                  'en': ['20,612 kWh/yr', '10,000 kWh/yr', '30,612 kWh/yr', '5,000 kWh/yr']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Elektr qozon: 30 000/0,98 = 30 612; issiqlik nasosi: 30 000/3,0 '
                                            '= 10 000; tejam = 20 612 kVt·soat/yil.',
                                      'ru': 'Электрокотёл 30 612 кВт·ч, ТН 10 000 кВт·ч; экономия 20 612 '
                                            'кВт·ч/год.',
                                      'en': 'Electric boiler 30,612 kWh vs. heat pump 10,000 kWh; savings = '
                                            '20,612 kWh/yr.'}}]},
 {'order_index': 9,
  'title_i18n': {'uz': '9-dars. Energiya tejash tadbirlari (ECM), iqtisodiy tahlil va VMQ-673 subsidiyalari',
                 'ru': 'Урок 9. Энергосберегающие мероприятия (ECM), экономика и субсидии ПКМ-673',
                 'en': 'Lesson 9. Energy Conservation Measures (ECM), Economics & VMQ-673 Subsidies'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Energiya tejash tadbirlarini (**ECM**) xarajat darajasiga ko‘ra saralash, **oddiy '
                         'qoplanish muddati (SPP)** va **sof joriy qiymatni (NPV)** hisoblash hamda '
                         'O‘zbekistonning **VMQ-673 / VMQ-277** davlat subsidiya mexanizmini amalda '
                         'qo‘llash.\n'
                         '\n'
                         '## 9.1. Energiya tejash tadbirlarining (ECM) 3 toifasi\n'
                         '1. **Xarajatsiz va tashkiliy choralar (0–6 oy):** Xona haroratini sozlash, tungi '
                         'chiroq/uskunalarni o‘chirish, eshik dovodchiklar, qozon rejimini sozlash (**5–10% '
                         'tejam**).\n'
                         '2. **Kam xarajatli, tez qoplanadigan choralar (1–3 yil):** LED yoritish, quvur '
                         'izolyatsiyasi, VFD, UKRM, deraza zichlagichlari (**10–25% tejam**).\n'
                         '3. **Kapital (investitsion) choralar (4–10+ yil):** Devor/tom izolyatsiyasi, Low-E '
                         'derazalar, quyosh FES va issiqlik nasosi (**25–50% tejam**).\n'
                         '\n'
                         '![9.1-rasm. O‘zbekiston sharoitida asosiy energiya tejash tadbirlarining (ECM) '
                         'o‘rtacha oddiy qoplanish muddati (SPP)](/lessons/audit/dars09_rasm01.png)\n'
                         '\n'
                         '## 9.2. Iqtisodiy baholash: SPP va NPV\n'
                         '$$\\text{SPP} = \\frac{I_0}{S_{\\text{yil}}}, \\qquad \\text{NPV} = '
                         '\\sum_{t=1}^{N} \\frac{\\text{CF}_t}{(1 + r)^t} - I_0$$\n'
                         '\n'
                         'Bu yerda $I_0$ — subsidiyani ayirgandan keyingi sof boshlang‘ich investitsiya; '
                         '$S_{\\text{yil}}$ — yillik pul tejami; $r$ — diskont stavkasi. Agar **$\\text{NPV} '
                         '> 0$** bo‘lsa, loyiha iqtisodiy jihatdan foydali!\n'
                         '\n'
                         '> **Tadbirlarning o‘zaro ta’sirini unutmang!**\n'
                         '> Agar bino izolyatsiyasi issiqlik talabini $30\\%$ kamaytirsa va yangi qozon '
                         'FIKni $18\\%$ oshirsa, umumiy tejam $30\\% + 18\\% = 48\\%$ **emas**, balki '
                         'ketma-ket: $30\\% + (0{,}70 \\times 18\\%) = \\mathbf{42{,}6\\%}$ bo‘ladi!\n'
                         '\n'
                         '## 9.3. O‘zbekistonda VMQ-673 (2025) va VMQ-277 (2026) davlat subsidiyalari\n'
                         '\n'
                         '| Yo‘nalish / Uskuna | Subsidiya miqdori | Asosiy shartlar va cheklovlar |\n'
                         '|---|---|---|\n'
                         '| **Uy-joy energiya auditi** | **100%** | 15 kun ichida bajariladi; xulosa 3 yil '
                         'amal qiladi; $T = t_0 \\cdot (A/100)^{0{,}8}$ |\n'
                         '| **Quyosh paneli, geliokollektor, qozon** | **20%** | Energiya samaradorligi '
                         'milliy agentligi platformasi orqali audit xulosasi asosida |\n'
                         '| **Issiqlik nasosi** | **40%** | 50 BHM gacha; uskuna **1 yil ichida yechib '
                         'olinsa subsidiya 100% qaytariladi** |\n'
                         '| **«Yashil ta’mir» krediti** | Foiz kompens. | Uy-joyni izolyatsiyalash va '
                         'energiya tejamkor ta’mirlash uchun imtiyozli kredit |\n'
                         '\n'
                         '## 9.4. Amaliy masalalar\n'
                         '\n'
                         '> **9.1-amaliy masala. VMQ-673 subsidiyasi bilan quyosh FES qoplanish muddati**\n'
                         '> **Sharti:** $5\\text{ kVt}$ quyosh FES narxi $32{,}5\\text{ mln so‘m}$, VMQ-673 '
                         'bo‘yicha $20\\%$ subsidiya, yillik foyda $6{,}75\\text{ mln so‘m}$ '
                         '($7\\,500\\text{ kVt}\\cdot\\text{soat}$). Subsidiyasiz va subsidiyali SPP ni '
                         'taqqoslang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Subsidiyasiz SPP: $32{,}5 / 6{,}75 = \\mathbf{4{,}81\\text{ yil}}$.\n'
                         '> 2. $20\\%$ subsidiya: $6{,}5\\text{ mln so‘m}$; sof xarajat: $26{,}0\\text{ mln '
                         'so‘m}$.\n'
                         '> 3. Subsidiyali SPP: $26{,}0 / 6{,}75 = \\mathbf{3{,}85\\text{ yil}}$ (qariyb **1 '
                         'yil tezroq** qoplanadi!).\n'
                         '\n'
                         '> **9.2-amaliy masala. Oddiy NPV baholash (3 yillik loyiha)**\n'
                         '> **Sharti:** Quvur izolyatsiyasi $I_0 = 12\\text{ mln so‘m}$, 3 yil davomida har '
                         'yili $\\text{CF} = 6\\text{ mln so‘m}$, diskont $r = 15\\%$.\n'
                         '>\n'
                         '> **Yechish:** $6/1{,}15 + 6/1{,}15^2 + 6/1{,}15^3 = 5{,}22 + 4{,}54 + 3{,}95 = '
                         '13{,}71\\text{ mln}$; $\\text{NPV} = 13{,}71 - 12{,}0 = \\mathbf{+1{,}71\\text{ '
                         'mln so‘m} > 0}$ (foydali!).\n'
                         '\n'
                         '## 9-dars bo‘yicha xulosa\n'
                         '- ECM rejasini xarajatsiz va tez qoplanadigan (1–3 yil) choralardan boshlab '
                         'tartiblang.\n'
                         '- Bir nechta tadbir birga qo‘llanganda ketma-ket o‘zaro ta’sir hisobga olinadi.\n'
                         '- VMQ-673 orqali uy-joy auditi **100%**, quyosh/qozon **20%**, issiqlik nasosi '
                         '**40%** subsidiyalanadi.',
                   'ru': '## Цель урока\n'
                         'Классифицировать энергосберегающие мероприятия (ECM), рассчитывать **SPP** и '
                         '**NPV** с учётом взаимодействия мер и государственных субсидий **ПКМ-673 / '
                         'ПКМ-277**.\n'
                         '\n'
                         '![Рис. 9.1. Простой срок окупаемости (SPP) основных ECM в '
                         'Узбекистане](/lessons/audit/dars09_rasm01.png)\n'
                         '\n'
                         '$$\\text{SPP} = \\frac{I_0}{S_{\\text{год}}}, \\qquad \\text{NPV} = '
                         '\\sum_{t=1}^{N} \\frac{\\text{CF}_t}{(1 + r)^t} - I_0$$\n'
                         '\n'
                         '> **Задача 9.1:** Субсидия 20% по ПКМ-673 снижает SPP для ФЭС 5 кВт '
                         '($32{,}5\\text{ млн сум}$) с $4{,}81$ до $3{,}85\\text{ лет}$.',
                   'en': '## Lesson Objective\n'
                         'Prioritize Energy Conservation Measures (ECMs), compute **Simple Payback Period '
                         '(SPP)** and **Net Present Value (NPV)** accounting for interactive effects, and '
                         "apply Uzbekistan's **CM-673 / CM-277** subsidies.\n"
                         '\n'
                         '![Figure 9.1. Simple payback period (SPP) of key ECMs in '
                         'Uzbekistan](/lessons/audit/dars09_rasm01.png)\n'
                         '\n'
                         '$$\\text{SPP} = \\frac{I_0}{S_{\\text{yr}}}, \\qquad \\text{NPV} = \\sum_{t=1}^{N} '
                         '\\frac{\\text{CF}_t}{(1 + r)^t} - I_0$$\n'
                         '\n'
                         '> **Worked Example 9.1:** With the 20% CM-673 subsidy, a $5\\text{ kW}$ '
                         'residential PV system ($32.5\\text{M UZS}$) drops from $4.81\\text{ yr}$ to '
                         '$3.85\\text{ yr}$ SPP.'},
  'formulas': [{'symbol': 'SPP',
                'expression': 'SPP = I_0 / S_yil',
                'unit': 'yil',
                'description_i18n': {'uz': 'Oddiy qoplanish muddati',
                                     'ru': 'Простой срок окупаемости',
                                     'en': 'Simple Payback Period'}},
               {'symbol': 'NPV',
                'expression': 'NPV = Σ[CF_t / (1 + r)^t] − I_0',
                'unit': 'so‘m',
                'description_i18n': {'uz': 'Sof joriy qiymat (NPV > 0 → foydali)',
                                     'ru': 'Чистая приведённая стоимость',
                                     'en': 'Net Present Value'}}],
  'quiz_data': [{'id': 'aud-9-1',
                 'question_i18n': {'uz': 'Binoni izolyatsiya qilish (30% tejam) va eski qozonni almashtirish '
                                         '(18% tejam) bir vaqtda amalga oshirilsa, umumiy ketma-ket tejam '
                                         'necha foiz bo‘ladi?',
                                   'ru': 'Какова суммарная экономия при одновременном утеплении (30%) и '
                                         'замене котла (18%) с учётом взаимного влияния?',
                                   'en': 'When combining wall insulation (30% savings) and boiler '
                                         'replacement (18% savings), what is the true interactive total '
                                         'savings?'},
                 'options_i18n': {'uz': ['42,6%', '48,0%', '30,0%', '12,6%'],
                                  'ru': ['42,6%', '48,0%', '30,0%', '12,6%'],
                                  'en': ['42.6%', '48.0%', '30.0%', '12.6%']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '30% tejalganidan keyin qolgan 70% ning 18% i = 12,6%; jami 30% '
                                            '+ 12,6% = 42,6%.',
                                      'ru': 'После 30% экономии 18% берётся от оставшихся 70% (12,6%); итого '
                                            '42,6%.',
                                      'en': 'After 30% savings, 18% applies to the remaining 70% (12.6%), '
                                            'totaling 42.6%.'}},
                {'id': 'aud-9-2',
                 'question_i18n': {'uz': 'VMQ-673 bo‘yicha issiqlik nasosiga beriladigan davlat subsidiyasi '
                                         'miqdori va chegarasi qancha?',
                                   'ru': 'Каков размер и предел субсидии на тепловой насос по ПКМ-673?',
                                   'en': 'What is the state subsidy rate and cap for a residential heat pump '
                                         'under VMQ-673?'},
                 'options_i18n': {'uz': ['40% (50 BHM gacha)',
                                         '20% (chegarasiz)',
                                         '100% (100 BHM gacha)',
                                         '10% (5 BHM gacha)'],
                                  'ru': ['40% (до 50 БРВ)',
                                         '20% (без лимита)',
                                         '100% (до 100 БРВ)',
                                         '10% (до 5 БРВ)'],
                                  'en': ['40% (up to 50 BHM)',
                                         '20% (uncapped)',
                                         '100% (up to 100 BHM)',
                                         '10% (up to 5 BHM)']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Issiqlik nasosiga 40% (50 BHM gacha), quyosh paneli/qozonga '
                                            '20%, auditga 100% subsidiya beriladi.',
                                      'ru': 'Тепловой насос — 40% (до 50 БРВ), ФЭС/котёл — 20%, аудит — '
                                            '100%.',
                                      'en': 'Heat pumps receive 40% (capped at 50 BHM), PV/boilers 20%, and '
                                            'audits 100%.'}},
                {'id': 'aud-9-3',
                 'question_i18n': {'uz': 'VMQ-673 subsidiyasi bilan o‘rnatilgan uskuna 1 yil ichida yechib '
                                         'olinsa qanday chora ko‘riladi?',
                                   'ru': 'Что происходит, если оборудование, установленное по субсидии '
                                         'ПКМ-673, демонтировать в течение 1 года?',
                                   'en': 'What happens if equipment installed with a VMQ-673 subsidy is '
                                         'removed within 1 year?'},
                 'options_i18n': {'uz': ['Subsidiya 100% davlatga qaytariladi',
                                         'Hech qanday chora ko‘rilmaydi',
                                         'Faqat 10% jarima to‘lanadi',
                                         'Subsidiya 2 baravar oshiriladi'],
                                  'ru': ['Субсидия возвращается государству на 100%',
                                         'Никаких мер нет',
                                         'Штраф 10%',
                                         'Субсидия удваивается'],
                                  'en': ['100% of the subsidy must be repaid to the state',
                                         'No penalty applies',
                                         'Only a 10% fine applies',
                                         'The subsidy doubles']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'VMQ-673 shartiga ko‘ra uskuna 1 yil ichida yechib olinsa '
                                            'subsidiya to‘liq (100%) qaytariladi.',
                                      'ru': 'По условиям ПКМ-673 при демонтаже в течение года субсидия '
                                            'возвращается на 100%.',
                                      'en': 'Under VMQ-673, removing subsidized equipment within 1 year '
                                            'triggers a 100% clawback.'}},
                {'id': 'aud-9-4',
                 'question_i18n': {'uz': '32,5 mln so‘mlik 5 kVt FES yiliga 6,75 mln so‘m foyda bersa, '
                                         'VMQ-673 (20% subsidiya) bilan oddiy qoplanish muddati (SPP) '
                                         'qancha?',
                                   'ru': 'ФЭС 5 кВт стоит 32,5 млн сум и даёт 6,75 млн/год. Каков SPP с 20% '
                                         'субсидией ПКМ-673?',
                                   'en': 'A 32.5M UZS 5 kW PV system saves 6.75M UZS/yr. What is its SPP '
                                         'with the 20% VMQ-673 subsidy?'},
                 'options_i18n': {'uz': ['3,85 yil', '4,81 yil', '2,10 yil', '6,50 yil'],
                                  'ru': ['3,85 года', '4,81 года', '2,10 года', '6,50 года'],
                                  'en': ['3.85 years', '4.81 years', '2.10 years', '6.50 years']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Sof xarajat: 32,5 × 0,80 = 26,0 mln; SPP = 26,0 / 6,75 = 3,85 '
                                            'yil (subsidiyasiz 4,81 yil).',
                                      'ru': 'Затраты с субсидией 26,0 млн; SPP = 26,0 / 6,75 = 3,85 года.',
                                      'en': 'Net cost is 26.0M UZS; SPP = 26.0 / 6.75 = 3.85 years.'}},
                {'id': 'aud-9-5',
                 'question_i18n': {'uz': 'Loyihaning Sof joriy qiymati (NPV) qanday shartda iqtisodiy '
                                         'jihatdan foydali hisoblanadi?',
                                   'ru': 'При каком условии проект считается экономически выгодным по NPV?',
                                   'en': 'Under what condition is a project considered financially viable '
                                         'based on NPV?'},
                 'options_i18n': {'uz': ['NPV > 0',
                                         'NPV < 0',
                                         'SPP > 20 yil',
                                         'Diskont stavkasi 100% bo‘lsa'],
                                  'ru': ['NPV > 0',
                                         'NPV < 0',
                                         'SPP > 20 лет',
                                         'При ставке дисконтирования 100%'],
                                  'en': ['NPV > 0',
                                         'NPV < 0',
                                         'SPP > 20 years',
                                         'When discount rate is 100%']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'NPV > 0 diskontlangan pul oqimlari boshlang‘ich investitsiyadan '
                                            'ortiq ekanini bildiradi.',
                                      'ru': 'NPV > 0 означает, что дисконтированный доход превышает '
                                            'инвестиции.',
                                      'en': 'NPV > 0 means discounted cash inflows exceed the initial '
                                            'investment.'}}]},
 {'order_index': 10,
  'title_i18n': {'uz': '10-dars. Bino energiya toifasi (A–G), energetika pasporti va hisobot tayyorlash',
                 'ru': 'Урок 10. Класс энергоэффективности (A–G), энергопаспорт и отчёт',
                 'en': 'Lesson 10. Building Energy Rating (A–G), Energy Passport & Reporting'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         '**VMQ-690 (2-ilova)** bo‘yicha binoga **A–G energiya samaradorligi toifasini** '
                         'berish, energetika pasporti va yakuniy hisobot tuzilmasini bilish hamda **ISO '
                         '50001** energiya menejmentiga o‘tish yo‘lini tushunish.\n'
                         '\n'
                         '## 10.1. Bino energiya samaradorligi toifasi (A–G)\n'
                         '2024-yil 1-noyabrdan boshlab maydoni **$> 200\\text{ m}^2$** barcha bino va '
                         'inshootlar uchun **VMQ-690 (2-ilova)** asosida A–G toifalash joriy etilgan. Toifa '
                         'haqiqiy iste’mol ($E_{\\text{fakt}}$) ning SHNQ 2.01.18-24 etalonidan '
                         '($E_{\\text{etalon}}$) foiz og‘ishi ($\\delta$) bo‘yicha aniqlanadi:\n'
                         '\n'
                         '$$\\delta = \\frac{E_{\\text{fakt}} - E_{\\text{etalon}}}{E_{\\text{etalon}}} '
                         '\\cdot 100\\%$$\n'
                         '\n'
                         '![10.1-rasm. O‘zbekiston Respublikasi VMQ-690 (2-ilova) bo‘yicha bino va '
                         'inshootlarning A–G energiya samaradorligi '
                         'shkalasi](/lessons/audit/dars10_rasm01.png)\n'
                         '\n'
                         '| Toifa | Og‘ish kattaligi ($\\delta$, %) | VMQ-690 (2-ilova) rasmiy tavsiyasi |\n'
                         '|---|---|---|\n'
                         '| **A** | $-40\\%$ dan ko‘proq | Iqtisodiy rag‘batlantirish mumkin bo‘lgan eng '
                         'samarador bino |\n'
                         '| **B** | $-40\\%$ dan $-26\\%$ gacha | Iqtisodiy rag‘batlantirish mumkin bo‘lgan '
                         'energiya samarador bino |\n'
                         '| **C** | $-25\\%$ dan $-11\\%$ gacha | Iqtisodiy rag‘batlantirish mumkin bo‘lgan '
                         'energiya samarador bino |\n'
                         '| **D** | $-10\\%$ dan $+4\\%$ gacha | Normal iste’mol |\n'
                         '| **E** | $+5\\%$ dan $+14\\%$ gacha | Bino va inshootlarda issiqlik '
                         'yo‘qotishlarini kamaytirish zarur |\n'
                         '| **F** | $+15\\%$ dan $+25\\%$ gacha | Bino va inshootlarda issiqlik '
                         'yo‘qotishlarini kamaytirish zarur |\n'
                         '| **G** | $+25\\%$ dan ko‘proq | Bino va inshootlarni mukammal ta’mirlash yoki '
                         'rekonstruksiya qilish talab etiladi |\n'
                         '\n'
                         '## 10.2. Yakuniy hisobot, energetika pasporti va ISO 50001\n'
                         'VMQ-690 ning **58-bandi**ga ko‘ra, hisobot va energetika pasporti **Maxsus '
                         'elektron platformada** (korxonalar uchun «Energonazorat» da) ro‘yxatdan '
                         'o‘tkazilmaguncha energiya auditi yakunlangan hisoblanmaydi. Sifatli hisobot **6 '
                         'bo‘lim**dan iborat: (1) Boshqaruv xulosasi; (2) Obyekt tavsifi va 3–5 yillik '
                         'balans; (3) Instrumental tekshiruv bayonnomalari; (4) Muhandislik tizimlari '
                         'tahlili; (5) ECM rejasi va SPP/NPV; (6) Energetika pasporti va A–G sinfi. Auditdan '
                         'so‘ng uzluksiz monitoring uchun **ISO 50001 (PDCA — Plan-Do-Check-Act)** tizimiga '
                         'o‘tiladi.\n'
                         '\n'
                         '## 10.3. Amaliy masalalar\n'
                         '\n'
                         '> **10.1-amaliy masala. Binoning VMQ-690 energiya toifasini aniqlash**\n'
                         '> **Sharti:** Talabalar turar joyining (TTJ) haqiqiy solishtirma iste’moli '
                         '$E_{\\text{fakt}} = 212\\text{ '
                         'kVt}\\cdot\\text{soat}/(\\text{m}^2\\cdot\\text{yil})$, SHNQ 2.01.18-24 etaloni '
                         '$E_{\\text{etalon}} = 160\\text{ '
                         'kVt}\\cdot\\text{soat}/(\\text{m}^2\\cdot\\text{yil})$. (1) Hozirgi toifa? (2) ECM '
                         'dan keyin $132\\text{ kVt}\\cdot\\text{soat}/(\\text{m}^2\\cdot\\text{yil})$ ga '
                         'tushsa yangi toifa?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Hozirgi holat: $\\delta_1 = (212 - 160) / 160 \\times 100\\% = '
                         '\\mathbf{+32{,}5\\% \\rightarrow \\text{«G» toifa}}$ (mukammal ta’mir zarur).\n'
                         '> 2. ECM dan keyin: $\\delta_2 = (132 - 160) / 160 \\times 100\\% = '
                         '\\mathbf{-17{,}5\\% \\rightarrow \\text{«C» toifa}}$ (energiya samarador bino!).\n'
                         '\n'
                         '> **10.2-amaliy masala. Yakuniy audit xulosasi uchun jami tejash paketini '
                         'yig‘ish**\n'
                         '> **Sharti:** 3 ta tadbir: (1) LED — $13\\text{ mln}$, tejam $11\\text{ mln/yil}$; '
                         '(2) Quvur izolyatsiyasi — $12\\text{ mln}$, tejam $8\\text{ mln/yil}$; (3) Ob-havo '
                         'avtomatikasi — $25\\text{ mln}$, tejam $16\\text{ mln/yil}$. Umumiy SPP?\n'
                         '>\n'
                         '> **Yechish:** Jami investitsiya $50\\text{ mln so‘m}$, yillik tejam $35\\text{ '
                         'mln so‘m/yil}$, umumiy $\\text{SPP} = 50 / 35 = \\mathbf{1{,}43\\text{ yil (17 '
                         'oy)}}$!\n'
                         '\n'
                         '## 10-dars bo‘yicha xulosa\n'
                         '- VMQ-690 toifalari (**A–G**) haqiqiy iste’molning SHNQ 2.01.18 etalonidan foiz '
                         'og‘ishi ($\\delta\\%$) bo‘yicha beriladi.\n'
                         '- Hisobot va energetika pasporti Maxsus elektron platformada ro‘yxatdan '
                         'o‘tkazilgach qonuniy kuchga kiradi.\n'
                         '- Doimiy nazorat uchun **ISO 50001 (PDCA)** tizimiga o‘tiladi.',
                   'ru': '## Цель урока\n'
                         'Освоить присвоение класса энергоэффективности **A–G** по **ПКМ-690 (Прил. 2)**, '
                         'структуру энергопаспорта и переход к **ISO 50001 (PDCA)**.\n'
                         '\n'
                         '$$\\delta = \\frac{E_{\\text{факт}} - E_{\\text{эталон}}}{E_{\\text{эталон}}} '
                         '\\cdot 100\\%$$\n'
                         '\n'
                         '![Рис. 10.1. Шкала энергоэффективности зданий A–G по '
                         'ПКМ-690](/lessons/audit/dars10_rasm01.png)\n'
                         '\n'
                         '> **Задача 10.1:** Общежитие $212$ при эталоне $160\\text{ '
                         'кВт}\\cdot\\text{ч}/(\\text{м}^2\\cdot\\text{год})$: $\\delta_1 = +32{,}5\\%$ '
                         '(класс **G**) $\\rightarrow$ после ECM $132$: $\\delta_2 = -17{,}5\\%$ (класс '
                         '**C**).',
                   'en': '## Lesson Objective\n'
                         'Assign **A–G building energy classes** under **CM-690 (Annex 2)**, prepare an '
                         'official energy passport, and transition to continuous **ISO 50001 (PDCA)** energy '
                         'management.\n'
                         '\n'
                         '$$\\delta = \\frac{E_{\\text{actual}} - '
                         'E_{\\text{benchmark}}}{E_{\\text{benchmark}}} \\cdot 100\\%$$\n'
                         '\n'
                         '![Figure 10.1. Uzbekistan CM-690 A–G building energy efficiency '
                         'scale](/lessons/audit/dars10_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 10.1:** A dormitory at $212$ vs $160\\text{ '
                         'kWh/(m}^2\\cdot\\text{yr)}$ benchmark is **Class G** ($+32.5\\%$); after ECMs '
                         '($132$), it upgrades to **Class C** ($-17.5\\%$).'},
  'formulas': [{'symbol': 'δ',
                'expression': 'δ = (E_fakt − E_etalon) / E_etalon · 100%',
                'unit': '%',
                'description_i18n': {'uz': 'VMQ-690 bo‘yicha bino energiya iste’moli og‘ish indeksi (A–G)',
                                     'ru': 'Отклонение удельного потребления здания (A–G)',
                                     'en': 'Building energy deviation index (A–G)'}}],
  'quiz_data': [{'id': 'aud-10-1',
                 'question_i18n': {'uz': 'TTJ binosida E_fakt = 212 va SHNQ etaloni E_etalon = 160 '
                                         'kVt·soat/(m²·yil) bo‘lsa, og‘ish (δ) va VMQ-690 toifasi qaysi?',
                                   'ru': 'При E_факт=212 и E_эталон=160 кВт·ч/(м²·год), каково отклонение δ '
                                         'и класс по ПКМ-690?',
                                   'en': 'If E_actual = 212 and E_ref = 160 kWh/(m²·yr), what are δ and the '
                                         'VMQ-690 rating class?'},
                 'options_i18n': {'uz': ['δ = +32,5% → «G» toifa (mukammal ta’mir zarur)',
                                         'δ = −17,5% → «C» toifa',
                                         'δ = +2,0% → «D» toifa',
                                         'δ = −45% → «A» toifa'],
                                  'ru': ['δ = +32,5% → класс «G» (нужен капремонт)',
                                         'δ = −17,5% → класс «C»',
                                         'δ = +2,0% → класс «D»',
                                         'δ = −45% → класс «A»'],
                                  'en': ["δ = +32.5% → Class 'G' (major retrofit required)",
                                         "δ = −17.5% → Class 'C'",
                                         "δ = +2.0% → Class 'D'",
                                         "δ = −45% → Class 'A'"]},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '(212 − 160)/160 × 100% = +32,5% > +25% → «G» toifa.',
                                      'ru': '(212 − 160)/160 × 100% = +32,5% > +25% → класс G.',
                                      'en': '(212 − 160)/160 × 100% = +32.5% > +25% → Class G.'}},
                {'id': 'aud-10-2',
                 'question_i18n': {'uz': 'Og‘ish kattaligi δ = −15% bo‘lgan bino VMQ-690 (2-ilova) bo‘yicha '
                                         'qaysi energiya toifasiga kiradi?',
                                   'ru': 'К какому классу ПКМ-690 относится здание с отклонением δ = −15%?',
                                   'en': 'Which VMQ-690 energy class corresponds to a deviation of δ = '
                                         '−15%?'},
                 'options_i18n': {'uz': ['«C» toifa (−25% dan −11% gacha)',
                                         '«A» toifa (−40% dan ko‘proq)',
                                         '«D» toifa (−10% dan +4% gacha)',
                                         '«E» toifa (+5% dan +14% gacha)'],
                                  'ru': ['Класс «C» (от −25% до −11%)',
                                         'Класс «A» (менее −40%)',
                                         'Класс «D» (от −10% до +4%)',
                                         'Класс «E» (от +5% до +14%)'],
                                  'en': ["Class 'C' (−25% to −11%)",
                                         "Class 'A' (below −40%)",
                                         "Class 'D' (−10% to +4%)",
                                         "Class 'E' (+5% to +14%)"]},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': '−15% ko‘rsatkichi −25% dan −11% gacha bo‘lgan «C» toifaga '
                                            'tushadi.',
                                      'ru': '−15% попадает в диапазон класса C (от −25% до −11%).',
                                      'en': '−15% falls within Class C (−25% to −11%).'}},
                {'id': 'aud-10-3',
                 'question_i18n': {'uz': 'VMQ-690 ning 58-bandiga ko‘ra energiya auditi qachon rasman '
                                         'yakunlangan hisoblanadi?',
                                   'ru': 'Когда энергоаудит считается официально завершённым согласно п. 58 '
                                         'ПКМ-690?',
                                   'en': 'Under Clause 58 of VMQ-690, when is an energy audit officially '
                                         'considered complete?'},
                 'options_i18n': {'uz': ['Hisobot va energetika pasporti Maxsus elektron platformada '
                                         '(«Energonazorat») ro‘yxatdan o‘tkazilgach',
                                         'Teplovizor suratlari olingan zahoti',
                                         'Shartnoma imzolangan kuni',
                                         'Qog‘ozda chop etilgach, platformasiz'],
                                  'ru': ['После регистрации отчёта и энергопаспорта на Специальной '
                                         'электронной платформе',
                                         'Сразу после тепловизионной съёмки',
                                         'В день подписания договора',
                                         'После распечатки на бумаге без регистрации'],
                                  'en': ['Once the report and Energy Passport are registered on the official '
                                         'electronic platform',
                                         'Immediately after thermal imaging',
                                         'On the day the contract is signed',
                                         'Once printed on paper without registration']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Elektron platformada ro‘yxatdan o‘tkazilmaguncha energiya '
                                            'auditi yakunlangan hisoblanmaydi.',
                                      'ru': 'Без регистрации на электронной платформе аудит не считается '
                                            'завершённым.',
                                      'en': 'Without registration on the electronic platform, the audit is '
                                            'not legally complete.'}},
                {'id': 'aud-10-4',
                 'question_i18n': {'uz': 'Energiya auditi bilan ISO 50001 energiya menejmenti tizimi '
                                         'o‘rtasidagi asosiy farq nimada?',
                                   'ru': 'В чём главное отличие энергоаудита от системы энергоменеджмента '
                                         'ISO 50001?',
                                   'en': 'What is the primary difference between an energy audit and an ISO '
                                         '50001 energy management system?'},
                 'options_i18n': {'uz': ['Audit bir martalik diagnostika, ISO 50001 esa PDCA sikli asosida '
                                         'doimiy boshqaruv tizimidir',
                                         'ISO 50001 faqat xususiy uylar uchun',
                                         'Auditda o‘lchov qilinmaydi, ISO 50001 da qilinadi',
                                         'Ularning farqi yo‘q'],
                                  'ru': ['Аудит — разовая диагностика, а ISO 50001 — непрерывная система '
                                         'управления по циклу PDCA',
                                         'ISO 50001 только для частных домов',
                                         'При аудите нет измерений',
                                         'Разницы нет'],
                                  'en': ['An audit is a one-time diagnostic snapshot, whereas ISO 50001 is '
                                         'continuous PDCA management',
                                         'ISO 50001 applies only to houses',
                                         'Audits involve no measurements',
                                         'There is no difference']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Audit bazaviy chiziq va EnPI beradi, ISO 50001 esa natijani '
                                            'yillar davomida PDCA orqali saqlaydi.',
                                      'ru': 'Аудит даёт базовую линию, а ISO 50001 поддерживает улучшения '
                                            'через PDCA.',
                                      'en': 'The audit establishes baseline/EnPIs, while ISO 50001 sustains '
                                            'gains via PDCA.'}},
                {'id': 'aud-10-5',
                 'question_i18n': {'uz': 'Yakuniy ECM paketida jami investitsiya 50 mln so‘m, jami yillik '
                                         'tejam 35 mln so‘m/yil bo‘lsa, paketning umumiy SPP muddati qancha?',
                                   'ru': 'Инвестиции в пакет ECM — 50 млн сум, годовая экономия — 35 млн '
                                         'сум/год. Каков общий SPP?',
                                   'en': 'If a combined ECM package costs 50M UZS and saves 35M UZS/yr, what '
                                         'is the package SPP?'},
                 'options_i18n': {'uz': ['1,43 yil (17 oy)', '0,70 yil (8 oy)', '3,50 yil', '5,00 yil'],
                                  'ru': ['1,43 года (17 мес.)',
                                         '0,70 года (8 мес.)',
                                         '3,50 года',
                                         '5,00 лет'],
                                  'en': ['1.43 years (17 months)',
                                         '0.70 years (8 months)',
                                         '3.50 years',
                                         '5.00 years']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'SPP = 50 / 35 = 1,43 yil (taxminan 17 oy).',
                                      'ru': 'SPP = 50 / 35 = 1,43 года (17 месяцев).',
                                      'en': 'SPP = 50 / 35 = 1.43 years (~17 months).'}}]}]


AUDIT_FINAL_EXAM: list[dict[str, Any]] = [
    _q(
        "aud-ex-1",
        "Yiliga 2 400 000 kVt·soat elektr (×0,1228 t.sh.yo./ming kVt·soat) va 180 000 m³ gaz (×1,15 t.sh.yo./ming m³) sarflaydigan korxona VMQ-690 bo‘yicha majburiy auditga tushadimi?",
        "Попадает ли предприятие (2,4 млн кВт·ч и 180 тыс. м³ газа) под обязательный аудит ПКМ-690?",
        "Does a plant using 2,400,000 kWh electricity and 180,000 m³ gas fall under mandatory VMQ-690 auditing?",
        ["Ha, jami 501,7 t.sh.yo. ≥ 500 t.sh.yo. chegarasidan oshgan", "Yo‘q, 294,7 t.sh.yo. < 500", "Yo‘q, faqat gaz hisoblanadi", "Faqat maydoni 200 m² dan katta bo‘lsa"],
        ["Да, итого 501,7 т.у.т. ≥ 500 т.у.т.", "Нет, 294,7 т.у.т. < 500", "Нет, учитывается только газ", "Только если площадь > 200 м²"],
        ["Yes, total is 501.7 tce ≥ 500 tce threshold", "No, 294.7 tce < 500", "No, only gas counts", "Only if floor area > 200 m²"],
        0,
        "294,7 + 207,0 = 501,7 t.sh.yo. > 500 t.sh.yo. — majburiy audit shart.",
        "294,7 + 207,0 = 501,7 т.у.т. > 500 т.у.т.",
        "294.7 + 207.0 = 501.7 tce > 500 tce mandatory threshold.",
        lesson_order=1,
    ),
    _q(
        "aud-ex-2",
        "VMQ-690 va VMQ-673 bo‘yicha 242 m² yakka tartibdagi uy va 1 850 m² yangi MKD uchun audit tartibi qanday farqlanadi?",
        "Чем отличается порядок аудита для частного дома 242 м² и нового МКД 1 850 м² по ПКМ-690 и ПКМ-673?",
        "How do audit rules differ for a 242 m² private house vs. a 1,850 m² new apartment block under VMQ-690/673?",
        [
            "Yakka uy ixtiyoriy (VMQ-673 bilan 100% subsidiya); 1 850 m² MKD uchun A–G pasport majburiy",
            "Har ikkisi ham majburiy va subsidiyasiz",
            "Har ikkisi ham faqat ixtiyoriy",
            "MKD ga 100% subsidiya beriladi, yakka uyga yo‘q",
        ],
        [
            "Частный дом — добровольно (100% субсидия ПКМ-673); МКД 1 850 м² — обязательно",
            "Оба обязательны без субсидий",
            "Оба только добровольны",
            "Субсидия только для МКД",
        ],
        [
            "Private house is voluntary (100% VMQ-673 subsidy); 1,850 m² apartment block requires mandatory A–G Passport",
            "Both mandatory with no subsidy",
            "Both voluntary only",
            "Subsidy applies only to apartment blocks",
        ],
        0,
        "Yakka tartibdagi uy ixtiyoriy va 100% subsidiyali; 200 m² dan katta MKD uchun A–G toifalash majburiy.",
        "Частный дом — добровольно с субсидией 100%; новый МКД >200 м² — обязательно.",
        "Private houses are voluntary with 100% subsidy; new >200 m² apartment buildings are mandatory.",
        lesson_order=1,
    ),
    _q(
        "aud-ex-3",
        "242 m² uy yiliga 8 878 kVt·soat elektr va 4 200 m³ tabiiy gaz (9,239 kVt·soat/m³) sarflasa, uning EUI ko‘rsatkichi qancha?",
        "Дом 242 м² потребляет 8 878 кВт·ч и 4 200 м³ газа. Каков его удельный расход EUI?",
        "A 242 m² home uses 8,878 kWh electricity and 4,200 m³ gas (9.239 kWh/m³). What is its EUI?",
        ["197,0 kVt·soat/(m²·yil)", "36,7 kVt·soat/(m²·yil)", "160,3 kVt·soat/(m²·yil)", "310,5 kVt·soat/(m²·yil)"],
        ["197,0 кВт·ч/(м²·год)", "36,7 кВт·ч/(м²·год)", "160,3 кВт·ч/(м²·год)", "310,5 кВт·ч/(м²·год)"],
        ["197.0 kWh/(m²·yr)", "36.7 kWh/(m²·yr)", "160.3 kWh/(m²·yr)", "310.5 kWh/(m²·yr)"],
        0,
        "E_jami = 8 878 + 4 200×9,239 = 47 682 kVt·soat; EUI = 47 682 / 242 = 197,0 kVt·soat/(m²·yil).",
        "E_общ = 47 682 кВт·ч; EUI = 47 682 / 242 = 197,0 кВт·ч/(м²·год).",
        "Total = 47,682 kWh; EUI = 47,682 / 242 = 197.0 kWh/(m²·yr).",
        lesson_order=2,
    ),
    _q(
        "aud-ex-4",
        "8 878 kVt·soat elektr (0,577 kg/kVt·s) va 4 200 m³ gaz (1,96 kg/m³) iste’mol qiluvchi uyning yillik CO₂ tashlamasi qancha?",
        "Каковы годовые выбросы CO₂ дома с потреблением 8 878 кВт·ч и 4 200 м³ газа?",
        "What are the annual CO₂ emissions of a house using 8,878 kWh electricity and 4,200 m³ gas?",
        ["13,35 tonna CO₂/yil", "5,12 tonna CO₂/yil", "8,23 tonna CO₂/yil", "26,70 tonna CO₂/yil"],
        ["13,35 т CO₂/год", "5,12 т CO₂/год", "8,23 т CO₂/год", "26,70 т CO₂/год"],
        ["13.35 t CO₂/yr", "5.12 t CO₂/yr", "8.23 t CO₂/yr", "26.70 t CO₂/yr"],
        0,
        "Elektr: 5,12 t + Gaz: 8,23 t = 13,35 tonna CO₂/yil.",
        "Электричество 5,12 т + газ 8,23 т = 13,35 т CO₂/год.",
        "Electricity 5.12 t + gas 8.23 t = 13.35 t CO₂/yr.",
        lesson_order=2,
    ),
    _q(
        "aud-ex-5",
        "Energiya auditida ikki xil yilning isitish sarfini adolatli taqqoslash uchun qaysi normalizatsiya usuli qo‘llaniladi?",
        "Какой метод нормализации применяется для корректного сравнения расхода на отопление разных лет?",
        "Which normalization method enables fair year-to-year comparison of space heating consumption?",
        ["Isitish davri daraja-sutkalari (HDD / GSOP) nisbati bo‘yicha", "Faqat elektr tarifiga bo‘lish", "Oylar soniga ko‘paytirish", "Normalizatsiya shart emas"],
        ["По отношению градусо-суток отопительного периода (HDD / ГСОП)", "Деление на тариф", "Умножение на число месяцев", "Нормализация не нужна"],
        ["Scaling by the ratio of standard to actual heating degree-days (HDD / GSOP)", "Dividing by electricity tariff", "Multiplying by months", "No normalization needed"],
        0,
        "E_norm = E_fakt × (HDD_me’yor / HDD_fakt) ob-havo farqini yo‘qotadi.",
        "E_норм = E_факт × (HDD_норм / HDD_факт) устраняет влияние погоды.",
        "E_norm = E_actual × (HDD_std / HDD_actual) removes weather bias.",
        lesson_order=3,
    ),
    _q(
        "aud-ex-6",
        "Qozonxonada izolyatsiyasiz 12 m² po‘lat quvur sirti 78 °C (xona 18 °C, α = 11 Vt/(m²·K)). Izolyatsiyadan keyin sirt 28 °C ga tushsa, soatiga qancha quvvat tejaladi?",
        "Поверхность трубы 12 м² (78 °C, комната 18 °C, α=11) после изоляции остыла до 28 °C. Какова экономия мощности?",
        "A bare 12 m² boiler pipe at 78 °C (room 18 °C, α=11 W/m²K) drops to 28 °C after insulation. How much heat power is saved?",
        ["6,60 kVt", "7,92 kVt", "1,32 kVt", "3,30 kVt"],
        ["6,60 кВт", "7,92 кВт", "1,32 кВт", "3,30 кВт"],
        ["6.60 kW", "7.92 kW", "1.32 kW", "3.30 kW"],
        0,
        "Q₁ = 11×12×60 = 7,92 kVt; Q₂ = 11×12×10 = 1,32 kVt; tejam = 6,60 kVt.",
        "Q₁ = 7,92 кВт; Q₂ = 1,32 кВт; экономия = 6,60 кВт.",
        "Q₁ = 7.92 kW; Q₂ = 1.32 kW; savings = 6.60 kW.",
        lesson_order=4,
    ),
    _q(
        "aud-ex-7",
        "Quyosh nuri tushib turgan tashqi devorni yozda tush paytida teplovizorda tekshirish nima uchun xato natija beradi?",
        "Почему тепловизионная съёмка освещённой солнцем стены летом днём даёт ложный результат?",
        "Why does daytime summer thermography of a sunlit exterior wall produce false results?",
        [
            "ΔT < 10 °C va quyosh devorni qizdirib, haqiqiy issiqlik oqimini yashirib yuboradi",
            "Teplovizor faqat qorong‘ida ishlaydi",
            "Yozda g‘isht λ si 0 ga tushadi",
            "Shamol tezligi doim 0 bo‘ladi",
        ],
        [
            "ΔT < 10 °C, а солнце нагревает стену и маскирует реальные теплопотери",
            "Тепловизор работает только в темноте",
            "Летом λ кирпича равна 0",
            "Ветер всегда равен 0",
        ],
        [
            "ΔT < 10 °C and solar heating masks true conductive heat flow",
            "Thermal cameras only work in darkness",
            "Brick λ drops to 0 in summer",
            "Wind is always zero",
        ],
        0,
        "Teplovizion tekshiruv ΔT ≥ 10–15 °C da, quyosh tushmagan va shamolsiz (<5 m/s) sharoitda o‘tkaziladi.",
        "Для съёмки нужны ΔT ≥ 10–15 °C, отсутствие солнца и слабый ветер.",
        "Valid thermography requires ΔT ≥ 10–15 °C, no direct sun, and low wind.",
        lesson_order=4,
    ),
    _q(
        "aud-ex-8",
        "SHNQ 2.01.04-18/25 bo‘yicha zamonaviy issiqlik izolyatsiya materiallari uchun λ chegarasi qancha?",
        "Каково требование к теплопроводности λ современных утеплителей по ШНК 2.01.04-18/25?",
        "What maximum thermal conductivity λ is required for modern insulation under ShNQ 2.01.04-18/25?",
        ["λ ≤ 0,06 Vt/(m·K)", "λ ≥ 1,70 Vt/(m·K)", "λ ≤ 0,70 Vt/(m·K)", "λ ≥ 0,50 Vt/(m·K)"],
        ["λ ≤ 0,06 Вт/(м·К)", "λ ≥ 1,70 Вт/(м·К)", "λ ≤ 0,70 Вт/(м·К)", "λ ≥ 0,50 Вт/(м·К)"],
        ["λ ≤ 0.06 W/(m·K)", "λ ≥ 1.70 W/(m·K)", "λ ≤ 0.70 W/(m·K)", "λ ≥ 0.50 W/(m·K)"],
        0,
        "SHNQ 2.01.04 bo‘yicha zamonaviy izolyatsiya materiallari λ ≤ 0,06 Vt/(m·K) bo‘lishi talab etiladi.",
        "ШНК 2.01.04 требует λ ≤ 0,06 Вт/(м·К) для современных утеплителей.",
        "ShNQ 2.01.04 specifies λ ≤ 0.06 W/(m·K) for modern thermal insulation.",
        lesson_order=5,
    ),
    _q(
        "aud-ex-9",
        "Nima uchun bir xil loyihadagi bino Nukusda Termizga qaraganda 2 baravardan ko‘proq isitish energiyasi sarflaydi?",
        "Почему одинаковое здание в Нукусе тратит на отопление более чем в 2 раза больше энергии, чем в Термезе?",
        "Why does an identical building consume over twice as much heating energy in Nukus as in Termez?",
        [
            "Nukusda GSOP = 3 334, Termizda esa 1 459 °C·sutka (2,28 baravar farq)",
            "Nukusda elektr tarifi qimmatroq",
            "Termizda derazalar yo‘q",
            "Nukusda qozon FIKi 20%",
        ],
        [
            "В Нукусе ГСОП = 3 334, а в Термезе 1 459 °С·сут (разница в 2,28 раза)",
            "В Нукусе дороже электроэнергия",
            "В Термезе нет окон",
            "В Нукусе КПД котлов 20%",
        ],
        [
            "Nukus has GSOP = 3,334 vs. Termez's 1,459 °C·days (a 2.28× climate difference)",
            "Electricity is pricier in Nukus",
            "Termez buildings have no windows",
            "Nukus boilers have 20% efficiency",
        ],
        0,
        "Yillik isitish sarfi GSOP ga to‘g‘ri proporsional: 3 334 / 1 459 ≈ 2,28 baravar.",
        "Годовые теплопотери прямо пропорциональны ГСОП: 3 334 / 1 459 ≈ 2,28 раза.",
        "Annual heating load scales with GSOP: 3,334 / 1,459 ≈ 2.28×.",
        lesson_order=6,
    ),
    _q(
        "aud-ex-10",
        "15 kVt li nasos yiliga 3 500 soat ishlaydi. VFD bilan tezlik 80% ga tushirilib quvvat ~8,1 kVt bo‘lsa, yillik elektr tejami qancha?",
        "Насос 15 кВт работает 3 500 ч/год. С ЧРП на 80% скорости мощность ~8,1 кВт. Какова годовая экономия?",
        "A 15 kW pump runs 3,500 h/yr. With a VFD at 80% speed (~8.1 kW), what is the annual electricity savings?",
        ["24 150 kVt·soat/yil", "52 500 kVt·soat/yil", "10 500 kVt·soat/yil", "6 900 kVt·soat/yil"],
        ["24 150 кВт·ч/год", "52 500 кВт·ч/год", "10 500 кВт·ч/год", "6 900 кВт·ч/год"],
        ["24,150 kWh/yr", "52,500 kWh/yr", "10,500 kWh/yr", "6,900 kWh/yr"],
        0,
        "(15 − 8,1) × 3 500 = 6,9 × 3 500 = 24 150 kVt·soat/yil.",
        "(15 − 8,1) × 3 500 = 24 150 кВт·ч/год.",
        "(15 − 8.1) × 3,500 = 24,150 kWh/yr.",
        lesson_order=7,
    ),
    _q(
        "aud-ex-11",
        "Bino isitish ehtiyoji 120 000 kVt·soat/yil. Eski qozon (FIK 0,78) kondensatsion qozonga (FIK 0,95) almashtirilsa, yiliga qancha gaz tejaladi?",
        "Потребность в тепле 120 000 кВт·ч/год. Замена котла с КПД 0,78 на 0,95. Сколько газа сэкономится?",
        "For 120,000 kWh/yr heating demand, upgrading from a 78% boiler to a 95% condensing boiler saves how much gas?",
        ["2 980 m³/yil (17,9%)", "13 672 m³/yil", "16 652 m³/yil", "850 m³/yil"],
        ["2 980 м³/год (17,9%)", "13 672 м³/год", "16 652 м³/год", "850 м³/год"],
        ["2,980 m³/yr (17.9%)", "13,672 m³/yr", "16,652 m³/yr", "850 m³/yr"],
        0,
        "V₁ = 16 652 m³, V₂ = 13 672 m³ → tejam 2 980 m³/yil (17,9%).",
        "V₁ = 16 652 м³, V₂ = 13 672 м³ → экономия 2 980 м³/год.",
        "V₁ = 16,652 m³, V₂ = 13,672 m³ → savings = 2,980 m³/yr.",
        lesson_order=8,
    ),
    _q(
        "aud-ex-12",
        "Isitish tizimida ob-havoga bog‘liq avtomatika (pogodozavisimiy regulyator) o‘rnatish odatda necha foiz gaz tejaydi?",
        "Сколько процентов газа обычно экономит погодозависимая автоматика отопления?",
        "How much gas does weather-compensated heating control typically save?",
        ["10–15%", "1–2%", "50–60%", "Tejam bermaydi"],
        ["10–15%", "1–2%", "50–60%", "Не экономит"],
        ["10–15%", "1–2%", "50–60%", "No savings"],
        0,
        "Iliq kunlarda suv haroratini avtomatik pasaytirish ortiqcha qizib ketishni yo‘qotib 10–15% gaz tejaydi.",
        "Снижение температуры подачи в тёплые дни экономит 10–15% газа.",
        "Lowering supply water temperature on mild days prevents overheating and saves 10–15% gas.",
        lesson_order=8,
    ),
    _q(
        "aud-ex-13",
        "I₀ = 12 mln so‘m, 3 yil davomida har yili CF = 6 mln so‘m tejam va r = 15% diskont stavkasida loyihaning NPV qiymati qancha?",
        "При I₀=12 млн, CF=6 млн/год за 3 года и ставке r=15%, чему равен NPV проекта?",
        "With I₀ = 12M UZS, annual savings CF = 6M UZS for 3 years, and r = 15%, what is the project NPV?",
        ["+1,71 mln so‘m (> 0, foydali)", "−1,71 mln so‘m (zararli)", "+6,00 mln so‘m", "0 so‘m"],
        ["+1,71 млн сум (> 0, выгодно)", "−1,71 млн сум (убыточно)", "+6,00 млн сум", "0 сум"],
        ["+1.71M UZS (> 0, viable)", "−1.71M UZS (unviable)", "+6.00M UZS", "0 UZS"],
        0,
        "5,22 + 4,54 + 3,95 − 12,0 = +1,71 mln so‘m (> 0).",
        "5,22 + 4,54 + 3,95 − 12,0 = +1,71 млн сум (> 0).",
        "5.22 + 4.54 + 3.95 − 12.0 = +1.71M UZS (> 0).",
        lesson_order=9,
    ),
    _q(
        "aud-ex-14",
        "Nega auditor avval binoni izolyatsiya qilib, so‘ngra yangi qozon quvvatini tanlashni tavsiya etadi?",
        "Почему аудитор рекомендует сначала утеплить здание, а затем подбирать мощность нового котла?",
        "Why does an auditor recommend insulating the building envelope before sizing a new boiler?",
        [
            "Izolyatsiyadan keyin issiqlik yuki pasayadi, kichikroq va arzonroq qozon optimal rejimda ishlaydi",
            "Qozonni o‘rnatish qiyinroq bo‘lgani uchun",
            "Izolyatsiya qozon FIKini tushiradi",
            "Tartibning ahamiyati yo‘q",
        ],
        [
            "После утепления тепловая нагрузка снижается, и можно купить меньший и более дешёвый котёл",
            "Котёл сложнее монтировать",
            "Утепление снижает КПД котла",
            "Порядок не важен",
        ],
        [
            "Insulation lowers peak heat load, allowing a smaller, cheaper boiler running at higher efficiency",
            "Boilers are harder to install",
            "Insulation lowers boiler efficiency",
            "Order does not matter",
        ],
        0,
        "Tadbirlarning o‘zaro ta’siri tufayli avval yuklama kamaytiriladi, keyin qozon quvvati to‘g‘ri tanlanadi.",
        "Сначала снижают теплопотери, чтобы не переплачивать за избыточную мощность котла.",
        "Reducing envelope losses first prevents oversizing and overpaying for the boiler.",
        lesson_order=9,
    ),
    _q(
        "aud-ex-15",
        "VMQ-690 (2-ilova) bo‘yicha «A» (eng samarador) toifasini olish uchun bino iste’moli SHNQ 2.01.18-24 etalonidan qancha og‘ishi kerak?",
        "Какое отклонение от эталона ШНК 2.01.18-24 требуется для получения класса «A» по ПКМ-690?",
        "What deviation from the ShNQ 2.01.18-24 reference is required for Class 'A' under VMQ-690?",
        ["−40% dan ko‘proq (ya’ni me’yordan kamida 40% tejamkor)", "−10% dan +4% gacha", "+25% dan ko‘proq", "−5% dan −10% gacha"],
        ["Более −40% (экономичнее нормы минимум на 40%)", "От −10% до +4%", "Более +25%", "От −5% до −10%"],
        ["More than −40% (at least 40% below the reference norm)", "−10% to +4%", "Over +25%", "−5% to −10%"],
        0,
        "VMQ-690 shkalasida «A» toifa δ < −40% bo‘lgan eng energiya samarador binolarga beriladi.",
        "Класс «A» присваивается зданиям с δ < −40% от эталона.",
        "Class 'A' is awarded to buildings achieving δ < −40% relative to the reference norm.",
        lesson_order=10,
    ),
]
