import React from 'react';
import { AlertCircle, AlertTriangle, CheckCircle2, Info, X } from 'lucide-react';

export type AlertVariant = 'info' | 'warning' | 'error' | 'success';

export interface AlertBannerProps {
  variant?: AlertVariant;
  title?: string;
  message: string;
  onDismiss?: () => void;
  className?: string;
}

const VARIANT_STYLES: Record<
  AlertVariant,
  { container: string; icon: React.ReactNode }
> = {
  info: {
    container:
      'border-sky-500/30 bg-sky-500/10 text-sky-900 dark:text-sky-200',
    icon: <Info className="h-5 w-5 shrink-0 text-sky-500" />,
  },
  warning: {
    container:
      'border-amber-500/30 bg-amber-500/10 text-amber-900 dark:text-amber-200',
    icon: <AlertTriangle className="h-5 w-5 shrink-0 text-amber-500" />,
  },
  error: {
    container:
      'border-rose-500/30 bg-rose-500/10 text-rose-900 dark:text-rose-200',
    icon: <AlertCircle className="h-5 w-5 shrink-0 text-rose-500" />,
  },
  success: {
    container:
      'border-emerald-500/30 bg-emerald-500/10 text-emerald-900 dark:text-emerald-200',
    icon: <CheckCircle2 className="h-5 w-5 shrink-0 text-emerald-500" />,
  },
};

export const AlertBanner: React.FC<AlertBannerProps> = ({
  variant = 'info',
  title,
  message,
  onDismiss,
  className = '',
}) => {
  const styles = VARIANT_STYLES[variant];

  return (
    <div
      role="alert"
      className={`flex items-start gap-3 rounded-xl border p-3.5 text-sm ${styles.container} ${className}`}
    >
      {styles.icon}
      <div className="min-w-0 flex-1">
        {title && <p className="font-semibold">{title}</p>}
        <p className={title ? 'mt-0.5 opacity-90' : 'font-medium'}>{message}</p>
      </div>
      {onDismiss && (
        <button
          type="button"
          onClick={onDismiss}
          aria-label="Dismiss alert"
          className="rounded p-1 opacity-70 transition-opacity hover:opacity-100"
        >
          <X className="h-4 w-4" />
        </button>
      )}
    </div>
  );
};
