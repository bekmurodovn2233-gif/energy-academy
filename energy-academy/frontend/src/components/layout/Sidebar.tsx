import React from 'react';
import { NavLink } from 'react-router-dom';
import {
  Bot,
  Box,
  ClipboardCheck,
  Flame,
  Home,
  LayoutDashboard,
  LogIn,
  LogOut,
  Microscope,
  ShieldCheck,
  Sun,
  Trophy,
  BadgeCheck,
  UserCircle,
  UserPlus,
  X,
  Zap,
} from 'lucide-react';
import { useAuth } from '../../context/AuthContext';
import { useI18n } from '../../i18n/I18nContext';

interface SidebarProps {
  mobileOpen: boolean;
  onCloseMobile: () => void;
  onOpenAuthor?: () => void;
}

interface NavItem {
  to: string;
  label: string;
  icon: React.ReactNode;
  accentClass?: string;
  end?: boolean;
}

export const Sidebar: React.FC<SidebarProps> = ({ mobileOpen, onCloseMobile, onOpenAuthor }) => {
  const { lang, t } = useI18n();
  const { isAuthenticated, user, logout } = useAuth();

  const coreLinks: NavItem[] = [
    { to: '/', label: t.nav.home, icon: <Home className="h-4 w-4" />, end: true },
    { to: '/dashboard', label: t.nav.dashboard, icon: <LayoutDashboard className="h-4 w-4" /> },
    { to: '/leaderboard', label: lang === 'ru' ? 'Рейтинг' : lang === 'en' ? 'Leaderboard' : 'Reyting', icon: <Trophy className="h-4 w-4 text-amber-500" /> },
    { to: '/verify', label: lang === 'ru' ? 'Проверка сертификата' : lang === 'en' ? 'Verify Certificate' : 'Sertifikat tekshirish', icon: <BadgeCheck className="h-4 w-4 text-emerald-500" /> },
  ];

  const moduleLinks: NavItem[] = [
    {
      to: '/modules/thermal',
      label: t.nav.thermal,
      icon: <Flame className="h-4 w-4 text-orange-500" />,
    },
    {
      to: '/modules/solar',
      label: t.nav.solar,
      icon: <Sun className="h-4 w-4 text-yellow-500" />,
    },
    {
      to: '/modules/electrical',
      label: t.nav.electrical,
      icon: <Zap className="h-4 w-4 text-sky-500" />,
    },
    {
      to: '/modules/audit',
      label: t.nav.audit,
      icon: <ClipboardCheck className="h-4 w-4 text-emerald-500" />,
    },
  ];

  const intelligenceLinks: NavItem[] = [
    {
      to: '/lab3d',
      label: t.nav.lab3d,
      icon: <Box className="h-4 w-4 text-cyan-500" />,
    },
    {
      to: '/ai-tutor',
      label: t.nav.aiTutor,
      icon: <Bot className="h-4 w-4 text-indigo-500" />,
    },
    {
      to: '/research-center',
      label: t.nav.researchCenter,
      icon: <Microscope className="h-4 w-4 text-amber-500" />,
    },
  ];

  const renderSection = (title: string, items: NavItem[]) => (
    <div className="space-y-1">
      <p className="px-3 pb-0.5 text-[11px] font-semibold uppercase tracking-wider text-slate-400 dark:text-slate-500">
        {title}
      </p>
      {items.map((item) => (
        <NavLink
          key={item.to}
          to={item.to}
          end={item.end}
          onClick={onCloseMobile}
          className={({ isActive }) =>
            `flex items-center gap-3 rounded-xl px-3 py-2 text-sm font-medium transition-all ${
              isActive
                ? 'bg-amber-500/15 text-amber-700 ring-1 ring-amber-500/30 dark:bg-amber-500/15 dark:text-amber-300'
                : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-300 dark:hover:bg-slate-800/80 dark:hover:text-white'
            }`
          }
        >
          {item.icon}
          <span className="truncate">{item.label}</span>
        </NavLink>
      ))}
    </div>
  );

  const sidebarContent = (
    <div className="flex h-full flex-col border-r border-slate-200 bg-white/95 backdrop-blur dark:border-slate-800 dark:bg-slate-900/95">
      {/* Brand header */}
      <div className="flex h-16 shrink-0 items-center justify-between border-b border-slate-200 px-4 dark:border-slate-800">
        <NavLink
          to="/"
          onClick={onCloseMobile}
          className="flex items-center gap-2.5 text-left"
        >
          <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-amber-500 to-orange-600 text-slate-950 shadow-sm">
            <Zap className="h-5 w-5" />
          </div>
          <div className="min-w-0">
            <p className="truncate text-xs font-extrabold tracking-wide text-slate-900 dark:text-white">
              ENERGY ACADEMY
            </p>
            <p className="truncate font-mono text-[10px] text-emerald-600 dark:text-emerald-400">
              SCADA • 3D • AI
            </p>
          </div>
        </NavLink>
        <button
          type="button"
          onClick={onCloseMobile}
          aria-label={t.nav.closeMenu}
          className="rounded-lg p-1.5 text-slate-500 hover:bg-slate-100 lg:hidden dark:text-slate-400 dark:hover:bg-slate-800"
        >
          <X className="h-5 w-5" />
        </button>
      </div>

      {/* Navigation sections */}
      <nav aria-label="Main navigation" className="flex-1 space-y-5 overflow-y-auto px-3 py-4">
        {renderSection(t.nav.sectionCore, coreLinks)}
        {renderSection(t.nav.sectionModules, moduleLinks)}
        {renderSection(t.nav.sectionIntelligence, intelligenceLinks)}

        <div className="space-y-1">
          <p className="px-3 text-[11px] font-semibold uppercase tracking-wider text-slate-400 dark:text-slate-500">
            {t.nav.sectionAccount}
          </p>
          {isAuthenticated ? (
            <>
              {user?.role === 'admin' && (
                <NavLink
                  to="/admin"
                  onClick={onCloseMobile}
                  className={({ isActive }) =>
                    `flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-semibold transition-colors ${
                      isActive
                        ? 'bg-emerald-500/15 text-emerald-700 ring-1 ring-emerald-500/30 dark:text-emerald-300'
                        : 'text-emerald-700 hover:bg-emerald-500/10 dark:text-emerald-400 dark:hover:bg-emerald-500/15'
                    }`
                  }
                >
                  <ShieldCheck className="h-4 w-4 text-emerald-500" />
                  <span className="truncate">{t.nav.adminPanel}</span>
                </NavLink>
              )}
              <NavLink
                to="/profile"
                onClick={onCloseMobile}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-amber-500/15 text-amber-700 dark:text-amber-300'
                      : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-300 dark:hover:bg-slate-800/80 dark:hover:text-white'
                  }`
                }
              >
                <UserCircle className="h-4 w-4" />
                <span className="truncate">{t.nav.profile}</span>
              </NavLink>
              <button
                type="button"
                onClick={() => {
                  onCloseMobile();
                  void logout();
                }}
                className="flex w-full items-center gap-3 rounded-lg px-3 py-2 text-left text-sm font-medium text-rose-600 transition-colors hover:bg-rose-50 dark:text-rose-400 dark:hover:bg-rose-500/10"
              >
                <LogOut className="h-4 w-4" />
                <span>{t.nav.logout}</span>
              </button>
            </>
          ) : (
            <>
              <NavLink
                to="/login"
                onClick={onCloseMobile}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-amber-500/15 text-amber-700 dark:text-amber-300'
                      : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-300 dark:hover:bg-slate-800/80 dark:hover:text-white'
                  }`
                }
              >
                <LogIn className="h-4 w-4" />
                <span>{t.nav.login}</span>
              </NavLink>
              <NavLink
                to="/register"
                onClick={onCloseMobile}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-amber-500/15 text-amber-700 dark:text-amber-300'
                      : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-300 dark:hover:bg-slate-800/80 dark:hover:text-white'
                  }`
                }
              >
                <UserPlus className="h-4 w-4" />
                <span>{t.nav.register}</span>
              </NavLink>
            </>
          )}
        </div>

        {/* Dedicated Author & Copyright Section */}
        {onOpenAuthor && (
          <div className="space-y-1">
            <p className="px-3 text-[11px] font-semibold uppercase tracking-wider text-slate-400 dark:text-slate-500">
              {lang === 'ru' ? 'АВТОР' : lang === 'en' ? 'AUTHOR' : 'MUALLIF'}
            </p>
            <button
              type="button"
              onClick={() => {
                onCloseMobile();
                onOpenAuthor();
              }}
              className="flex w-full items-center gap-3 rounded-lg border border-sky-500/25 bg-sky-500/10 px-3 py-2 text-left text-sm font-semibold text-sky-700 transition-colors hover:bg-sky-500/20 dark:text-sky-300"
            >
              <img
                src="/author-nurmuhammad.jpg"
                alt="Bekmurodov Nurmuhammad"
                className="h-7 w-7 shrink-0 rounded-full border border-sky-400/70 bg-slate-900 object-cover object-top ring-1 ring-sky-400/25"
              />
              <span className="truncate">
                {lang === 'ru' ? 'Об авторе' : lang === 'en' ? 'About Author' : 'Muallif haqida'}
              </span>
            </button>
          </div>
        )}
      </nav>

      {/* Footer status strip */}
      <div className="shrink-0 border-t border-slate-200 px-4 py-3 dark:border-slate-800">
        <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
          <span className="truncate font-medium">
            {user ? user.full_name : t.common.guest}
          </span>
          <span className="inline-flex items-center gap-1.5 font-mono text-[11px] text-emerald-600 dark:text-emerald-400">
            <span className="h-2 w-2 rounded-full bg-emerald-500" />
            {t.common.online}
          </span>
        </div>
      </div>
    </div>
  );

  return (
    <>
      {/* Desktop sticky sidebar */}
      <aside className="sticky top-0 hidden h-screen w-64 shrink-0 lg:block">{sidebarContent}</aside>

      {/* Mobile slide-over drawer */}
      {mobileOpen && (
        <div className="fixed inset-0 z-40 flex lg:hidden" role="dialog" aria-modal="true">
          <div
            className="fixed inset-0 bg-slate-950/70 backdrop-blur-xs"
            onClick={onCloseMobile}
          />
          <aside className="relative z-10 h-full w-64 max-w-[85vw]">{sidebarContent}</aside>
        </div>
      )}
    </>
  );
};
