import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { LogIn, ShieldCheck, Zap } from 'lucide-react';
import { extractApiError } from '../api/client';
import { AlertBanner } from '../components/ui/AlertBanner';
import { useToast } from '../components/ui/ToastProvider';
import { useAuth } from '../context/AuthContext';
import { useI18n } from '../i18n/I18nContext';

interface LocationState {
  from?: { pathname?: string };
}

export const LoginPage: React.FC = () => {
  const { t } = useI18n();
  const { login } = useAuth();
  const toast = useToast();
  const navigate = useNavigate();
  const location = useLocation();

  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const fromPath = (location.state as LocationState | null)?.from?.pathname || '/dashboard';

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    const trimmedUsername = username.trim();
    if (!trimmedUsername || trimmedUsername.length < 3) {
      setError(t.auth.validationUsernameInvalid);
      return;
    }
    if (password.length < 6) {
      setError(t.auth.validationPasswordMin);
      return;
    }

    setSubmitting(true);
    try {
      const loggedInUser = await login({ username: trimmedUsername, password });
      toast.success(t.auth.loginSuccess);
      if (loggedInUser.role === 'admin' && fromPath === '/dashboard') {
        navigate('/admin', { replace: true });
      } else {
        navigate(fromPath, { replace: true });
      }
    } catch (err) {
      setError(extractApiError(err, t.errors.unauthorized));
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="mx-auto max-w-md py-8">
      <div className="eea-glass-card rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm sm:p-8 dark:border-slate-800 dark:bg-slate-900/90">
        <div className="mb-6 text-center">
          <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-xl bg-gradient-to-br from-amber-500/20 to-orange-500/20 text-amber-500 ring-1 ring-amber-500/30">
            <Zap className="h-6 w-6" />
          </div>
          <h1 className="mt-3 text-2xl font-bold text-slate-900 dark:text-white">
            {t.auth.loginTitle}
          </h1>
          <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
            {t.auth.loginSubtitle}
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
              htmlFor="login-username"
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.auth.usernameLabel}
            </label>
            <input
              id="login-username"
              type="text"
              autoComplete="username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              placeholder={t.auth.usernamePlaceholder}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>

          <div>
            <label
              htmlFor="login-password"
              className="mb-1.5 block text-sm font-medium text-slate-700 dark:text-slate-200"
            >
              {t.auth.passwordLabel}
            </label>
            <input
              id="login-password"
              type="password"
              autoComplete="current-password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder={t.auth.passwordPlaceholder}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>

          <button
            type="submit"
            disabled={submitting}
            className="flex w-full items-center justify-center gap-2 rounded-xl bg-amber-500 px-4 py-2.5 text-sm font-semibold text-slate-950 shadow-sm transition-colors hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-60"
          >
            <LogIn className="h-4 w-4" />
            <span>{submitting ? t.auth.loggingIn : t.auth.loginButton}</span>
          </button>
        </form>

        <div className="mt-5 flex items-center gap-2 rounded-xl border border-slate-200/80 bg-slate-50 px-3 py-2 text-xs text-slate-500 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-400">
          <ShieldCheck className="h-4 w-4 shrink-0 text-emerald-500" />
          <span>{t.auth.noEmailRequiredHint}</span>
        </div>

        <p className="mt-5 text-center text-sm text-slate-600 dark:text-slate-400">
          {t.auth.noAccount}{' '}
          <Link
            to="/register"
            className="font-semibold text-amber-600 hover:text-amber-500 dark:text-amber-400"
          >
            {t.auth.goToRegister}
          </Link>
        </p>
      </div>
    </div>
  );
};
