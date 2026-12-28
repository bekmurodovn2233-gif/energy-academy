import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Menu, Moon, Sun, UserCircle } from 'lucide-react';
import { useAuth } from '../../context/AuthContext';
import { useTheme } from '../../context/ThemeContext';
import { SUPPORTED_LANGUAGES, useI18n } from '../../i18n/I18nContext';
import type { Language } from '../../i18n/types';

interface TopNavbarProps {
  onOpenMobileMenu: () => void;
}

export const TopNavbar: React.FC<TopNavbarProps> = ({ onOpenMobileMenu }) => {
  const { lang, setLang, t } = useI18n();
  const { theme, toggleTheme } = useTheme();
  const { user, isAuthenticated } = useAuth();
  const location = useLocation();

  const resolvePageTitle = (pathname: string): string => {
    if (pathname === '/') return t.nav.home;
    if (pathname.startsWith('/dashboard')) return t.nav.dashboard;
    if (pathname.startsWith('/modules/thermal')) return t.nav.thermal;
    if (pathname.startsWith('/modules/solar')) return t.nav.solar;
    if (pathname.startsWith('/modules/electrical')) return t.nav.electrical;
    if (pathname.startsWith('/modules/audit')) return t.nav.audit;
    if (pathname.startsWith('/lab3d')) return t.nav.lab3d;
    if (pathname.startsWith('/ai-tutor')) return t.nav.aiTutor;
    if (pathname.startsWith('/research-center')) return t.nav.researchCenter;
    if (pathname.startsWith('/profile')) return t.nav.profile;
    if (pathname.startsWith('/login')) return t.nav.login;
    if (pathname.startsWith('/register')) return t.nav.register;
    return t.common.appName;
  };

  const handleLanguageChange = (next: Language) => {
    setLang(next);
  };

  return (
    <header className="sticky top-0 z-30 flex h-16 items-center justify-between gap-3 border-b border-slate-200 bg-white/90 px-4 backdrop-blur-md lg:px-6 dark:border-slate-800 dark:bg-slate-950/85">
      <div className="flex min-w-0 items-center gap-3">
        <button
          type="button"
          onClick={onOpenMobileMenu}
          aria-label={t.nav.openMenu}
          className="rounded-lg p-2 text-slate-600 hover:bg-slate-100 lg:hidden dark:text-slate-300 dark:hover:bg-slate-800"
        >
          <Menu className="h-5 w-5" />
        </button>
        <div className="min-w-0">
          <p className="truncate text-sm font-semibold text-slate-900 dark:text-white">
            {resolvePageTitle(location.pathname)}
          </p>
        </div>
      </div>

      <div className="flex items-center gap-2 sm:gap-3">
        {/* Language switcher UZ | RU | EN */}
        <div
          role="group"
          aria-label={t.common.language}
          className="inline-flex items-center rounded-lg border border-slate-200 bg-slate-100 p-0.5 dark:border-slate-800 dark:bg-slate-900"
        >
          {SUPPORTED_LANGUAGES.map((code) => {
            const active = lang === code;
            return (
              <button
                key={code}
                type="button"
                onClick={() => handleLanguageChange(code)}
                aria-pressed={active}
                data-testid={`lang-btn-${code}`}
                className={`rounded-md px-2 py-1 font-mono text-xs font-semibold uppercase transition-colors ${
                  active
                    ? 'bg-amber-500 text-slate-950 shadow-xs'
                    : 'text-slate-600 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white'
                }`}
              >
                {code}
              </button>
            );
          })}
        </div>

        {/* Theme toggle */}
        <button
          type="button"
          onClick={toggleTheme}
          data-testid="theme-toggle-btn"
          aria-label={theme === 'dark' ? t.common.themeLight : t.common.themeDark}
          title={theme === 'dark' ? t.common.themeLight : t.common.themeDark}
          className="flex h-9 w-9 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-700 transition-colors hover:bg-slate-100 dark:border-slate-800 dark:bg-slate-900 dark:text-amber-400 dark:hover:bg-slate-800"
        >
          {theme === 'dark' ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
        </button>

        {/* Auth user badge or login/register */}
        {isAuthenticated && user ? (
          <Link
            to="/profile"
            className="inline-flex items-center gap-2 rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-sm font-medium text-slate-800 transition-colors hover:border-amber-500/50 dark:border-slate-800 dark:bg-slate-900 dark:text-slate-100"
          >
            <UserCircle className="h-4 w-4 text-amber-500" />
            <span className="hidden max-w-[120px] truncate sm:inline">{user.full_name}</span>
            <span className="hidden rounded bg-amber-500/15 px-1.5 py-0.5 font-mono text-[10px] uppercase text-amber-700 md:inline dark:text-amber-300">
              {t.common[user.role]}
            </span>
          </Link>
        ) : (
          <div className="flex items-center gap-1.5">
            <Link
              to="/login"
              className="rounded-lg px-3 py-1.5 text-xs font-semibold text-slate-700 transition-colors hover:bg-slate-100 sm:text-sm dark:text-slate-200 dark:hover:bg-slate-800"
            >
              {t.nav.login}
            </Link>
            <Link
              to="/register"
              className="rounded-lg bg-amber-500 px-3 py-1.5 text-xs font-semibold text-slate-950 transition-colors hover:bg-amber-400 sm:text-sm"
            >
              {t.nav.register}
            </Link>
          </div>
        )}
      </div>
    </header>
  );
};
