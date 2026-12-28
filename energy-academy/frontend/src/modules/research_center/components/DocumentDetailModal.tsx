import React, { useEffect, useState } from 'react';
import { ExternalLink, FileText, Loader2, ShieldCheck } from 'lucide-react';
import { extractApiError } from '../../../api/client';
import { researchApi, type ResearchDocumentDetail } from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { Modal } from '../../../components/ui/Modal';
import {
  formatExternalHref,
  getCopyrightBadgeClass,
  getStatusBadgeClass,
  type ResearchCenterCopy,
} from '../i18n';

export interface DocumentDetailModalProps {
  documentId: string | null;
  onClose: () => void;
  copy: ResearchCenterCopy;
}

function formatChapterRef(ref: Record<string, unknown>, idx: number): string {
  const chapter =
    typeof ref.chapter === 'string'
      ? ref.chapter
      : typeof ref.chapter_title === 'string'
        ? ref.chapter_title
        : `Section ${idx + 1}`;
  const pageStart = ref.page_start ?? ref.page;
  const pageEnd = ref.page_end;
  if (pageStart !== undefined && pageEnd !== undefined && pageEnd !== pageStart) {
    return `${chapter} (pp. ${String(pageStart)}–${String(pageEnd)})`;
  }
  if (pageStart !== undefined) {
    return `${chapter} (p. ${String(pageStart)})`;
  }
  return chapter;
}

export const DocumentDetailModal: React.FC<DocumentDetailModalProps> = ({
  documentId,
  onClose,
  copy,
}) => {
  const [doc, setDoc] = useState<ResearchDocumentDetail | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!documentId) {
      setDoc(null);
      setError(null);
      return;
    }
    let active = true;
    const load = async () => {
      setLoading(true);
      setError(null);
      try {
        const detail = await researchApi.getDocument(documentId);
        if (active) setDoc(detail);
      } catch (err) {
        if (active) setError(extractApiError(err, copy.common.errorFallback));
      } finally {
        if (active) setLoading(false);
      }
    };
    void load();
    return () => {
      active = false;
    };
  }, [documentId, copy.common.errorFallback]);

  const m = copy.modal;

  return (
    <Modal
      isOpen={Boolean(documentId)}
      onClose={onClose}
      title={doc?.original_title || m.title}
      maxWidthClass="max-w-3xl"
      footer={
        <button
          type="button"
          onClick={onClose}
          className="rounded-lg border border-slate-300 px-4 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
        >
          {m.close}
        </button>
      }
    >
      {loading && (
        <div className="flex items-center justify-center gap-2 py-10 text-sm text-slate-500 dark:text-slate-400">
          <Loader2 className="h-5 w-5 animate-spin text-amber-500" />
          <span>{m.loading}</span>
        </div>
      )}

      {error && <AlertBanner variant="error" message={error} />}

      {!loading && doc && (
        <div className="space-y-5" data-testid="document-detail-content">
          {/* Status & Copyright Header */}
          <div className="flex flex-wrap items-center gap-2">
            <span
              className={`inline-flex items-center gap-1 rounded-full border px-2.5 py-0.5 text-xs font-medium ${getCopyrightBadgeClass(
                doc.copyright_mode
              )}`}
            >
              <ShieldCheck className="h-3.5 w-3.5" />
              {copy.copyrightModes[doc.copyright_mode as keyof typeof copy.copyrightModes] ??
                doc.copyright_mode}
            </span>
            <span
              className={`inline-flex rounded-full border px-2.5 py-0.5 text-xs font-medium ${getStatusBadgeClass(
                doc.verification_status
              )}`}
            >
              {m.verificationStatus}: {doc.verification_status}
            </span>
            <span
              className={`inline-flex rounded-full border px-2.5 py-0.5 text-xs font-medium ${getStatusBadgeClass(
                doc.translation_status
              )}`}
            >
              {m.translationStatus}: {doc.translation_status}
            </span>
            {doc.source_provider && (
              <span className="rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 text-xs text-slate-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
                {doc.source_provider}
              </span>
            )}
          </div>

          {/* All 11 Required Metadata Fields */}
          <div className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 dark:border-slate-800 dark:bg-slate-950/60">
            <h4 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              {m.metadataSection}
            </h4>
            <dl className="grid grid-cols-1 gap-3 text-sm sm:grid-cols-2">
              <div className="sm:col-span-2">
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.originalTitle}
                </dt>
                <dd className="mt-0.5 font-semibold text-slate-900 dark:text-white">
                  {doc.original_title}
                </dd>
              </div>
              <div className="sm:col-span-2">
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.uzbekTitle}
                </dt>
                <dd className="mt-0.5 text-slate-800 dark:text-slate-200">
                  {doc.uzbek_title || m.notAvailable}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.authors}
                </dt>
                <dd className="mt-0.5 text-slate-800 dark:text-slate-200">
                  {doc.authors.length > 0 ? doc.authors.join(', ') : m.notAvailable}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.publicationYear}
                </dt>
                <dd className="mt-0.5 font-mono text-slate-800 dark:text-slate-200">
                  {doc.publication_year ?? m.notAvailable}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.publisher}
                </dt>
                <dd className="mt-0.5 text-slate-800 dark:text-slate-200">
                  {doc.publisher || m.notAvailable}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.language}
                </dt>
                <dd className="mt-0.5 font-mono uppercase text-slate-800 dark:text-slate-200">
                  {doc.language}
                </dd>
              </div>
              <div className="sm:col-span-2">
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.doiOrUrl}
                </dt>
                <dd className="mt-0.5 break-all">
                  <a
                    href={formatExternalHref(doc.doi_or_url)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1 text-amber-600 hover:underline dark:text-amber-400"
                  >
                    <span>{doc.doi_or_url}</span>
                    <ExternalLink className="h-3.5 w-3.5 shrink-0" />
                  </a>
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.licenseInfo}
                </dt>
                <dd className="mt-0.5 text-slate-800 dark:text-slate-200">
                  {doc.license_info || m.notAvailable}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.scores}
                </dt>
                <dd className="mt-0.5 font-mono text-xs text-slate-800 dark:text-slate-200">
                  Credibility: {doc.credibility_score !== null ? doc.credibility_score.toFixed(2) : m.notAvailable}
                  {' · '}
                  Validation: {doc.validation_score !== null ? doc.validation_score.toFixed(2) : m.notAvailable}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.translationStatus}
                </dt>
                <dd className="mt-0.5 text-slate-800 dark:text-slate-200">
                  {doc.translation_status}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.verificationStatus}
                </dt>
                <dd className="mt-0.5 text-slate-800 dark:text-slate-200">
                  {doc.verification_status}
                </dd>
              </div>
              <div className="sm:col-span-2">
                <dt className="text-xs font-medium text-slate-500 dark:text-slate-400">
                  {m.chapterPageRefs}
                </dt>
                <dd className="mt-1 flex flex-wrap gap-1.5">
                  {doc.chapter_page_refs.length > 0 ? (
                    doc.chapter_page_refs.map((ref, idx) => (
                      <span
                        key={idx}
                        className="rounded-md border border-slate-200 bg-white px-2 py-0.5 text-xs text-slate-700 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300"
                      >
                        {formatChapterRef(ref, idx)}
                      </span>
                    ))
                  ) : (
                    <span className="text-slate-500 dark:text-slate-400">{m.notAvailable}</span>
                  )}
                </dd>
              </div>
            </dl>
          </div>

          {/* Abstract & Uzbek Summary */}
          {(doc.abstract_original || doc.summary_uzbek) && (
            <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
              {doc.abstract_original && (
                <div className="rounded-xl border border-slate-200 p-3.5 dark:border-slate-800">
                  <h5 className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                    {m.abstractOriginal}
                  </h5>
                  <p className="mt-1.5 text-xs leading-relaxed text-slate-700 dark:text-slate-300">
                    {doc.abstract_original}
                  </p>
                </div>
              )}
              {doc.summary_uzbek && (
                <div className="rounded-xl border border-amber-500/30 bg-amber-500/5 p-3.5">
                  <h5 className="text-xs font-semibold uppercase tracking-wider text-amber-700 dark:text-amber-300">
                    {m.summaryUzbek}
                  </h5>
                  <p className="mt-1.5 text-xs leading-relaxed text-slate-700 dark:text-slate-200">
                    {doc.summary_uzbek}
                  </p>
                </div>
              )}
            </div>
          )}

          {/* Extracted Chunks, Formulas & Tables */}
          <div className="space-y-3">
            <h4 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              <FileText className="h-4 w-4 text-amber-500" />
              <span>
                {m.chunksSection} ({doc.chunks.length})
              </span>
            </h4>
            {doc.chunks.length === 0 ? (
              <p className="text-xs text-slate-500 dark:text-slate-400">{m.noChunks}</p>
            ) : (
              <div className="space-y-3">
                {doc.chunks.map((chunk) => (
                  <div
                    key={chunk.id}
                    className="rounded-xl border border-slate-200 bg-white p-3.5 text-xs dark:border-slate-800 dark:bg-slate-900"
                  >
                    <div className="mb-2 flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-2 dark:border-slate-800">
                      <span className="font-semibold text-slate-900 dark:text-white">
                        #{chunk.chunk_index + 1} · {chunk.chapter_title || 'Main Section'}
                      </span>
                      {chunk.page_start !== null && (
                        <span className="font-mono text-[11px] text-slate-500 dark:text-slate-400">
                          p. {chunk.page_start}
                          {chunk.page_end && chunk.page_end !== chunk.page_start
                            ? `–${chunk.page_end}`
                            : ''}
                        </span>
                      )}
                    </div>
                    <p className="whitespace-pre-wrap leading-relaxed text-slate-700 dark:text-slate-300">
                      {chunk.content_uzbek || chunk.content_original}
                    </p>
                    {chunk.formulas.length > 0 && (
                      <div className="mt-2.5 flex flex-wrap items-center gap-1.5">
                        <span className="text-[11px] font-semibold text-cyan-700 dark:text-cyan-300">
                          {m.formulasLabel}:
                        </span>
                        {chunk.formulas.map((f, idx) => (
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
                    {chunk.tables.length > 0 && (
                      <div className="mt-2.5 space-y-2">
                        <span className="text-[11px] font-semibold text-slate-500 dark:text-slate-400">
                          {m.tablesLabel} ({chunk.tables.length}):
                        </span>
                        {chunk.tables.map((tbl, tIdx) => {
                          const rows = Array.isArray(tbl.rows)
                            ? (tbl.rows as unknown[][])
                            : Array.isArray(tbl)
                              ? (tbl as unknown[][])
                              : [];
                          if (rows.length === 0) return null;
                          return (
                            <div
                              key={tIdx}
                              className="overflow-x-auto rounded-lg border border-slate-200 dark:border-slate-700"
                            >
                              <table className="min-w-full divide-y divide-slate-200 text-[11px] dark:divide-slate-700">
                                <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                                  {rows.slice(0, 8).map((row, rIdx) => (
                                    <tr key={rIdx} className={rIdx === 0 ? 'bg-slate-100/80 font-semibold dark:bg-slate-800/80' : ''}>
                                      {(Array.isArray(row) ? row : [row]).map((cell, cIdx) => (
                                        <td key={cIdx} className="px-2 py-1 text-slate-700 dark:text-slate-200">
                                          {String(cell ?? '')}
                                        </td>
                                      ))}
                                    </tr>
                                  ))}
                                </tbody>
                              </table>
                            </div>
                          );
                        })}
                      </div>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      )}
    </Modal>
  );
};
