import React, { useCallback, useEffect, useState } from 'react';
import {
  Activity,
  Award,
  BookOpen,
  CheckCircle2,
  Download,
  Edit3,
  KeyRound,
  MessageSquare,
  RefreshCw,
  Search,
  ShieldAlert,
  ShieldCheck,
  UserCheck,
  Users,
  UserX,
} from 'lucide-react';
import {
  adminApi,
  type AdminCertificateRow,
  type AdminOverviewResponse,
  type AdminSupportTicketRow,
  type AdminUserRow,
  type OpenBookEntry,
} from '../api/admin';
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

export const AdminDashboardPage: React.FC = () => {
  const { user } = useAuth();
  const { lang } = useI18n();
  const copy = ADMIN_I18N[lang];

  const [overview, setOverview] = useState<AdminOverviewResponse | null>(null);
  const [users, setUsers] = useState<AdminUserRow[]>([]);
  const [books, setBooks] = useState<OpenBookEntry[]>([]);
  const [certs, setCerts] = useState<AdminCertificateRow[]>([]);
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

  const loadAll = useCallback(async () => {
    if (user?.role !== 'admin') return;
    setLoading(true);
    setError(null);
    try {
      const [ov, usr, bk, crt, tkt] = await Promise.allSettled([
        adminApi.getOverview(),
        adminApi.listUsers({ q: search, status_filter: statusFilter }),
        adminApi.getOpenBooks(),
        adminApi.listCertificates(),
        adminApi.listSupportTickets(),
      ]);
      if (ov.status === 'fulfilled') setOverview(ov.value);
      if (usr.status === 'fulfilled') setUsers(usr.value.items);
      if (bk.status === 'fulfilled') setBooks(bk.value.items);
      if (crt.status === 'fulfilled') setCerts(crt.value.items);
      if (tkt.status === 'fulfilled') setTickets(tkt.value.items);
      if (ov.status === 'rejected' && usr.status === 'rejected') {
        setError(copy.loadError);
      }
    } finally {
      setLoading(false);
    }
  }, [user?.role, search, statusFilter, copy.loadError]);

  useEffect(() => {
    const timer = window.setTimeout(() => {
      void loadAll();
    }, 250);
    return () => window.clearTimeout(timer);
  }, [loadAll]);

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

      {/* Issued Certificates Registry */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <h2 className="inline-flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
            <Award className="h-4 w-4 text-amber-600 dark:text-amber-400" />
            {copy.certsTitle} ({certs.length})
          </h2>
          <button
            type="button"
            onClick={() => void handleExportCertsCsv()}
            className="inline-flex items-center gap-1.5 rounded-lg border border-amber-500/40 bg-amber-500/10 px-3 py-1.5 text-xs font-semibold text-amber-700 hover:bg-amber-500/20 dark:text-amber-300"
          >
            <Download className="h-3.5 w-3.5" />
            {copy.certsCsvBtn}
          </button>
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
                    {Math.round(c.score_pct)}% {c.is_distinction ? copy.distinctionLabel : ''}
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
                  <td className="py-2.5 text-right">
                    <div className="inline-flex items-center gap-2">
                      <a
                        href={resolveCertificatePdfUrl(c.serial_number)}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="rounded-lg border border-sky-500/40 px-2.5 py-1 text-[11px] font-semibold text-sky-700 hover:bg-sky-500/15 dark:text-sky-300"
                      >
                        PDF
                      </a>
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
                  <td colSpan={6} className="py-6 text-center text-slate-500 dark:text-slate-400">
                    {copy.noCerts}
                  </td>
                </tr>
              )}
            </tbody>
          </table>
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
