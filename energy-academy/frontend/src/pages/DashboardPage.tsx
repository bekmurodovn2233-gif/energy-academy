import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight,
  Award,
  BookOpen,
  Bot,
  Box,
  Calculator,
  ClipboardCheck,
  Flame,
  Microscope,
  Sun,
  Zap,
} from 'lucide-react';
import { apiClient } from '../api/client';
import { KpiCard } from '../components/ui/KpiCard';
import { LoadingSkeleton } from '../components/ui/LoadingSkeleton';
import { useAuth } from '../context/AuthContext';
import { useI18n } from '../i18n/I18nContext';

interface ProgressSummary {
  overall_pct: number;
  completed_lessons: number;
  total_lessons: number;
  average_quiz_score: number | null;
  calculations_count: number;
  lab_sessions_count: number;
}

interface RecentCalculation {
  id: string;
  module_type: string;
  calculator_name: string;
  created_at: string;
}

interface RecentLabSession {
  id: string;
  lab_type: string;
  notes?: string | null;
  created_at: string;
}

const DEFAULT_PROGRESS: ProgressSummary = {
  overall_pct: 0,
  completed_lessons: 0,
  total_lessons: 0,
  average_quiz_score: null,
  calculations_count: 0,
  lab_sessions_count: 0,
};

export const DashboardPage: React.FC = () => {
  const { user } = useAuth();
  const { t } = useI18n();

  const [loading, setLoading] = useState(true);
  const [progress, setProgress] = useState<ProgressSummary>(DEFAULT_PROGRESS);
  const [recentCalcs, setRecentCalcs] = useState<RecentCalculation[]>([]);
  const [recentLabs, setRecentLabs] = useState<RecentLabSession[]>([]);

  useEffect(() => {
    let active = true;

    const loadDashboardData = async () => {
      setLoading(true);
      const [progressRes, calcRes, labRes] = await Promise.allSettled([
        apiClient.get<ProgressSummary>('/progress/summary'),
        apiClient.get<{ items: RecentCalculation[] }>('/calculators/history', {
          params: { limit: 5, offset: 0 },
        }),
        apiClient.get<{ items: RecentLabSession[] }>('/labs/sessions', {
          params: { limit: 5, offset: 0 },
        }),
      ]);

      if (!active) return;

      if (progressRes.status === 'fulfilled' && progressRes.value.data) {
        setProgress({
          ...DEFAULT_PROGRESS,
          ...progressRes.value.data,
        });
      }
      if (calcRes.status === 'fulfilled' && Array.isArray(calcRes.value.data?.items)) {
        setRecentCalcs(calcRes.value.data.items);
      }
      if (labRes.status === 'fulfilled' && Array.isArray(labRes.value.data?.items)) {
        setRecentLabs(labRes.value.data.items);
      }

      setLoading(false);
    };

    void loadDashboardData();
    return () => {
      active = false;
    };
  }, []);

  const quickModules = [
    {
      key: 'thermal',
      to: '/modules/thermal',
      title: t.modules.thermal.title,
      badge: t.modules.thermal.badge,
      icon: <Flame className="h-5 w-5 text-orange-500" />,
    },
    {
      key: 'solar',
      to: '/modules/solar',
      title: t.modules.solar.title,
      badge: t.modules.solar.badge,
      icon: <Sun className="h-5 w-5 text-yellow-500" />,
    },
    {
      key: 'electrical',
      to: '/modules/electrical',
      title: t.modules.electrical.title,
      badge: t.modules.electrical.badge,
      icon: <Zap className="h-5 w-5 text-sky-500" />,
    },
    {
      key: 'audit',
      to: '/modules/audit',
      title: t.modules.audit.title,
      badge: t.modules.audit.badge,
      icon: <ClipboardCheck className="h-5 w-5 text-emerald-500" />,
    },
    {
      key: 'lab3d',
      to: '/lab3d',
      title: t.modules.lab3d.title,
      badge: t.modules.lab3d.badge,
      icon: <Box className="h-5 w-5 text-cyan-500" />,
    },
    {
      key: 'aiTutor',
      to: '/ai-tutor',
      title: t.modules.aiTutor.title,
      badge: t.modules.aiTutor.badge,
      icon: <Bot className="h-5 w-5 text-indigo-500" />,
    },
    {
      key: 'researchCenter',
      to: '/research-center',
      title: t.modules.researchCenter.title,
      badge: t.modules.researchCenter.badge,
      icon: <Microscope className="h-5 w-5 text-amber-500" />,
    },
  ];

  const clampedPct = Math.min(100, Math.max(0, Math.round(progress.overall_pct || 0)));

  return (
    <div className="space-y-6 pb-8">
      {/* Greeting Header */}
      <div className="flex flex-col justify-between gap-4 rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90 sm:flex-row sm:items-center sm:p-6">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-2.5">
            <h1 className="text-xl font-bold tracking-tight text-slate-900 dark:text-white sm:text-2xl">
              {t.dashboard.welcomeBack}, {user?.full_name ?? t.common.guest}
            </h1>
            {user && (
              <span className="rounded-full border border-amber-500/30 bg-amber-500/15 px-2.5 py-0.5 font-mono text-xs font-semibold uppercase text-amber-700 dark:text-amber-300">
                {t.common[user.role]}
              </span>
            )}
          </div>
          <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
            {t.dashboard.subtitle}
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <Link
            to="/leaderboard"
            className="rounded-xl border border-amber-500/30 bg-amber-500/10 px-3.5 py-2 text-xs font-semibold text-amber-700 transition-colors hover:bg-amber-500/20 dark:text-amber-300 sm:text-sm"
          >
            Leaderboard
          </Link>
          <Link
            to="/profile"
            className="rounded-xl border border-slate-300 bg-white px-4 py-2 text-xs font-medium text-slate-700 transition-colors hover:border-amber-500/50 hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-slate-700/80 sm:text-sm"
          >
            {t.nav.profile}
          </Link>
        </div>
      </div>

      {/* KPI Summary Cards */}
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <KpiCard
          label={t.dashboard.completedLessons}
          value={`${progress.completed_lessons}/${progress.total_lessons}`}
          unit={t.dashboard.lessonsUnit}
          icon={<BookOpen className="h-5 w-5" />}
          accent="amber"
          testId="kpi-completed-lessons"
        />
        <KpiCard
          label={t.dashboard.totalCalculations}
          value={progress.calculations_count}
          icon={<Calculator className="h-5 w-5" />}
          accent="sky"
          testId="kpi-total-calcs"
        />
        <KpiCard
          label={t.dashboard.savedLabSessions}
          value={progress.lab_sessions_count}
          icon={<Box className="h-5 w-5" />}
          accent="cyan"
          testId="kpi-lab-sessions"
        />
        <KpiCard
          label={t.dashboard.averageQuizScore}
          value={
            progress.average_quiz_score !== null
              ? progress.average_quiz_score.toFixed(0)
              : '—'
          }
          unit={progress.average_quiz_score !== null ? '%' : undefined}
          icon={<Award className="h-5 w-5" />}
          accent="emerald"
          testId="kpi-quiz-score"
        />
      </div>

      {/* Course Progress Bar */}
      <div className="rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="flex items-center justify-between gap-2">
          <span className="text-sm font-semibold text-slate-800 dark:text-slate-100">
            {t.dashboard.overallProgress}
          </span>
          <span className="font-mono text-sm font-bold text-amber-600 tabular-nums dark:text-amber-400">
            {clampedPct}%
          </span>
        </div>
        <div className="mt-2.5 h-2.5 w-full overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800">
          <div
            role="progressbar"
            aria-valuenow={clampedPct}
            aria-valuemin={0}
            aria-valuemax={100}
            style={{ width: `${clampedPct}%` }}
            className="h-full rounded-full bg-gradient-to-r from-amber-500 to-emerald-500 transition-all duration-500"
          />
        </div>
      </div>

      {/* Quick Launch Grid */}
      <section className="space-y-3">
        <h2 className="text-lg font-bold text-slate-900 dark:text-white">
          {t.dashboard.quickLaunchTitle}
        </h2>
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {quickModules.map((mod) => (
            <Link
              key={mod.key}
              to={mod.to}
              className="group flex items-center justify-between rounded-xl border border-slate-200 bg-white/95 p-4 shadow-xs transition-all hover:border-amber-500/50 dark:border-slate-800 dark:bg-slate-900/90"
            >
              <div className="flex min-w-0 items-center gap-3">
                <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-slate-100 dark:bg-slate-800">
                  {mod.icon}
                </div>
                <div className="min-w-0">
                  <p className="truncate text-sm font-semibold text-slate-900 group-hover:text-amber-600 dark:text-white dark:group-hover:text-amber-400">
                    {mod.title}
                  </p>
                  <p className="font-mono text-[11px] text-slate-500 dark:text-slate-400">
                    {mod.badge}
                  </p>
                </div>
              </div>
              <ArrowRight className="h-4 w-4 shrink-0 text-slate-400 transition-transform group-hover:translate-x-0.5 group-hover:text-amber-500" />
            </Link>
          ))}
        </div>
      </section>

      {/* Recent Activity Columns */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Recent Calculations */}
        <div className="rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <h2 className="text-base font-bold text-slate-900 dark:text-white">
            {t.dashboard.recentCalculationsTitle}
          </h2>
          {loading ? (
            <div className="mt-4">
              <LoadingSkeleton lines={2} />
            </div>
          ) : recentCalcs.length === 0 ? (
            <div className="mt-4 rounded-xl border border-dashed border-slate-300 p-6 text-center dark:border-slate-700">
              <p className="text-sm text-slate-500 dark:text-slate-400">
                {t.dashboard.recentCalculationsEmpty}
              </p>
              <Link
                to="/modules/thermal"
                className="mt-3 inline-flex items-center gap-1.5 text-xs font-semibold text-amber-600 hover:text-amber-500 dark:text-amber-400"
              >
                <span>{t.dashboard.startFirstCalc}</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </div>
          ) : (
            <ul className="mt-4 divide-y divide-slate-200 dark:divide-slate-800">
              {recentCalcs.map((calc) => (
                <li key={calc.id} className="flex items-center justify-between py-2.5 text-sm">
                  <div>
                    <p className="font-medium text-slate-900 dark:text-white">
                      {calc.calculator_name}
                    </p>
                    <p className="font-mono text-xs uppercase text-slate-500 dark:text-slate-400">
                      {calc.module_type}
                    </p>
                  </div>
                  <Link
                    to={`/modules/${calc.module_type}`}
                    className="text-xs font-semibold text-amber-600 hover:underline dark:text-amber-400"
                  >
                    {t.common.open}
                  </Link>
                </li>
              ))}
            </ul>
          )}
        </div>

        {/* Saved 3D Lab Sessions */}
        <div className="rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
          <h2 className="text-base font-bold text-slate-900 dark:text-white">
            {t.dashboard.savedLabsTitle}
          </h2>
          {loading ? (
            <div className="mt-4">
              <LoadingSkeleton lines={2} />
            </div>
          ) : recentLabs.length === 0 ? (
            <div className="mt-4 rounded-xl border border-dashed border-slate-300 p-6 text-center dark:border-slate-700">
              <p className="text-sm text-slate-500 dark:text-slate-400">
                {t.dashboard.savedLabsEmpty}
              </p>
              <Link
                to="/lab3d"
                className="mt-3 inline-flex items-center gap-1.5 text-xs font-semibold text-cyan-600 hover:text-cyan-500 dark:text-cyan-400"
              >
                <span>{t.dashboard.launchFirstLab}</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </div>
          ) : (
            <ul className="mt-4 divide-y divide-slate-200 dark:divide-slate-800">
              {recentLabs.map((session) => (
                <li key={session.id} className="flex items-center justify-between py-2.5 text-sm">
                  <div>
                    <p className="font-mono font-medium text-slate-900 dark:text-white">
                      {session.lab_type}
                    </p>
                    {session.notes && (
                      <p className="text-xs text-slate-500 dark:text-slate-400">{session.notes}</p>
                    )}
                  </div>
                  <Link
                    to="/lab3d"
                    className="text-xs font-semibold text-cyan-600 hover:underline dark:text-cyan-400"
                  >
                    {t.common.open}
                  </Link>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
};
