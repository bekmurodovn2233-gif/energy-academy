import React, { useCallback, useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { History, Lock, RefreshCw, RotateCcw, Trash2 } from 'lucide-react';
import {
  deleteCalculationHistory,
  getCalculationHistory,
  type CalculationHistoryItem,
} from '../../../api/calculators';
import { extractApiError } from '../../../api/client';
import type { ModuleType } from '../../../api/courses';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { LoadingSkeleton } from '../../../components/ui/LoadingSkeleton';
import { useToast } from '../../../components/ui/ToastProvider';
import { useAuth } from '../../../context/AuthContext';
import { useI18n } from '../../../i18n/I18nContext';
import { SHARED_I18N } from './sharedI18n';

export interface ModuleHistoryTabProps {
  moduleType: ModuleType;
  refreshTrigger?: number;
  onReloadInputs: (inputs: Record<string, unknown>) => void;
  formatInputsSummary: (inputs: Record<string, unknown>) => string;
  formatOutputsSummary: (outputs: Record<string, unknown>) => string;
}

export const ModuleHistoryTab: React.FC<ModuleHistoryTabProps> = ({
  moduleType,
  refreshTrigger = 0,
  onReloadInputs,
  formatInputsSummary,
  formatOutputsSummary,
}) => {
  const { lang, t } = useI18n();
  const { isAuthenticated } = useAuth();
  const toast = useToast();
  const s = SHARED_I18N[lang];

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [items, setItems] = useState<CalculationHistoryItem[]>([]);
  const [deletingId, setDeletingId] = useState<string | null>(null);

  const loadHistory = useCallback(async () => {
    if (!isAuthenticated) {
      setItems([]);
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const res = await getCalculationHistory({
        module_type: moduleType,
        limit: 20,
        offset: 0,
      });
      setItems(Array.isArray(res.items) ? res.items : []);
    } catch (err) {
      setError(extractApiError(err, t.errors.generic));
    } finally {
      setLoading(false);
    }
  }, [isAuthenticated, moduleType, t.errors.generic]);

  useEffect(() => {
    void loadHistory();
  }, [loadHistory, refreshTrigger]);

  const handleDelete = async (calcId: string) => {
    setDeletingId(calcId);
    try {
      await deleteCalculationHistory(calcId);
      setItems((prev) => prev.filter((item) => item.id !== calcId));
      toast.success(s.deletedToast);
    } catch (err) {
      toast.error(extractApiError(err, t.errors.generic));
    } finally {
      setDeletingId(null);
    }
  };

  if (!isAuthenticated) {
    return (
      <div
        data-testid={`history-unauth-${moduleType}`}
        className="flex flex-col items-center justify-center rounded-xl border border-slate-200 bg-white/95 px-6 py-12 text-center shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
      >
        <div className="mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-amber-500/15 text-amber-500">
          <Lock className="h-6 w-6" />
        </div>
        <h3 className="text-lg font-bold text-slate-900 dark:text-white">{s.loginPromptTitle}</h3>
        <p className="mt-1.5 max-w-md text-sm text-slate-600 dark:text-slate-400">
          {s.loginPromptDesc}
        </p>
        <Link
          to="/login"
          className="mt-5 inline-flex items-center gap-2 rounded-lg bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 transition hover:bg-amber-400"
        >
          {s.goToLogin}
        </Link>
      </div>
    );
  }

  return (
    <div
      data-testid={`history-tab-${moduleType}`}
      className="rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
    >
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h3 className="flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
            <History className="h-5 w-5 text-amber-500" />
            {s.historyTitle}
          </h3>
          <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">{s.historySubtitle}</p>
        </div>
        <button
          type="button"
          onClick={() => void loadHistory()}
          disabled={loading}
          className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:opacity-50 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
        >
          <RefreshCw className={`h-3.5 w-3.5 ${loading ? 'animate-spin' : ''}`} />
          {s.refreshHistory}
        </button>
      </div>

      {error && <AlertBanner variant="error" message={error} className="mb-4" />}

      {loading ? (
        <LoadingSkeleton lines={4} />
      ) : items.length === 0 ? (
        <div className="rounded-lg border border-dashed border-slate-300 py-10 text-center text-sm text-slate-500 dark:border-slate-700 dark:text-slate-400">
          {t.calc.historyEmpty}
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead>
              <tr className="border-b border-slate-200 text-xs uppercase tracking-wider text-slate-500 dark:border-slate-800 dark:text-slate-400">
                <th className="py-2.5 pr-4">{s.savedAt}</th>
                <th className="py-2.5 pr-4">{s.parametersSummary}</th>
                <th className="py-2.5 pr-4">{s.resultsSummary}</th>
                <th className="py-2.5 text-right">{s.actions}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/80">
              {items.map((item) => (
                <tr key={item.id} className="hover:bg-slate-50/80 dark:hover:bg-slate-800/40">
                  <td className="whitespace-nowrap py-3 pr-4 font-mono text-xs text-slate-500 tabular-nums dark:text-slate-400">
                    {new Date(item.created_at).toLocaleString()}
                  </td>
                  <td className="py-3 pr-4 font-mono text-xs text-slate-700 dark:text-slate-300">
                    {formatInputsSummary(item.inputs)}
                  </td>
                  <td className="py-3 pr-4 font-mono text-xs font-semibold text-slate-900 dark:text-white">
                    {formatOutputsSummary(item.outputs)}
                  </td>
                  <td className="whitespace-nowrap py-3 text-right">
                    <div className="inline-flex items-center gap-2">
                      <button
                        type="button"
                        data-testid={`reload-history-${item.id}`}
                        onClick={() => {
                          onReloadInputs(item.inputs);
                          toast.info(s.reloadedToast);
                        }}
                        className="inline-flex items-center gap-1 rounded-md border border-amber-500/40 bg-amber-500/10 px-2.5 py-1 text-xs font-semibold text-amber-700 hover:bg-amber-500/20 dark:text-amber-300"
                      >
                        <RotateCcw className="h-3.5 w-3.5" />
                        {s.reloadParams}
                      </button>
                      <button
                        type="button"
                        data-testid={`delete-history-${item.id}`}
                        disabled={deletingId === item.id}
                        onClick={() => void handleDelete(item.id)}
                        className="inline-flex items-center gap-1 rounded-md border border-rose-500/30 bg-rose-500/10 px-2.5 py-1 text-xs font-semibold text-rose-700 hover:bg-rose-500/20 disabled:opacity-50 dark:text-rose-300"
                      >
                        <Trash2 className="h-3.5 w-3.5" />
                        {t.common.delete}
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};
