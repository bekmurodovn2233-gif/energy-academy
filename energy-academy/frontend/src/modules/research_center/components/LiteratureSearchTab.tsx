import React, { useState } from 'react';
import {
  BookOpen,
  ExternalLink,
  FileDown,
  Languages,
  Loader2,
  Play,
  Search,
} from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  researchApi,
  type CandidatePublicationItem,
  type ResearchCategory,
  type ResearchSearchResponse,
} from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import {
  formatExternalHref,
  getStatusBadgeClass,
  RESEARCH_CATEGORIES,
  type ResearchCenterCopy,
} from '../i18n';

export interface LiteratureSearchTabProps {
  copy: ResearchCenterCopy;
  isAuthenticated: boolean;
  onRequireAuth: () => void;
  onTranslateCandidate: (item: CandidatePublicationItem) => void;
  onRunPipelineForQuery: (query: string, category: ResearchCategory | null) => void;
}

export const LiteratureSearchTab: React.FC<LiteratureSearchTabProps> = ({
  copy,
  isAuthenticated,
  onRequireAuth,
  onTranslateCandidate,
  onRunPipelineForQuery,
}) => {
  const s = copy.searchTab;
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState<ResearchCategory | ''>('');
  const [includeRu, setIncludeRu] = useState(true);
  const [includeEn, setIncludeEn] = useState(true);
  const [limit, setLimit] = useState(10);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<ResearchSearchResponse | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAuthenticated) {
      onRequireAuth();
      return;
    }
    const trimmed = query.trim();
    if (!trimmed) return;

    const languages: string[] = [];
    if (includeRu) languages.push('ru');
    if (includeEn) languages.push('en');
    if (languages.length === 0) languages.push('ru', 'en');

    setLoading(true);
    setError(null);
    try {
      const res = await researchApi.search({
        query: trimmed,
        category: category || null,
        languages,
        limit,
      });
      setResult(res);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-5" data-testid="tab-panel-search">
      <div>
        <h2 className="text-lg font-bold text-slate-900 dark:text-white">{s.title}</h2>
        <p className="text-sm text-slate-600 dark:text-slate-400">{s.subtitle}</p>
      </div>

      <form
        onSubmit={handleSubmit}
        className="space-y-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
      >
        <div className="grid grid-cols-1 gap-3 md:grid-cols-12">
          <div className="md:col-span-6">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={s.queryPlaceholder}
              aria-label={s.title}
              className="w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>
          <div className="md:col-span-3">
            <select
              value={category}
              onChange={(e) => setCategory(e.target.value as ResearchCategory | '')}
              aria-label={copy.hero.categoryLabel}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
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
              disabled={loading || !query.trim()}
              className="inline-flex w-full items-center justify-center gap-2 rounded-lg bg-amber-500 px-4 py-2.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {loading ? (
                <Loader2 className="h-4 w-4 animate-spin" />
              ) : (
                <Search className="h-4 w-4" />
              )}
              <span>{loading ? s.searchingButton : s.searchButton}</span>
            </button>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-5 pt-1 text-xs text-slate-600 dark:text-slate-300">
          <div className="flex items-center gap-3">
            <span className="font-medium text-slate-500 dark:text-slate-400">
              {s.languagesLabel}:
            </span>
            <label className="inline-flex items-center gap-1.5">
              <input
                type="checkbox"
                checked={includeRu}
                onChange={(e) => setIncludeRu(e.target.checked)}
                className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
              />
              <span>RU (Priority)</span>
            </label>
            <label className="inline-flex items-center gap-1.5">
              <input
                type="checkbox"
                checked={includeEn}
                onChange={(e) => setIncludeEn(e.target.checked)}
                className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
              />
              <span>EN</span>
            </label>
          </div>

          <label className="inline-flex items-center gap-2">
            <span className="font-medium text-slate-500 dark:text-slate-400">{s.limitLabel}:</span>
            <select
              value={limit}
              onChange={(e) => setLimit(Number(e.target.value))}
              className="rounded border border-slate-300 bg-white px-2 py-1 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              {[5, 10, 20, 30].map((n) => (
                <option key={n} value={n}>
                  {n}
                </option>
              ))}
            </select>
          </label>
        </div>
      </form>

      {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

      {result && (
        <div className="space-y-4">
          {/* Query expansion & dedup summary */}
          <div className="grid grid-cols-1 gap-3 rounded-xl border border-slate-200 bg-slate-50 p-4 text-xs dark:border-slate-800 dark:bg-slate-900/60 md:grid-cols-4">
            <div>
              <span className="text-slate-500 dark:text-slate-400">{s.ruQueryLabel}:</span>
              <p className="mt-0.5 font-medium text-slate-900 dark:text-white">{result.ru_query}</p>
            </div>
            <div>
              <span className="text-slate-500 dark:text-slate-400">{s.enQueryLabel}:</span>
              <p className="mt-0.5 font-medium text-slate-900 dark:text-white">{result.en_query}</p>
            </div>
            <div>
              <span className="text-slate-500 dark:text-slate-400">{s.totalFoundLabel}:</span>
              <p className="mt-0.5 font-mono text-base font-bold text-amber-600 dark:text-amber-400">
                {result.total}
              </p>
            </div>
            <div>
              <span className="text-slate-500 dark:text-slate-400">
                {s.duplicatesRemovedLabel}:
              </span>
              <p className="mt-0.5 font-mono text-base font-bold text-emerald-600 dark:text-emerald-400">
                {result.duplicates_removed}
              </p>
            </div>
          </div>

          {/* Provider statuses */}
          {result.provider_statuses.length > 0 && (
            <div>
              <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                {s.providerStatusTitle}
              </h3>
              <div className="flex flex-wrap gap-2">
                {result.provider_statuses.map((ps, idx) => (
                  <span
                    key={`${ps.provider}-${ps.language}-${idx}`}
                    className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 text-xs font-medium ${getStatusBadgeClass(
                      ps.status
                    )}`}
                  >
                    <span className="font-semibold">{ps.provider}</span>
                    <span className="uppercase opacity-75">({ps.language})</span>
                    <span className="font-mono">{ps.count}</span>
                    <span className="font-mono opacity-70">{ps.latency_ms}ms</span>
                  </span>
                ))}
              </div>
            </div>
          )}

          {/* Candidate publications list */}
          <div className="space-y-3">
            {result.items.map((item, idx) => (
              <div
                key={`${item.doi_or_url}-${idx}`}
                className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm transition-colors hover:border-amber-500/40 dark:border-slate-800 dark:bg-slate-900"
              >
                <div className="flex flex-wrap items-start justify-between gap-2">
                  <div className="min-w-0 flex-1">
                    <h4 className="text-sm font-bold text-slate-900 dark:text-white">
                      {item.original_title || item.title}
                    </h4>
                    <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                      {item.authors.length > 0 ? item.authors.slice(0, 4).join(', ') : 'Unknown authors'}
                      {item.publication_year ? ` · ${item.publication_year}` : ''}
                      {item.publisher ? ` · ${item.publisher}` : ''}
                    </p>
                  </div>
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span className="rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 font-mono text-[11px] uppercase text-slate-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
                      {item.language}
                    </span>
                    <span className="rounded-full border border-sky-500/30 bg-sky-500/10 px-2 py-0.5 text-[11px] font-medium text-sky-700 dark:text-sky-300">
                      {item.source_provider}
                    </span>
                    {item.is_oa && (
                      <span className="rounded-full border border-emerald-500/30 bg-emerald-500/10 px-2 py-0.5 text-[11px] font-medium text-emerald-700 dark:text-emerald-300">
                        {s.openAccessBadge}
                      </span>
                    )}
                    {item.license_info && (
                      <span className="rounded-full border border-amber-500/30 bg-amber-500/10 px-2 py-0.5 text-[11px] text-amber-700 dark:text-amber-300">
                        {item.license_info}
                      </span>
                    )}
                  </div>
                </div>

                {item.abstract_original && (
                  <p className="mt-2 line-clamp-3 text-xs leading-relaxed text-slate-600 dark:text-slate-300">
                    {item.abstract_original}
                  </p>
                )}

                <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-slate-100 pt-2.5 text-xs dark:border-slate-800">
                  <div className="flex items-center gap-3 text-slate-500 dark:text-slate-400">
                    <span>
                      {s.citationsCountLabel}: <strong className="font-mono">{item.citations_count}</strong>
                    </span>
                    <span className="uppercase">{item.document_type}</span>
                  </div>

                  <div className="flex flex-wrap items-center gap-2">
                    <a
                      href={formatExternalHref(item.doi_or_url || item.url)}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1 font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                    >
                      <ExternalLink className="h-3.5 w-3.5" />
                      <span>{s.openDoiBtn}</span>
                    </a>
                    {item.pdf_url && (
                      <a
                        href={formatExternalHref(item.pdf_url)}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-1 rounded-lg border border-emerald-500/30 bg-emerald-500/10 px-2.5 py-1 font-medium text-emerald-700 hover:bg-emerald-500/20 dark:text-emerald-300"
                      >
                        <FileDown className="h-3.5 w-3.5" />
                        <span>{s.openPdfBtn}</span>
                      </a>
                    )}
                    <button
                      type="button"
                      onClick={() => onTranslateCandidate(item)}
                      className="inline-flex items-center gap-1 rounded-lg border border-cyan-500/30 bg-cyan-500/10 px-2.5 py-1 font-medium text-cyan-700 hover:bg-cyan-500/20 dark:text-cyan-300"
                    >
                      <Languages className="h-3.5 w-3.5" />
                      <span>{s.translateExcerptBtn}</span>
                    </button>
                    <button
                      type="button"
                      onClick={() =>
                        onRunPipelineForQuery(item.original_title || item.title, category || null)
                      }
                      className="inline-flex items-center gap-1 rounded-lg bg-amber-500/15 px-2.5 py-1 font-medium text-amber-700 hover:bg-amber-500/25 dark:text-amber-300"
                    >
                      <Play className="h-3.5 w-3.5" />
                      <span>{s.runPipelineBtn}</span>
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {!result && !loading && (
        <div className="flex flex-col items-center justify-center rounded-xl border border-dashed border-slate-300 py-10 text-center text-sm text-slate-500 dark:border-slate-700 dark:text-slate-400">
          <BookOpen className="mb-2 h-8 w-8 text-amber-500/70" />
          <p>{s.emptyState}</p>
        </div>
      )}
    </div>
  );
};
