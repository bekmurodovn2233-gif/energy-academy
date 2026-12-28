import React from 'react';

export type KpiAccent =
  | 'amber'
  | 'orange'
  | 'yellow'
  | 'sky'
  | 'emerald'
  | 'cyan'
  | 'indigo'
  | 'rose';

export interface KpiCardProps {
  label: string;
  value: string | number;
  unit?: string;
  icon?: React.ReactNode;
  accent?: KpiAccent;
  badge?: string;
  badgeVariant?: 'normal' | 'warning' | 'overload' | 'info';
  subtitle?: string;
  className?: string;
  testId?: string;
}

const ACCENT_STYLES: Record<KpiAccent, { border: string; iconBg: string; iconText: string }> = {
  amber: {
    border: 'border-amber-500/30',
    iconBg: 'bg-amber-500/15',
    iconText: 'text-amber-500 dark:text-amber-400',
  },
  orange: {
    border: 'border-orange-500/30',
    iconBg: 'bg-orange-500/15',
    iconText: 'text-orange-500 dark:text-orange-400',
  },
  yellow: {
    border: 'border-yellow-500/30',
    iconBg: 'bg-yellow-500/15',
    iconText: 'text-yellow-600 dark:text-yellow-400',
  },
  sky: {
    border: 'border-sky-500/30',
    iconBg: 'bg-sky-500/15',
    iconText: 'text-sky-600 dark:text-sky-400',
  },
  emerald: {
    border: 'border-emerald-500/30',
    iconBg: 'bg-emerald-500/15',
    iconText: 'text-emerald-600 dark:text-emerald-400',
  },
  cyan: {
    border: 'border-cyan-500/30',
    iconBg: 'bg-cyan-500/15',
    iconText: 'text-cyan-600 dark:text-cyan-400',
  },
  indigo: {
    border: 'border-indigo-500/30',
    iconBg: 'bg-indigo-500/15',
    iconText: 'text-indigo-600 dark:text-indigo-400',
  },
  rose: {
    border: 'border-rose-500/30',
    iconBg: 'bg-rose-500/15',
    iconText: 'text-rose-600 dark:text-rose-400',
  },
};

const BADGE_STYLES: Record<NonNullable<KpiCardProps['badgeVariant']>, string> = {
  normal: 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/30',
  warning: 'bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/30',
  overload: 'bg-rose-500/15 text-rose-700 dark:text-rose-300 border-rose-500/30',
  info: 'bg-sky-500/15 text-sky-700 dark:text-sky-300 border-sky-500/30',
};

export const KpiCard: React.FC<KpiCardProps> = ({
  label,
  value,
  unit,
  icon,
  accent = 'amber',
  badge,
  badgeVariant = 'info',
  subtitle,
  className = '',
  testId,
}) => {
  const styles = ACCENT_STYLES[accent];

  return (
    <div
      data-testid={testId}
      className={`rounded-xl border bg-white/95 p-4 shadow-sm transition-colors dark:bg-slate-900/90 ${styles.border} ${className}`}
    >
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0 flex-1">
          <p className="truncate text-xs font-medium uppercase tracking-wider text-slate-500 dark:text-slate-400">
            {label}
          </p>
          <div className="mt-2 flex items-baseline gap-1.5">
            <span className="font-mono text-2xl font-bold tracking-tight text-slate-900 tabular-nums dark:text-white">
              {value}
            </span>
            {unit && (
              <span className="font-mono text-xs font-medium text-slate-500 dark:text-slate-400">
                {unit}
              </span>
            )}
          </div>
        </div>
        {icon && (
          <div
            className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-lg ${styles.iconBg} ${styles.iconText}`}
          >
            {icon}
          </div>
        )}
      </div>

      {(badge || subtitle) && (
        <div className="mt-3 flex items-center justify-between gap-2 border-t border-slate-100 pt-2.5 dark:border-slate-800">
          {subtitle ? (
            <span className="truncate text-xs text-slate-500 dark:text-slate-400">{subtitle}</span>
          ) : (
            <span />
          )}
          {badge && (
            <span
              className={`inline-flex shrink-0 items-center rounded-full border px-2 py-0.5 text-[11px] font-medium ${BADGE_STYLES[badgeVariant]}`}
            >
              {badge}
            </span>
          )}
        </div>
      )}
    </div>
  );
};
