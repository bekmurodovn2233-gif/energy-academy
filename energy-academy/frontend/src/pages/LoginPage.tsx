import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { HelpCircle, LogIn, Send, ShieldCheck, X, Zap } from 'lucide-react';
import { certificatesApi } from '../api/certificates';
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

  // Support / Password Reset modal state
  const [supportOpen, setSupportOpen] = useState(false);
  const [supportUsername, setSupportUsername] = useState('');
  const [supportContact, setSupportContact] = useState('');
  const [supportMessage, setSupportMessage] = useState('');
  const [supportSending, setSupportSending] = useState(false);
  const [supportSent, setSupportSent] = useState(false);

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

  const handleSupportSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (supportMessage.trim().length < 5) {
      toast.error('Iltimos, muammoingizni qisqacha yozing.');
      return;
    }
    setSupportSending(true);
    try {
      await certificatesApi.createSupportTicket({
        username: supportUsername.trim() || username.trim() || undefined,
        contact_info: supportContact.trim() || undefined,
        category: 'password_reset',
        message: supportMessage.trim(),
      });
      setSupportSent(true);
      toast.success('Murojaatingiz ma’muriyatga yuborildi!');
    } catch (err) {
      toast.error(extractApiError(err, 'Murojaat yuborishda xatolik yuz berdi.'));
    } finally {
      setSupportSending(false);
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

        <div className="mt-4 text-center">
          <button
            type="button"
            onClick={() => {
              setSupportSent(false);
              setSupportOpen(true);
            }}
            className="inline-flex items-center gap-1.5 text-xs font-semibold text-sky-600 hover:text-sky-500 dark:text-sky-400"
          >
            <HelpCircle className="h-3.5 w-3.5" />
            Parolni unutdingizmi? Yordam so‘rash
          </button>
        </div>

        <div className="mt-4 flex items-center gap-2 rounded-xl border border-slate-200/80 bg-slate-50 px-3 py-2 text-xs text-slate-500 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-400">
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

      {/* Support & Password Reset Modal */}
      {supportOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/70 p-4 backdrop-blur-xs">
          <div className="w-full max-w-md rounded-2xl border border-slate-200 bg-white p-6 shadow-xl dark:border-slate-800 dark:bg-slate-900">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-bold text-slate-900 dark:text-white">
                Parolni tiklash va yordam
              </h2>
              <button
                type="button"
                onClick={() => setSupportOpen(false)}
                className="rounded-lg p-1 text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800"
              >
                <X className="h-5 w-5" />
              </button>
            </div>

            <p className="mt-2 text-xs text-slate-600 dark:text-slate-400">
              Parolingizni unutgan bo‘lsangiz, sayt orqali so‘rov yuboring yoki to‘g‘ridan-to‘g‘ri
              Telegram orqali ma’muriyatga yozing — parolingiz tezda tiklab beriladi.
            </p>

            <a
              href="https://t.me/bekmurodov_energo"
              target="_blank"
              rel="noopener noreferrer"
              className="mt-3 flex w-full items-center justify-center gap-2 rounded-xl bg-sky-500/15 px-4 py-2.5 text-xs font-semibold text-sky-700 transition hover:bg-sky-500/25 dark:text-sky-300"
            >
              <Send className="h-4 w-4" />
              Telegram orqali yozish (@bekmurodov_energo)
            </a>

            {supportSent ? (
              <div className="mt-4 rounded-xl border border-emerald-500/30 bg-emerald-500/10 p-4 text-xs text-emerald-700 dark:text-emerald-300">
                Murojaatingiz qabul qilindi! Ma’muriyat tez orada parolingizni tiklab siz bilan
                bog‘lanadi.
              </div>
            ) : (
              <form onSubmit={handleSupportSubmit} className="mt-4 space-y-3">
                <input
                  type="text"
                  value={supportUsername}
                  onChange={(e) => setSupportUsername(e.target.value)}
                  placeholder="Loginingiz (masalan: alijon_uz)"
                  className="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                />
                <input
                  type="text"
                  value={supportContact}
                  onChange={(e) => setSupportContact(e.target.value)}
                  placeholder="Telegram @username yoki telefon raqamingiz"
                  className="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                />
                <textarea
                  rows={3}
                  value={supportMessage}
                  onChange={(e) => setSupportMessage(e.target.value)}
                  placeholder="Muammoingizni qisqacha yozing (masalan: parolimni unutdim)..."
                  className="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
                />
                <button
                  type="submit"
                  disabled={supportSending}
                  className="w-full rounded-xl bg-amber-500 px-4 py-2.5 text-xs font-semibold text-slate-950 transition hover:bg-amber-400 disabled:opacity-50"
                >
                  {supportSending ? 'Yuborilmoqda...' : 'Ma’muriyatga yuborish'}
                </button>
              </form>
            )}
          </div>
        </div>
      )}
    </div>
  );
};
