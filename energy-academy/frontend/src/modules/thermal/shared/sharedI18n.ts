import type { Language } from '../../../i18n/types';

export interface SharedModuleStrings {
  lessonsTitle: string;
  lessonPrefix: string;
  completedBadge: string;
  notCompleted: string;
  markComplete: string;
  markedCompleteToast: string;
  formulasTitle: string;
  quizTitle: string;
  quizSubtitle: string;
  submitQuiz: string;
  submittingQuiz: string;
  retakeQuiz: string;
  quizPassed: string;
  quizFailed: string;
  quizScoreLabel: string;
  answerAllHint: string;
  loginToTrack: string;
  goToLogin: string;
  open3dLab: string;
  noCoursesFound: string;
  previousLesson: string;
  nextLesson: string;
  difficultyLabels: {
    beginner: string;
    intermediate: string;
    advanced: string;
  };
  hoursUnit: string;
  progressLabel: string;
  historyTitle: string;
  historySubtitle: string;
  reloadParams: string;
  reloadedToast: string;
  deletedToast: string;
  refreshHistory: string;
  savedAt: string;
  parametersSummary: string;
  resultsSummary: string;
  actions: string;
  loginPromptTitle: string;
  loginPromptDesc: string;
  savedSuccessToast: string;
  calcSuccessToast: string;
}

export const SHARED_I18N: Record<Language, SharedModuleStrings> = {
  uz: {
    lessonsTitle: 'Kurs darslari',
    lessonPrefix: 'Dars',
    completedBadge: 'Tugallangan',
    notCompleted: 'Tugallanmagan',
    markComplete: 'Darsni tugallash',
    markedCompleteToast: 'Dars tugallangan deb belgilandi',
    formulasTitle: 'Asosiy muhandislik formulalari',
    quizTitle: 'Interaktiv nazorat testi',
    quizSubtitle: 'Bilimingizni tekshirish uchun barcha savollarga javob bering',
    submitQuiz: 'Testni tekshirish',
    submittingQuiz: 'Tekshirilmoqda...',
    retakeQuiz: 'Qayta topshirish',
    quizPassed: 'Test muvaffaqiyatli topshirildi!',
    quizFailed: 'Natija yetarli emas — qayta urinib ko‘ring',
    quizScoreLabel: 'Natija',
    answerAllHint: 'Iltimos, barcha savollarga javob tanlang.',
    loginToTrack: 'Test natijalari va dars jarayonini saqlash uchun tizimga kiring.',
    goToLogin: 'Kirish',
    open3dLab: '3D Laboratoriyani ochish',
    noCoursesFound: 'Ushbu modul uchun kurslar topilmadi.',
    previousLesson: 'Oldingi dars',
    nextLesson: 'Keyingi dars',
    difficultyLabels: {
      beginner: 'Boshlang‘ich',
      intermediate: 'O‘rta',
      advanced: 'Yuqori',
    },
    hoursUnit: 'soat',
    progressLabel: 'Kurs jarayoni',
    historyTitle: 'Saqlangan hisob-kitoblar tarixi',
    historySubtitle: 'Oldingi muhandislik hisoblashlaringizni qayta yuklang yoki boshqaring',
    reloadParams: 'Qayta yuklash',
    reloadedToast: 'Parametrlar kalkulyatorga yuklandi',
    deletedToast: 'Hisob-kitob tarixdan o‘chirildi',
    refreshHistory: 'Yangilash',
    savedAt: 'Sana',
    parametersSummary: 'Kirish parametrlari',
    resultsSummary: 'Natijalar',
    actions: 'Amallar',
    loginPromptTitle: 'Tarixni ko‘rish uchun tizimga kiring',
    loginPromptDesc:
      'Hisob-kitob natijalarini PostgreSQL bazasida saqlash, taqqoslash va qayta yuklash uchun hisobingizga kiring.',
    savedSuccessToast: 'Hisob-kitob bajarildi va tarixga saqlandi',
    calcSuccessToast: 'Hisob-kitob muvaffaqiyatli bajarildi',
  },
  ru: {
    lessonsTitle: 'Уроки курса',
    lessonPrefix: 'Урок',
    completedBadge: 'Завершено',
    notCompleted: 'Не завершено',
    markComplete: 'Отметить урок завершённым',
    markedCompleteToast: 'Урок отмечен как завершённый',
    formulasTitle: 'Ключевые инженерные формулы',
    quizTitle: 'Интерактивный тест',
    quizSubtitle: 'Ответьте на все вопросы для проверки знаний',
    submitQuiz: 'Проверить тест',
    submittingQuiz: 'Проверка...',
    retakeQuiz: 'Пройти заново',
    quizPassed: 'Тест успешно сдан!',
    quizFailed: 'Недостаточный балл — попробуйте снова',
    quizScoreLabel: 'Результат',
    answerAllHint: 'Пожалуйста, выберите ответы на все вопросы.',
    loginToTrack: 'Войдите в систему, чтобы сохранять прогресс и результаты тестов.',
    goToLogin: 'Войти',
    open3dLab: 'Открыть 3D Лабораторию',
    noCoursesFound: 'Курсы для данного модуля не найдены.',
    previousLesson: 'Предыдущий урок',
    nextLesson: 'Следующий урок',
    difficultyLabels: {
      beginner: 'Базовый',
      intermediate: 'Средний',
      advanced: 'Продвинутый',
    },
    hoursUnit: 'ч',
    progressLabel: 'Прогресс курса',
    historyTitle: 'История сохранённых расчётов',
    historySubtitle: 'Загружайте параметры предыдущих инженерных расчётов или удаляйте записи',
    reloadParams: 'Загрузить',
    reloadedToast: 'Параметры загружены в калькулятор',
    deletedToast: 'Запись удалена из истории',
    refreshHistory: 'Обновить',
    savedAt: 'Дата',
    parametersSummary: 'Входные параметры',
    resultsSummary: 'Результаты',
    actions: 'Действия',
    loginPromptTitle: 'Войдите для просмотра истории',
    loginPromptDesc:
      'Авторизуйтесь, чтобы сохранять инженерные расчёты в базе данных и повторно загружать параметры.',
    savedSuccessToast: 'Расчёт выполнен и сохранён в историю',
    calcSuccessToast: 'Расчёт успешно выполнен',
  },
  en: {
    lessonsTitle: 'Course Lessons',
    lessonPrefix: 'Lesson',
    completedBadge: 'Completed',
    notCompleted: 'In Progress',
    markComplete: 'Mark Lesson Complete',
    markedCompleteToast: 'Lesson marked as completed',
    formulasTitle: 'Key Engineering Formulas',
    quizTitle: 'Interactive Knowledge Quiz',
    quizSubtitle: 'Answer all questions to verify your understanding',
    submitQuiz: 'Submit Quiz',
    submittingQuiz: 'Grading...',
    retakeQuiz: 'Retake Quiz',
    quizPassed: 'Quiz passed!',
    quizFailed: 'Score below passing threshold — try again',
    quizScoreLabel: 'Score',
    answerAllHint: 'Please select an answer for every question.',
    loginToTrack: 'Sign in to submit quizzes and track lesson progress.',
    goToLogin: 'Sign In',
    open3dLab: 'Launch 3D Laboratory',
    noCoursesFound: 'No courses found for this module.',
    previousLesson: 'Previous Lesson',
    nextLesson: 'Next Lesson',
    difficultyLabels: {
      beginner: 'Beginner',
      intermediate: 'Intermediate',
      advanced: 'Advanced',
    },
    hoursUnit: 'hrs',
    progressLabel: 'Course Progress',
    historyTitle: 'Saved Calculation History',
    historySubtitle: 'Reload previous engineering parameters into the calculator or manage records',
    reloadParams: 'Reload',
    reloadedToast: 'Parameters loaded into calculator',
    deletedToast: 'Calculation removed from history',
    refreshHistory: 'Refresh',
    savedAt: 'Timestamp',
    parametersSummary: 'Inputs',
    resultsSummary: 'Outputs',
    actions: 'Actions',
    loginPromptTitle: 'Sign in to access calculation history',
    loginPromptDesc:
      'Log in to persist engineering calculations in PostgreSQL, compare runs, and reload saved presets.',
    savedSuccessToast: 'Calculation completed and saved to history',
    calcSuccessToast: 'Calculation completed successfully',
  },
};
