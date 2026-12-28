import React, { useCallback, useEffect, useState } from 'react';
import { Database, Eye, Loader2, Search } from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  researchApi,
  type KBSearchHitItem,
  type ResearchCategory,
  type ResearchDocumentSummary,
} from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { getCopyrightBadgeClass, RESEARCH_CATEGORIES, type ResearchCenterCopy } from '../i18n';

export interface KnowledgeBaseTabProps {
  copy: ResearchCenterCopy;
  isAuthenticated: boolean;
  onRequireAuth: () => void;
  onInspectDocument: (documentId: string) => void;
}

export const KnowledgeBaseTab: React.FC<KnowledgeBaseTabProps> = ({
  copy,
  isAuthenticated,
  onRequireAuth,
  onInspectDocument,
}) => {
  const kb = copy.kbTab;
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState<ResearchCategory | ''>('');
  const [language, setLanguage] = useState('');
  const [verifiedOnly, setVerifiedOnly] = useState(true);
  const [hits, setHits] = useState<KBSearchHitItem[]>([]);
  const [hasSearched, setHasSearched] = useState(false);
  const [verifiedDocs, setVerifiedDocs] = useState<ResearchDocumentSummary[]>([]);
  const [loadingSearch, setLoadingSearch] = useState(false);
  const [loadingDocs, setLoadingDocs] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadVerifiedDocs = useCallback(async () => {
    if (!isAuthenticated) return;
    setLoadingDocs(true);
    try {
      const res = await researchApi.listDocuments({ verified_only: true, limit: 8, offset: 0 });
      setVerifiedDocs(res.items);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoadingDocs(false);
    }
  }, [isAuthenticated, copy.common.errorFallback]);

  useEffect(() => {
    void loadVerifiedDocs();
  }, [loadVerifiedDocs]);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAuthenticated) {
      onRequireAuth();
      return;
    }
    const trimmed = query.trim();
    if (!trimmed) return;

    setLoadingSearch(true);
    setError(null);
    setHasSearched(true);
    try {
      const res = await researchApi.searchKnowledgeBase({
        query: trimmed,
        category: category || null,
        language: language || null,
        verified_only: verifiedOnly,
        limit: 10,
      });
      setHits(res.items);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoadingSearch(false);
    }
  };

  return (
    <div className="space-y-5" data-testid="tab-panel-kb">
      <div>
        <h2 className="text-lg font-bold text-slate-900 dark:text-white">{kb.title}</h2>
        <p className="text-sm text-slate-600 dark:text-slate-400">{kb.subtitle}</p>
      </div>

      <form
        onSubmit={handleSearch}
        className="space-y-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
      >
        <div className="grid grid-cols-1 gap-3 md:grid-cols-12">
          <div className="md:col-span-6">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={kb.queryPlaceholder}
              aria-label={kb.title}
              className="w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>
          <div className="md:col-span-3">
            <select
              value={category}
              onChange={(e) => setCategory(e.target.value as ResearchCategory | '')}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2.5 text-sm dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              <option value="">{copy.allCategories}</option>
              {RESEARCH_CATEGORIES.map((cat) => (
                <option key={cat} value={cat}>
                  {copy.categories[cat]}
                </option>
              ))}
            </select>
          </div>
          <div className="md:col-span-3">
            <button
              type="submit"
              disabled={loadingSearch || !query.trim()}
              className="inline-flex w-full items-center justify-center gap-2 rounded-lg bg-amber-500 px-4 py-2.5 text-sm font-semibold text-slate-950 hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {loadingSearch ? (
                <Loader2 className="h-4 w-4 animate-spin" />
              ) : (
                <Search className="h-4 w-4" />
              )}
              <span>{loadingSearch ? kb.searchingBtn : kb.searchBtn}</span>
            </button>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-4 text-xs text-slate-600 dark:text-slate-300">
          <select
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
            className="rounded-lg border border-slate-300 bg-white px-2.5 py-1.5 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
          >
            <option value="">{copy.libraryTab.allLanguages}</option>
            <option value="ru">RU</option>
            <option value="en">EN</option>
            <option value="uz">UZ</option>
          </select>

          <label className="inline-flex items-center gap-1.5">
            <input
              type="checkbox"
              checked={verifiedOnly}
              onChange={(e) => setVerifiedOnly(e.target.checked)}
              className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
            />
            <span>{kb.verifiedOnlyLabel}</span>
          </label>
        </div>
      </form>

      {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

      {/* Hybrid pgvector + FTS search hits */}
      {hasSearched && !loadingSearch && hits.length === 0 && (
        <p className="text-center text-sm text-slate-500 dark:text-slate-400">{kb.emptyHits}</p>
      )}

      {hits.length > 0 && (
        <div className="space-y-3">
          {hits.map((hit) => (
            <div
              key={hit.chunk_id}
              className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900"
            >
              <div className="flex flex-wrap items-start justify-between gap-2">
                <div>
                  <h3 className="text-sm font-bold text-slate-900 dark:text-white">
                    {hit.original_title}
                  </h3>
                  {hit.uzbek_title && (
                    <p className="text-xs font-medium text-amber-700 dark:text-amber-300">
                      {hit.uzbek_title}
                    </p>
                  )}
                  <p className="mt-0.5 text-[11px] text-slate-500 dark:text-slate-400">
                    {hit.chapter_title || 'Main Section'}
                    {hit.page_start !== null
                      ? ` · p. ${hit.page_start}${hit.page_end && hit.page_end !== hit.page_start ? `–${hit.page_end}` : ''}`
                      : ''}
                  </p>
                </div>

                {/* Hybrid scores */}
                <div className="flex flex-wrap items-center gap-1.5 font-mono text-[11px]">
                  <span className="rounded-full border border-amber-500/30 bg-amber-500/10 px-2 py-0.5 font-semibold text-amber-700 dark:text-amber-300">
                    {kb.rrfScoreLabel}: {hit.rrf_score.toFixed(4)}
                  </span>
                  {hit.vector_distance !== null && (
                    <span className="rounded-full border border-cyan-500/30 bg-cyan-500/10 px-2 py-0.5 text-cyan-700 dark:text-cyan-300">
                      {kb.vectorDistanceLabel}: {hit.vector_distance.toFixed(4)}
                    </span>
                  )}
                  {hit.fts_rank !== null && (
                    <span className="rounded-full border border-indigo-500/30 bg-indigo-500/10 px-2 py-0.5 text-indigo-700 dark:text-indigo-300">
                      {kb.ftsRankLabel}: {hit.fts_rank.toFixed(4)}
                    </span>
                  )}
                </div>
              </div>

              <p className="mt-2 whitespace-pre-wrap text-xs leading-relaxed text-slate-700 dark:text-slate-300">
                {hit.content_uzbek || hit.content_original}
              </p>

              {hit.formulas.length > 0 && (
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {hit.formulas.map((f, idx) => (
                    <code
                      key={idx}
                      className="rounded bg-slate-900 px-1.5 py-0.5 font-mono text-[11px] text-cyan-300"
                    >
                      {typeof f.expression === 'string'
                        ? f.expression
                        : typeof f.formula === 'string'
                          ? f.formula
                          : JSON.stringify(f)}
                    </code>
                  ))}
                </div>
              )}

              <div className="mt-3 flex justify-end border-t border-slate-100 pt-2 dark:border-slate-800">
                <button
                  type="button"
                  onClick={() => onInspectDocument(hit.document_id)}
                  className="inline-flex items-center gap-1 rounded-lg bg-amber-500/15 px-3 py-1 text-xs font-semibold text-amber-700 hover:bg-amber-500/25 dark:text-amber-300"
                >
                  <Eye className="h-3.5 w-3.5" />
                  <span>{kb.openDocumentBtn}</span>
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Quick list of verified documents */}
      <div className="space-y-2.5 pt-2">
        <h3 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
          <Database className="h-4 w-4 text-emerald-500" />
          <span>
            {kb.verifiedDocsHeading} ({verifiedDocs.length})
          </span>
        </h3>

        {loadingDocs ? (
          <div className="flex items-center gap-2 text-xs text-slate-500">
            <Loader2 className="h-4 w-4 animate-spin text-amber-500" />
            <span>{copy.common.loading}</span>
          </div>
        ) : verifiedDocs.length === 0 ? (
          <p className="text-xs text-slate-500 dark:text-slate-400">{kb.emptyVerifiedDocs}</p>
        ) : (
          <div className="grid grid-cols-1 gap-2.5 md:grid-cols-2">
            {verifiedDocs.map((doc) => (
              <div
                key={doc.id}
                className="flex items-center justify-between gap-2 rounded-xl border border-slate-200 bg-white p-3 text-xs dark:border-slate-800 dark:bg-slate-900"
              >
                <div className="min-w-0 flex-1">
                  <p className="truncate font-semibold text-slate-900 dark:text-white">
                    {doc.original_title}
                  </p>
                  <div className="mt-1 flex flex-wrap items-center gap-1.5">
                    <span className="font-mono text-[11px] uppercase text-slate-500">
                      {doc.language}
                    </span>
                    <span
                      className={`rounded-full border px-2 py-0.5 text-[10px] ${getCopyrightBadgeClass(
                        doc.copyright_mode
                      )}`}
                    >
                      {copy.copyrightModes[doc.copyright_mode as keyof typeof copy.copyrightModes] ??
                        doc.copyright_mode}
                    </span>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => onInspectDocument(doc.id)}
                  className="shrink-0 rounded-lg border border-slate-200 px-2.5 py-1 font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                >
                  {kb.openDocumentBtn}
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
