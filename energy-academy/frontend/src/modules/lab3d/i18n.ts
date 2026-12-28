import type { Language } from '../../i18n/types';
import type { LabType } from '../../api/labs';

export interface ComponentSpecCopy {
  name: string;
  role: string;
  equation: string;
}

export interface Lab3DDictionary {
  tabs: Record<LabType, string>;
  controlsTitle: string;
  telemetryTitle: string;
  inspectorTitle: string;
  inspectorHint: string;
  resetCamera: string;
  resetParams: string;
  saveSessionTitle: string;
  sessionNamePlaceholder: string;
  saveButton: string;
  savingButton: string;
  savedSuccess: string;
  deletedSuccess: string;
  loadedSuccess: string;
  savedSessionsTitle: string;
  noSavedSessions: string;
  loadButton: string;
  loginPrompt: string;
  statusNormal: string;
  statusWarning: string;
  statusCritical: string;
  statusOverload: string;
  thermal: {
    boilerPressure: string;
    steamTemp: string;
    fuelFlow: string;
    ambientTemp: string;
    turbineRpm: string;
    shaftPower: string;
    thermalEff: string;
    boilerHeat: string;
    condenserLoad: string;
    specificFuel: string;
  };
  solar: {
    sunHour: string;
    panelTilt: string;
    irradiance: string;
    ambientTemp: string;
    autoTracker: string;
    sunElevation: string;
    incidenceAngle: string;
    effectiveIrradiance: string;
    cellTemp: string;
    dcPower: string;
    acPower: string;
    inverterEff: string;
    dailyYield: string;
  };
  substation: {
    loadFactor: string;
    ambientTemp: string;
    tapPosition: string;
    coolingFans: string;
    breakerClosed: string;
    apparentPower: string;
    activePower: string;
    totalLosses: string;
    efficiency: string;
    oilTemp: string;
    hotSpotTemp: string;
    secondaryVoltage: string;
    fanRpm: string;
    breakerOpenBanner: string;
  };
  components: Record<string, ComponentSpecCopy>;
}

export const LAB3D_COPY: Record<Language, Lab3DDictionary> = {
  uz: {
    tabs: {
      thermal_turbine: 'Issiqlik elektr stansiyasi (IES)',
      solar_tracker: 'Quyosh FES (3D Treker)',
      substation_110kv: '110/10 kV Podstansiya',
    },
    controlsTitle: 'Simulyatsiya boshqaruv paneli',
    telemetryTitle: 'Jonli SCADA telemetriya',
    inspectorTitle: '3D Komponent inspektori',
    inspectorHint: 'Muhandislik xususiyatlarini ko‘rish uchun 3D sahnadagi uskunani bosing.',
    resetCamera: 'Kamerani tiklash',
    resetParams: 'Standart rejim',
    saveSessionTitle: 'Tajriba sessiyasini saqlash',
    sessionNamePlaceholder: 'Sessiya nomi (masalan: 16 MPa yuqori yuklama)',
    saveButton: 'Sessiyani saqlash',
    savingButton: 'Saqlanmoqda...',
    savedSuccess: '3D laboratoriya sessiyasi muvaffaqiyatli saqlandi!',
    deletedSuccess: 'Sessiya o‘chirildi.',
    loadedSuccess: 'Saqlangan parametrlar sahnaga yuklandi.',
    savedSessionsTitle: 'Saqlangan 3D tajribalar',
    noSavedSessions: 'Ushbu laboratoriya uchun saqlangan sessiyalar yo‘q.',
    loadButton: 'Yuklash',
    loginPrompt: 'Tajriba sessiyalarini saqlash va yuklash uchun tizimga kiring.',
    statusNormal: 'Me’yorda',
    statusWarning: 'Ogohlantirish',
    statusCritical: 'Kritik holat',
    statusOverload: 'O‘ta yuklanish',
    thermal: {
      boilerPressure: 'Qozon bug‘ bosimi (P₁)',
      steamTemp: 'Bug‘ harorati (T₁)',
      fuelFlow: 'Yoqilg‘i sarfi (ṁ_fuel)',
      ambientTemp: 'Atrof-muhit harorati',
      turbineRpm: 'Turbina aylanishi',
      shaftPower: 'Elektr quvvati (P_e)',
      thermalEff: 'Termik FIK (η_th)',
      boilerHeat: 'Qozon issiqlik quvvati',
      condenserLoad: 'Kondensator yuklamasi',
      specificFuel: 'Yoqilg‘i sarfi (b_e)',
    },
    solar: {
      sunHour: 'Quyosh vaqti (soat)',
      panelTilt: 'Panel qiyalik burchagi',
      irradiance: 'Quyosh radiatsiyasi (G)',
      ambientTemp: 'Havo harorati',
      autoTracker: '1-o‘qli avto-treker',
      sunElevation: 'Quyosh balandligi',
      incidenceAngle: 'Tushish burchagi (θ)',
      effectiveIrradiance: 'Samarali nurlanish',
      cellTemp: 'Element harorati',
      dcPower: 'DC quvvat',
      acPower: 'AC chiqish quvvati',
      inverterEff: 'Inverter FIK',
      dailyYield: 'Kunlik generatsiya',
    },
    substation: {
      loadFactor: 'Yuklama darajasi (β)',
      ambientTemp: 'Atrof-muhit harorati',
      tapPosition: 'RPN pog‘onasi (Tap)',
      coolingFans: 'Sovutish ventilyatorlari (ONAF)',
      breakerClosed: '110 kV o‘chirgich yopiq',
      apparentPower: 'To‘la quvvat (S)',
      activePower: 'Aktiv quvvat (P)',
      totalLosses: 'Jami yo‘qotishlar',
      efficiency: 'Transformator FIK',
      oilTemp: 'Yuqori moy harorati',
      hotSpotTemp: 'Chulg‘am qizish nuqtasi',
      secondaryVoltage: '10 kV shina kuchlanishi',
      fanRpm: 'Ventilyator tezligi',
      breakerOpenBanner: '110 kV SF6 o‘chirgich ochiq — transformator tarmoqdan uzilgan.',
    },
    components: {
      boiler: {
        name: 'Bug‘ qozoni va o‘txona',
        role: 'Yoqilg‘i kimyoviy energiyasini yuqori bosimli o‘ta qizdirilgan bug‘ energiyasiga aylantiradi.',
        equation: 'Q_boiler = ṁ_fuel · LHV · η_b',
      },
      steam_turbine: {
        name: 'Bug‘ turbinasi (YuB/OB/PB)',
        role: 'Bug‘ entalpiyasini aylanma mexanik momentga aylantiruvchi ko‘p pog‘onali rotor.',
        equation: 'P_t = ṁ · (h₁ - h₂) · η_oi · η_m',
      },
      generator: {
        name: 'Sinxron turbogenerator',
        role: 'Turbina valining mexanik quvvatini 50 Hz uch fazali elektr energiyasiga aylantiradi.',
        equation: 'P_e = P_t · η_g,  f = p·n / 60',
      },
      condenser: {
        name: 'Vakuum kondensatori',
        role: 'Ishlatilgan bug‘ni sovutib kondensatga aylantiradi va turbina chiqishida vakuum yaratadi.',
        equation: 'Q_cond = Q_boiler - P_e',
      },
      sun_source: {
        name: 'Quyosh nurlanish manbai',
        role: 'Kun davomida osmon yoyi bo‘ylab harakatlanib panellarga tushish burchagini belgilaydi.',
        equation: 'G_eff = G · sin(α) · cos(θ)',
      },
      pv_array: {
        name: 'Fotoelektr (PV) treker massivi',
        role: '60 kWp quvvatli kremniy panellar quyosh nurlanishini to‘g‘ridan-to‘g‘ri DC tokka aylantiradi.',
        equation: 'P_DC = P_rated · (G_eff / 1000) · [1 + γ(T_c - 25)]',
      },
      inverter: {
        name: 'Markaziy tarmoq inverteri',
        role: 'MPPT algoritmi bilan DC quvvatni sinxronlangan uch fazali AC tarmoq energiyasiga aylantiradi.',
        equation: 'P_AC = P_DC · η_inv',
      },
      power_transformer: {
        name: '40 MVA 110/10 kV kuch transformatori',
        role: '110 kV yuqori kuchlanishni 10 kV taqsimlash tarmog‘iga pasaytiruvchi moyli transformator.',
        equation: 'ΔP = P₀ + β² · P_k',
      },
      cooling_radiators: {
        name: 'ONAF radiator va ventilyatorlar',
        role: 'Transformator moyini majburiy havo oqimi bilan sovutib chulg‘am izolyatsiyasini himoyalaydi.',
        equation: 'T_oil = T_amb + ΔT_oil(β)',
      },
      circuit_breaker: {
        name: '110 kV SF6 elegazli o‘chirgich',
        role: 'Nominal va qisqa tutashuv toklarini xavfsiz uzish-ulash uchun yuqori voltli kommutatsiya apparati.',
        equation: 'I_n = S_n / (√3 · U_n)',
      },
      hv_busbars: {
        name: '110 kV / 10 kV yig‘ma shinalar',
        role: 'Podstansiya bo‘ylab uch fazali quvvat oqimini taqsimlovchi alyuminiy shinalar va izolyatorlar.',
        equation: 'S = √3 · U · I',
      },
    },
  },
  ru: {
    tabs: {
      thermal_turbine: 'Тепловая электростанция (ТЭС)',
      solar_tracker: 'Солнечная ФЭС (3D Трекер)',
      substation_110kv: 'Подстанция 110/10 кВ',
    },
    controlsTitle: 'Панель управления симуляцией',
    telemetryTitle: 'Живая SCADA телеметрия',
    inspectorTitle: 'Инспектор 3D-компонентов',
    inspectorHint: 'Нажмите на оборудование в 3D-сцене для просмотра характеристик и уравнений.',
    resetCamera: 'Сброс камеры',
    resetParams: 'Сброс параметров',
    saveSessionTitle: 'Сохранить эксперимент',
    sessionNamePlaceholder: 'Название сессии (напр.: Режим 16 МПа)',
    saveButton: 'Сохранить сессию',
    savingButton: 'Сохранение...',
    savedSuccess: 'Сессия 3D-лаборатории успешно сохранена!',
    deletedSuccess: 'Сессия удалена.',
    loadedSuccess: 'Сохранённые параметры загружены в сцену.',
    savedSessionsTitle: 'Сохранённые 3D-эксперименты',
    noSavedSessions: 'Для этой лаборатории пока нет сохранённых сессий.',
    loadButton: 'Загрузить',
    loginPrompt: 'Войдите в систему, чтобы сохранять и загружать 3D-сессии.',
    statusNormal: 'Норма',
    statusWarning: 'Предупреждение',
    statusCritical: 'Критический',
    statusOverload: 'Перегрузка',
    thermal: {
      boilerPressure: 'Давление пара в котле (P₁)',
      steamTemp: 'Температура пара (T₁)',
      fuelFlow: 'Расход топлива (ṁ_fuel)',
      ambientTemp: 'Температура среды',
      turbineRpm: 'Частота вращения',
      shaftPower: 'Электрическая мощность',
      thermalEff: 'Термический КПД (η_th)',
      boilerHeat: 'Тепловая мощность котла',
      condenserLoad: 'Нагрузка конденсатора',
      specificFuel: 'Удельный расход (b_e)',
    },
    solar: {
      sunHour: 'Солнечное время (ч)',
      panelTilt: 'Угол наклона панелей',
      irradiance: 'Солнечная радиация (G)',
      ambientTemp: 'Температура воздуха',
      autoTracker: 'Одноосевой автотрекер',
      sunElevation: 'Высота Солнца',
      incidenceAngle: 'Угол падения (θ)',
      effectiveIrradiance: 'Эффективная радиация',
      cellTemp: 'Температура ячеек',
      dcPower: 'Мощность DC',
      acPower: 'Выходная мощность AC',
      inverterEff: 'КПД инвертора',
      dailyYield: 'Суточная выработка',
    },
    substation: {
      loadFactor: 'Коэффициент загрузки (β)',
      ambientTemp: 'Температура среды',
      tapPosition: 'Ступень РПН (Tap)',
      coolingFans: 'Вентиляторы охлаждения (ONAF)',
      breakerClosed: 'Выключатель 110 кВ замкнут',
      apparentPower: 'Полная мощность (S)',
      activePower: 'Активная мощность (P)',
      totalLosses: 'Суммарные потери',
      efficiency: 'КПД трансформатора',
      oilTemp: 'Температура масла',
      hotSpotTemp: 'Горячая точка обмотки',
      secondaryVoltage: 'Напряжение шин 10 кВ',
      fanRpm: 'Скорость вентиляторов',
      breakerOpenBanner: 'Элегазовый выключатель 110 кВ разомкнут — трансформатор обесточен.',
    },
    components: {
      boiler: {
        name: 'Паровой котёл и топка',
        role: 'Преобразует химическую энергию топлива в перегретый пар высокого давления.',
        equation: 'Q_boiler = ṁ_fuel · LHV · η_b',
      },
      steam_turbine: {
        name: 'Паровая турбина (ЦВД/ЦСД/ЦНД)',
        role: 'Многоступенчатый ротор, преобразующий энтальпию пара в крутящий момент.',
        equation: 'P_t = ṁ · (h₁ - h₂) · η_oi · η_m',
      },
      generator: {
        name: 'Синхронный турбогенератор',
        role: 'Преобразует механическую мощность вала турбины в трёхфазный ток 50 Гц.',
        equation: 'P_e = P_t · η_g,  f = p·n / 60',
      },
      condenser: {
        name: 'Вакуумный конденсатор',
        role: 'Конденсирует отработавший пар и поддерживает глубокий вакуум за турбиной.',
        equation: 'Q_cond = Q_boiler - P_e',
      },
      sun_source: {
        name: 'Источник солнечного излучения',
        role: 'Движется по небесной дуге в течение дня, определяя угол падения лучей.',
        equation: 'G_eff = G · sin(α) · cos(θ)',
      },
      pv_array: {
        name: 'Фотоэлектрический массив с трекером',
        role: 'Кремниевые модули 60 кВтp, преобразующие солнечную радиацию в постоянный ток.',
        equation: 'P_DC = P_rated · (G_eff / 1000) · [1 + γ(T_c - 25)]',
      },
      inverter: {
        name: 'Центральный сетевой инвертор',
        role: 'Отслеживает точку MPPT и преобразует DC в синхронизированный переменный ток AC.',
        equation: 'P_AC = P_DC · η_inv',
      },
      power_transformer: {
        name: 'Силовой трансформатор 40 МВА 110/10 кВ',
        role: 'Масляный трансформатор, понижающий напряжение с 110 кВ до распределительной сети 10 кВ.',
        equation: 'ΔP = P₀ + β² · P_k',
      },
      cooling_radiators: {
        name: 'Радиаторы и вентиляторы ONAF',
        role: 'Принудительное воздушное охлаждение масла для защиты изоляции обмоток.',
        equation: 'T_oil = T_amb + ΔT_oil(β)',
      },
      circuit_breaker: {
        name: 'Элегазовый выключатель 110 кВ (SF6)',
        role: 'Высоковольтный коммутационный аппарат для отключения рабочих токов и токов КЗ.',
        equation: 'I_n = S_n / (√3 · U_n)',
      },
      hv_busbars: {
        name: 'Сборные шины 110 кВ / 10 кВ',
        role: 'Алюминиевые шины и фарфоровые вводы для распределения мощности на подстанции.',
        equation: 'S = √3 · U · I',
      },
    },
  },
  en: {
    tabs: {
      thermal_turbine: 'Thermal Power Plant (Steam)',
      solar_tracker: 'Solar PV Plant (3D Tracker)',
      substation_110kv: '110/10 kV Substation',
    },
    controlsTitle: 'Simulation Controls',
    telemetryTitle: 'Live SCADA Telemetry',
    inspectorTitle: '3D Component Inspector',
    inspectorHint: 'Click any equipment assembly in the 3D scene to inspect its physics and live metrics.',
    resetCamera: 'Reset Camera',
    resetParams: 'Reset Defaults',
    saveSessionTitle: 'Save Experiment Session',
    sessionNamePlaceholder: 'Session title (e.g. 16 MPa High-Load Run)',
    saveButton: 'Save Session',
    savingButton: 'Saving...',
    savedSuccess: '3D laboratory session saved!',
    deletedSuccess: 'Session deleted.',
    loadedSuccess: 'Saved parameters loaded into the 3D scene.',
    savedSessionsTitle: 'Saved 3D Lab Sessions',
    noSavedSessions: 'No saved sessions yet for this laboratory.',
    loadButton: 'Load',
    loginPrompt: 'Sign in to save, reload, and manage your 3D laboratory experiments.',
    statusNormal: 'Normal',
    statusWarning: 'Warning',
    statusCritical: 'Critical',
    statusOverload: 'Overload',
    thermal: {
      boilerPressure: 'Boiler Pressure (P₁)',
      steamTemp: 'Steam Temperature (T₁)',
      fuelFlow: 'Fuel Flow Rate (ṁ_fuel)',
      ambientTemp: 'Ambient Temperature',
      turbineRpm: 'Turbine Speed',
      shaftPower: 'Shaft / Electrical Power',
      thermalEff: 'Thermal Efficiency (η_th)',
      boilerHeat: 'Boiler Heat Input',
      condenserLoad: 'Condenser Load',
      specificFuel: 'Specific Fuel Rate (b_e)',
    },
    solar: {
      sunHour: 'Solar Time (Hour)',
      panelTilt: 'Panel Tilt Angle',
      irradiance: 'Solar Irradiance (G)',
      ambientTemp: 'Ambient Temperature',
      autoTracker: 'Single-Axis Auto-Tracker',
      sunElevation: 'Sun Elevation',
      incidenceAngle: 'Incidence Angle (θ)',
      effectiveIrradiance: 'Effective Irradiance',
      cellTemp: 'Cell Temperature',
      dcPower: 'DC Array Power',
      acPower: 'AC Output Power',
      inverterEff: 'Inverter Efficiency',
      dailyYield: 'Est. Daily Yield',
    },
    substation: {
      loadFactor: 'Load Factor (β)',
      ambientTemp: 'Ambient Temperature',
      tapPosition: 'OLTC Tap Position',
      coolingFans: 'Cooling Fans (ONAF)',
      breakerClosed: '110 kV Breaker Closed',
      apparentPower: 'Apparent Power (S)',
      activePower: 'Active Power (P)',
      totalLosses: 'Total Losses',
      efficiency: 'Transformer Efficiency',
      oilTemp: 'Top-Oil Temperature',
      hotSpotTemp: 'Winding Hot-Spot',
      secondaryVoltage: '10 kV Bus Voltage',
      fanRpm: 'Cooling Fan Speed',
      breakerOpenBanner: '110 kV SF6 circuit breaker is OPEN — transformer is de-energized.',
    },
    components: {
      boiler: {
        name: 'Steam Boiler & Furnace',
        role: 'Converts fuel thermal energy into high-pressure superheated steam.',
        equation: 'Q_boiler = ṁ_fuel · LHV · η_b',
      },
      steam_turbine: {
        name: 'Steam Turbine (HP/IP/LP)',
        role: 'Multi-stage rotor converting steam enthalpy drop into shaft torque.',
        equation: 'P_t = ṁ · (h₁ - h₂) · η_oi · η_m',
      },
      generator: {
        name: 'Synchronous Generator',
        role: 'Converts mechanical turbine shaft power into 50 Hz 3-phase electrical output.',
        equation: 'P_e = P_t · η_g,  f = p·n / 60',
      },
      condenser: {
        name: 'Vacuum Condenser',
        role: 'Condenses exhaust steam back to feedwater while maintaining turbine exhaust vacuum.',
        equation: 'Q_cond = Q_boiler - P_e',
      },
      sun_source: {
        name: 'Solar Radiation Source',
        role: 'Traverses the diurnal sky arc, governing elevation and ray incidence angle.',
        equation: 'G_eff = G · sin(α) · cos(θ)',
      },
      pv_array: {
        name: 'PV Single-Axis Tracker Array',
        role: '60 kWp silicon PV tables converting plane-of-array irradiance into DC power.',
        equation: 'P_DC = P_rated · (G_eff / 1000) · [1 + γ(T_c - 25)]',
      },
      inverter: {
        name: 'Central Grid Inverter',
        role: 'Performs MPPT and converts DC array output into grid-synchronized AC power.',
        equation: 'P_AC = P_DC · η_inv',
      },
      power_transformer: {
        name: '40 MVA 110/10 kV Power Transformer',
        role: 'Oil-immersed power transformer stepping down 110 kV transmission to 10 kV distribution.',
        equation: 'ΔP = P₀ + β² · P_k',
      },
      cooling_radiators: {
        name: 'ONAF Cooling Radiators & Fans',
        role: 'Forced-air radiator banks removing core and copper heat from transformer oil.',
        equation: 'T_oil = T_amb + ΔT_oil(β)',
      },
      circuit_breaker: {
        name: '110 kV SF6 Circuit Breaker',
        role: 'High-voltage switching assembly isolating the transformer under load or fault conditions.',
        equation: 'I_n = S_n / (√3 · U_n)',
      },
      hv_busbars: {
        name: '110 kV / 10 kV Busbars & Bushings',
        role: 'Overhead aluminum busbars and porcelain bushings carrying 3-phase power.',
        equation: 'S = √3 · U · I',
      },
    },
  },
};
