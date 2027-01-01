"""Module 3 — Elektr energetikasi (Electrical Power Engineering) authoritative 10-lesson curriculum.

Directly grounded in the user-uploaded handbook:
`Elektr_Energetikasi_10_Dars_Qollanma.pdf` (27 pages, 10 lessons + Appendix).
Sources: NavDKTU «Elektr tarmoqlari va tizimlari» (A. O. Norqulov, F. M. Raximov,
I. B. Tog‘ayev, B. Ramazonov — 2026), Uzbekistan PUE, GOST 32144-2013, IEC 60364 / IEC 61850.

Structure:
- 10 structured lessons (trilingual UZ/RU/EN titles & rich Markdown content).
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


ELECTRICAL_LESSONS: list[dict[str, Any]] = [{'order_index': 1,
  'title_i18n': {'uz': '1-dars. Elektr energetikasi nima? Tizim tuzilmasi va kuchlanish pog‘onalari',
                 'ru': 'Урок 1. Что такое электроэнергетика? Структура системы и классы напряжения',
                 'en': 'Lesson 1. Electrical Power Systems: Structure, Voltage Levels, and Reliability'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Elektr energiyasining stansiyadan xonadongacha bosib o‘tadigan yo‘lini, '
                         'O‘zbekiston standart kuchlanish pog‘onalarini va iste’molchilarning 3 ta '
                         'ishonchlilik toifasini (**PUE**) o‘zlashtirish.\n'
                         '\n'
                         '## 1.1. Elektr energetika tizimining 4 ta bo‘g‘ini\n'
                         '**Elektr energetikasi** — elektr energiyasini ishlab chiqarish, uzoq masofalarga '
                         'uzatish, hududlar bo‘ylab taqsimlash va iste’molchilarga sifatli yetkazib berish '
                         'tizimidir. Elektr energiyasining eng muhim xususiyati — uni katta hajmda omborda '
                         'saqlab bo‘lmaydi: har bir soniyada ishlab chiqarilayotgan quvvat iste’mol '
                         'qilinayotgan quvvatga teng bo‘lishi shart (O‘zbekistonda standart chastota — **50 '
                         'Hz**).\n'
                         '\n'
                         '![1.1-rasm. Elektr energiyasini ishlab chiqarishdan iste’molchigacha yetkazishning '
                         '4 bosqichli zanjiri](/lessons/electrical/dars01_rasm01.png)\n'
                         '\n'
                         '1. **Generatsiya** — IES, GES, QES, ShES ($6\\text{--}24\\text{ kV} \\rightarrow '
                         '220/500\\text{ kV}$).\n'
                         '2. **Magistral uzatish** — yuqori kuchlanishli havo elektr uzatish liniyalari '
                         '($110 / 220 / 500\\text{ kV}$).\n'
                         '3. **Taqsimlash** — nimstansiyalar va transformator punktlari ($35 / 10 / 6 / '
                         '0{,}4\\text{ kV}$).\n'
                         '4. **Iste’molchi** — zavod, bino va xonadonlar ($220/230\\text{ V}$ va '
                         '$380/400\\text{ V}$).\n'
                         '\n'
                         '## 1.2. Nega elektr energiyasi yuqori kuchlanishda uzatiladi?\n'
                         'Bir xil quvvatni ($P = U \\cdot I$) uzoq masofaga uzatishda kuchlanishni ($U$) '
                         '**10 baravar** oshirsak, simdan oqadigan tok ($I$) **10 baravar** kamayadi. '
                         'Simning qizish isrofi esa tokning kvadratiga proporsional bo‘lgani uchun isrof '
                         '**100 baravar** kamayadi:\n'
                         '\n'
                         '$$P = U \\cdot I, \\qquad \\Delta P = I^2 \\cdot R = \\frac{P^2}{U^2} \\cdot R$$\n'
                         '\n'
                         'Shuning uchun stansiyadan chiqqan elektr energiyasi avval kuchaytiruvchi '
                         'transformatorda $220\\text{--}500\\text{ kV}$ ga ko‘tariladi, shaharga kelgach esa '
                         'pasaytiruvchi nimstansiyalarda $110 \\rightarrow 35 \\rightarrow 10 \\rightarrow '
                         '0{,}4\\text{ kV}$ ga tushiriladi.\n'
                         '\n'
                         '| Kuchlanish pog‘onasi | Tarmoq turi | O‘zbekistonda qo‘llanilish sohasi |\n'
                         '|---|---|---|\n'
                         '| **0,23 / 0,4 kV** (230/400 V) | Past kuchlanishli | Xonadonlar, ko‘p qavatli '
                         'uylar, kichik do‘kon va ofislar |\n'
                         '| **6 kV va 10 kV** | O‘rta taqsimlash | Shahar va qishloq tarmoqlari, zavod '
                         'sexlari, kichik FES |\n'
                         '| **35 kV** | Tuman taqsimlash | Tuman nimstansiyalari, yirik nasos stansiyalari, '
                         '1–20 MVt FES |\n'
                         '| **110 kV** | Hududiy uzatish | Shaharlararo va viloyat ichidagi asosiy halqa '
                         'tarmoqlari |\n'
                         '| **220 kV va 500 kV** | Magistral (tizim) | Yirik IES/GES/QES larni respublika va '
                         'qo‘shni davlatlar bilan bog‘lash |\n'
                         '\n'
                         '## 1.3. Iste’molchilarning elektr ta’minoti ishonchlilik toifalari (PUE)\n'
                         'NavDKTU ETT (2026) va **PUE** qoidalariga ko‘ra, barcha elektr iste’molchilari '
                         'elektr uzilib qolganda yetkaziladigan zarar darajasiga qarab **3 ta ishonchlilik '
                         'toifasiga** bo‘linadi:\n'
                         '\n'
                         '- **I toifa (eng mas’uliyatli):** Elektr uzilishi inson hayotiga xavf '
                         'tug‘diradigan yoki katta iqtisodiy/texnologik falokat keltiradigan obyektlar '
                         '(shifoxona jarrohlik bo‘limi, metro, metallurgiya pechi, yong‘in nasosi). Kamida '
                         '**2 ta mustaqil manbadan** (**AVR** — avtomatik zaxira ulagich bilan) '
                         'ta’minlanadi; alohida guruh uchun **3-manba** (UPS/dizel-generator) qo‘yiladi.\n'
                         '- **II toifa:** Elektr uzilishi ommaviy mahsulot yo‘qotilishi yoki ko‘p sonli '
                         'aholining normal faoliyati buzilishiga olib keladigan obyektlar (yirik zavodlar, '
                         'ko‘p qavatli liftli uylar, universitetlar). **2 ta mustaqil manbadan** '
                         'ta’minlanadi (navbatchi xodim zaxiraga o‘tkazguncha qisqa uzilishga ruxsat '
                         'beriladi).\n'
                         '- **III toifa:** Qolgan barcha iste’molchilar (yakka tartibdagi uylar, kichik '
                         'ustaxonalar, omborlar). **1 ta manbadan** ta’minlanadi; ta’mirlash uchun uzilish '
                         'muddati **1 sutkadan (24 soatdan)** oshmasligi kerak.\n'
                         '\n'
                         '![1.2-rasm. PUE ishonchlilik toifalari va O‘zbekiston standart kuchlanish '
                         'pog‘onalari](/lessons/electrical/dars01_rasm02.png)\n'
                         '\n'
                         '## 1.4. Amaliy masalalar\n'
                         '\n'
                         '> **1.1-amaliy masala. Kuchlanishni oshirish tok va isrofni qanchaga '
                         'kamaytiradi?**\n'
                         '> **Sharti:** $10\\text{ MVt}$ aktiv quvvatni ($\\cos\\varphi = 1$) bitta liniya '
                         'orqali (a) $35\\text{ kV}$ da va (b) $110\\text{ kV}$ da uzatishda liniya toklari '
                         'va isroflar nisbati qanday bo‘ladi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. $35\\text{ kV}$ da tok: $I_1 = \\dfrac{P}{\\sqrt{3} \\cdot U_1} = '
                         '\\dfrac{10\\,000}{1{,}732 \\times 35} = 165{,}0\\text{ A}$.\n'
                         '> 2. $110\\text{ kV}$ da tok: $I_2 = \\dfrac{10\\,000}{1{,}732 \\times 110} = '
                         '52{,}5\\text{ A}$ (**3,14 baravar kam!**).\n'
                         '> 3. Isroflar nisbati: $\\dfrac{\\Delta P_1}{\\Delta P_2} = '
                         '\\left(\\dfrac{110}{35}\\right)^2 = (3{,}14)^2 = 9{,}88$ baravar — $110\\text{ '
                         'kV}$ da quvvat isrofi qariyb **10 baravar kam!**\n'
                         '\n'
                         '> **1.2-amaliy masala. Obyektlarning ishonchlilik toifasini belgilash**\n'
                         '> **Sharti:** Tuman shifoxonasi, 9 qavatli liftli turar joy va qishloqdagi kichik '
                         'nonvoyxona uchun PUE bo‘yicha ishonchlilik toifasi va manbalar sonini aniqlang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. **Tuman shifoxonasi:** I toifa (reanimatsiya/operatsiya xonasi uchun 2 '
                         'mustaqil tarmoq + AVR + 3-manba dizel/UPS).\n'
                         '> 2. **9 qavatli liftli uy:** II toifa (2 ta transformatorli TP dan zaxiralangan '
                         'ta’minot; yong‘in nasosi — I toifa).\n'
                         '> 3. **Kichik nonvoyxona:** III toifa (1 ta ta’minot liniyasi yetarli, uzilish '
                         '$\\le 24\\text{ soat}$).\n'
                         '\n'
                         '## 1-dars bo‘yicha xulosa\n'
                         '- Elektr tizimi 4 bo‘g‘indan iborat: **Generatsiya $\\rightarrow$ Magistral '
                         'uzatish $\\rightarrow$ Taqsimlash $\\rightarrow$ Iste’mol** ($50\\text{ Hz}$).\n'
                         '- Kuchlanishni $10\\times$ oshirish tokni $10\\times$ va issiqlik isrofini ($I^2 '
                         'R$) **$100\\times$** kamaytiradi.\n'
                         '- **I va II toifa** iste’molchilar kamida 2 ta mustaqil manbadan, **III toifa** '
                         'esa 1 ta manbadan ta’minlanadi.\n'
                         '\n'
                         '**O‘zini tekshirish savollari:**\n'
                         '1. Nega elektr energiyasini to‘g‘ridan-to‘g‘ri $0{,}4\\text{ kV}$ da uzoq masofaga '
                         'uzatib bo‘lmaydi?\n'
                         '2. I toifa va II toifa iste’molchilar o‘rtasidagi asosiy texnik farq nimada?\n'
                         '3. O‘zbekistonda magistral elektr tarmoqlari qaysi kuchlanish pog‘onalarida '
                         'ishlaydi?',
                   'ru': '## Цель урока\n'
                         'Освоить путь электроэнергии от электростанции до потребителя, стандартные уровни '
                         'напряжения Узбекистана и 3 категории надёжности электроснабжения по **ПУЭ**.\n'
                         '\n'
                         '## 1.1. Четыре звена электроэнергетической системы\n'
                         'Электроэнергия не хранится в промышленных объёмах: генерация и потребление должны '
                         'быть сбалансированы в каждую секунду при частоте **50 Гц**.\n'
                         '\n'
                         '![Рис. 1.1. Четыре звена передачи '
                         'электроэнергии](/lessons/electrical/dars01_rasm01.png)\n'
                         '\n'
                         '## 1.2. Зачем передавать электроэнергию на высоком напряжении?\n'
                         'Повышение напряжения в 10 раз снижает ток в 10 раз, а тепловые потери — в **100 '
                         'раз**:\n'
                         '\n'
                         '$$P = U \\cdot I, \\qquad \\Delta P = I^2 \\cdot R = \\frac{P^2}{U^2} \\cdot R$$\n'
                         '\n'
                         '| Уровень напряжения | Тип сети | Применение в Узбекистане |\n'
                         '|---|---|---|\n'
                         '| 0,23 / 0,4 кВ | Низкое | Жилые дома, квартиры, малый бизнес |\n'
                         '| 6 / 10 кВ | Среднее распределение | Городские и сельские сети, цеха |\n'
                         '| 35 кВ | Районное распределение | Районные ПС, насосные станции, ФЭС 1–20 МВт |\n'
                         '| 110 кВ | Региональное | Основные областные кольцевые сети |\n'
                         '| 220 / 500 кВ | Магистральное | Связь крупных ТЭС/ГЭС/ФЭС и межгосударственные '
                         'ЛЭП |\n'
                         '\n'
                         '## 1.3. Категории надёжности электроснабжения (ПУЭ)\n'
                         '![Рис. 1.2. Категории надёжности ПУЭ и ступени '
                         'напряжения](/lessons/electrical/dars01_rasm02.png)\n'
                         '\n'
                         '- **I категория:** 2 независимых источника + АВР (для особой группы — 3-й источник '
                         'ИБП/ДГУ).\n'
                         '- **II категория:** 2 независимых источника (допустим перерыв на время '
                         'переключения дежурным персоналом).\n'
                         '- **III категория:** 1 источник, допустимый перерыв на ремонт $\\le 24\\text{ '
                         'ч}$.\n'
                         '\n'
                         '> **Практическая задача 1.1:** Передача $10\\text{ МВт}$ при $\\cos\\varphi = 1$ '
                         'на $35\\text{ кВ}$ ($I_1 = 165{,}0\\text{ А}$) против $110\\text{ кВ}$ ($I_2 = '
                         '52{,}5\\text{ А}$): потери снижаются в $(110/35)^2 = 9{,}88$ раза!',
                   'en': '## Lesson Objective\n'
                         'Master the four-stage electric power chain from generation to consumer, '
                         "Uzbekistan's standard voltage levels, and the three PUE reliability categories.\n"
                         '\n'
                         '## 1.1. Four Links of the Electric Power System\n'
                         'Electric power must balance generation and load every second at **50 Hz**: '
                         '**Generation $\\rightarrow$ Transmission ($110/220/500\\text{ kV}$) $\\rightarrow$ '
                         'Distribution ($35/10/6/0.4\\text{ kV}$) $\\rightarrow$ Consumers ($230/400\\text{ '
                         'V}$)**.\n'
                         '\n'
                         '![Figure 1.1. Four-stage electric power delivery '
                         'chain](/lessons/electrical/dars01_rasm01.png)\n'
                         '\n'
                         '## 1.2. Why High-Voltage Transmission?\n'
                         'Increasing voltage $10\\times$ cuts current $10\\times$ and $I^2 R$ line losses '
                         '**$100\\times$**:\n'
                         '\n'
                         '$$P = U \\cdot I, \\qquad \\Delta P = I^2 \\cdot R = \\frac{P^2}{U^2} \\cdot R$$\n'
                         '\n'
                         '![Figure 1.2. PUE reliability categories and standard voltage '
                         'levels](/lessons/electrical/dars01_rasm02.png)\n'
                         '\n'
                         '- **Category I:** Hospitals, metros, fire pumps — 2 independent feeds + ATS (plus '
                         '3rd UPS/diesel for critical group).\n'
                         '- **Category II:** Factories, high-rise buildings, universities — 2 independent '
                         'feeds.\n'
                         '- **Category III:** Detached homes, small workshops — 1 feed, repair outage $\\le '
                         '24\\text{ h}$.\n'
                         '\n'
                         '> **Worked Example 1.1:** Transmitting $10\\text{ MW}$ ($\\cos\\varphi = 1$) at '
                         '$110\\text{ kV}$ ($52.5\\text{ A}$) vs $35\\text{ kV}$ ($165.0\\text{ A}$) cuts '
                         '$I^2 R$ losses by $(110/35)^2 = 9.88\\times$.'},
  'quiz_data': [{'id': 'e1_q1',
                 'question_i18n': {'uz': 'Bir xil quvvatni uzatishda tarmoq kuchlanishini 10 baravar '
                                         'oshirsak, liniyadagi qizish isrofi (ΔP = I²·R) necha baravar '
                                         'kamayadi?',
                                   'ru': 'Во сколько раз снизятся потери нагрева в линии (ΔP = I²·R) при '
                                         'повышении напряжения в 10 раз для той же мощности?',
                                   'en': 'By what factor do resistive line losses (ΔP = I²·R) drop if '
                                         'transmission voltage is increased 10× for the same power?'},
                 'options_i18n': {'uz': ['10 baravar', '20 baravar', '50 baravar', '100 baravar'],
                                  'ru': ['В 10 раз', 'В 20 раз', 'В 50 раз', 'В 100 раз'],
                                  'en': ['10×', '20×', '50×', '100×']},
                 'correct_index': 3,
                 'explanation_i18n': {'uz': 'Tok 10 baravar kamayadi, isrof esa tok kvadratiga proporsional '
                                            'bo‘lgani uchun 10² = 100 baravar kamayadi.',
                                      'ru': 'Ток уменьшается в 10 раз, а потери пропорциональны квадрату '
                                            'тока — снижение в 10² = 100 раз.',
                                      'en': 'Current drops 10×, and since losses scale with I², losses fall '
                                            'by 10² = 100×.'}},
                {'id': 'e1_q2',
                 'question_i18n': {'uz': 'O‘zbekistonda magistral (tizimlararo) elektr tarmoqlari qaysi '
                                         'kuchlanish pog‘onalarida ishlaydi?',
                                   'ru': 'На каких классах напряжения работают магистральные '
                                         '(системообразующие) сети Узбекистана?',
                                   'en': 'Which voltage levels are used for backbone transmission grids in '
                                         'Uzbekistan?'},
                 'options_i18n': {'uz': ['0,4 kV va 6 kV',
                                         '10 kV va 35 kV',
                                         '220 kV va 500 kV',
                                         'Faqat 35 kV'],
                                  'ru': ['0,4 кВ и 6 кВ', '10 кВ и 35 кВ', '220 кВ и 500 кВ', 'Только 35 кВ'],
                                  'en': ['0.4 kV and 6 kV',
                                         '10 kV and 35 kV',
                                         '220 kV and 500 kV',
                                         '35 kV only']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': '220 kV va 500 kV magistral tarmoqlar yirik IES/GES/QES larni '
                                            'respublika va qo‘shni davlatlar bilan bog‘laydi.',
                                      'ru': 'Магистральные сети 220 кВ и 500 кВ связывают крупные '
                                            'электростанции и энергосистемы.',
                                      'en': "220 kV and 500 kV form Uzbekistan's backbone transmission "
                                            'network.'}},
                {'id': 'e1_q3',
                 'question_i18n': {'uz': 'PUE bo‘yicha shifoxona jarrohlik/reanimatsiya bo‘limi qaysi '
                                         'ishonchlilik toifasiga kiradi?',
                                   'ru': 'К какой категории надёжности по ПУЭ относится '
                                         'хирургическое/реанимационное отделение больницы?',
                                   'en': 'Which PUE reliability category applies to a hospital operating '
                                         'room / ICU?'},
                 'options_i18n': {'uz': ['I toifa (2 mustaqil manba + AVR + 3-manba UPS/dizel)',
                                         'II toifa',
                                         'III toifa',
                                         'Toifalanmaydi'],
                                  'ru': ['I категория (2 независимых источника + АВР + 3-й ИБП/ДГУ)',
                                         'II категория',
                                         'III категория',
                                         'Не категорируется'],
                                  'en': ['Category I (2 independent sources + ATS + 3rd UPS/diesel)',
                                         'Category II',
                                         'Category III',
                                         'Uncategorized']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Inson hayotiga bevosita bog‘liq obyektlar I toifa alohida '
                                            'guruhiga kiradi.',
                                      'ru': 'Объекты, связанные с безопасностью жизни людей, относятся к '
                                            'особой группе I категории.',
                                      'en': 'Life-safety loads require Category I with ATS and a 3rd backup '
                                            'source (UPS/diesel).'}},
                {'id': 'e1_q4',
                 'question_i18n': {'uz': 'III toifa iste’molchilarda ta’mirlash uchun ruxsat etilgan uzilish '
                                         'muddati qanchadan oshmasligi kerak?',
                                   'ru': 'Какова максимальная допустимая длительность ремонтного перерыва '
                                         'для потребителей III категории?',
                                   'en': 'What is the maximum allowable repair outage duration for Category '
                                         'III consumers?'},
                 'options_i18n': {'uz': ['1 soat', '6 soat', '1 sutka (24 soat)', '7 sutka'],
                                  'ru': ['1 час', '6 часов', '1 сутки (24 часа)', '7 суток'],
                                  'en': ['1 hour', '6 hours', '1 day (24 hours)', '7 days']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'PUE bo‘yicha III toifa iste’molchilar 1 manbadan ta’minlanadi '
                                            'va uzilish 24 soatdan oshmasligi shart.',
                                      'ru': 'По ПУЭ для III категории перерыв на ремонт не должен превышать '
                                            '1 суток (24 часа).',
                                      'en': 'Under PUE, Category III outages for repair must not exceed 24 '
                                            'hours.'}},
                {'id': 'e1_q5',
                 'question_i18n': {'uz': '10 MVt quvvatni 35 kV o‘rniga 110 kV da uzatsak, quvvat isrofi '
                                         'taxminan necha baravar kamayadi?',
                                   'ru': 'Во сколько раз снизятся потери мощности при передаче 10 МВт на 110 '
                                         'кВ вместо 35 кВ?',
                                   'en': 'Roughly by what factor do power losses drop when transmitting 10 '
                                         'MW at 110 kV instead of 35 kV?'},
                 'options_i18n': {'uz': ['3,14 baravar',
                                         '9,88 baravar (~10 baravar)',
                                         '25 baravar',
                                         'O‘zgarmaydi'],
                                  'ru': ['В 3,14 раза', 'В 9,88 раза (~10 раз)', 'В 25 раз', 'Не изменится'],
                                  'en': ['3.14×', '9.88× (~10×)', '25×', 'Unchanged']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '(110 / 35)² = (3,14)² = 9,88 baravar kam isrof!',
                                      'ru': '(110 / 35)² = 9,88 — потери снижаются почти в 10 раз.',
                                      'en': '(110 / 35)² = 9.88× lower resistive losses.'}}]},
 {'order_index': 2,
  'title_i18n': {'uz': '2-dars. Elektr zanjirlari asoslari: DC, AC va uch fazali tizim (Y / Δ)',
                 'ru': 'Урок 2. Основы электрических цепей: DC, AC и трёхфазная система (Y / Δ)',
                 'en': 'Lesson 2. Electrical Circuit Fundamentals: DC, AC, and Three-Phase Systems (Y / Δ)'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Om va Joul-Lens qonunlarini takrorlash, doimiy (**DC**) va o‘zgaruvchan (**AC**) '
                         'tok farqini bilish hamda uch fazali tizimda **«yulduz» (Y)** va **«uchburchak» '
                         '($\\Delta$)** ulanishlarini $\\sqrt{3}$ koeffitsiyenti bilan hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 2.1. Elektr zanjirining poydevor qonunlari\n'
                         'Elektr tokini quvurdan oqayotgan suvga qiyoslash mumkin: **kuchlanish** ($U$, '
                         'Volt) — suv bosimi; **tok kuchi** ($I$, Amper) — suv sarfi; **qarshilik** ($R$, '
                         'Om) — quvurning torligi. Ularning o‘zaro bog‘liqligi barcha elektrotexnikaning '
                         'poydevori — **Om qonuni**, quvvat va o‘tkazgich qarshiligi formulalari bilan '
                         'ifodalanadi:\n'
                         '\n'
                         '$$I = \\frac{U}{R}, \\qquad P = U \\cdot I = I^2 \\cdot R, \\qquad R = \\rho '
                         '\\cdot \\frac{l}{S}$$\n'
                         '\n'
                         'Bu yerda: $\\rho$ — solishtirma qarshilik (mis uchun $0{,}018\\text{--}0{,}020\\ '
                         '\\Omega\\cdot\\text{mm}^2/\\text{m}$, alyuminiy uchun $0{,}029\\text{--}0{,}031\\ '
                         '\\Omega\\cdot\\text{mm}^2/\\text{m}$); $l$ — sim uzunligi ($\\text{m}$); $S$ — '
                         'ko‘ndalang kesim yuzasi ($\\text{mm}^2$).\n'
                         '\n'
                         '## 2.2. Doimiy (DC) va o‘zgaruvchan (AC) tok farqi\n'
                         '- **Doimiy tok (DC):** Elektronlar faqat bir yo‘nalishda (plyusdan minusga) oqadi '
                         '— batareykalar, akkumulyatorlar va quyosh panellari DC beradi.\n'
                         '- **O‘zgaruvchan tok (AC):** Tok yo‘nalishi soniyasiga 50 marta (**50 Hz**) '
                         'sinusoida bo‘yicha o‘zgarib turadi. Butun dunyo elektr tarmoqlari AC da ishlaydi, '
                         'chunki **faqat o‘zgaruvchan tok kuchlanishini transformator yordamida osongina '
                         'oshirish va pasaytirish mumkin!**\n'
                         '\n'
                         '## 2.3. Uch fazali tizim: nima uchun 220/230 V va 380/400 V?\n'
                         'Zamonaviy elektr tarmoqlari fazasi bir-biridan **$120^\\circ$** ga siljigan uchta '
                         'faza ($L_1/A$, $L_2/B$, $L_3/C$) hamda bitta nol ($N$) simdan iborat. Bu tizim '
                         'ikkita ulkan ustunlik beradi:\n'
                         '1. Sanoat elektr motorlari uchun tabiiy **aylanuvchi magnit maydon** yaratadi;\n'
                         '2. Bir xil quvvatni uzatish uchun **sim sarfini qariyb 25% tejaydi**.\n'
                         '\n'
                         '![2.1-rasm. Uch fazali tizimda «yulduz» (Y) va «uchburchak» (Δ) ulanish sxemalari '
                         'hamda kuchlanish-tok munosabatlari](/lessons/electrical/dars02_rasm01.png)\n'
                         '\n'
                         '| Ulanish turi | Kuchlanish munosabati | Tok munosabati | Amaliy qo‘llanilishi |\n'
                         '|---|---|---|---|\n'
                         '| **Yulduz (Y)** | $U_{\\text{lin}} = \\sqrt{3} \\cdot U_f$ ($380/220\\text{ V}$) '
                         '| $I_{\\text{lin}} = I_f$ | Taqsimlash tarmoqlari, xonadon ($220/230\\text{ V}$) + '
                         'motorlar ($380/400\\text{ V}$) |\n'
                         '| **Uchburchak ($\\Delta$)** | $U_{\\text{lin}} = U_f$ ($380\\text{ V}$) | '
                         '$I_{\\text{lin}} = \\sqrt{3} \\cdot I_f$ | Quvvatli 3 fazali elektr motorlar, '
                         'yuqori kuchlanish chulg‘amlari |\n'
                         '\n'
                         '**Bir fazali va uch fazali tarmoqda tok kuchi formulalari:**\n'
                         '\n'
                         '$$I_{1f} = \\frac{P}{U_f \\cdot \\cos\\varphi}, \\qquad I_{3f} = '
                         '\\frac{P}{\\sqrt{3} \\cdot U_{\\text{lin}} \\cdot \\cos\\varphi}$$\n'
                         '\n'
                         'Bu yerda: $\\sqrt{3} \\approx 1{,}732$; $P$ — aktiv quvvat ($\\text{Vt}$ yoki '
                         '$\\text{kVt}$); $U_f = 220/230\\text{ V}$; $U_{\\text{lin}} = 380/400\\text{ V}$ '
                         '(yoki $\\text{kV}$ da olinsa $P$ $\\text{kVt}$ da olinadi).\n'
                         '\n'
                         '## 2.4. Amaliy masalalar\n'
                         '\n'
                         '> **2.1-amaliy masala. Uch fazali elektr motorning nominal tokini topish**\n'
                         '> **Sharti:** Nasos stansiyasidagi uch fazali elektr motorning quvvati $P = '
                         '15\\text{ kVt}$, liniya kuchlanishi $U_{\\text{lin}} = 380\\text{ V}$ '
                         '($0{,}38\\text{ kV}$), quvvat koeffitsiyenti $\\cos\\varphi = 0{,}85$ va FIKi '
                         '$\\eta = 0{,}90$. Motor tarmoqdan qancha tok ($\\text{A}$) oladi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Tarmoqdan olinadigan elektr quvvati: $P_{\\text{el}} = \\dfrac{15}{0{,}90} = '
                         '16{,}67\\text{ kVt}$.\n'
                         '> 2. Liniya toki: $I_{3f} = \\dfrac{16{,}67}{1{,}732 \\times 0{,}38 \\times '
                         '0{,}85} = \\dfrac{16{,}67}{0{,}559} = 29{,}8\\text{ A}$.\n'
                         '>\n'
                         '> **Amaliy natija:** Ushbu motor uchun kamida **32 A** yoki **40 A** nominal tokli '
                         'uch fazali avtomatik o‘chirgich tanlanadi.\n'
                         '\n'
                         '> **2.2-amaliy masala. Bir fazali xonadon yuklamasida tok va kabel qarshiligi**\n'
                         '> **Sharti:** $230\\text{ V}$ rozetkaga $4{,}6\\text{ kVt}$ quvvatli elektr plita '
                         '($\\cos\\varphi = 1$) ulangan. (1) Tok kuchini toping. (2) $25\\text{ m}$ '
                         'uzunlikdagi $2{,}5\\text{ mm}^2$ mis kabelning (borish+qaytish $= 50\\text{ m}$, '
                         '$\\rho = 0{,}018\\ \\Omega\\cdot\\text{mm}^2/\\text{m}$) qarshiligi qancha?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Tok kuchi: $I = \\dfrac{4\\,600}{230} = 20{,}0\\text{ A}$ ($25\\text{ A}$ '
                         'avtomat kerak).\n'
                         '> 2. Kabel qarshiligi: $R = \\dfrac{0{,}018 \\times 50}{2{,}5} = 0{,}36\\ \\Omega$ '
                         '(kuchlanish tushishi $\\Delta U = 20 \\times 0{,}36 = 7{,}2\\text{ V}$, ya’ni '
                         '**$3{,}1\\%$**).\n'
                         '\n'
                         '## 2-dars bo‘yicha xulosa\n'
                         '- **AC tok** transformatsiya qilish osonligi tufayli butun elektr tarmog‘ining '
                         'asosini tashkil qiladi.\n'
                         '- **Yulduz (Y)** ulanishda liniya kuchlanishi faza kuchlanishidan $\\sqrt{3} '
                         '\\approx 1{,}732$ baravar katta ($380/220\\text{ V}$).\n'
                         '- Uch fazali tok formulasida $\\sqrt{3}$ ni unutmaslik har bir elektr '
                         'muhandisining birinchi qoidasidir.\n'
                         '\n'
                         '**O‘zini tekshirish savollari:**\n'
                         '1. Agar faza kuchlanishi $230\\text{ V}$ bo‘lsa, ikki faza orasidagi liniya '
                         'kuchlanishi necha Volt bo‘ladi?\n'
                         '2. Nega uch fazali tizimda barcha yuklamalarni uchta fazaga teng taqsimlash '
                         '(simmetriya) muhim?\n'
                         '3. Bir xil kesimdagi alyuminiy simning qarshiligi mis simnikidan taxminan necha '
                         'baravar katta?',
                   'ru': '## Цель урока\n'
                         'Повторить законы Ома и Джоуля-Ленца, отличия DC и AC, а также расчёт трёхфазных '
                         'цепей при соединении «звезда» (**Y**) и «треугольник» (**$\\Delta$**).\n'
                         '\n'
                         '## 2.1. Базовые законы и трёхфазная система\n'
                         '$$I = \\frac{U}{R}, \\qquad P = U \\cdot I = I^2 \\cdot R, \\qquad R = \\rho '
                         '\\cdot \\frac{l}{S}$$\n'
                         '\n'
                         '![Рис. 2.1. Соединения «звезда» (Y) и «треугольник» '
                         '(Δ)](/lessons/electrical/dars02_rasm01.png)\n'
                         '\n'
                         '- **Звезда (Y):** $U_{\\text{лин}} = \\sqrt{3}\\cdot U_\\phi$ ($380/220\\text{ '
                         'В}$), $I_{\\text{лин}} = I_\\phi$.\n'
                         '- **Треугольник ($\\Delta$):** $U_{\\text{лин}} = U_\\phi$, $I_{\\text{лин}} = '
                         '\\sqrt{3}\\cdot I_\\phi$.\n'
                         '\n'
                         '$$I_{1\\phi} = \\frac{P}{U_\\phi \\cdot \\cos\\varphi}, \\qquad I_{3\\phi} = '
                         '\\frac{P}{\\sqrt{3} \\cdot U_{\\text{лин}} \\cdot \\cos\\varphi}$$\n'
                         '\n'
                         '> **Задача 2.1:** Двигатель $15\\text{ кВт}$ ($\\eta = 0{,}90$, $\\cos\\varphi = '
                         '0{,}85$, $380\\text{ В}$): $P_{\\text{эл}} = 16{,}67\\text{ кВт}$, $I_{3\\phi} = '
                         '29{,}8\\text{ А}$ (автомат 32–40 А).',
                   'en': '## Lesson Objective\n'
                         "Master Ohm's law, DC vs AC fundamentals, and three-phase **Wye (Y)** and **Delta "
                         '($\\Delta$)** calculations with $\\sqrt{3} \\approx 1.732$.\n'
                         '\n'
                         '$$I = \\frac{U}{R}, \\qquad R = \\rho \\cdot \\frac{l}{S}, \\qquad I_{3\\phi} = '
                         '\\frac{P}{\\sqrt{3} \\cdot U_{\\text{line}} \\cdot \\cos\\varphi}$$\n'
                         '\n'
                         '![Figure 2.1. Three-phase Wye (Y) and Delta (Δ) '
                         'connections](/lessons/electrical/dars02_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 2.1:** A $15\\text{ kW}$ three-phase pump motor ($380\\text{ '
                         'V}$, $\\cos\\varphi = 0.85$, $\\eta = 0.90$) draws $P_{\\text{el}} = 16.67\\text{ '
                         'kW}$ and $I_{3\\phi} = 29.8\\text{ A}$ (select a 32 A or 40 A breaker).'},
  'quiz_data': [{'id': 'e2_q1',
                 'question_i18n': {'uz': 'Uch fazali «yulduz» (Y) ulanishda liniya kuchlanishi faza '
                                         'kuchlanishidan necha marta katta bo‘ladi?',
                                   'ru': 'Во сколько раз линейное напряжение больше фазного при соединении '
                                         '«звезда» (Y)?',
                                   'en': 'In a 3-phase Wye (Y) connection, how many times larger is line '
                                         'voltage than phase voltage?'},
                 'options_i18n': {'uz': ['2 marta', '√2 ≈ 1,414 marta', '√3 ≈ 1,732 marta', 'Teng bo‘ladi'],
                                  'ru': ['В 2 раза', 'В √2 ≈ 1,414 раза', 'В √3 ≈ 1,732 раза', 'Равны'],
                                  'en': ['2×', '√2 ≈ 1.414×', '√3 ≈ 1.732×', 'Equal']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Yulduz (Y) ulanishda U_lin = √3 · U_f (220 × 1,732 ≈ 380 V; 230 '
                                            '× 1,732 ≈ 400 V).',
                                      'ru': 'При соединении «звезда» U_лин = √3 · U_ф (380/220 В или 400/230 '
                                            'В).',
                                      'en': 'In Wye (Y), U_line = √3 × U_phase (e.g., 380/220 V or 400/230 '
                                            'V).'}},
                {'id': 'e2_q2',
                 'question_i18n': {'uz': 'Nima uchun butun dunyo elektr tarmoqlari doimiy tok (DC) emas, '
                                         'asosan o‘zgaruvchan tok (AC) da qurilgan?',
                                   'ru': 'Почему мировые электросети построены преимущественно на переменном '
                                         'токе (AC), а не на DC?',
                                   'en': 'Why are global electrical grids predominantly built on AC rather '
                                         'than DC?'},
                 'options_i18n': {'uz': ['AC tok xavfsizroq bo‘lgani uchun',
                                         'Faqat AC kuchlanishini transformator yordamida osongina oshirish '
                                         'va pasaytirish mumkin',
                                         'DC tok simdan oqmaydi',
                                         'Quyosh panellari AC beradi'],
                                  'ru': ['AC безопаснее',
                                         'Напряжение AC можно легко повышать и понижать с помощью '
                                         'трансформатора',
                                         'DC не течёт по проводам',
                                         'Солнечные панели дают AC'],
                                  'en': ['AC is safer',
                                         'Only AC voltage can be easily stepped up and down using '
                                         'transformers',
                                         'DC cannot flow in wires',
                                         'Solar panels output AC']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Transformator elektromagnit induksiya bilan faqat o‘zgaruvchan '
                                            'tokda ishlaydi.',
                                      'ru': 'Трансформатор работает на основе электромагнитной индукции '
                                            'только в цепях переменного тока.',
                                      'en': 'Transformers operate via electromagnetic induction and only '
                                            'work with alternating current.'}},
                {'id': 'e2_q3',
                 'question_i18n': {'uz': '15 kVt uch fazali motor (380 V, cos φ = 0,85, FIK η = 0,90) '
                                         'tarmoqdan taxminan qancha liniya toki oladi?',
                                   'ru': 'Какой линейный ток потребляет трёхфазный двигатель 15 кВт (380 В, '
                                         'cos φ = 0,85, КПД 0,90)?',
                                   'en': 'What line current does a 15 kW 3-phase motor (380 V, cos φ = 0.85, '
                                         'η = 0.90) draw?'},
                 'options_i18n': {'uz': ['15,0 A', '29,8 A', '45,5 A', '68,2 A'],
                                  'ru': ['15,0 А', '29,8 А', '45,5 А', '68,2 А'],
                                  'en': ['15.0 A', '29.8 A', '45.5 A', '68.2 A']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'P_el = 15 / 0,90 = 16,67 kVt; I_3f = 16,67 / (1,732 × 0,38 × '
                                            '0,85) = 29,8 A.',
                                      'ru': 'P_эл = 16,67 кВт; I_3f = 16,67 / (1,732 × 0,38 × 0,85) = 29,8 '
                                            'А.',
                                      'en': 'P_in = 16.67 kW; I_3f = 16.67 / (1.732 × 0.38 × 0.85) = 29.8 '
                                            'A.'}},
                {'id': 'e2_q4',
                 'question_i18n': {'uz': '230 V rozetkaga ulangan 4,6 kVt elektr plita (cos φ = 1) qancha '
                                         'tok oladi?',
                                   'ru': 'Какой ток потребляет электроплита 4,6 кВт (cos φ = 1), '
                                         'подключённая к сети 230 В?',
                                   'en': 'What current does a 4.6 kW electric stove (cos φ = 1) draw on a '
                                         '230 V single-phase circuit?'},
                 'options_i18n': {'uz': ['10,0 A', '16,0 A', '20,0 A', '32,0 A'],
                                  'ru': ['10,0 А', '16,0 А', '20,0 А', '32,0 А'],
                                  'en': ['10.0 A', '16.0 A', '20.0 A', '32.0 A']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'I = 4 600 / 230 = 20,0 A (25 A avtomat tanlanadi).',
                                      'ru': 'I = 4 600 / 230 = 20,0 А (требуется автомат 25 А).',
                                      'en': 'I = 4,600 / 230 = 20.0 A (requires a 25 A breaker).'}},
                {'id': 'e2_q5',
                 'question_i18n': {'uz': 'Uch fazali «uchburchak» (Δ) ulanishda tok va kuchlanish munosabati '
                                         'qanday?',
                                   'ru': 'Каковы соотношения токов и напряжений при соединении «треугольник» '
                                         '(Δ)?',
                                   'en': 'What are the line-to-phase voltage and current relations in a '
                                         'Delta (Δ) connection?'},
                 'options_i18n': {'uz': ['U_lin = U_f; I_lin = √3 · I_f',
                                         'U_lin = √3 · U_f; I_lin = I_f',
                                         'U_lin = 2 · U_f; I_lin = 2 · I_f',
                                         'Ikkalasi ham nolga teng'],
                                  'ru': ['U_лин = U_ф; I_лин = √3 · I_ф',
                                         'U_лин = √3 · U_ф; I_лин = I_ф',
                                         'U_лин = 2 · U_ф; I_лин = 2 · I_ф',
                                         'Оба равны нулю'],
                                  'en': ['U_line = U_ph; I_line = √3 · I_ph',
                                         'U_line = √3 · U_ph; I_line = I_ph',
                                         'U_line = 2 · U_ph; I_line = 2 · I_ph',
                                         'Both zero']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Uchburchak (Δ) ulanishda chulg‘amga to‘liq liniya kuchlanishi '
                                            'tushadi, liniya toki esa √3 baravar katta.',
                                      'ru': 'В «треугольнике» U_лин = U_ф, а линейный ток больше фазного в '
                                            '√3 раз.',
                                      'en': 'In Delta (Δ), U_line = U_phase and I_line = √3 × I_phase.'}}]},
 {'order_index': 3,
  'title_i18n': {'uz': '3-dars. Aktiv, reaktiv va to‘la quvvat: quvvat uchburchagi va reaktiv balans',
                 'ru': 'Урок 3. Активная, реактивная и полная мощность: треугольник мощностей и реактивный '
                       'баланс',
                 'en': 'Lesson 3. Active, Reactive, and Apparent Power: Power Triangle & Reactive Balance'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         '**Aktiv ($P$)**, **reaktiv ($Q$)** va **to‘la ($S$)** quvvatlarning fizik '
                         'ma’nosini, quvvat uchburchagini hamda NavDKTU ETT (2026) bo‘yicha tarmoqning '
                         'reaktiv quvvat balansini hisoblashni o‘rganish.\n'
                         '\n'
                         '## 3.1. O‘zgaruvchan tokda quvvatning 3 turi\n'
                         'Doimiy tokda faqat bitta quvvat ($P = U \\cdot I$) mavjud. O‘zgaruvchan tokda esa '
                         'elektr motorlar va transformatorlar magnit maydon yaratishi kerakligi sababli '
                         'uchta quvvat tushunchasi kiritiladi:\n'
                         '\n'
                         '- **Aktiv quvvat ($P$, $\\text{kVt}$ / $\\text{MVt}$):** Haqiqiy foydali ish '
                         'bajaradigan quvvat (yorug‘lik, issiqlik, valning aylanishi). Hisoblagich aynan '
                         'shuni ($\\text{kVt}\\cdot\\text{soat}$) hisoblaydi.\n'
                         '- **Reaktiv quvvat ($Q$, $\\text{kVAr}$ / $\\text{MVAr}$):** Motor va '
                         'transformator o‘ramlarida magnit maydon yaratib, manba bilan iste’molchi o‘rtasida '
                         '«borib-kelib» turadigan quvvat. U foydali ish qilmaydi, lekin sim va '
                         'transformatorni qo‘shimcha tok bilan yuklaydi.\n'
                         '- **To‘la quvvat ($S$, $\\text{kVA}$ / $\\text{MVA}$):** Aktiv va reaktiv '
                         'quvvatning vektor yig‘indisi. **Transformator va generatorlar aynan to‘la quvvat '
                         '($\\text{kVA/MVA}$) bo‘yicha tanlanadi!**\n'
                         '\n'
                         '![3.1-rasm. Quvvat uchburchagi: kondensator batareyasi (Q_k) yordamida cos φ ni '
                         '0,75 dan 0,95 ga ko‘tarish to‘la quvvat S ni 21% '
                         'qisqartiradi](/lessons/electrical/dars03_rasm01.png)\n'
                         '\n'
                         '**Quvvat uchburchagi va kondensator batareyasi quvvati ($Q_k$):**\n'
                         '\n'
                         '$$S = \\sqrt{P^2 + Q^2}, \\qquad Q = P \\cdot \\tan\\varphi, \\qquad Q_k = P '
                         '\\cdot (\\tan\\varphi_1 - \\tan\\varphi_2)$$\n'
                         '\n'
                         'Bu yerda: $\\tan\\varphi_1$ — kompensatsiyadan oldingi, $\\tan\\varphi_2$ — '
                         'maqsadli (masalan, $\\cos\\varphi_2 = 0{,}95$ da $\\tan\\varphi_2 = 0{,}329$) '
                         'burchak tangensi.\n'
                         '\n'
                         '## 3.2. Tarmoqning reaktiv quvvat balansi (NavDKTU ETT uslubiyoti)\n'
                         'Tuman elektr tarmog‘ini loyihalashda (NavDKTU ETT, 2026) tarmoqda reaktiv quvvat '
                         'yetishmovchiligi yuzaga kelmasligi uchun **reaktiv quvvat balansi** tekshiriladi: '
                         'generatorlar beradigan reaktiv quvvat ($\\Sigma Q_G$) hamda kondensator '
                         'batareyalari quvvati ($\\Sigma Q_{\\text{kq}}$) yig‘indisi iste’molchilar '
                         'yuklamasi ($\\Sigma Q_{\\text{yuk}}$), transformator va liniya isroflari ($\\Delta '
                         'Q_{\\text{tr}} + \\Delta Q_{\\text{lin}}$) hamda 5–10% zaxira yig‘indisini '
                         'qoplashi shart:\n'
                         '\n'
                         '$$\\sum Q_G + \\sum Q_{\\text{kq}} \\ge \\sum Q_{\\text{yuk}} + \\sum \\Delta '
                         'Q_{\\text{tr}} + \\sum \\Delta Q_{\\text{lin}} + Q_{\\text{zax}}$$\n'
                         '\n'
                         'Agar generatorlar quvvati yetishmasa, yetishmagan qism nimstansiyalarda '
                         '**kondensator batareyalari (UKRM / BSK)** o‘rnatish orqali qoplanadi.\n'
                         '\n'
                         '## 3.3. Amaliy masalalar\n'
                         '\n'
                         '> **3.1-amaliy masala. Zavodda $\\cos\\varphi$ ni 0,75 dan 0,95 ga ko‘tarish**\n'
                         '> **Sharti:** Zavodning aktiv yuklamasi $P = 400\\text{ kVt}$, hozirgi quvvat '
                         'koeffitsiyenti $\\cos\\varphi_1 = 0{,}75$ ($\\tan\\varphi_1 = 0{,}882$). Uni '
                         '$\\cos\\varphi_2 = 0{,}95$ ($\\tan\\varphi_2 = 0{,}329$) ga ko‘tarish uchun qancha '
                         'quvvatli kondensator qurilmasi ($Q_k$) kerak va to‘la quvvat $S$ qanchaga '
                         'kamayadi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Zarur kondensator quvvati: $Q_k = 400 \\times (0{,}882 - 0{,}329) = 400 '
                         '\\times 0{,}553 = 221{,}2\\text{ kVAr}$ (standart **225** yoki **250 kVAr UKRM** '
                         'tanlanadi).\n'
                         '> 2. Oldingi to‘la quvvat: $S_1 = 400 / 0{,}75 = 533{,}3\\text{ kVA}$.\n'
                         '> 3. Yangi to‘la quvvat: $S_2 = 400 / 0{,}95 = 421{,}1\\text{ kVA}$ '
                         '(**transformator 112 kVA ga yengillashdi!**).\n'
                         '\n'
                         '> **3.2-amaliy masala. Tuman tarmog‘i yuklamasining umumiy $P, Q, S$ qiymatlari**\n'
                         '> **Sharti:** Tuman tarmog‘ida 3 ta nimstansiya bor: (1) $P_1 = 12\\text{ MVt}$, '
                         '$\\cos\\varphi_1 = 0{,}85$ ($\\tan\\varphi = 0{,}62$); (2) $P_2 = 8\\text{ MVt}$, '
                         '$\\cos\\varphi_2 = 0{,}90$ ($\\tan\\varphi = 0{,}484$); (3) $P_3 = 10\\text{ '
                         'MVt}$, $\\cos\\varphi_3 = 0{,}80$ ($\\tan\\varphi = 0{,}75$). Umumiy yuklamaning '
                         '$P, Q, S$ qiymatlarini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. $\\Sigma P = 12 + 8 + 10 = 30{,}0\\text{ MVt}$.\n'
                         '> 2. $\\Sigma Q = 12 \\times 0{,}62 + 8 \\times 0{,}484 + 10 \\times 0{,}75 = '
                         '7{,}44 + 3{,}87 + 7{,}50 = 18{,}81\\text{ MVAr}$.\n'
                         '> 3. $\\Sigma S = \\sqrt{30^2 + 18{,}81^2} = \\sqrt{900 + 353{,}8} = '
                         '35{,}41\\text{ MVA}$ (o‘rtacha $\\cos\\varphi = 30 / 35{,}41 = 0{,}847$).\n'
                         '\n'
                         '## 3-dars bo‘yicha xulosa\n'
                         '- **Aktiv quvvat $P$ (kVt)** — foydali ish; **Reaktiv quvvat $Q$ (kVAr)** — magnit '
                         'maydon; **To‘la quvvat $S$ (kVA)** — uskunaning umumiy yuklamasi.\n'
                         '- **Kondensator batareyasi (UKRM)** reaktiv quvvatni iste’molchi yonida ishlab '
                         'chiqarib, tarmoq tokini va isrofini kamaytiradi.\n'
                         '- Reaktiv quvvat yetishmovchiligi tarmoqda kuchlanishning keskin pasayib ketishiga '
                         'olib keladi.\n'
                         '\n'
                         '**O‘zini tekshirish savollari:**\n'
                         '1. Nega transformator quvvati kVt da emas, balki kVA (MVA) da belgilanadi?\n'
                         '2. Elektr isitkich (TEN) uchun reaktiv quvvat $Q$ nechaga teng?\n'
                         '3. $\\cos\\varphi$ ni $0{,}80$ dan $0{,}95$ ga ko‘tarish liniyadagi quvvat '
                         'isrofiga qanday ta’sir qiladi?',
                   'ru': '## Цель урока\n'
                         'Изучить физический смысл активной ($P$), реактивной ($Q$) и полной ($S$) мощности, '
                         'треугольник мощностей и расчёт баланса реактивной мощности (НавГГТУ, 2026).\n'
                         '\n'
                         '![Рис. 3.1. Треугольник мощностей и компенсация '
                         'УКРМ](/lessons/electrical/dars03_rasm01.png)\n'
                         '\n'
                         '$$S = \\sqrt{P^2 + Q^2}, \\qquad Q_k = P \\cdot (\\tan\\varphi_1 - '
                         '\\tan\\varphi_2)$$\n'
                         '$$\\sum Q_G + \\sum Q_{\\text{ку}} \\ge \\sum Q_{\\text{нагр}} + \\sum \\Delta '
                         'Q_{\\text{тр}} + \\sum \\Delta Q_{\\text{л}} + Q_{\\text{рез}}$$\n'
                         '\n'
                         '> **Задача 3.1:** Для завода $P = 400\\text{ кВт}$ повышение $\\cos\\varphi$ с '
                         '$0{,}75$ до $0{,}95$ требует $Q_k = 221{,}2\\text{ кВАр}$ (стандарт 225–250 кВАр) '
                         'и разгружает трансформатор с $533{,}3$ до $421{,}1\\text{ кВА}$ (−112 кВА).',
                   'en': '## Lesson Objective\n'
                         'Understand active ($P$), reactive ($Q$), and apparent ($S$) power, the power '
                         'triangle, capacitor compensation ($Q_k$), and network reactive power balance.\n'
                         '\n'
                         '![Figure 3.1. Power triangle and capacitor bank '
                         'compensation](/lessons/electrical/dars03_rasm01.png)\n'
                         '\n'
                         '$$S = \\sqrt{P^2 + Q^2}, \\qquad Q_k = P \\cdot (\\tan\\varphi_1 - '
                         '\\tan\\varphi_2)$$\n'
                         '\n'
                         '> **Worked Example 3.1:** Raising a $400\\text{ kW}$ plant from $\\cos\\varphi = '
                         '0.75$ to $0.95$ requires $Q_k = 221.2\\text{ kVAr}$ and relieves the transformer '
                         'by $112\\text{ kVA}$.'},
  'quiz_data': [{'id': 'e3_q1',
                 'question_i18n': {'uz': 'Transformator va generatorlarning nominal quvvati nima uchun kVt '
                                         'da emas, balki kVA (MVA) da belgilanadi?',
                                   'ru': 'Почему номинальная мощность трансформаторов и генераторов '
                                         'указывается в кВА (МВА), а не в кВт?',
                                   'en': 'Why are transformers and generators rated in kVA (MVA) rather than '
                                         'kW?'},
                 'options_i18n': {'uz': ['Faqat an’ana bo‘lgani uchun',
                                         'Chunki ularning qizishi aktiv va reaktiv toklarning yig‘indisi — '
                                         'to‘la quvvat S ga bog‘liq',
                                         'kVA birligi arzonroq',
                                         'Reaktiv quvvat nolga teng bo‘lgani uchun'],
                                  'ru': ['Только по традиции',
                                         'Потому что их нагрев определяется полным током (полной мощностью S '
                                         '= √(P²+Q²))',
                                         'кВА дешевле',
                                         'Реактивная мощность равна нулю'],
                                  'en': ['Tradition only',
                                         'Because their heating depends on total current (apparent power S = '
                                         '√(P²+Q²))',
                                         'kVA is cheaper',
                                         'Reactive power is zero']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Transformator chulg‘amlaridan ham aktiv, ham reaktiv tok oqadi, '
                                            'shuning uchun u to‘la quvvat S (kVA/MVA) bilan chegaralanadi.',
                                      'ru': 'Через обмотки протекает полный ток (активный + реактивный), '
                                            'поэтому номинал задаётся в кВА.',
                                      'en': 'Windings carry total current from both P and Q, so thermal '
                                            'limits depend on apparent power S (kVA).'}},
                {'id': 'e3_q2',
                 'question_i18n': {'uz': 'Zavodning aktiv yuklamasi P = 400 kVt; cos φ ni 0,75 (tan φ = '
                                         '0,882) dan 0,95 (tan φ = 0,329) ga ko‘tarish uchun qancha '
                                         'kondensator (Q_k) kerak?',
                                   'ru': 'Какая мощность конденсаторов (Q_k) нужна заводу 400 кВт для '
                                         'повышения cos φ с 0,75 (tan φ = 0,882) до 0,95 (tan φ = 0,329)?',
                                   'en': 'What capacitor bank (Q_k) raises a 400 kW plant from cos φ = 0.75 '
                                         '(tan φ = 0.882) to 0.95 (tan φ = 0.329)?'},
                 'options_i18n': {'uz': ['112,0 kVAr', '221,2 kVAr', '352,8 kVAr', '400,0 kVAr'],
                                  'ru': ['112,0 кВАр', '221,2 кВАр', '352,8 кВАр', '400,0 кВАр'],
                                  'en': ['112.0 kVAr', '221.2 kVAr', '352.8 kVAr', '400.0 kVAr']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Q_k = 400 × (0,882 − 0,329) = 400 × 0,553 = 221,2 kVAr '
                                            '(standart 225/250 kVAr UKRM).',
                                      'ru': 'Q_k = 400 × (0,882 − 0,329) = 221,2 кВАр.',
                                      'en': 'Q_k = 400 × (0.882 − 0.329) = 221.2 kVAr.'}},
                {'id': 'e3_q3',
                 'question_i18n': {'uz': 'Tarmoqda reaktiv quvvat yetishmovchiligi yuzaga kelsa, birinchi '
                                         'navbatda qanday salbiy holat sodir bo‘ladi?',
                                   'ru': 'Какое негативное явление возникает в сети в первую очередь при '
                                         'дефиците реактивной мощности?',
                                   'en': 'What is the primary negative consequence of a reactive power '
                                         'deficit in a power grid?'},
                 'options_i18n': {'uz': ['Chastota 60 Hz ga chiqadi',
                                         'Tarmoqda kuchlanish keskin pasayib ketadi',
                                         'Kuchlanish 2 baravar oshadi',
                                         'Hech narsa o‘zgarmaydi'],
                                  'ru': ['Частота вырастет до 60 Гц',
                                         'В сети резко снижается напряжение',
                                         'Напряжение удваивается',
                                         'Ничего не меняется'],
                                  'en': ['Frequency rises to 60 Hz',
                                         'Grid voltage drops sharply',
                                         'Voltage doubles',
                                         'No effect']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Reaktiv quvvat yetishmovchiligi tarmoq kuchlanishining keskin '
                                            'pasayishiga (hatto kuchlanish lavinasiga) olib keladi.',
                                      'ru': 'Дефицит реактивной мощности ведёт к резкому снижению напряжения '
                                            'в сети.',
                                      'en': 'Reactive power deficit directly causes severe voltage drops '
                                            'across the grid.'}},
                {'id': 'e3_q4',
                 'question_i18n': {'uz': 'Sof aktiv yuklama (masalan, elektr isitkich — TEN) uchun reaktiv '
                                         'quvvat Q nechaga teng?',
                                   'ru': 'Чему равна реактивная мощность Q для чисто активной нагрузки '
                                         '(например, ТЭН)?',
                                   'en': 'What is the reactive power Q of a purely resistive load (e.g., '
                                         'electric heater)?'},
                 'options_i18n': {'uz': ['Q = 0 kVAr (cos φ = 1)', 'Q = P', 'Q = 0,5 · P', 'Q = S'],
                                  'ru': ['Q = 0 кВАр (cos φ = 1)', 'Q = P', 'Q = 0,5 · P', 'Q = S'],
                                  'en': ['Q = 0 kVAr (cos φ = 1)', 'Q = P', 'Q = 0.5 · P', 'Q = S']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Isitkichda magnit maydon hosil qiluvchi induktivlik yo‘q, '
                                            'shuning uchun cos φ = 1 va Q = 0.',
                                      'ru': 'У нагревателя нет индуктивности, поэтому cos φ = 1 и Q = 0.',
                                      'en': 'Pure resistive heaters have cos φ = 1 and draw zero reactive '
                                            'power (Q = 0).'}},
                {'id': 'e3_q5',
                 'question_i18n': {'uz': '3 ta nimstansiya yig‘indisi ΣP = 30 MVt va ΣQ = 18,81 MVAr bo‘lsa, '
                                         'umumiy to‘la quvvat ΣS taxminan qancha?',
                                   'ru': 'Если сумма по 3 подстанциям ΣP = 30 МВт и ΣQ = 18,81 МВАр, чему '
                                         'равна полная мощность ΣS?',
                                   'en': 'If 3 substations total ΣP = 30 MW and ΣQ = 18.81 MVAr, what is '
                                         'total apparent power ΣS?'},
                 'options_i18n': {'uz': ['30,0 MVA', '35,41 MVA', '48,81 MVA', '18,81 MVA'],
                                  'ru': ['30,0 МВА', '35,41 МВА', '48,81 МВА', '18,81 МВА'],
                                  'en': ['30.0 MVA', '35.41 MVA', '48.81 MVA', '18.81 MVA']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ΣS = √(30² + 18,81²) = √(900 + 353,8) = 35,41 MVA.',
                                      'ru': 'ΣS = √(30² + 18,81²) = 35,41 МВА.',
                                      'en': 'ΣS = √(30² + 18.81²) = 35.41 MVA.'}}]},
 {'order_index': 4,
  'title_i18n': {'uz': '4-dars. Elektr stansiyalari va elektr tarmoqlari konfiguratsiyalari',
                 'ru': 'Урок 4. Электростанции, графики нагрузки и конфигурации электрических сетей',
                 'en': 'Lesson 4. Power Plants, Load Curves, and Grid Topologies'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Elektr stansiyalarining asosiy turlarini, sutkalik yuklama grafigini tahlil '
                         'qilishni hamda **radial**, **magistral** va **halqasimon** elektr tarmog‘i '
                         'sxemalarining afzallik va kamchiliklarini farqlashni o‘rganish.\n'
                         '\n'
                         '## 4.1. Elektr stansiyalarining turlari va O‘zbekiston energetikasidagi roli\n'
                         'O‘zbekiston energetika tizimida elektr energiyasi bir necha turdagi stansiyalarda '
                         'ishlab chiqariladi va ularning har biri sutkalik yuklama grafigida o‘z vazifasini '
                         'bajaradi:\n'
                         '- **Issiqlik elektr stansiyalari (IES / BGQ):** Tabiiy gaz va ko‘mir yoqib '
                         'ishlaydi; tizimning asosiy (**bazaviy**) yuklamasini ko‘taradi. Zamonaviy bug‘-gaz '
                         'qurilmalari (BGQ) **55–60% FIK** bilan ishlaydi.\n'
                         '- **Gidroelektr stansiyalari (GES):** Suv oqimi energiyasidan foydalanadi. **1–2 '
                         'daqiqada** ishga tushib, kechki **pik** (eng yuqori) yuklamani qoplashda bebaho '
                         'rol o‘ynaydi.\n'
                         '- **Quyosh (QES) va shamol (ShES) stansiyalari:** Yoqilg‘isiz, ekologik toza '
                         'energiya beradi; kunning yorug‘ va shamolli soatlarida tarmoqqa quvvat uzatadi va '
                         '**BESS** (akkumulyator) bilan birga barqarorlashtiriladi.\n'
                         '\n'
                         '## 4.2. Sutkalik yuklama grafigi ($P_{\\max}$, $P_{\\text{o‘rt}}$, $P_{\\min}$)\n'
                         'Aholi va korxonalar elektrni sutka davomida bir tekis iste’mol qilmaydi: tungi '
                         '**02:00–05:00** da eng kam ($P_{\\min}$), kechki **18:00–21:00** da esa eng ko‘p '
                         '($P_{\\max}$) bo‘ladi. Tarmoq uskunalari (transformator, simlar) aynan maksimal '
                         'yuklama ($P_{\\max}$) ga mo‘ljallab loyihalanadi.\n'
                         '\n'
                         '![4.1-rasm. Tuman nimstansiyasining tipik 24 soatlik yuklama grafigi: tungi '
                         'minimum, kunduzgi plato va kechki pik](/lessons/electrical/dars04_rasm01.png)\n'
                         '\n'
                         '**Yuklama grafigini to‘ldirish koeffitsiyenti va maksimal yuklama soati '
                         '($T_{\\max}$):**\n'
                         '\n'
                         '$$k_{\\text{to‘l}} = \\frac{P_{\\text{o‘rt}}}{P_{\\max}}, \\qquad T_{\\max} = '
                         '\\frac{W_{\\text{yil}}}{P_{\\max}}$$\n'
                         '\n'
                         'Bu yerda: $W_{\\text{yil}}$ — yillik elektr iste’moli '
                         '($\\text{MVt}\\cdot\\text{soat}$); $T_{\\max}$ — maksimal yuklamadan foydalanish '
                         'vaqti (odatda **$3\\,500\\text{--}6\\,500\\text{ soat/yil}$**).\n'
                         '\n'
                         '## 4.3. Elektr tarmoqlari konfiguratsiyalari (sxemalari)\n'
                         'NavDKTU ETT (2026) kurs loyihasida eng mas’uliyatli bosqich — iste’molchilarni '
                         'manbaga ulashning eng maqbul sxemasini tanlashdir:\n'
                         '\n'
                         '![4.2-rasm. Radial, magistral va halqasimon elektr tarmog‘i '
                         'konfiguratsiyalari](/lessons/electrical/dars04_rasm02.png)\n'
                         '\n'
                         '| Sxema turi | Tuzilishi | Afzalligi | Kamchiligi |\n'
                         '|---|---|---|---|\n'
                         '| **Radial (nursimon)** | Har bir nimstansiyaga manbadan alohida liniya boradi | '
                         'Oddiy, rele himoyasi oson, boshqarish qulay | Bir zanjirli bo‘lsa ishonchliligi '
                         'past (I/II toifa uchun 2 zanjir kerak) |\n'
                         '| **Magistral** | Bitta umumiy liniyaga bir nechta nimstansiya ketma-ket ulanadi | '
                         'Liniya uzunligi va kapital xarajat kam | Bosh qismda avariya bo‘lsa barcha keyingi '
                         'iste’molchilar o‘chadi |\n'
                         '| **Halqasimon (yopiq)** | Nimstansiyalar manba bilan ikki tomondan yopiq halqaga '
                         'ulanadi | Yuqori ishonchlilik (har qanday uchastka uzilsa ham zaxira bor), kam '
                         'isrof | Rele himoyasi murakkabroq, qisqa tutashuv toki yuqoriroq |\n'
                         '\n'
                         '**Empirik Still formulasi (optimal nominal kuchlanishni tanlash):**\n'
                         '\n'
                         '$$U_{\\text{nom}} = 4{,}34 \\cdot \\sqrt{L + 16 \\cdot P}$$\n'
                         '\n'
                         '## 4.4. Amaliy masalalar\n'
                         '\n'
                         '> **4.1-amaliy masala. Yuklama grafigi ko‘rsatkichlarini hisoblash**\n'
                         '> **Sharti:** 4.1-rasmdagi nimstansiyada $P_{\\max} = 27{,}5\\text{ MVt}$, '
                         'sutkalik o‘rtacha yuklama $P_{\\text{o‘rt}} = 19{,}2\\text{ MVt}$. (1) To‘ldirish '
                         'koeffitsiyentini toping. (2) Bir sutkada va bir yilda (365 kun) qancha elektr '
                         'energiyasi uzatiladi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. To‘ldirish koeffitsiyenti: $k_{\\text{to‘l}} = 19{,}2 / 27{,}5 = 0{,}698$ '
                         '(**69,8%**).\n'
                         '> 2. Sutkalik energiya: $W_{\\text{sut}} = 19{,}2 \\times 24 = 460{,}8\\text{ '
                         'MVt}\\cdot\\text{soat/sutka}$.\n'
                         '> 3. Yillik energiya (taxminiy): $460{,}8 \\times 365 = 168\\,192\\text{ '
                         'MVt}\\cdot\\text{soat/yil}$ ($T_{\\max} = 168\\,192 / 27{,}5 = 6\\,116\\text{ '
                         'soat/yil}$).\n'
                         '\n'
                         '> **4.2-amaliy masala. Tarmoq nominal kuchlanishini tanlash (Still formulasi)**\n'
                         '> **Sharti:** $25\\text{ MVt}$ quvvatni $L = 45\\text{ km}$ masofaga uzatish '
                         'kerak. Empirik Still formulasi bo‘yicha qaysi standart kuchlanish ($35$, $110$ '
                         'yoki $220\\text{ kV}$) tanlanadi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. $U_{\\text{nom}} = 4{,}34 \\times \\sqrt{45 + 16 \\times 25} = 4{,}34 \\times '
                         '\\sqrt{445} = 4{,}34 \\times 21{,}1 = 91{,}6\\text{ kV}$.\n'
                         '> 2. Eng yaqin standart pog‘ona — **110 kV** tanlanadi!\n'
                         '\n'
                         '## 4-dars bo‘yicha xulosa\n'
                         '- **IES** bazaviy yuklamani, **GES** tez pik yuklamani, **QES/ShES** esa '
                         'kunduzgi/shamolli ekologik generatsiyani ta’minlaydi.\n'
                         '- **I va II toifa** iste’molchilar uchun ikki zanjirli radial yoki halqasimon '
                         '(yopiq) sxema tanlanadi.\n'
                         '- **Still formulasi** uzatilayotgan quvvat ($P$) va masofa ($L$) bo‘yicha optimal '
                         'nominal kuchlanishni aniqlaydi.',
                   'ru': '## Цель урока\n'
                         'Изучить типы электростанций, анализ суточного графика нагрузки и конфигурации '
                         'электрических сетей (радиальная, магистральная, кольцевая).\n'
                         '\n'
                         '![Рис. 4.1. Суточный график нагрузки районной '
                         'подстанции](/lessons/electrical/dars04_rasm01.png)\n'
                         '\n'
                         '$$k_{\\text{зап}} = \\frac{P_{\\text{ср}}}{P_{\\max}}, \\qquad T_{\\max} = '
                         '\\frac{W_{\\text{год}}}{P_{\\max}}, \\qquad U_{\\text{ном}} = 4{,}34 \\cdot '
                         '\\sqrt{L + 16 \\cdot P}$$\n'
                         '\n'
                         '![Рис. 4.2. Конфигурации электрических '
                         'сетей](/lessons/electrical/dars04_rasm02.png)\n'
                         '\n'
                         '> **Задача 4.2 (формула Стилла):** Для $P = 25\\text{ МВт}$ на $L = 45\\text{ '
                         'км}$: $U_{\\text{ном}} = 4{,}34\\sqrt{445} = 91{,}6\\text{ кВ} \\rightarrow$ '
                         'принимаем **110 кВ**.',
                   'en': '## Lesson Objective\n'
                         'Analyze power plant roles (thermal baseload, hydro peaking, solar/wind + BESS), '
                         '24-hour load curves, and radial, trunk, and ring network topologies.\n'
                         '\n'
                         '![Figure 4.1. Typical 24-hour district substation load '
                         'profile](/lessons/electrical/dars04_rasm01.png)\n'
                         '\n'
                         '$$k_{\\text{load}} = \\frac{P_{\\text{avg}}}{P_{\\max}}, \\qquad T_{\\max} = '
                         '\\frac{W_{\\text{yr}}}{P_{\\max}}, \\qquad U_{\\text{nom}} = 4.34 \\cdot \\sqrt{L '
                         '+ 16 \\cdot P}$$\n'
                         '\n'
                         '![Figure 4.2. Radial, trunk, and ring network '
                         'topologies](/lessons/electrical/dars04_rasm02.png)\n'
                         '\n'
                         "> **Worked Example 4.2 (Still's Formula):** Transmitting $25\\text{ MW}$ over "
                         '$45\\text{ km}$ yields $U_{\\text{nom}} = 91.6\\text{ kV} \\rightarrow$ select '
                         'standard **110 kV**.'},
  'quiz_data': [{'id': 'e4_q1',
                 'question_i18n': {'uz': 'Kechki pik (18:00–21:00) yuklamani 1–2 daqiqada tez ishga tushib '
                                         'qoplashda qaysi stansiya turi eng qulay?',
                                   'ru': 'Какой тип электростанций наиболее удобен для покрытия вечернего '
                                         'пика за 1–2 минуты?',
                                   'en': 'Which power plant type is best suited to ramp up in 1–2 minutes '
                                         'for evening peak loads?'},
                 'options_i18n': {'uz': ['Ko‘mirli IES',
                                         'Gidroelektr stansiyasi (GES)',
                                         'Atom stansiyasi',
                                         'Faqat quyosh stansiyasi'],
                                  'ru': ['Угольная ТЭС',
                                         'Гидроэлектростанция (ГЭС)',
                                         'АЭС',
                                         'Только солнечная станция'],
                                  'en': ['Coal thermal plant',
                                         'Hydroelectric power plant (HPP)',
                                         'Nuclear plant',
                                         'Solar PV only']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'GES turbinalari 1–2 daqiqada to‘liq quvvatga chiqadi, IES '
                                            'qozonlarini qizdirishga esa soatlar ketadi.',
                                      'ru': 'Гидроагрегаты ГЭС набирают полную мощность за 1–2 минуты.',
                                      'en': 'Hydro turbines reach full output in 1–2 minutes, ideal for '
                                            'evening peak shaving.'}},
                {'id': 'e4_q2',
                 'question_i18n': {'uz': 'Still formulasi U_nom = 4,34 · √(L + 16·P) yordamida P = 25 MVt '
                                         'quvvatni L = 45 km ga uzatish uchun qaysi standart kuchlanish '
                                         'tanlanadi?',
                                   'ru': 'Какое стандартное напряжение выбирается по формуле Стилла для P = '
                                         '25 МВт и L = 45 км?',
                                   'en': "Using Still's formula for P = 25 MW over L = 45 km, which standard "
                                         'voltage is selected?'},
                 'options_i18n': {'uz': ['10 kV', '35 kV', '110 kV', '500 kV'],
                                  'ru': ['10 кВ', '35 кВ', '110 кВ', '500 кВ'],
                                  'en': ['10 kV', '35 kV', '110 kV', '500 kV']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': '4,34 × √(45 + 400) = 91,6 kV → eng yaqin standart kuchlanish '
                                            'pog‘onasi 110 kV.',
                                      'ru': '4,34 × √445 = 91,6 кВ → ближайший стандарт 110 кВ.',
                                      'en': '4.34 × √445 = 91.6 kV → nearest standard voltage level is 110 '
                                            'kV.'}},
                {'id': 'e4_q3',
                 'question_i18n': {'uz': 'Qaysi tarmoq konfiguratsiyasi har qanday uchastka uzilganda ham '
                                         'zaxira ta’minotni saqlaydi va kam isrof beradi?',
                                   'ru': 'Какая конфигурация сети сохраняет резервное питание при обрыве '
                                         'любого участка и даёт меньшие потери?',
                                   'en': 'Which network topology maintains backup supply if any single '
                                         'segment fails and reduces losses?'},
                 'options_i18n': {'uz': ['Bir zanjirli radial',
                                         'Magistral',
                                         'Halqasimon (yopiq)',
                                         'Yakka shoxobcha'],
                                  'ru': ['Одноцепная радиальная',
                                         'Магистральная',
                                         'Кольцевая (замкнутая)',
                                         'Тупиковая'],
                                  'en': ['Single-circuit radial',
                                         'Trunk/main',
                                         'Ring (closed-loop)',
                                         'Stub feeder']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Halqasimon tarmoqda iste’molchilar ikki tomondan ta’minlanadi, '
                                            'ishonchlilik yuqori va isrof kam.',
                                      'ru': 'В кольцевой сети питание двустороннее, что повышает надёжность '
                                            'и снижает потери.',
                                      'en': 'A closed ring feeds substations from both sides, boosting '
                                            'reliability and lowering losses.'}},
                {'id': 'e4_q4',
                 'question_i18n': {'uz': 'Nimstansiyada P_max = 27,5 MVt va sutkalik o‘rtacha yuklama P_o‘rt '
                                         '= 19,2 MVt bo‘lsa, to‘ldirish koeffitsiyenti k_to‘l qancha?',
                                   'ru': 'При P_max = 27,5 МВт и P_ср = 19,2 МВт чему равен коэффициент '
                                         'заполнения графика нагрузки?',
                                   'en': 'If P_max = 27.5 MW and daily average P_avg = 19.2 MW, what is the '
                                         'load factor?'},
                 'options_i18n': {'uz': ['0,50 (50%)', '0,698 (69,8%)', '0,85 (85%)', '1,43 (143%)'],
                                  'ru': ['0,50 (50%)', '0,698 (69,8%)', '0,85 (85%)', '1,43 (143%)'],
                                  'en': ['0.50 (50%)', '0.698 (69.8%)', '0.85 (85%)', '1.43 (143%)']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'k_to‘l = 19,2 / 27,5 = 0,698 (69,8%).',
                                      'ru': 'k_зап = 19,2 / 27,5 = 0,698 (69,8%).',
                                      'en': 'Load factor = 19.2 / 27.5 = 0.698 (69.8%).'}},
                {'id': 'e4_q5',
                 'question_i18n': {'uz': 'Yuklama grafigi to‘ldirish koeffitsiyentining 1,0 ga yaqinlashishi '
                                         'nimani anglatadi?',
                                   'ru': 'Что означает приближение коэффициента заполнения графика нагрузки '
                                         'к 1,0?',
                                   'en': 'What does a load factor approaching 1.0 signify?'},
                 'options_i18n': {'uz': ['Tarmoq deyarli ishlamayapti',
                                         'Yuklama sutka davomida tekis va uskunalar maksimal samaradorlik '
                                         'bilan ishlatilmoqda',
                                         'Qisqa tutashuv sodir bo‘lgan',
                                         'Kuchlanish pasaygan'],
                                  'ru': ['Сеть почти не работает',
                                         'Нагрузка равномерна в течение суток, оборудование используется '
                                         'максимально эффективно',
                                         'Произошло КЗ',
                                         'Упало напряжение'],
                                  'en': ['Grid is mostly idle',
                                         'Load is steady throughout the day and assets are utilized '
                                         'efficiently',
                                         'Short circuit occurred',
                                         'Voltage sag']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'k_to‘l → 1 bo‘lganda o‘rtacha yuklama maksimalga yaqinlashadi '
                                            'va quvvatlardan samarali foydalaniladi.',
                                      'ru': 'При k_зап → 1 график выравнивается, а генерирующие и сетевые '
                                            'мощности используются оптимально.',
                                      'en': 'Load factor near 1.0 means flat demand and optimal utilization '
                                            'of grid capacity.'}}]},
 {'order_index': 5,
  'title_i18n': {'uz': '5-dars. Kuch transformatorlari va nimstansiyalarni tanlash',
                 'ru': 'Урок 5. Силовые трансформаторы и выбор подстанций',
                 'en': 'Lesson 5. Power Transformers and Substation Sizing'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Transformatorning ishlash prinsipini, asosiy pasport parametrlarini '
                         '($S_{\\text{nom}}$, $u_k\\%$, $\\Delta P_0$, $\\Delta P_q$) bilish hamda 1 va 2 '
                         'transformatorli nimstansiyalarda nominal quvvatni avariya sharti bo‘yicha to‘g‘ri '
                         'tanlashni o‘rganish.\n'
                         '\n'
                         '## 5.1. Transformator qanday ishlaydi?\n'
                         '**Kuch transformatori** — bu harakatlanuvchi qismlari bo‘lmagan, elektromagnit '
                         'induksiya qonuni asosida o‘zgaruvchan tok kuchlanishini bir pog‘onadan '
                         'ikkinchisiga (chastotani **50 Hz** da saqlagan holda) o‘zgartiradigan qurilmadir. '
                         'U elektrotexnik po‘lat o‘zak va ikkita (birlamchi $W_1$ va ikkilamchi $W_2$) '
                         'chulg‘amdan iborat. Zamonaviy moyli kuch transformatorlarining FIKi juda yuqori — '
                         '**98,5–99,5%** ga yetadi.\n'
                         '\n'
                         '$$k_{\\text{tr}} = \\frac{U_1}{U_2} = \\frac{W_1}{W_2} = \\frac{I_2}{I_1}, \\qquad '
                         'S_{\\text{nom}} \\ge \\frac{S_{\\max}}{k_{\\text{av}}} \\quad (k_{\\text{av}} = '
                         '1{,}4)$$\n'
                         '\n'
                         '2 transformatorli nimstansiyada bitta transformator ishdan chiqqanda, ikkinchisi '
                         'avariya rejimida **40% gacha o‘ta yuklanish** bilan ($k_{\\text{av}} = 1{,}4$) '
                         'sutkasiga **6 soatgacha** butun yuklamani ko‘tara olishi kerak!\n'
                         '\n'
                         '![5.1-rasm. 110/10 kV ikki transformatorli nimstansiya bir chiziqli sxemasi va N−1 '
                         'zaxiralash](/lessons/electrical/dars05_rasm01.png)\n'
                         '\n'
                         '## 5.2. Transformator pasportidagi 4 ta muhim ko‘rsatkich\n'
                         '1. **Nominal quvvat ($S_{\\text{nom}}$, kVA / MVA):** Standart qator: 100, 160, '
                         '250, 400, 630, 1000, 1600, 2500 kVA; yuqori kuchlanishda (35–110 kV): 6,3; 10; 16; '
                         '25; 40; 63 MVA.\n'
                         '2. **Salt yurish isrofi ($\\Delta P_0$, kVt):** Transformator tarmoqqa ulangan '
                         'zahoti (hatto yuklama nol bo‘lsa ham) po‘lat o‘zakda doimiy yo‘qoladigan quvvat.\n'
                         '3. **Qisqa tutashuv isrofi ($\\Delta P_q$, kVt):** Nominal yuklamada mis/alyuminiy '
                         'chulg‘amlar qizishiga ketadigan quvvat isrofi (yuklama kvadratiga proporsional '
                         'o‘zgaradi).\n'
                         '4. **Qisqa tutashuv kuchlanishi ($u_k$, %):** Transformatorning ichki induktiv '
                         'qarshiligini belgilaydi (odatda 0,4 kV da **4,5–6%**, 110 kV da **10,5%**). Qisqa '
                         'tutashuv tokini cheklash uchun muhim!\n'
                         '\n'
                         '| Transformator turi | $S_{\\text{nom}}$ | $\\Delta P_0$ (kVt) | $\\Delta P_q$ '
                         '(kVt) | $u_k$ (%) |\n'
                         '|---|---|---|---|---|\n'
                         '| **TMG-400/10** (10/0,4 kV) | 400 kVA | 0,85 | 5,5 | 4,5% |\n'
                         '| **TMG-1000/10** (10/0,4 kV) | 1 000 kVA | 1,55 | 10,8 | 5,5% |\n'
                         '| **TDN-10000/110** (110/10 kV) | 10 MVA | 14,0 | 60,0 | 10,5% |\n'
                         '| **TDN-16000/110** (110/10 kV) | 16 MVA | 19,0 | 85,0 | 10,5% |\n'
                         '| **TRDN-25000/110** (110/10 kV) | 25 MVA | 27,0 | 120,0 | 10,5% |\n'
                         '\n'
                         '## 5.3. Nimstansiyada 1 ta yoki 2 ta transformator?\n'
                         'NavDKTU ETT (2026) va PUE qoidalariga muvofiq: **I va II toifa** iste’molchilarni '
                         'ta’minlovchi nimstansiyalarda albatta **2 ta bir xil quvvatli transformator** '
                         'o‘rnatiladi. Normal rejimda har bir transformator taxminan **50–70%** yuklanish '
                         'bilan (eng yuqori FIK zonasida!) ishlaydi. Faqat **III toifa** iste’molchilar '
                         'uchun 1 ta transformatorga ruxsat beriladi.\n'
                         '\n'
                         '## 5.4. Amaliy masalalar\n'
                         '\n'
                         '> **5.1-amaliy masala. 110/10 kV nimstansiya uchun transformatorlar soni va '
                         'quvvatini tanlash**\n'
                         '> **Sharti:** II toifa iste’molchilarni ta’minlovchi nimstansiyaning maksimal '
                         'to‘la yuklamasi $S_{\\max} = 21{,}5\\text{ MVA}$. Transformatorlar sonini, '
                         'standart quvvatini va normal/avariya yuklanish koeffitsiyentlarini aniqlang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. II toifa bo‘lgani uchun **2 ta transformator** ($n = 2$) olinadi.\n'
                         '> 2. Avariya sharti bo‘yicha minimal quvvat: $S_{\\text{nom}} \\ge 21{,}5 / 1{,}4 '
                         '= 15{,}36\\text{ MVA}$.\n'
                         '> 3. Standart qatordan eng yaqin katta quvvat — **$2 \\times '
                         '\\text{TDN-16000/110}$ ($2 \\times 16\\text{ MVA}$)** tanlanadi.\n'
                         '> 4. Yuklanish tekshiruvi: normal rejimda $k_{\\text{norm}} = 21{,}5 / (2 \\times '
                         '16) = 0{,}67$ (**67%**); avariya rejimida $k_{\\text{av}} = 21{,}5 / 16 = 1{,}34 '
                         '\\le 1{,}40$ — **talab to‘liq bajarildi!**\n'
                         '\n'
                         '> **5.2-amaliy masala. 10/0,4 kV transformatorning yuqori va past tomon nominal '
                         'toklari**\n'
                         '> **Sharti:** TMG-1000/10 ($1\\,000\\text{ kVA}$, $10 / 0{,}4\\text{ kV}$) '
                         'transformatorining $10\\text{ kV}$ va $0{,}4\\text{ kV}$ tomonlaridagi nominal '
                         'toklarini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. $10\\text{ kV}$ tomoni: $I_1 = 1\\,000 / (1{,}732 \\times 10) = 57{,}7\\text{ '
                         'A}$.\n'
                         '> 2. $0{,}4\\text{ kV}$ tomoni: $I_2 = 1\\,000 / (1{,}732 \\times 0{,}4) = '
                         '1\\,443{,}4\\text{ A}$ (**25 baravar katta** — shuning uchun past tomon shinalari '
                         'juda qalin bo‘ladi!).\n'
                         '\n'
                         '## 5-dars bo‘yicha xulosa\n'
                         '- Kuch transformatori faqat o‘zgaruvchan tokda ishlaydi va **98,5–99,5% FIK** ga '
                         'ega.\n'
                         '- I va II toifa nimstansiyalarda 2 ta transformator o‘rnatiladi va '
                         '$S_{\\text{nom}} \\ge S_{\\max} / 1{,}4$ sharti tekshiriladi.\n'
                         '- $\\Delta P_0$ — doimiy (po‘lat) isrof, $\\Delta P_q$ — yuklamaga bog‘liq '
                         '(chulg‘am) isrofidir.\n'
                         '\n'
                         '**O‘zini tekshirish savollari:**\n'
                         '1. Nega transformatorni doimiy tok (DC) manbaiga ulab bo‘lmaydi?\n'
                         '2. $2 \\times 10\\text{ MVA}$ transformatorli nimstansiya avariya rejimida '
                         'maksimal qancha MVA yuklamani ko‘tara oladi?\n'
                         '3. Transformatorning salt yurish isrofi ($\\Delta P_0$) yuklama o‘zgarganda '
                         'o‘zgaradimi?',
                   'ru': '## Цель урока\n'
                         'Изучить принцип работы и паспортные параметры силовых трансформаторов '
                         '($S_{\\text{ном}}, u_k\\%, \\Delta P_0, \\Delta P_\\text{к}$) и выбор мощности '
                         'подстанций по условию $N-1$.\n'
                         '\n'
                         '$$k_{\\text{тр}} = \\frac{U_1}{U_2} = \\frac{W_1}{W_2} = \\frac{I_2}{I_1}, \\qquad '
                         'S_{\\text{ном}} \\ge \\frac{S_{\\max}}{1{,}4}$$\n'
                         '\n'
                         '![Рис. 5.1. Однолинейная схема двухтрансформаторной ПС 110/10 кВ '
                         '(N−1)](/lessons/electrical/dars05_rasm01.png)\n'
                         '\n'
                         '> **Задача 5.1:** При $S_{\\max} = 21{,}5\\text{ МВА}$ (II категория) принимаем $2 '
                         '\\times \\text{ТДН-16000/110}$: $k_{\\text{норм}} = 0{,}67$, $k_{\\text{ав}} = '
                         '1{,}34 \\le 1{,}40$.',
                   'en': '## Lesson Objective\n'
                         'Master power transformer principles, nameplate parameters ($S_{\\text{nom}}, '
                         'u_k\\%, \\Delta P_0, \\Delta P_q$), and two-transformer substation sizing under '
                         '$N-1$ contingency.\n'
                         '\n'
                         '$$k_{\\text{tr}} = \\frac{U_1}{U_2} = \\frac{W_1}{W_2} = \\frac{I_2}{I_1}, \\qquad '
                         'S_{\\text{nom}} \\ge \\frac{S_{\\max}}{1.4}$$\n'
                         '\n'
                         '![Figure 5.1. 110/10 kV two-transformer substation single-line diagram '
                         '(N−1)](/lessons/electrical/dars05_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 5.1:** For $S_{\\max} = 21.5\\text{ MVA}$ (Category II), select '
                         '$2 \\times 16\\text{ MVA}$ TDN-16000/110: normal load $67\\%$, emergency load '
                         '$1.34 \\le 1.40$.'},
  'quiz_data': [{'id': 'e5_q1',
                 'question_i18n': {'uz': 'II toifa nimstansiyada maksimal yuklama S_max = 21,5 MVA. 2 ta '
                                         'transformator uchun avariya shartidan (k_av = 1,4) qaysi standart '
                                         'quvvat tanlanadi?',
                                   'ru': 'Для подстанции II категории (S_max = 21,5 МВА) какую стандартную '
                                         'мощность 2 трансформаторов выбрать при k_ав = 1,4?',
                                   'en': 'For a Category II substation (S_max = 21.5 MVA) with 2 '
                                         'transformers and k_em = 1.4, which standard rating is chosen?'},
                 'options_i18n': {'uz': ['2 × 10 MVA',
                                         '2 × 16 MVA (TDN-16000/110)',
                                         '2 × 6,3 MVA',
                                         '1 × 25 MVA'],
                                  'ru': ['2 × 10 МВА',
                                         '2 × 16 МВА (ТДН-16000/110)',
                                         '2 × 6,3 МВА',
                                         '1 × 25 МВА'],
                                  'en': ['2 × 10 MVA',
                                         '2 × 16 MVA (TDN-16000/110)',
                                         '2 × 6.3 MVA',
                                         '1 × 25 MVA']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'S_nom ≥ 21,5 / 1,4 = 15,36 MVA → standart qatordan 2 × 16 MVA '
                                            'tanlanadi (k_av = 1,34 ≤ 1,40).',
                                      'ru': 'S_ном ≥ 21,5 / 1,4 = 15,36 МВА → ближайший стандарт 2 × 16 МВА.',
                                      'en': 'S_nom ≥ 21.5 / 1.4 = 15.36 MVA → next standard rating is 2 × 16 '
                                            'MVA.'}},
                {'id': 'e5_q2',
                 'question_i18n': {'uz': 'Transformatorning salt yurish isrofi (ΔP_0) qayerda hosil bo‘ladi '
                                         'va yuklama o‘zgarganda u qanday o‘zgaradi?',
                                   'ru': 'Где возникают потери холостого хода трансформатора (ΔP_0) и как '
                                         'они зависят от нагрузки?',
                                   'en': 'Where do transformer no-load losses (ΔP_0) occur, and how do they '
                                         'vary with load?'},
                 'options_i18n': {'uz': ['Chulg‘amlarda, yuklama kvadratiga proporsional',
                                         'Po‘lat o‘zakda, yuklamaga bog‘liq emas (doimiy)',
                                         'Faqat moyda',
                                         'Yuklama nol bo‘lganda nolga teng'],
                                  'ru': ['В обмотках, пропорционально квадрату нагрузки',
                                         'В стальном сердечнике, постоянны и не зависят от нагрузки',
                                         'Только в масле',
                                         'Равны нулю без нагрузки'],
                                  'en': ['In windings, quadratic with load',
                                         'In the steel core, constant regardless of load',
                                         'In cooling oil only',
                                         'Zero at no load']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ΔP_0 po‘lat o‘zakni magnitlashga sarflanadi va transformator '
                                            'tarmoqda turgan barcha 8 760 soatda doimiy bo‘ladi.',
                                      'ru': 'ΔP_0 — постоянные потери в стали сердечника, действующие все 8 '
                                            '760 часов работы под напряжением.',
                                      'en': 'ΔP_0 represents constant core magnetization losses present all '
                                            '8,760 hours the transformer is energized.'}},
                {'id': 'e5_q3',
                 'question_i18n': {'uz': '2 × 10 MVA transformatorli nimstansiya bitta transformator '
                                         'o‘chganda (k_av = 1,4) maksimal qancha MVA yuklamani ko‘tara '
                                         'oladi?',
                                   'ru': 'Какую максимальную нагрузку (МВА) выдержит подстанция 2 × 10 МВА в '
                                         'аварийном режиме (k_ав = 1,4)?',
                                   'en': 'What maximum emergency load (MVA) can a 2 × 10 MVA substation '
                                         'carry with one unit out (k_em = 1.4)?'},
                 'options_i18n': {'uz': ['10 MVA', '14 MVA', '20 MVA', '28 MVA'],
                                  'ru': ['10 МВА', '14 МВА', '20 МВА', '28 МВА'],
                                  'en': ['10 MVA', '14 MVA', '20 MVA', '28 MVA']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '10 MVA × 1,4 = 14 MVA (sutkasiga 6 soatgacha 40% o‘ta '
                                            'yuklanishga ruxsat etiladi).',
                                      'ru': '10 МВА × 1,4 = 14 МВА (допускается 40% перегрузка до 6 часов в '
                                            'сутки).',
                                      'en': '10 MVA × 1.4 = 14 MVA (40% emergency overload for up to 6 '
                                            'h/day).'}},
                {'id': 'e5_q4',
                 'question_i18n': {'uz': 'TMG-1000/10 (1 000 kVA, 10/0,4 kV) transformatorining 0,4 kV past '
                                         'tomon nominal toki taxminan qancha?',
                                   'ru': 'Чему равен номинальный ток на стороне 0,4 кВ трансформатора '
                                         'ТМГ-1000/10 (1 000 кВА)?',
                                   'en': 'What is the rated current on the 0.4 kV secondary side of a 1,000 '
                                         'kVA (10/0.4 kV) transformer?'},
                 'options_i18n': {'uz': ['57,7 A', '400 A', '1 443,4 A', '2 500 A'],
                                  'ru': ['57,7 А', '400 А', '1 443,4 А', '2 500 А'],
                                  'en': ['57.7 A', '400 A', '1,443.4 A', '2,500 A']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'I_2 = 1 000 / (1,732 × 0,4) = 1 443,4 A (10 kV tomonidagi 57,7 '
                                            'A dan 25 baravar katta!).',
                                      'ru': 'I_2 = 1 000 / (1,732 × 0,4) = 1 443,4 А.',
                                      'en': 'I_2 = 1,000 / (1.732 × 0.4) = 1,443.4 A (25× higher than the 10 '
                                            'kV primary current).'}},
                {'id': 'e5_q5',
                 'question_i18n': {'uz': 'Transformatorni doimiy tok (DC) manbaiga ulab bo‘lmasligining '
                                         'fizik sababi nima?',
                                   'ru': 'В чём физическая причина невозможности работы трансформатора на '
                                         'постоянном токе (DC)?',
                                   'en': 'What is the physical reason a power transformer cannot operate on '
                                         'DC?'},
                 'options_i18n': {'uz': ['DC da magnit oqimi o‘zgarmagani uchun induksiya EYuK hosil '
                                         'bo‘lmaydi va birlamchi chulg‘am qizib yonadi',
                                         'DC kuchlanish yetmaydi',
                                         'Po‘lat o‘zak tok o‘tkazmaydi',
                                         'Chastota juda yuqori bo‘ladi'],
                                  'ru': ['При DC магнитный поток не меняется, ЭДС индукции не возникает и '
                                         'первичная обмотка сгорает',
                                         'Не хватает напряжения',
                                         'Сталь не проводит ток',
                                         'Слишком высокая частота'],
                                  'en': ['DC produces no changing magnetic flux (no induced EMF), causing '
                                         'high current that burns the primary winding',
                                         'Voltage is too low',
                                         'Steel blocks flux',
                                         'Frequency is too high']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Elektromagnit induksiya uchun o‘zgaruvchan magnit oqimi kerak; '
                                            'DC da induktiv qarshilik nol bo‘lib, chulg‘am qisqa tutashuvdek '
                                            'yonadi.',
                                      'ru': 'Без переменного магнитного потока нет индуктивного '
                                            'сопротивления, и обмотка сгорит от большого тока.',
                                      'en': 'Without alternating flux, inductive reactance is zero and DC '
                                            'burns out the primary winding.'}}]},
 {'order_index': 6,
  'title_i18n': {'uz': '6-dars. Elektr uzatish liniyalari (havo va kabel) va sim kesimini tanlash',
                 'ru': 'Урок 6. Воздушные и кабельные линии электропередачи и выбор сечения проводов',
                 'en': 'Lesson 6. Overhead & Underground Power Lines and Conductor Sizing'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Havo (**EUL**) va kabel (**KL**) liniyalarining tuzilishini, **AS** markali simlar '
                         'va **XLPE** kabellarni bilish hamda sim kesimini iqtisodiy tok zichligi, qizish '
                         'toki va tojlanish shartlari bo‘yicha tanlashni o‘rganish.\n'
                         '\n'
                         '## 6.1. Havo liniyalari (EUL) va kabel liniyalari (KL)\n'
                         'Elektr energiyasini uzatish uchun ikki xil liniya qo‘llaniladi:\n'
                         '1. **Havo elektr uzatish liniyalari (EUL / VL):** Tayanch (opora), izolyator va '
                         'yalang‘och po‘lat-alyuminiy (**AS** — alyuminiy-stal) simlardan iborat. Qurilishi '
                         'arzon, ta’mirlash oson, magistral va tuman tarmoqlarida asosiy vosita.\n'
                         '2. **Kabel liniyalari (KL):** Yer ostiga yotqiziladigan, izolyatsiyalangan '
                         '(zamonaviy tikilgan polietilen — **XLPE**) mis yoki alyuminiy kabellar. Shahar '
                         'ichida va zavod hududida qo‘llaniladi; narxi EUL dan **2–4 baravar qimmat**, lekin '
                         'ob-havodan himoyalangan.\n'
                         '\n'
                         '## 6.2. Sim kesimini tanlashning 4 ta oltin sharti (PUE va NavDKTU ETT)\n'
                         'Liniya simi haddan tashqari ingichka olinsa qizib erib ketadi va katta isrof '
                         'beradi; haddan tashqari yo‘g‘on olinsa esa metall va tayanch xarajati oshib '
                         'ketadi. Shu sababli PUE bo‘yicha sim kesimi ($F$, $\\text{mm}^2$) **4 bosqichda** '
                         'tanlanadi va tekshiriladi:\n'
                         '1. **Iqtisodiy tok zichligi bo‘yicha tanlash ($F_{\\text{iqt}}$):** 35 kV va undan '
                         'yuqori liniyalarda kapital xarajat va yillik isrof muvozanatini ta’minlaydi.\n'
                         '2. **Ruxsat etilgan qizish toki bo‘yicha tekshirish ($I_{\\text{av}} \\le '
                         'I_{\\text{rux}}$):** Eng og‘ir (avariya) rejimda ham sim harorati ruxsat etilgan '
                         'chegaradan (AS simlarda **$+70\\,^\\circ\\text{C}$**) oshmasligi shart.\n'
                         '3. **Tojlanish (korona) sharti bo‘yicha tekshirish:** 110 kV va undan yuqori '
                         'liniyalarda sim ingichka bo‘lsa, atrofida havo ionlashib «chirsillaydi» va '
                         'energiya isrof bo‘ladi. PUE minimal kesimlari: **$110\\text{ kV} \\ge '
                         '\\text{AS-70}$**, **$220\\text{ kV} \\ge \\text{AS-240}$**.\n'
                         '4. **Kuchlanish yo‘qotilishi bo‘yicha tekshirish ($\\Delta U\\%$):** 7-darsda '
                         'batafsil ko‘riladi.\n'
                         '\n'
                         '![6.1-rasm. AS sim tuzilishi, XLPE kabel va PUE kesim tanlashning 4 oltin '
                         'sharti](/lessons/electrical/dars06_rasm01.png)\n'
                         '\n'
                         '**Liniya ishchi toki va iqtisodiy sim kesimi:**\n'
                         '\n'
                         '$$I_{\\text{norm}} = \\frac{S_{\\max}}{n \\cdot \\sqrt{3} \\cdot U_{\\text{nom}}}, '
                         '\\qquad F_{\\text{iqt}} = \\frac{I_{\\text{norm}}}{j_{\\text{iqt}}}$$\n'
                         '\n'
                         'Bu yerda: $n$ — zanjirlar soni ($1$ yoki $2$); $j_{\\text{iqt}}$ — iqtisodiy tok '
                         'zichligi: yalang‘och alyuminiy/AS simlar uchun $T_{\\max} = '
                         '3000\\text{--}5000\\text{ soatda } 1{,}1\\text{ A/mm}^2$, $T_{\\max} > 5000\\text{ '
                         'soatda } 1{,}0\\text{ A/mm}^2$ (PUE).\n'
                         '\n'
                         '| AS sim markasi | $r_0$ ($\\Omega/\\text{km}$) | $x_0$ ($\\Omega/\\text{km}$, 110 '
                         'kV) | $I_{\\text{rux}}$ (A, $+25\\,^\\circ\\text{C}$) | Qo‘llanilishi |\n'
                         '|---|---|---|---|---|\n'
                         '| **AS-70/11** | 0,428 | 0,432 | 265 A | 35–110 kV (min.) |\n'
                         '| **AS-95/16** | 0,306 | 0,423 | 330 A | 35–110 kV |\n'
                         '| **AS-120/19** | 0,244 | 0,415 | 390 A | 110 kV (eng keng) |\n'
                         '| **AS-150/24** | 0,194 | 0,409 | 450 A | 110 kV |\n'
                         '| **AS-240/32** | 0,121 | 0,394 | 605 A | 110–220 kV |\n'
                         '\n'
                         '## 6.3. Amaliy masalalar\n'
                         '\n'
                         '> **6.1-amaliy masala. 110 kV ikki zanjirli havo liniyasi uchun AS sim tanlash**\n'
                         '> **Sharti:** $110\\text{ kV}$ ikki zanjirli ($n = 2$) liniya orqali $S_{\\max} = '
                         '38\\text{ MVA}$ quvvat uzatiladi ($T_{\\max} = 4\\,800\\text{ soat/yil}$, '
                         '$j_{\\text{iqt}} = 1{,}1\\text{ A/mm}^2$). Sim markasini tanlang va avariya qizish '
                         'toki hamda tojlanish shartidan tekshiring.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Normal tok (1 zanjirda): $I_{\\text{norm}} = 38\\,000 / (2 \\times 1{,}732 '
                         '\\times 110) = 99{,}7\\text{ A}$.\n'
                         '> 2. Iqtisodiy kesim: $F_{\\text{iqt}} = 99{,}7 / 1{,}1 = 90{,}6\\text{ mm}^2 '
                         '\\rightarrow$ standart **AS-95/16** tanlanadi.\n'
                         '> 3. Avariya toki (1 zanjir uzilganda): $I_{\\text{av}} = 2 \\times 99{,}7 = '
                         '199{,}4\\text{ A} \\le 330\\text{ A}$ ($I_{\\text{rux}}$) — **qizishdan o‘tdi!**\n'
                         '> 4. Tojlanish sharti ($110\\text{ kV}$): $95\\text{ mm}^2 \\ge 70\\text{ mm}^2$ — '
                         '**o‘tdi!** Javob: **$2 \\times \\text{AS-95/16}$**.\n'
                         '\n'
                         '> **6.2-amaliy masala. 40 km uzunlikdagi AS-120 liniyaning to‘la qarshiligi**\n'
                         '> **Sharti:** $110\\text{ kV}$ bir zanjirli $L = 40\\text{ km}$ uzunlikdagi '
                         'AS-120/19 liniyaning aktiv ($R$) va induktiv ($X$) qarshiligini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Aktiv qarshilik: $R = r_0 \\cdot L = 0{,}244 \\times 40 = 9{,}76\\ \\Omega$.\n'
                         '> 2. Induktiv qarshilik: $X = x_0 \\cdot L = 0{,}415 \\times 40 = 16{,}60\\ '
                         '\\Omega$ (ikki zanjirli bo‘lsa ikkalasi ham $2$ ga bo‘linadi).\n'
                         '\n'
                         '## 6-dars bo‘yicha xulosa\n'
                         '- **AS simlarda** alyuminiy tokni o‘tkazadi, ichidagi po‘lat o‘zak esa mexanik '
                         'mustahkamlikni ta’minlaydi.\n'
                         '- Sim kesimi avval iqtisodiy tok zichligidan ($j_{\\text{iqt}}$) tanlanadi, '
                         'so‘ngra avariya qizishi ($I_{\\text{av}} \\le I_{\\text{rux}}$) va tojlanishdan '
                         'tekshiriladi.\n'
                         '- $110\\text{ kV}$ da minimal kesim **AS-70**, $220\\text{ kV}$ da esa **AS-240** '
                         'dan kichik bo‘lmasligi kerak.',
                   'ru': '## Цель урока\n'
                         'Изучить конструкцию ВЛ (провода АС) и КЛ (кабели СПЭ/XLPE) и выбор сечения по 4 '
                         'критериям ПУЭ.\n'
                         '\n'
                         '$$I_{\\text{норм}} = \\frac{S_{\\max}}{n \\cdot \\sqrt{3} \\cdot U_{\\text{ном}}}, '
                         '\\qquad F_{\\text{эк}} = \\frac{I_{\\text{норм}}}{j_{\\text{эк}}}$$\n'
                         '\n'
                         '![Рис. 6.1. Провод АС, кабель XLPE и 4 правила выбора '
                         'сечения](/lessons/electrical/dars06_rasm01.png)\n'
                         '\n'
                         '> **Задача 6.1:** Для двухцепной ВЛ 110 кВ ($S_{\\max} = 38\\text{ МВА}$, '
                         '$j_{\\text{эк}} = 1{,}1\\text{ А/мм}^2$): $I_{\\text{норм}} = 99{,}7\\text{ А}$, '
                         '$F_{\\text{эк}} = 90{,}6\\text{ мм}^2 \\rightarrow 2 \\times \\text{АС-95/16}$ '
                         '($I_{\\text{ав}} = 199{,}4\\text{ А} \\le 330\\text{ А}$, корона $95 \\ge 70$).',
                   'en': '## Lesson Objective\n'
                         'Understand overhead lines (ACSR / AS conductors), underground XLPE cables, and the '
                         '4 PUE conductor sizing criteria.\n'
                         '\n'
                         '$$I_{\\text{norm}} = \\frac{S_{\\max}}{n \\cdot \\sqrt{3} \\cdot U_{\\text{nom}}}, '
                         '\\qquad F_{\\text{econ}} = \\frac{I_{\\text{norm}}}{j_{\\text{econ}}}$$\n'
                         '\n'
                         '![Figure 6.1. AS conductor cross-section, XLPE cable, and 4 PUE sizing '
                         'criteria](/lessons/electrical/dars06_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 6.1:** Double-circuit $110\\text{ kV}$ line carrying $38\\text{ '
                         'MVA}$ ($j_{\\text{econ}} = 1.1\\text{ A/mm}^2$): $I_{\\text{norm}} = 99.7\\text{ '
                         'A}$, $F_{\\text{econ}} = 90.6\\text{ mm}^2 \\rightarrow 2 \\times '
                         '\\text{AS-95/16}$ (passes thermal $199.4 \\le 330\\text{ A}$ and corona $\\ge '
                         '70\\text{ mm}^2$).'},
  'quiz_data': [{'id': 'e6_q1',
                 'question_i18n': {'uz': 'AS-120/19 havo liniyasi simi markasidagi 120 va 19 raqamlari '
                                         'nimani anglatadi?',
                                   'ru': 'Что означают числа 120 и 19 в марке провода АС-120/19?',
                                   'en': 'What do the numbers 120 and 19 represent in an AS-120/19 overhead '
                                         'conductor designation?'},
                 'options_i18n': {'uz': ['120 m uzunlik, 19 kV kuchlanish',
                                         '120 mm² alyuminiy kesimi, 19 mm² po‘lat o‘zak kesimi',
                                         '120 A tok, 19 Ω qarshilik',
                                         '120 ta sim, 19 ta izolyator'],
                                  'ru': ['120 м длина, 19 кВ',
                                         '120 мм² сечение алюминия, 19 мм² сечение стального сердечника',
                                         '120 А, 19 Ом',
                                         '120 жил, 19 изоляторов'],
                                  'en': ['120 m length, 19 kV',
                                         '120 mm² aluminum cross-section, 19 mm² steel core cross-section',
                                         '120 A, 19 Ω',
                                         '120 strands, 19 insulators']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'AS simda birinchi son tok o‘tkazuvchi alyuminiy kesimi (mm²), '
                                            'ikkinchisi mexanik mustahkamlik beruvchi po‘lat o‘zak kesimi '
                                            '(mm²).',
                                      'ru': 'Первое число — сечение алюминиевой части (мм²), второе — '
                                            'сечение стального сердечника (мм²).',
                                      'en': '120 mm² is the aluminum conductive area; 19 mm² is the steel '
                                            'core for mechanical tensile strength.'}},
                {'id': 'e6_q2',
                 'question_i18n': {'uz': 'PUE bo‘yicha tojlanish (korona) shartiga ko‘ra 110 kV va 220 kV '
                                         'havo liniyalari uchun minimal AS sim kesimi qancha?',
                                   'ru': 'Каковы минимальные сечения провода АС по условию короны для ВЛ 110 '
                                         'кВ и 220 кВ по ПУЭ?',
                                   'en': 'What are the minimum AS conductor sizes for 110 kV and 220 kV '
                                         'lines under the PUE corona criterion?'},
                 'options_i18n': {'uz': ['110 kV ≥ AS-35, 220 kV ≥ AS-95',
                                         '110 kV ≥ AS-70, 220 kV ≥ AS-240',
                                         '110 kV ≥ AS-150, 220 kV ≥ AS-400',
                                         'Chegara yo‘q'],
                                  'ru': ['110 кВ ≥ АС-35, 220 кВ ≥ АС-95',
                                         '110 кВ ≥ АС-70, 220 кВ ≥ АС-240',
                                         '110 кВ ≥ АС-150, 220 кВ ≥ АС-400',
                                         'Ограничений нет'],
                                  'en': ['110 kV ≥ AS-35, 220 kV ≥ AS-95',
                                         '110 kV ≥ AS-70, 220 kV ≥ AS-240',
                                         '110 kV ≥ AS-150, 220 kV ≥ AS-400',
                                         'No limit']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Tojlanish (korona) isrofi oldini olish uchun 110 kV da kamida '
                                            'AS-70, 220 kV da kamida AS-240 olinadi.',
                                      'ru': 'По условию короны: 110 кВ ≥ АС-70, 220 кВ ≥ АС-240.',
                                      'en': 'To prevent corona discharge losses: 110 kV ≥ AS-70 and 220 kV ≥ '
                                            'AS-240.'}},
                {'id': 'e6_q3',
                 'question_i18n': {'uz': 'Ikki zanjirli havo liniyasining bitta zanjiri avariya tufayli '
                                         'uzilsa, qolgan zanjirdagi tok necha baravar ortadi?',
                                   'ru': 'Во сколько раз возрастает ток в оставшейся цепи двухцепной ВЛ при '
                                         'отключении одной цепи?',
                                   'en': 'If one circuit of a double-circuit overhead line trips, by what '
                                         'factor does current rise in the remaining circuit?'},
                 'options_i18n': {'uz': ['1,4 baravar', '2 baravar', '3 baravar', 'O‘zgarmaydi'],
                                  'ru': ['В 1,4 раза', 'В 2 раза', 'В 3 раза', 'Не меняется'],
                                  'en': ['1.4×', '2×', '3×', 'Unchanged']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Butun quvvat bitta zanjirdan oqishga majbur bo‘ladi: I_av = 2 · '
                                            'I_norm (shuning uchun I_av ≤ I_rux tekshiriladi).',
                                      'ru': 'Вся нагрузка переходит на одну цепь: I_ав = 2 · I_норм.',
                                      'en': 'The remaining circuit carries the full load: I_em = 2 × '
                                            'I_norm.'}},
                {'id': 'e6_q4',
                 'question_i18n': {'uz': '40 km uzunlikdagi bir zanjirli AS-120/19 (r_0 = 0,244 Ω/km, x_0 = '
                                         '0,415 Ω/km) liniyaning aktiv qarshiligi R qancha?',
                                   'ru': 'Чему равно активное сопротивление R одноцепной линии АС-120/19 '
                                         'длиной 40 км (r_0 = 0,244 Ом/км)?',
                                   'en': 'What is the active resistance R of a 40 km single-circuit '
                                         'AS-120/19 line (r_0 = 0.244 Ω/km)?'},
                 'options_i18n': {'uz': ['4,88 Ω', '9,76 Ω', '16,60 Ω', '24,40 Ω'],
                                  'ru': ['4,88 Ом', '9,76 Ом', '16,60 Ом', '24,40 Ом'],
                                  'en': ['4.88 Ω', '9.76 Ω', '16.60 Ω', '24.40 Ω']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'R = r_0 · L = 0,244 × 40 = 9,76 Ω (X = 0,415 × 40 = 16,60 Ω).',
                                      'ru': 'R = 0,244 × 40 = 9,76 Ом.',
                                      'en': 'R = 0.244 × 40 = 9.76 Ω.'}},
                {'id': 'e6_q5',
                 'question_i18n': {'uz': 'AS simlar uchun T_max = 3 000–5 000 soat/yil bo‘lganda PUE '
                                         'iqtisodiy tok zichligi j_iqt nechaga teng?',
                                   'ru': 'Чему равна экономическая плотность тока j_эк по ПУЭ для проводов '
                                         'АС при T_max = 3 000–5 000 ч/год?',
                                   'en': 'What is the PUE economic current density j_ec for AS conductors '
                                         'when T_max = 3,000–5,000 h/yr?'},
                 'options_i18n': {'uz': ['0,5 A/mm²', '1,1 A/mm²', '2,5 A/mm²', '5,0 A/mm²'],
                                  'ru': ['0,5 А/мм²', '1,1 А/мм²', '2,5 А/мм²', '5,0 А/мм²'],
                                  'en': ['0.5 A/mm²', '1.1 A/mm²', '2.5 A/mm²', '5.0 A/mm²']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'PUE jadvaliga ko‘ra AS simlarda T_max = 3000–5000 soatda 1,1 '
                                            'A/mm², >5000 soatda 1,0 A/mm².',
                                      'ru': 'По ПУЭ для АС: 1,1 А/мм² (3000–5000 ч) и 1,0 А/мм² (>5000 ч).',
                                      'en': 'PUE specifies 1.1 A/mm² for 3,000–5,000 h/yr and 1.0 A/mm² '
                                            'above 5,000 h/yr.'}}]},
 {'order_index': 7,
  'title_i18n': {'uz': '7-dars. Kuchlanish yo‘qotilishi, elektr sifati va kuchlanishni rostlash',
                 'ru': 'Урок 7. Потери напряжения, качество электроэнергии и регулирование напряжения',
                 'en': 'Lesson 7. Voltage Drop, Power Quality (GOST 32144-2013), and Voltage Regulation'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Elektr liniyasidagi kuchlanish yo‘qotilishini ($\\Delta U\\%$) hisoblash, **GOST '
                         '32144-2013** bo‘yicha ruxsat etilgan kuchlanish og‘ishlarini bilish hamda '
                         'transformatorda kuchlanishni rostlash usullarini (**RPN** va **PBV**) o‘rganish.\n'
                         '\n'
                         '## 7.1. Nega liniya oxirida kuchlanish pasayib ketadi?\n'
                         'Elektr toki liniyaning aktiv ($R$) va induktiv ($X$) qarshiligidan o‘tganda '
                         'kuchlanishning bir qismi yo‘qoladi — xuddi uzun suv quvurining oxirida bosim '
                         'pasayib qolgani kabi. Natijada manbada $230\\text{ V}$ bo‘lgan kuchlanish tarmoq '
                         'oxiridagi xonadonga $195\\text{--}200\\text{ V}$ bo‘lib yetib borishi mumkin. Past '
                         'kuchlanishda chiroqlar xiralashadi, elektr motorlar qiziydi va muzlatkich '
                         'kompressorlari ishdan chiqadi.\n'
                         '\n'
                         '**Uch fazali liniyada kuchlanish yo‘qotilishi ($\\Delta U$ va $\\Delta U\\%$):**\n'
                         '\n'
                         '$$\\Delta U = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{nom}}}, \\qquad \\Delta '
                         'U\\% = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{nom}}^2} \\cdot 100\\%$$\n'
                         '\n'
                         '*Birliklar mosligi:* $P\\ (\\text{MVt})$, $Q\\ (\\text{MVAr})$, $R$ va $X\\ '
                         '(\\Omega)$, $U_{\\text{nom}}\\ (\\text{kV})$ bo‘lganda $\\Delta U$ '
                         'to‘g‘ridan-to‘g‘ri $\\text{kV}$ da chiqadi!\n'
                         '\n'
                         '## 7.2. Elektr energiyasi sifati me’yorlari (GOST 32144-2013)\n'
                         'O‘zbekistonda amaldagi **GOST 32144-2013** standartiga ko‘ra iste’molchi '
                         'kirishidagi kuchlanish og‘ishi va chastota qat’iy chegaralangan:\n'
                         '\n'
                         '| Sifat ko‘rsatkichi | Normal ruxsat etilgan chegara | Cheklangan / Avariya '
                         'chegarasi |\n'
                         '|---|---|---|\n'
                         '| **Kuchlanish og‘ishi (0,4 kV)** | $\\pm 5\\%$ ($220\\text{ V}$ da '
                         '$209\\text{--}231\\text{ V}$) | $\\pm 10\\%$ ($198\\text{--}242\\text{ V}$, qisqa '
                         'muddat) |\n'
                         '| **Yuqori kuchlanish (110 kV)** | Normal rejimda $\\le 5\\text{--}10\\%$ isrof | '
                         'Avariya rejimida $\\le 15\\%$ |\n'
                         '| **Chastota og‘ishi (50 Hz)** | $\\pm 0{,}2\\text{ Hz}$ ($95\\%$ vaqt davomida) | '
                         '$\\pm 0{,}4\\text{ Hz}$ ($100\\%$ vaqt davomida) |\n'
                         '\n'
                         '## 7.3. Kuchlanishni rostlashning 3 ta asosiy usuli\n'
                         '1. **RPN (Yuklama ostida kuchlanishni rostlash):** 35–110 kV li kuch '
                         'transformatorlariga o‘rnatiladi. Elektrni o‘chirmasdan turib avtomatik ravishda '
                         'chulg‘am o‘ramlari sonini **$\\pm 9 \\times 1{,}78\\%$ (jami $\\pm 16\\%$)** '
                         'oralig‘ida o‘zgartirib, iste’molchi kuchlanishini kun-tun barqaror ushlab turadi!\n'
                         '2. **PBV (Qo‘zg‘atishsiz almashtirish):** 10/0,4 kV li kichik transformatorlarda '
                         'bo‘ladi. Faqat transformatorni tarmoqdan o‘chirgandan keyin qo‘lda **$\\pm 2 '
                         '\\times 2{,}5\\%$ ($\\pm 5\\%$)** ga (masalan, qishki/yozgi mavsumga) sozlanadi.\n'
                         '3. **Reaktiv quvvat kompensatsiyasi (UKRM):** $Q$ ni kamaytirish $Q \\cdot X$ '
                         'qo‘shiluvchisini qisqartirib, liniya oxiridagi kuchlanishni bevosita ko‘taradi.\n'
                         '\n'
                         '![7.1-rasm. Liniya bo‘ylab kuchlanish profili, GOST 32144-2013 ±5% zonasi va RPN '
                         'rostlash](/lessons/electrical/dars07_rasm01.png)\n'
                         '\n'
                         '## 7.4. Amaliy masalalar\n'
                         '\n'
                         '> **7.1-amaliy masala. 110 kV liniyada kuchlanish yo‘qotilishini hisoblash**\n'
                         '> **Sharti:** 6.2-masaladagi $40\\text{ km}$ uzunlikdagi $110\\text{ kV}$ bir '
                         'zanjirli AS-120 liniya ($R = 9{,}76\\ \\Omega$, $X = 16{,}60\\ \\Omega$) orqali $P '
                         '= 25\\text{ MVt}$ va $Q = 15\\text{ MVAr}$ quvvat uzatilmoqda. Liniyadagi '
                         'kuchlanish yo‘qotilishini (kV va % da) toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. $\\Delta U = \\dfrac{25 \\times 9{,}76 + 15 \\times 16{,}60}{110} = '
                         '\\dfrac{244 + 249}{110} = \\dfrac{493}{110} = 4{,}48\\text{ kV}$.\n'
                         '> 2. Foizda: $\\Delta U\\% = (4{,}48 / 110) \\times 100\\% = 4{,}07\\%$ (normal '
                         'rejim uchun juda yaxshi ko‘rsatkich!).\n'
                         '\n'
                         '> **7.2-amaliy masala. RPN pog‘onasini tanlash**\n'
                         '> **Sharti:** 110/10 kV nimstansiya kirishiga yuqoridagi liniya orqali $115 - '
                         '4{,}48 = 110{,}5\\text{ kV}$ kuchlanish kelmoqda (nominal $115\\text{ kV}$ '
                         'shoxobchada $10{,}5\\text{ kV}$ chiqishi kerak). Transformatorning RPN pog‘onasi '
                         '$1{,}78\\%$ ($\\approx 2{,}05\\text{ kV}$). Kechki pikda shinalarda kuchlanishni '
                         '$10{,}5\\text{ kV}$ da ushlab turish uchun RPN qaysi pog‘onaga o‘tkaziladi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Kuchlanish farqi: $110{,}5 - 115{,}0 = -4{,}5\\text{ kV}$.\n'
                         '> 2. Zarur pog‘ona soni: $-4{,}5 / 2{,}05 = -2{,}2 \\rightarrow$ eng yaqin butun '
                         'pog‘ona **$-2$ pog‘ona** (o‘ramlar kamaytirilib ikkilamchi kuchlanish '
                         '**$3{,}56\\%$** ga ko‘tariladi).\n'
                         '\n'
                         '## 7-dars bo‘yicha xulosa\n'
                         '- Kuchlanish yo‘qotilishi ham aktiv ($P \\cdot R$), ham reaktiv ($Q \\cdot X$) '
                         'quvvat oqimiga bog‘liq.\n'
                         '- **GOST 32144-2013** bo‘yicha $0{,}4\\text{ kV}$ tarmoqda kuchlanish og‘ishi '
                         'normal rejimda **$\\pm 5\\%$** dan oshmasligi kerak.\n'
                         '- **RPN** transformatorni o‘chirmasdan avtomatik, **PBV** esa faqat o‘chirib '
                         'qo‘lda rostlaydi.',
                   'ru': '## Цель урока\n'
                         'Освоить расчёт потерь напряжения ($\\Delta U\\%$), нормы качества электроэнергии '
                         'по **ГОСТ 32144-2013** и регулирование напряжения (РПН, ПБВ, УКРМ).\n'
                         '\n'
                         '$$\\Delta U = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{ном}}}, \\qquad \\Delta '
                         'U\\% = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{ном}}^2} \\cdot 100\\%$$\n'
                         '\n'
                         '![Рис. 7.1. Профиль напряжения, ГОСТ 32144-2013 и регулирование '
                         'РПН](/lessons/electrical/dars07_rasm01.png)\n'
                         '\n'
                         '> **Задача 7.1:** Для ВЛ 110 кВ 40 км АС-120 ($R = 9{,}76\\ \\Omega$, $X = '
                         '16{,}60\\ \\Omega$, $P = 25\\text{ МВт}$, $Q = 15\\text{ МВАр}$): $\\Delta U = '
                         '4{,}48\\text{ кВ}$ ($4{,}07\\%$).',
                   'en': '## Lesson Objective\n'
                         'Calculate three-phase voltage drop ($\\Delta U\\%$), apply **GOST 32144-2013** '
                         'power quality limits, and regulate voltage via OLTC (RPN), off-circuit tap '
                         'changers (PBV), and capacitor banks.\n'
                         '\n'
                         '$$\\Delta U = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{nom}}}, \\qquad \\Delta '
                         'U\\% = \\frac{P \\cdot R + Q \\cdot X}{U_{\\text{nom}}^2} \\cdot 100\\%$$\n'
                         '\n'
                         '![Figure 7.1. Voltage drop profile, GOST 32144-2013 ±5% band, and OLTC '
                         'regulation](/lessons/electrical/dars07_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 7.1:** $40\\text{ km}$ $110\\text{ kV}$ AS-120 line ($R = '
                         '9.76\\ \\Omega$, $X = 16.60\\ \\Omega$, $P = 25\\text{ MW}$, $Q = 15\\text{ '
                         'MVAr}$): $\\Delta U = 4.48\\text{ kV}$ ($4.07\\%$).'},
  'quiz_data': [{'id': 'e7_q1',
                 'question_i18n': {'uz': 'GOST 32144-2013 bo‘yicha 0,4 kV tarmoqda kuchlanish og‘ishining '
                                         'normal va cheklangan chegaralari qancha?',
                                   'ru': 'Каковы нормальные и предельно допустимые отклонения напряжения в '
                                         'сети 0,4 кВ по ГОСТ 32144-2013?',
                                   'en': 'What are the normal and maximum voltage deviation limits at 0.4 kV '
                                         'per GOST 32144-2013?'},
                 'options_i18n': {'uz': ['Normal ±1%, cheklangan ±2%',
                                         'Normal ±5%, cheklangan ±10%',
                                         'Normal ±10%, cheklangan ±20%',
                                         'Normal ±15%, cheklangan ±25%'],
                                  'ru': ['Норма ±1%, предел ±2%',
                                         'Норма ±5%, предел ±10%',
                                         'Норма ±10%, предел ±20%',
                                         'Норма ±15%, предел ±25%'],
                                  'en': ['Normal ±1%, max ±2%',
                                         'Normal ±5%, max ±10%',
                                         'Normal ±10%, max ±20%',
                                         'Normal ±15%, max ±25%']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'GOST 32144-2013 bo‘yicha normal ±5% (209–231 V), cheklangan '
                                            '±10% (198–242 V).',
                                      'ru': 'По ГОСТ 32144-2013: ±5% в норме и ±10% предельно.',
                                      'en': 'GOST 32144-2013 sets ±5% normal and ±10% maximum limits.'}},
                {'id': 'e7_q2',
                 'question_i18n': {'uz': 'RPN va PBV kuchlanish rostlash qurilmalarining asosiy farqi '
                                         'nimada?',
                                   'ru': 'В чём главное отличие устройств регулирования напряжения РПН и '
                                         'ПБВ?',
                                   'en': 'What is the key difference between RPN (OLTC) and PBV (DETC) '
                                         'transformer tap changers?'},
                 'options_i18n': {'uz': ['Farqi yo‘q',
                                         'RPN transformatorni o‘chirmasdan yuklama ostida avtomatik '
                                         'rostlaydi, PBV esa faqat o‘chirib qo‘lda sozlanadi',
                                         'PBV faqat 500 kV da bo‘ladi',
                                         'RPN faqat doimiy tokda ishlaydi'],
                                  'ru': ['Разницы нет',
                                         'РПН регулирует автоматически под нагрузкой без отключения, а ПБВ — '
                                         'только вручную после отключения',
                                         'ПБВ только на 500 кВ',
                                         'РПН работает на DC'],
                                  'en': ['No difference',
                                         'RPN adjusts automatically under load; PBV requires de-energizing '
                                         'the transformer for manual adjustment',
                                         'PBV is 500 kV only',
                                         'RPN is DC only']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'RPN 35–110 kV da yuklama ostida ±16%, PBV esa 10/0,4 kV da '
                                            'tarmoqdan uzib ±5% rostlaydi.',
                                      'ru': 'РПН работает под нагрузкой (±16% на 35–110 кВ), ПБВ — без '
                                            'возбуждения (±5% на 10/0,4 кВ).',
                                      'en': 'RPN operates live under load (±16%); PBV requires switching off '
                                            'the transformer (±5%).'}},
                {'id': 'e7_q3',
                 'question_i18n': {'uz': '110 kV liniya (R = 9,76 Ω, X = 16,60 Ω) orqali P = 25 MVt va Q = '
                                         '15 MVAr uzatilmoqda. Kuchlanish yo‘qotilishi ΔU% qancha?',
                                   'ru': 'По линии 110 кВ (R = 9,76 Ом, X = 16,60 Ом) передаётся P = 25 МВт '
                                         'и Q = 15 МВАр. Чему равно ΔU%?',
                                   'en': 'A 110 kV line (R = 9.76 Ω, X = 16.60 Ω) carries P = 25 MW and Q = '
                                         '15 MVAr. What is ΔU%?'},
                 'options_i18n': {'uz': ['1,50%', '4,07%', '8,90%', '14,2%'],
                                  'ru': ['1,50%', '4,07%', '8,90%', '14,2%'],
                                  'en': ['1.50%', '4.07%', '8.90%', '14.2%']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ΔU = (25×9,76 + 15×16,60) / 110 = 493 / 110 = 4,48 kV → (4,48 / '
                                            '110)×100% = 4,07%.',
                                      'ru': 'ΔU = 4,48 кВ; ΔU% = 4,07% (норма).',
                                      'en': 'ΔU = 4.48 kV → ΔU% = 4.07% (well within limits).'}},
                {'id': 'e7_q4',
                 'question_i18n': {'uz': 'GOST 32144-2013 bo‘yicha 50 Hz chastota og‘ishining normal (95% '
                                         'vaqt) chegarasi qancha?',
                                   'ru': 'Каков нормальный допуск отклонения частоты 50 Гц (95% времени) по '
                                         'ГОСТ 32144-2013?',
                                   'en': 'What is the normal frequency deviation limit (95% of time) at 50 '
                                         'Hz under GOST 32144-2013?'},
                 'options_i18n': {'uz': ['±0,2 Hz', '±1,0 Hz', '±2,5 Hz', '±5,0 Hz'],
                                  'ru': ['±0,2 Гц', '±1,0 Гц', '±2,5 Гц', '±5,0 Гц'],
                                  'en': ['±0.2 Hz', '±1.0 Hz', '±2.5 Hz', '±5.0 Hz']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Normal chegara ±0,2 Hz (95% vaqt), cheklangan chegara ±0,4 Hz '
                                            '(100% vaqt).',
                                      'ru': 'Норма ±0,2 Гц (95% времени), предел ±0,4 Гц (100% времени).',
                                      'en': '±0.2 Hz for 95% of the time and ±0.4 Hz for 100% of the time.'}},
                {'id': 'e7_q5',
                 'question_i18n': {'uz': 'Kondensator batareyasi (UKRM) o‘rnatish liniya oxiridagi '
                                         'kuchlanishni qaysi mexanizm orqali ko‘taradi?',
                                   'ru': 'За счёт какого механизма установка конденсаторов (УКРМ) повышает '
                                         'напряжение в конце линии?',
                                   'en': 'By what mechanism does installing a capacitor bank (UKRM) raise '
                                         'end-of-line voltage?'},
                 'options_i18n': {'uz': ['Aktiv quvvat P ni nolga tushiradi',
                                         'Reaktiv quvvat Q ni kamaytirib Q·X kuchlanish yo‘qotishini '
                                         'qisqartiradi',
                                         'Chastotani oshiradi',
                                         'Liniya uzunligini qisqartiradi'],
                                  'ru': ['Обнуляет P',
                                         'Снижает реактивную мощность Q и сокращает составляющую потерь Q·X',
                                         'Повышает частоту',
                                         'Укорачивает линию'],
                                  'en': ['Zeroes active power P',
                                         'Reduces reactive power Q, shrinking the Q·X voltage drop term',
                                         'Raises frequency',
                                         'Shortens line length']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ΔU = (P·R + Q·X)/U_nom formulasida Q kamayishi Q·X '
                                            'qo‘shiluvchisini bevosita qisqartiradi.',
                                      'ru': 'Уменьшение Q снижает падение напряжения Q·X / U_ном.',
                                      'en': 'Lowering Q directly shrinks the inductive voltage drop term Q·X '
                                            '/ U_nom.'}}]},
 {'order_index': 8,
  'title_i18n': {'uz': '8-dars. Elektr tarmoqlarida quvvat va energiya isroflarini hisoblash',
                 'ru': 'Урок 8. Расчёт потерь мощности и электроэнергии в электрических сетях',
                 'en': 'Lesson 8. Power and Annual Energy Loss Calculations in Electrical Grids'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Havo liniyalari va kuch transformatorlaridagi aktiv hamda reaktiv quvvat '
                         'isroflarini ($\\Delta P$, $\\Delta Q$), shuningdek maksimal isroflar vaqti '
                         '($\\tau$) yordamida yillik elektr energiyasi isroflarini ($\\Delta W$) hisoblashni '
                         'o‘rganish.\n'
                         '\n'
                         '## 8.1. Elektr energiyasi uzatishda nima uchun yo‘qoladi?\n'
                         'Elektr energiyasi stansiyadan iste’molchigacha yetib kelguncha uning ma’lum qismi '
                         '(O‘zbekiston tarmoqlarida o‘rtacha **10–13%**) liniya simlari va '
                         'transformatorlarni qizdirishga sarflanadi. Bu **texnik isroflar** deyiladi. Ularni '
                         'aniq hisoblash har bir ETT loyihasining (NavDKTU, 2026) va energiya auditining '
                         'majburiy qismidir.\n'
                         '\n'
                         '![8.1-rasm. 20 MVt quvvatni 50 km ga uzatishda tarmoq kuchlanishini 35 kV dan '
                         '110–220 kV ga oshirish isrofni keskin '
                         'kamaytiradi](/lessons/electrical/dars08_rasm01.png)\n'
                         '\n'
                         '## 8.2. Liniya va transformatorlardagi quvvat isroflari\n'
                         'Elektr uzatish liniyasidagi aktiv ($\\Delta P_{\\text{lin}}$) va reaktiv ($\\Delta '
                         'Q_{\\text{lin}}$) quvvat isroflari to‘la quvvat kvadratiga to‘g‘ri, kuchlanish '
                         'kvadratiga esa teskari proporsionaldir:\n'
                         '\n'
                         '$$\\Delta P_{\\text{lin}} = \\frac{P^2 + Q^2}{U_{\\text{nom}}^2} \\cdot R, \\qquad '
                         '\\Delta P_{\\text{tr}} = n \\cdot \\Delta P_0 + \\frac{1}{n} \\cdot \\Delta P_q '
                         '\\cdot \\left(\\frac{S_{\\max}}{S_{\\text{nom}}}\\right)^2$$\n'
                         '\n'
                         'Bu yerda: $n$ — parallel ishlayotgan transformatorlar soni ($1$ yoki $2$); '
                         '$\\Delta P_0$ — salt yurish isrofi; $\\Delta P_q$ — qisqa tutashuv isrofi. Liniya '
                         'reaktiv isrofi $\\Delta Q_{\\text{lin}}$ da $R$ o‘rniga $X$ qo‘yiladi.\n'
                         '\n'
                         '## 8.3. Yillik elektr energiyasi isrofi ($\\Delta W$) va $\\tau$ vaqti\n'
                         'Yuqoridagi formulalar faqat eng yuqori (pik) yuklamadagi bir lahzalik quvvat '
                         'isrofini ($\\Delta P_{\\max}$) beradi. Yil davomida yuklama o‘zgarib turgani uchun '
                         'yillik energiya isrofini topishda **maksimal isroflar vaqti ($\\tau$)** '
                         'qo‘llaniladi:\n'
                         '\n'
                         '$$\\tau = \\left(0{,}124 + \\frac{T_{\\max}}{10\\,000}\\right)^2 \\cdot 8760$$\n'
                         '$$\\Delta W_{\\text{yil}} = \\Delta P_{\\text{lin}} \\cdot \\tau + n \\cdot '
                         '\\Delta P_0 \\cdot 8760 + \\Delta P_{\\text{yuk,tr}} \\cdot \\tau$$\n'
                         '\n'
                         '*Muhim qoida:* Transformatorning salt yurish isrofi ($\\Delta P_0$) yil bo‘yi '
                         'uzluksiz **8 760 soat** davom etadi, yuklama isroflari esa **$\\tau$ soatga** '
                         'ko‘paytiriladi!\n'
                         '\n'
                         '## 8.4. Amaliy masalalar\n'
                         '\n'
                         '> **8.1-amaliy masala. 110 kV liniyadagi quvvat va yillik energiya isrofi**\n'
                         '> **Sharti:** 7.1-masaladagi $40\\text{ km}$ $110\\text{ kV}$ liniya ($R = '
                         '9{,}76\\ \\Omega$) orqali $P = 25\\text{ MVt}$ va $Q = 15\\text{ MVAr}$ '
                         'uzatilmoqda ($T_{\\max} = 5\\,000\\text{ soat/yil}$). Liniyaning pik quvvat isrofi '
                         'va yillik energiya isrofini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Aktiv quvvat isrofi: $\\Delta P_{\\text{lin}} = \\dfrac{25^2 + 15^2}{110^2} '
                         '\\times 9{,}76 = \\dfrac{850}{12\\,100} \\times 9{,}76 = 0{,}686\\text{ MVt}$ '
                         '($686\\text{ kVt}$, ya’ni **$2{,}74\\%$**).\n'
                         '> 2. Maksimal isroflar vaqti: $\\tau = (0{,}124 + 0{,}500)^2 \\times 8\\,760 = '
                         '0{,}3894 \\times 8\\,760 = 3\\,411\\text{ soat/yil}$.\n'
                         '> 3. Yillik energiya isrofi: $\\Delta W_{\\text{lin}} = 0{,}686 \\times 3\\,411 = '
                         '2\\,340\\text{ MVt}\\cdot\\text{soat/yil}$.\n'
                         '\n'
                         '> **8.2-amaliy masala. $2 \\times 16\\text{ MVA}$ nimstansiyada transformator '
                         'isroflari**\n'
                         '> **Sharti:** 2 ta TDN-16000/110 transformator ($\\Delta P_0 = 19\\text{ kVt}$, '
                         '$\\Delta P_q = 85\\text{ kVt}$) $S_{\\max} = 21{,}5\\text{ MVA}$ yuklama bilan '
                         '($\\tau = 3\\,411\\text{ soat}$) ishlamoqda. Yillik energiya isrofini toping.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Salt yurish isrofi: $2 \\times 19 \\times 8\\,760 = 332\\,880\\text{ '
                         'kVt}\\cdot\\text{soat/yil}$.\n'
                         '> 2. Yuklama isrofi (pik): $\\frac{1}{2} \\times 85 \\times (21{,}5 / 16)^2 = '
                         '42{,}5 \\times 1{,}806 = 76{,}7\\text{ kVt}$.\n'
                         '> 3. Yuklama energiya isrofi: $76{,}7 \\times 3\\,411 = 261\\,624\\text{ '
                         'kVt}\\cdot\\text{soat/yil}$.\n'
                         '> 4. Jami transformator isrofi: $332{,}9 + 261{,}6 = 594{,}5\\text{ '
                         'MVt}\\cdot\\text{soat/yil}$.\n'
                         '\n'
                         '## 8-dars bo‘yicha xulosa\n'
                         '- Liniya isrofi yuklama kvadratiga to‘g‘ri, kuchlanish kvadratiga esa teskari '
                         'proporsionaldir.\n'
                         '- Transformator salt yurish isrofi ($\\Delta P_0$) yiliga **8 760 soat**, yuklama '
                         'isrofi esa **$\\tau$ soat** bo‘yicha hisoblanadi.\n'
                         '- Isroflarni kamaytirishning eng samarali usullari: $\\cos\\varphi$ ni oshirish, '
                         'sim kesimini kattalashtirish va kam yuklamada 1 ta transformatorni o‘chirish.',
                   'ru': '## Цель урока\n'
                         'Научиться рассчитывать потери мощности ($\\Delta P, \\Delta Q$) и годовые потери '
                         'электроэнергии ($\\Delta W$) в ЛЭП и трансформаторах через время максимальных '
                         'потерь ($\\tau$).\n'
                         '\n'
                         '![Рис. 8.1. Снижение потерь при повышении напряжения с 35 до 110–220 '
                         'кВ](/lessons/electrical/dars08_rasm01.png)\n'
                         '\n'
                         '$$\\Delta P_{\\text{л}} = \\frac{P^2 + Q^2}{U_{\\text{ном}}^2} \\cdot R, \\qquad '
                         '\\tau = \\left(0{,}124 + \\frac{T_{\\max}}{10\\,000}\\right)^2 \\cdot 8760$$\n'
                         '\n'
                         '> **Задача 8.1:** Для ВЛ 110 кВ 40 км ($P = 25\\text{ МВт}$, $Q = 15\\text{ '
                         'МВАр}$, $T_{\\max} = 5000\\text{ ч}$): $\\Delta P_{\\text{л}} = 686\\text{ кВт}$, '
                         '$\\tau = 3411\\text{ ч}$, $\\Delta W_{\\text{л}} = 2340\\text{ '
                         'МВт}\\cdot\\text{ч/год}$.',
                   'en': '## Lesson Objective\n'
                         'Calculate active/reactive power losses ($\\Delta P, \\Delta Q$) and annual energy '
                         'losses ($\\Delta W$) in lines and transformers using the equivalent loss-hours '
                         'method ($\\tau$).\n'
                         '\n'
                         '![Figure 8.1. Line loss reduction when raising voltage from 35 kV to 110–220 '
                         'kV](/lessons/electrical/dars08_rasm01.png)\n'
                         '\n'
                         '$$\\Delta P_{\\text{line}} = \\frac{P^2 + Q^2}{U_{\\text{nom}}^2} \\cdot R, '
                         '\\qquad \\tau = \\left(0.124 + \\frac{T_{\\max}}{10\\,000}\\right)^2 \\cdot '
                         '8760$$\n'
                         '\n'
                         '> **Worked Example 8.1:** $40\\text{ km}$ $110\\text{ kV}$ line ($P = 25\\text{ '
                         'MW}$, $Q = 15\\text{ MVAr}$, $T_{\\max} = 5000\\text{ h}$): $\\Delta P = '
                         '686\\text{ kW}$, $\\tau = 3411\\text{ h}$, $\\Delta W = 2340\\text{ MWh/yr}$.'},
  'quiz_data': [{'id': 'e8_q1',
                 'question_i18n': {'uz': 'Liniyadagi yuklama (P va Q) 2 baravar kamaysa, liniyadagi aktiv '
                                         'quvvat isrofi necha baravar kamayadi?',
                                   'ru': 'Во сколько раз снизятся активные потери мощности в линии при '
                                         'уменьшении нагрузки в 2 раза?',
                                   'en': 'If line load drops by half (2×), by what factor do active line '
                                         'power losses decrease?'},
                 'options_i18n': {'uz': ['2 baravar', '4 baravar', '8 baravar', 'O‘zgarmaydi'],
                                  'ru': ['В 2 раза', 'В 4 раза', 'В 8 раз', 'Не изменятся'],
                                  'en': ['2×', '4×', '8×', 'Unchanged']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ΔP_lin = (P² + Q²)/U² · R — yuklama kvadratiga bog‘liq bo‘lgani '
                                            'uchun 2² = 4 baravar kamayadi.',
                                      'ru': 'Потери пропорциональны квадрату нагрузки — снижение в 2² = 4 '
                                            'раза.',
                                      'en': 'Losses scale quadratically with load, so halving load reduces '
                                            'losses by 2² = 4×.'}},
                {'id': 'e8_q2',
                 'question_i18n': {'uz': 'Yillik elektr energiyasi isrofini hisoblashda transformatorning '
                                         'salt yurish isrofi (ΔP_0) necha soatga ko‘paytiriladi?',
                                   'ru': 'На сколько часов в год умножаются потери холостого хода '
                                         'трансформатора (ΔP_0) при расчёте ΔW?',
                                   'en': 'How many hours per year are transformer no-load losses (ΔP_0) '
                                         'multiplied by in annual loss calculations?'},
                 'options_i18n': {'uz': ['τ soatga', 'T_max soatga', '8 760 soatga', '4 380 soatga'],
                                  'ru': ['На τ часов', 'На T_max часов', 'На 8 760 часов', 'На 4 380 часов'],
                                  'en': ['τ hours', 'T_max hours', '8,760 hours', '4,380 hours']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': 'Salt yurish isrofi transformator tarmoqda turgan barcha 8 760 '
                                            'soatda uzluksiz davom etadi; faqat yuklama isroflari τ ga '
                                            'ko‘paytiriladi.',
                                      'ru': 'Холостой ход действует непрерывно 8 760 ч/год, а нагрузочные '
                                            'потери умножаются на τ.',
                                      'en': 'No-load core loss is continuous for all 8,760 hours/year; only '
                                            'load losses multiply by τ.'}},
                {'id': 'e8_q3',
                 'question_i18n': {'uz': 'T_max = 5 000 soat/yil bo‘lganda maksimal isroflar vaqti τ = '
                                         '(0,124 + T_max/10000)² · 8760 nechaga teng?',
                                   'ru': 'Чему равно время максимальных потерь τ при T_max = 5 000 ч/год?',
                                   'en': 'What is the maximum loss time τ when T_max = 5,000 h/yr?'},
                 'options_i18n': {'uz': ['1 500 soat/yil',
                                         '3 411 soat/yil',
                                         '5 000 soat/yil',
                                         '8 760 soat/yil'],
                                  'ru': ['1 500 ч/год', '3 411 ч/год', '5 000 ч/год', '8 760 ч/год'],
                                  'en': ['1,500 h/yr', '3,411 h/yr', '5,000 h/yr', '8,760 h/yr']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': '(0,124 + 0,500)² × 8760 = 0,3894 × 8760 = 3 411 soat/yil.',
                                      'ru': '(0,124 + 0,500)² × 8760 = 3 411 ч/год.',
                                      'en': '(0.124 + 0.500)² × 8,760 = 3,411 h/yr.'}},
                {'id': 'e8_q4',
                 'question_i18n': {'uz': 'Tungi kam yuklamada 2 transformatorli nimstansiyada bitta '
                                         'transformatorni vaqtincha o‘chirish qaysi isrofni tejaydi?',
                                   'ru': 'Какие потери экономит временное отключение одного из двух '
                                         'трансформаторов при малой ночной нагрузке?',
                                   'en': 'Temporarily switching off one transformer at a 2-transformer '
                                         'substation during light night load saves which loss?'},
                 'options_i18n': {'uz': ['Salt yurish (po‘lat) isrofi ΔP_0 ni',
                                         'Liniya korona isrofini',
                                         'Kabel qizishini',
                                         'Chastota og‘ishini'],
                                  'ru': ['Потери холостого хода (в стали) ΔP_0',
                                         'Потери на корону',
                                         'Нагрев кабеля',
                                         'Отклонение частоты'],
                                  'en': ['No-load core losses ΔP_0',
                                         'Line corona losses',
                                         'Cable heating',
                                         'Frequency drift']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'Kam yuklamada bitta transformatorni o‘chirish uning doimiy salt '
                                            'yurish isrofi ΔP_0 ni butunlay yo‘qotadi.',
                                      'ru': 'Отключение второго трансформатора на малой нагрузке устраняет '
                                            'его постоянные потери ΔP_0.',
                                      'en': 'De-energizing the second unit eliminates its continuous core '
                                            'no-load loss ΔP_0.'}},
                {'id': 'e8_q5',
                 'question_i18n': {'uz': '20 MVt quvvatni 50 km ga uzatishda kuchlanishni 35 kV dan 110 kV '
                                         'ga oshirish aktiv isrofni taxminan qanchadan qanchagacha '
                                         'tushiradi?',
                                   'ru': 'Примерно с какого до какого уровня снижаются потери при передаче '
                                         '20 МВт на 50 км при переходе с 35 кВ на 110 кВ?',
                                   'en': 'Roughly how much does active power loss drop when shifting 20 MW '
                                         'over 50 km from 35 kV to 110 kV?'},
                 'options_i18n': {'uz': ['19,9% dan 2,0% gacha',
                                         '50% dan 45% gacha',
                                         '5% dan 4% gacha',
                                         'O‘zgarmaydi'],
                                  'ru': ['С 19,9% до 2,0%', 'С 50% до 45%', 'С 5% до 4%', 'Не меняется'],
                                  'en': ['From ~19.9% down to ~2.0%',
                                         'From 50% to 45%',
                                         'From 5% to 4%',
                                         'Unchanged']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'ΔP ~ 1/U² qonuniyatiga ko‘ra 35 kV dagi ~19,92% isrof 110 kV da '
                                            '2,02% gacha (qariyb 10 barobar) tushadi.',
                                      'ru': 'По закону ΔP ~ 1/U² потери падают почти в 10 раз: с 19,92% до '
                                            '2,02%.',
                                      'en': 'Per ΔP ∝ 1/U², losses drop nearly 10× from ~19.92% at 35 kV to '
                                            '~2.02% at 110 kV.'}}]},
 {'order_index': 9,
  'title_i18n': {'uz': '9-dars. Qisqa tutashuv toklari, rele himoyasi (RZA) va elektr xavfsizligi',
                 'ru': 'Урок 9. Токи короткого замыкания, релейная защита (РЗА) и электробезопасность',
                 'en': 'Lesson 9. Short-Circuit Currents, Relay Protection (RZA), and Electrical Safety'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Qisqa tutashuv (**QT**) turlari va xavfini tushunish, avtomatik o‘chirgich va rele '
                         'himoyasining (**RZA**) ishlash tamoyilini bilish hamda **PUE** bo‘yicha yerga '
                         'ulash va elektr xavfsizligi qoidalarini o‘zlashtirish.\n'
                         '\n'
                         '## 9.1. Qisqa tutashuv (QT) nima va u nima uchun xavfli?\n'
                         '**Qisqa tutashuv (QT)** — izolyatsiya shikastlanishi yoki tasodifiy ulanish '
                         'tufayli turli fazalar orasida (yoki faza bilan yer/nol orasida) juda kichik '
                         'qarshilikli yo‘l paydo bo‘lishidir. Bunda tok kuchi normal ishchi tokdan **10–50 '
                         'baravar** oshib, minglab Amperga yetadi! Agar QT **0,1–0,5 soniya** ichida '
                         'uzilmasa, simlar erib yong‘in chiqadi va transformatorlar portlab ketishi mumkin.\n'
                         '\n'
                         '- **$K^{(3)}$ (uch fazali):** eng og‘ir simmetrik QT (uskuna tanlashda asosiy '
                         'hisob);\n'
                         '- **$K^{(2)}$ (ikki fazali):** ikki faza o‘zaro tutashishi;\n'
                         '- **$K^{(1)}$ (bir fazali yerga/nolga):** eng ko‘p uchraydigan (**70–80%** '
                         'holatda).\n'
                         '\n'
                         '**Uch fazali qisqa tutashuv toki va zarba toki:**\n'
                         '\n'
                         '$$I_q^{(3)} = \\frac{U_{\\text{o‘rt}}}{\\sqrt{3} \\cdot \\sqrt{R_\\Sigma^2 + '
                         'X_\\Sigma^2}}, \\qquad i_{\\text{zarb}} = \\sqrt{2} \\cdot k_{\\text{zarb}} \\cdot '
                         'I_q^{(3)}$$\n'
                         '\n'
                         'Bu yerda: $R_\\Sigma, X_\\Sigma$ — manbadan QT nuqtasigacha bo‘lgan umumiy '
                         'qarshilik ($\\Omega$); $k_{\\text{zarb}} = 1{,}3\\text{--}1{,}8$ — zarba '
                         'koeffitsiyenti (elektrodinamik mustahkamlikni tekshirish uchun).\n'
                         '\n'
                         '## 9.2. Rele himoyasi va avtomatika (RZA) hamda o‘chirgichlar\n'
                         'Elektr tarmog‘ining «immunitet tizimi» — bu **Rele himoyasi va avtomatika (RZA)** '
                         'hamda avtomatik o‘chirgichlardir. RZA ga **4 ta qat’iy talab** qo‘yiladi:\n'
                         '1. **Selektivlik** — faqat avariya bo‘lgan uchastkani o‘chirib, sog‘lom qismlarni '
                         'qoldirish;\n'
                         '2. **Tezkorlik** — millisoniyalarda ishlash;\n'
                         '3. **Sezgirlik** — eng uzoq nuqtadagi kichik QT ni ham sezish;\n'
                         '4. **Ishonchlilik** — kerak paytda rad etmaslik, tinch paytda yolg‘on '
                         'ishlamaslik.\n'
                         '\n'
                         '| Himoya qurilmasi | Kuchlanish darajasi | Vazifasi va qo‘llanilishi |\n'
                         '|---|---|---|\n'
                         '| **Avtomatik o‘chirgich (MCB/MCCB)** | 0,23 / 0,4 kV | O‘ta yuklanish (issiq) va '
                         'qisqa tutashuvdan (magnit) himoya |\n'
                         '| **UZO / Difavtomat (RCD)** | 0,23 / 0,4 kV | **30 mA** sizish tokida **0,04 '
                         'soniyada** o‘chirib insonni tok urishidan saqlaydi |\n'
                         '| **Vakuumli / Elegaz ($\\text{SF}_6$) o‘chirgich** | 6–500 kV | Yuqori '
                         'kuchlanishli nimstansiyalarda katta QT tokini yoyi bilan uzish |\n'
                         '| **Tok o‘chirish (MTZ) va Differensial himoya** | 6–500 kV (RZA) | Liniya va '
                         'transformatorlarni mikroprotsessorli relelar bilan himoyalash |\n'
                         '\n'
                         '![9.1-rasm. Qisqa tutashuv, RZA selektivlik zonasi va elektr xavfsizligi '
                         '(PUE)](/lessons/electrical/dars09_rasm01.png)\n'
                         '\n'
                         '## 9.3. Elektr xavfsizligi va yerga ulash (PUE)\n'
                         'Inson tanasi uchun **50 mA ($0{,}05\\text{ A}$)** dan yuqori o‘zgaruvchan tok '
                         'hayot uchun o‘ta xavflidir. Zamonaviy bino va korxonalarda **uchta himoya '
                         'qalqoni** birgalikda ishlaydi:\n'
                         '1. **Himoya yerga ulash (PE):** Barcha metall korpuslarni yerga ulash '
                         '($0{,}4\\text{ kV}$ da PUE me’yori: **$R_{\\text{PE}} \\le 4\\ \\Omega$**);\n'
                         '2. **TN-S / TN-C-S tizimi:** Alohida ishchi nol ($N$) va himoya yerga ulash ($PE$) '
                         'simlari;\n'
                         '3. **UZO (30 mA):** Nam xonalar va rozetkalar uchun majburiy!\n'
                         '\n'
                         '> **Ta’mirlashda elektr xavfsizligining 5 oltin qoidasi (PTB):**\n'
                         '> 1. Tarmoqni barcha tomondan o‘chiring va ko‘rinadigan uzilish hosil qiling;\n'
                         '> 2. Qayta ulanishdan bloklab, *«Ulanmasin! Odamlar ishlamoqda!»* plakatini '
                         'iling;\n'
                         '> 3. Maxsus indikator bilan kuchlanish yo‘qligini tekshiring;\n'
                         '> 4. Ko‘chma yerga ulagich qo‘ying;\n'
                         '> 5. Ish joyini to‘sib, xavfsizlik belgisini o‘rnating.\n'
                         '\n'
                         '## 9.4. Amaliy masalalar\n'
                         '\n'
                         '> **9.1-amaliy masala. 10 kV shinalarda uch fazali qisqa tutashuv tokini topish**\n'
                         '> **Sharti:** 110/10 kV nimstansiyaning $10\\text{ kV}$ ($U_{\\text{o‘rt}} = '
                         '10{,}5\\text{ kV}$) shinalarigacha bo‘lgan umumiy induktiv qarshilik $X_\\Sigma = '
                         '1{,}15\\ \\Omega$ ($R_\\Sigma \\approx 0{,}15\\ \\Omega$). Uch fazali QT tokini va '
                         'zarba tokini ($k_{\\text{zarb}} = 1{,}8$) hisoblang.\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. To‘la qarshilik: $Z_\\Sigma = \\sqrt{0{,}15^2 + 1{,}15^2} = 1{,}16\\ '
                         '\\Omega$.\n'
                         '> 2. QT toki: $I_q^{(3)} = \\dfrac{10{,}5}{1{,}732 \\times 1{,}16} = 5{,}23\\text{ '
                         'kA}$ ($5\\,230\\text{ A}$).\n'
                         '> 3. Zarba toki: $i_{\\text{zarb}} = 1{,}414 \\times 1{,}8 \\times 5{,}23 = '
                         '13{,}3\\text{ kA} \\rightarrow$ kamida **20 kA** uzish qobiliyatli vakuumli '
                         'o‘chirgich tanlanadi.\n'
                         '\n'
                         '> **9.2-amaliy masala. Xonadon avtomati va UZO tanlash**\n'
                         '> **Sharti:** Hammomdagi $2{,}2\\text{ kVt}$ li elektr suv isitkich ($230\\text{ '
                         'V}$) uchun qaysi avtomatik o‘chirgich va UZO tanlanadi?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Ishchi tok: $I = 2\\,200 / 230 = 9{,}57\\text{ A}$.\n'
                         '> 2. Tanlov: **C16 (16 A)** avtomat + **30 mA** (yoki 10 mA) UZO (yoki 16 A / 30 '
                         'mA difavtomat) hamda **$3 \\times 2{,}5\\text{ mm}^2$** mis kabel ($PE$ simi '
                         'bilan).\n'
                         '\n'
                         '## 9-dars bo‘yicha xulosa\n'
                         '- Qisqa tutashuv toki normal tokdan o‘nlab baravar katta bo‘lib, RZA va o‘chirgich '
                         'uni soniyaning ulushida uzishi shart.\n'
                         '- **Selektivlik** — faqat nosoz uchastkani uzib, qolgan iste’molchilarni elektrsiz '
                         'qoldirmaslik tamoyilidir.\n'
                         '- $0{,}4\\text{ kV}$ tarmoqlarda yerga ulash qarshiligi **$R_{\\text{PE}} \\le 4\\ '
                         '\\Omega$** va inson himoyasi uchun **30 mA UZO** qo‘llaniladi.',
                   'ru': '## Цель урока\n'
                         'Изучить расчёт токов короткого замыкания (КЗ), 4 требования к РЗА, аппараты защиты '
                         'и правила электробезопасности (ПУЭ / ПТБ).\n'
                         '\n'
                         '$$I_\\text{к}^{(3)} = \\frac{U_{\\text{ср}}}{\\sqrt{3} \\cdot \\sqrt{R_\\Sigma^2 + '
                         'X_\\Sigma^2}}, \\qquad i_{\\text{уд}} = \\sqrt{2} \\cdot k_{\\text{уд}} \\cdot '
                         'I_\\text{к}^{(3)}$$\n'
                         '\n'
                         '![Рис. 9.1. Короткое замыкание, селективность РЗА и '
                         'электробезопасность](/lessons/electrical/dars09_rasm01.png)\n'
                         '\n'
                         '> **Задача 9.1:** На шинах 10,5 кВ ($Z_\\Sigma = 1{,}16\\ \\Omega$): '
                         '$I_\\text{к}^{(3)} = 5{,}23\\text{ кА}$, $i_{\\text{уд}} = 13{,}3\\text{ кА}$ '
                         '(выключатель $\\ge 20\\text{ кА}$). Заземление $R_{\\text{PE}} \\le 4\\ \\Omega$, '
                         'УЗО 30 мА.',
                   'en': '## Lesson Objective\n'
                         'Master short-circuit current calculations ($K^{(3)}, K^{(1)}$), relay protection '
                         'selectivity, circuit breakers, grounding ($R_{\\text{PE}} \\le 4\\ \\Omega$), and '
                         'RCD (30 mA) safety.\n'
                         '\n'
                         '$$I_k^{(3)} = \\frac{U_{\\text{avg}}}{\\sqrt{3} \\cdot \\sqrt{R_\\Sigma^2 + '
                         'X_\\Sigma^2}}, \\qquad i_{\\text{peak}} = \\sqrt{2} \\cdot k_{\\text{imp}} \\cdot '
                         'I_k^{(3)}$$\n'
                         '\n'
                         '![Figure 9.1. Short-circuit protection selectivity and electrical '
                         'safety](/lessons/electrical/dars09_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 9.1:** On a $10.5\\text{ kV}$ bus ($Z_\\Sigma = 1.16\\ '
                         '\\Omega$): $I_k^{(3)} = 5.23\\text{ kA}$, $i_{\\text{peak}} = 13.3\\text{ kA}$ '
                         '(select $\\ge 20\\text{ kA}$ vacuum breaker).'},
  'quiz_data': [{'id': 'e9_q1',
                 'question_i18n': {'uz': 'Rele himoyasi va avtomatikasining (RZA) «selektivlik» talabi '
                                         'nimani anglatadi?',
                                   'ru': 'Что означает требование «селективности» релейной защиты и '
                                         'автоматики (РЗА)?',
                                   'en': "What does the 'selectivity' requirement of relay protection (RZA) "
                                         'mean?'},
                 'options_i18n': {'uz': ['Butun shaharni birdan o‘chirish',
                                         'Faqat avariya sodir bo‘lgan uchastkani uzib, qolgan sog‘lom '
                                         'qismlarni elektr bilan qoldirish',
                                         'Faqat kunduzi ishlash',
                                         'Kuchlanishni 2 baravar oshirish'],
                                  'ru': ['Отключить весь город сразу',
                                         'Отключить только повреждённый участок, оставив исправную часть '
                                         'сети в работе',
                                         'Работать только днём',
                                         'Удвоить напряжение'],
                                  'en': ['Shut down the entire city',
                                         'Isolate only the faulted section while keeping healthy parts '
                                         'energized',
                                         'Operate only in daytime',
                                         'Double the voltage']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Selektivlik — tarmoqning faqat shikastlangan qismini aniq uzish '
                                            'tamoyilidir.',
                                      'ru': 'Селективность обеспечивает отключение исключительно '
                                            'повреждённого элемента сети.',
                                      'en': 'Selectivity ensures only the faulted circuit trips, preserving '
                                            'supply to all healthy feeders.'}},
                {'id': 'e9_q2',
                 'question_i18n': {'uz': 'Oddiy avtomatik o‘chirgich (MCB) va UZO (RCD) o‘rtasidagi asosiy '
                                         'vazifa farqi nimada?',
                                   'ru': 'В чём основное отличие назначения обычного автомата (MCB) и УЗО '
                                         '(RCD)?',
                                   'en': 'What is the core functional difference between an MCB and an RCD '
                                         '(UZO)?'},
                 'options_i18n': {'uz': ['MCB simni o‘ta yuklanish va QT dan, UZO (30 mA) esa insonni sizish '
                                         'tokidan (tok urishidan) himoya qiladi',
                                         'Ikkalasi bir xil',
                                         'UZO faqat 110 kV da ishlaydi',
                                         'MCB faqat yerga ulaydi'],
                                  'ru': ['MCB защищает кабель от перегрузки и КЗ, а УЗО (30 мА) — человека '
                                         'от поражения током утечки',
                                         'Они одинаковы',
                                         'УЗО только на 110 кВ',
                                         'MCB только заземляет'],
                                  'en': ['MCB protects cables from overload/short-circuit; RCD (30 mA) '
                                         'protects humans from earth leakage shock',
                                         'They are identical',
                                         'RCD is 110 kV only',
                                         'MCB only grounds']},
                 'correct_index': 0,
                 'explanation_i18n': {'uz': 'MCB o‘ta yuklanish/QT dan simni, UZO (30 mA, 0,04 s) esa inson '
                                            'hayotini himoya qiladi.',
                                      'ru': 'MCB защищает проводку от перегрузки и КЗ, а УЗО 30 мА спасает '
                                            'жизнь человека при утечке.',
                                      'en': 'MCB protects wiring against overcurrent; 30 mA RCD trips in '
                                            '0.04 s to prevent electrocution.'}},
                {'id': 'e9_q3',
                 'question_i18n': {'uz': 'Inson tanasi uchun necha milliamperdan (mA) yuqori o‘zgaruvchan '
                                         'tok hayot uchun o‘ta xavfli hisoblanadi?',
                                   'ru': 'Какой переменный ток (в мА) считается смертельно опасным для '
                                         'человека?',
                                   'en': 'Above what AC current (mA) is electrical shock considered '
                                         'life-threatening to humans?'},
                 'options_i18n': {'uz': ['5 mA', '10 mA', '50 mA (0,05 A)', '500 mA'],
                                  'ru': ['5 мА', '10 мА', '50 мА (0,05 А)', '500 мА'],
                                  'en': ['5 mA', '10 mA', '50 mA (0.05 A)', '500 mA']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': '50 mA dan yuqori AC tok yurak fibrillyatsiyasini chaqiradi; '
                                            'shuning uchun inson himoyasiga 30 mA UZO qo‘yiladi.',
                                      'ru': 'Ток выше 50 мА смертельно опасен, поэтому для защиты людей '
                                            'применяют УЗО на 30 мА.',
                                      'en': 'AC current above 50 mA can cause fatal ventricular '
                                            'fibrillation, hence 30 mA RCD protection.'}},
                {'id': 'e9_q4',
                 'question_i18n': {'uz': '10 kV shinalarda (U_o‘rt = 10,5 kV, Z_Σ = 1,16 Ω) uch fazali qisqa '
                                         'tutashuv toki I_q^(3) taxminan qancha?',
                                   'ru': 'Чему равен ток трёхфазного КЗ на шинах 10 кВ (U_ср = 10,5 кВ, Z_Σ '
                                         '= 1,16 Ом)?',
                                   'en': 'What is the 3-phase short-circuit current on 10 kV busbars (U_avg '
                                         '= 10.5 kV, Z_Σ = 1.16 Ω)?'},
                 'options_i18n': {'uz': ['1,25 kA', '5,23 kA', '13,3 kA', '25,0 kA'],
                                  'ru': ['1,25 кА', '5,23 кА', '13,3 кА', '25,0 кА'],
                                  'en': ['1.25 kA', '5.23 kA', '13.3 kA', '25.0 kA']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'I_q^(3) = 10,5 / (1,732 × 1,16) = 5,23 kA (zarba toki i_zarb = '
                                            '13,3 kA → 20 kA vakuumli o‘chirgich).',
                                      'ru': 'I_q^(3) = 10,5 / (1,732 × 1,16) = 5,23 кА.',
                                      'en': 'I_q^(3) = 10.5 / (1.732 × 1.16) = 5.23 kA (impulse peak 13.3 '
                                            'kA).'}},
                {'id': 'e9_q5',
                 'question_i18n': {'uz': 'Amaliyotda elektr tarmoqlarida qaysi qisqa tutashuv turi eng ko‘p '
                                         '(70–80% holatda) uchraydi?',
                                   'ru': 'Какой вид короткого замыкания встречается в сетях чаще всего '
                                         '(70–80% случаев)?',
                                   'en': 'Which type of short-circuit fault occurs most frequently (70–80% '
                                         'of cases) in power networks?'},
                 'options_i18n': {'uz': ['Uch fazali K^(3)',
                                         'Ikki fazali K^(2)',
                                         'Bir fazali yerga/nolga tutashuv K^(1)',
                                         'To‘rt fazali'],
                                  'ru': ['Трёхфазное K^(3)',
                                         'Двухфазное K^(2)',
                                         'Однофазное на землю/ноль K^(1)',
                                         'Четырёхфазное'],
                                  'en': ['Three-phase K^(3)',
                                         'Two-phase K^(2)',
                                         'Single-phase to ground/neutral K^(1)',
                                         'Four-phase']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': '70–80% holatda bir fazali K^(1) uchraydi, lekin uskunalarni '
                                            'tanlashda eng og‘ir uch fazali K^(3) hisoblanadi.',
                                      'ru': 'В 70–80% случаев происходит однофазное КЗ K^(1), но аппаратуру '
                                            'выбирают по самому тяжёлому K^(3).',
                                      'en': 'Single-line-to-ground faults K^(1) account for 70–80% of '
                                            'faults, while K^(3) governs equipment sizing.'}}]},
 {'order_index': 10,
  'title_i18n': {'uz': '10-dars. Tarmoqni texnik-iqtisodiy taqqoslash, ASKUE va Smart Grid',
                 'ru': 'Урок 10. Технико-экономическое сравнение сетей, АСКУЭ и Smart Grid',
                 'en': 'Lesson 10. Techno-Economic Grid Comparison, AMI (ASKUE), and Smart Grids'},
  'content_i18n': {'uz': '## Dars maqsadi\n'
                         'Elektr tarmog‘i variantlarini **keltirilgan yillik xarajatlar ($Z$)** bo‘yicha '
                         'taqqoslashni (NavDKTU ETT, 2026) hamda zamonaviy raqamli energetika (**ASKUE**, '
                         '**SCADA**, **Smart Grid**, **IEC 61850**) tamoyillarini o‘rganish.\n'
                         '\n'
                         '## 10.1. Tarmoq variantlarini texnik-iqtisodiy taqqoslash (NavDKTU ETT)\n'
                         'Tarmoqni loyihalashda odatda 2–3 ta texnik jihatdan yaroqli variant (masalan, 110 '
                         'kV radial sxema va 110 kV halqasimon sxema) ishlab chiqiladi. Eng arzon '
                         'quriladigan variant ko‘pincha katta energiya isrofi berib, 10 yilda qimmatga '
                         'tushib ketadi. Shu sababli elektr energetikasida eng maqbul variant **keltirilgan '
                         'yillik xarajatlar ($Z$) minimumi** bo‘yicha tanlanadi:\n'
                         '\n'
                         '$$Z = E_n \\cdot K + C_{\\text{eksp}}, \\qquad C_{\\text{eksp}} = C_{\\text{am}} + '
                         'C_{\\text{isrof}} \\quad (C_{\\text{isrof}} = \\Delta W_{\\text{yil}} \\cdot '
                         '\\beta)$$\n'
                         '\n'
                         'Bu yerda: $K$ — kapital qo‘yilma (liniya va nimstansiya qurilish narxi); $E_n = '
                         '0{,}12$ — me’yoriy samaradorlik koeffitsiyenti; $C_{\\text{am}}$ — amortizatsiya '
                         'va ta’mirlash ($\\sim 6\\text{--}8\\%$ $K$ dan); $C_{\\text{isrof}}$ — yillik '
                         'energiya isroflari qiymati ($\\beta$ — $1\\text{ kVt}\\cdot\\text{soat}$ narxi). '
                         '**Eng kichik $Z$ ga ega variant g‘olib hisoblanadi!**\n'
                         '\n'
                         '## 10.2. Zamonaviy raqamli energetika: ASKUE, SCADA va Smart Grid\n'
                         'Bugungi O‘zbekiston elektr energetikasi an’anaviy bir tomonlama tarmoqdan ikki '
                         'tomonlama **Aqlli tarmoq (Smart Grid)** ga o‘tmoqda. Uning to‘rtta tayanch '
                         'texnologiyasi:\n'
                         '\n'
                         '| Texnologiya | Amaliy vazifasi va O‘zbekistondagi o‘rni |\n'
                         '|---|---|\n'
                         '| **ASKUE (Aqlli hisoblagichlar)** | Elektr iste’molini masofadan real vaqtda '
                         'o‘lchash, tijorat isroflarini yo‘qotish va quyosh FES dan tarmoqqa sotilgan '
                         'energiyani (ikki tomonlama) hisoblash |\n'
                         '| **SCADA / EMS** | Dispetcher markazidan barcha nimstansiyalar kuchlanishi, '
                         'quvvati va o‘chirgichlarini real vaqtda nazorat qilish va masofadan boshqarish |\n'
                         '| **Taqsimlangan generatsiya + BESS** | Iste’molchilar (prosumerlar) tomidagi '
                         'quyosh FES lari va yirik BESS akkumulyatorlari orqali kechki pik yuklamani '
                         'yumshatish va tarmoq isrofini kamaytirish |\n'
                         '| **Raqamli nimstansiya (IEC 61850)** | Mis kabellar o‘rniga optik tolali aloqa va '
                         'raqamli rele himoyasidan foydalanib, avariyalarni bir necha millisoniyada aniqlash '
                         'va izolyatsiyalash |\n'
                         '\n'
                         '![10.1-rasm. Zamonaviy Smart Grid arxitekturasi va texnik-iqtisodiy mezon '
                         'Z](/lessons/electrical/dars10_rasm01.png)\n'
                         '\n'
                         '> **To‘rtta energetika sohasining o‘zaro bog‘liqligi:**\n'
                         '> Ushbu 4 kitoblik majmuada o‘rgangan barcha yo‘nalishlar aslida bitta yaxlit '
                         'tizimdir: **Issiqlik energetikasi** (1-kitob) va **Quyosh energetikasi** (2-kitob) '
                         'energiya ishlab chiqaradi; **Elektr energetikasi** (4-kitob) uni sifatli va '
                         'isrofsiz yetkazib beradi; **Energiya auditi** (3-kitob) esa barcha bo‘g‘inlarda '
                         'isrofni topib, tizimni tejamkor qiladi!\n'
                         '\n'
                         '## 10.3. Amaliy masalalar\n'
                         '\n'
                         '> **10.1-amaliy masala. Ikki tarmoq variantini keltirilgan xarajat ($Z$) bo‘yicha '
                         'taqqoslash**\n'
                         '> **Sharti:** 1-variant (radial): $K_1 = 40\\text{ mlrd so‘m}$, $C_{\\text{am},1} '
                         '= 2{,}8\\text{ mlrd so‘m/yil}$, yillik isrof $\\Delta W_1 = 3{,}5\\text{ mln '
                         'kVt}\\cdot\\text{soat}$. 2-variant (halqa): $K_2 = 44\\text{ mlrd so‘m}$, '
                         '$C_{\\text{am},2} = 3{,}08\\text{ mlrd so‘m/yil}$, $\\Delta W_2 = 2{,}1\\text{ mln '
                         'kVt}\\cdot\\text{soat}$. $E_n = 0{,}12$ va $\\beta = 1\\,100\\text{ '
                         'so‘m/kVt}\\cdot\\text{soat}$ bo‘lsa, qaysi variant foydali?\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. 1-variant: $C_{\\text{isrof},1} = 3{,}5\\text{ mln} \\times 1\\,100 = '
                         '3{,}85\\text{ mlrd so‘m}$. $Z_1 = 0{,}12 \\times 40 + 2{,}8 + 3{,}85 = 4{,}8 + '
                         '6{,}65 = \\mathbf{11{,}45\\text{ mlrd so‘m/yil}}$.\n'
                         '> 2. 2-variant: $C_{\\text{isrof},2} = 2{,}1\\text{ mln} \\times 1\\,100 = '
                         '2{,}31\\text{ mlrd so‘m}$. $Z_2 = 0{,}12 \\times 44 + 3{,}08 + 2{,}31 = 5{,}28 + '
                         '5{,}39 = \\mathbf{10{,}67\\text{ mlrd so‘m/yil}}$.\n'
                         '>\n'
                         '> **Xulosa:** 2-variant (halqa) qurilishi 4 mlrd qimmatroq bo‘lsa-da, isrofi ancha '
                         'kamligi uchun yiliga **0,78 mlrd so‘m** arzon tushadi va **g‘olib tanlanadi!**\n'
                         '\n'
                         '> **10.2-amaliy masala. Tarmoq isrofini 2% ga kamaytirishning yillik iqtisodiy '
                         'samarasi**\n'
                         '> **Sharti:** Tuman elektr tarmog‘i yiliga $200\\text{ mln kVt}\\cdot\\text{soat}$ '
                         'energiya uzatadi. ASKUE va UKRM joriy etish orqali umumiy isroflar $12\\%$ dan '
                         '$10\\%$ ga tushirildi. Yiliga qancha elektr va pul tejaladi? ($1\\,100\\text{ '
                         'so‘m/kVt}\\cdot\\text{soat}$).\n'
                         '>\n'
                         '> **Yechish:**\n'
                         '> 1. Tejalgan energiya: $200\\text{ mln} \\times 0{,}02 = 4{,}0\\text{ mln '
                         'kVt}\\cdot\\text{soat/yil}$.\n'
                         '> 2. Iqtisodiy samara: $4{,}0\\text{ mln} \\times 1\\,100 = \\mathbf{4{,}4\\text{ '
                         'mlrd so‘m/yil}}$ (hamda **2 308 tonna $\\text{CO}_2$** kamayishi!).\n'
                         '\n'
                         '## 10-dars bo‘yicha xulosa\n'
                         '- Tarmoq variantlari faqat qurilish narxi ($K$) bilan emas, keltirilgan yillik '
                         'xarajat $Z = E_n \\cdot K + C_{\\text{am}} + C_{\\text{isrof}}$ bilan '
                         'taqqoslanadi.\n'
                         '- **ASKUE, SCADA** va raqamli nimstansiyalar (**IEC 61850**) elektr tarmog‘ining '
                         'ishonchliligi va shaffofligini oshiradi.\n'
                         '- **Smart Grid** an’anaviy stansiyalarni quyosh FES, BESS va aqlli iste’molchilar '
                         'bilan yagona tizimga birlashtiradi.',
                   'ru': '## Цель урока\n'
                         'Освоить технико-экономическое сравнение вариантов сетей по приведённым затратам '
                         '($Z$) и принципы современной цифровой энергетики (АСКУЭ, SCADA, Smart Grid, МЭК '
                         '61850).\n'
                         '\n'
                         '$$Z = E_\\text{н} \\cdot K + C_{\\text{ам}} + \\Delta W_{\\text{год}} \\cdot '
                         '\\beta \\rightarrow \\min \\quad (E_\\text{н} = 0{,}12)$$\n'
                         '\n'
                         '![Рис. 10.1. Архитектура Smart Grid и критерий приведённых затрат '
                         'Z](/lessons/electrical/dars10_rasm01.png)\n'
                         '\n'
                         '> **Задача 10.1:** Радиальный вариант $Z_1 = 11{,}45\\text{ млрд сум/год}$ против '
                         'кольцевого $Z_2 = 10{,}67\\text{ млрд сум/год}$: кольцевая сеть экономичнее на '
                         '$0{,}78\\text{ млрд сум/год}$.',
                   'en': '## Lesson Objective\n'
                         'Compare grid design alternatives by annual discounted cost ($Z$) and understand '
                         'modern digital grids (**ASKUE**, **SCADA/EMS**, **PV + BESS**, **IEC 61850**).\n'
                         '\n'
                         '$$Z = E_n \\cdot K + C_{\\text{am}} + \\Delta W_{\\text{yr}} \\cdot \\beta '
                         '\\rightarrow \\min \\quad (E_n = 0.12)$$\n'
                         '\n'
                         '![Figure 10.1. Smart Grid architecture and discounted annual cost criterion '
                         'Z](/lessons/electrical/dars10_rasm01.png)\n'
                         '\n'
                         '> **Worked Example 10.1:** Radial $Z_1 = 11.45\\text{ bn UZS/yr}$ vs Ring $Z_2 = '
                         '10.67\\text{ bn UZS/yr}$: the ring topology saves $0.78\\text{ bn UZS/yr}$ despite '
                         'higher CAPEX.'},
  'quiz_data': [{'id': 'e10_q1',
                 'question_i18n': {'uz': 'Elektr tarmog‘i variantlarini texnik-iqtisodiy taqqoslashda qaysi '
                                         'mezon bo‘yicha g‘olib aniqlanadi?',
                                   'ru': 'По какому критерию выбирается лучший вариант электрической сети '
                                         'при технико-экономическом сравнении?',
                                   'en': 'Which criterion selects the optimal grid design in techno-economic '
                                         'comparisons?'},
                 'options_i18n': {'uz': ['Faqat eng arzon qurilish narxi (K)',
                                         'Keltirilgan yillik xarajatlar (Z = 0,12·K + C_am + C_isrof) '
                                         'minimumi',
                                         'Eng uzun liniya',
                                         'Eng katta transformator'],
                                  'ru': ['Только минимальная стоимость строительства K',
                                         'Минимум приведённых годовых затрат (Z = 0,12·K + C_ам + C_пот)',
                                         'Самая длинная линия',
                                         'Самый большой трансформатор'],
                                  'en': ['Lowest initial capex K only',
                                         'Minimum annualized total cost (Z = 0.12·K + C_am + C_loss)',
                                         'Longest line',
                                         'Largest transformer']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'Qurilish narxi (K), amortizatsiya va yillik energiya isrofi '
                                            'qiymatini birga hisobga oluvchi eng kichik Z g‘olib bo‘ladi.',
                                      'ru': 'Выигрывает вариант с минимальными приведёнными затратами Z, '
                                            'учитывающими и капвложения, и потери.',
                                      'en': 'The lowest annualized cost Z balances capital investment, '
                                            'maintenance, and annual energy loss cost.'}},
                {'id': 'e10_q2',
                 'question_i18n': {'uz': 'Raqamli nimstansiyalarda optik tolali aloqa va raqamli rele '
                                         'himoyasi qaysi xalqaro standartga asoslanadi?',
                                   'ru': 'На каком международном стандарте основаны цифровые подстанции с '
                                         'оптоволоконной связью и цифровой РЗА?',
                                   'en': 'Which international standard underpins digital substations with '
                                         'fiber-optic communication and digital protection?'},
                 'options_i18n': {'uz': ['ISO 9001', 'IEC 61850', 'EN 1434', 'GOST 12.0'],
                                  'ru': ['ISO 9001', 'IEC 61850', 'EN 1434', 'ГОСТ 12.0'],
                                  'en': ['ISO 9001', 'IEC 61850', 'EN 1434', 'GOST 12.0']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'IEC 61850 — raqamli nimstansiyalar va Smart Grid aloqa '
                                            'protokollari bo‘yicha bosh xalqaro standart.',
                                      'ru': 'IEC 61850 — базовый международный стандарт цифровых подстанций '
                                            'и Smart Grid.',
                                      'en': 'IEC 61850 is the global standard for digital substation '
                                            'automation and Smart Grid communications.'}},
                {'id': 'e10_q3',
                 'question_i18n': {'uz': 'ASKUE (aqlli hisoblagichlar) tizimi quyosh paneli o‘rnatgan '
                                         'xonadon uchun nima sababdan zarur?',
                                   'ru': 'Зачем система АСКУЭ (умные счётчики) необходима домохозяйству с '
                                         'солнечной электростанцией?',
                                   'en': 'Why is an ASKUE (smart AMI meter) essential for a household with '
                                         'rooftop solar PV?'},
                 'options_i18n': {'uz': ['Faqat Wi-Fi tarqatish uchun',
                                         'Tarmoqdan olingan va tarmoqqa sotilgan elektrni ikki tomonlama '
                                         'aniq hisoblash uchun',
                                         'Kuchlanishni 110 kV ga ko‘tarish uchun',
                                         'Akkumulyator vazifasini bajaradi'],
                                  'ru': ['Только для раздачи Wi-Fi',
                                         'Для двустороннего учёта потреблённой и отданной в сеть '
                                         'электроэнергии',
                                         'Для повышения до 110 кВ',
                                         'Заменяет аккумулятор'],
                                  'en': ['For Wi-Fi only',
                                         'For bidirectional metering of grid consumption and exported solar '
                                         'electricity',
                                         'To boost voltage to 110 kV',
                                         'Acts as a battery']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'ASKUE ikki tomonlama hisoblagich orqali «Quyoshli xonadon» '
                                            'subsidiyasi va tijorat hisobini avtomatik yuritadi.',
                                      'ru': 'АСКУЭ обеспечивает двусторонний коммерческий учёт для выплаты '
                                            'субсидий за экспорт в сеть.',
                                      'en': 'Bidirectional ASKUE meters track both imported power and '
                                            'exported solar surplus automatically.'}},
                {'id': 'e10_q4',
                 'question_i18n': {'uz': 'Yiliga 200 mln kVt·soat uzatuvchi tuman tarmog‘ida isroflarni 12% '
                                         'dan 10% ga tushirish yiliga qancha elektr tejaydi?',
                                   'ru': 'Сколько электроэнергии в год сэкономит снижение потерь с 12% до '
                                         '10% в сети с передачей 200 млн кВт·ч/год?',
                                   'en': 'How much electricity is saved annually by reducing losses from 12% '
                                         'to 10% on a 200M kWh/yr district grid?'},
                 'options_i18n': {'uz': ['1,0 mln kVt·soat',
                                         '2,0 mln kVt·soat',
                                         '4,0 mln kVt·soat',
                                         '20,0 mln kVt·soat'],
                                  'ru': ['1,0 млн кВт·ч', '2,0 млн кВт·ч', '4,0 млн кВт·ч', '20,0 млн кВт·ч'],
                                  'en': ['1.0M kWh', '2.0M kWh', '4.0M kWh', '20.0M kWh']},
                 'correct_index': 2,
                 'explanation_i18n': {'uz': '200 mln × 0,02 = 4,0 mln kVt·soat/yil (1 100 so‘mdan 4,4 mlrd '
                                            'so‘m/yil tejam!).',
                                      'ru': '200 млн × 0,02 = 4,0 млн кВт·ч/год (экономия 4,4 млрд сум/год).',
                                      'en': '200M × 0.02 = 4.0M kWh/yr (saving 4.4 billion UZS/yr at 1,100 '
                                            'UZS/kWh).'}},
                {'id': 'e10_q5',
                 'question_i18n': {'uz': 'SCADA / EMS tizimining elektr energetikasidagi asosiy vazifasi '
                                         'nima?',
                                   'ru': 'Какова основная функция систем SCADA / EMS в электроэнергетике?',
                                   'en': 'What is the primary role of SCADA / EMS in electrical power '
                                         'systems?'},
                 'options_i18n': {'uz': ['Faqat kabel ishlab chiqarish',
                                         'Dispetcher markazidan nimstansiyalar kuchlanishi, quvvati va '
                                         'o‘chirgichlarini real vaqtda nazorat va boshqarish',
                                         'Faqat soliq hisoblash',
                                         'Transformator moyini almashtirish'],
                                  'ru': ['Только производство кабелей',
                                         'Контроль в реальном времени и дистанционное управление '
                                         'подстанциями из диспетчерского центра',
                                         'Только расчёт налогов',
                                         'Замена масла'],
                                  'en': ['Cable manufacturing',
                                         'Real-time monitoring and remote control of substations, voltages, '
                                         'power flows, and breakers from dispatch',
                                         'Tax filing only',
                                         'Transformer oil change']},
                 'correct_index': 1,
                 'explanation_i18n': {'uz': 'SCADA/EMS dispetcherga butun tarmoq holatini jonli ko‘rish va '
                                            'o‘chirgichlarni masofadan boshqarish imkonini beradi.',
                                      'ru': 'SCADA/EMS обеспечивает диспетчеру телеизмерения и дистанционное '
                                            'управление коммутационной аппаратурой.',
                                      'en': 'SCADA/EMS provides real-time telemetry and remote switching '
                                            'control across all substations.'}}]}]


ELECTRICAL_FINAL_EXAM: list[dict[str, Any]] = [
    _q(
        "ef_01",
        "10 MVt quvvatni 35 kV o‘rniga 110 kV da uzatishda liniya isrofi taxminan necha baravar kamayadi?",
        "Во сколько раз примерно снижаются потери в линии при передаче 10 МВт на 110 кВ вместо 35 кВ?",
        "By roughly what factor do line losses drop when transmitting 10 MW at 110 kV instead of 35 kV?",
        ["3,14 baravar", "9,88 baravar (~10 baravar)", "20 baravar", "50 baravar"],
        ["В 3,14 раза", "В 9,88 раза (~10 раз)", "В 20 раз", "В 50 раз"],
        ["3.14×", "9.88× (~10×)", "20×", "50×"],
        1,
        "(110 / 35)² = 9,88 baravar kam isrof.",
        "(110 / 35)² = 9,88 — почти в 10 раз меньше потерь.",
        "(110 / 35)² = 9.88× lower losses.",
        lesson_order=1,
    ),
    _q(
        "ef_02",
        "PUE bo‘yicha 9 qavatli liftli turar joy binosi qaysi elektr ta’minoti ishonchlilik toifasiga kiradi?",
        "К какой категории надёжности электроснабжения по ПУЭ относится 9-этажный жилой дом с лифтами?",
        "Which PUE reliability category applies to a 9-story residential building with elevators?",
        ["I toifa", "II toifa (2 ta mustaqil manba; yong‘in nasosi I toifa)", "III toifa (1 manba)", "Toifalanmaydi"],
        ["I категория", "II категория (2 независимых источника; пожарный насос — I категория)", "III категория", "Не категорируется"],
        ["Category I", "Category II (2 independent sources; fire pump is Cat I)", "Category III", "Uncategorized"],
        1,
        "Ko‘p qavatli liftli uylar II toifa (2 transformatorli TP), yong‘in nasoslari esa I toifa hisoblanadi.",
        "Многоэтажные дома с лифтами — II категория (пожарные насосы — I категория).",
        "Multi-story buildings with elevators are Category II (fire pumps are Category I).",
        lesson_order=1,
    ),
    _q(
        "ef_03",
        "Faza kuchlanishi 230 V bo‘lgan «yulduz» (Y) tarmoqda ikki faza orasidagi liniya kuchlanishi taxminan necha Volt bo‘ladi?",
        "Чему равно линейное напряжение между фазами в сети «звезда» (Y) с фазным напряжением 230 В?",
        "In a Wye (Y) network with 230 V phase voltage, what is the line-to-line voltage?",
        ["230 V", "325 V", "400 V (√3 × 230)", "460 V"],
        ["230 В", "325 В", "400 В (√3 × 230)", "460 В"],
        ["230 V", "325 V", "400 V (√3 × 230)", "460 V"],
        2,
        "U_lin = √3 · 230 ≈ 398,4 V ≈ 400 V.",
        "U_лин = √3 · 230 ≈ 400 В.",
        "U_line = √3 × 230 ≈ 400 V.",
        lesson_order=2,
    ),
    _q(
        "ef_04",
        "400 kVt zavodda cos φ ni 0,75 dan 0,95 ga ko‘tarish natijasida transformatorning to‘la yuklamasi S qanchaga kamayadi?",
        "На сколько кВА разгрузится трансформатор завода 400 кВт при повышении cos φ с 0,75 до 0,95?",
        "By how many kVA is a 400 kW plant's transformer relieved when cos φ rises from 0.75 to 0.95?",
        ["40 kVA", "112 kVA (533,3 → 421,1 kVA)", "221 kVA", "O‘zgarmaydi"],
        ["40 кВА", "112 кВА (533,3 → 421,1 кВА)", "221 кВА", "Не изменится"],
        ["40 kVA", "112 kVA (533.3 → 421.1 kVA)", "221 kVA", "Unchanged"],
        1,
        "S_1 = 400/0,75 = 533,3 kVA; S_2 = 400/0,95 = 421,1 kVA; farq = 112,2 kVA.",
        "S_1 = 533,3 кВА; S_2 = 421,1 кВА; разгрузка на 112 кВА.",
        "S_1 = 533.3 kVA; S_2 = 421.1 kVA → 112 kVA capacity freed.",
        lesson_order=3,
    ),
    _q(
        "ef_05",
        "Sutkalik yuklama grafigida P_o‘rt = 19,2 MVt bo‘lsa, bir sutkada uzatiladigan elektr energiyasi W_sut qancha?",
        "Если среднесуточная нагрузка P_ср = 19,2 МВт, сколько электроэнергии передаётся за сутки?",
        "If average daily load is P_avg = 19.2 MW, how much electrical energy is delivered in 24 hours?",
        ["240,0 MVt·soat", "460,8 MVt·soat", "660,0 MVt·soat", "876,0 MVt·soat"],
        ["240,0 МВт·ч", "460,8 МВт·ч", "660,0 МВт·ч", "876,0 МВт·ч"],
        ["240.0 MWh", "460.8 MWh", "660.0 MWh", "876.0 MWh"],
        1,
        "W_sut = 19,2 MVt × 24 soat = 460,8 MVt·soat/sutka.",
        "W_сут = 19,2 × 24 = 460,8 МВт·ч/сутки.",
        "W_day = 19.2 MW × 24 h = 460.8 MWh/day.",
        lesson_order=4,
    ),
    _q(
        "ef_06",
        "110/10 kV nimstansiya (2 × TDN-16000/110) S_max = 21,5 MVA yuklamada normal va avariya rejimlarida qanday yuklanish koeffitsiyentiga ega?",
        "Каковы коэффициенты загрузки подстанции 2 × 16 МВА при S_max = 21,5 МВА в нормальном и аварийном режимах?",
        "For a 2 × 16 MVA substation at S_max = 21.5 MVA, what are the normal and emergency loading factors?",
        ["Normal 0,67 (67%), avariya 1,34 (≤ 1,40)", "Normal 1,34, avariya 0,67", "Normal 0,50, avariya 1,00", "Normal 0,95, avariya 1,90"],
        ["Норма 0,67 (67%), авария 1,34 (≤ 1,40)", "Норма 1,34, авария 0,67", "Норма 0,50, авария 1,00", "Норма 0,95, авария 1,90"],
        ["Normal 0.67 (67%), emergency 1.34 (≤ 1.40)", "Normal 1.34, emergency 0.67", "Normal 0.50, emergency 1.00", "Normal 0.95, emergency 1.90"],
        0,
        "k_norm = 21,5 / 32 = 0,67; k_av = 21,5 / 16 = 1,34 ≤ 1,40.",
        "k_норм = 21,5 / 32 = 0,67; k_ав = 21,5 / 16 = 1,34 ≤ 1,40.",
        "k_norm = 21.5 / 32 = 0.67; k_em = 21.5 / 16 = 1.34 ≤ 1.40.",
        lesson_order=5,
    ),
    _q(
        "ef_07",
        "110 kV ikki zanjirli liniyadan S_max = 38 MVA (j_iqt = 1,1 A/mm²) uzatishda qaysi standart AS sim markasi tanlanadi?",
        "Какая марка провода АС выбирается для двухцепной ВЛ 110 кВ при S_max = 38 МВА (j_эк = 1,1 А/мм²)?",
        "Which AS conductor is selected for a 110 kV double-circuit line carrying 38 MVA (j_ec = 1.1 A/mm²)?",
        ["2 × AS-50", "2 × AS-95/16", "2 × AS-240/32", "1 × AS-70/11"],
        ["2 × АС-50", "2 × АС-95/16", "2 × АС-240/32", "1 × АС-70/11"],
        ["2 × AS-50", "2 × AS-95/16", "2 × AS-240/32", "1 × AS-70/11"],
        1,
        "I_norm = 99,7 A → F_iqt = 90,6 mm² → 2 × AS-95/16 (avariya 199,4 A ≤ 330 A va 95 ≥ 70 mm²).",
        "I_норм = 99,7 А → F_эк = 90,6 мм² → 2 × АС-95/16.",
        "I_norm = 99.7 A → F_ec = 90.6 mm² → 2 × AS-95/16.",
        lesson_order=6,
    ),
    _q(
        "ef_08",
        "110/10 kV transformator kirishiga 110,5 kV kelmoqda (nominal 115 kV, RPN pog‘onasi 1,78% ≈ 2,05 kV). 10,5 kV ni ushlash uchun RPN qaysi pog‘onaga o‘tkaziladi?",
        "На вход трансформатора 110/10 кВ приходит 110,5 кВ (номинал 115 кВ, ступень РПН 2,05 кВ). Какая ступень РПН нужна?",
        "A 110/10 kV transformer receives 110.5 kV (nominal 115 kV, OLTC step 2.05 kV). Which tap step restores 10.5 kV?",
        ["+2 pog‘ona", "0 pog‘ona", "−2 pog‘ona", "−6 pog‘ona"],
        ["+2 ступень", "0 ступень", "−2 ступень", "−6 ступень"],
        ["Tap +2", "Tap 0", "Tap −2", "Tap −6"],
        2,
        "(110,5 − 115,0) / 2,05 = −2,2 → eng yaqin butun pog‘ona −2 (o‘ramlar kamaytirilib ikkilamchi kuchlanish 3,56% ko‘tariladi).",
        "(110,5 − 115,0) / 2,05 = −2,2 → ступень −2.",
        "(110.5 − 115.0) / 2.05 = −2.2 → nearest integer tap −2.",
        lesson_order=7,
    ),
    _q(
        "ef_09",
        "40 km 110 kV liniya (R = 9,76 Ω) orqali P = 25 MVt va Q = 15 MVAr uzatilganda pik aktiv quvvat isrofi ΔP_lin qancha?",
        "Чему равны пиковые потери активной мощности ΔP_лин в линии 110 кВ (R = 9,76 Ом) при P = 25 МВт и Q = 15 МВАр?",
        "What is the peak active power loss ΔP_line on a 110 kV line (R = 9.76 Ω) carrying 25 MW and 15 MVAr?",
        ["0,150 MVt", "0,686 MVt (686 kVt)", "2,340 MVt", "4,480 MVt"],
        ["0,150 МВт", "0,686 МВт (686 кВт)", "2,340 МВт", "4,480 МВт"],
        ["0.150 MW", "0.686 MW (686 kW)", "2.340 MW", "4.480 MW"],
        1,
        "ΔP_lin = (25² + 15²) / 110² × 9,76 = (850 / 12 100) × 9,76 = 0,686 MVt.",
        "ΔP_лин = (850 / 12 100) × 9,76 = 0,686 МВт.",
        "ΔP_line = (625 + 225) / 12,100 × 9.76 = 0.686 MW.",
        lesson_order=8,
    ),
    _q(
        "ef_10",
        "2 × 16 MVA (ΔP_0 = 19 kVt) transformatorlarning bir yillik (8 760 soat) salt yurish energiya isrofi qancha?",
        "Чему равны годовые (8 760 ч) потери энергии холостого хода двух трансформаторов по 16 МВА (ΔP_0 = 19 кВт)?",
        "What is the annual (8,760 h) no-load energy loss of two 16 MVA transformers (ΔP_0 = 19 kW each)?",
        ["166 440 kVt·soat", "332 880 kVt·soat", "594 500 kVt·soat", "876 000 kVt·soat"],
        ["166 440 кВт·ч", "332 880 кВт·ч", "594 500 кВт·ч", "876 000 кВт·ч"],
        ["166,440 kWh", "332,880 kWh", "594,500 kWh", "876,000 kWh"],
        1,
        "2 × 19 kVt × 8 760 soat = 332 880 kVt·soat/yil.",
        "2 × 19 × 8 760 = 332 880 кВт·ч/год.",
        "2 × 19 kW × 8,760 h = 332,880 kWh/yr.",
        lesson_order=8,
    ),
    _q(
        "ef_11",
        "Hammomdagi 2,2 kVt elektr suv isitkich (230 V) uchun qaysi himoya to‘plami to‘g‘ri tanlangan?",
        "Какой комплект защиты выбран правильно для водонагревателя 2,2 кВт (230 В) в ванной комнате?",
        "Which protection set is properly sized for a 2.2 kW (230 V) bathroom water heater?",
        ["C16 avtomat + 30 mA (yoki 10 mA) UZO + 3×2,5 mm² mis kabel (PE bilan)", "C40 avtomat, UZO siz", "Faqat 2 simli 1,0 mm² kabel", "100 A rubilnik"],
        ["Автомат C16 + УЗО 30 мА (или 10 мА) + кабель 3×2,5 мм² с PE", "Автомат C40 без УЗО", "2-жильный кабель 1,0 мм²", "Рубильник 100 А"],
        ["C16 MCB + 30 mA (or 10 mA) RCD + 3×2.5 mm² copper cable with PE", "C40 MCB without RCD", "2-core 1.0 mm² wire", "100 A knife switch"],
        0,
        "I = 2200/230 = 9,57 A → C16 avtomat, nam xonada majburiy 30/10 mA UZO va PE simli 3×2,5 mm² mis kabel.",
        "I = 9,57 А → C16 + УЗО 30/10 мА + медный кабель 3×2,5 мм² с жилой PE.",
        "I = 9.57 A → C16 MCB, mandatory 30/10 mA RCD for wet areas, and 3×2.5 mm² copper with PE.",
        lesson_order=9,
    ),
    _q(
        "ef_12",
        "Ta’mirlash ishlarida elektr xavfsizligining 5 oltin qoidasidan (PTB) 3-qadam nima?",
        "Каков 3-й шаг из 5 золотых правил электробезопасности (ПТБ) при ремонтных работах?",
        "What is Step 3 of the 5 golden electrical maintenance safety rules (PTB)?",
        ["Ko‘chma yerga ulagich qo‘yish", "Maxsus indikator bilan kuchlanish yo‘qligini tekshirish", "Tarmoqni yoqish", "Plakatni olib tashlash"],
        ["Установить переносное заземление", "Проверить отсутствие напряжения специальным указателем", "Включить сеть", "Снять плакат"],
        ["Apply portable grounding", "Verify absence of voltage using a rated voltage tester", "Re-energize grid", "Remove warning signs"],
        1,
        "PTB 5 qoidasi: (1) o‘chirish → (2) bloklash/plakat → (3) kuchlanish yo‘qligini tekshirish → (4) yerga ulash → (5) to‘sish.",
        "Порядок: 1) отключить → 2) заблокировать/плакат → 3) проверить отсутствие напряжения → 4) заземлить → 5) оградить.",
        "Sequence: (1) isolate → (2) lock/tag → (3) test for absence of voltage → (4) earth → (5) barrier.",
        lesson_order=9,
    ),
    _q(
        "ef_13",
        "1-variant (radial) Z_1 = 11,45 mlrd/yil, 2-variant (halqa, qurilishi 4 mlrd qimmatroq) Z_2 = 10,67 mlrd/yil. Qaysi variant tanlanadi?",
        "1-й вариант Z_1 = 11,45 млрд/год, 2-й вариант (дороже на 4 млрд) Z_2 = 10,67 млрд/год. Какой вариант выбрать?",
        "Option 1 (radial) has Z_1 = 11.45B/yr; Option 2 (ring, 4B higher capex) has Z_2 = 10.67B/yr. Which wins?",
        ["1-variant (qurilishi arzon)", "2-variant (halqa) — yiliga 0,78 mlrd so‘m arzon va ishonchliroq", "Ikkalasi teng", "Hech biri"],
        ["1-й вариант", "2-й вариант (кольцо) — дешевле на 0,78 млрд/год и надёжнее", "Оба равны", "Ни один"],
        ["Option 1", "Option 2 (ring) — saves 0.78B/yr and has higher reliability", "Equal", "Neither"],
        1,
        "Keltirilgan yillik xarajat Z minimumi bo‘yicha 2-variant yiliga 0,78 mlrd so‘m tejam beradi va g‘olib bo‘ladi.",
        "По минимуму приведённых затрат Z выигрывает 2-й вариант (экономия 0,78 млрд сум/год).",
        "By minimum annualized cost Z, Option 2 wins by 0.78B UZS/year with higher reliability.",
        lesson_order=10,
    ),
    _q(
        "ef_14",
        "Smart Grid (Aqlli tarmoq) ning an’anaviy elektr tarmog‘idan eng asosiy farqi nimada?",
        "В чём главное отличие умной сети (Smart Grid) от традиционной электрической сети?",
        "What is the fundamental difference between a Smart Grid and a traditional electrical grid?",
        ["Faqat yuqori kuchlanish ishlatadi", "Bir tomonlama uzatishdan ikki tomonlama energiya va axborot almashinuviga (prosumer, ASKUE, BESS, SCADA) o‘tish", "Transformatorlar bo‘lmaydi", "Faqat tunda ishlaydi"],
        ["Только высокое напряжение", "Переход от односторонней передачи к двустороннему обмену энергией и данными (prosumer, АСКУЭ, BESS, SCADA)", "Нет трансформаторов", "Работает только ночью"],
        ["High voltage only", "Shifts from one-way delivery to bidirectional energy and data flow (prosumers, AMI, BESS, SCADA)", "No transformers", "Night operation only"],
        1,
        "Smart Grid an’anaviy stansiyalarni quyosh FES, BESS, ASKUE va SCADA bilan yagona ikki tomonlama tizimga birlashtiradi.",
        "Smart Grid объединяет генерацию, СЭС, BESS, АСКУЭ и SCADA в единую двустороннюю цифровую сеть.",
        "Smart Grids integrate traditional plants, rooftop PV, BESS, AMI, and SCADA into a bidirectional digital system.",
        lesson_order=10,
    ),
    _q(
        "ef_15",
        "0,4 kV tarmoqlarda PUE bo‘yicha himoya yerga ulash (PE) qarshiligi R_PE qanchadan oshmasligi shart?",
        "Какое максимальное сопротивление защитного заземления (R_PE) допускается в сетях 0,4 кВ по ПУЭ?",
        "What is the maximum allowable protective earthing resistance (R_PE) in 0.4 kV grids per PUE?",
        ["R_PE ≤ 4 Ω", "R_PE ≤ 15 Ω", "R_PE ≤ 30 Ω", "R_PE ≤ 100 Ω"],
        ["R_PE ≤ 4 Ом", "R_PE ≤ 15 Ом", "R_PE ≤ 30 Ом", "R_PE ≤ 100 Ом"],
        ["R_PE ≤ 4 Ω", "R_PE ≤ 15 Ω", "R_PE ≤ 30 Ω", "R_PE ≤ 100 Ω"],
        0,
        "PUE bo‘yicha 0,4 kV tarmoqlarda yerga ulash konturi qarshiligi R_PE ≤ 4 Ω bo‘lishi majburiy.",
        "По ПУЭ сопротивление контура заземления в сетях 0,4 кВ должно быть R_PE ≤ 4 Ом.",
        "PUE mandates R_PE ≤ 4 Ω for 0.4 kV protective grounding.",
        lesson_order=9,
    ),
]
