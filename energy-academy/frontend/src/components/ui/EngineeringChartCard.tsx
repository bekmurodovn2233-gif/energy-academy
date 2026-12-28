import React from 'react';

export interface EngineeringChartCardProps {
  title: string;
  subtitle?: string;
  actions?: React.ReactNode;
  children: React.ReactNode;
  className?: string;
  heightClass?: string;
}

export const EngineeringChartCard: React.FC<EngineeringChartCardProps> = ({
  title,
  subtitle,
  actions,
  children,
  className = '',
  heightClass = 'h-72',
}) => {
  return (
    <div
      className={`rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90 ${className}`}
    >
      <div className="mb-4 flex flex-wrap items-start justify-between gap-2">
        <div>
          <h3 className="text-base font-semibold text-slate-900 dark:text-white">{title}</h3>
          {subtitle && (
            <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">{subtitle}</p>
          )}
        </div>
        {actions && <div className="flex items-center gap-2">{actions}</div>}
      </div>
      <div className={`w-full ${heightClass}`}>{children}</div>
    </div>
  );
};
