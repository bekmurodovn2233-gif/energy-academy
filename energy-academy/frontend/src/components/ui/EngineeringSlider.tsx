import React, { useId } from 'react';

export interface EngineeringSliderProps {
  label: string;
  value: number;
  min: number;
  max: number;
  step?: number;
  unit?: string;
  helperText?: string;
  disabled?: boolean;
  onChange: (value: number) => void;
  className?: string;
  testId?: string;
}

export const EngineeringSlider: React.FC<EngineeringSliderProps> = ({
  label,
  value,
  min,
  max,
  step = 1,
  unit,
  helperText,
  disabled = false,
  onChange,
  className = '',
  testId,
}) => {
  const id = useId();

  const clampAndEmit = (raw: number) => {
    if (Number.isNaN(raw)) return;
    const clamped = Math.min(max, Math.max(min, raw));
    onChange(clamped);
  };

  return (
    <div className={`space-y-2 ${className}`} data-testid={testId}>
      <div className="flex items-center justify-between gap-3">
        <label
          htmlFor={`${id}-range`}
          className="text-sm font-medium text-slate-700 dark:text-slate-200"
        >
          {label}
        </label>
        <div className="flex items-center gap-1.5">
          <input
            id={`${id}-number`}
            type="number"
            min={min}
            max={max}
            step={step}
            value={value}
            disabled={disabled}
            aria-label={`${label} numeric value`}
            onChange={(e) => clampAndEmit(parseFloat(e.target.value))}
            className="w-24 rounded-md border border-slate-300 bg-white px-2 py-1 text-right font-mono text-sm font-semibold text-slate-900 tabular-nums focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500 disabled:opacity-50 dark:border-slate-700 dark:bg-slate-800 dark:text-white"
          />
          {unit && (
            <span className="min-w-[2.5rem] font-mono text-xs text-slate-500 dark:text-slate-400">
              {unit}
            </span>
          )}
        </div>
      </div>

      <input
        id={`${id}-range`}
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        disabled={disabled}
        aria-label={label}
        onChange={(e) => clampAndEmit(parseFloat(e.target.value))}
        className="eea-slider h-2 w-full cursor-pointer appearance-none rounded-lg bg-slate-200 disabled:cursor-not-allowed disabled:opacity-50 dark:bg-slate-800"
      />

      <div className="flex items-center justify-between text-[11px] font-mono text-slate-400 tabular-nums dark:text-slate-500">
        <span>
          {min}
          {unit ? ` ${unit}` : ''}
        </span>
        {helperText && (
          <span className="font-sans text-slate-500 dark:text-slate-400">{helperText}</span>
        )}
        <span>
          {max}
          {unit ? ` ${unit}` : ''}
        </span>
      </div>
    </div>
  );
};
