import React, { useState } from 'react';
import { Award } from 'lucide-react';
import { useI18n } from '../../i18n/I18nContext';
import { ErrorBoundary } from '../ui/ErrorBoundary';
import { AuthorModal } from './AuthorModal';
import { Sidebar } from './Sidebar';
import { TopNavbar } from './TopNavbar';

export interface AppLayoutProps {
  children: React.ReactNode;
}

const FOOTER_LABELS = {
  uz: {
    copyright: '© 2027 Bekmurodov Nurmuhammad Abdurahim o‘g‘li • Energy Engineering Academy. Barcha huquqlar himoyalangan.',
    button: 'Loyiha muallifi haqida',
  },
  ru: {
    copyright: '© 2027 Бекмуродов Нурмухаммад Абдурахим угли • Energy Engineering Academy. Все права защищены.',
    button: 'Об авторе проекта',
  },
  en: {
    copyright: '© 2027 Bekmurodov Nurmuhammad Abdurahim o‘g‘li • Energy Engineering Academy. All rights reserved.',
    button: 'About the Author',
  },
} as const;

export const AppLayout: React.FC<AppLayoutProps> = ({ children }) => {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [authorOpen, setAuthorOpen] = useState(false);
  const { lang, t } = useI18n();
  const footer = FOOTER_LABELS[lang] ?? FOOTER_LABELS.uz;

  return (
    <div className="flex min-h-screen bg-slate-50 text-slate-900 dark:bg-slate-950 dark:text-slate-100">
      <Sidebar mobileOpen={mobileOpen} onCloseMobile={() => setMobileOpen(false)} onOpenAuthor={() => setAuthorOpen(true)} />

      <div className="flex min-w-0 flex-1 flex-col">
        <TopNavbar onOpenMobileMenu={() => setMobileOpen(true)} />
        <main className="scada-grid-bg flex-1 px-4 py-6 lg:px-8">
          <div className="mx-auto w-full max-w-7xl">
            <ErrorBoundary
              fallbackTitle={t.errors.boundaryTitle}
              fallbackMessage={t.errors.boundaryMessage}
            >
              {children}
            </ErrorBoundary>
          </div>
        </main>

        <footer className="border-t border-slate-200/80 bg-white/90 px-4 py-3 text-xs text-slate-600 backdrop-blur dark:border-slate-800/80 dark:bg-slate-900/90 dark:text-slate-400 lg:px-8">
          <div className="mx-auto flex w-full max-w-7xl flex-col items-center justify-between gap-2 sm:flex-row">
            <p className="px-2 text-center break-words sm:px-0 sm:text-left">{footer.copyright}</p>
            <button
              type="button"
              onClick={() => setAuthorOpen(true)}
              className="inline-flex shrink-0 items-center gap-2 rounded-full border border-sky-500/40 bg-sky-500/10 px-3 py-1 font-medium text-sky-700 transition hover:bg-sky-500/20 dark:text-sky-300"
            >
              <img
                src="/author-nurmuhammad.jpg"
                alt="Bekmurodov Nurmuhammad"
                className="h-6 w-6 shrink-0 rounded-full border border-sky-400/70 bg-slate-900 object-cover object-top"
              />
              <Award className="h-3.5 w-3.5 shrink-0" />
              <span>{footer.button}</span>
            </button>
          </div>
        </footer>
      </div>

      <AuthorModal open={authorOpen} onClose={() => setAuthorOpen(false)} />
    </div>
  );
};
