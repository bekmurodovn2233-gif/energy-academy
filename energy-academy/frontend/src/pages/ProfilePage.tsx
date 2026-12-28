import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { LogOut, Save, UserCircle } from 'lucide-react';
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

  const [fullName, setFullName] = useState(user?.full_name ?? '');
  const [preferredLang, setPreferredLang] = useState<Language>(user?.preferred_lang ?? 'uz');
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (user) {
      setFullName(user.full_name);
      setPreferredLang(user.preferred_lang);
    }
  }, [user]);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    const trimmed = fullName.trim();
    if (trimmed.length < 2) {
      setError(t.auth.validationFullNameMin);
      return;
    }

    setSaving(true);
    try {
      await updateProfile({ full_name: trimmed, preferred_lang: preferredLang });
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
              {t.profile.accountInfo}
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

      {/* Editable Preferences */}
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
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.profile.fullNameLabel}
            </label>
            <input
              id="profile-fullname"
              type="text"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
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
