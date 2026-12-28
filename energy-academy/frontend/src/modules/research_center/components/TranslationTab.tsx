import React, { useEffect, useState } from 'react';
import { CheckCircle2, Languages, Loader2, Sparkles } from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  researchApi,
  type CopyrightMode,
  type TranslateResponse,
} from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import {
  getCopyrightBadgeClass,
  SAMPLE_RU_ENGINEERING_TEXT,
  type ResearchCenterCopy,
} from '../i18n';

export interface TranslationPrefill {
  text: string;
  license?: string | null;
}

export interface TranslationTabProps {
  copy: ResearchCenterCopy;
  isAuthenticated: boolean;
  onRequireAuth: () => void;
  prefill?: TranslationPrefill | null;
}

export const TranslationTab: React.FC<TranslationTabProps> = ({
  copy,
  isAuthenticated,
  onRequireAuth,
  prefill,
}) => {
  const tr = copy.translateTab;
  const [text, setText] = useState('');
  const [license, setLicense] = useState('');
  const [copyrightMode, setCopyrightMode] = useState<CopyrightMode | ''>('');
  const [isCopyrightedBook, setIsCopyrightedBook] = useState(false);
  const [includeBilingual, setIncludeBilingual] = useState(true);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<TranslateResponse | null>(null);

  useEffect(() => {
    if (prefill?.text) {
      setText(prefill.text);
      setLicense(prefill.license ?? '');
    }
  }, [prefill]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAuthenticated) {
      onRequireAuth();
      return;
    }
    const trimmed = text.trim();
    if (!trimmed) return;

    setLoading(true);
    setError(null);
    try {
      const res = await researchApi.translate({
        text: trimmed,
        source_lang: 'ru',
        target_lang: 'uz',
        license: license.trim() || null,
        copyright_mode: copyrightMode || null,
        is_copyrighted_book: isCopyrightedBook,
        include_bilingual: includeBilingual,
      });
      setResult(res);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoading(false);
    }
  };

  const showCopyrightWarning =
    result &&
    (result.copyright_mode === 'excerpt_only' || result.copyright_mode === 'needs_human_review');

  return (
    <div className="space-y-5" data-testid="tab-panel-translate">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-bold text-slate-900 dark:text-white">{tr.title}</h2>
          <p className="text-sm text-slate-600 dark:text-slate-400">{tr.subtitle}</p>
        </div>
        <button
          type="button"
          onClick={() => setText(SAMPLE_RU_ENGINEERING_TEXT)}
          className="inline-flex items-center gap-1.5 rounded-lg border border-amber-500/40 bg-amber-500/10 px-3 py-1.5 text-xs font-semibold text-amber-700 hover:bg-amber-500/20 dark:text-amber-300"
        >
          <Sparkles className="h-3.5 w-3.5" />
          <span>{tr.loadSampleBtn}</span>
        </button>
      </div>

      <form
        onSubmit={handleSubmit}
        className="space-y-4 rounded-xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
      >
        <div>
          <label className="mb-1.5 block text-xs font-semibold text-slate-700 dark:text-slate-300">
            {tr.sourceLabel}
          </label>
          <textarea
            rows={5}
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder={tr.sourcePlaceholder}
            aria-label={tr.sourceLabel}
            className="w-full rounded-lg border border-slate-300 bg-white p-3 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
          />
        </div>

        <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
          <div>
            <label className="mb-1 block text-xs font-medium text-slate-600 dark:text-slate-400">
              {tr.licenseLabel}
            </label>
            <input
              type="text"
              value={license}
              onChange={(e) => setLicense(e.target.value)}
              placeholder={tr.licensePlaceholder}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>
          <div>
            <label className="mb-1 block text-xs font-medium text-slate-600 dark:text-slate-400">
              {tr.copyrightModeLabel}
            </label>
            <select
              value={copyrightMode}
              onChange={(e) => setCopyrightMode(e.target.value as CopyrightMode | '')}
              aria-label={tr.copyrightModeLabel}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-amber-500 focus:outline-none dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              <option value="">{tr.copyrightModeAuto}</option>
              <option value="full_translation_permitted">
                {copy.copyrightModes.full_translation_permitted}
              </option>
              <option value="needs_human_review">{copy.copyrightModes.needs_human_review}</option>
              <option value="excerpt_only">{copy.copyrightModes.excerpt_only}</option>
            </select>
          </div>
        </div>

        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-4 text-xs text-slate-700 dark:text-slate-300">
            <label className="inline-flex items-center gap-1.5">
              <input
                type="checkbox"
                checked={isCopyrightedBook}
                onChange={(e) => setIsCopyrightedBook(e.target.checked)}
                className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
              />
              <span>{tr.isCopyrightedBookLabel}</span>
            </label>
            <label className="inline-flex items-center gap-1.5">
              <input
                type="checkbox"
                checked={includeBilingual}
                onChange={(e) => setIncludeBilingual(e.target.checked)}
                className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
              />
              <span>{tr.includeBilingualLabel}</span>
            </label>
          </div>

          <button
            type="submit"
            disabled={loading || !text.trim()}
            className="inline-flex items-center gap-2 rounded-lg bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? (
              <Loader2 className="h-4 w-4 animate-spin" />
            ) : (
              <Languages className="h-4 w-4" />
            )}
            <span>{loading ? tr.translatingBtn : tr.translateBtn}</span>
          </button>
        </div>
      </form>

      {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

      {result && (
        <div className="space-y-4" data-testid="translation-result">
          {showCopyrightWarning && (
            <AlertBanner
              variant="warning"
              title={tr.copyrightWarningTitle}
              message={
                result.copyright_notice ||
                copy.copyrightModes[result.copyright_mode] ||
                result.copyright_mode
              }
            />
          )}

          {/* Badges */}
          <div className="flex flex-wrap items-center gap-2 text-xs">
            <span
              className={`rounded-full border px-2.5 py-0.5 font-medium ${getCopyrightBadgeClass(
                result.copyright_mode
              )}`}
            >
              {copy.copyrightModes[result.copyright_mode] ?? result.copyright_mode}
            </span>
            <span className="rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 font-mono text-slate-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
              {result.engine_used}
            </span>
            <span className="rounded-full border border-sky-500/30 bg-sky-500/10 px-2.5 py-0.5 text-sky-700 dark:text-sky-300">
              {result.translation_status}
            </span>
          </div>

          {/* Side-by-side output */}
          <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 dark:border-slate-800 dark:bg-slate-950/60">
              <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                {tr.sourceHeading}
              </h3>
              <p className="whitespace-pre-wrap text-sm leading-relaxed text-slate-700 dark:text-slate-300">
                {result.source_text}
              </p>
            </div>
            <div className="rounded-xl border border-amber-500/30 bg-amber-500/5 p-4">
              <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-amber-700 dark:text-amber-300">
                {tr.translatedHeading}
              </h3>
              <p className="whitespace-pre-wrap text-sm leading-relaxed text-slate-900 dark:text-white">
                {result.translated_text}
              </p>
            </div>
          </div>

          {/* Preserved Formulas & SI Units */}
          <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
            <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
              <h4 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                {tr.preservedFormulasTitle} ({result.preserved_formulas.length})
              </h4>
              {result.preserved_formulas.length > 0 ? (
                <div className="flex flex-wrap gap-1.5">
                  {result.preserved_formulas.map((formula, idx) => (
                    <code
                      key={idx}
                      className="rounded-md bg-slate-900 px-2 py-1 font-mono text-xs text-cyan-300"
                    >
                      {formula}
                    </code>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-slate-500">{tr.noFormulas}</p>
              )}
            </div>

            <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
              <h4 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                {tr.preservedSiTitle} ({result.preserved_si_units.length})
              </h4>
              {result.preserved_si_units.length > 0 ? (
                <div className="flex flex-wrap gap-1.5">
                  {result.preserved_si_units.map((unit, idx) => (
                    <span
                      key={idx}
                      className="rounded-md border border-emerald-500/30 bg-emerald-500/10 px-2 py-1 font-mono text-xs font-medium text-emerald-700 dark:text-emerald-300"
                    >
                      {unit}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-slate-500">{tr.noSiUnits}</p>
              )}
            </div>
          </div>

          {/* Bilingual Terminology Pairs Table */}
          {result.terminology_pairs.length > 0 && (
            <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
              <h4 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                {tr.terminologyTableTitle} ({result.terminology_pairs.length})
              </h4>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs">
                  <thead>
                    <tr className="border-b border-slate-200 text-slate-500 dark:border-slate-800 dark:text-slate-400">
                      <th className="pb-2 pr-4 font-semibold">{tr.termRuCol}</th>
                      <th className="pb-2 font-semibold">{tr.termUzCol}</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                    {result.terminology_pairs.map((pair, idx) => (
                      <tr key={idx}>
                        <td className="py-2 pr-4 font-medium text-slate-700 dark:text-slate-300">
                          {pair.ru ?? pair.source ?? Object.values(pair)[0] ?? '—'}
                        </td>
                        <td className="py-2 font-semibold text-amber-700 dark:text-amber-300">
                          {pair.uz ?? pair.target ?? Object.values(pair)[1] ?? '—'}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {/* Engineering Validation Report */}
          {Object.keys(result.validation_report).length > 0 && (
            <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/5 p-4">
              <h4 className="mb-2 flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-emerald-700 dark:text-emerald-300">
                <CheckCircle2 className="h-4 w-4" />
                <span>{tr.validationTitle}</span>
              </h4>
              <div className="flex flex-wrap gap-3 text-xs text-slate-700 dark:text-slate-200">
                {Object.entries(result.validation_report).map(([k, v]) => (
                  <div
                    key={k}
                    className="rounded-lg border border-slate-200 bg-white px-2.5 py-1 dark:border-slate-800 dark:bg-slate-900"
                  >
                    <span className="font-medium text-slate-500 dark:text-slate-400">{k}: </span>
                    <span className="font-mono font-semibold">
                      {typeof v === 'object' ? JSON.stringify(v) : String(v)}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
