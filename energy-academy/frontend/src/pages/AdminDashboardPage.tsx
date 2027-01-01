import React, { useCallback, useEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Activity,
  Award,
  BookOpen,
  CheckCircle2,
  Crown,
  Download,
  Edit3,
  ExternalLink,
  FileText,
  KeyRound,
  LayoutDashboard,
  MessageSquare,
  Plus,
  RefreshCw,
  Search,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
  TrendingUp,
  UserCheck,
  Users,
  UserX,
  X,
  ZoomIn,
} from 'lucide-react';
import {
  adminApi,
  type AdminCertificateKpi,
  type AdminCertificateModule,
  type AdminCertificateRow,
  type AdminCertificateTier,
  type AdminOverviewResponse,
  type AdminSupportTicketRow,
  type AdminUserRow,
  type OpenBookEntry,
} from '../api/admin';
import { extractApiError } from '../api/client';
import { resolveCertificatePdfUrl } from '../api/certificates';
import { useAuth } from '../context/AuthContext';
import { useI18n } from '../i18n/I18nContext';
import type { Language } from '../i18n/types';

interface AdminCopy {
  forbiddenTitle: string;
  forbiddenDesc: string;
  badge: string;
  pageTitle: string;
  pageSubtitle: string;
  refreshBtn: string;
  exportCsvBtn: string;
  loadError: string;
  toggleStatusError: string;
  resetPasswordError: string;
  saveNameError: string;
  certStatusError: string;
  certRevokedMsg: (serial: string) => string;
  certRestoredMsg: (serial: string) => string;
  certsCsvError: string;
  ticketResolvedMsg: string;
  ticketReopenedMsg: string;
  ticketError: string;
  csvExportError: string;
  kpiTotalUsers: string;
  kpiStudents: string;
  kpiEngineers: string;
  kpiOnlineNow: string;
  kpiActive24h: string;
  kpiActive7d: string;
  kpiInactive: string;
  kpiDisabled: string;
  kpiActivity: string;
  kpiLabs: string;
  kpiCalcs: string;
  courseStatsTitle: string;
  courseStarted: string;
  coursePassed: string;
  usersTitle: string;
  searchPlaceholder: string;
  filterAll: string;
  filterOnline: string;
  filterActive: string;
  filterInactive: string;
  colLogin: string;
  colFullName: string;
  colActivity: string;
  colLogins: string;
  colLessonsCourses: string;
  colLabsCalcs: string;
  colActions: string;
  statusOnline: string;
  statusActive: string;
  statusInactive: string;
  lessonsUnit: string;
  coursesUnit: string;
  labsUnit: string;
  calcsUnit: string;
  editNameTooltip: string;
  resetPasswordTooltip: string;
  blockBtn: string;
  activateBtn: string;
  noUsers: string;
  booksTitle: string;
  booksDownloaded: string;
  certsTitle: string;
  certsCsvBtn: string;
  colSerial: string;
  colRecipient: string;
  colCourse: string;
  colScore: string;
  colStatus: string;
  colCertAction: string;
  distinctionLabel: string;
  certValid: string;
  certRevoked: string;
  revokeBtn: string;
  restoreBtn: string;
  noCerts: string;
  ticketsTitle: string;
  guestLabel: string;
  contactLabel: string;
  resolveBtn: string;
  reopenBtn: string;
  noTickets: string;
  editNameModalTitle: string;
  editNameModalDesc: string;
  fullNamePlaceholder: string;
  resetModalTitle: string;
  resetModalDesc: string;
  newPasswordPlaceholder: string;
  cancelBtn: string;
  saveBtn: string;
}

const ADMIN_I18N: Record<Language, AdminCopy> = {
  uz: {
    forbiddenTitle: 'Kirish taqiqlangan (403)',
    forbiddenDesc: 'Ushbu Founder Analitika Paneli faqat Energy Academy asoschisi (admin) uchun ochiq.',
    badge: 'Founder Boshqaruv Paneli',
    pageTitle: 'Energy Academy — Jonli Foydalanuvchilar va Baza Analitikasi',
    pageSubtitle:
      'Faqat asoschi uchun yopiq nazorat: faol/nofaol foydalanuvchilar, kurs natijalari va sertifikatlar, murojaatlar va akademiya qo‘llanmalari bazasi.',
    refreshBtn: 'Yangilash',
    exportCsvBtn: 'CSV Yuklab olish',
    loadError: "Analitika ma'lumotlarini yuklashda xatolik yuz berdi.",
    toggleStatusError: "Foydalanuvchi holatini o'zgartirib bo'lmadi.",
    resetPasswordError: 'Parolni yangilashda xatolik yuz berdi.',
    saveNameError: 'Ism-familiyani yangilashda xatolik yuz berdi.',
    certStatusError: 'Sertifikat holatini o‘zgartirib bo‘lmadi.',
    certRevokedMsg: (s) => `${s} sertifikati bekor qilindi`,
    certRestoredMsg: (s) => `${s} sertifikati tiklandi`,
    certsCsvError: 'Sertifikatlar CSV eksportida xatolik yuz berdi.',
    ticketResolvedMsg: 'Murojaat yopildi',
    ticketReopenedMsg: 'Murojaat qayta ochildi',
    ticketError: 'Murojaat holatini yangilab bo‘lmadi.',
    csvExportError: 'CSV eksportda xatolik yuz berdi.',
    kpiTotalUsers: 'Jami ro‘yxatdan o‘tganlar',
    kpiStudents: 'Talaba',
    kpiEngineers: 'Muhandis',
    kpiOnlineNow: 'Hozir onlayn (15 daqiqa)',
    kpiActive24h: '24 soatda faol',
    kpiActive7d: '7 kunda',
    kpiInactive: 'Nofaol foydalanuvchilar (>7 kun)',
    kpiDisabled: 'Bloklangan hisoblar',
    kpiActivity: 'O‘quv va 3D Lab faolligi',
    kpiLabs: '3D Lab',
    kpiCalcs: 'Hisoblar',
    courseStatsTitle: '4 ta kurs bo‘yicha o‘tganlar statistikasi',
    courseStarted: 'Boshlagan',
    coursePassed: 'O‘tgan',
    usersTitle: 'Foydalanuvchilar bazasi',
    searchPlaceholder: 'Login yoki ism qidirish...',
    filterAll: 'Barcha holatlar',
    filterOnline: 'Onlayn (15 daq)',
    filterActive: 'Faol (7 kun)',
    filterInactive: 'Nofaol (>7 kun)',
    colLogin: 'Login',
    colFullName: 'F.I.O.',
    colActivity: 'Faollik',
    colLogins: 'Kirishlar',
    colLessonsCourses: 'Dars / Kurs',
    colLabsCalcs: '3D Lab / Hisob',
    colActions: 'Boshqaruv',
    statusOnline: 'Onlayn',
    statusActive: 'Faol',
    statusInactive: 'Nofaol',
    lessonsUnit: 'dars',
    coursesUnit: 'kurs',
    labsUnit: 'lab',
    calcsUnit: 'hisob',
    editNameTooltip: 'Rasmiy ism-familiyani tahrirlash',
    resetPasswordTooltip: 'Parolni yangilash',
    blockBtn: 'Bloklash',
    activateBtn: 'Faollashtirish',
    noUsers: 'Foydalanuvchilar topilmadi.',
    booksTitle: 'Akademiya Rasmiy O‘quv Qo‘llanmalari Bazasi',
    booksDownloaded: 'Yuklangan',
    certsTitle: 'Berilgan Sertifikatlar Reyestri',
    certsCsvBtn: 'Sertifikatlar CSV',
    colSerial: 'Seriya',
    colRecipient: 'Ishtirokchi',
    colCourse: 'Kurs',
    colScore: 'Natija',
    colStatus: 'Holat',
    colCertAction: 'Amal',
    distinctionLabel: '(Imtiyozli)',
    certValid: 'Haqiqiy',
    certRevoked: 'Bekor qilingan',
    revokeBtn: 'Bekor qilish',
    restoreBtn: 'Tiklash',
    noCerts: 'Hozircha berilgan sertifikatlar yo‘q.',
    ticketsTitle: 'Foydalanuvchi Murojaatlari',
    guestLabel: 'Mehmon',
    contactLabel: 'Aloqa',
    resolveBtn: 'Hal qilindi deb belgilash',
    reopenBtn: 'Qayta ochish',
    noTickets: 'Yangi murojaatlar yo‘q.',
    editNameModalTitle: 'Rasmiy ism-familiyani tuzatish',
    editNameModalDesc:
      'O‘zgarish foydalanuvchining barcha mavjud sertifikatlariga avtomatik sinxronlanadi.',
    fullNamePlaceholder: 'Ism Familiya',
    resetModalTitle: 'Parolni yangilash',
    resetModalDesc: 'Yangi parol Argon2 bilan xavfsiz shifrlanib bazaga saqlanadi.',
    newPasswordPlaceholder: 'Yangi parol (kamida 6 belgi)',
    cancelBtn: 'Bekor qilish',
    saveBtn: 'Saqlash',
  },
  ru: {
    forbiddenTitle: 'Доступ запрещён (403)',
    forbiddenDesc: 'Панель аналитики основателя доступна только администратору Energy Academy.',
    badge: 'Панель управления основателя',
    pageTitle: 'Energy Academy — Пользователи и аналитика базы',
    pageSubtitle:
      'Закрытый контроль для администратора: активные/неактивные пользователи, статистика курсов, сертификаты, обращения и учебная база.',
    refreshBtn: 'Обновить',
    exportCsvBtn: 'Скачать CSV',
    loadError: 'Не удалось загрузить аналитические данные.',
    toggleStatusError: 'Не удалось изменить статус пользователя.',
    resetPasswordError: 'Ошибка при обновлении пароля.',
    saveNameError: 'Ошибка при обновлении Ф.И.О.',
    certStatusError: 'Не удалось изменить статус сертификата.',
    certRevokedMsg: (s) => `Сертификат ${s} отозван`,
    certRestoredMsg: (s) => `Сертификат ${s} восстановлен`,
    certsCsvError: 'Ошибка при экспорте CSV сертификатов.',
    ticketResolvedMsg: 'Обращение закрыто',
    ticketReopenedMsg: 'Обращение открыто повторно',
    ticketError: 'Не удалось обновить статус обращения.',
    csvExportError: 'Ошибка при экспорте CSV.',
    kpiTotalUsers: 'Всего зарегистрировано',
    kpiStudents: 'Студенты',
    kpiEngineers: 'Инженеры',
    kpiOnlineNow: 'Онлайн сейчас (15 мин)',
    kpiActive24h: 'Активны за 24ч',
    kpiActive7d: 'За 7 дней',
    kpiInactive: 'Неактивные (>7 дней)',
    kpiDisabled: 'Заблокированные',
    kpiActivity: 'Учебная и 3D Lab активность',
    kpiLabs: '3D Lab',
    kpiCalcs: 'Расчёты',
    courseStatsTitle: 'Статистика прохождения по 4 курсам',
    courseStarted: 'Начали',
    coursePassed: 'Прошли',
    usersTitle: 'База пользователей',
    searchPlaceholder: 'Поиск по логину или имени...',
    filterAll: 'Все статусы',
    filterOnline: 'Онлайн (15 мин)',
    filterActive: 'Активные (7 дней)',
    filterInactive: 'Неактивные (>7 дней)',
    colLogin: 'Логин',
    colFullName: 'Ф.И.О.',
    colActivity: 'Активность',
    colLogins: 'Входы',
    colLessonsCourses: 'Уроки / Курсы',
    colLabsCalcs: '3D Lab / Расчёты',
    colActions: 'Управление',
    statusOnline: 'Онлайн',
    statusActive: 'Активен',
    statusInactive: 'Неактивен',
    lessonsUnit: 'ур.',
    coursesUnit: 'курс.',
    labsUnit: 'лаб.',
    calcsUnit: 'расч.',
    editNameTooltip: 'Редактировать официальное Ф.И.О.',
    resetPasswordTooltip: 'Сбросить пароль',
    blockBtn: 'Блокировать',
    activateBtn: 'Активировать',
    noUsers: 'Пользователи не найдены.',
    booksTitle: 'База официальных учебных пособий',
    booksDownloaded: 'Загружено',
    certsTitle: 'Реестр выданных сертификатов',
    certsCsvBtn: 'CSV сертификатов',
    colSerial: 'Серия',
    colRecipient: 'Участник',
    colCourse: 'Курс',
    colScore: 'Результат',
    colStatus: 'Статус',
    colCertAction: 'Действие',
    distinctionLabel: '(С отличием)',
    certValid: 'Действителен',
    certRevoked: 'Отозван',
    revokeBtn: 'Отозвать',
    restoreBtn: 'Восстановить',
    noCerts: 'Выданных сертификатов пока нет.',
    ticketsTitle: 'Обращения пользователей',
    guestLabel: 'Гость',
    contactLabel: 'Контакт',
    resolveBtn: 'Отметить решённым',
    reopenBtn: 'Открыть снова',
    noTickets: 'Новых обращений нет.',
    editNameModalTitle: 'Исправить официальное Ф.И.О.',
    editNameModalDesc:
      'Изменение автоматически синхронизируется со всеми выданными сертификатами пользователя.',
    fullNamePlaceholder: 'Имя Фамилия',
    resetModalTitle: 'Обновить пароль',
    resetModalDesc: 'Новый пароль будет безопасно зашифрован с помощью Argon2.',
    newPasswordPlaceholder: 'Новый пароль (минимум 6 символов)',
    cancelBtn: 'Отмена',
    saveBtn: 'Сохранить',
  },
  en: {
    forbiddenTitle: 'Access Forbidden (403)',
    forbiddenDesc: 'This Founder Analytics Panel is restricted to Energy Academy administrators.',
    badge: 'Founder Control Panel',
    pageTitle: 'Energy Academy — Live Users & Database Analytics',
    pageSubtitle:
      'Private admin oversight: active/inactive users, course pass stats, issued certificates, support tickets, and academy handbooks.',
    refreshBtn: 'Refresh',
    exportCsvBtn: 'Export CSV',
    loadError: 'Failed to load analytics data.',
    toggleStatusError: 'Could not update user status.',
    resetPasswordError: 'Failed to reset user password.',
    saveNameError: 'Failed to update full name.',
    certStatusError: 'Could not update certificate status.',
    certRevokedMsg: (s) => `Certificate ${s} has been revoked`,
    certRestoredMsg: (s) => `Certificate ${s} has been restored`,
    certsCsvError: 'Failed to export certificates CSV.',
    ticketResolvedMsg: 'Support ticket resolved',
    ticketReopenedMsg: 'Support ticket reopened',
    ticketError: 'Could not update support ticket status.',
    csvExportError: 'Failed to export users CSV.',
    kpiTotalUsers: 'Total Registered Users',
    kpiStudents: 'Students',
    kpiEngineers: 'Engineers',
    kpiOnlineNow: 'Online Now (15 min)',
    kpiActive24h: 'Active 24h',
    kpiActive7d: '7 days',
    kpiInactive: 'Inactive Users (>7 days)',
    kpiDisabled: 'Disabled accounts',
    kpiActivity: 'Learning & 3D Lab Activity',
    kpiLabs: '3D Labs',
    kpiCalcs: 'Calcs',
    courseStatsTitle: 'Completion Stats Across 4 Courses',
    courseStarted: 'Started',
    coursePassed: 'Passed',
    usersTitle: 'User Database',
    searchPlaceholder: 'Search username or name...',
    filterAll: 'All statuses',
    filterOnline: 'Online (15 min)',
    filterActive: 'Active (7 days)',
    filterInactive: 'Inactive (>7 days)',
    colLogin: 'Username',
    colFullName: 'Full Name',
    colActivity: 'Activity',
    colLogins: 'Logins',
    colLessonsCourses: 'Lessons / Courses',
    colLabsCalcs: '3D Labs / Calcs',
    colActions: 'Actions',
    statusOnline: 'Online',
    statusActive: 'Active',
    statusInactive: 'Inactive',
    lessonsUnit: 'lessons',
    coursesUnit: 'courses',
    labsUnit: 'labs',
    calcsUnit: 'calcs',
    editNameTooltip: 'Edit official full name',
    resetPasswordTooltip: 'Reset password',
    blockBtn: 'Suspend',
    activateBtn: 'Activate',
    noUsers: 'No users found.',
    booksTitle: 'Official Academy Handbooks Catalog',
    booksDownloaded: 'Downloaded',
    certsTitle: 'Issued Certificates Registry',
    certsCsvBtn: 'Certificates CSV',
    colSerial: 'Serial',
    colRecipient: 'Recipient',
    colCourse: 'Course',
    colScore: 'Score',
    colStatus: 'Status',
    colCertAction: 'Action',
    distinctionLabel: '(Distinction)',
    certValid: 'Valid',
    certRevoked: 'Revoked',
    revokeBtn: 'Revoke',
    restoreBtn: 'Restore',
    noCerts: 'No certificates issued yet.',
    ticketsTitle: 'User Support Tickets',
    guestLabel: 'Guest',
    contactLabel: 'Contact',
    resolveBtn: 'Mark Resolved',
    reopenBtn: 'Reopen',
    noTickets: 'No support tickets yet.',
    editNameModalTitle: 'Edit Official Full Name',
    editNameModalDesc:
      "Changes automatically synchronize across all of the user's issued certificates.",
    fullNamePlaceholder: 'Full Name',
    resetModalTitle: 'Reset Password',
    resetModalDesc: 'The new password will be securely hashed with Argon2.',
    newPasswordPlaceholder: 'New password (min 6 chars)',
    cancelBtn: 'Cancel',
    saveBtn: 'Save',
  },
};

interface CertHubCopy {
  tabOverview: string;
  tabCertificates: string;
  kpiTotalIssued: string;
  kpiRevokedSub: string;
  kpiDistinction: string;
  kpiMaster: string;
  kpiTopModule: string;
  showcaseTitle: string;
  showcaseSubtitle: string;
  tierStandard: string;
  tierDistinction: string;
  tierMaster: string;
  samplePdfBtn: string;
  previewZoomHint: string;
  previewLoading: string;
  registrySearchPlaceholder: string;
  filterAllModules: string;
  filterAllTiers: string;
  filterAllStatus: string;
  issueManualBtn: string;
  verifyBtn: string;
  colDate: string;
  issueModalTitle: string;
  issueModalDesc: string;
  selectUserLabel: string;
  selectModuleLabel: string;
  scoreLabel: string;
  issueSubmitBtn: string;
  issuingBtn: string;
  issueSuccess: (serial: string) => string;
  previewPdfError: string;
  modules: Record<AdminCertificateModule, string>;
}

const CERT_HUB_I18N: Record<Language, CertHubCopy> = {
  uz: {
    tabOverview: 'Umumiy va Foydalanuvchilar',
    tabCertificates: 'Sertifikatlar',
    kpiTotalIssued: 'Jami berilgan',
    kpiRevokedSub: 'Bekor qilingan',
    kpiDistinction: 'Imtiyozli (≥90%)',
    kpiMaster: 'Master sertifikat',
    kpiTopModule: 'Eng faol soha',
    showcaseTitle: 'Namunaviy sertifikatlar vitrinasi',
    showcaseSubtitle:
      'Barcha 4 ta muhandislik sohasi (Standart / Imtiyozli) va 5-chi Master sertifikatning jonli A4 ko‘rinishi',
    tierStandard: 'Standart',
    tierDistinction: 'Imtiyozli',
    tierMaster: 'Master',
    samplePdfBtn: 'Namuna PDF',
    previewZoomHint: 'Kattalashtirish',
    previewLoading: 'Namuna yuklanmoqda...',
    registrySearchPlaceholder: 'Ism, login yoki seriya qidirish...',
    filterAllModules: 'Barcha sohalar',
    filterAllTiers: 'Barcha darajalar',
    filterAllStatus: 'Barcha holatlar',
    issueManualBtn: 'Qo‘lda sertifikat berish',
    verifyBtn: 'Tekshirish',
    colDate: 'Sana',
    issueModalTitle: 'Qo‘lda rasmiy sertifikat berish',
    issueModalDesc:
      'Foydalanuvchi, soha va natija balini (70–100%) tanlang. Seriya raqami avtomatik beriladi.',
    selectUserLabel: 'Foydalanuvchi',
    selectModuleLabel: 'Soha / Modul',
    scoreLabel: 'Natija (%)',
    issueSubmitBtn: 'Sertifikat berish',
    issuingBtn: 'Yaratilmoqda...',
    issueSuccess: (serial) => `Rasmiy sertifikat berildi: ${serial}`,
    previewPdfError: 'Namuna PDF faylini ochishda xatolik yuz berdi.',
    modules: {
      thermal: 'Issiqlik energetikasi',
      solar: 'Quyosh energetikasi',
      electrical: 'Elektr energetikasi',
      audit: 'Energiya auditi',
      master: 'Master — To‘liq dastur',
    },
  },
  ru: {
    tabOverview: 'Обзор и пользователи',
    tabCertificates: 'Сертификаты',
    kpiTotalIssued: 'Всего выдано',
    kpiRevokedSub: 'Отозвано',
    kpiDistinction: 'С отличием (≥90%)',
    kpiMaster: 'Master сертификат',
    kpiTopModule: 'Самое активное направление',
    showcaseTitle: 'Витрина образцов сертификатов',
    showcaseSubtitle:
      'Живой предпросмотр A4 для всех 4 направлений (Стандарт / С отличием) и 5-го сертификата Master',
    tierStandard: 'Стандарт',
    tierDistinction: 'С отличием',
    tierMaster: 'Master',
    samplePdfBtn: 'Образец PDF',
    previewZoomHint: 'Увеличить',
    previewLoading: 'Загрузка образца...',
    registrySearchPlaceholder: 'Поиск по имени, логину или серии...',
    filterAllModules: 'Все направления',
    filterAllTiers: 'Все уровни',
    filterAllStatus: 'Все статусы',
    issueManualBtn: 'Выдать сертификат вручную',
    verifyBtn: 'Проверить',
    colDate: 'Дата',
    issueModalTitle: 'Ручная выдача сертификата',
    issueModalDesc:
      'Выберите пользователя, направление и итоговый балл (70–100%). Серийный номер создаётся автоматически.',
    selectUserLabel: 'Пользователь',
    selectModuleLabel: 'Направление / Модуль',
    scoreLabel: 'Балл (%)',
    issueSubmitBtn: 'Выдать сертификат',
    issuingBtn: 'Создание...',
    issueSuccess: (serial) => `Официальный сертификат выдан: ${serial}`,
    previewPdfError: 'Не удалось открыть образец PDF.',
    modules: {
      thermal: 'Теплоэнергетика',
      solar: 'Солнечная энергетика',
      electrical: 'Электроэнергетика',
      audit: 'Энергоаудит',
      master: 'Master — Полная программа',
    },
  },
  en: {
    tabOverview: 'Overview & Users',
    tabCertificates: 'Certificates',
    kpiTotalIssued: 'Total Issued',
    kpiRevokedSub: 'Revoked',
    kpiDistinction: 'Distinction (≥90%)',
    kpiMaster: 'Master Certificates',
    kpiTopModule: 'Top Domain',
    showcaseTitle: 'Live Certificate Templates Showcase',
    showcaseSubtitle:
      'Live A4 previews across all 4 engineering domains (Standard / Distinction) plus the 5th Master diploma',
    tierStandard: 'Standard',
    tierDistinction: 'Distinction',
    tierMaster: 'Master',
    samplePdfBtn: 'Sample PDF',
    previewZoomHint: 'Inspect',
    previewLoading: 'Rendering preview...',
    registrySearchPlaceholder: 'Search name, username, or serial...',
    filterAllModules: 'All domains',
    filterAllTiers: 'All tiers',
    filterAllStatus: 'All statuses',
    issueManualBtn: 'Issue Manually',
    verifyBtn: 'Verify',
    colDate: 'Date',
    issueModalTitle: 'Manually Issue Official Certificate',
    issueModalDesc:
      'Select a user, engineering domain, and score (70–100%). The canonical serial number is generated automatically.',
    selectUserLabel: 'User',
    selectModuleLabel: 'Domain / Module',
    scoreLabel: 'Score (%)',
    issueSubmitBtn: 'Issue Certificate',
    issuingBtn: 'Issuing...',
    issueSuccess: (serial) => `Official certificate issued: ${serial}`,
    previewPdfError: 'Failed to open sample PDF.',
    modules: {
      thermal: 'Thermal Engineering',
      solar: 'Solar PV Engineering',
      electrical: 'Electrical Engineering',
      audit: 'Energy Auditing',
      master: 'Master — Full Program',
    },
  },
};

const SHOWCASE_DOMAINS: AdminCertificateModule[] = ['thermal', 'solar', 'electrical', 'audit'];

export const AdminDashboardPage: React.FC = () => {
  const { user } = useAuth();
  const { lang } = useI18n();
  const copy = ADMIN_I18N[lang];
  const certCopy = CERT_HUB_I18N[lang];

  const [activeTab, setActiveTab] = useState<'overview' | 'certificates'>('overview');
  const [overview, setOverview] = useState<AdminOverviewResponse | null>(null);
  const [users, setUsers] = useState<AdminUserRow[]>([]);
  const [books, setBooks] = useState<OpenBookEntry[]>([]);
  const [certs, setCerts] = useState<AdminCertificateRow[]>([]);
  const [certKpi, setCertKpi] = useState<AdminCertificateKpi | null>(null);
  const [tickets, setTickets] = useState<AdminSupportTicketRow[]>([]);
  const [editNameTarget, setEditNameTarget] = useState<AdminUserRow | null>(null);
  const [editedFullName, setEditedFullName] = useState('');
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState<'all' | 'online' | 'active' | 'inactive'>('all');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [actionMsg, setActionMsg] = useState<string | null>(null);
  const [resetTarget, setResetTarget] = useState<AdminUserRow | null>(null);
  const [newPassword, setNewPassword] = useState('');

  // Certificates tab filters & showcase state
  const [certSearch, setCertSearch] = useState('');
  const [certModuleFilter, setCertModuleFilter] = useState<string>('all');
  const [certTierFilter, setCertTierFilter] = useState<'all' | 'standard' | 'distinction' | 'master'>('all');
  const [certStatusFilter, setCertStatusFilter] = useState<'all' | 'valid' | 'revoked'>('all');
  const [domainTiers, setDomainTiers] = useState<Record<string, 'standard' | 'distinction'>>({
    thermal: 'standard',
    solar: 'standard',
    electrical: 'standard',
    audit: 'standard',
  });
  const [previewUrls, setPreviewUrls] = useState<Record<string, string>>({});
  const previewUrlsRef = useRef<Record<string, string>>({});
  const [lightboxPreview, setLightboxPreview] = useState<{
    module_type: AdminCertificateModule;
    tier: AdminCertificateTier;
    title: string;
    imgUrl: string;
  } | null>(null);

  // Manual issue modal state
  const [issueModalOpen, setIssueModalOpen] = useState(false);
  const [issueUserId, setIssueUserId] = useState('');
  const [issueModule, setIssueModule] = useState<AdminCertificateModule>('thermal');
  const [issueScore, setIssueScore] = useState(88);
  const [issuing, setIssuing] = useState(false);

  const loadCertificates = useCallback(async () => {
    if (user?.role !== 'admin') return;
    try {
      const res = await adminApi.listCertificates({
        q: certSearch,
        module_type: certModuleFilter === 'all' ? undefined : certModuleFilter,
        tier: certTierFilter,
        status_filter: certStatusFilter,
      });
      setCerts(res.items);
      setCertKpi(res.kpi);
    } catch {
      setError(copy.loadError);
    }
  }, [user?.role, certSearch, certModuleFilter, certTierFilter, certStatusFilter, copy.loadError]);

  const loadAll = useCallback(async () => {
    if (user?.role !== 'admin') return;
    setLoading(true);
    setError(null);
    try {
      const [ov, usr, bk, crt, tkt] = await Promise.allSettled([
        adminApi.getOverview(),
        adminApi.listUsers({ q: search, status_filter: statusFilter }),
        adminApi.getOpenBooks(),
        adminApi.listCertificates({
          q: certSearch,
          module_type: certModuleFilter === 'all' ? undefined : certModuleFilter,
          tier: certTierFilter,
          status_filter: certStatusFilter,
        }),
        adminApi.listSupportTickets(),
      ]);
      if (ov.status === 'fulfilled') setOverview(ov.value);
      if (usr.status === 'fulfilled') setUsers(usr.value.items);
      if (bk.status === 'fulfilled') setBooks(bk.value.items);
      if (crt.status === 'fulfilled') {
        setCerts(crt.value.items);
        setCertKpi(crt.value.kpi);
      }
      if (tkt.status === 'fulfilled') setTickets(tkt.value.items);
      if (ov.status === 'rejected' && usr.status === 'rejected') {
        setError(copy.loadError);
      }
    } finally {
      setLoading(false);
    }
  }, [
    user?.role,
    search,
    statusFilter,
    certSearch,
    certModuleFilter,
    certTierFilter,
    certStatusFilter,
    copy.loadError,
  ]);

  useEffect(() => {
    const timer = window.setTimeout(() => {
      void loadAll();
    }, 250);
    return () => window.clearTimeout(timer);
  }, [loadAll]);

  // Fetch authenticated live PNG previews when Certificates tab is active or tier toggles change
  useEffect(() => {
    if (user?.role !== 'admin' || activeTab !== 'certificates') return;
    let cancelled = false;
    const targets: Array<{ module_type: AdminCertificateModule; tier: AdminCertificateTier }> = [
      ...SHOWCASE_DOMAINS.map((m) => ({
        module_type: m,
        tier: domainTiers[m] ?? 'standard',
      })),
      { module_type: 'master', tier: 'master' },
    ];

    const missing = targets.filter((t) => !previewUrlsRef.current[`${t.module_type}:${t.tier}`]);
    if (missing.length === 0) return;

    void Promise.all(
      missing.map(async (target) => {
        const key = `${target.module_type}:${target.tier}`;
        try {
          const blob = await adminApi.fetchCertificatePreviewBlob({
            module_type: target.module_type,
            tier: target.tier,
            format: 'png',
          });
          if (cancelled) return;
          const objectUrl = URL.createObjectURL(blob);
          previewUrlsRef.current[key] = objectUrl;
          setPreviewUrls((prev) => ({ ...prev, [key]: objectUrl }));
        } catch {
          // Ignore individual preview load errors
        }
      })
    );

    return () => {
      cancelled = true;
    };
  }, [user?.role, activeTab, domainTiers]);

  // Clean up preview blob URLs on unmount
  useEffect(() => {
    return () => {
      Object.values(previewUrlsRef.current).forEach((u) => URL.revokeObjectURL(u));
    };
  }, []);

  useEffect(() => {
    if (!lightboxPreview) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setLightboxPreview(null);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [lightboxPreview]);

  if (user?.role !== 'admin') {
    return (
      <div className="mx-auto max-w-xl py-16 text-center">
        <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-8 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <ShieldAlert className="mx-auto mb-4 h-12 w-12 text-rose-500" />
          <h1 className="text-xl font-bold text-slate-900 dark:text-white">
            {copy.forbiddenTitle}
          </h1>
          <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">{copy.forbiddenDesc}</p>
        </div>
      </div>
    );
  }

  const handleToggleStatus = async (row: AdminUserRow) => {
    try {
      const res = await adminApi.updateUserStatus(row.id, !row.is_active);
      setActionMsg(res.detail);
      await loadAll();
    } catch {
      setError(copy.toggleStatusError);
    }
  };

  const handleResetPassword = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!resetTarget || newPassword.length < 6) return;
    try {
      const res = await adminApi.resetUserPassword(resetTarget.id, newPassword);
      setActionMsg(res.detail);
      setResetTarget(null);
      setNewPassword('');
    } catch {
      setError(copy.resetPasswordError);
    }
  };

  const handleSaveFullName = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editNameTarget || editedFullName.trim().length < 2) return;
    try {
      const res = await adminApi.updateUserFullName(editNameTarget.id, editedFullName.trim());
      setActionMsg(res.detail);
      setEditNameTarget(null);
      setEditedFullName('');
      await loadAll();
    } catch {
      setError(copy.saveNameError);
    }
  };

  const handleToggleCertStatus = async (cert: AdminCertificateRow) => {
    const nextStatus = cert.status === 'valid' ? 'revoked' : 'valid';
    try {
      await adminApi.updateCertificateStatus(cert.id, nextStatus);
      setActionMsg(
        nextStatus === 'revoked'
          ? copy.certRevokedMsg(cert.serial_number)
          : copy.certRestoredMsg(cert.serial_number)
      );
      await loadAll();
    } catch {
      setError(copy.certStatusError);
    }
  };

  const handleExportCertsCsv = async () => {
    try {
      const blob = await adminApi.downloadCertificatesCsv();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'energy-academy-certificates.csv';
      a.click();
      URL.revokeObjectURL(url);
    } catch {
      setError(copy.certsCsvError);
    }
  };

  const handleToggleTicket = async (t: AdminSupportTicketRow) => {
    const nextStatus = t.status === 'open' ? 'resolved' : 'open';
    try {
      await adminApi.updateSupportTicket(t.id, nextStatus);
      setActionMsg(nextStatus === 'resolved' ? copy.ticketResolvedMsg : copy.ticketReopenedMsg);
      await loadAll();
    } catch {
      setError(copy.ticketError);
    }
  };

  const handleExportCsv = async () => {
    try {
      const blob = await adminApi.downloadUsersCsv();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'energy-academy-users.csv';
      a.click();
      URL.revokeObjectURL(url);
    } catch {
      setError(copy.csvExportError);
    }
  };

  const handleOpenSamplePdf = async (
    module_type: AdminCertificateModule,
    tier: AdminCertificateTier
  ) => {
    try {
      const blob = await adminApi.fetchCertificatePreviewBlob({
        module_type,
        tier,
        format: 'pdf',
      });
      const url = URL.createObjectURL(blob);
      window.open(url, '_blank', 'noopener,noreferrer');
      window.setTimeout(() => URL.revokeObjectURL(url), 60_000);
    } catch {
      setError(certCopy.previewPdfError);
    }
  };

  const handleIssueCertificate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!issueUserId || issuing) return;
    setIssuing(true);
    setError(null);
    try {
      const res = await adminApi.issueCertificate({
        user_id: issueUserId,
        module_type: issueModule,
        score_pct: issueScore,
      });
      setActionMsg(certCopy.issueSuccess(res.certificate.serial_number));
      setIssueModalOpen(false);
      await loadCertificates();
    } catch (err) {
      setError(extractApiError(err, copy.certStatusError));
    } finally {
      setIssuing(false);
    }
  };

  return (
    <div className="space-y-6 pb-10">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90 sm:p-6">
        <div className="min-w-0 flex-1">
          <div className="inline-flex items-center gap-2 rounded-full border border-amber-500/30 bg-amber-500/10 px-3 py-1 text-xs font-semibold text-amber-700 dark:text-amber-400">
            <ShieldCheck className="h-3.5 w-3.5" />
            {copy.badge}
          </div>
          <h1 className="mt-2 text-xl font-extrabold tracking-tight text-slate-900 dark:text-white sm:text-2xl">
            {copy.pageTitle}
          </h1>
          <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">{copy.pageSubtitle}</p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => void loadAll()}
            className="inline-flex items-center gap-2 rounded-xl border border-slate-300 bg-white px-4 py-2 text-sm font-medium text-slate-700 transition hover:bg-slate-100 dark:border-slate-700 dark:bg-slate-800/80 dark:text-slate-100 dark:hover:bg-slate-700"
          >
            <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
            {copy.refreshBtn}
          </button>
          <button
            type="button"
            onClick={() => void handleExportCsv()}
            className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-4 py-2 text-sm font-semibold text-slate-950 shadow-sm transition hover:bg-amber-400"
          >
            <Download className="h-4 w-4" />
            {copy.exportCsvBtn}
          </button>
        </div>
      </div>

      {/* Primary Founder Panel Tabs */}
      <div className="flex flex-wrap items-center gap-2 border-b border-slate-200 pb-3 dark:border-slate-800">
        <button
          type="button"
          onClick={() => setActiveTab('overview')}
          className={`inline-flex items-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition ${
            activeTab === 'overview'
              ? 'bg-slate-900 text-white shadow-sm dark:bg-amber-500 dark:text-slate-950'
              : 'border border-slate-200 bg-white text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-slate-900/80 dark:text-slate-300 dark:hover:bg-slate-800'
          }`}
        >
          <LayoutDashboard className="h-4 w-4" />
          {certCopy.tabOverview}
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('certificates')}
          className={`inline-flex items-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition ${
            activeTab === 'certificates'
              ? 'bg-slate-900 text-white shadow-sm dark:bg-amber-500 dark:text-slate-950'
              : 'border border-slate-200 bg-white text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-slate-900/80 dark:text-slate-300 dark:hover:bg-slate-800'
          }`}
        >
          <Award className="h-4 w-4" />
          {certCopy.tabCertificates}
          <span className="rounded-full bg-amber-500/20 px-2 py-0.5 font-mono text-xs text-amber-700 dark:text-amber-300">
            {certKpi?.total_issued ?? certs.length}
          </span>
        </button>
      </div>

      {error && (
        <div className="rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-700 dark:text-rose-300">
          {error}
        </div>
      )}
      {actionMsg && (
        <div className="rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-sm text-emerald-700 dark:text-emerald-300">
          {actionMsg}
        </div>
      )}

      {activeTab === 'overview' && (
        <>

      {/* KPI Grid */}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
            <span>{copy.kpiTotalUsers}</span>
            <Users className="h-4 w-4 text-sky-600 dark:text-sky-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold text-slate-900 tabular-nums dark:text-white">
            {overview?.total_users ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {copy.kpiStudents}: {overview?.students_count ?? 0} · {copy.kpiEngineers}:{' '}
            {overview?.engineers_count ?? 0}
          </div>
        </div>

        <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
            <span>{copy.kpiOnlineNow}</span>
            <Activity className="h-4 w-4 text-emerald-600 dark:text-emerald-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold text-emerald-600 tabular-nums dark:text-emerald-400">
            {overview?.online_now_count ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {copy.kpiActive24h}: {overview?.active_24h_count ?? 0} · {copy.kpiActive7d}:{' '}
            {overview?.active_7d_count ?? 0}
          </div>
        </div>

        <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
            <span>{copy.kpiInactive}</span>
            <UserX className="h-4 w-4 text-amber-600 dark:text-amber-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold text-amber-600 tabular-nums dark:text-amber-400">
            {overview?.inactive_users_count ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {copy.kpiDisabled}: {overview?.disabled_users_count ?? 0}
          </div>
        </div>

        <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
            <span>{copy.kpiActivity}</span>
            <CheckCircle2 className="h-4 w-4 text-violet-600 dark:text-violet-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold text-slate-900 tabular-nums dark:text-white">
            {overview?.total_lessons_completed ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {copy.kpiLabs}: {overview?.total_lab_sessions ?? 0} · {copy.kpiCalcs}:{' '}
            {overview?.total_calculations ?? 0}
          </div>
        </div>
      </div>

      {/* Course Pass/Fail Breakdown */}
      {overview && overview.course_stats.length > 0 && (
        <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <h2 className="mb-3 text-base font-bold text-slate-900 dark:text-white">
            {copy.courseStatsTitle}
          </h2>
          <div className="grid grid-cols-1 gap-3 md:grid-cols-2 xl:grid-cols-4">
            {overview.course_stats.map((c) => (
              <div
                key={c.course_slug}
                className="rounded-xl border border-slate-200 bg-slate-50/80 p-4 dark:border-slate-800 dark:bg-slate-950/60"
              >
                <div className="text-xs font-semibold uppercase tracking-wider text-amber-700 dark:text-amber-400">
                  {c.module_type}
                </div>
                <div className="mt-1 line-clamp-2 text-sm font-semibold text-slate-900 dark:text-white">
                  {c.title_uz}
                </div>
                <div className="mt-3 flex items-center justify-between text-xs text-slate-600 tabular-nums dark:text-slate-400">
                  <span>
                    {copy.courseStarted}: {c.users_started}
                  </span>
                  <span className="font-semibold text-emerald-700 dark:text-emerald-400">
                    {copy.coursePassed}: {c.users_passed}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* User Database Table */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <h2 className="text-base font-bold text-slate-900 dark:text-white">
            {copy.usersTitle} ({users.length})
          </h2>
          <div className="flex flex-wrap items-center gap-2">
            <div className="relative">
              <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder={copy.searchPlaceholder}
                className="rounded-xl border border-slate-300 bg-white py-2 pl-9 pr-3 text-sm text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              />
            </div>
            <select
              value={statusFilter}
              onChange={(e) =>
                setStatusFilter(e.target.value as 'all' | 'online' | 'active' | 'inactive')
              }
              className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              <option value="all">{copy.filterAll}</option>
              <option value="online">{copy.filterOnline}</option>
              <option value="active">{copy.filterActive}</option>
              <option value="inactive">{copy.filterInactive}</option>
            </select>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead>
              <tr className="border-b border-slate-200 text-xs uppercase text-slate-500 dark:border-slate-800 dark:text-slate-400">
                <th className="py-2.5 pr-4">{copy.colLogin}</th>
                <th className="py-2.5 pr-4">{copy.colFullName}</th>
                <th className="py-2.5 pr-4">{copy.colActivity}</th>
                <th className="py-2.5 pr-4">{copy.colLogins}</th>
                <th className="py-2.5 pr-4">{copy.colLessonsCourses}</th>
                <th className="py-2.5 pr-4">{copy.colLabsCalcs}</th>
                <th className="py-2.5 text-right">{copy.colActions}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200/70 dark:divide-slate-800/70">
              {users.map((u) => (
                <tr key={u.id} className="hover:bg-slate-50 dark:hover:bg-slate-800/30">
                  <td className="py-3 pr-4 font-mono text-xs font-semibold text-amber-700 dark:text-amber-300">
                    @{u.username}
                  </td>
                  <td className="py-3 pr-4">
                    <div className="font-medium text-slate-900 dark:text-white">{u.full_name}</div>
                    <div className="text-xs text-slate-500 dark:text-slate-400">{u.role}</div>
                  </td>
                  <td className="py-3 pr-4">
                    <span
                      className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-xs font-medium ${
                        u.activity_status === 'online'
                          ? 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-400'
                          : u.activity_status === 'active'
                            ? 'bg-sky-500/15 text-sky-700 dark:text-sky-400'
                            : 'bg-slate-200/80 text-slate-600 dark:bg-slate-700/60 dark:text-slate-400'
                      }`}
                    >
                      <span
                        className={`h-1.5 w-1.5 rounded-full ${
                          u.activity_status === 'online'
                            ? 'bg-emerald-500 dark:bg-emerald-400'
                            : u.activity_status === 'active'
                              ? 'bg-sky-500 dark:bg-sky-400'
                              : 'bg-slate-400'
                        }`}
                      />
                      {u.activity_status === 'online'
                        ? copy.statusOnline
                        : u.activity_status === 'active'
                          ? copy.statusActive
                          : copy.statusInactive}
                    </span>
                  </td>
                  <td className="py-3 pr-4 text-slate-700 tabular-nums dark:text-slate-300">
                    {u.login_count}
                  </td>
                  <td className="py-3 pr-4 text-slate-700 tabular-nums dark:text-slate-300">
                    {u.lessons_completed} {copy.lessonsUnit} · {u.courses_passed} {copy.coursesUnit}
                  </td>
                  <td className="py-3 pr-4 text-slate-700 tabular-nums dark:text-slate-300">
                    {u.lab_sessions_count} {copy.labsUnit} · {u.calculations_count} {copy.calcsUnit}
                  </td>
                  <td className="py-3 text-right">
                    <div className="inline-flex items-center gap-2">
                      <button
                        type="button"
                        onClick={() => {
                          setEditNameTarget(u);
                          setEditedFullName(u.full_name);
                        }}
                        title={copy.editNameTooltip}
                        className="rounded-lg border border-slate-300 p-1.5 text-slate-600 hover:border-sky-500 hover:text-sky-600 dark:border-slate-700 dark:text-slate-300 dark:hover:text-sky-400"
                      >
                        <Edit3 className="h-3.5 w-3.5" />
                      </button>
                      <button
                        type="button"
                        onClick={() => setResetTarget(u)}
                        title={copy.resetPasswordTooltip}
                        className="rounded-lg border border-slate-300 p-1.5 text-slate-600 hover:border-amber-500 hover:text-amber-600 dark:border-slate-700 dark:text-slate-300 dark:hover:text-amber-400"
                      >
                        <KeyRound className="h-3.5 w-3.5" />
                      </button>
                      <button
                        type="button"
                        onClick={() => void handleToggleStatus(u)}
                        className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-1 text-xs font-medium ${
                          u.is_active
                            ? 'border border-rose-500/40 text-rose-700 hover:bg-rose-500/10 dark:text-rose-300'
                            : 'border border-emerald-500/40 text-emerald-700 hover:bg-emerald-500/10 dark:text-emerald-300'
                        }`}
                      >
                        <UserCheck className="h-3.5 w-3.5" />
                        {u.is_active ? copy.blockBtn : copy.activateBtn}
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
              {users.length === 0 && (
                <tr>
                  <td colSpan={7} className="py-8 text-center text-sm text-slate-500 dark:text-slate-400">
                    {copy.noUsers}
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {/* Academy Textbooks Catalog */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <h2 className="inline-flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
            <BookOpen className="h-4 w-4 text-amber-600 dark:text-amber-400" />
            {copy.booksTitle} ({books.length})
          </h2>
          <span className="text-xs text-slate-500 dark:text-slate-400">
            {copy.booksDownloaded}: {overview?.open_books_downloaded ?? 0} /{' '}
            {overview?.open_books_total ?? books.length}
          </span>
        </div>
        <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
          {books.map((b) => (
            <div
              key={b.id}
              className="flex items-start justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 dark:border-slate-800 dark:bg-slate-950/60"
            >
              <div>
                <span className="text-[11px] font-semibold uppercase text-cyan-700 dark:text-cyan-400">
                  {b.domain} · {b.license}
                </span>
                <div className="mt-0.5 text-sm font-semibold text-slate-900 dark:text-white">
                  {b.title}
                </div>
                <p className="mt-1 text-xs text-slate-600 dark:text-slate-400">{b.summary_uz}</p>
              </div>
              <a
                href={b.url}
                target="_blank"
                rel="noopener noreferrer"
                className="shrink-0 rounded-lg border border-amber-500/40 bg-amber-500/10 px-2.5 py-1 text-xs font-semibold text-amber-700 hover:bg-amber-500/20 dark:text-amber-300"
              >
                PDF
              </a>
            </div>
          ))}
        </div>
      </div>

      {/* Support Tickets */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="mb-3 flex items-center justify-between">
          <h2 className="inline-flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
            <MessageSquare className="h-4 w-4 text-sky-600 dark:text-sky-400" />
            {copy.ticketsTitle} ({tickets.length})
          </h2>
        </div>
        <div className="space-y-2.5">
          {tickets.map((t) => (
            <div
              key={t.id}
              className="flex flex-wrap items-start justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50/80 p-3.5 text-xs dark:border-slate-800 dark:bg-slate-950/60"
            >
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <span className="font-mono font-semibold text-amber-700 dark:text-amber-300">
                    {t.username ? `@${t.username}` : copy.guestLabel}
                  </span>
                  <span className="rounded bg-slate-200 px-1.5 py-0.5 text-[10px] uppercase text-slate-700 dark:bg-slate-800 dark:text-slate-300">
                    {t.category}
                  </span>
                  {t.contact_info && (
                    <span className="text-slate-600 dark:text-slate-400">
                      {copy.contactLabel}: {t.contact_info}
                    </span>
                  )}
                </div>
                <p className="mt-1.5 text-slate-800 dark:text-slate-200">{t.message}</p>
              </div>
              <button
                type="button"
                onClick={() => void handleToggleTicket(t)}
                className={`rounded-lg border px-3 py-1.5 text-xs font-semibold ${
                  t.status === 'open'
                    ? 'border-emerald-500/40 text-emerald-700 hover:bg-emerald-500/15 dark:text-emerald-300'
                    : 'border-slate-300 text-slate-600 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-400 dark:hover:bg-slate-800'
                }`}
              >
                {t.status === 'open' ? copy.resolveBtn : copy.reopenBtn}
              </button>
            </div>
          ))}
          {tickets.length === 0 && (
            <p className="py-4 text-center text-xs text-slate-500 dark:text-slate-400">
              {copy.noTickets}
            </p>
          )}
        </div>
      </div>
        </>
      )}

      {/* ================================================================= */}
      {/* FOUNDER CERTIFICATES HUB TAB                                      */}
      {/* ================================================================= */}
      {activeTab === 'certificates' && (
        <div className="space-y-6">
          {/* A) Certificates KPI Row */}
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
            <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
              <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
                <span>{certCopy.kpiTotalIssued}</span>
                <Award className="h-4 w-4 text-sky-600 dark:text-sky-400" />
              </div>
              <div className="mt-2 text-3xl font-extrabold text-slate-900 tabular-nums dark:text-white">
                {certKpi?.total_issued ?? 0}
              </div>
              <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                {certCopy.kpiRevokedSub}: {certKpi?.revoked_count ?? 0}
              </div>
            </div>

            <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
              <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
                <span>{certCopy.kpiDistinction}</span>
                <Sparkles className="h-4 w-4 text-amber-600 dark:text-amber-400" />
              </div>
              <div className="mt-2 text-3xl font-extrabold text-amber-600 tabular-nums dark:text-amber-400">
                {certKpi?.distinction_count ?? 0}
              </div>
              <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">≥ 90%</div>
            </div>

            <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
              <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
                <span>{certCopy.kpiMaster}</span>
                <Crown className="h-4 w-4 text-violet-600 dark:text-violet-400" />
              </div>
              <div className="mt-2 text-3xl font-extrabold text-violet-600 tabular-nums dark:text-violet-400">
                {certKpi?.master_count ?? 0}
              </div>
              <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">4 / 4</div>
            </div>

            <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
              <div className="flex items-center justify-between text-xs font-medium text-slate-600 dark:text-slate-400">
                <span>{certCopy.kpiTopModule}</span>
                <TrendingUp className="h-4 w-4 text-emerald-600 dark:text-emerald-400" />
              </div>
              <div className="mt-2 truncate text-lg font-extrabold text-emerald-700 dark:text-emerald-400">
                {certKpi?.top_module
                  ? certCopy.modules[certKpi.top_module as AdminCertificateModule] ??
                    certKpi.top_module
                  : '—'}
              </div>
              <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                {certKpi?.top_module ? certKpi.top_module.toUpperCase() : '—'}
              </div>
            </div>
          </div>

          {/* B) 5-Card Live Template Showcase */}
          <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
            <div className="mb-4">
              <h2 className="flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
                <Sparkles className="h-4 w-4 text-amber-600 dark:text-amber-400" />
                {certCopy.showcaseTitle}
              </h2>
              <p className="mt-0.5 text-xs text-slate-600 dark:text-slate-400">
                {certCopy.showcaseSubtitle}
              </p>
            </div>

            <div className="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-3">
              {SHOWCASE_DOMAINS.map((mod) => {
                const selectedTier = domainTiers[mod] ?? 'standard';
                const imgKey = `${mod}:${selectedTier}`;
                const imgUrl = previewUrls[imgKey];
                const title = certCopy.modules[mod];
                return (
                  <div
                    key={mod}
                    className="flex flex-col overflow-hidden rounded-xl border border-slate-200 bg-slate-50/90 dark:border-slate-800 dark:bg-slate-950/60"
                  >
                    <button
                      type="button"
                      disabled={!imgUrl}
                      onClick={() =>
                        imgUrl &&
                        setLightboxPreview({
                          module_type: mod,
                          tier: selectedTier,
                          title: `${title} — ${
                            selectedTier === 'distinction'
                              ? certCopy.tierDistinction
                              : certCopy.tierStandard
                          }`,
                          imgUrl,
                        })
                      }
                      className="group relative aspect-[1.414/1] w-full overflow-hidden bg-slate-200/80 dark:bg-slate-900"
                    >
                      {imgUrl ? (
                        <>
                          <img
                            src={imgUrl}
                            alt={title}
                            className="h-full w-full object-cover transition-transform duration-300 group-hover:scale-[1.03]"
                          />
                          <span className="absolute right-2.5 bottom-2.5 inline-flex items-center gap-1 rounded-md bg-slate-950/80 px-2 py-1 text-[11px] font-medium text-white opacity-0 backdrop-blur-xs transition-opacity group-hover:opacity-100">
                            <ZoomIn className="h-3.5 w-3.5" />
                            {certCopy.previewZoomHint}
                          </span>
                        </>
                      ) : (
                        <div className="flex h-full items-center justify-center text-xs text-slate-500 dark:text-slate-400">
                          {certCopy.previewLoading}
                        </div>
                      )}
                    </button>

                    <div className="flex flex-1 flex-col justify-between gap-3 p-3.5">
                      <div className="flex items-center justify-between gap-2">
                        <h3 className="truncate text-sm font-bold text-slate-900 dark:text-white">
                          {title}
                        </h3>
                        <span className="shrink-0 rounded bg-slate-200 px-1.5 py-0.5 font-mono text-[10px] font-semibold uppercase text-slate-700 dark:bg-slate-800 dark:text-slate-300">
                          {mod}
                        </span>
                      </div>

                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="inline-flex rounded-lg border border-slate-300 bg-white p-0.5 dark:border-slate-700 dark:bg-slate-900">
                          <button
                            type="button"
                            onClick={() =>
                              setDomainTiers((prev) => ({ ...prev, [mod]: 'standard' }))
                            }
                            className={`rounded-md px-2.5 py-1 text-[11px] font-semibold transition ${
                              selectedTier === 'standard'
                                ? 'bg-sky-600 text-white'
                                : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white'
                            }`}
                          >
                            {certCopy.tierStandard}
                          </button>
                          <button
                            type="button"
                            onClick={() =>
                              setDomainTiers((prev) => ({ ...prev, [mod]: 'distinction' }))
                            }
                            className={`rounded-md px-2.5 py-1 text-[11px] font-semibold transition ${
                              selectedTier === 'distinction'
                                ? 'bg-amber-500 text-slate-950'
                                : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white'
                            }`}
                          >
                            {certCopy.tierDistinction}
                          </button>
                        </div>

                        <button
                          type="button"
                          onClick={() => void handleOpenSamplePdf(mod, selectedTier)}
                          className="inline-flex items-center gap-1 rounded-lg border border-sky-500/40 bg-sky-500/10 px-2.5 py-1 text-[11px] font-semibold text-sky-700 transition hover:bg-sky-500/20 dark:text-sky-300"
                        >
                          <FileText className="h-3.5 w-3.5" />
                          {certCopy.samplePdfBtn}
                        </button>
                      </div>
                    </div>
                  </div>
                );
              })}

              {/* 5th Master Certificate Showcase Card */}
              {(() => {
                const masterUrl = previewUrls['master:master'];
                const masterTitle = certCopy.modules.master;
                return (
                  <div className="flex flex-col overflow-hidden rounded-xl border-2 border-amber-500/50 bg-gradient-to-b from-amber-50/70 to-slate-50 dark:from-amber-950/25 dark:to-slate-950/80">
                    <button
                      type="button"
                      disabled={!masterUrl}
                      onClick={() =>
                        masterUrl &&
                        setLightboxPreview({
                          module_type: 'master',
                          tier: 'master',
                          title: masterTitle,
                          imgUrl: masterUrl,
                        })
                      }
                      className="group relative aspect-[1.414/1] w-full overflow-hidden bg-slate-900"
                    >
                      {masterUrl ? (
                        <>
                          <img
                            src={masterUrl}
                            alt={masterTitle}
                            className="h-full w-full object-cover transition-transform duration-300 group-hover:scale-[1.03]"
                          />
                          <span className="absolute right-2.5 bottom-2.5 inline-flex items-center gap-1 rounded-md bg-slate-950/80 px-2 py-1 text-[11px] font-medium text-white opacity-0 backdrop-blur-xs transition-opacity group-hover:opacity-100">
                            <ZoomIn className="h-3.5 w-3.5" />
                            {certCopy.previewZoomHint}
                          </span>
                        </>
                      ) : (
                        <div className="flex h-full items-center justify-center text-xs text-slate-300">
                          {certCopy.previewLoading}
                        </div>
                      )}
                    </button>

                    <div className="flex flex-1 flex-col justify-between gap-3 p-3.5">
                      <div className="flex items-center justify-between gap-2">
                        <h3 className="flex items-center gap-1.5 truncate text-sm font-bold text-slate-900 dark:text-amber-300">
                          <Crown className="h-4 w-4 shrink-0 text-amber-500" />
                          <span className="truncate">{masterTitle}</span>
                        </h3>
                        <span className="shrink-0 rounded bg-amber-500/20 px-1.5 py-0.5 font-mono text-[10px] font-semibold uppercase text-amber-700 dark:text-amber-300">
                          MASTER
                        </span>
                      </div>

                      <div className="flex items-center justify-between gap-2">
                        <span className="rounded-md bg-amber-500/15 px-2.5 py-1 text-[11px] font-semibold text-amber-800 dark:text-amber-300">
                          {certCopy.tierMaster} • 98%
                        </span>
                        <button
                          type="button"
                          onClick={() => void handleOpenSamplePdf('master', 'master')}
                          className="inline-flex items-center gap-1 rounded-lg border border-amber-500/50 bg-amber-500/15 px-2.5 py-1 text-[11px] font-semibold text-amber-800 transition hover:bg-amber-500/25 dark:text-amber-300"
                        >
                          <FileText className="h-3.5 w-3.5" />
                          {certCopy.samplePdfBtn}
                        </button>
                      </div>
                    </div>
                  </div>
                );
              })()}
            </div>
          </div>

          {/* C) Issued Certificates Registry */}
          <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
            <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
              <h2 className="inline-flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
                <Award className="h-4 w-4 text-amber-600 dark:text-amber-400" />
                {copy.certsTitle} ({certs.length})
              </h2>
              <div className="flex flex-wrap items-center gap-2">
                <button
                  type="button"
                  onClick={() => {
                    setIssueUserId(users[0]?.id ?? '');
                    setIssueModule('thermal');
                    setIssueScore(88);
                    setIssueModalOpen(true);
                  }}
                  className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-600 px-3.5 py-2 text-xs font-semibold text-white shadow-sm transition hover:bg-emerald-500"
                >
                  <Plus className="h-3.5 w-3.5" />
                  {certCopy.issueManualBtn}
                </button>
                <button
                  type="button"
                  onClick={() => void handleExportCertsCsv()}
                  className="inline-flex items-center gap-1.5 rounded-xl border border-amber-500/40 bg-amber-500/10 px-3.5 py-2 text-xs font-semibold text-amber-700 transition hover:bg-amber-500/20 dark:text-amber-300"
                >
                  <Download className="h-3.5 w-3.5" />
                  {copy.certsCsvBtn}
                </button>
              </div>
            </div>

            {/* Search & Filters */}
            <div className="mb-4 grid grid-cols-1 gap-2.5 sm:grid-cols-2 lg:grid-cols-4">
              <div className="relative">
                <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
                <input
                  type="text"
                  value={certSearch}
                  onChange={(e) => setCertSearch(e.target.value)}
                  placeholder={certCopy.registrySearchPlaceholder}
                  className="w-full rounded-xl border border-slate-300 bg-white py-2 pl-9 pr-3 text-xs text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                />
              </div>
              <select
                value={certModuleFilter}
                onChange={(e) => setCertModuleFilter(e.target.value)}
                className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-xs text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              >
                <option value="all">{certCopy.filterAllModules}</option>
                <option value="thermal">{certCopy.modules.thermal}</option>
                <option value="solar">{certCopy.modules.solar}</option>
                <option value="electrical">{certCopy.modules.electrical}</option>
                <option value="audit">{certCopy.modules.audit}</option>
                <option value="master">{certCopy.modules.master}</option>
              </select>
              <select
                value={certTierFilter}
                onChange={(e) =>
                  setCertTierFilter(
                    e.target.value as 'all' | 'standard' | 'distinction' | 'master'
                  )
                }
                className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-xs text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              >
                <option value="all">{certCopy.filterAllTiers}</option>
                <option value="standard">{certCopy.tierStandard}</option>
                <option value="distinction">{certCopy.tierDistinction}</option>
                <option value="master">{certCopy.tierMaster}</option>
              </select>
              <select
                value={certStatusFilter}
                onChange={(e) =>
                  setCertStatusFilter(e.target.value as 'all' | 'valid' | 'revoked')
                }
                className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-xs text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              >
                <option value="all">{certCopy.filterAllStatus}</option>
                <option value="valid">{copy.certValid}</option>
                <option value="revoked">{copy.certRevoked}</option>
              </select>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead className="border-b border-slate-200 text-slate-500 dark:border-slate-800 dark:text-slate-400">
                  <tr>
                    <th className="py-2 pr-3">{copy.colSerial}</th>
                    <th className="py-2 pr-3">{copy.colRecipient}</th>
                    <th className="py-2 pr-3">{copy.colCourse}</th>
                    <th className="py-2 pr-3">{copy.colScore}</th>
                    <th className="py-2 pr-3">{copy.colStatus}</th>
                    <th className="py-2 pr-3">{certCopy.colDate}</th>
                    <th className="py-2 text-right">{copy.colCertAction}</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-200/70 dark:divide-slate-800/70">
                  {certs.map((c) => (
                    <tr key={c.id} className="hover:bg-slate-50 dark:hover:bg-slate-800/30">
                      <td className="py-2.5 pr-3 font-mono font-semibold text-sky-700 dark:text-sky-300">
                        {c.serial_number}
                      </td>
                      <td className="py-2.5 pr-3">
                        <div className="font-semibold text-slate-900 dark:text-white">
                          {c.recipient_name}
                        </div>
                        <div className="text-[11px] text-slate-500 dark:text-slate-400">
                          @{c.username}
                        </div>
                      </td>
                      <td className="py-2.5 pr-3 text-slate-700 dark:text-slate-300">
                        {c.course_title_uz}
                      </td>
                      <td className="py-2.5 pr-3 font-semibold text-emerald-700 tabular-nums dark:text-emerald-400">
                        {Math.round(c.score_pct)}%{' '}
                        {c.is_master ? (
                          <span className="ml-1 rounded bg-violet-500/15 px-1.5 py-0.5 text-[10px] font-semibold text-violet-700 dark:text-violet-300">
                            {certCopy.tierMaster}
                          </span>
                        ) : c.is_distinction ? (
                          <span className="ml-1 rounded bg-amber-500/15 px-1.5 py-0.5 text-[10px] font-semibold text-amber-700 dark:text-amber-300">
                            {certCopy.tierDistinction}
                          </span>
                        ) : null}
                      </td>
                      <td className="py-2.5 pr-3">
                        <span
                          className={`rounded-full px-2 py-0.5 text-[11px] font-semibold ${
                            c.status === 'valid'
                              ? 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300'
                              : 'bg-rose-500/15 text-rose-700 dark:text-rose-300'
                          }`}
                        >
                          {c.status === 'valid' ? copy.certValid : copy.certRevoked}
                        </span>
                      </td>
                      <td className="py-2.5 pr-3 font-mono text-[11px] text-slate-500 dark:text-slate-400">
                        {new Date(c.issued_at).toLocaleDateString()}
                      </td>
                      <td className="py-2.5 text-right">
                        <div className="inline-flex flex-wrap items-center justify-end gap-1.5">
                          <a
                            href={resolveCertificatePdfUrl(c.serial_number)}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1 rounded-lg border border-sky-500/40 px-2.5 py-1 text-[11px] font-semibold text-sky-700 hover:bg-sky-500/15 dark:text-sky-300"
                          >
                            <FileText className="h-3 w-3" />
                            PDF
                          </a>
                          <Link
                            to={`/verify/${c.serial_number}`}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1 rounded-lg border border-indigo-500/40 px-2.5 py-1 text-[11px] font-semibold text-indigo-700 hover:bg-indigo-500/15 dark:text-indigo-300"
                          >
                            <ExternalLink className="h-3 w-3" />
                            {certCopy.verifyBtn}
                          </Link>
                          <button
                            type="button"
                            onClick={() => void handleToggleCertStatus(c)}
                            className={`rounded-lg border px-2.5 py-1 text-[11px] font-semibold ${
                              c.status === 'valid'
                                ? 'border-rose-500/40 text-rose-700 hover:bg-rose-500/15 dark:text-rose-300'
                                : 'border-emerald-500/40 text-emerald-700 hover:bg-emerald-500/15 dark:text-emerald-300'
                            }`}
                          >
                            {c.status === 'valid' ? copy.revokeBtn : copy.restoreBtn}
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                  {certs.length === 0 && (
                    <tr>
                      <td colSpan={7} className="py-8 text-center text-slate-500 dark:text-slate-400">
                        {copy.noCerts}
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* Certificate Sample Lightbox Modal */}
      {lightboxPreview && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/90 p-4 backdrop-blur-md sm:p-6"
          onClick={() => setLightboxPreview(null)}
          role="dialog"
          aria-modal="true"
          aria-label={lightboxPreview.title}
        >
          <div
            className="relative flex max-h-[94vh] w-full max-w-5xl flex-col overflow-hidden rounded-2xl border border-slate-700 bg-slate-900 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between gap-3 border-b border-slate-800 px-4 py-3 sm:px-5">
              <h3 className="truncate text-sm font-bold text-white sm:text-base">
                {lightboxPreview.title}
              </h3>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() =>
                    void handleOpenSamplePdf(lightboxPreview.module_type, lightboxPreview.tier)
                  }
                  className="inline-flex items-center gap-1.5 rounded-lg bg-amber-500 px-3 py-1.5 text-xs font-semibold text-slate-950 hover:bg-amber-400"
                >
                  <FileText className="h-3.5 w-3.5" />
                  {certCopy.samplePdfBtn}
                </button>
                <button
                  type="button"
                  onClick={() => setLightboxPreview(null)}
                  className="rounded-lg border border-slate-700 bg-slate-800 p-1.5 text-slate-300 hover:text-white"
                >
                  <X className="h-4 w-4" />
                </button>
              </div>
            </div>
            <div className="flex items-center justify-center bg-slate-950 p-3 sm:p-6">
              <img
                src={lightboxPreview.imgUrl}
                alt={lightboxPreview.title}
                className="max-h-[78vh] w-auto max-w-full rounded-lg object-contain shadow-xl"
              />
            </div>
          </div>
        </div>
      )}

      {/* Manual Certificate Issue Modal */}
      {issueModalOpen && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm"
          onClick={() => setIssueModalOpen(false)}
          role="dialog"
          aria-modal="true"
        >
          <form
            onSubmit={(e) => void handleIssueCertificate(e)}
            onClick={(e) => e.stopPropagation()}
            className="eea-glass-card w-full max-w-md rounded-2xl border border-slate-200 bg-white p-6 shadow-xl dark:border-slate-800 dark:bg-slate-900"
          >
            <div className="flex items-start justify-between gap-2">
              <div>
                <h3 className="text-lg font-bold text-slate-900 dark:text-white">
                  {certCopy.issueModalTitle}
                </h3>
                <p className="mt-1 text-xs text-slate-600 dark:text-slate-400">
                  {certCopy.issueModalDesc}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setIssueModalOpen(false)}
                className="rounded-lg p-1 text-slate-400 hover:text-slate-700 dark:hover:text-white"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <div className="mt-4 space-y-3.5">
              <div>
                <label className="mb-1 block text-xs font-semibold text-slate-700 dark:text-slate-300">
                  {certCopy.selectUserLabel}
                </label>
                <select
                  required
                  value={issueUserId}
                  onChange={(e) => setIssueUserId(e.target.value)}
                  className="w-full rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 outline-none focus:border-emerald-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                >
                  {users.map((u) => (
                    <option key={u.id} value={u.id}>
                      {u.full_name} (@{u.username})
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="mb-1 block text-xs font-semibold text-slate-700 dark:text-slate-300">
                  {certCopy.selectModuleLabel}
                </label>
                <select
                  value={issueModule}
                  onChange={(e) => setIssueModule(e.target.value as AdminCertificateModule)}
                  className="w-full rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 outline-none focus:border-emerald-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                >
                  <option value="thermal">{certCopy.modules.thermal}</option>
                  <option value="solar">{certCopy.modules.solar}</option>
                  <option value="electrical">{certCopy.modules.electrical}</option>
                  <option value="audit">{certCopy.modules.audit}</option>
                  <option value="master">{certCopy.modules.master}</option>
                </select>
              </div>

              <div>
                <div className="mb-1 flex items-center justify-between text-xs font-semibold text-slate-700 dark:text-slate-300">
                  <span>{certCopy.scoreLabel}</span>
                  <span className="font-mono text-emerald-600 dark:text-emerald-400">
                    {issueScore}% ·{' '}
                    {issueModule === 'master'
                      ? certCopy.tierMaster
                      : issueScore >= 90
                        ? certCopy.tierDistinction
                        : certCopy.tierStandard}
                  </span>
                </div>
                <input
                  type="number"
                  required
                  min={70}
                  max={100}
                  step={1}
                  value={issueScore}
                  onChange={(e) =>
                    setIssueScore(Math.max(70, Math.min(100, Number(e.target.value) || 70)))
                  }
                  className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2 text-sm text-slate-900 outline-none focus:border-emerald-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                />
              </div>
            </div>

            <div className="mt-5 flex justify-end gap-2">
              <button
                type="button"
                onClick={() => setIssueModalOpen(false)}
                className="rounded-xl border border-slate-300 px-4 py-2 text-sm text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
              >
                {copy.cancelBtn}
              </button>
              <button
                type="submit"
                disabled={issuing || !issueUserId}
                className="rounded-xl bg-emerald-600 px-4 py-2 text-sm font-semibold text-white hover:bg-emerald-500 disabled:opacity-60"
              >
                {issuing ? certCopy.issuingBtn : certCopy.issueSubmitBtn}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* Edit Official Full Name Modal */}
      {editNameTarget && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
          <form
            onSubmit={(e) => void handleSaveFullName(e)}
            className="eea-glass-card w-full max-w-md rounded-2xl border border-slate-200 bg-white p-6 shadow-xl dark:border-slate-800 dark:bg-slate-900"
          >
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">
              {copy.editNameModalTitle}: @{editNameTarget.username}
            </h3>
            <p className="mt-1 text-xs text-slate-600 dark:text-slate-400">
              {copy.editNameModalDesc}
            </p>
            <input
              type="text"
              required
              minLength={2}
              value={editedFullName}
              onChange={(e) => setEditedFullName(e.target.value)}
              placeholder={copy.fullNamePlaceholder}
              className="mt-4 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 outline-none focus:border-sky-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
            <div className="mt-4 flex justify-end gap-2">
              <button
                type="button"
                onClick={() => {
                  setEditNameTarget(null);
                  setEditedFullName('');
                }}
                className="rounded-xl border border-slate-300 px-4 py-2 text-sm text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
              >
                {copy.cancelBtn}
              </button>
              <button
                type="submit"
                className="rounded-xl bg-sky-500 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-sky-400"
              >
                {copy.saveBtn}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* Password Reset Modal */}
      {resetTarget && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
          <form
            onSubmit={(e) => void handleResetPassword(e)}
            className="eea-glass-card w-full max-w-md rounded-2xl border border-slate-200 bg-white p-6 shadow-xl dark:border-slate-800 dark:bg-slate-900"
          >
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">
              {copy.resetModalTitle}: @{resetTarget.username}
            </h3>
            <p className="mt-1 text-xs text-slate-600 dark:text-slate-400">{copy.resetModalDesc}</p>
            <input
              type="password"
              required
              minLength={6}
              value={newPassword}
              onChange={(e) => setNewPassword(e.target.value)}
              placeholder={copy.newPasswordPlaceholder}
              className="mt-4 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 outline-none focus:border-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
            <div className="mt-4 flex justify-end gap-2">
              <button
                type="button"
                onClick={() => {
                  setResetTarget(null);
                  setNewPassword('');
                }}
                className="rounded-xl border border-slate-300 px-4 py-2 text-sm text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
              >
                {copy.cancelBtn}
              </button>
              <button
                type="submit"
                className="rounded-xl bg-amber-500 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-amber-400"
              >
                {copy.saveBtn}
              </button>
            </div>
          </form>
        </div>
      )}
    </div>
  );
};

export default AdminDashboardPage;
