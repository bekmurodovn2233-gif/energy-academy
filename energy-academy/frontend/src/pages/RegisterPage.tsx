import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { AlertTriangle, ShieldCheck, UserPlus, Zap } from 'lucide-react';
import { extractApiError } from '../api/client';
import { AlertBanner } from '../components/ui/AlertBanner';
import { useToast } from '../components/ui/ToastProvider';
import { useAuth } from '../context/AuthContext';
import { SUPPORTED_LANGUAGES, useI18n } from '../i18n/I18nContext';
import type { Language } from '../i18n/types';

const USERNAME_REGEX = /^[a-zA-Z0-9._-]{3,50}$/;

export const RegisterPage: React.FC = () => {
  const { lang, t } = useI18n();
  const { register } = useAuth();
  const toast = useToast();
  const navigate = useNavigate();

  const [fullName, setFullName] = useState('');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [role, setRole] = useState<'student' | 'engineer'>('student');
  const [preferredLang, setPreferredLang] = useState<Language>(lang);
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    const trimmedName = fullName.trim();
    const trimmedUsername = username.trim().toLowerCase();

    if (trimmedName.length < 2) {
      setError(t.auth.validationFullNameMin);
      return;
    }
    if (!USERNAME_REGEX.test(trimmedUsername)) {
      setError(t.auth.validationUsernameInvalid);
      return;
    }
    if (password.length < 8) {
      setError(t.auth.validationPasswordMin);
      return;
    }

    setSubmitting(true);
    try {
      await register({
        full_name: trimmedName,
        username: trimmedUsername,
        password,
        role,
        preferred_lang: preferredLang,
      });
      toast.success(t.auth.registerSuccess);
      navigate('/dashboard', { replace: true });
    } catch (err) {
      setError(extractApiError(err, t.errors.generic));
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="mx-auto max-w-md py-6">
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm sm:p-8 dark:border-slate-800 dark:bg-slate-900/90">
        <div className="mb-6 text-center">
          <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-xl bg-gradient-to-br from-amber-500/20 to-orange-500/20 text-amber-500 ring-1 ring-amber-500/30">
            <Zap className="h-6 w-6" />
          </div>
          <h1 className="mt-3 text-2xl font-bold text-slate-900 dark:text-white">
            {t.auth.registerTitle}
          </h1>
          <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
            {t.auth.registerSubtitle}
          </p>
        </div>

        {error && (
          <AlertBanner
            variant="error"
            message={error}
            onDismiss={() => setError(null)}
            className="mb-4"
          />
        )}

        <form onSubmit={handleSubmit} noValidate className="space-y-4">
          <div>
            <label
              htmlFor="reg-fullname"
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.auth.fullNameLabel}
            </label>
            <input
              id="reg-fullname"
              type="text"
              autoComplete="name"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              placeholder={t.auth.fullNamePlaceholder}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
            <div className="mt-2 flex items-start gap-2 rounded-xl border border-amber-500/30 bg-amber-500/10 px-3 py-2 text-xs text-amber-800 dark:text-amber-300">
              <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
              <span>
                <strong>Diqqat:</strong> Ism va familiyangiz rasmiy sertifikatlarga aynan shu
                shaklda yoziladi va keyin o‘zingiz o‘zgartira olmaysiz. Imlo xatosiz kiriting!
              </span>
            </div>
          </div>

          <div>
            <label
              htmlFor="reg-username"
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.auth.usernameLabel}
            </label>
            <input
              id="reg-username"
              type="text"
              autoComplete="username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              placeholder={t.auth.usernamePlaceholder}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 font-mono text-sm text-slate-900 placeholder:font-sans placeholder:text-slate-400 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>

          <div>
            <label
              htmlFor="reg-password"
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.auth.passwordLabel}
            </label>
            <input
              id="reg-password"
              type="password"
              autoComplete="new-password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder={t.auth.passwordPlaceholder}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label
                htmlFor="reg-role"
                className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
              >
                {t.auth.roleLabel}
              </label>
              <select
                id="reg-role"
                value={role}
                onChange={(e) => setRole(e.target.value as 'student' | 'engineer')}
                className="w-full rounded-xl border border-slate-300 bg-white px-3 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              >
                <option value="student">{t.common.student}</option>
                <option value="engineer">{t.common.engineer}</option>
              </select>
            </div>

            <div>
              <label
                htmlFor="reg-lang"
                className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
              >
                {t.auth.preferredLangLabel}
              </label>
              <select
                id="reg-lang"
                value={preferredLang}
                onChange={(e) => setPreferredLang(e.target.value as Language)}
                className="w-full rounded-xl border border-slate-300 bg-white px-3 py-2.5 font-mono text-sm uppercase text-slate-900 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              >
                {SUPPORTED_LANGUAGES.map((code) => (
                  <option key={code} value={code}>
                    {code.toUpperCase()}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <button
            type="submit"
            disabled={submitting}
            className="flex w-full items-center justify-center gap-2 rounded-xl bg-amber-500 px-4 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition-colors hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-60"
          >
            <UserPlus className="h-4 w-4" />
            <span>{submitting ? t.auth.registering : t.auth.registerButton}</span>
          </button>
        </form>

        <div className="mt-5 flex items-center gap-2 rounded-xl border border-slate-200/80 bg-slate-50 px-3 py-2 text-xs text-slate-500 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-400">
          <ShieldCheck className="h-4 w-4 shrink-0 text-emerald-500" />
          <span>{t.auth.noEmailRequiredHint}</span>
        </div>

        <p className="mt-5 text-center text-sm text-slate-600 dark:text-slate-400">
          {t.auth.hasAccount}{' '}
          <Link
            to="/login"
            className="font-semibold text-amber-600 hover:text-amber-500 dark:text-amber-400"
          >
            {t.auth.goToLogin}
          </Link>
        </p>
      </div>
    </div>
  );
};
