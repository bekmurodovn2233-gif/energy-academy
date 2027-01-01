import React, { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import {
  Award,
  Crown,
  Download,
  ExternalLink,
  Globe2,
  Lock,
  LogOut,
  Save,
  Send,
  ShieldCheck,
  UserCircle,
} from 'lucide-react';
import {
  buildLinkedInAddCertUrl,
  buildTelegramShareUrl,
  certificatesApi,
  MyCertificatesResponse,
  resolveCertificatePdfUrl,
} from '../api/certificates';
import { extractApiError } from '../api/client';
import { AlertBanner } from '../components/ui/AlertBanner';
import { useToast } from '../components/ui/ToastProvider';
import { useAuth } from '../context/AuthContext';
import { SUPPORTED_LANGUAGES, useI18n } from '../i18n/I18nContext';
import type { Language } from '../i18n/types';

export const ProfilePage: React.FC = () => {
  const { user, updateProfile, logout } = useAuth();
  const { t } = useI18n();
  const toast = useToast();
  const navigate = useNavigate();

  const [preferredLang, setPreferredLang] = useState<Language>(user?.preferred_lang ?? 'uz');
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [certData, setCertData] = useState<MyCertificatesResponse | null>(null);
  const [loadingCerts, setLoadingCerts] = useState(true);

  useEffect(() => {
    if (user) {
      setPreferredLang(user.preferred_lang);
    }
  }, [user]);

  useEffect(() => {
    let mounted = true;
    const loadCerts = async () => {
      setLoadingCerts(true);
      try {
        const res = await certificatesApi.getMyCertificates();
        if (mounted) setCertData(res);
      } catch {
        // Ignore if unavailable
      } finally {
        if (mounted) setLoadingCerts(false);
      }
    };
    void loadCerts();
    return () => {
      mounted = false;
    };
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSaving(true);
    try {
      await updateProfile({
        full_name: user?.full_name ?? '',
        preferred_lang: preferredLang,
      });
      toast.success(t.profile.updateSuccess);
    } catch (err) {
      setError(extractApiError(err, t.errors.generic));
    } finally {
      setSaving(false);
    }
  };

  const handleLogout = async () => {
    await logout();
    toast.info(t.auth.logoutSuccess);
    navigate('/login', { replace: true });
  };

  const formattedDate = user?.created_at
    ? new Date(user.created_at).toLocaleDateString()
    : '—';

  const completedCount = certData?.completed_modules.length ?? 0;

  return (
    <div className="mx-auto max-w-3xl space-y-6 pb-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t.profile.title}</h1>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">{t.profile.subtitle}</p>
      </div>

      {/* Account Info Card */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="flex items-center gap-3">
          <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-amber-500/15 text-amber-500">
            <UserCircle className="h-7 w-7" />
          </div>
          <div>
            <h2 className="text-base font-bold text-slate-900 dark:text-white">
              {user?.full_name ?? t.profile.accountInfo}
            </h2>
            <p className="font-mono text-xs text-slate-500 dark:text-slate-400">
              @{user?.username ?? '—'}
            </p>
          </div>
        </div>

        <dl className="mt-5 grid gap-4 border-t border-slate-200 pt-4 sm:grid-cols-3 dark:border-slate-800">
          <div>
            <dt className="text-xs font-medium uppercase text-slate-500 dark:text-slate-400">
              {t.auth.usernameLabel}
            </dt>
            <dd className="mt-1 truncate font-mono text-sm font-medium text-slate-900 dark:text-white">
              @{user?.username ?? '—'}
            </dd>
          </div>
          <div>
            <dt className="text-xs font-medium uppercase text-slate-500 dark:text-slate-400">
              {t.profile.roleLabel}
            </dt>
            <dd className="mt-1 font-mono text-sm font-semibold uppercase text-amber-600 dark:text-amber-400">
              {user ? t.common[user.role] : '—'}
            </dd>
          </div>
          <div>
            <dt className="text-xs font-medium uppercase text-slate-500 dark:text-slate-400">
              {t.profile.memberSince}
            </dt>
            <dd className="mt-1 font-mono text-sm text-slate-900 tabular-nums dark:text-white">
              {formattedDate}
            </dd>
          </div>
        </dl>
      </div>

      {/* My Certificates & 4-Module Master Progress */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-2.5">
            <Award className="h-5 w-5 text-amber-500" />
            <h2 className="text-base font-bold text-slate-900 dark:text-white">
              Mening sertifikatlarim
            </h2>
          </div>
          <span className="rounded-full bg-sky-500/15 px-3 py-1 text-xs font-semibold text-sky-700 dark:text-sky-300">
            Master progress: {completedCount} / 4 yo‘nalish
          </span>
        </div>

        <div className="mt-3 h-2 w-full overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800">
          <div
            className="h-full rounded-full bg-gradient-to-r from-sky-500 to-amber-500 transition-all"
            style={{ width: `${Math.min(100, Math.round((completedCount / 4) * 100))}%` }}
          />
        </div>
        <p className="mt-1.5 text-xs text-slate-500 dark:text-slate-400">
          Barcha 4 ta yo‘nalishni (Issiqlik, Quyosh, Elektr, Energiya auditi) 70%+ natija bilan
          yakunlaganingizda 5-chi <strong>Master Akademik Sertifikat</strong> avtomatik beriladi.
        </p>

        {loadingCerts ? (
          <p className="mt-4 text-xs text-slate-500 dark:text-slate-400">
            Sertifikatlar yuklanmoqda...
          </p>
        ) : certData && certData.certificates.length > 0 ? (
          <div className="mt-4 grid gap-3">
            {certData.certificates.map((cert) => (
              <div
                key={cert.id}
                className={`rounded-2xl border p-4 transition-shadow hover:shadow-md ${
                  cert.is_master
                    ? 'border-amber-400/60 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 text-white'
                    : 'border-slate-200 bg-slate-50/80 dark:border-slate-800 dark:bg-slate-950/60'
                }`}
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex flex-wrap items-center gap-2">
                    {cert.is_master ? (
                      <Crown className="h-4 w-4 shrink-0 text-amber-400" />
                    ) : (
                      <Award className="h-4 w-4 shrink-0 text-sky-600 dark:text-sky-400" />
                    )}
                    <span
                      className={`text-sm font-bold ${
                        cert.is_master ? 'text-white' : 'text-slate-900 dark:text-white'
                      }`}
                    >
                      {cert.course_title_uz}
                    </span>
                    <span className="rounded-full bg-emerald-500/15 px-2.5 py-0.5 font-mono text-[11px] font-semibold text-emerald-700 tabular-nums dark:text-emerald-400">
                      {Math.round(cert.score_pct)}%
                      {cert.is_distinction ? ' • Imtiyozli' : ''}
                    </span>
                  </div>
                  <span
                    className={`font-mono text-xs font-semibold tabular-nums ${
                      cert.is_master ? 'text-amber-300' : 'text-slate-500 dark:text-slate-400'
                    }`}
                  >
                    {cert.serial_number}
                  </span>
                </div>

                <div className="mt-3 flex flex-wrap gap-2">
                  <a
                    href={resolveCertificatePdfUrl(cert.serial_number, cert.pdf_url)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 rounded-lg bg-sky-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-sky-500"
                  >
                    <Download className="h-3.5 w-3.5" />
                    A4 PDF
                  </a>
                  <a
                    href={buildLinkedInAddCertUrl(cert)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 rounded-lg bg-[#0A66C2] px-3 py-1.5 text-xs font-semibold text-white hover:opacity-90"
                  >
                    <Globe2 className="h-3.5 w-3.5" />
                    LinkedIn
                  </a>
                  <a
                    href={buildTelegramShareUrl(cert)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 rounded-lg bg-sky-500/15 px-3 py-1.5 text-xs font-semibold text-sky-700 hover:bg-sky-500/25 dark:text-sky-300"
                  >
                    <Send className="h-3.5 w-3.5" />
                    Telegram
                  </a>
                  <Link
                    to={`/verify/${encodeURIComponent(cert.serial_number)}`}
                    className="inline-flex items-center gap-1 rounded-lg border border-slate-300 px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                  >
                    <ShieldCheck className="h-3.5 w-3.5" />
                    Tekshirish
                    <ExternalLink className="h-3 w-3" />
                  </Link>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="mt-4 rounded-xl border border-dashed border-slate-300 p-5 text-center text-xs text-slate-500 dark:border-slate-700 dark:text-slate-400">
            Sizda hozircha sertifikatlar yo‘q. Istalgan modulda 10 ta mavzuni yakunlab yakuniy
            imtihon topshiring!
          </div>
        )}
      </div>

      {/* Editable Preferences (Full name locked for official certificates) */}
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <h2 className="text-base font-bold text-slate-900 dark:text-white">
          {t.profile.preferencesTitle}
        </h2>

        {error && (
          <AlertBanner
            variant="error"
            message={error}
            onDismiss={() => setError(null)}
            className="mt-4"
          />
        )}

        <form onSubmit={handleSave} className="mt-4 space-y-4">
          <div>
            <label
              htmlFor="profile-fullname"
              className="mb-1.5 flex items-center gap-1.5 text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              <span>{t.profile.fullNameLabel}</span>
              <Lock className="h-3.5 w-3.5 text-amber-500" />
            </label>
            <input
              id="profile-fullname"
              type="text"
              value={user?.full_name ?? ''}
              disabled
              className="w-full cursor-not-allowed rounded-xl border border-slate-200 bg-slate-100 px-3.5 py-2.5 text-sm text-slate-500 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-400"
            />
            <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
              Rasmiy ism-familiya sertifikatlar uchun qulflangan. Imlo xatosi bo‘lsa, ma’muriyatga
              (@bekmurodov_energo) murojaat qiling.
            </p>
          </div>

          <div>
            <label
              htmlFor="profile-lang"
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.profile.preferredLangLabel}
            </label>
            <select
              id="profile-lang"
              value={preferredLang}
              onChange={(e) => setPreferredLang(e.target.value as Language)}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 font-mono text-sm uppercase text-slate-900 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              {SUPPORTED_LANGUAGES.map((code) => (
                <option key={code} value={code}>
                  {code.toUpperCase()}
                </option>
              ))}
            </select>
          </div>

          <button
            type="submit"
            disabled={saving}
            className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-amber-400 disabled:opacity-60"
          >
            <Save className="h-4 w-4" />
            <span>{saving ? t.common.saving : t.profile.saveChanges}</span>
          </button>
        </form>
      </div>

      {/* Session / Logout */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-rose-500/30 bg-white/95 p-6 shadow-sm dark:bg-slate-900/90">
        <div>
          <h2 className="text-base font-bold text-slate-900 dark:text-white">
            {t.profile.dangerZone}
          </h2>
          <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
            {t.profile.logoutDesc}
          </p>
        </div>
        <button
          type="button"
          onClick={handleLogout}
          className="inline-flex items-center gap-2 rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-2 text-sm font-semibold text-rose-600 transition-colors hover:bg-rose-500/20 dark:text-rose-400"
        >
          <LogOut className="h-4 w-4" />
          <span>{t.profile.logoutButton}</span>
        </button>
      </div>
    </div>
  );
};
