import type { CopyrightMode, ResearchCategory } from '../../api/research';
import type { Language } from '../../i18n/types';

export const RESEARCH_CATEGORIES: readonly ResearchCategory[] = [
  'thermal_power',
  'thermodynamics',
  'boilers_turbines',
  'solar_pv',
  'bess',
  'electrical_power',
  'energy_auditing',
  'energy_efficiency',
  'heat_transfer',
  'industrial_energy',
] as const;

export const HERO_DEFAULT_QUERY =
  "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari";

export const SAMPLE_RU_ENGINEERING_TEXT =
  'Термический КПД паросилового цикла Ренкина определяется формулой η = 1 - T_2/T_1. ' +
  'При давлении пара 13 МПа и температуре перегрева 540 °C тепловая нагрузка котла рассчитывается как Q = m * c * ΔT, ' +
  'а электрическая мощность турбоагрегата достигает 300 кВт при удельном расходе тепла 8250 кДж/кг.';

export interface ResearchCenterCopy {
  pageTitle: string;
  pageSubtitle: string;
  guestBannerTitle: string;
  guestBannerMessage: string;
  signInCta: string;
  allCategories: string;
  categories: Record<ResearchCategory, string>;
  copyrightModes: Record<CopyrightMode, string>;
  tabs: {
    search: string;
    translate: string;
    books: string;
    papers: string;
    tutor: string;
    history: string;
    kb: string;
    monitor: string;
  };
  hero: {
    badge: string;
    heading: string;
    description: string;
    placeholder: string;
    askButton: string;
    askingButton: string;
    runJobButton: string;
    startingJobButton: string;
    answerLangLabel: string;
    categoryLabel: string;
    presetsLabel: string;
    presets: string[];
    pipelineStepsLabel: string;
    indexedDocsLabel: string;
    autoDiscoveredLabel: string;
    engineLabel: string;
    citationsHeading: string;
    inspectDocument: string;
    openSource: string;
    jobTrackerTitle: string;
    jobStepLabel: string;
    jobLogsTitle: string;
    authRequiredToast: string;
  };
  searchTab: {
    title: string;
    subtitle: string;
    queryPlaceholder: string;
    languagesLabel: string;
    limitLabel: string;
    searchButton: string;
    searchingButton: string;
    ruQueryLabel: string;
    enQueryLabel: string;
    duplicatesRemovedLabel: string;
    totalFoundLabel: string;
    providerStatusTitle: string;
    translateExcerptBtn: string;
    runPipelineBtn: string;
    openPdfBtn: string;
    openDoiBtn: string;
    citationsCountLabel: string;
    openAccessBadge: string;
    emptyState: string;
  };
  translateTab: {
    title: string;
    subtitle: string;
    sourceLabel: string;
    sourcePlaceholder: string;
    loadSampleBtn: string;
    licenseLabel: string;
    licensePlaceholder: string;
    copyrightModeLabel: string;
    copyrightModeAuto: string;
    isCopyrightedBookLabel: string;
    includeBilingualLabel: string;
    translateBtn: string;
    translatingBtn: string;
    sourceHeading: string;
    translatedHeading: string;
    copyrightWarningTitle: string;
    preservedFormulasTitle: string;
    preservedSiTitle: string;
    terminologyTableTitle: string;
    termRuCol: string;
    termUzCol: string;
    validationTitle: string;
    noFormulas: string;
    noSiUnits: string;
  };
  libraryTab: {
    booksTitle: string;
    booksSubtitle: string;
    papersTitle: string;
    papersSubtitle: string;
    searchPlaceholder: string;
    allLanguages: string;
    allVerification: string;
    allCopyright: string;
    refreshBtn: string;
    viewDetailsBtn: string;
    openSourceBtn: string;
    indexedBadge: string;
    prevPage: string;
    nextPage: string;
    showingLabel: string;
    emptyBooks: string;
    emptyPapers: string;
  };
  tutorTab: {
    title: string;
    subtitle: string;
    queryPlaceholder: string;
    topKLabel: string;
    autoDiscoverLabel: string;
    askBtn: string;
    askingBtn: string;
    clearBtn: string;
    chunksUsedLabel: string;
    citationsTitle: string;
    emptyState: string;
  };
  historyTab: {
    title: string;
    subtitle: string;
    allUsersLabel: string;
    refreshBtn: string;
    expandBtn: string;
    collapseBtn: string;
    sourceTextLabel: string;
    translatedTextLabel: string;
    emptyState: string;
  };
  kbTab: {
    title: string;
    subtitle: string;
    queryPlaceholder: string;
    verifiedOnlyLabel: string;
    searchBtn: string;
    searchingBtn: string;
    rrfScoreLabel: string;
    vectorDistanceLabel: string;
    ftsRankLabel: string;
    openDocumentBtn: string;
    verifiedDocsHeading: string;
    emptyHits: string;
    emptyVerifiedDocs: string;
  };
  monitorTab: {
    title: string;
    subtitle: string;
    refreshBtn: string;
    autoRefreshLabel: string;
    kpiTotalLogs: string;
    kpiActiveJobs: string;
    kpiPendingApprovals: string;
    kpiProviders: string;
    activeJobsTitle: string;
    noActiveJobs: string;
    rateLimitsTitle: string;
    noRateLimits: string;
    logsTitle: string;
    agentFilterPlaceholder: string;
    allStatuses: string;
    noLogs: string;
    approvalsTitle: string;
    adminOnlyBadge: string;
    approveBtn: string;
    rejectBtn: string;
    notesPlaceholder: string;
    noApprovals: string;
    decisionSuccess: string;
  };
  modal: {
    title: string;
    loading: string;
    close: string;
    metadataSection: string;
    originalTitle: string;
    uzbekTitle: string;
    authors: string;
    publicationYear: string;
    publisher: string;
    language: string;
    doiOrUrl: string;
    licenseInfo: string;
    translationStatus: string;
    verificationStatus: string;
    chapterPageRefs: string;
    copyrightMode: string;
    scores: string;
    abstractOriginal: string;
    summaryUzbek: string;
    chunksSection: string;
    noChunks: string;
    formulasLabel: string;
    tablesLabel: string;
    notAvailable: string;
  };
  common: {
    loading: string;
    errorFallback: string;
    openExternal: string;
    pageLabel: string;
  };
}

export const RESEARCH_CENTER_I18N: Record<Language, ResearchCenterCopy> = {
  uz: {
    pageTitle: 'AI Tadqiqot Markazi',
    pageSubtitle:
      '7 ta avtonom AI agent, real ilmiy bazalar (OpenAlex, Crossref, arXiv, Semantic Scholar, CORE), RU→UZ muhandislik tarjimasi va pgvector RAG bilimlar bazasi.',
    guestBannerTitle: 'Tadqiqot vositalaridan foydalanish uchun tizimga kiring',
    guestBannerMessage:
      'Avtonom qidiruv, RU→UZ tarjima, pgvector bilimlar bazasi va agent monitoringi tizimga kirgan foydalanuvchilar uchun ochiq.',
    signInCta: 'Tizimga kirish',
    allCategories: 'Barcha kategoriyalar',
    categories: {
      thermal_power: 'Issiqlik energetikasi',
      thermodynamics: 'Termodinamika',
      boilers_turbines: "Bug' qozonlari va turbinalar",
      solar_pv: 'Quyosh fotoelektr energetikasi',
      bess: 'Akkumulyator saqlash tizimlari (BESS)',
      electrical_power: 'Elektr energetikasi',
      energy_auditing: 'Energiya auditi',
      energy_efficiency: 'Energiya samaradorligi',
      heat_transfer: 'Issiqlik almashinuvi',
      industrial_energy: 'Sanoat energiya tizimlari',
    },
    copyrightModes: {
      full_translation_permitted: "To'liq tarjima ruxsat etilgan",
      needs_human_review: 'Inson tasdig‘i talab etiladi',
      excerpt_only: 'Faqat parcha (mualliflik huquqi)',
    },
    tabs: {
      search: 'Adabiyot qidiruvi',
      translate: 'RU→UZ tarjima',
      books: 'Ilmiy kitoblar',
      papers: 'Ilmiy maqolalar',
      tutor: 'AI Tutor (RAG)',
      history: 'Tarjima tarixi',
      kb: 'Tasdiqlangan KB',
      monitor: 'Agent monitori',
    },
    hero: {
      badge: '12-bosqichli Avtonom Ilmiy Konveyer',
      heading: 'Ilmiy muhandislik savolingizni bering',
      description:
        "Tizim rus va ingliz tilidagi ilmiy adabiyotlarni avtomatik qidiradi, manbalarni tekshiradi, ruxsat etilgan qismlarni o'zbek tiliga tarjima qiladi va manbali javob yaratadi.",
      placeholder: HERO_DEFAULT_QUERY,
      askButton: 'Avtonom tadqiqot',
      askingButton: 'Tadqiqot bajarilmoqda...',
      runJobButton: '12-bosqichli fon vazifasi',
      startingJobButton: 'Vazifa ishga tushmoqda...',
      answerLangLabel: 'Javob tili',
      categoryLabel: 'Kategoriya',
      presetsLabel: 'Tezkor so‘rovlar:',
      presets: [
        HERO_DEFAULT_QUERY,
        'Renkin sikli termodinamik samaradorligini oshirish va bug‘ni oraliq qizdirish',
        'Quyosh fotoelektr stansiyalarida MPPT va BESS integratsiyasi',
        'Sanoat korxonalarida ISO 50002 energiya auditi va chiqindi issiqlikni rekuperatsiya qilish',
      ],
      pipelineStepsLabel: 'Konveyer bosqichlari',
      indexedDocsLabel: 'Indekslangan hujjatlar',
      autoDiscoveredLabel: 'Avto-topilgan',
      engineLabel: 'Dvigatel',
      citationsHeading: 'Ilmiy manbalar va iqtiboslar',
      inspectDocument: 'Hujjat tafsilotlari',
      openSource: 'Manbani ochish',
      jobTrackerTitle: '12-bosqichli fon tadqiqot vazifasi',
      jobStepLabel: 'Bosqich',
      jobLogsTitle: 'Agent faoliyati jurnali',
      authRequiredToast: 'Avtonom tadqiqotni ishga tushirish uchun tizimga kiring.',
    },
    searchTab: {
      title: 'Muhandislik adabiyotlarini qidirish',
      subtitle: 'OpenAlex, Crossref, Semantic Scholar, CORE, arXiv, DOAJ va ochiq repozitoriylardan real qidiruv.',
      queryPlaceholder: "Masalan: bug' qozonlari FIK yoki steam boiler efficiency",
      languagesLabel: 'Tillar',
      limitLabel: 'Natijalar limiti',
      searchButton: 'Qidirish',
      searchingButton: 'Qidirilmoqda...',
      ruQueryLabel: 'RU so‘rov',
      enQueryLabel: 'EN so‘rov',
      duplicatesRemovedLabel: 'Dublikatlar o‘chirildi',
      totalFoundLabel: 'Topildi',
      providerStatusTitle: 'Ilmiy provayderlar holati',
      translateExcerptBtn: 'Parchani tarjima qilish',
      runPipelineBtn: 'Konveyerni ishga tushirish',
      openPdfBtn: 'PDF',
      openDoiBtn: 'DOI / URL',
      citationsCountLabel: 'Iqtiboslar',
      openAccessBadge: 'Ochiq kirish (OA)',
      emptyState: 'Ilmiy adabiyotlarni topish uchun yuqorida so‘rov kiriting.',
    },
    translateTab: {
      title: 'Ruscha → O‘zbekcha muhandislik tarjimasi',
      subtitle: 'Formulalar, SI birliklari, jadvallar va ikki tilli muhandislik atamalarini saqlagan holda tarjima.',
      sourceLabel: 'Rus tilidagi muhandislik matni',
      sourcePlaceholder: 'Rus tilidagi ilmiy-texnik matnni bu yerga kiriting...',
      loadSampleBtn: 'Namuna matnni yuklash',
      licenseLabel: 'Litsenziya (ixtiyoriy)',
      licensePlaceholder: 'Masalan: CC-BY-4.0 yoki All Rights Reserved',
      copyrightModeLabel: 'Mualliflik huquqi rejimi',
      copyrightModeAuto: 'Avtomatik aniqlash',
      isCopyrightedBookLabel: 'Mualliflik huquqi bilan himoyalangan kitob',
      includeBilingualLabel: 'Ikki tilli atamalar juftligini qo‘shish',
      translateBtn: 'Tarjima qilish',
      translatingBtn: 'Tarjima qilinmoqda...',
      sourceHeading: 'Asl matn (RU)',
      translatedHeading: 'Tarjima (UZ)',
      copyrightWarningTitle: 'Mualliflik huquqi cheklovi',
      preservedFormulasTitle: 'Saqlangan matematik formulalar',
      preservedSiTitle: 'Saqlangan SI birliklari',
      terminologyTableTitle: 'Ikki tilli muhandislik atamalari',
      termRuCol: 'Ruscha atama',
      termUzCol: 'O‘zbekcha atama',
      validationTitle: 'Muhandislik validatsiya hisoboti',
      noFormulas: 'Formulalar aniqlanmadi',
      noSiUnits: 'SI birliklari aniqlanmadi',
    },
    libraryTab: {
      booksTitle: 'Ilmiy kitoblar kutubxonasi',
      booksSubtitle: 'Tasdiqlangan va indekslangan muhandislik darsliklari hamda monografiyalar.',
      papersTitle: 'Ilmiy maqolalar',
      papersSubtitle: 'Avtonom tarzda topilgan, tekshirilgan va tarjima qilingan ilmiy maqolalar.',
      searchPlaceholder: 'Sarlavha, muallif yoki kalit so‘z bo‘yicha qidirish...',
      allLanguages: 'Barcha tillar',
      allVerification: 'Barcha tasdiq holatlari',
      allCopyright: 'Barcha huquq rejimlari',
      refreshBtn: 'Yangilash',
      viewDetailsBtn: 'Tafsilotlar va qismlar',
      openSourceBtn: 'Manba',
      indexedBadge: 'Indekslangan',
      prevPage: 'Oldingi',
      nextPage: 'Keyingi',
      showingLabel: 'Ko‘rsatilmoqda',
      emptyBooks: 'Hozircha ilmiy kitoblar topilmadi. Yuqoridagi qidiruv orqali yangi adabiyotlar qo‘shing.',
      emptyPapers: 'Hozircha ilmiy maqolalar topilmadi. Yuqoridagi qidiruv orqali yangi maqolalar qo‘shing.',
    },
    tutorTab: {
      title: 'AI Muhandislik Tutori (RAG)',
      subtitle: 'Tasdiqlangan pgvector bilimlar bazasiga tayangan holda aniq iqtibosli javoblar.',
      queryPlaceholder: 'Muhandislik savolingizni kiriting...',
      topKLabel: 'Top-K qismlar',
      autoDiscoverLabel: 'Manba kam bo‘lsa avtomatik qidirish',
      askBtn: 'Savol berish',
      askingBtn: 'Javob tayyorlanmoqda...',
      clearBtn: 'Suhbatni tozalash',
      chunksUsedLabel: 'Ishlatilgan qismlar',
      citationsTitle: 'Foydalanilgan manbalar',
      emptyState: 'Bilimlar bazasidan manbali javob olish uchun savol bering.',
    },
    historyTab: {
      title: 'Tarjima tarixi',
      subtitle: 'Saqlangan barcha RU→UZ muhandislik tarjimalari, formulalar va validatsiya natijalari.',
      allUsersLabel: 'Barcha foydalanuvchilar (Admin)',
      refreshBtn: 'Yangilash',
      expandBtn: 'Batafsil',
      collapseBtn: 'Yopish',
      sourceTextLabel: 'Asl matn',
      translatedTextLabel: 'Tarjima matni',
      emptyState: 'Hozircha saqlangan tarjimalar mavjud emas.',
    },
    kbTab: {
      title: 'Tasdiqlangan bilimlar bazasi (pgvector + FTS)',
      subtitle: 'Vektorli semantik qidiruv va to‘liq matnli qidiruvning gibrid RRF natijalari.',
      queryPlaceholder: 'Bilimlar bazasidan semantik qidirish...',
      verifiedOnlyLabel: 'Faqat tasdiqlangan hujjatlar',
      searchBtn: 'Gibrid qidiruv',
      searchingBtn: 'Qidirilmoqda...',
      rrfScoreLabel: 'RRF ball',
      vectorDistanceLabel: 'Vektor masofasi',
      ftsRankLabel: 'FTS reytingi',
      openDocumentBtn: 'Hujjatni ochish',
      verifiedDocsHeading: 'Tasdiqlangan hujjatlar ro‘yxati',
      emptyHits: 'Gibrid qidiruv natijalari shu yerda ko‘rsatiladi.',
      emptyVerifiedDocs: 'Hozircha tasdiqlangan hujjatlar mavjud emas.',
    },
    monitorTab: {
      title: 'Agent faoliyati monitori va HITL tasdiqlash navbati',
      subtitle: '7 ta AI agent jurnali, API limitlari, faol vazifalar va inson tasdig‘i (HITL) boshqaruvi.',
      refreshBtn: 'Yangilash',
      autoRefreshLabel: 'Avto-yangilash (10s)',
      kpiTotalLogs: 'Jami agent yozuvlari',
      kpiActiveJobs: 'Faol vazifalar',
      kpiPendingApprovals: 'Kutilayotgan tasdiqlar',
      kpiProviders: 'Kuzatilayotgan provayderlar',
      activeJobsTitle: 'Faol 12-bosqichli vazifalar',
      noActiveJobs: 'Hozircha faol vazifalar yo‘q.',
      rateLimitsTitle: 'Ilmiy API limitlari va kechikishlar',
      noRateLimits: 'Provayder statistikasi hali yig‘ilmagan.',
      logsTitle: 'Agent faoliyati jurnali',
      agentFilterPlaceholder: 'Agent nomi bo‘yicha filtr...',
      allStatuses: 'Barcha holatlar',
      noLogs: 'Agent faoliyati yozuvlari topilmadi.',
      approvalsTitle: 'HITL tasdiqlash navbati',
      adminOnlyBadge: 'Faqat o‘qish (Admin tasdig‘i talab etiladi)',
      approveBtn: 'Tasdiqlash',
      rejectBtn: 'Rad etish',
      notesPlaceholder: 'Ko‘rib chiqish izohi (ixtiyoriy)...',
      noApprovals: 'Tasdiqlash navbatida so‘rovlar mavjud emas.',
      decisionSuccess: 'HITL qarori muvaffaqiyatli saqlandi.',
    },
    modal: {
      title: 'Ilmiy hujjat tafsilotlari',
      loading: 'Hujjat ma’lumotlari yuklanmoqda...',
      close: 'Yopish',
      metadataSection: '11 ta majburiy bibliografik va huquqiy maydon',
      originalTitle: 'Asl sarlavha',
      uzbekTitle: 'O‘zbekcha sarlavha',
      authors: 'Mualliflar',
      publicationYear: 'Nashr yili',
      publisher: 'Nashriyot',
      language: 'Til',
      doiOrUrl: 'DOI / Manba URL',
      licenseInfo: 'Litsenziya ma’lumoti',
      translationStatus: 'Tarjima holati',
      verificationStatus: 'Tasdiqlash holati',
      chapterPageRefs: 'Bob va sahifa havolalari',
      copyrightMode: 'Mualliflik huquqi rejimi',
      scores: 'Ishonchlilik / Validatsiya ballari',
      abstractOriginal: 'Asl annotatsiya',
      summaryUzbek: 'O‘zbekcha qisqacha mazmun',
      chunksSection: 'Indekslangan qismlar (Chunks), formulalar va jadvallar',
      noChunks: 'Ushbu hujjat uchun indekslangan qismlar mavjud emas.',
      formulasLabel: 'Formulalar',
      tablesLabel: 'Jadvallar',
      notAvailable: 'Ko‘rsatilmagan',
    },
    common: {
      loading: 'Yuklanmoqda...',
      errorFallback: 'So‘rovni bajarishda xatolik yuz berdi.',
      openExternal: 'Havolani ochish',
      pageLabel: 'Sahifa',
    },
  },
  ru: {
    pageTitle: 'ИИ Исследовательский Центр',
    pageSubtitle:
      '7 автономных ИИ-агентов, реальные научные базы (OpenAlex, Crossref, arXiv, Semantic Scholar, CORE), инженерный перевод RU→UZ и база знаний pgvector RAG.',
    guestBannerTitle: 'Войдите для запуска исследовательских инструментов',
    guestBannerMessage:
      'Автономный поиск, перевод RU→UZ, база знаний pgvector и мониторинг агентов доступны авторизованным пользователям.',
    signInCta: 'Войти в систему',
    allCategories: 'Все категории',
    categories: {
      thermal_power: 'Теплоэнергетика',
      thermodynamics: 'Термодинамика',
      boilers_turbines: 'Паровые котлы и турбины',
      solar_pv: 'Солнечная фотовольтаика',
      bess: 'Системы накопления энергии (BESS)',
      electrical_power: 'Электроэнергетика',
      energy_auditing: 'Энергоаудит',
      energy_efficiency: 'Энергоэффективность',
      heat_transfer: 'Теплообмен',
      industrial_energy: 'Промышленная энергетика',
    },
    copyrightModes: {
      full_translation_permitted: 'Полный перевод разрешён',
      needs_human_review: 'Требуется проверка экспертом',
      excerpt_only: 'Только фрагмент (копирайт)',
    },
    tabs: {
      search: 'Поиск литературы',
      translate: 'Перевод RU→UZ',
      books: 'Научные книги',
      papers: 'Научные статьи',
      tutor: 'ИИ Тьютор (RAG)',
      history: 'История переводов',
      kb: 'База знаний',
      monitor: 'Монитор агентов',
    },
    hero: {
      badge: '12-этапный автономный научный конвейер',
      heading: 'Задайте инженерный исследовательский вопрос',
      description:
        'Система автоматически ищет русскоязычную и англоязычную научную литературу, проверяет источники, переводит допустимые материалы на узбекский и формирует ответ с цитированием.',
      placeholder: 'Методы повышения КПД парового котла и утилизация тепла дымовых газов',
      askButton: 'Запустить исследование',
      askingButton: 'Выполняется исследование...',
      runJobButton: 'Фоновая задача (12 шагов)',
      startingJobButton: 'Запуск задачи...',
      answerLangLabel: 'Язык ответа',
      categoryLabel: 'Категория',
      presetsLabel: 'Быстрые запросы:',
      presets: [
        'Методы повышения КПД парового котла и утилизация тепла дымовых газов',
        'Повышение КПД паровых котлов и промежуточный перегрев в цикле Ренкина',
        'Интеграция MPPT и накопителей BESS на солнечных фотоэлектрических станциях',
        'Промышленный энергоаудит ISO 50002 и рекуперация сбросного тепла',
      ],
      pipelineStepsLabel: 'Шаги конвейера',
      indexedDocsLabel: 'Проиндексировано',
      autoDiscoveredLabel: 'Авто-поиск',
      engineLabel: 'Движок',
      citationsHeading: 'Научные источники и цитаты',
      inspectDocument: 'Детали документа',
      openSource: 'Открыть источник',
      jobTrackerTitle: '12-этапная фоновая исследовательская задача',
      jobStepLabel: 'Шаг',
      jobLogsTitle: 'Журнал активности агентов',
      authRequiredToast: 'Войдите в аккаунт для запуска автономного исследования.',
    },
    searchTab: {
      title: 'Поиск инженерной литературы',
      subtitle: 'Реальный поиск по OpenAlex, Crossref, Semantic Scholar, CORE, arXiv, DOAJ и открытым репозиториям.',
      queryPlaceholder: 'Например: повышение КПД паровых котлов или steam boiler efficiency',
      languagesLabel: 'Языки',
      limitLabel: 'Лимит результатов',
      searchButton: 'Искать',
      searchingButton: 'Поиск...',
      ruQueryLabel: 'RU запрос',
      enQueryLabel: 'EN запрос',
      duplicatesRemovedLabel: 'Удалено дубликатов',
      totalFoundLabel: 'Найдено',
      providerStatusTitle: 'Статус научных провайдеров',
      translateExcerptBtn: 'Перевести фрагмент',
      runPipelineBtn: 'Запустить конвейер',
      openPdfBtn: 'PDF',
      openDoiBtn: 'DOI / URL',
      citationsCountLabel: 'Цитаты',
      openAccessBadge: 'Открытый доступ (OA)',
      emptyState: 'Введите запрос выше для поиска научной литературы.',
    },
    translateTab: {
      title: 'Инженерный перевод Русский → Узбекский',
      subtitle: 'Сохранение формул, единиц СИ, таблиц и двуязычной инженерной терминологии.',
      sourceLabel: 'Инженерный текст на русском языке',
      sourcePlaceholder: 'Введите научно-технический текст на русском...',
      loadSampleBtn: 'Загрузить пример',
      licenseLabel: 'Лицензия (необязательно)',
      licensePlaceholder: 'Например: CC-BY-4.0 или All Rights Reserved',
      copyrightModeLabel: 'Режим авторских прав',
      copyrightModeAuto: 'Определить автоматически',
      isCopyrightedBookLabel: 'Книга, защищённая авторским правом',
      includeBilingualLabel: 'Включить пары двуязычных терминов',
      translateBtn: 'Перевести',
      translatingBtn: 'Перевод...',
      sourceHeading: 'Исходный текст (RU)',
      translatedHeading: 'Перевод (UZ)',
      copyrightWarningTitle: 'Ограничение авторских прав',
      preservedFormulasTitle: 'Сохранённые математические формулы',
      preservedSiTitle: 'Сохранённые единицы СИ',
      terminologyTableTitle: 'Двуязычная инженерная терминология',
      termRuCol: 'Русский термин',
      termUzCol: 'Узбекский термин',
      validationTitle: 'Отчёт инженерной валидации',
      noFormulas: 'Формулы не обнаружены',
      noSiUnits: 'Единицы СИ не обнаружены',
    },
    libraryTab: {
      booksTitle: 'Библиотека научных книг',
      booksSubtitle: 'Проверенные и проиндексированные инженерные учебники и монографии.',
      papersTitle: 'Научные статьи',
      papersSubtitle: 'Автономно найденные, проверенные и переведённые научные публикации.',
      searchPlaceholder: 'Поиск по названию, автору или ключевым словам...',
      allLanguages: 'Все языки',
      allVerification: 'Все статусы проверки',
      allCopyright: 'Все режимы прав',
      refreshBtn: 'Обновить',
      viewDetailsBtn: 'Детали и фрагменты',
      openSourceBtn: 'Источник',
      indexedBadge: 'В индексе',
      prevPage: 'Назад',
      nextPage: 'Далее',
      showingLabel: 'Показано',
      emptyBooks: 'Научные книги пока не найдены. Выполните поиск выше для пополнения базы.',
      emptyPapers: 'Научные статьи пока не найдены. Выполните поиск выше для пополнения базы.',
    },
    tutorTab: {
      title: 'ИИ Инженерный Тьютор (RAG)',
      subtitle: 'Ответы с точными ссылками на основе проверенной базы знаний pgvector.',
      queryPlaceholder: 'Введите ваш инженерный вопрос...',
      topKLabel: 'Top-K фрагментов',
      autoDiscoverLabel: 'Авто-поиск при нехватке источников',
      askBtn: 'Спросить',
      askingBtn: 'Формируется ответ...',
      clearBtn: 'Очистить чат',
      chunksUsedLabel: 'Использовано фрагментов',
      citationsTitle: 'Цитируемые источники',
      emptyState: 'Задайте вопрос, чтобы получить ответ со ссылками из базы знаний.',
    },
    historyTab: {
      title: 'История переводов',
      subtitle: 'Все сохранённые инженерные переводы RU→UZ, формулы и результаты валидации.',
      allUsersLabel: 'Все пользователи (Admin)',
      refreshBtn: 'Обновить',
      expandBtn: 'Подробнее',
      collapseBtn: 'Свернуть',
      sourceTextLabel: 'Исходный текст',
      translatedTextLabel: 'Перевод',
      emptyState: 'Сохранённых переводов пока нет.',
    },
    kbTab: {
      title: 'Проверенная база знаний (pgvector + FTS)',
      subtitle: 'Гибридный RRF-поиск, объединяющий векторную семантику и полнотекстовый поиск.',
      queryPlaceholder: 'Семантический поиск по базе знаний...',
      verifiedOnlyLabel: 'Только проверенные документы',
      searchBtn: 'Гибридный поиск',
      searchingBtn: 'Поиск...',
      rrfScoreLabel: 'RRF балл',
      vectorDistanceLabel: 'Вектор. дистанция',
      ftsRankLabel: 'FTS ранг',
      openDocumentBtn: 'Открыть документ',
      verifiedDocsHeading: 'Список проверенных документов',
      emptyHits: 'Результаты гибридного поиска появятся здесь.',
      emptyVerifiedDocs: 'Проверенных документов пока нет.',
    },
    monitorTab: {
      title: 'Монитор активности агентов и очередь HITL',
      subtitle: 'Журнал 7 ИИ-агентов, лимиты API, активные задачи и утверждения человеком (HITL).',
      refreshBtn: 'Обновить',
      autoRefreshLabel: 'Авто-обновление (10с)',
      kpiTotalLogs: 'Всего записей агентов',
      kpiActiveJobs: 'Активные задачи',
      kpiPendingApprovals: 'Ожидают проверки',
      kpiProviders: 'Провайдеры API',
      activeJobsTitle: 'Активные 12-шаговые задачи',
      noActiveJobs: 'Активных задач сейчас нет.',
      rateLimitsTitle: 'Лимиты и задержки научных API',
      noRateLimits: 'Статистика провайдеров ещё не собрана.',
      logsTitle: 'Журнал активности агентов',
      agentFilterPlaceholder: 'Фильтр по имени агента...',
      allStatuses: 'Все статусы',
      noLogs: 'Записи активности агентов не найдены.',
      approvalsTitle: 'Очередь утверждения HITL',
      adminOnlyBadge: 'Только чтение (требуется роль Admin)',
      approveBtn: 'Одобрить',
      rejectBtn: 'Отклонить',
      notesPlaceholder: 'Комментарий к решению (необязательно)...',
      noApprovals: 'Очередь утверждения пуста.',
      decisionSuccess: 'Решение HITL успешно сохранено.',
    },
    modal: {
      title: 'Детали научного документа',
      loading: 'Загрузка метаданных документа...',
      close: 'Закрыть',
      metadataSection: '11 обязательных библиографических и правовых полей',
      originalTitle: 'Оригинальное название',
      uzbekTitle: 'Название на узбекском',
      authors: 'Авторы',
      publicationYear: 'Год публикации',
      publisher: 'Издатель',
      language: 'Язык',
      doiOrUrl: 'DOI / URL источника',
      licenseInfo: 'Лицензия',
      translationStatus: 'Статус перевода',
      verificationStatus: 'Статус верификации',
      chapterPageRefs: 'Ссылки на главы и страницы',
      copyrightMode: 'Режим авторских прав',
      scores: 'Оценки достоверности / валидации',
      abstractOriginal: 'Оригинальная аннотация',
      summaryUzbek: 'Краткое резюме на узбекском',
      chunksSection: 'Проиндексированные фрагменты (Chunks), формулы и таблицы',
      noChunks: 'Для этого документа нет проиндексированных фрагментов.',
      formulasLabel: 'Формулы',
      tablesLabel: 'Таблицы',
      notAvailable: 'Не указано',
    },
    common: {
      loading: 'Загрузка...',
      errorFallback: 'Произошла ошибка при выполнении запроса.',
      openExternal: 'Открыть ссылку',
      pageLabel: 'Страница',
    },
  },
  en: {
    pageTitle: 'AI Research Center',
    pageSubtitle:
      '7 autonomous AI agents, live scientific APIs (OpenAlex, Crossref, arXiv, Semantic Scholar, CORE), RU→UZ engineering translation, and pgvector RAG knowledge base.',
    guestBannerTitle: 'Sign in to run autonomous research workflows',
    guestBannerMessage:
      'Autonomous literature discovery, RU→UZ engineering translation, pgvector Knowledge Base, and Agent Activity Monitor require an authenticated account.',
    signInCta: 'Sign in',
    allCategories: 'All categories',
    categories: {
      thermal_power: 'Thermal Power Engineering',
      thermodynamics: 'Thermodynamics',
      boilers_turbines: 'Steam Boilers & Turbines',
      solar_pv: 'Solar Photovoltaic Engineering',
      bess: 'Battery Energy Storage Systems (BESS)',
      electrical_power: 'Electrical Power Engineering',
      energy_auditing: 'Energy Auditing',
      energy_efficiency: 'Energy Efficiency',
      heat_transfer: 'Heat Transfer',
      industrial_energy: 'Industrial Energy Systems',
    },
    copyrightModes: {
      full_translation_permitted: 'Full translation permitted',
      needs_human_review: 'Needs human review',
      excerpt_only: 'Excerpt only (copyrighted)',
    },
    tabs: {
      search: 'Search Literature',
      translate: 'RU→UZ Translation',
      books: 'Scientific Books',
      papers: 'Research Papers',
      tutor: 'AI Tutor (RAG)',
      history: 'Translation History',
      kb: 'Verified KB',
      monitor: 'Agent Monitor',
    },
    hero: {
      badge: '12-Step Autonomous Research Pipeline',
      heading: 'Ask an Engineering Research Question',
      description:
        'Automatically discovers Russian and English scientific literature, verifies sources & licenses, translates eligible material into Uzbek, and produces a cited answer.',
      placeholder: 'Steam boiler efficiency improvement and flue gas waste heat recovery methods',
      askButton: 'Run Autonomous Research',
      askingButton: 'Researching...',
      runJobButton: 'Run 12-Step Pipeline Job',
      startingJobButton: 'Starting Job...',
      answerLangLabel: 'Answer Language',
      categoryLabel: 'Category',
      presetsLabel: 'Quick presets:',
      presets: [
        'Steam boiler efficiency improvement and flue gas waste heat recovery methods',
        'Rankine cycle thermodynamic efficiency optimization and steam reheating',
        'Solar PV MPPT control and BESS grid integration in Uzbekistan',
        'Industrial ISO 50002 energy auditing and waste heat recovery',
      ],
      pipelineStepsLabel: 'Pipeline Steps',
      indexedDocsLabel: 'Indexed Docs',
      autoDiscoveredLabel: 'Auto-discovered',
      engineLabel: 'Engine',
      citationsHeading: 'Scientific Sources & Citations',
      inspectDocument: 'Inspect Document',
      openSource: 'Open Source',
      jobTrackerTitle: '12-Step Background Research Job',
      jobStepLabel: 'Step',
      jobLogsTitle: 'Agent Activity Logs',
      authRequiredToast: 'Please sign in to launch autonomous research.',
    },
    searchTab: {
      title: 'Search Engineering Literature',
      subtitle: 'Live discovery across OpenAlex, Crossref, Semantic Scholar, CORE, arXiv, DOAJ, and open repositories.',
      queryPlaceholder: 'e.g. steam boiler thermal efficiency or КПД парового котла',
      languagesLabel: 'Languages',
      limitLabel: 'Result limit',
      searchButton: 'Search Literature',
      searchingButton: 'Searching...',
      ruQueryLabel: 'RU Query',
      enQueryLabel: 'EN Query',
      duplicatesRemovedLabel: 'Duplicates removed',
      totalFoundLabel: 'Found',
      providerStatusTitle: 'Scientific Provider Status',
      translateExcerptBtn: 'Translate Excerpt',
      runPipelineBtn: 'Run Pipeline Job',
      openPdfBtn: 'PDF',
      openDoiBtn: 'DOI / URL',
      citationsCountLabel: 'Citations',
      openAccessBadge: 'Open Access',
      emptyState: 'Enter a query above to search real scientific databases.',
    },
    translateTab: {
      title: 'Russian → Uzbek Engineering Translation',
      subtitle: 'Preserves mathematical formulas, SI units, tables, and bilingual technical terminology.',
      sourceLabel: 'Russian engineering text',
      sourcePlaceholder: 'Paste Russian scientific or engineering text here...',
      loadSampleBtn: 'Load Formula & SI Sample',
      licenseLabel: 'License (optional)',
      licensePlaceholder: 'e.g. CC-BY-4.0 or All Rights Reserved',
      copyrightModeLabel: 'Copyright mode',
      copyrightModeAuto: 'Auto-detect',
      isCopyrightedBookLabel: 'Copyrighted book without translation permission',
      includeBilingualLabel: 'Include bilingual terminology pairs',
      translateBtn: 'Translate to Uzbek',
      translatingBtn: 'Translating...',
      sourceHeading: 'Source Text (RU)',
      translatedHeading: 'Translated Text (UZ)',
      copyrightWarningTitle: 'Copyright Policy Notice',
      preservedFormulasTitle: 'Preserved Mathematical Formulas',
      preservedSiTitle: 'Preserved SI Units',
      terminologyTableTitle: 'Bilingual Engineering Terminology',
      termRuCol: 'Russian Term',
      termUzCol: 'Uzbek Term',
      validationTitle: 'Engineering Validation Report',
      noFormulas: 'No formulas detected',
      noSiUnits: 'No SI units detected',
    },
    libraryTab: {
      booksTitle: 'Scientific Books Library',
      booksSubtitle: 'Verified and indexed engineering textbooks and monographs.',
      papersTitle: 'Research Papers',
      papersSubtitle: 'Autonomously discovered, verified, and translated scientific articles.',
      searchPlaceholder: 'Search by title, author, or keyword...',
      allLanguages: 'All languages',
      allVerification: 'All verification statuses',
      allCopyright: 'All copyright modes',
      refreshBtn: 'Refresh',
      viewDetailsBtn: 'View Details & Chunks',
      openSourceBtn: 'Source',
      indexedBadge: 'Indexed',
      prevPage: 'Previous',
      nextPage: 'Next',
      showingLabel: 'Showing',
      emptyBooks: 'No scientific books found yet. Run a research query above to ingest literature.',
      emptyPapers: 'No research papers found yet. Run a research query above to ingest literature.',
    },
    tutorTab: {
      title: 'AI Engineering Tutor (RAG)',
      subtitle: 'Answers grounded in the verified pgvector knowledge base with numbered citations.',
      queryPlaceholder: 'Ask an engineering question...',
      topKLabel: 'Top-K chunks',
      autoDiscoverLabel: 'Auto-discover if KB is sparse',
      askBtn: 'Ask Tutor',
      askingBtn: 'Generating answer...',
      clearBtn: 'Clear thread',
      chunksUsedLabel: 'Chunks retrieved',
      citationsTitle: 'Cited Sources',
      emptyState: 'Ask a question to receive a cited engineering response from the Knowledge Base.',
    },
    historyTab: {
      title: 'Translation History',
      subtitle: 'Persisted RU→UZ engineering translations with preserved formulas and validation reports.',
      allUsersLabel: 'All users (Admin)',
      refreshBtn: 'Refresh',
      expandBtn: 'Details',
      collapseBtn: 'Collapse',
      sourceTextLabel: 'Source text',
      translatedTextLabel: 'Translated text',
      emptyState: 'No persisted translations yet.',
    },
    kbTab: {
      title: 'Verified Knowledge Base (pgvector + FTS)',
      subtitle: 'Hybrid Reciprocal Rank Fusion combining semantic vector distance and full-text rank.',
      queryPlaceholder: 'Hybrid search across verified chunks...',
      verifiedOnlyLabel: 'Verified documents only',
      searchBtn: 'Hybrid Search',
      searchingBtn: 'Searching...',
      rrfScoreLabel: 'RRF Score',
      vectorDistanceLabel: 'Vector Distance',
      ftsRankLabel: 'FTS Rank',
      openDocumentBtn: 'Open Document',
      verifiedDocsHeading: 'Verified Documents',
      emptyHits: 'Hybrid pgvector + FTS hits will appear here.',
      emptyVerifiedDocs: 'No verified documents indexed yet.',
    },
    monitorTab: {
      title: 'Agent Activity Monitor & HITL Approvals',
      subtitle: 'Live 7-agent execution logs, provider rate limits, active pipeline jobs, and human-in-the-loop approvals.',
      refreshBtn: 'Refresh',
      autoRefreshLabel: 'Auto-refresh (10s)',
      kpiTotalLogs: 'Total Agent Logs',
      kpiActiveJobs: 'Active Jobs',
      kpiPendingApprovals: 'Pending Approvals',
      kpiProviders: 'Tracked Providers',
      activeJobsTitle: 'Active 12-Step Pipeline Jobs',
      noActiveJobs: 'No active background jobs right now.',
      rateLimitsTitle: 'Provider Rate Limits & Latency',
      noRateLimits: 'No provider rate-limit metrics recorded yet.',
      logsTitle: 'Agent Activity Logs',
      agentFilterPlaceholder: 'Filter by agent name...',
      allStatuses: 'All statuses',
      noLogs: 'No agent activity logs found.',
      approvalsTitle: 'HITL Approval Queue',
      adminOnlyBadge: 'Read-only (Admin role required)',
      approveBtn: 'Approve',
      rejectBtn: 'Reject',
      notesPlaceholder: 'Review notes (optional)...',
      noApprovals: 'No items in the approval queue.',
      decisionSuccess: 'HITL decision saved successfully.',
    },
    modal: {
      title: 'Scientific Document Details',
      loading: 'Loading document metadata...',
      close: 'Close',
      metadataSection: 'All 11 Required Bibliographic & Licensing Fields',
      originalTitle: 'Original Title',
      uzbekTitle: 'Uzbek Title',
      authors: 'Authors',
      publicationYear: 'Publication Year',
      publisher: 'Publisher',
      language: 'Language',
      doiOrUrl: 'DOI / Source URL',
      licenseInfo: 'License Info',
      translationStatus: 'Translation Status',
      verificationStatus: 'Verification Status',
      chapterPageRefs: 'Chapter & Page References',
      copyrightMode: 'Copyright Mode',
      scores: 'Credibility / Validation Scores',
      abstractOriginal: 'Original Abstract',
      summaryUzbek: 'Uzbek Summary',
      chunksSection: 'Indexed Chunks, Formulas & Tables',
      noChunks: 'No indexed chunks available for this document.',
      formulasLabel: 'Formulas',
      tablesLabel: 'Tables',
      notAvailable: 'N/A',
    },
    common: {
      loading: 'Loading...',
      errorFallback: 'An error occurred while processing the request.',
      openExternal: 'Open link',
      pageLabel: 'Page',
    },
  },
};

export function getCopyrightBadgeClass(mode: string): string {
  switch (mode) {
    case 'full_translation_permitted':
      return 'border-emerald-500/30 bg-emerald-500/10 text-emerald-700 dark:text-emerald-300';
    case 'needs_human_review':
      return 'border-amber-500/30 bg-amber-500/10 text-amber-700 dark:text-amber-300';
    case 'excerpt_only':
    default:
      return 'border-rose-500/30 bg-rose-500/10 text-rose-700 dark:text-rose-300';
  }
}

export function getStatusBadgeClass(status: string): string {
  const normalized = status.toLowerCase();
  if (
    normalized === 'verified' ||
    normalized === 'completed' ||
    normalized === 'approved' ||
    normalized === 'translated' ||
    normalized === 'ok' ||
    normalized === 'success'
  ) {
    return 'border-emerald-500/30 bg-emerald-500/10 text-emerald-700 dark:text-emerald-300';
  }
  if (
    normalized === 'failed' ||
    normalized === 'rejected' ||
    normalized === 'error' ||
    normalized === 'rate_limited'
  ) {
    return 'border-rose-500/30 bg-rose-500/10 text-rose-700 dark:text-rose-300';
  }
  return 'border-amber-500/30 bg-amber-500/10 text-amber-700 dark:text-amber-300';
}

export function formatExternalHref(doiOrUrl: string): string {
  const trimmed = (doiOrUrl || '').trim();
  if (!trimmed) return '#';
  if (/^https?:\/\//i.test(trimmed)) return trimmed;
  if (/^10\.\d{4,9}\//.test(trimmed)) return `https://doi.org/${trimmed}`;
  return '#';
}
