import React, { useCallback, useEffect, useState } from 'react';
import { BookMarked, ExternalLink, Eye, FileText, Loader2, RefreshCw, Search } from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  researchApi,
  type CopyrightMode,
  type ResearchCategory,
  type ResearchDocumentSummary,
} from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import {
  formatExternalHref,
  getCopyrightBadgeClass,
  getStatusBadgeClass,
  RESEARCH_CATEGORIES,
  type ResearchCenterCopy,
} from '../i18n';

export interface DocumentsLibraryTabProps {
  documentType: 'book' | 'paper';
  copy: ResearchCenterCopy;
  isAuthenticated: boolean;
  onInspectDocument: (documentId: string) => void;
}

const PAGE_SIZE = 10;

export const DocumentsLibraryTab: React.FC<DocumentsLibraryTabProps> = ({
  documentType,
  copy,
  isAuthenticated,
  onInspectDocument,
}) => {
  const lib = copy.libraryTab;
  const [items, setItems] = useState<ResearchDocumentSummary[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [q, setQ] = useState('');
  const [category, setCategory] = useState<ResearchCategory | ''>('');
  const [language, setLanguage] = useState('');
  const [verificationStatus, setVerificationStatus] = useState('');
  const [copyrightMode, setCopyrightMode] = useState<CopyrightMode | ''>('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchDocuments = useCallback(async () => {
    if (!isAuthenticated) return;
    setLoading(true);
    setError(null);
    try {
      const res = await researchApi.listDocuments({
        document_type: documentType,
        limit: PAGE_SIZE,
        offset,
        q: q.trim() || undefined,
        category: category || undefined,
        language: language || undefined,
        verification_status: verificationStatus || undefined,
        copyright_mode: copyrightMode || undefined,
      });
      setItems(res.items);
      setTotal(res.total);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoading(false);
    }
  }, [
    isAuthenticated,
    documentType,
    offset,
    q,
    category,
    language,
    verificationStatus,
    copyrightMode,
    copy.common.errorFallback,
  ]);

  useEffect(() => {
    void fetchDocuments();
  }, [fetchDocuments]);

  const title = documentType === 'book' ? lib.booksTitle : lib.papersTitle;
  const subtitle = documentType === 'book' ? lib.booksSubtitle : lib.papersSubtitle;
  const emptyText = documentType === 'book' ? lib.emptyBooks : lib.emptyPapers;

  return (
    <div className="space-y-4" data-testid={`tab-panel-${documentType}s`}>
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-bold text-slate-900 dark:text-white">{title}</h2>
          <p className="text-sm text-slate-600 dark:text-slate-400">{subtitle}</p>
        </div>
        <button
          type="button"
          onClick={() => void fetchDocuments()}
          disabled={loading || !isAuthenticated}
          className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:opacity-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200 dark:hover:bg-slate-800"
        >
          <RefreshCw className={`h-3.5 w-3.5 ${loading ? 'animate-spin' : ''}`} />
          <span>{lib.refreshBtn}</span>
        </button>
      </div>

      {/* Filters */}
      <div className="grid grid-cols-1 gap-2.5 rounded-xl border border-slate-200 bg-white p-3.5 dark:border-slate-800 dark:bg-slate-900/90 md:grid-cols-5">
        <div className="relative md:col-span-2">
          <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
          <input
            type="text"
            value={q}
            onChange={(e) => {
              setOffset(0);
              setQ(e.target.value);
            }}
            placeholder={lib.searchPlaceholder}
            className="w-full rounded-lg border border-slate-300 bg-white py-2 pl-9 pr-3 text-xs text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
          />
        </div>
        <select
          value={category}
          onChange={(e) => {
            setOffset(0);
            setCategory(e.target.value as ResearchCategory | '');
          }}
          className="rounded-lg border border-slate-300 bg-white px-2.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
        >
          <option value="">{copy.allCategories}</option>
          {RESEARCH_CATEGORIES.map((cat) => (
            <option key={cat} value={cat}>
              {copy.categories[cat]}
            </option>
          ))}
        </select>
        <select
          value={language}
          onChange={(e) => {
            setOffset(0);
            setLanguage(e.target.value);
          }}
          className="rounded-lg border border-slate-300 bg-white px-2.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
        >
          <option value="">{lib.allLanguages}</option>
          <option value="ru">RU</option>
          <option value="en">EN</option>
          <option value="uz">UZ</option>
        </select>
        <select
          value={copyrightMode}
          onChange={(e) => {
            setOffset(0);
            setCopyrightMode(e.target.value as CopyrightMode | '');
          }}
          className="rounded-lg border border-slate-300 bg-white px-2.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
        >
          <option value="">{lib.allCopyright}</option>
          <option value="full_translation_permitted">
            {copy.copyrightModes.full_translation_permitted}
          </option>
          <option value="needs_human_review">{copy.copyrightModes.needs_human_review}</option>
          <option value="excerpt_only">{copy.copyrightModes.excerpt_only}</option>
        </select>
        <select
          value={verificationStatus}
          onChange={(e) => {
            setOffset(0);
            setVerificationStatus(e.target.value);
          }}
          aria-label={lib.allVerification}
          className="rounded-lg border border-slate-300 bg-white px-2.5 py-2 text-xs text-slate-900 dark:border-slate-700 dark:bg-slate-950 dark:text-white md:col-span-2"
        >
          <option value="">{lib.allVerification}</option>
          <option value="verified">verified</option>
          <option value="pending">pending</option>
          <option value="uncertain">uncertain</option>
        </select>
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
          {documentType === 'book' ? (
            <BookMarked className="mb-2 h-8 w-8 text-amber-500/70" />
          ) : (
            <FileText className="mb-2 h-8 w-8 text-amber-500/70" />
          )}
          <p>{emptyText}</p>
        </div>
      )}

      {!loading && items.length > 0 && (
        <div className="space-y-3">
          {items.map((doc) => (
            <div
              key={doc.id}
              className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900"
            >
              <div className="flex flex-wrap items-start justify-between gap-2">
                <div className="min-w-0 flex-1">
                  <h3 className="text-sm font-bold text-slate-900 dark:text-white">
                    {doc.original_title}
                  </h3>
                  {doc.uzbek_title && (
                    <p className="mt-0.5 text-xs font-medium text-amber-700 dark:text-amber-300">
                      {doc.uzbek_title}
                    </p>
                  )}
                  <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                    {doc.authors.length > 0 ? doc.authors.join(', ') : copy.modal.notAvailable}
                    {doc.publication_year ? ` · ${doc.publication_year}` : ''}
                    {doc.publisher ? ` · ${doc.publisher}` : ''}
                  </p>
                </div>

                <div className="flex flex-wrap items-center gap-1.5">
                  <span className="rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 font-mono text-[11px] uppercase dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
                    {doc.language}
                  </span>
                  <span
                    className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${getCopyrightBadgeClass(
                      doc.copyright_mode
                    )}`}
                  >
                    {copy.copyrightModes[doc.copyright_mode as keyof typeof copy.copyrightModes] ??
                      doc.copyright_mode}
                  </span>
                  <span
                    className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${getStatusBadgeClass(
                      doc.verification_status
                    )}`}
                  >
                    {doc.verification_status}
                  </span>
                  <span
                    className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${getStatusBadgeClass(
                      doc.translation_status
                    )}`}
                  >
                    {doc.translation_status}
                  </span>
                  {doc.is_indexed && (
                    <span className="rounded-full border border-cyan-500/30 bg-cyan-500/10 px-2 py-0.5 text-[11px] text-cyan-700 dark:text-cyan-300">
                      {lib.indexedBadge}
                    </span>
                  )}
                </div>
              </div>

              {(doc.summary_uzbek || doc.abstract_original) && (
                <p className="mt-2 line-clamp-2 text-xs leading-relaxed text-slate-600 dark:text-slate-300">
                  {doc.summary_uzbek || doc.abstract_original}
                </p>
              )}

              <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-slate-100 pt-2.5 text-xs dark:border-slate-800">
                <span className="text-slate-500 dark:text-slate-400">
                  {doc.license_info || copy.modal.notAvailable}
                </span>
                <div className="flex items-center gap-2">
                  <a
                    href={formatExternalHref(doc.doi_or_url)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1 font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
                  >
                    <ExternalLink className="h-3.5 w-3.5" />
                    <span>{lib.openSourceBtn}</span>
                  </a>
                  <button
                    type="button"
                    onClick={() => onInspectDocument(doc.id)}
                    className="inline-flex items-center gap-1 rounded-lg bg-amber-500 px-3 py-1 font-semibold text-slate-950 hover:bg-amber-400"
                  >
                    <Eye className="h-3.5 w-3.5" />
                    <span>{lib.viewDetailsBtn}</span>
                  </button>
                </div>
              </div>
            </div>
          ))}

          {/* Pagination */}
          {total > PAGE_SIZE && (
            <div className="flex items-center justify-between pt-2 text-xs text-slate-600 dark:text-slate-400">
              <span>
                {lib.showingLabel} {offset + 1}–{Math.min(offset + PAGE_SIZE, total)} / {total}
              </span>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  disabled={offset === 0}
                  onClick={() => setOffset((prev) => Math.max(0, prev - PAGE_SIZE))}
                  className="rounded-lg border border-slate-300 px-3 py-1 disabled:opacity-40 dark:border-slate-700"
                >
                  {lib.prevPage}
                </button>
                <button
                  type="button"
                  disabled={offset + PAGE_SIZE >= total}
                  onClick={() => setOffset((prev) => prev + PAGE_SIZE)}
                  className="rounded-lg border border-slate-300 px-3 py-1 disabled:opacity-40 dark:border-slate-700"
                >
                  {lib.nextPage}
                </button>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
