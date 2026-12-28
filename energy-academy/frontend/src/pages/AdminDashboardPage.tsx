import React, { useCallback, useEffect, useState } from 'react';
import {
  Activity,
  Award,
  BookOpen,
  Edit3,
  MessageSquare,
  CheckCircle2,
  Download,
  KeyRound,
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
  type AdminOverviewResponse,
  type AdminUserRow,
  type AdminCertificateRow,
  type AdminSupportTicketRow,
  type OpenBookEntry,
} from '../api/admin';
import { resolveCertificatePdfUrl } from '../api/certificates';
import { useAuth } from '../context/AuthContext';

export const AdminDashboardPage: React.FC = () => {
  const { user } = useAuth();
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
        setError("Analitika ma'lumotlarini yuklashda xatolik yuz berdi.");
      }
    } finally {
      setLoading(false);
    }
  }, [user?.role, search, statusFilter]);

  useEffect(() => {
    const timer = window.setTimeout(() => {
      void loadAll();
    }, 250);
    return () => window.clearTimeout(timer);
  }, [loadAll]);

  if (user?.role !== 'admin') {
    return (
      <div className="mx-auto max-w-xl py-16 text-center">
        <div className="eea-glass-card rounded-2xl p-8">
          <ShieldAlert className="mx-auto mb-4 h-12 w-12 text-rose-500" />
          <h1 className="text-xl font-bold">Kirish taqiqlangan (403)</h1>
          <p className="mt-2 text-sm text-slate-400">
            Ushbu Founder Analitika Paneli faqat Energy Academy asoschisi (admin) uchun ochiq.
          </p>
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
      setError("Foydalanuvchi holatini o'zgartirib bo'lmadi.");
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
      setError('Parolni yangilashda xatolik yuz berdi.');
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
      setError('Ism-familiyani yangilashda xatolik yuz berdi.');
    }
  };

  const handleToggleCertStatus = async (cert: AdminCertificateRow) => {
    const nextStatus = cert.status === 'valid' ? 'revoked' : 'valid';
    try {
      await adminApi.updateCertificateStatus(cert.id, nextStatus);
      setActionMsg(
        nextStatus === 'revoked'
          ? `${cert.serial_number} sertifikati bekor qilindi`
          : `${cert.serial_number} sertifikati tiklandi`
      );
      await loadAll();
    } catch {
      setError('Sertifikat holatini o‘zgartirib bo‘lmadi.');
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
      setError('Sertifikatlar CSV eksportida xatolik yuz berdi.');
    }
  };

  const handleToggleTicket = async (t: AdminSupportTicketRow) => {
    const nextStatus = t.status === 'open' ? 'resolved' : 'open';
    try {
      await adminApi.updateSupportTicket(t.id, nextStatus);
      setActionMsg(nextStatus === 'resolved' ? 'Murojaat yopildi' : 'Murojaat qayta ochildi');
      await loadAll();
    } catch {
      setError('Murojaat holatini yangilab bo‘lmadi.');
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
      setError('CSV eksportda xatolik yuz berdi.');
    }
  };

  return (
    <div className="space-y-6 pb-10">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 rounded-full border border-amber-500/30 bg-amber-500/10 px-3 py-1 text-xs font-semibold text-amber-400">
            <ShieldCheck className="h-3.5 w-3.5" />
            Founder Boshqaruv Paneli
          </div>
          <h1 className="mt-2 text-2xl font-extrabold tracking-tight">
            Energy Academy — Jonli Foydalanuvchilar va Baza Analitikasi
          </h1>
          <p className="text-sm text-slate-400">
            Faqat asoschi uchun yopiq nazorat: faol/nofaol foydalanuvchilar, kurs natijalari va sertifikatlar, murojaatlar va akademiya qo‘llanmalari bazasi.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => void loadAll()}
            className="inline-flex items-center gap-2 rounded-xl border border-slate-700 bg-slate-800/80 px-4 py-2 text-sm font-medium text-slate-100 transition hover:bg-slate-700"
          >
            <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
            Yangilash
          </button>
          <button
            type="button"
            onClick={() => void handleExportCsv()}
            className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-4 py-2 text-sm font-semibold text-slate-950 transition hover:bg-amber-400"
          >
            <Download className="h-4 w-4" />
            CSV Yuklab olish
          </button>
        </div>
      </div>

      {error && (
        <div className="rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-300">
          {error}
        </div>
      )}
      {actionMsg && (
        <div className="rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-sm text-emerald-300">
          {actionMsg}
        </div>
      )}

      {/* KPI Grid */}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <div className="eea-glass-card rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs font-medium text-slate-400">
            <span>Jami ro‘yxatdan o‘tganlar</span>
            <Users className="h-4 w-4 text-sky-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold tabular-nums">
            {overview?.total_users ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-400">
            Talaba: {overview?.students_count ?? 0} · Muhandis: {overview?.engineers_count ?? 0}
          </div>
        </div>

        <div className="eea-glass-card rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs font-medium text-slate-400">
            <span>Hozir onlayn (15 daqiqa)</span>
            <Activity className="h-4 w-4 text-emerald-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold text-emerald-400 tabular-nums">
            {overview?.online_now_count ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-400">
            24 soatda faol: {overview?.active_24h_count ?? 0} · 7 kunda: {overview?.active_7d_count ?? 0}
          </div>
        </div>

        <div className="eea-glass-card rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs font-medium text-slate-400">
            <span>Nofaol foydalanuvchilar (&gt;7 kun)</span>
            <UserX className="h-4 w-4 text-amber-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold text-amber-400 tabular-nums">
            {overview?.inactive_users_count ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-400">
            Bloklangan hisoblar: {overview?.disabled_users_count ?? 0}
          </div>
        </div>

        <div className="eea-glass-card rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs font-medium text-slate-400">
            <span>O‘quv va 3D Lab faolligi</span>
            <CheckCircle2 className="h-4 w-4 text-violet-400" />
          </div>
          <div className="mt-2 text-3xl font-extrabold tabular-nums">
            {overview?.total_lessons_completed ?? 0}
          </div>
          <div className="mt-1 text-xs text-slate-400">
            3D Lab: {overview?.total_lab_sessions ?? 0} · Hisoblar: {overview?.total_calculations ?? 0}
          </div>
        </div>
      </div>

      {/* Course Pass/Fail Breakdown */}
      {overview && overview.course_stats.length > 0 && (
        <div className="eea-glass-card rounded-2xl p-5">
          <h2 className="mb-3 text-base font-bold">4 ta kurs bo‘yicha o‘tganlar statistikasi</h2>
          <div className="grid grid-cols-1 gap-3 md:grid-cols-2 xl:grid-cols-4">
            {overview.course_stats.map((c) => (
              <div
                key={c.course_slug}
                className="rounded-xl border border-slate-800 bg-slate-900/60 p-4"
              >
                <div className="text-xs font-semibold uppercase tracking-wider text-amber-400">
                  {c.module_type}
                </div>
                <div className="mt-1 line-clamp-2 text-sm font-semibold">{c.title_uz}</div>
                <div className="mt-3 flex items-center justify-between text-xs text-slate-400 tabular-nums">
                  <span>Boshlagan: {c.users_started}</span>
                  <span className="font-semibold text-emerald-400">O‘tgan: {c.users_passed}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* User Database Table */}
      <div className="eea-glass-card rounded-2xl p-5">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <h2 className="text-base font-bold">Foydalanuvchilar bazasi ({users.length})</h2>
          <div className="flex flex-wrap items-center gap-2">
            <div className="relative">
              <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Login yoki ism qidirish..."
                className="rounded-xl border border-slate-700 bg-slate-900/80 py-2 pl-9 pr-3 text-sm outline-none focus:border-amber-500"
              />
            </div>
            <select
              value={statusFilter}
              onChange={(e) =>
                setStatusFilter(e.target.value as 'all' | 'online' | 'active' | 'inactive')
              }
              className="rounded-xl border border-slate-700 bg-slate-900/80 px-3 py-2 text-sm outline-none focus:border-amber-500"
            >
              <option value="all">Barcha holatlar</option>
              <option value="online">Onlayn (15 daq)</option>
              <option value="active">Faol (7 kun)</option>
              <option value="inactive">Nofaol (&gt;7 kun)</option>
            </select>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-xs uppercase text-slate-400">
                <th className="py-2.5 pr-4">Login</th>
                <th className="py-2.5 pr-4">F.I.O.</th>
                <th className="py-2.5 pr-4">Faollik</th>
                <th className="py-2.5 pr-4">Kirishlar</th>
                <th className="py-2.5 pr-4">Dars / Kurs</th>
                <th className="py-2.5 pr-4">3D Lab / Hisob</th>
                <th className="py-2.5 text-right">Boshqaruv</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {users.map((u) => (
                <tr key={u.id} className="hover:bg-slate-800/30">
                  <td className="py-3 pr-4 font-mono text-xs font-semibold text-amber-300">
                    @{u.username}
                  </td>
                  <td className="py-3 pr-4">
                    <div className="font-medium">{u.full_name}</div>
                    <div className="text-xs text-slate-400">{u.role}</div>
                  </td>
                  <td className="py-3 pr-4">
                    <span
                      className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-xs font-medium ${
                        u.activity_status === 'online'
                          ? 'bg-emerald-500/15 text-emerald-400'
                          : u.activity_status === 'active'
                            ? 'bg-sky-500/15 text-sky-400'
                            : 'bg-slate-700/60 text-slate-400'
                      }`}
                    >
                      <span
                        className={`h-1.5 w-1.5 rounded-full ${
                          u.activity_status === 'online'
                            ? 'bg-emerald-400'
                            : u.activity_status === 'active'
                              ? 'bg-sky-400'
                              : 'bg-slate-400'
                        }`}
                      />
                      {u.activity_status === 'online'
                        ? 'Onlayn'
                        : u.activity_status === 'active'
                          ? 'Faol'
                          : 'Nofaol'}
                    </span>
                  </td>
                  <td className="py-3 pr-4 tabular-nums">{u.login_count}</td>
                  <td className="py-3 pr-4 tabular-nums">
                    {u.lessons_completed} dars · {u.courses_passed} kurs
                  </td>
                  <td className="py-3 pr-4 tabular-nums">
                    {u.lab_sessions_count} lab · {u.calculations_count} hisob
                  </td>
                  <td className="py-3 text-right">
                    <div className="inline-flex items-center gap-2">
                      <button
                        type="button"
                        onClick={() => {
                          setEditNameTarget(u);
                          setEditedFullName(u.full_name);
                        }}
                        title="Rasmiy ism-familiyani tahrirlash"
                        className="rounded-lg border border-slate-700 p-1.5 text-slate-300 hover:border-sky-500 hover:text-sky-400"
                      >
                        <Edit3 className="h-3.5 w-3.5" />
                      </button>
                      <button
                        type="button"
                        onClick={() => setResetTarget(u)}
                        title="Parolni yangilash"
                        className="rounded-lg border border-slate-700 p-1.5 text-slate-300 hover:border-amber-500 hover:text-amber-400"
                      >
                        <KeyRound className="h-3.5 w-3.5" />
                      </button>
                      <button
                        type="button"
                        onClick={() => void handleToggleStatus(u)}
                        className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-1 text-xs font-medium ${
                          u.is_active
                            ? 'border border-rose-500/40 text-rose-300 hover:bg-rose-500/10'
                            : 'border border-emerald-500/40 text-emerald-300 hover:bg-emerald-500/10'
                        }`}
                      >
                        <UserCheck className="h-3.5 w-3.5" />
                        {u.is_active ? 'Bloklash' : 'Faollashtirish'}
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
              {users.length === 0 && (
                <tr>
                  <td colSpan={7} className="py-8 text-center text-sm text-slate-400">
                    Foydalanuvchilar topilmadi.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {/* 12 Open-Access Textbooks Catalog */}
      <div className="eea-glass-card rounded-2xl p-5">
        <div className="mb-3 flex items-center justify-between">
          <h2 className="inline-flex items-center gap-2 text-base font-bold">
            <BookOpen className="h-4 w-4 text-amber-400" />
            Akademiya Rasmiy O‘quv Qo‘llanmalari Bazasi ({books.length} ta)
          </h2>
          <span className="text-xs text-slate-400">
            Yuklangan: {overview?.open_books_downloaded ?? 0} / {overview?.open_books_total ?? books.length}
          </span>
        </div>
        <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
          {books.map((b) => (
            <div
              key={b.id}
              className="flex items-start justify-between gap-3 rounded-xl border border-slate-800 bg-slate-900/50 p-3.5"
            >
              <div>
                <span className="text-[11px] font-semibold uppercase text-cyan-400">
                  {b.domain} · {b.license}
                </span>
                <div className="mt-0.5 text-sm font-semibold">{b.title}</div>
                <p className="mt-1 text-xs text-slate-400">{b.summary_uz}</p>
              </div>
              <a
                href={b.url}
                target="_blank"
                rel="noopener noreferrer"
                className="shrink-0 rounded-lg border border-amber-500/40 bg-amber-500/10 px-2.5 py-1 text-xs font-semibold text-amber-300 hover:bg-amber-500/20"
              >
                PDF
              </a>
            </div>
          ))}
        </div>
      </div>


      {/* Issued Certificates Registry */}
      <div className="eea-glass-card rounded-2xl p-5">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <h2 className="inline-flex items-center gap-2 text-base font-bold">
            <Award className="h-4 w-4 text-amber-400" />
            Berilgan Sertifikatlar Reyestri ({certs.length} ta)
          </h2>
          <button
            type="button"
            onClick={() => void handleExportCertsCsv()}
            className="inline-flex items-center gap-1.5 rounded-lg border border-amber-500/40 bg-amber-500/10 px-3 py-1.5 text-xs font-semibold text-amber-300 hover:bg-amber-500/20"
          >
            <Download className="h-3.5 w-3.5" />
            Sertifikatlar CSV
          </button>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-800 text-slate-400">
              <tr>
                <th className="py-2 pr-3">Seriya</th>
                <th className="py-2 pr-3">Ishtirokchi</th>
                <th className="py-2 pr-3">Kurs</th>
                <th className="py-2 pr-3">Natija</th>
                <th className="py-2 pr-3">Holat</th>
                <th className="py-2 text-right">Amal</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {certs.map((c) => (
                <tr key={c.id}>
                  <td className="py-2.5 pr-3 font-mono font-semibold text-sky-300">
                    {c.serial_number}
                  </td>
                  <td className="py-2.5 pr-3">
                    <div className="font-semibold">{c.recipient_name}</div>
                    <div className="text-[11px] text-slate-400">@{c.username}</div>
                  </td>
                  <td className="py-2.5 pr-3">{c.course_title_uz}</td>
                  <td className="py-2.5 pr-3 font-semibold text-emerald-400">
                    {Math.round(c.score_pct)}% {c.is_distinction ? '(Imtiyozli)' : ''}
                  </td>
                  <td className="py-2.5 pr-3">
                    <span
                      className={`rounded-full px-2 py-0.5 text-[11px] font-semibold ${
                        c.status === 'valid'
                          ? 'bg-emerald-500/15 text-emerald-300'
                          : 'bg-rose-500/15 text-rose-300'
                      }`}
                    >
                      {c.status === 'valid' ? 'Haqiqiy' : 'Bekor qilingan'}
                    </span>
                  </td>
                  <td className="py-2.5 text-right">
                    <div className="inline-flex items-center gap-2">
                      <a
                        href={resolveCertificatePdfUrl(c.serial_number)}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="rounded-lg border border-sky-500/40 px-2.5 py-1 text-[11px] font-semibold text-sky-300 hover:bg-sky-500/15"
                      >
                        PDF
                      </a>
                      <button
                        type="button"
                        onClick={() => void handleToggleCertStatus(c)}
                        className={`rounded-lg border px-2.5 py-1 text-[11px] font-semibold ${
                          c.status === 'valid'
                            ? 'border-rose-500/40 text-rose-300 hover:bg-rose-500/15'
                            : 'border-emerald-500/40 text-emerald-300 hover:bg-emerald-500/15'
                        }`}
                      >
                        {c.status === 'valid' ? 'Bekor qilish' : 'Tiklash'}
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
              {certs.length === 0 && (
                <tr>
                  <td colSpan={6} className="py-6 text-center text-slate-400">
                    Hozircha berilgan sertifikatlar yo‘q.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {/* Support Tickets */}
      <div className="eea-glass-card rounded-2xl p-5">
        <div className="mb-3 flex items-center justify-between">
          <h2 className="inline-flex items-center gap-2 text-base font-bold">
            <MessageSquare className="h-4 w-4 text-sky-400" />
            Foydalanuvchi Murojaatlari ({tickets.length} ta)
          </h2>
        </div>
        <div className="space-y-2.5">
          {tickets.map((t) => (
            <div
              key={t.id}
              className="flex flex-wrap items-start justify-between gap-3 rounded-xl border border-slate-800 bg-slate-900/50 p-3.5 text-xs"
            >
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-mono font-semibold text-amber-300">
                    {t.username ? `@${t.username}` : 'Mehmon'}
                  </span>
                  <span className="rounded bg-slate-800 px-1.5 py-0.5 text-[10px] uppercase text-slate-300">
                    {t.category}
                  </span>
                  {t.contact_info && (
                    <span className="text-slate-400">Aloqa: {t.contact_info}</span>
                  )}
                </div>
                <p className="mt-1.5 text-slate-200">{t.message}</p>
              </div>
              <button
                type="button"
                onClick={() => void handleToggleTicket(t)}
                className={`rounded-lg border px-3 py-1.5 text-xs font-semibold ${
                  t.status === 'open'
                    ? 'border-emerald-500/40 text-emerald-300 hover:bg-emerald-500/15'
                    : 'border-slate-700 text-slate-400 hover:bg-slate-800'
                }`}
              >
                {t.status === 'open' ? 'Hal qilindi deb belgilash' : 'Qayta ochish'}
              </button>
            </div>
          ))}
          {tickets.length === 0 && (
            <p className="py-4 text-center text-xs text-slate-400">
              Yangi murojaatlar yo‘q.
            </p>
          )}
        </div>
      </div>

      {/* Edit Official Full Name Modal */}
      {editNameTarget && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
          <form
            onSubmit={(e) => void handleSaveFullName(e)}
            className="eea-glass-card w-full max-w-md rounded-2xl p-6"
          >
            <h3 className="text-lg font-bold">
              Rasmiy ism-familiyani tuzatish: @{editNameTarget.username}
            </h3>
            <p className="mt-1 text-xs text-slate-400">
              O‘zgarish foydalanuvchining barcha mavjud sertifikatlariga avtomatik sinxronlanadi.
            </p>
            <input
              type="text"
              required
              minLength={2}
              value={editedFullName}
              onChange={(e) => setEditedFullName(e.target.value)}
              placeholder="Ism Familiya"
              className="mt-4 w-full rounded-xl border border-slate-700 bg-slate-900 px-3.5 py-2.5 text-sm outline-none focus:border-sky-500"
            />
            <div className="mt-4 flex justify-end gap-2">
              <button
                type="button"
                onClick={() => {
                  setEditNameTarget(null);
                  setEditedFullName('');
                }}
                className="rounded-xl border border-slate-700 px-4 py-2 text-sm text-slate-300"
              >
                Bekor qilish
              </button>
              <button
                type="submit"
                className="rounded-xl bg-sky-500 px-4 py-2 text-sm font-semibold text-slate-950"
              >
                Saqlash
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
            className="eea-glass-card w-full max-w-md rounded-2xl p-6"
          >
            <h3 className="text-lg font-bold">Parolni yangilash: @{resetTarget.username}</h3>
            <p className="mt-1 text-xs text-slate-400">
              Yangi parol Argon2 bilan xavfsiz shifrlanib bazaga saqlanadi.
            </p>
            <input
              type="password"
              required
              minLength={6}
              value={newPassword}
              onChange={(e) => setNewPassword(e.target.value)}
              placeholder="Yangi parol (kamida 6 belgi)"
              className="mt-4 w-full rounded-xl border border-slate-700 bg-slate-900 px-3.5 py-2.5 text-sm outline-none focus:border-amber-500"
            />
            <div className="mt-4 flex justify-end gap-2">
              <button
                type="button"
                onClick={() => {
                  setResetTarget(null);
                  setNewPassword('');
                }}
                className="rounded-xl border border-slate-700 px-4 py-2 text-sm text-slate-300"
              >
                Bekor qilish
              </button>
              <button
                type="submit"
                className="rounded-xl bg-amber-500 px-4 py-2 text-sm font-semibold text-slate-950"
              >
                Saqlash
              </button>
            </div>
          </form>
        </div>
      )}
    </div>
  );
};

export default AdminDashboardPage;
