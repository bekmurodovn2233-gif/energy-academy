import React, { useState } from 'react';
import { Bot, ExternalLink, Eye, Loader2, Send, Trash2 } from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  researchApi,
  type LangCode,
  type RAGQueryResponse,
  type ResearchCategory,
} from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { MessageRenderer } from '../../ai_tutor/MessageRenderer';
import { formatExternalHref, RESEARCH_CATEGORIES, type ResearchCenterCopy } from '../i18n';

export interface RagTutorTabProps {
  copy: ResearchCenterCopy;
  lang: LangCode;
  isAuthenticated: boolean;
  onRequireAuth: () => void;
  onInspectDocument: (documentId: string) => void;
}

interface TutorTurn {
  id: string;
  question: string;
  response: RAGQueryResponse;
}

export const RagTutorTab: React.FC<RagTutorTabProps> = ({
  copy,
  lang,
  isAuthenticated,
  onRequireAuth,
  onInspectDocument,
}) => {
  const tt = copy.tutorTab;
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState<ResearchCategory | ''>('');
  const [topK, setTopK] = useState(5);
  const [autoDiscover, setAutoDiscover] = useState(false);
  const [turns, setTurns] = useState<TutorTurn[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAuthenticated) {
      onRequireAuth();
      return;
    }
    const trimmed = query.trim();
    if (!trimmed) return;

    setLoading(true);
    setError(null);
    try {
      const response = await researchApi.tutorQuery({
        query: trimmed,
        lang,
        category: category || null,
        top_k: topK,
        auto_discover_if_sparse: autoDiscover,
      });
      setTurns((prev) => [
        ...prev,
        {
          id: `${Date.now()}-${prev.length}`,
          question: trimmed,
          response,
        },
      ]);
      setQuery('');
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4" data-testid="tab-panel-tutor">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-bold text-slate-900 dark:text-white">{tt.title}</h2>
          <p className="text-sm text-slate-600 dark:text-slate-400">{tt.subtitle}</p>
        </div>
        {turns.length > 0 && (
          <button
            type="button"
            onClick={() => setTurns([])}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300 px-3 py-1.5 text-xs font-medium text-slate-600 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
          >
            <Trash2 className="h-3.5 w-3.5" />
            <span>{tt.clearBtn}</span>
          </button>
        )}
      </div>

      {/* Thread */}
      {turns.length === 0 ? (
        <div className="flex flex-col items-center justify-center rounded-xl border border-dashed border-slate-300 py-10 text-center text-sm text-slate-500 dark:border-slate-700 dark:text-slate-400">
          <Bot className="mb-2 h-8 w-8 text-cyan-500/80" />
          <p>{tt.emptyState}</p>
        </div>
      ) : (
        <div className="space-y-4">
          {turns.map((turn) => (
            <div
              key={turn.id}
              className="space-y-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900"
            >
              <div className="rounded-lg bg-slate-100 px-3.5 py-2.5 text-sm font-semibold text-slate-900 dark:bg-slate-800 dark:text-white">
                {turn.question}
              </div>

              <div className="flex flex-wrap items-center gap-2 text-[11px]">
                <span className="rounded-full border border-cyan-500/30 bg-cyan-500/10 px-2.5 py-0.5 font-mono text-cyan-700 dark:text-cyan-300">
                  {tt.chunksUsedLabel}: {turn.response.retrieved_chunks_count}
                </span>
                <span className="rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 font-mono text-slate-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
                  {turn.response.engine_used}
                </span>
                <span className="rounded-full border border-indigo-500/30 bg-indigo-500/10 px-2.5 py-0.5 font-mono text-indigo-700 dark:text-indigo-300">
                  {turn.response.ai_mode}
                </span>
                {turn.response.auto_discovered && (
                  <span className="rounded-full border border-emerald-500/30 bg-emerald-500/10 px-2.5 py-0.5 text-emerald-700 dark:text-emerald-300">
                    {copy.hero.autoDiscoveredLabel}
                  </span>
                )}
              </div>

              <MessageRenderer content={turn.response.answer} />

              {turn.response.citations.length > 0 && (
                <div className="border-t border-slate-100 pt-3 dark:border-slate-800">
                  <h4 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                    {tt.citationsTitle} ({turn.response.citations.length})
                  </h4>
                  <div className="grid grid-cols-1 gap-2 md:grid-cols-2">
                    {turn.response.citations.map((cit) => (
                      <div
                        key={`${turn.id}-${cit.document_id}-${cit.index}`}
                        className="rounded-lg border border-slate-200 bg-slate-50/70 p-2.5 text-xs dark:border-slate-800 dark:bg-slate-950/60"
                      >
                        <div className="flex items-start justify-between gap-2">
                          <span className="font-mono font-bold text-amber-600 dark:text-amber-400">
                            [{cit.index}]
                          </span>
                          <div className="min-w-0 flex-1">
                            <p className="font-semibold text-slate-900 dark:text-white">
                              {cit.original_title || cit.title}
                            </p>
                            <p className="mt-0.5 text-[11px] text-slate-500 dark:text-slate-400">
                              {cit.authors.slice(0, 3).join(', ')}
                              {cit.publication_year ? ` (${cit.publication_year})` : ''} ·{' '}
                              {cit.chapter_page_ref}
                            </p>
                          </div>
                        </div>
                        <div className="mt-2 flex items-center gap-2">
                          <button
                            type="button"
                            onClick={() => onInspectDocument(cit.document_id)}
                            className="inline-flex items-center gap-1 rounded bg-amber-500/15 px-2 py-0.5 font-medium text-amber-700 hover:bg-amber-500/25 dark:text-amber-300"
                          >
                            <Eye className="h-3 w-3" />
                            <span>{copy.hero.inspectDocument}</span>
                          </button>
                          <a
                            href={formatExternalHref(cit.doi_or_url || cit.url)}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1 text-slate-600 hover:underline dark:text-slate-300"
                          >
                            <ExternalLink className="h-3 w-3" />
                            <span>{copy.hero.openSource}</span>
                          </a>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

      <form
        onSubmit={handleSubmit}
        className="space-y-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
      >
        <div className="flex flex-col gap-2 sm:flex-row">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder={tt.queryPlaceholder}
            aria-label={tt.title}
            className="flex-1 rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
          />
          <button
            type="submit"
            disabled={loading || !query.trim()}
            className="inline-flex items-center justify-center gap-2 rounded-lg bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? <Loader2 className="h-4 w-4 animate-spin" /> : <Send className="h-4 w-4" />}
            <span>{loading ? tt.askingBtn : tt.askBtn}</span>
          </button>
        </div>

        <div className="flex flex-wrap items-center gap-4 text-xs text-slate-600 dark:text-slate-300">
          <select
            value={category}
            onChange={(e) => setCategory(e.target.value as ResearchCategory | '')}
            className="rounded-lg border border-slate-300 bg-white px-2.5 py-1.5 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
          >
            <option value="">{copy.allCategories}</option>
            {RESEARCH_CATEGORIES.map((cat) => (
              <option key={cat} value={cat}>
                {copy.categories[cat]}
              </option>
            ))}
          </select>

          <label className="inline-flex items-center gap-1.5">
            <span>{tt.topKLabel}:</span>
            <select
              value={topK}
              onChange={(e) => setTopK(Number(e.target.value))}
              className="rounded border border-slate-300 bg-white px-2 py-1 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              {[3, 5, 8, 10, 15].map((k) => (
                <option key={k} value={k}>
                  {k}
                </option>
              ))}
            </select>
          </label>

          <label className="inline-flex items-center gap-1.5">
            <input
              type="checkbox"
              checked={autoDiscover}
              onChange={(e) => setAutoDiscover(e.target.checked)}
              className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
            />
            <span>{tt.autoDiscoverLabel}</span>
          </label>
        </div>
      </form>
    </div>
  );
};
