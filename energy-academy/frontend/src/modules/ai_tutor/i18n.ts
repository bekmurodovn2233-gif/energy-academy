import type { Language } from '../../i18n/types';
import type { TopicModule } from '../../api/aiTutor';

export interface AiTutorTopicCopy {
  label: string;
  shortLabel: string;
  description: string;
}

export interface AiTutorDictionary {
  topics: Record<TopicModule, AiTutorTopicCopy>;
  sidebar: {
    title: string;
    newConversation: string;
    empty: string;
    deleteAriaLabel: string;
  };
  engine: {
    geminiLabel: string;
    deterministicLabel: string;
    modeHint: string;
  };
  chat: {
    welcomeTitle: string;
    welcomeSubtitle: string;
    inputPlaceholder: string;
    sendButton: string;
    sending: string;
    formulasTitle: string;
    followupsTitle: string;
    quickPromptsTitle: string;
    youLabel: string;
    tutorLabel: string;
  };
  auth: {
    loginBannerTitle: string;
    loginBannerMessage: string;
    loginCta: string;
    registerCta: string;
  };
  toasts: {
    conversationCreated: string;
    conversationDeleted: string;
  };
  quickPrompts: Record<TopicModule, string[]>;
}

export const AI_TUTOR_I18N: Record<Language, AiTutorDictionary> = {
  uz: {
    topics: {
      general: {
        label: 'Umumiy energetika',
        shortLabel: 'Umumiy',
        description: 'Issiqlik, quyosh, elektr va energetik audit bo‘yicha kompleks muhandislik masalalari.',
      },
      thermal: {
        label: 'Issiqlik energetikasi',
        shortLabel: 'Issiqlik',
        description: 'Renkin tsikli (IAPWS-95), bug‘ qozonlari FIK, turbinalar va kondensator hisobi.',
      },
      solar: {
        label: 'Quyosh energetikasi',
        shortLabel: 'Quyosh',
        description: 'O‘zbekiston PSH bazasi, PV massiv loyihalash, inverter va CO₂ tejash hisob-kitobi.',
      },
      electrical: {
        label: 'Elektr energetikasi',
        shortLabel: 'Elektr',
        description: '3-fazali P/Q/S, liniya toki, cos φ kompensatsiyasi va 110/10 kV transformatorlar.',
      },
      audit: {
        label: 'Energetik audit',
        shortLabel: 'Audit',
        description: 'ISO 50002 bino issiqlik yo‘qotishlari (Q = U·A·ΔT), SEC va ECM qoplanish tahlili.',
      },
    },
    sidebar: {
      title: 'Suhbatlar tarixi',
      newConversation: 'Yangi suhbat',
      empty: 'Hali saqlangan suhbatlar yo‘q.',
      deleteAriaLabel: 'Suhbatni o‘chirish',
    },
    engine: {
      geminiLabel: 'Gemini AI',
      deterministicLabel: 'Deterministik fizika dvigateli',
      modeHint: 'Avtomatik ikki rejimli hisoblash dvigateli',
    },
    chat: {
      welcomeTitle: 'AI Muhandislik Yordamchisi',
      welcomeSubtitle:
        'Energetika masalalarini SI birliklarida kiriting — formulalar va bosqichma-bosqich yechim oling.',
      inputPlaceholder: 'Muhandislik savolingizni yoki sonli parametrlarni yozing (masalan: P=100 kW, U=0.4 kV, cos=0.85)...',
      sendButton: 'Yuborish',
      sending: 'Hisoblanmoqda...',
      formulasTitle: 'Qo‘llanilgan formulalar',
      followupsTitle: 'Tavsiya etilgan keyingi savollar',
      quickPromptsTitle: 'Tezkor muhandislik misollari',
      youLabel: 'Siz',
      tutorLabel: 'AI Tutor',
    },
    auth: {
      loginBannerTitle: 'Suhbatlarni saqlash uchun tizimga kiring',
      loginBannerMessage:
        'AI Muhandislik Yordamchisi bilan interaktiv hisob-kitoblar va suhbatlar tarixidan foydalanish uchun tizimga kiring.',
      loginCta: 'Kirish',
      registerCta: 'Ro‘yxatdan o‘tish',
    },
    toasts: {
      conversationCreated: 'Yangi suhbat yaratildi.',
      conversationDeleted: 'Suhbat o‘chirildi.',
    },
    quickPrompts: {
      general: [
        'P=13 MPa, T=540 °C, m=120 kg/s uchun Renkin tsikli quvvati va FIKni hisoblang',
        'P=100 kW, U=0.4 kV, cos=0.85 uch fazali yuklama uchun liniya tokini toping',
        'Buxoro uchun kunlik E=60 kWh yuklamaga quyosh FES quvvatini hisoblang',
      ],
      thermal: [
        'P=13 MPa, T=540 °C, m=120 kg/s bug‘ turbinasi quvvati va b_e ni hisoblang',
        'P=18 MPa, T=560 °C, m=150 kg/s, P_cond=6 kPa uchun Renkin tsikli FIK qancha?',
        'Bug‘ qozonining FIK (η_b) ni oshirishning asosiy muhandislik usullari qanday?',
      ],
      solar: [
        'Toshkent (PSH=4.85) uchun kunlik E=50 kWh yuklamaga quyosh FES quvvati va panellar sonini hisoblang',
        'Buxoro uchun E=80 kWh kunlik yuklamaga quyosh FES va yillik CO₂ kamayishini toping',
        'Samarqand uchun E=120 kWh quyosh stansiyasining o‘rnatilgan quvvatini hisoblang',
      ],
      electrical: [
        'P=100 kW, U=0.4 kV, cos=0.85 uch fazali yuklama uchun liniya toki va kondensator batareyasini hisoblang',
        'P=0.25 MW, U=10 kV, cos=0.80 yuklama uchun S, Q va liniya tokini toping',
        '110/10 kV kuch transformatorida P₀ va Pₖ yo‘qotishlari qanday hisoblanadi?',
      ],
      audit: [
        'U=0.8 W/(m²·K), A=400 m², dT=25 K bino issiqlik yo‘qotishini hisoblang',
        'CAPEX=24000, savings=8000 bo‘lgan LED/VFD tadbirining qoplanish muddati va ROI necha?',
        'ISO 50002 bo‘yicha sanoat energetik auditi qanday bosqichlardan iborat?',
      ],
    },
  },
  ru: {
    topics: {
      general: {
        label: 'Общая энергетика',
        shortLabel: 'Общее',
        description: 'Комплексные инженерные задачи по тепло-, электро-, солнечной энергетике и аудиту.',
      },
      thermal: {
        label: 'Теплоэнергетика',
        shortLabel: 'Тепло',
        description: 'Цикл Ренкина (IAPWS-95), КПД котлов, паровые турбины и конденсаторы.',
      },
      solar: {
        label: 'Солнечная энергетика',
        shortLabel: 'Солнце',
        description: 'Региональная база PSH Узбекистана, расчёт ФЭС, инверторов и снижения CO₂.',
      },
      electrical: {
        label: 'Электроэнергетика',
        shortLabel: 'Электро',
        description: 'Трёхфазные сети P/Q/S, линейный ток, компенсация cos φ и трансформаторы 110/10 кВ.',
      },
      audit: {
        label: 'Энергоаудит',
        shortLabel: 'Аудит',
        description: 'Теплопотери зданий по ISO 50002 (Q = U·A·ΔT), SEC и окупаемость ECM.',
      },
    },
    sidebar: {
      title: 'История диалогов',
      newConversation: 'Новый диалог',
      empty: 'Сохранённых диалогов пока нет.',
      deleteAriaLabel: 'Удалить диалог',
    },
    engine: {
      geminiLabel: 'Gemini AI',
      deterministicLabel: 'Детерминированный физ. движок',
      modeHint: 'Двухрежимный инженерный вычислительный движок',
    },
    chat: {
      welcomeTitle: 'AI Инженерный Помощник',
      welcomeSubtitle:
        'Задайте инженерный вопрос в единицах СИ и получите пошаговый расчёт с формулами.',
      inputPlaceholder: 'Введите инженерный вопрос или параметры (напр.: P=100 kW, U=0.4 kV, cos=0.85)...',
      sendButton: 'Отправить',
      sending: 'Расчёт...',
      formulasTitle: 'Использованные формулы',
      followupsTitle: 'Рекомендуемые вопросы',
      quickPromptsTitle: 'Быстрые инженерные расчёты',
      youLabel: 'Вы',
      tutorLabel: 'AI Тьютор',
    },
    auth: {
      loginBannerTitle: 'Войдите для работы с AI-тьютором',
      loginBannerMessage:
        'Для отправки запросов и сохранения истории инженерных диалогов выполните вход в систему.',
      loginCta: 'Войти',
      registerCta: 'Регистрация',
    },
    toasts: {
      conversationCreated: 'Новый диалог создан.',
      conversationDeleted: 'Диалог удалён.',
    },
    quickPrompts: {
      general: [
        'Рассчитайте мощность и КПД цикла Ренкина для P=13 MPa, T=540 °C, m=120 kg/s',
        'Рассчитайте ток линии и компенсацию для P=100 kW, U=0.4 kV, cos=0.85',
        'Спроектируйте солнечную ФЭС в Бухаре для E=60 kWh в сутки',
      ],
      thermal: [
        'Рассчитайте цикл Ренкина и b_e для P=13 MPa, T=540 °C, m=120 kg/s',
        'Определите КПД и мощность ТЭС при P=18 MPa, T=560 °C, m=150 kg/s, P_cond=6 kPa',
        'Какие основные инженерные методы повышают КПД парового котла?',
      ],
      solar: [
        'Рассчитайте ФЭС в Ташкенте (PSH=4.85) для E=50 kWh/сут и число панелей 550 Вт',
        'Определите мощность ФЭС и экономию CO₂ в Бухаре при E=80 kWh/сут',
        'Спроектируйте солнечную станцию в Самарканде на E=120 kWh/сут',
      ],
      electrical: [
        'Рассчитайте трёхфазный ток и конденсаторную батарею для P=100 kW, U=0.4 kV, cos=0.85',
        'Вычислите S, Q и линейный ток для нагрузки P=0.25 MW, U=10 kV, cos=0.80',
        'Как рассчитываются потери холостого хода P₀ и КЗ Pₖ трансформатора 110/10 кВ?',
      ],
      audit: [
        'Рассчитайте теплопотери здания при U=0.8 W/(m²·K), A=400 m², dT=25 K',
        'Оцените срок окупаемости и ROI мероприятия при CAPEX=24000, savings=8000',
        'Из каких этапов состоит промышленный энергоаудит по ISO 50002?',
      ],
    },
  },
  en: {
    topics: {
      general: {
        label: 'General Energy',
        shortLabel: 'General',
        description: 'Cross-disciplinary thermal, solar PV, electrical grid, and energy audit engineering.',
      },
      thermal: {
        label: 'Thermal Power',
        shortLabel: 'Thermal',
        description: '4-state IAPWS-95 Rankine cycle, steam boiler efficiency, turbines, and condensers.',
      },
      solar: {
        label: 'Solar Energy',
        shortLabel: 'Solar',
        description: 'Uzbekistan regional PSH database, PV array sizing, inverter yield, and CO₂ savings.',
      },
      electrical: {
        label: 'Electrical Power',
        shortLabel: 'Electrical',
        description: '3-phase P/Q/S power, line current, cos φ capacitor banks, and 110/10 kV transformers.',
      },
      audit: {
        label: 'Energy Audit',
        shortLabel: 'Audit',
        description: 'ISO 50002 building envelope heat loss (Q = U·A·ΔT), SEC, and ECM payback analysis.',
      },
    },
    sidebar: {
      title: 'Conversations',
      newConversation: 'New Chat',
      empty: 'No saved conversations yet.',
      deleteAriaLabel: 'Delete conversation',
    },
    engine: {
      geminiLabel: 'Gemini AI',
      deterministicLabel: 'Deterministic Physics Engine',
      modeHint: 'Dual-mode engineering solver engine',
    },
    chat: {
      welcomeTitle: 'AI Engineering Tutor',
      welcomeSubtitle:
        'Ask any energy engineering question in SI units for step-by-step formulas and numerical calculations.',
      inputPlaceholder: 'Enter an engineering question or numerical parameters (e.g., P=100 kW, U=0.4 kV, cos=0.85)...',
      sendButton: 'Send',
      sending: 'Solving...',
      formulasTitle: 'Formulas Used',
      followupsTitle: 'Suggested Follow-ups',
      quickPromptsTitle: 'Quick Engineering Prompts',
      youLabel: 'You',
      tutorLabel: 'AI Tutor',
    },
    auth: {
      loginBannerTitle: 'Sign in to use the AI Engineering Tutor',
      loginBannerMessage:
        'Sign in to run interactive step-by-step engineering calculations and save your conversation history.',
      loginCta: 'Sign In',
      registerCta: 'Register',
    },
    toasts: {
      conversationCreated: 'New conversation created.',
      conversationDeleted: 'Conversation deleted.',
    },
    quickPrompts: {
      general: [
        'Calculate 4-state Rankine cycle output and efficiency for P=13 MPa, T=540 °C, m=120 kg/s',
        'Calculate 3-phase line current and capacitor bank for P=100 kW, U=0.4 kV, cos=0.85',
        'Size a solar PV plant in Bukhara for E=60 kWh daily load',
      ],
      thermal: [
        'Compute Rankine cycle output, η_th, and b_e for P=13 MPa, T=540 °C, m=120 kg/s',
        'Evaluate steam power plant at P=18 MPa, T=560 °C, m=150 kg/s, P_cond=6 kPa',
        'What are the primary engineering methods to improve steam boiler efficiency?',
      ],
      solar: [
        'Size a solar PV plant in Tashkent (PSH=4.85) for E=50 kWh/day with 550 Wp panels',
        'Calculate PV capacity and CO₂ savings in Bukhara for E=80 kWh/day',
        'Design a solar PV system in Samarkand for E=120 kWh/day',
      ],
      electrical: [
        'Calculate 3-phase line current and power factor correction for P=100 kW, U=0.4 kV, cos=0.85',
        'Compute S, Q, and line current for P=0.25 MW, U=10 kV, cos=0.80',
        'How are no-load (P₀) and copper load (Pₖ) losses calculated for a 110/10 kV transformer?',
      ],
      audit: [
        'Calculate building envelope heat loss for U=0.8 W/(m²·K), A=400 m², dT=25 K',
        'Evaluate ECM payback period and ROI for CAPEX=24000, savings=8000',
        'What are the core phases of an ISO 50002 industrial energy audit?',
      ],
    },
  },
};
