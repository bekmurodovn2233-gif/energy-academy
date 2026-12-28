import React, { useCallback, useEffect, useState } from 'react';
import { ChevronDown, ChevronUp, History, Loader2, RefreshCw } from 'lucide-react';
import { extractApiError } from '../../../api/client';
import { researchApi, type TranslateResponse } from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { getCopyrightBadgeClass, type ResearchCenterCopy } from '../i18n';

export interface TranslationHistoryTabProps {
  copy: ResearchCenterCopy;
  isAuthenticated: boolean;
  isAdmin: boolean;
}

const PAGE_SIZE = 10;

export const TranslationHistoryTab: React.FC<TranslationHistoryTabProps> = ({
  copy,
  isAuthenticated,
  isAdmin,
}) => {
  const h = copy.historyTab;
  const [items, setItems] = useState<TranslateResponse[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [allUsers, setAllUsers] = useState(false);
  const [expandedId, setExpandedId] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadHistory = useCallback(async () => {
    if (!isAuthenticated) return;
    setLoading(true);
    setError(null);
    try {
      const res = await researchApi.listTranslations({
        limit: PAGE_SIZE,
        offset,
        all_users: isAdmin ? allUsers : undefined,
      });
      setItems(res.items);
      setTotal(res.total);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoading(false);
    }
  }, [isAuthenticated, offset, allUsers, isAdmin, copy.common.errorFallback]);

  useEffect(() => {
    void loadHistory();
  }, [loadHistory]);

  return (
    <div className="space-y-4" data-testid="tab-panel-history">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-bold text-slate-900 dark:text-white">{h.title}</h2>
          <p className="text-sm text-slate-600 dark:text-slate-400">{h.subtitle}</p>
        </div>
        <div className="flex items-center gap-3">
          {isAdmin && (
            <label className="inline-flex items-center gap-1.5 text-xs text-slate-700 dark:text-slate-300">
              <input
                type="checkbox"
                checked={allUsers}
                onChange={(e) => {
                  setOffset(0);
                  setAllUsers(e.target.checked);
                }}
                className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
              />
              <span>{h.allUsersLabel}</span>
            </label>
          )}
          <button
            type="button"
            onClick={() => void loadHistory()}
            disabled={loading || !isAuthenticated}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:opacity-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200"
          >
            <RefreshCw className={`h-3.5 w-3.5 ${loading ? 'animate-spin' : ''}`} />
            <span>{h.refreshBtn}</span>
          </button>
        </div>
      </div>

      {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

      {loading && (
        <div className="flex items-center justify-center gap-2 py-8 text-sm text-slate-500">
          <Loader2 className="h-5 w-5 animate-spin text-amber-500" />
          <span>{copy.common.loading}</span>
        </div>
      )}

      {!loading && items.length === 0 && (
        <div className="flex flex-col items-center justify-center rounded-xl border border-dashed border-slate-300 py-10 text-center text-sm text-slate-500 dark:border-slate-700 dark:text-slate-400">
          <History className="mb-2 h-8 w-8 text-amber-500/70" />
          <p>{h.emptyState}</p>
        </div>
      )}

      {!loading && items.length > 0 && (
        <div className="space-y-3">
          {items.map((item) => {
            const isExpanded = expandedId === item.id;
            return (
              <div
                key={item.id}
                className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900"
              >
                <div className="flex flex-wrap items-start justify-between gap-2">
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-center gap-2 text-xs">
                      <span className="rounded bg-slate-100 px-2 py-0.5 font-mono font-semibold uppercase text-slate-700 dark:bg-slate-800 dark:text-slate-200">
                        {item.source_lang} → {item.target_lang}
                      </span>
                      <span
                        className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${getCopyrightBadgeClass(
                          item.copyright_mode
                        )}`}
                      >
                        {copy.copyrightModes[item.copyright_mode] ?? item.copyright_mode}
                      </span>
                      <span className="rounded-full border border-slate-200 bg-slate-50 px-2 py-0.5 font-mono text-[11px] text-slate-600 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
                        {item.engine_used}
                      </span>
                      <span className="text-[11px] text-slate-400">
                        {new Date(item.created_at).toLocaleString()}
                      </span>
                    </div>
                    <p className="mt-2 line-clamp-2 text-sm text-slate-800 dark:text-slate-200">
                      {item.translated_text}
                    </p>
                  </div>

                  <button
                    type="button"
                    onClick={() => setExpandedId(isExpanded ? null : item.id)}
                    className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1 text-xs font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                  >
                    <span>{isExpanded ? h.collapseBtn : h.expandBtn}</span>
                    {isExpanded ? (
                      <ChevronUp className="h-3.5 w-3.5" />
                    ) : (
                      <ChevronDown className="h-3.5 w-3.5" />
                    )}
                  </button>
                </div>

                {isExpanded && (
                  <div className="mt-3 space-y-3 border-t border-slate-100 pt-3 dark:border-slate-800">
                    <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
                      <div className="rounded-lg bg-slate-50 p-3 text-xs dark:bg-slate-950/60">
                        <p className="mb-1 font-semibold uppercase text-slate-500">
                          {h.sourceTextLabel}
                        </p>
                        <p className="whitespace-pre-wrap text-slate-700 dark:text-slate-300">
                          {item.source_text}
                        </p>
                      </div>
                      <div className="rounded-lg border border-amber-500/20 bg-amber-500/5 p-3 text-xs">
                        <p className="mb-1 font-semibold uppercase text-amber-700 dark:text-amber-300">
                          {h.translatedTextLabel}
                        </p>
                        <p className="whitespace-pre-wrap text-slate-900 dark:text-white">
                          {item.translated_text}
                        </p>
                      </div>
                    </div>

                    {(item.preserved_formulas.length > 0 || item.preserved_si_units.length > 0) && (
                      <div className="flex flex-wrap gap-1.5 text-xs">
                        {item.preserved_formulas.map((f, idx) => (
                          <code
                            key={`f-${idx}`}
                            className="rounded bg-slate-900 px-2 py-0.5 font-mono text-[11px] text-cyan-300"
                          >
                            {f}
                          </code>
                        ))}
                        {item.preserved_si_units.map((u, idx) => (
                          <span
                            key={`u-${idx}`}
                            className="rounded border border-emerald-500/30 bg-emerald-500/10 px-2 py-0.5 font-mono text-[11px] text-emerald-700 dark:text-emerald-300"
                          >
                            {u}
                          </span>
                        ))}
                      </div>
                    )}

                    {item.terminology_pairs.length > 0 && (
                      <div className="flex flex-wrap gap-1.5 text-[11px]">
                        {item.terminology_pairs.map((p, idx) => (
                          <span
                            key={idx}
                            className="rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 text-slate-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300"
                          >
                            {p.ru ?? p.source} → <strong>{p.uz ?? p.target}</strong>
                          </span>
                        ))}
                      </div>
                    )}
                  </div>
                )}
              </div>
            );
          })}

          {total > PAGE_SIZE && (
            <div className="flex items-center justify-between pt-2 text-xs text-slate-600 dark:text-slate-400">
              <span>
                {copy.libraryTab.showingLabel} {offset + 1}–{Math.min(offset + PAGE_SIZE, total)} /{' '}
                {total}
              </span>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  disabled={offset === 0}
                  onClick={() => setOffset((prev) => Math.max(0, prev - PAGE_SIZE))}
                  className="rounded-lg border border-slate-300 px-3 py-1 disabled:opacity-40 dark:border-slate-700"
                >
                  {copy.libraryTab.prevPage}
                </button>
                <button
                  type="button"
                  disabled={offset + PAGE_SIZE >= total}
                  onClick={() => setOffset((prev) => prev + PAGE_SIZE)}
                  className="rounded-lg border border-slate-300 px-3 py-1 disabled:opacity-40 dark:border-slate-700"
                >
                  {copy.libraryTab.nextPage}
                </button>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
