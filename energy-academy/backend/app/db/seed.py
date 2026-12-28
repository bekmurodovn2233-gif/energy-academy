"""Idempotent trilingual (UZ / RU / EN) course, lesson, formula, and quiz seeder."""

import asyncio
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.models.core import Course, Lesson

COURSES_SEED_DATA: list[dict[str, Any]] = [
    # -------------------------------------------------------------------------
    # 1. Thermal Power Engineering
    # -------------------------------------------------------------------------
    {
        "slug": "thermal-power-engineering",
        "module_type": "thermal",
        "title_i18n": {
            "uz": "Issiqlik energetikasi va bug' turbinalari",
            "ru": "Теплоэнергетика и паровые турбины",
            "en": "Thermal Power Engineering & Steam Turbines",
        },
        "description_i18n": {
            "uz": "Renkin sikli, bug' qozonlari FIKi, turbina quvvati, kondensator vakuumi va solishtirma yoqilg'i sarfi (b_e) hisob-kitoblari.",
            "ru": "Цикл Ренкина, КПД паровых котлов, мощность турбин, вакуум в конденсаторе и удельный расход условного топлива (b_e).",
            "en": "Rankine cycle thermodynamics, steam boiler efficiency, turbine power output, condenser vacuum, and specific fuel consumption (b_e).",
        },
        "difficulty": "intermediate",
        "duration_hours": 12,
        "linked_lab": "thermal_turbine",
        "order_index": 1,
        "lessons": [
            {
                "order_index": 1,
                "title_i18n": {
                    "uz": "Renkin sikli va bug' parametrlari",
                    "ru": "Цикл Ренкина и параметры пара",
                    "en": "Rankine Cycle & Steam Parameters",
                },
                "content_i18n": {
                    "uz": (
                        "## Renkin siklining asosiy bosqichlari\n\n"
                        "Issiqlik elektr stansiyalarida (IES) issiqlik energiyasini mexanik va elektr energiyasiga "
                        "aylantirish **Renkin sikli** asosida amalga oshiriladi:\n\n"
                        "1. **1→2 (Turbina)**: O'ta qizdirilgan bug' (masalan, 13 MPa, 540 °C) adiabatik kengayib mexanik ish bajaradi.\n"
                        "2. **2→3 (Kondensator)**: Ishlatilgan bug' past bosimda (4–6 kPa) kondensatsiyalanib issiqlikni sovutish suviga uzatadi.\n"
                        "3. **3→4 (Ta'minot nasosi)**: Kondensat yuqori bosimgacha siqilib qozonga yuboriladi.\n"
                        "4. **4→1 (Bug' qozoni)**: Suv izobarik qizdiriladi, bug'lanadi va o'ta qizdiriladi.\n\n"
                        "### Muhandislik xulosasi\n"
                        "Boshlang'ich bosim $P_1$ va harorat $T_1$ ni oshirish hamda kondensator bosimi $P_c$ ni pasaytirish "
                        "siklning termik FIKini ($\\eta_{th}$) sezilarli darajada oshiradi."
                    ),
                    "ru": (
                        "## Основные процессы цикла Ренкина\n\n"
                        "Преобразование тепловой энергии в электрическую на тепловых электростанциях (ТЭС) "
                        "основано на **цикле Ренкина**:\n\n"
                        "1. **1→2 (Турбина)**: Перегретый пар (например, 13 МПа, 540 °C) расширяется с совершением механической работы.\n"
                        "2. **2→3 (Конденсатор)**: Отработавший пар конденсируется при глубоком вакууме (4–6 кПа).\n"
                        "3. **3→4 (Питательный насос)**: Конденсат подаётся под давлением обратно в паровой котёл.\n"
                        "4. **4→1 (Паровой котёл)**: Изобарный подогрев, испарение и перегрев пара.\n\n"
                        "### Инженерный вывод\n"
                        "Повышение начальных параметров $P_1$, $T_1$ и углубление вакуума $P_c$ увеличивают термический КПД $\\eta_{th}$."
                    ),
                    "en": (
                        "## Core Processes of the Rankine Cycle\n\n"
                        "Thermal power plants convert heat into electricity using the **Rankine cycle**:\n\n"
                        "1. **1→2 (Turbine)**: Superheated steam (e.g., 13 MPa, 540 °C) expands through turbine stages to generate shaft work.\n"
                        "2. **2→3 (Condenser)**: Exhaust steam condenses at vacuum pressure (4–6 kPa), rejecting latent heat.\n"
                        "3. **3→4 (Feedwater Pump)**: Condensate is pressurized back to boiler pressure.\n"
                        "4. **4→1 (Steam Boiler)**: Isobaric heating, boiling, and superheating.\n\n"
                        "### Engineering Takeaway\n"
                        "Raising inlet pressure $P_1$ and temperature $T_1$ while lowering condenser pressure $P_c$ increases thermal efficiency $\\eta_{th}$."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "eta_th",
                        "expression": "eta_th = ((h1 - h2) - (h4 - h3)) / (h1 - h4) * 100%",
                        "unit": "%",
                        "description_i18n": {
                            "uz": "Renkin siklining termik FIKi",
                            "ru": "Термический КПД цикла Ренкина",
                            "en": "Rankine cycle thermal efficiency",
                        },
                    },
                    {
                        "symbol": "eta_carnot",
                        "expression": "eta_Carnot = (1 - T_c / T_1) * 100%",
                        "unit": "%",
                        "description_i18n": {
                            "uz": "Karno siklining nazariy chegaraviy FIKi",
                            "ru": "Теоретический предел КПД Карно",
                            "en": "Carnot theoretical efficiency limit",
                        },
                    },
                ],
                "quiz_data": [
                    {
                        "id": "th_l1_q1",
                        "question_i18n": {
                            "uz": "Renkin siklida kondensator bosimini (P_c) pasaytirish termik FIKga qanday ta'sir qiladi?",
                            "ru": "Как снижение давления в конденсаторе (P_c) влияет на термический КПД цикла Ренкина?",
                            "en": "How does lowering condenser pressure (P_c) affect Rankine cycle thermal efficiency?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Termik FIKni oshiradi",
                                "Termik FIKni pasaytiradi",
                                "Ta'sir qilmaydi",
                                "Bug' sarfini ikki barobar oshiradi",
                            ],
                            "ru": [
                                "Повышает термический КПД",
                                "Снижает термический КПД",
                                "Не влияет",
                                "Удваивает расход пара",
                            ],
                            "en": [
                                "Increases thermal efficiency",
                                "Decreases thermal efficiency",
                                "Has no effect",
                                "Doubles steam flow rate",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Kondensator bosimi pasayganda kondensatsiya harorati tushadi va turbinada foydali entalpiya farqi (h1 - h2) ortadi.",
                            "ru": "При снижении давления в конденсаторе падает температура конденсации и растёт располагаемый теплоперепад в турбине.",
                            "en": "Lower condenser pressure reduces condensation temperature and increases useful enthalpy drop across the turbine.",
                        },
                    },
                    {
                        "id": "th_l1_q2",
                        "question_i18n": {
                            "uz": "Qaysi uskuna bug'ning issiqlik energiyasini aylanma mexanik energiyaga aylantiradi?",
                            "ru": "Какое устройство преобразует тепловую энергию пара в механическую энергию вращения?",
                            "en": "Which component converts steam thermal energy into rotational mechanical work?",
                        },
                        "options_i18n": {
                            "uz": ["Kondensator", "Bug' turbinasi", "Ta'minot nasosi", "Ekonomayzer"],
                            "ru": ["Конденсатор", "Паровая турбина", "Питательный насос", "Экономайзер"],
                            "en": ["Condenser", "Steam turbine", "Feedwater pump", "Economizer"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "Bug' turbinasi yuqori bosimli o'ta qizdirilgan bug'ni kengaytirib valni aylantiradi.",
                            "ru": "Паровая турбина расширяет перегретый пар и передаёт крутящий момент на вал генератора.",
                            "en": "The steam turbine expands superheated steam to drive the generator shaft.",
                        },
                    },
                    {
                        "id": "th_l1_q3",
                        "question_i18n": {
                            "uz": "Real Renkin siklining FIKi Karno siklining FIKiga nisbatan qanday bo'ladi?",
                            "ru": "Как соотносится КПД реального цикла Ренкина с КПД цикла Карно?",
                            "en": "How does real Rankine cycle efficiency compare to the Carnot efficiency limit?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Har doim Karno FIKidan yuqori",
                                "Karno FIKiga aniq teng",
                                "Har doim Karno FIKidan past",
                                "Haroratga bog'liq emas",
                            ],
                            "ru": [
                                "Всегда выше КПД Карно",
                                "Точно равен КПД Карно",
                                "Всегда ниже КПД Карно",
                                "Не зависит от температуры",
                            ],
                            "en": [
                                "Always higher than Carnot",
                                "Exactly equal to Carnot",
                                "Always lower than Carnot",
                                "Independent of temperature",
                            ],
                        },
                        "correct_index": 2,
                        "explanation_i18n": {
                            "uz": "Termodinamikaning ikkinchi qonuniga ko'ra, hech bir real issiqlik mashinasi Karno FIKidan oshib keta olmaydi.",
                            "ru": "По второму закону термодинамики КПД любой реальной тепловой машины строго ниже предела Карно.",
                            "en": "By the Second Law of Thermodynamics, any real heat engine operates strictly below the Carnot limit.",
                        },
                    },
                ],
            },
            {
                "order_index": 2,
                "title_i18n": {
                    "uz": "Bug' qozonlarining FIKi va issiqlik balansi",
                    "ru": "КПД паровых котлов и тепловой баланс",
                    "en": "Steam Boiler Efficiency & Heat Balance",
                },
                "content_i18n": {
                    "uz": (
                        "## Bug' qozonining issiqlik balansi\n\n"
                        "Qozon agregatida yoqilg'i yonishidan ajralgan issiqlikning bir qismi bug' hosil qilishga sarflanadi, "
                        "qolgan qismi esa yo'qotishlar ($q_2, q_3, q_4, q_5, q_6$) ko'rinishida ketadi.\n\n"
                        "- **$q_2$**: Chiqindi tutun gazlari bilan yo'qotish (eng katta ulush, odatda 4–7%).\n"
                        "- **$q_3$**: Kimyoviy chala yonish yo'qotishi.\n"
                        "- **$q_5$**: Atrof-muhitga issiqlik tarqalishi.\n\n"
                        "Ekonomayzer va havo isitkich o'rnatish tutun gazlari haroratini pasaytirib qozon FIKini 90–94% gacha oshiradi."
                    ),
                    "ru": (
                        "## Тепловой баланс парового котла\n\n"
                        "По методу обратного баланса КПД котла определяется через сумму тепловых потерь ($q_2..q_6$):\n\n"
                        "- **$q_2$**: Потери с уходящими дымовыми газами (наибольшая доля, 4–7%).\n"
                        "- **$q_3$**: Потери от химического недожога.\n"
                        "- **$q_5$**: Потери в окружающую среду.\n\n"
                        "Применение экономайзера и воздухоподогревателя снижает температуру уходящих газов и повышает КПД до 90–94%."
                    ),
                    "en": (
                        "## Steam Boiler Heat Balance\n\n"
                        "Using the indirect heat-loss method, boiler efficiency equals 100% minus flue gas ($q_2$), "
                        "incomplete combustion ($q_3$), and radiation losses ($q_5$).\n\n"
                        "Economizers and air preheaters recover waste heat from flue gases, pushing modern boiler efficiency to 90–94%."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "Q_in",
                        "expression": "Q_in = m_dot * (h1 - h4) / 1000",
                        "unit": "MW",
                        "description_i18n": {
                            "uz": "Qozonda bug'ga berilgan foydali issiqlik quvvati",
                            "ru": "Полезная тепловая мощность котла",
                            "en": "Useful boiler thermal power transferred to steam",
                        },
                    },
                    {
                        "symbol": "Q_fuel",
                        "expression": "Q_fuel = Q_in / eta_b",
                        "unit": "MW",
                        "description_i18n": {
                            "uz": "Yoqilg'ining to'liq issiqlik quvvati",
                            "ru": "Полная тепловая мощность топлива",
                            "en": "Total fuel thermal power input",
                        },
                    },
                ],
                "quiz_data": [
                    {
                        "id": "th_l2_q1",
                        "question_i18n": {
                            "uz": "Bug' qozonidagi eng katta issiqlik yo'qotish turi qaysi?",
                            "ru": "Какой вид тепловых потерь является наибольшим в паровом котле?",
                            "en": "Which heat loss component is typically the largest in a steam boiler?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Chiqindi tutun gazlari bilan yo'qotish (q2)",
                                "Shlak issiqligi (q6)",
                                "Nasos ishqalanishi",
                                "Generator yo'qotishi",
                            ],
                            "ru": [
                                "Потери с уходящими дымовыми газами (q2)",
                                "Потери с физическим теплом шлаков (q6)",
                                "Трение насоса",
                                "Потери генератора",
                            ],
                            "en": [
                                "Flue gas heat loss (q2)",
                                "Slag heat loss (q6)",
                                "Pump friction",
                                "Generator losses",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Tutun gazlari bilan chiqib ketadigan issiqlik (q2) qozon balansida eng katta yo'qotish hisoblanadi.",
                            "ru": "Потери с уходящими газами q2 обычно составляют 4–7% и являются главной статьёй потерь.",
                            "en": "Flue gas sensible heat loss (q2) typically accounts for 4–7% of fuel input.",
                        },
                    },
                    {
                        "id": "th_l2_q2",
                        "question_i18n": {
                            "uz": "Ekonomayzerning asosiy vazifasi nima?",
                            "ru": "Каково основное назначение экономайзера?",
                            "en": "What is the primary role of a boiler economizer?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Bug'ni sovutish",
                                "Tutun gazlari issiqligi hisobiga ta'minot suvini oldindan qizdirish",
                                "Kondensator vakuumini kamaytirish",
                                "Elektr kuchlanishni oshirish",
                            ],
                            "ru": [
                                "Охлаждение пара",
                                "Подогрев питательной воды теплом уходящих газов",
                                "Снижение вакуума конденсатора",
                                "Повышение напряжения",
                            ],
                            "en": [
                                "Cooling superheated steam",
                                "Preheating feedwater using waste flue gas heat",
                                "Reducing condenser vacuum",
                                "Stepping up voltage",
                            ],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "Ekonomayzer chiqindi gazlar haroratini pasaytirib ta'minot suvini qizdiradi va yoqilg'ini tejaydi.",
                            "ru": "Экономайзер утилизирует тепло дымовых газов для подогрева питательной воды, повышая КПД котла.",
                            "en": "An economizer recovers heat from flue gases to preheat boiler feedwater, raising overall efficiency.",
                        },
                    },
                    {
                        "id": "th_l2_q3",
                        "question_i18n": {
                            "uz": "Agar Q_in = 364 MVt va qozon FIKi eta_b = 0.91 bo'lsa, Q_fuel qanchaga teng?",
                            "ru": "Если Q_in = 364 МВт и КПД котла eta_b = 0.91, чему равна Q_fuel?",
                            "en": "If Q_in = 364 MW and boiler efficiency eta_b = 0.91, what is Q_fuel?",
                        },
                        "options_i18n": {
                            "uz": ["331.2 MVt", "400.0 MVt", "364.0 MVt", "450.0 MVt"],
                            "ru": ["331.2 МВт", "400.0 МВт", "364.0 МВт", "450.0 МВт"],
                            "en": ["331.2 MW", "400.0 MW", "364.0 MW", "450.0 MW"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "Q_fuel = Q_in / eta_b = 364 / 0.91 = 400.0 MVt.",
                            "ru": "Q_fuel = Q_in / eta_b = 364 / 0.91 = 400.0 МВт.",
                            "en": "Q_fuel = Q_in / eta_b = 364 / 0.91 = 400.0 MW.",
                        },
                    },
                ],
            },
            {
                "order_index": 3,
                "title_i18n": {
                    "uz": "Solishtirma yoqilg'i sarfi (b_e) va stansiya samaradorligi",
                    "ru": "Удельный расход топлива (b_e) и КПД электростанции",
                    "en": "Specific Fuel Consumption (b_e) & Net Plant Efficiency",
                },
                "content_i18n": {
                    "uz": (
                        "## Solishtirma shartli yoqilg'i sarfi\n\n"
                        "Energetikada IES samaradorligi **1 kVt·soat** elektr energiya ishlab chiqarish uchun sarflangan "
                        "shartli yoqilg'i massasi ($b_e$, g sh.yo./kVt·soat) bilan baholanadi. "
                        "1 kg shartli yoqilg'ining yonish issiqligi $29\\,308$ kJ ga teng.\n\n"
                        "$$b_e = \\frac{122.833}{\\eta_{\\text{net}}}$$\n\n"
                        "Zamonaviy bug'-gaz qurilmalarida (BGQ) $b_e$ 210–240 g/kVt·soat, an'anaviy bug' energobloklarida esa 310–350 g/kVt·soat ni tashkil etadi."
                    ),
                    "ru": (
                        "## Удельный расход условного топлива\n\n"
                        "Эффективность ТЭС оценивается удельным расходом условного топлива $b_e$ (г у.т./кВт·ч), "
                        "где 1 кг у.т. соответствует $29\\,308$ кДж:\n\n"
                        "$$b_e = \\frac{122.833}{\\eta_{\\text{net}}}$$\n\n"
                        "Для современных ПГУ показатель составляет 210–240 г/кВт·ч, для паросиловых блоков — 310–350 г/кВт·ч."
                    ),
                    "en": (
                        "## Specific Fuel Consumption (Coal Equivalent)\n\n"
                        "Power plant performance is benchmarked by specific fuel consumption $b_e$ (g coal equivalent / kWh), "
                        "where 1 kg of standard fuel equals $29,308$ kJ:\n\n"
                        "$$b_e = \\frac{122.833}{\\eta_{\\text{net}}}$$\n\n"
                        "Combined-cycle units reach 210–240 g/kWh while conventional steam units operate around 310–350 g/kWh."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "b_e",
                        "expression": "b_e = 122.833 / (eta_net / 100)",
                        "unit": "g/kWh",
                        "description_i18n": {
                            "uz": "Solishtirma shartli yoqilg'i sarfi",
                            "ru": "Удельный расход условного топлива",
                            "en": "Specific standard fuel consumption",
                        },
                    },
                    {
                        "symbol": "P_net",
                        "expression": "P_net = m_dot * (h1 - h2) * eta_m * eta_g / 1000 - P_pump",
                        "unit": "MW",
                        "description_i18n": {
                            "uz": "Stansiyaning netto elektr quvvati",
                            "ru": "Электрическая мощность нетто",
                            "en": "Net electrical power output",
                        },
                    },
                ],
                "quiz_data": [
                    {
                        "id": "th_l3_q1",
                        "question_i18n": {
                            "uz": "1 kg shartli yoqilg'ining (t.u.t.) yonish issiqligi nechaga teng?",
                            "ru": "Чему равна теплота сгорания 1 кг условного топлива?",
                            "en": "What is the calorific value of 1 kg of standard coal equivalent?",
                        },
                        "options_i18n": {
                            "uz": ["10,000 kJ", "29,308 kJ", "42,000 kJ", "50,000 kJ"],
                            "ru": ["10 000 кДж", "29 308 кДж", "42 000 кДж", "50 000 кДж"],
                            "en": ["10,000 kJ", "29,308 kJ", "42,000 kJ", "50,000 kJ"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "Standart bo'yicha 1 kg shartli yoqilg'i 7000 kkal = 29,308 kJ ga teng.",
                            "ru": "По стандарту 1 кг условного топлива равен 7000 ккал = 29 308 кДж.",
                            "en": "By definition, 1 kg coal equivalent equals 7,000 kcal = 29,308 kJ.",
                        },
                    },
                    {
                        "id": "th_l3_q2",
                        "question_i18n": {
                            "uz": "Stansiya netto FIKi oshganda b_e qanday o'zgaradi?",
                            "ru": "Как изменяется b_e при росте КПД нетто электростанции?",
                            "en": "How does b_e change when net plant efficiency increases?",
                        },
                        "options_i18n": {
                            "uz": ["Kamayadi", "Oshadi", "O'zgarmaydi", "Nolga teng bo'ladi"],
                            "ru": ["Снижается", "Растёт", "Не меняется", "Становится равным нулю"],
                            "en": ["Decreases", "Increases", "Remains unchanged", "Becomes zero"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "b_e netto FIKka teskari proporsional: samaradorlik oshsa, 1 kVt·soat uchun kamroq yoqilg'i sarflanadi.",
                            "ru": "b_e обратно пропорционален КПД нетто: чем выше КПД, тем меньше топлива нужно на 1 кВт·ч.",
                            "en": "b_e is inversely proportional to net efficiency: higher efficiency means less fuel per kWh.",
                        },
                    },
                    {
                        "id": "th_l3_q3",
                        "question_i18n": {
                            "uz": "Agar netto FIK 40% bo'lsa, b_e taxminan qanchaga teng?",
                            "ru": "Если КПД нетто равен 40%, чему примерно равен b_e?",
                            "en": "If net plant efficiency is 40%, what is the approximate b_e?",
                        },
                        "options_i18n": {
                            "uz": ["123 g/kVt·soat", "307 g/kVt·soat", "490 g/kVt·soat", "615 g/kVt·soat"],
                            "ru": ["123 г/кВт·ч", "307 г/кВт·ч", "490 г/кВт·ч", "615 г/кВт·ч"],
                            "en": ["123 g/kWh", "307 g/kWh", "490 g/kWh", "615 g/kWh"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "b_e = 122.833 / 0.40 = 307.1 g/kVt·soat.",
                            "ru": "b_e = 122.833 / 0.40 = 307.1 г/кВт·ч.",
                            "en": "b_e = 122.833 / 0.40 = 307.1 g/kWh.",
                        },
                    },
                ],
            },
        ],
    },
    # -------------------------------------------------------------------------
    # 2. Solar Energy Engineering
    # -------------------------------------------------------------------------
    {
        "slug": "solar-energy-engineering",
        "module_type": "solar",
        "title_i18n": {
            "uz": "Quyosh fotoelektr stansiyalarini loyihalash",
            "ru": "Проектирование солнечных фотоэлектрических станций",
            "en": "Solar Photovoltaic System Engineering",
        },
        "description_i18n": {
            "uz": "O'zbekiston hududlari insolyatsiyasi (PSH), PV massiv quvvati, PR koeffitsiyenti, CO2 tejash va LCOE/qoplash muddati tahlili.",
            "ru": "Инсоляция регионов Узбекистана (PSH), расчёт мощности ФЭС, коэффициент PR, снижение CO2 и расчёт LCOE и окупаемости.",
            "en": "Uzbekistan regional solar irradiance (PSH), PV array sizing, Performance Ratio, CO2 abatement, payback, and LCOE.",
        },
        "difficulty": "beginner",
        "duration_hours": 10,
        "linked_lab": "solar_tracker",
        "order_index": 2,
        "lessons": [
            {
                "order_index": 1,
                "title_i18n": {
                    "uz": "Quyosh insolyatsiyasi va O'zbekiston PSH potensiali",
                    "ru": "Солнечная инсоляция и потенциал PSH Узбекистана",
                    "en": "Solar Irradiance & Uzbekistan PSH Potential",
                },
                "content_i18n": {
                    "uz": (
                        "## Pik quyosh soatlari (PSH)\n\n"
                        "**Peak Sun Hours (PSH)** — sutkalik quyosh energiyasining standart $1000\\ \\text{Vt/m}^2$ nurlanishga "
                        "keltirilgan ekvivalent soatlar soni (kVt·soat/m²/kun).\n\n"
                        "O'zbekistonda yiliga 300 dan ortiq quyoshli kun kuzatiladi:\n"
                        "- **Buxoro**: 5.35 PSH (optimal burchak 34°)\n"
                        "- **Nukus**: 5.20 PSH (36°)\n"
                        "- **Samarqand**: 5.10 PSH (34°)\n"
                        "- **Toshkent**: 4.85 PSH (35°)\n"
                        "- **Farg'ona**: 4.75 PSH (34°)"
                    ),
                    "ru": (
                        "## Пиковые солнечные часы (PSH)\n\n"
                        "**Peak Sun Hours (PSH)** — эквивалентное число часов в сутки со стандартной инсоляцией $1000\\ \\text{Вт/м}^2$.\n\n"
                        "В Узбекистане более 300 солнечных дней в году:\n"
                        "- **Бухара**: 5.35 PSH (угол 34°)\n"
                        "- **Нукус**: 5.20 PSH (36°)\n"
                        "- **Самарканд**: 5.10 PSH (34°)\n"
                        "- **Ташкент**: 4.85 PSH (35°)\n"
                        "- **Фергана**: 4.75 PSH (34°)"
                    ),
                    "en": (
                        "## Peak Sun Hours (PSH)\n\n"
                        "**Peak Sun Hours (PSH)** represents the equivalent number of daily hours at standard test irradiance ($1000\\ \\text{W/m}^2$).\n\n"
                        "Uzbekistan enjoys over 300 sunny days per year:\n"
                        "- **Bukhara**: 5.35 PSH (optimal tilt 34°)\n"
                        "- **Nukus**: 5.20 PSH (36°)\n"
                        "- **Samarkand**: 5.10 PSH (34°)\n"
                        "- **Tashkent**: 4.85 PSH (35°)\n"
                        "- **Fergana**: 4.75 PSH (34°)"
                    ),
                },
                "formulas": [
                    {
                        "symbol": "P_req",
                        "expression": "P_req (kWp) = E_daily / (PSH * PR)",
                        "unit": "kWp",
                        "description_i18n": {
                            "uz": "Talab etiladigan PV tizim quvvati",
                            "ru": "Требуемая установленная мощность ФЭС",
                            "en": "Required PV array rated capacity",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "sol_l1_q1",
                        "question_i18n": {
                            "uz": "O'zbekistonning qaysi hududida o'rtacha PSH eng yuqori?",
                            "ru": "В каком регионе Узбекистана средний показатель PSH наибольший?",
                            "en": "Which Uzbekistan region in the reference database has the highest average PSH?",
                        },
                        "options_i18n": {
                            "uz": ["Farg'ona", "Toshkent", "Buxoro", "Samarqand"],
                            "ru": ["Фергана", "Ташкент", "Бухара", "Самарканд"],
                            "en": ["Fergana", "Tashkent", "Bukhara", "Samarkand"],
                        },
                        "correct_index": 2,
                        "explanation_i18n": {
                            "uz": "Buxoro hududi 5.35 kVt·soat/m²/kun PSH bilan eng yuqori quyosh salohiyatiga ega.",
                            "ru": "Бухара имеет наивысший средний PSH — 5.35 кВт·ч/м²/сут.",
                            "en": "Bukhara leads with 5.35 kWh/m2/day average PSH.",
                        },
                    },
                    {
                        "id": "sol_l1_q2",
                        "question_i18n": {
                            "uz": "Standart sinov sharoitida (STC) quyosh nurlanishi nechaga teng?",
                            "ru": "Чему равна стандартная инсоляция в условиях STC?",
                            "en": "What is the standard test condition (STC) solar irradiance?",
                        },
                        "options_i18n": {
                            "uz": ["500 Vt/m²", "800 Vt/m²", "1000 Vt/m²", "1361 Vt/m²"],
                            "ru": ["500 Вт/м²", "800 Вт/м²", "1000 Вт/м²", "1361 Вт/м²"],
                            "en": ["500 W/m²", "800 W/m²", "1000 W/m²", "1361 W/m²"],
                        },
                        "correct_index": 2,
                        "explanation_i18n": {
                            "uz": "STC standartida nurlanish 1000 Vt/m², hujayra harorati 25 °C va AM 1.5 qabul qilinadi.",
                            "ru": "Условия STC: 1000 Вт/м², температура ячеек 25 °C, спектр AM 1.5.",
                            "en": "STC is defined at 1000 W/m2 irradiance, 25 C cell temperature, and AM 1.5 spectrum.",
                        },
                    },
                    {
                        "id": "sol_l1_q3",
                        "question_i18n": {
                            "uz": "Toshkent shahrida yillik maksimal generatsiya uchun panelning optimal qiyalik burchagi qancha?",
                            "ru": "Каков оптимальный угол наклона панелей для Ташкента?",
                            "en": "What is the optimal fixed tilt angle for solar panels in Tashkent?",
                        },
                        "options_i18n": {
                            "uz": ["10°", "35°", "60°", "85°"],
                            "ru": ["10°", "35°", "60°", "85°"],
                            "en": ["10°", "35°", "60°", "85°"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "Toshkent kengligi 41.3° bo'lib, yillik optimal qiyalik burchagi taxminan 35° ni tashkil etadi.",
                            "ru": "Для широты Ташкента (41.3°) оптимальный круглогодичный угол наклона равен ~35°.",
                            "en": "At Tashkent's 41.3° latitude, the annual optimal fixed tilt is approximately 35°.",
                        },
                    },
                ],
            },
            {
                "order_index": 2,
                "title_i18n": {
                    "uz": "PV massivni loyihalash, PR va maydon hisobi",
                    "ru": "Расчёт ФЭ-массива, PR и требуемой площади",
                    "en": "PV Array Sizing, Performance Ratio & Footprint",
                },
                "content_i18n": {
                    "uz": (
                        "## Performance Ratio (PR) va panellar soni\n\n"
                        "Real fotoelektr stansiyalarda harorat, changlanish, kabel va invertor yo'qotishlari tufayli "
                        "**Performance Ratio (PR)** odatda **0.78–0.85** oralig'ida bo'ladi.\n\n"
                        "Panellar soni yuqoriga yaxlitlanadi: $N = \\lceil P_{\\text{req}} \\cdot 1000 / P_{\\text{panel}} \\rceil$. "
                        "Qatorlar orasidagi soya tushmasligi uchun umumiy yer maydoni sof panel maydonidan kamida 25% katta olinadi."
                    ),
                    "ru": (
                        "## Коэффициент производительности (PR) и число панелей\n\n"
                        "С учётом температурных, кабельных, инверторных и пылевых потерь реальный **PR** составляет **0.78–0.85**.\n\n"
                        "Число модулей округляется вверх: $N = \\lceil P_{\\text{req}} \\cdot 1000 / P_{\\text{panel}} \\rceil$. "
                        "Для исключения взаимного затенения рядов брутто-площадь принимается на 25% больше нетто-площади."
                    ),
                    "en": (
                        "## Performance Ratio (PR) & Array Footprint\n\n"
                        "Accounting for thermal derating, soiling, wiring, and inverter losses, real-world **PR** typically ranges from **0.78 to 0.85**.\n\n"
                        "Module count is rounded up to the next integer, and gross land area is sized at 1.25× net module area to prevent inter-row shading."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "E_annual",
                        "expression": "E_annual = P_installed_kWp * PSH * 365 * PR",
                        "unit": "kWh/yr",
                        "description_i18n": {
                            "uz": "Yillik elektr energiyasi generatsiyasi",
                            "ru": "Годовая выработка электроэнергии",
                            "en": "Annual electricity generation",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "sol_l2_q1",
                        "question_i18n": {
                            "uz": "Performance Ratio (PR) nimani ifodalaydi?",
                            "ru": "Что характеризует коэффициент Performance Ratio (PR)?",
                            "en": "What does Performance Ratio (PR) represent?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Haqiqiy va nazariy generatsiya nisbati",
                                "Panelning narxi",
                                "Akkumulyator og'irligi",
                                "Shamoldan himoya darajasi",
                            ],
                            "ru": [
                                "Отношение фактической выработки к теоретической",
                                "Стоимость панели",
                                "Масса аккумулятора",
                                "Ветровая нагрузка",
                            ],
                            "en": [
                                "Ratio of actual to theoretical energy yield",
                                "Panel unit cost",
                                "Battery weight",
                                "Wind load rating",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "PR tizimdagi barcha real yo'qotishlarni (harorat, invertor, kabel, chang) hisobga oladi.",
                            "ru": "PR отражает все системные потери (нагрев, инвертор, кабели, запыление).",
                            "en": "PR captures all real-world system losses including temperature, inverter, wiring, and soiling.",
                        },
                    },
                    {
                        "id": "sol_l2_q2",
                        "question_i18n": {
                            "uz": "10 kWp quvvatli tizimda 500 Vt li panellardan nechta kerak bo'ladi?",
                            "ru": "Сколько панелей по 500 Вт требуется для станции 10 кВтп?",
                            "en": "How many 500 Wp panels are needed for a 10 kWp array?",
                        },
                        "options_i18n": {
                            "uz": ["10 ta", "20 ta", "25 ta", "50 ta"],
                            "ru": ["10 шт.", "20 шт.", "25 шт.", "50 шт."],
                            "en": ["10", "20", "25", "50"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "10,000 Vt / 500 Vt = 20 dona panel.",
                            "ru": "10 000 Вт / 500 Вт = 20 панелей.",
                            "en": "10,000 W / 500 W = 20 panels.",
                        },
                    },
                    {
                        "id": "sol_l2_q3",
                        "question_i18n": {
                            "uz": "Nima uchun brutto maydon netto panel maydonidan katta olinadi?",
                            "ru": "Почему брутто-площадь больше нетто-площади модулей?",
                            "en": "Why is gross array area larger than net panel area?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Qatorlararo soya tushmasligi va xizmat yo'laklari uchun",
                                "Panellar kengayib ketishi uchun",
                                "Kuchlanishni pasaytirish uchun",
                                "Faqat estetika uchun",
                            ],
                            "ru": [
                                "Для исключения затенения рядов и проходов обслуживания",
                                "Из-за расширения панелей",
                                "Для снижения напряжения",
                                "Только ради эстетики",
                            ],
                            "en": [
                                "To prevent inter-row shading and allow maintenance access",
                                "Because panels physically expand",
                                "To reduce DC voltage",
                                "Purely for aesthetics",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Qiyalikdagi qatorlar bir-biriga soya solmasligi va texnik xizmat ko'rsatish uchun oraliq masofa shart.",
                            "ru": "Межрядные интервалы необходимы для предотвращения затенения и обслуживания.",
                            "en": "Row spacing prevents shading losses and provides safe maintenance walkways.",
                        },
                    },
                ],
            },
            {
                "order_index": 3,
                "title_i18n": {
                    "uz": "Quyosh stansiyasi iqtisodiyoti: CAPEX, Payback va LCOE",
                    "ru": "Экономика ФЭС: CAPEX, срок окупаемости и LCOE",
                    "en": "Solar PV Economics: CAPEX, Payback & LCOE",
                },
                "content_i18n": {
                    "uz": (
                        "## LCOE va qoplash muddati\n\n"
                        "**LCOE (Levelized Cost of Energy)** — stansiyaning butun xizmat muddati (25 yil) davomidagi "
                        "jami kapital (CAPEX) va ekspluatatsiya (OPEX) xarajatlarining umumiy ishlab chiqarilgan energiyaga nisbati.\n\n"
                        "Panellar yiliga o'rtacha **0.5%** degradatsiyaga uchraydi, bu uzoq muddatli pul oqimi hisobida inobatga olinadi."
                    ),
                    "ru": (
                        "## LCOE и срок окупаемости\n\n"
                        "**LCOE** — приведённая стоимость 1 кВт·ч электроэнергии с учётом CAPEX, OPEX и годовой деградации панелей (~0.5%/год) за весь срок службы (25 лет)."
                    ),
                    "en": (
                        "## LCOE & Simple Payback\n\n"
                        "**LCOE (Levelized Cost of Energy)** divides total lifecycle costs (CAPEX + lifetime OPEX) by total degraded lifetime generation over 25 years."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "LCOE",
                        "expression": "LCOE = (CAPEX + sum(OPEX_t)) / sum(E_t)",
                        "unit": "USD/kWh",
                        "description_i18n": {
                            "uz": "Elektr energiyasining keltirilgan tannarxi",
                            "ru": "Приведённая стоимость электроэнергии",
                            "en": "Levelized cost of electricity",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "sol_l3_q1",
                        "question_i18n": {
                            "uz": "Elektr tarifi oshganda quyosh stansiyasining qoplash muddati (payback) qanday o'zgaradi?",
                            "ru": "Как меняется срок окупаемости ФЭС при росте тарифа на электроэнергию?",
                            "en": "How does a higher electricity tariff affect solar PV payback period?",
                        },
                        "options_i18n": {
                            "uz": ["Qisqaradi", "Uzayadi", "O'zgarmaydi", "Cheksiz bo'ladi"],
                            "ru": ["Сокращается", "Увеличивается", "Не меняется", "Становится бесконечным"],
                            "en": ["Shortens", "Lengthens", "Stays the same", "Becomes infinite"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Yuqori tarif yillik pul tejashni oshiradi va kapital xarajat tezroq qoplanadi.",
                            "ru": "Более высокий тариф увеличивает годовую экономию и ускоряет окупаемость.",
                            "en": "Higher tariffs increase annual savings, reducing simple payback time.",
                        },
                    },
                    {
                        "id": "sol_l3_q2",
                        "question_i18n": {
                            "uz": "Zamonaviy kremniy PV panellarining odatiy yillik degradatsiyasi qancha?",
                            "ru": "Какова типичная годовая деградация современных кремниевых модулей?",
                            "en": "What is the typical annual degradation rate of modern silicon PV modules?",
                        },
                        "options_i18n": {
                            "uz": ["0.4% – 0.6%", "5% – 8%", "15%", "0% (hech qachon pasaymaydi)"],
                            "ru": ["0.4% – 0.6%", "5% – 8%", "15%", "0% (не снижается)"],
                            "en": ["0.4% – 0.6%", "5% – 8%", "15%", "0% (never degrades)"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Sifatli Tier-1 panellar yiliga taxminan 0.5% quvvat yo'qotadi.",
                            "ru": "Качественные модули Tier-1 деградируют примерно на 0.5% в год.",
                            "en": "Tier-1 crystalline silicon modules typically degrade at ~0.5% per year.",
                        },
                    },
                    {
                        "id": "sol_l3_q3",
                        "question_i18n": {
                            "uz": "LCOE ning o'lchov birligi nima?",
                            "ru": "В каких единицах измеряется LCOE?",
                            "en": "What is the unit of LCOE?",
                        },
                        "options_i18n": {
                            "uz": ["USD/kVt·soat", "kVt/m²", "kg CO2", "Amper"],
                            "ru": ["USD/кВт·ч", "кВт/м²", "кг CO2", "Ампер"],
                            "en": ["USD/kWh", "kW/m²", "kg CO2", "Amperes"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "LCOE 1 kVt·soat ishlab chiqarilgan elektr energiyasining o'rtacha tannarxini (USD/kVt·soat) ko'rsatadi.",
                            "ru": "LCOE показывает среднюю себестоимость 1 кВт·ч энергии за жизненный цикл.",
                            "en": "LCOE measures average lifecycle cost per kWh generated (USD/kWh).",
                        },
                    },
                ],
            },
        ],
    },
    # -------------------------------------------------------------------------
    # 3. Electrical Power Engineering
    # -------------------------------------------------------------------------
    {
        "slug": "electrical-power-engineering",
        "module_type": "electrical",
        "title_i18n": {
            "uz": "Elektr energetikasi, podstansiyalar va elektr tizimlari",
            "ru": "Электроэнергетика, подстанции и электрические сети",
            "en": "Electrical Power Engineering & Substations",
        },
        "description_i18n": {
            "uz": "Uch fazali P/Q/S quvvat uchburchagi, cos φ kompensatsiyasi, IEC kabel tanlash, kuchlanish pasayishi va transformator FIKi.",
            "ru": "Трёхфазный треугольник мощностей P/Q/S, компенсация cos φ, выбор кабелей по IEC, потери напряжения и КПД трансформаторов.",
            "en": "Three-phase P/Q/S power triangle, power factor correction, IEC cable sizing, voltage drop, and transformer efficiency.",
        },
        "difficulty": "intermediate",
        "duration_hours": 12,
        "linked_lab": "substation_110kv",
        "order_index": 3,
        "lessons": [
            {
                "order_index": 1,
                "title_i18n": {
                    "uz": "Uch fazali tizimda quvvat uchburchagi va cos φ",
                    "ru": "Треугольник мощностей в трёхфазной сети и cos φ",
                    "en": "Three-Phase Power Triangle & Power Factor",
                },
                "content_i18n": {
                    "uz": (
                        "## Aktiv, reaktiv va to'la quvvat\n\n"
                        "Uch fazali o'zgaruvchan tok tarmoqlarida to'la quvvat $S$, aktiv quvvat $P$ va reaktiv quvvat $Q$ "
                        "quyidagicha bog'langan:\n\n"
                        "$$S = \\sqrt{P^2 + Q^2}, \\quad I = \\frac{P}{\\sqrt{3}\\,U\\,\\cos\\varphi}$$\n\n"
                        "Past $\\cos\\varphi$ liniya tokini oshiradi, bu esa kabel qizishi va kuchlanish pasayishiga olib keladi."
                    ),
                    "ru": (
                        "## Активная, реактивная и полная мощность\n\n"
                        "В трёхфазных сетях мощности связаны соотношением $S = \\sqrt{P^2 + Q^2}$, а линейный ток равен "
                        "$I = P / (\\sqrt{3}\\,U\\,\\cos\\varphi)$.\n\n"
                        "Низкий $\\cos\\varphi$ увеличивает ток, нагрев кабелей и потери напряжения."
                    ),
                    "en": (
                        "## Active, Reactive & Apparent Power\n\n"
                        "In three-phase AC networks, $S = \\sqrt{P^2 + Q^2}$ and line current $I = P / (\\sqrt{3}\\,U\\,\\cos\\varphi)$.\n\n"
                        "Low power factor increases line current, copper losses, and voltage drop."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "I_line",
                        "expression": "I = P / (sqrt(3) * U_kV * cos_phi)",
                        "unit": "A",
                        "description_i18n": {
                            "uz": "Uch fazali liniya toki",
                            "ru": "Линейный ток трёхфазной сети",
                            "en": "Three-phase line current",
                        },
                    },
                    {
                        "symbol": "Q_c",
                        "expression": "Q_c = P * (tan(phi1) - tan(phi2))",
                        "unit": "kvar",
                        "description_i18n": {
                            "uz": "Kondensator batareyasi quvvati",
                            "ru": "Мощность конденсаторной установки",
                            "en": "Required capacitor bank reactive power",
                        },
                    },
                ],
                "quiz_data": [
                    {
                        "id": "el_l1_q1",
                        "question_i18n": {
                            "uz": "Agar P = 80 kVt va Q = 60 kvar bo'lsa, to'la quvvat S nechaga teng?",
                            "ru": "Если P = 80 кВт и Q = 60 квар, чему равна полная мощность S?",
                            "en": "If P = 80 kW and Q = 60 kvar, what is apparent power S?",
                        },
                        "options_i18n": {
                            "uz": ["100 kVA", "140 kVA", "70 kVA", "20 kVA"],
                            "ru": ["100 кВА", "140 кВА", "70 кВА", "20 кВА"],
                            "en": ["100 kVA", "140 kVA", "70 kVA", "20 kVA"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "S = sqrt(80² + 60²) = sqrt(6400 + 3600) = 100 kVA.",
                            "ru": "S = sqrt(80² + 60²) = 100 кВА.",
                            "en": "S = sqrt(80² + 60²) = 100 kVA.",
                        },
                    },
                    {
                        "id": "el_l1_q2",
                        "question_i18n": {
                            "uz": "Quvvat koeffitsiyentini (cos φ) 0.80 dan 0.95 gacha oshirish uchun qanday qurilma o'rnatiladi?",
                            "ru": "Какое устройство устанавливают для повышения cos φ с 0.80 до 0.95?",
                            "en": "What equipment is installed to improve power factor from 0.80 to 0.95?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Kondensator batareyasi (UKRM)",
                                "Isitish rezistori",
                                "Bug' kondensatori",
                                "Termojuft",
                            ],
                            "ru": [
                                "Конденсаторная батарея (УКРМ)",
                                "Нагревательный резистор",
                                "Паровой конденсатор",
                                "Термопара",
                            ],
                            "en": [
                                "Capacitor bank",
                                "Heating resistor",
                                "Steam condenser",
                                "Thermocouple",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Kondensator batareyasi induktiv reaktiv quvvatni kompensatsiya qilib liniya tokini kamaytiradi.",
                            "ru": "Конденсаторная установка компенсирует индуктивную реактивную мощность.",
                            "en": "Capacitor banks supply leading reactive power to offset inductive loads.",
                        },
                    },
                    {
                        "id": "el_l1_q3",
                        "question_i18n": {
                            "uz": "cos φ oshganda bir xil aktiv quvvat P uchun liniya toki qanday o'zgaradi?",
                            "ru": "Как изменится линейный ток при росте cos φ для постоянной активной мощности P?",
                            "en": "How does line current change when cos φ increases at constant active power P?",
                        },
                        "options_i18n": {
                            "uz": ["Kamayadi", "Oshadi", "O'zgarmaydi", "Ikki barobar ortadi"],
                            "ru": ["Уменьшается", "Увеличивается", "Не меняется", "Удваивается"],
                            "en": ["Decreases", "Increases", "Stays constant", "Doubles"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "I = P / (sqrt(3) * U * cos φ), shuning uchun cos φ oshishi tokni kamaytiradi.",
                            "ru": "Ток обратно пропорционален cos φ, поэтому при компенсации ток снижается.",
                            "en": "Line current is inversely proportional to power factor, so higher cos φ reduces current.",
                        },
                    },
                ],
            },
            {
                "order_index": 2,
                "title_i18n": {
                    "uz": "IEC kabel kesimini tanlash va kuchlanish pasayishi (ΔU%)",
                    "ru": "Выбор сечения кабеля по IEC и падение напряжения (ΔU%)",
                    "en": "IEC Cable Sizing & Voltage Drop (ΔU%)",
                },
                "content_i18n": {
                    "uz": (
                        "## Kabel tanlashning ikki asosiy mezoni\n\n"
                        "1. **Ruxsat etilgan uzoq muddatli tok (ampacity)**: $I_{\\text{ruxsat}} \\ge 1.1 \\cdot I_{\\text{ishchi}}$.\n"
                        "2. **Kuchlanish pasayishi ($\\Delta U\\%$)**: Sanoat va bino tarmoqlarida odatda $\\Delta U\\% \\le 5\\%$ talab qilinadi.\n\n"
                        "Mis kabellarning solishtirma qarshiligi alyuminiydan past bo'lgani uchun kichikroq kesimda katta tok o'tkaza oladi."
                    ),
                    "ru": (
                        "## Два главных критерия выбора кабеля\n\n"
                        "1. **Допустимый длительный ток**: $I_{\\text{доп}} \\ge 1.1 \\cdot I_{\\text{раб}}$.\n"
                        "2. **Потеря напряжения ($\\Delta U\\%$)**: В распределительных сетях обычно нормируется $\\Delta U\\% \\le 5\\%$."
                    ),
                    "en": (
                        "## Dual Criteria for Cable Sizing\n\n"
                        "1. **Thermal Ampacity**: Rated ampacity must exceed continuous load current with safety margin.\n"
                        "2. **Voltage Drop ($\\Delta U\\%$)**: Must stay within standard limits (typically $\\le 5\\%$) over the full feeder length."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "dU_pct",
                        "expression": "dU% = sqrt(3) * I * L * (R0*cos_phi + X0*sin_phi) / (1000 * U_kV) * 100",
                        "unit": "%",
                        "description_i18n": {
                            "uz": "Uch fazali liniyada kuchlanish pasayishi",
                            "ru": "Относительная потеря напряжения в трёхфазной линии",
                            "en": "Three-phase line percentage voltage drop",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "el_l2_q1",
                        "question_i18n": {
                            "uz": "Bir xil kesimda qaysi o'tkazgich materiali kichikroq elektr qarshiligiga ega?",
                            "ru": "Какой материал проводника имеет меньшее сопротивление при равном сечении?",
                            "en": "Which conductor material has lower electrical resistance for the same cross-section?",
                        },
                        "options_i18n": {
                            "uz": ["Mis (Copper)", "Alyuminiy", "Po'lat", "Bir xil"],
                            "ru": ["Медь", "Алюминий", "Сталь", "Одинаково"],
                            "en": ["Copper", "Aluminum", "Steel", "Identical"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Misning solishtirma qarshiligi alyuminiynikidan taxminan 1.6 marta kichik.",
                            "ru": "Удельное сопротивление меди примерно в 1.6 раза меньше, чем у алюминия.",
                            "en": "Copper resistivity is roughly 1.6× lower than aluminum.",
                        },
                    },
                    {
                        "id": "el_l2_q2",
                        "question_i18n": {
                            "uz": "Liniya uzunligi 2 barobar oshsa, kuchlanish pasayishi ΔU% qanday o'zgaradi?",
                            "ru": "Как изменится падение напряжения ΔU% при увеличении длины линии в 2 раза?",
                            "en": "How does voltage drop ΔU% change if feeder length doubles?",
                        },
                        "options_i18n": {
                            "uz": ["2 barobar oshadi", "2 barobar kamayadi", "O'zgarmaydi", "4 barobar kamayadi"],
                            "ru": ["Увеличится в 2 раза", "Уменьшится в 2 раза", "Не изменится", "Уменьшится в 4 раза"],
                            "en": ["Doubles", "Halves", "Unchanged", "Drops by 4×"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "ΔU% liniya uzunligi L ga to'g'ri proporsional.",
                            "ru": "Падение напряжения прямо пропорционально длине линии L.",
                            "en": "Voltage drop is directly proportional to line length L.",
                        },
                    },
                    {
                        "id": "el_l2_q3",
                        "question_i18n": {
                            "uz": "Past kuchlanishli tarmoqlarda odatiy ruxsat etilgan maksimal ΔU% chegarasi qancha?",
                            "ru": "Каков стандартный предел падения напряжения ΔU% в низковольтных сетях?",
                            "en": "What is the typical maximum allowable voltage drop ΔU% in LV distribution?",
                        },
                        "options_i18n": {
                            "uz": ["5%", "25%", "40%", "0.01%"],
                            "ru": ["5%", "25%", "40%", "0.01%"],
                            "en": ["5%", "25%", "40%", "0.01%"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "IEC va PUE me'yorlariga ko'ra iste'molchigacha kuchlanish pasayishi odatda 5% dan oshmasligi kerak.",
                            "ru": "По нормам IEC и ПУЭ допустимое падение напряжения обычно не превышает 5%.",
                            "en": "IEC standards typically cap total voltage drop at 5% for power circuits.",
                        },
                    },
                ],
            },
            {
                "order_index": 3,
                "title_i18n": {
                    "uz": "Kuch transformatorlari: yuklama, yo'qotishlar va FIK",
                    "ru": "Силовые трансформаторы: загрузка, потери и КПД",
                    "en": "Power Transformers: Loading, Losses & Efficiency",
                },
                "content_i18n": {
                    "uz": (
                        "## Transformator yo'qotishlari\n\n"
                        "Transformatorning jami quvvat yo'qotishi doimiy magnit o'zak (salt yurish) yo'qotishi $P_0$ va "
                        "yuklama koeffitsiyentining kvadratiga proporsional chulg'am (mis) yo'qotishi $\\beta^2 P_k$ yig'indisidan iborat.\n\n"
                        "Maksimal FIK $P_0 = \\beta^2 P_k$ bo'lgan yuklama nuqtasida (odatda $\\beta \\approx 0.45..0.60$) kuzatiladi."
                    ),
                    "ru": (
                        "## Потери в силовом трансформаторе\n\n"
                        "Суммарные потери состоят из постоянных потерь холостого хода $P_0$ и переменных нагрузочных потерь $\\beta^2 P_k$. "
                        "Максимум КПД достигается при равенстве $P_0 = \\beta^2 P_k$."
                    ),
                    "en": (
                        "## Power Transformer Losses\n\n"
                        "Total transformer loss equals constant core (no-load) loss $P_0$ plus load-dependent copper loss $\\beta^2 P_k$. "
                        "Peak efficiency occurs where $P_0 = \\beta^2 P_k$."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "eta_tx",
                        "expression": "eta_tx = P / (P + P0 + beta^2 * Pk) * 100%",
                        "unit": "%",
                        "description_i18n": {
                            "uz": "Transformator FIKi",
                            "ru": "КПД силового трансформатора",
                            "en": "Power transformer efficiency",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "el_l3_q1",
                        "question_i18n": {
                            "uz": "Transformatorning chulg'am (mis) yo'qotishlari yuklama koeffitsiyenti β ga qanday bog'liq?",
                            "ru": "Как нагрузочные (медные) потери трансформатора зависят от коэффициента загрузки β?",
                            "en": "How do transformer copper losses depend on loading factor β?",
                        },
                        "options_i18n": {
                            "uz": ["β² ga proporsional", "β ga teskari proporsional", "O'zgarmas (doimiy)", "Chiziqli kamayadi"],
                            "ru": ["Пропорциональны β²", "Обратно пропорциональны β", "Постоянны", "Линейно убывают"],
                            "en": ["Proportional to β²", "Inversely proportional to β", "Constant", "Linearly decreasing"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Chulg'amdagi issiqlik yo'qotishi I²R bo'lgani uchun yuklama koeffitsiyentining kvadratiga (β²·P_k) proporsional.",
                            "ru": "Нагрузочные потери равны I²R и изменяются пропорционально квадрату коэффициента загрузки β².",
                            "en": "Copper losses scale with I²R, hence proportional to β²·P_k.",
                        },
                    },
                    {
                        "id": "el_l3_q2",
                        "question_i18n": {
                            "uz": "Transformator maksimal FIKga qaysi shart bajarilganda erishadi?",
                            "ru": "При каком условии достигается максимальный КПД трансформатора?",
                            "en": "Under what condition does a transformer reach maximum efficiency?",
                        },
                        "options_i18n": {
                            "uz": ["P0 = β² · Pk", "β = 0", "β = 2.0", "Pk = 0"],
                            "ru": ["P0 = β² · Pk", "β = 0", "β = 2.0", "Pk = 0"],
                            "en": ["P0 = β² · Pk", "β = 0", "β = 2.0", "Pk = 0"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "O'zak yo'qotishi (P0) chulg'am yo'qotishiga (β²·Pk) tenglashganda FIK maksimumga yetadi.",
                            "ru": "КПД максимален, когда постоянные потери P0 равны переменным β²·Pk.",
                            "en": "Maximum efficiency occurs when constant core losses equal variable copper losses.",
                        },
                    },
                    {
                        "id": "el_l3_q3",
                        "question_i18n": {
                            "uz": "Qaysi yuklama darajasidan yuqorida transformator o'ta yuklanish ogohlantirishi beriladi?",
                            "ru": "Выше какого уровня загрузки выдаётся предупреждение о перегрузке трансформатора?",
                            "en": "Above what loading ratio is a transformer overload warning triggered?",
                        },
                        "options_i18n": {
                            "uz": ["85% (β > 0.85)", "30% (β > 0.30)", "50% (β > 0.50)", "15% (β > 0.15)"],
                            "ru": ["85% (β > 0.85)", "30% (β > 0.30)", "50% (β > 0.50)", "15% (β > 0.15)"],
                            "en": ["85% (β > 0.85)", "30% (β > 0.30)", "50% (β > 0.50)", "15% (β > 0.15)"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Uzoq muddatli ishonchli ishlash uchun nominal yuklama 85% dan oshganda ogohlantirish beriladi.",
                            "ru": "При длительной загрузке выше 85% ускоряется старение изоляции, поэтому включается предупреждение.",
                            "en": "Sustained loading above 85% accelerates insulation aging and triggers an overload warning.",
                        },
                    },
                ],
            },
        ],
    },
    # -------------------------------------------------------------------------
    # 4. Energy Audit (ISO 50002)
    # -------------------------------------------------------------------------
    {
        "slug": "energy-audit-iso50002",
        "module_type": "audit",
        "title_i18n": {
            "uz": "Sanoat va bino energetik auditi (ISO 50002)",
            "ru": "Промышленный и строительный энергоаудит (ISO 50002)",
            "en": "Industrial & Building Energy Audit (ISO 50002)",
        },
        "description_i18n": {
            "uz": "Bino qobig'i issiqlik yo'qotishlari Q=ΣU·A·ΔT, SEC energiya samaradorligi klassi va ECM tadbirlarining ROI/qoplash tahlili.",
            "ru": "Теплопотери ограждающих конструкций Q=ΣU·A·ΔT, класс энергоэффективности SEC и расчёт ROI/окупаемости мероприятий ECM.",
            "en": "Building envelope heat loss Q=ΣU·A·ΔT, Specific Energy Consumption (SEC) rating, and ECM portfolio ROI & CO2 analysis.",
        },
        "difficulty": "beginner",
        "duration_hours": 8,
        "linked_lab": None,
        "order_index": 4,
        "lessons": [
            {
                "order_index": 1,
                "title_i18n": {
                    "uz": "Bino qobig'i issiqlik yo'qotishlari va U-koeffitsiyent",
                    "ru": "Теплопотери ограждающих конструкций и коэффициент U",
                    "en": "Building Envelope Heat Loss & U-Values",
                },
                "content_i18n": {
                    "uz": (
                        "## Transmissiya issiqlik yo'qotishlari\n\n"
                        "Binoning tashqi devor, deraza, tom va pol konstruksiyalari orqali yo'qotiladigan issiqlik quvvati:\n\n"
                        "$$Q = \\sum_i U_i \\cdot A_i \\cdot (T_{\\text{ichki}} - T_{\\text{tashqi}})$$\n\n"
                        "$U$ (Vt/(m²·K)) qanchalik kichik bo'lsa, konstruksiyaning issiqlik izolyatsiyasi shunchalik yaxshi bo'ladi."
                    ),
                    "ru": (
                        "## Трансмиссионные теплопотери\n\n"
                        "Теплопотери через стены, окна, кровлю и пол рассчитываются по формуле $Q = \\sum U_i A_i \\Delta T$. "
                        "Чем меньше коэффициент теплопередачи $U$ (Вт/(м²·К)), тем выше теплозащита здания."
                    ),
                    "en": (
                        "## Transmission Heat Loss\n\n"
                        "Steady-state envelope heat loss across walls, windows, roof, and floor is given by $Q = \\sum U_i A_i \\Delta T$. "
                        "Lower U-values (W/(m²·K)) indicate better thermal insulation."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "Q_loss",
                        "expression": "Q = sum(U_i * A_i) * (T_in - T_out) / 1000",
                        "unit": "kW",
                        "description_i18n": {
                            "uz": "Bino qobig'i orqali jami issiqlik yo'qotishi",
                            "ru": "Суммарные теплопотери через ограждения",
                            "en": "Total building envelope transmission heat loss",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "aud_l1_q1",
                        "question_i18n": {
                            "uz": "Devorning U-koeffitsiyentini 2 barobar kamaytirish devor orqali issiqlik yo'qotishiga qanday ta'sir qiladi?",
                            "ru": "Как снижение коэффициента U стены в 2 раза влияет на теплопотери через неё?",
                            "en": "How does halving a wall's U-value affect heat loss through that wall?",
                        },
                        "options_i18n": {
                            "uz": ["2 barobar kamayadi", "2 barobar oshadi", "O'zgarmaydi", "4 barobar oshadi"],
                            "ru": ["Снижается в 2 раза", "Увеличивается в 2 раза", "Не меняется", "Увеличивается в 4 раза"],
                            "en": ["Halves", "Doubles", "No change", "Quadruples"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Q = U·A·ΔT bo'lgani uchun U qiymatini ikki barobar kamaytirish issiqlik yo'qotishini ikki barobar qisqartiradi.",
                            "ru": "Теплопотери прямо пропорциональны U: снижение U в 2 раза уменьшает потери вдвое.",
                            "en": "Heat loss is directly proportional to U, so halving U halves transmission heat loss.",
                        },
                    },
                    {
                        "id": "aud_l1_q2",
                        "question_i18n": {
                            "uz": "U-koeffitsiyentning SI tizimidagi o'lchov birligi nima?",
                            "ru": "Какова единица измерения коэффициента теплопередачи U в СИ?",
                            "en": "What is the SI unit of thermal transmittance (U-value)?",
                        },
                        "options_i18n": {
                            "uz": ["Vt/(m²·K)", "kVt·soat/m²", "J/kg", "Pa·s"],
                            "ru": ["Вт/(м²·К)", "кВт·ч/м²", "Дж/кг", "Па·с"],
                            "en": ["W/(m²·K)", "kWh/m²", "J/kg", "Pa·s"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Issiqlik o'tkazuvchanlik koeffitsiyenti U = Vt/(m²·K) da o'lchanadi.",
                            "ru": "Коэффициент теплопередачи измеряется в Вт/(м²·К).",
                            "en": "Thermal transmittance U is measured in W/(m²·K).",
                        },
                    },
                    {
                        "id": "aud_l1_q3",
                        "question_i18n": {
                            "uz": "Ichki harorat 20 °C, tashqi harorat -5 °C bo'lsa, ΔT nechaga teng?",
                            "ru": "Если внутренняя температура 20 °C, а наружная -5 °C, чему равно ΔT?",
                            "en": "If indoor temperature is 20 °C and outdoor temperature is -5 °C, what is ΔT?",
                        },
                        "options_i18n": {
                            "uz": ["15 K", "25 K", "-15 K", "20 K"],
                            "ru": ["15 К", "25 К", "-15 К", "20 К"],
                            "en": ["15 K", "25 K", "-15 K", "20 K"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "ΔT = 20 - (-5) = 25 K.",
                            "ru": "ΔT = 20 - (-5) = 25 К.",
                            "en": "ΔT = 20 - (-5) = 25 K.",
                        },
                    },
                ],
            },
            {
                "order_index": 2,
                "title_i18n": {
                    "uz": "Solishtirma energiya sarfi (SEC) va ISO 50002 klassifikatsiyasi",
                    "ru": "Удельное энергопотребление (SEC) и классификация ISO 50002",
                    "en": "Specific Energy Consumption (SEC) & ISO 50002 Rating",
                },
                "content_i18n": {
                    "uz": (
                        "## SEC ko'rsatkichi\n\n"
                        "**SEC (Specific Energy Consumption)** — binoning 1 m² isitiladigan maydoniga to'g'ri keladigan "
                        "yillik jami energiya sarfi (kVt·soat/(m²·yil)).\n\n"
                        "SEC ≤ 50 kVt·soat/m²/yil binolar **A+**, 90 gacha **A**, 140 gacha **B**, 450 dan yuqorisi esa **G** sinfiga kiradi."
                    ),
                    "ru": (
                        "## Показатель SEC\n\n"
                        "**SEC** — годовое суммарное энергопотребление на 1 м² отапливаемой площади (кВт·ч/(м²·год)). "
                        "Здания с SEC ≤ 50 относятся к классу **A+**, выше 450 — к классу **G**."
                    ),
                    "en": (
                        "## Specific Energy Consumption (SEC)\n\n"
                        "**SEC** measures annual total energy consumption per square meter of conditioned floor area (kWh/m²/yr), "
                        "assigning buildings from **A+** (≤ 50) down to **G** (> 450)."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "SEC",
                        "expression": "SEC = (E_elec + E_heat) / A_heated",
                        "unit": "kWh/(m2*yr)",
                        "description_i18n": {
                            "uz": "Solishtirma yillik energiya iste'moli",
                            "ru": "Удельное годовое энергопотребление",
                            "en": "Specific annual energy consumption",
                        },
                    }
                ],
                "quiz_data": [
                    {
                        "id": "aud_l2_q1",
                        "question_i18n": {
                            "uz": "1000 m² binoda yillik elektr 80,000 kVt·soat va issiqlik 120,000 kVt·soat bo'lsa, SEC qancha?",
                            "ru": "Для здания 1000 м² с потреблением 80 000 кВт·ч эл. и 120 000 кВт·ч тепла чему равен SEC?",
                            "en": "For a 1000 m² building using 80,000 kWh electricity and 120,000 kWh heating, what is SEC?",
                        },
                        "options_i18n": {
                            "uz": ["80 kVt·soat/m²/yil", "120 kVt·soat/m²/yil", "200 kVt·soat/m²/yil", "400 kVt·soat/m²/yil"],
                            "ru": ["80 кВт·ч/м²/год", "120 кВт·ч/м²/год", "200 кВт·ч/м²/год", "400 кВт·ч/м²/год"],
                            "en": ["80 kWh/m²/yr", "120 kWh/m²/yr", "200 kWh/m²/yr", "400 kWh/m²/yr"],
                        },
                        "correct_index": 2,
                        "explanation_i18n": {
                            "uz": "SEC = (80,000 + 120,000) / 1000 = 200 kVt·soat/m²/yil.",
                            "ru": "SEC = (80 000 + 120 000) / 1000 = 200 кВт·ч/м²/год.",
                            "en": "SEC = (80,000 + 120,000) / 1000 = 200 kWh/m²/yr.",
                        },
                    },
                    {
                        "id": "aud_l2_q2",
                        "question_i18n": {
                            "uz": "Qaysi energiya sinfi eng yuqori samaradorlikni bildiradi?",
                            "ru": "Какой класс энергоэффективности означает наивысшую эффективность?",
                            "en": "Which energy class represents the highest efficiency?",
                        },
                        "options_i18n": {
                            "uz": ["G", "D", "A+", "C"],
                            "ru": ["G", "D", "A+", "C"],
                            "en": ["G", "D", "A+", "C"],
                        },
                        "correct_index": 2,
                        "explanation_i18n": {
                            "uz": "A+ sinfi eng past solishtirma energiya sarfini (≤ 50 kVt·soat/m²/yil) bildiradi.",
                            "ru": "Класс A+ соответствует минимальному удельному энергопотреблению (≤ 50 кВт·ч/м²/год).",
                            "en": "Class A+ indicates ultra-low SEC (≤ 50 kWh/m²/yr).",
                        },
                    },
                    {
                        "id": "aud_l2_q3",
                        "question_i18n": {
                            "uz": "ISO 50002 standarti qaysi sohaga tegishli?",
                            "ru": "К какой области относится стандарт ISO 50002?",
                            "en": "What domain does the ISO 50002 standard govern?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Energetik auditlarni o'tkazish talablari",
                                "Dasturiy ta'minot litsenziyalari",
                                "Yo'l harakati qoidalari",
                                "Oziq-ovqat xavfsizligi",
                            ],
                            "ru": [
                                "Требования к проведению энергоаудитов",
                                "Лицензирование ПО",
                                "Правила дорожного движения",
                                "Пищевая безопасность",
                            ],
                            "en": [
                                "Requirements for conducting energy audits",
                                "Software licensing",
                                "Traffic regulations",
                                "Food safety",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "ISO 50002 xalqaro energetik audit jarayoni va hisobot talablarini belgilaydi.",
                            "ru": "ISO 50002 устанавливает международные требования к энергоаудитам.",
                            "en": "ISO 50002 specifies international requirements and guidance for energy audits.",
                        },
                    },
                ],
            },
            {
                "order_index": 3,
                "title_i18n": {
                    "uz": "Energiya tejash tadbirlari (ECM): LED, VFD, izolyatsiya va ROI",
                    "ru": "Мероприятия по энергосбережению (ECM): LED, ЧРП, изоляция и ROI",
                    "en": "Energy Conservation Measures (ECM): LED, VFD, Insulation & ROI",
                },
                "content_i18n": {
                    "uz": (
                        "## ECM portfelini baholash\n\n"
                        "Energetik audit natijasida iqtisodiy jihatdan asoslangan **ECM** tadbirlari tanlanadi:\n"
                        "- **LED yoritish**: elektr energiyasini 15–50% gacha tejaydi, qoplash muddati 1–2 yil.\n"
                        "- **Chastota o'zgartkichlar (VFD)**: nasos va ventilyatorlarda kubik qonun ($P \\propto n^3$) hisobiga katta tejamkorlik beradi.\n"
                        "- **Devor issiqlik izolyatsiyasi**: isitish yuklamasini 25–35% kamaytiradi."
                    ),
                    "ru": (
                        "## Оценка портфеля ECM\n\n"
                        "По итогам энергоаудита формируется портфель мероприятий **ECM**:\n"
                        "- **LED-освещение**: окупаемость 1–2 года.\n"
                        "- **ЧРП (VFD)** для насосов и вентиляторов: экономия по кубическому закону ($P \\propto n^3$).\n"
                        "- **Теплоизоляция стен**: снижение теплопотерь на 25–35%."
                    ),
                    "en": (
                        "## Evaluating ECM Portfolios\n\n"
                        "Energy audits prioritize cost-effective **ECMs** by simple payback and ROI:\n"
                        "- **LED Lighting**: fast 1–2 year payback.\n"
                        "- **VFD Motors**: leverages affinity cube law ($P \\propto n^3$) on pumps and fans.\n"
                        "- **Wall Insulation**: cuts space heating demand by 25–35%."
                    ),
                },
                "formulas": [
                    {
                        "symbol": "Payback",
                        "expression": "Payback = CAPEX / Annual_Savings_USD",
                        "unit": "years",
                        "description_i18n": {
                            "uz": "Oddiy qoplash muddati",
                            "ru": "Простой срок окупаемости",
                            "en": "Simple payback period",
                        },
                    },
                    {
                        "symbol": "ROI",
                        "expression": "ROI = (Annual_Savings_USD / CAPEX) * 100%",
                        "unit": "%/yr",
                        "description_i18n": {
                            "uz": "Yillik investitsiya rentabelligi",
                            "ru": "Годовая рентабельность инвестиций",
                            "en": "Annual return on investment",
                        },
                    },
                ],
                "quiz_data": [
                    {
                        "id": "aud_l3_q1",
                        "question_i18n": {
                            "uz": "Agar ECM CAPEX = $6,000 va yillik tejamkorlik $2,000 bo'lsa, qoplash muddati qancha?",
                            "ru": "Если CAPEX = $6 000 и годовая экономия $2 000, каков срок окупаемости?",
                            "en": "If ECM CAPEX is $6,000 and annual savings are $2,000, what is the payback period?",
                        },
                        "options_i18n": {
                            "uz": ["1.5 yil", "3.0 yil", "6.0 yil", "0.33 yil"],
                            "ru": ["1.5 года", "3.0 года", "6.0 лет", "0.33 года"],
                            "en": ["1.5 years", "3.0 years", "6.0 years", "0.33 years"],
                        },
                        "correct_index": 1,
                        "explanation_i18n": {
                            "uz": "Payback = 6000 / 2000 = 3.0 yil.",
                            "ru": "Срок окупаемости = 6000 / 2000 = 3.0 года.",
                            "en": "Payback = $6,000 / $2,000 = 3.0 years.",
                        },
                    },
                    {
                        "id": "aud_l3_q2",
                        "question_i18n": {
                            "uz": "Nasos va ventilyatorlarda VFD quvvatni qaysi qonun asosida keskin kamaytiradi?",
                            "ru": "По какому закону ЧРП (VFD) резко снижает мощность насосов и вентиляторов?",
                            "en": "Which affinity law explains the large power savings of VFDs on pumps and fans?",
                        },
                        "options_i18n": {
                            "uz": [
                                "Quvvat aylanish tezligining kubiga proporsional (P ∝ n³)",
                                "Om qonuni",
                                "Boyl-Mariott qonuni",
                                "Kvadrat ildiz qonuni",
                            ],
                            "ru": [
                                "Мощность пропорциональна кубу частоты вращения (P ∝ n³)",
                                "Закон Ома",
                                "Закон Бойля-Мариотта",
                                "Закон квадратного корня",
                            ],
                            "en": [
                                "Power scales with the cube of speed (P ∝ n³)",
                                "Ohm's law",
                                "Boyle's law",
                                "Square-root law",
                            ],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Tezlikni 20% kamaytirish quvvatni taxminan 49% ga qisqartiradi (0.8³ = 0.512).",
                            "ru": "Снижение скорости на 20% уменьшает потребляемую мощность почти на 49% (0.8³ = 0.512).",
                            "en": "A 20% speed reduction cuts power by nearly 49% (0.8³ = 0.512).",
                        },
                    },
                    {
                        "id": "aud_l3_q3",
                        "question_i18n": {
                            "uz": "ECM tadbirlari joriy etilgandan so'ng binoning SEC ko'rsatkichi qanday o'zgaradi?",
                            "ru": "Как меняется показатель SEC здания после внедрения мероприятий ECM?",
                            "en": "How does a building's SEC change after implementing ECMs?",
                        },
                        "options_i18n": {
                            "uz": ["Kamayadi", "Oshadi", "O'zgarmaydi", "Manfiy bo'ladi"],
                            "ru": ["Снижается", "Растёт", "Не меняется", "Становится отрицательным"],
                            "en": ["Decreases", "Increases", "Remains unchanged", "Becomes negative"],
                        },
                        "correct_index": 0,
                        "explanation_i18n": {
                            "uz": "Energiya tejalishi natijasida 1 m² ga to'g'ri keladigan yillik iste'mol (SEC) pasayadi.",
                            "ru": "За счёт экономии энергии удельное потребление на 1 м² (SEC) снижается.",
                            "en": "Energy savings lower annual energy use per square meter (SEC).",
                        },
                    },
                ],
            },
        ],
    },
]


async def seed_courses(session: AsyncSession) -> dict[str, int]:
    """Idempotently upsert all 4 core engineering courses and their trilingual lessons."""
    courses_created = 0
    courses_updated = 0
    lessons_created = 0
    lessons_updated = 0

    for course_data in COURSES_SEED_DATA:
        lessons_data = course_data["lessons"]
        stmt = select(Course).where(Course.slug == course_data["slug"])
        course = (await session.execute(stmt)).scalar_one_or_none()

        if course is None:
            course = Course(
                slug=course_data["slug"],
                module_type=course_data["module_type"],
                title_i18n=course_data["title_i18n"],
                description_i18n=course_data["description_i18n"],
                difficulty=course_data["difficulty"],
                duration_hours=course_data["duration_hours"],
                linked_lab=course_data["linked_lab"],
                order_index=course_data["order_index"],
            )
            session.add(course)
            await session.flush()
            courses_created += 1
        else:
            course.module_type = course_data["module_type"]
            course.title_i18n = course_data["title_i18n"]
            course.description_i18n = course_data["description_i18n"]
            course.difficulty = course_data["difficulty"]
            course.duration_hours = course_data["duration_hours"]
            course.linked_lab = course_data["linked_lab"]
            course.order_index = course_data["order_index"]
            courses_updated += 1

        for lesson_data in lessons_data:
            les_stmt = select(Lesson).where(
                Lesson.course_id == course.id,
                Lesson.order_index == lesson_data["order_index"],
            )
            lesson = (await session.execute(les_stmt)).scalar_one_or_none()

            if lesson is None:
                lesson = Lesson(
                    course_id=course.id,
                    order_index=lesson_data["order_index"],
                    title_i18n=lesson_data["title_i18n"],
                    content_i18n=lesson_data["content_i18n"],
                    formulas=lesson_data["formulas"],
                    quiz_data=lesson_data["quiz_data"],
                )
                session.add(lesson)
                lessons_created += 1
            else:
                lesson.title_i18n = lesson_data["title_i18n"]
                lesson.content_i18n = lesson_data["content_i18n"]
                lesson.formulas = lesson_data["formulas"]
                lesson.quiz_data = lesson_data["quiz_data"]
                lessons_updated += 1

    await session.commit()
    return {
        "courses_created": courses_created,
        "courses_updated": courses_updated,
        "lessons_created": lessons_created,
        "lessons_updated": lessons_updated,
    }


async def seed_all() -> dict[str, int]:
    """Run idempotent seeding against the configured runtime database."""
    async with AsyncSessionLocal() as session:
        return await seed_courses(session)


async def _main() -> None:
    stats = await seed_all()
    print(
        f"Seed complete: courses(created={stats['courses_created']}, updated={stats['courses_updated']}), "
        f"lessons(created={stats['lessons_created']}, updated={stats['lessons_updated']})"
    )


if __name__ == "__main__":
    asyncio.run(_main())
