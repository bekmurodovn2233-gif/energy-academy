import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Activity,
  BookMarked,
  Bot,
  Database,
  ExternalLink,
  Eye,
  FileText,
  History,
  Languages,
  Loader2,
  LogIn,
  Microscope,
  Play,
  Search,
  Sparkles,
} from 'lucide-react';
import { extractApiError } from '../../api/client';
import {
  researchApi,
  type CandidatePublicationItem,
  type LangCode,
  type ResearchAskResponse,
  type ResearchCategory,
  type ResearchJobResponse,
} from '../../api/research';
import { AlertBanner } from '../../components/ui/AlertBanner';
import { ModuleTabs, type ModuleTabItem } from '../../components/ui/ModuleTabs';
import { useToast } from '../../components/ui/ToastProvider';
import { useAuth } from '../../context/AuthContext';
import { useI18n } from '../../i18n/I18nContext';
import { MessageRenderer } from '../ai_tutor/MessageRenderer';
import { AgentMonitorTab } from './components/AgentMonitorTab';
import { DocumentDetailModal } from './components/DocumentDetailModal';
import { DocumentsLibraryTab } from './components/DocumentsLibraryTab';
import { KnowledgeBaseTab } from './components/KnowledgeBaseTab';
import { LiteratureSearchTab } from './components/LiteratureSearchTab';
import { RagTutorTab } from './components/RagTutorTab';
import { TranslationHistoryTab } from './components/TranslationHistoryTab';
import { TranslationTab, type TranslationPrefill } from './components/TranslationTab';
import {
  formatExternalHref,
  getStatusBadgeClass,
  HERO_DEFAULT_QUERY,
  RESEARCH_CATEGORIES,
  RESEARCH_CENTER_I18N,
} from './i18n';

export type ResearchTabId =
  | 'search'
  | 'translate'
  | 'books'
  | 'papers'
  | 'tutor'
  | 'history'
  | 'kb'
  | 'monitor';

const TERMINAL_JOB_STATUSES = new Set(['completed', 'partial', 'failed']);

const ResearchCenterPage: React.FC = () => {
  const { lang } = useI18n();
  const { user, isAuthenticated } = useAuth();
  const toast = useToast();
  const copy = RESEARCH_CENTER_I18N[lang];
  const isAdmin = user?.role === 'admin';

  // Hero autonomous search state
  const [heroQuery, setHeroQuery] = useState('');
  const [heroCategory, setHeroCategory] = useState<ResearchCategory | ''>('');
  const [answerLang, setAnswerLang] = useState<LangCode>(lang);
  const [askLoading, setAskLoading] = useState(false);
  const [askError, setAskError] = useState<string | null>(null);
  const [askResult, setAskResult] = useState<ResearchAskResponse | null>(null);

  // 12-step background job state + polling timer ref
  const [jobStarting, setJobStarting] = useState(false);
  const [activeJob, setActiveJob] = useState<ResearchJobResponse | null>(null);
  const pollTimerRef = useRef<number | null>(null);

  // Navigation & cross-tab handoff state
  const [activeTab, setActiveTab] = useState<ResearchTabId>('search');
  const [translationPrefill, setTranslationPrefill] = useState<TranslationPrefill | null>(null);
  const [selectedDocumentId, setSelectedDocumentId] = useState<string | null>(null);

  useEffect(() => {
    setAnswerLang(lang);
  }, [lang]);

  const stopJobPolling = useCallback(() => {
    if (pollTimerRef.current !== null) {
      window.clearInterval(pollTimerRef.current);
      pollTimerRef.current = null;
    }
  }, []);

  useEffect(() => {
    return () => {
      stopJobPolling();
    };
  }, [stopJobPolling]);

  const notifyAuthRequired = useCallback(() => {
    toast.info(copy.hero.authRequiredToast);
  }, [toast, copy.hero.authRequiredToast]);

  const startJobPolling = useCallback(
    (jobId: string) => {
      stopJobPolling();
      pollTimerRef.current = window.setInterval(async () => {
        try {
          const updated = await researchApi.getJob(jobId);
          setActiveJob(updated);
          if (TERMINAL_JOB_STATUSES.has(updated.status)) {
            stopJobPolling();
          }
        } catch {
          stopJobPolling();
        }
      }, 2500);
    },
    [stopJobPolling]
  );

  const handleLaunchJob = useCallback(
    async (queryText: string, category: ResearchCategory | null) => {
      if (!isAuthenticated) {
        notifyAuthRequired();
        return;
      }
      const trimmed = queryText.trim();
      if (!trimmed) return;

      setJobStarting(true);
      setAskError(null);
      try {
        const job = await researchApi.createJob({
          query: trimmed,
          category,
          languages: ['ru', 'en'],
          max_results: 5,
          lang: answerLang,
          auto_translate: true,
        });
        setActiveJob(job);
        if (!TERMINAL_JOB_STATUSES.has(job.status)) {
          startJobPolling(job.job_id || job.id);
        }
      } catch (err) {
        setAskError(extractApiError(err, copy.common.errorFallback));
      } finally {
        setJobStarting(false);
      }
    },
    [isAuthenticated, notifyAuthRequired, answerLang, startJobPolling, copy.common.errorFallback]
  );

  const handleHeroAsk = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAuthenticated) {
      notifyAuthRequired();
      return;
    }
    const trimmed = (heroQuery.trim() || HERO_DEFAULT_QUERY).trim();
    if (!heroQuery.trim()) {
      setHeroQuery(trimmed);
    }

    setAskLoading(true);
    setAskError(null);
    try {
      const response = await researchApi.ask({
        query: trimmed,
        category: heroCategory || null,
        lang: answerLang,
        max_results: 5,
      });
      setAskResult(response);
    } catch (err) {
      setAskError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setAskLoading(false);
    }
  };

  const handleTranslateCandidate = useCallback((item: CandidatePublicationItem) => {
    const excerpt = item.abstract_original || item.original_title || item.title;
    setTranslationPrefill({
      text: excerpt,
      license: item.license_info,
    });
    setActiveTab('translate');
  }, []);

  const tabs: ModuleTabItem<ResearchTabId>[] = useMemo(
    () => [
      { id: 'search', label: copy.tabs.search, icon: <Search className="h-4 w-4" /> },
      { id: 'translate', label: copy.tabs.translate, icon: <Languages className="h-4 w-4" /> },
      { id: 'books', label: copy.tabs.books, icon: <BookMarked className="h-4 w-4" /> },
      { id: 'papers', label: copy.tabs.papers, icon: <FileText className="h-4 w-4" /> },
      { id: 'tutor', label: copy.tabs.tutor, icon: <Bot className="h-4 w-4" /> },
      { id: 'history', label: copy.tabs.history, icon: <History className="h-4 w-4" /> },
      { id: 'kb', label: copy.tabs.kb, icon: <Database className="h-4 w-4" /> },
      { id: 'monitor', label: copy.tabs.monitor, icon: <Activity className="h-4 w-4" /> },
    ],
    [copy.tabs]
  );

  return (
    <div className="space-y-6" data-testid="research-center-page">
      {/* Page Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-amber-500/15 text-amber-500">
            <Microscope className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">
              {copy.pageTitle}
            </h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">{copy.pageSubtitle}</p>
          </div>
        </div>
      </div>

      {/* Guest-Safe Auth Notice */}
      {!isAuthenticated && (
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <AlertBanner
            variant="info"
            title={copy.guestBannerTitle}
            message={copy.guestBannerMessage}
            className="flex-1"
          />
          <Link
            to="/login"
            className="inline-flex shrink-0 items-center justify-center gap-2 rounded-xl bg-amber-500 px-4 py-2.5 text-sm font-semibold text-slate-950 shadow-sm hover:bg-amber-400"
          >
            <LogIn className="h-4 w-4" />
            <span>{copy.signInCta}</span>
          </Link>
        </div>
      )}

      {/* Hero Autonomous Research Search Box */}
      <section
        aria-label={copy.hero.heading}
        className="rounded-2xl border border-amber-500/30 bg-gradient-to-br from-slate-900 via-slate-900 to-slate-800 p-5 text-white shadow-lg"
      >
        <div className="mb-3 flex flex-wrap items-center gap-2">
          <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-400/40 bg-amber-500/15 px-3 py-1 text-xs font-semibold text-amber-300">
            <Sparkles className="h-3.5 w-3.5" />
            <span>{copy.hero.badge}</span>
          </span>
        </div>

        <h2 className="text-lg font-bold text-white sm:text-xl">{copy.hero.heading}</h2>
        <p className="mt-1 text-xs text-slate-300 sm:text-sm">{copy.hero.description}</p>

        <form onSubmit={handleHeroAsk} className="mt-4 space-y-3">
          <div className="flex flex-col gap-2.5 lg:flex-row">
            <input
              type="text"
              value={heroQuery}
              onChange={(e) => setHeroQuery(e.target.value)}
              placeholder={copy.hero.placeholder}
              aria-label={copy.hero.heading}
              data-testid="hero-research-input"
              className="flex-1 rounded-xl border border-slate-700 bg-slate-950/90 px-4 py-3 text-sm text-white placeholder-slate-400 focus:border-amber-400 focus:outline-none"
            />
            <select
              value={heroCategory}
              onChange={(e) => setHeroCategory(e.target.value as ResearchCategory | '')}
              aria-label={copy.hero.categoryLabel}
              className="rounded-xl border border-slate-700 bg-slate-950/90 px-3 py-3 text-sm text-white focus:border-amber-400 focus:outline-none"
            >
              <option value="">{copy.allCategories}</option>
              {RESEARCH_CATEGORIES.map((cat) => (
                <option key={cat} value={cat}>
                  {copy.categories[cat]}
                </option>
              ))}
            </select>
            <select
              value={answerLang}
              onChange={(e) => setAnswerLang(e.target.value as LangCode)}
              aria-label={copy.hero.answerLangLabel}
              className="rounded-xl border border-slate-700 bg-slate-950/90 px-3 py-3 text-sm uppercase text-white focus:border-amber-400 focus:outline-none"
            >
              <option value="uz">UZ</option>
              <option value="ru">RU</option>
              <option value="en">EN</option>
            </select>
          </div>

          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap items-center gap-1.5">
              <span className="text-[11px] font-medium text-slate-400">
                {copy.hero.presetsLabel}
              </span>
              {copy.hero.presets.map((preset, idx) => (
                <button
                  key={idx}
                  type="button"
                  onClick={() => setHeroQuery(preset)}
                  className="max-w-xs truncate rounded-full border border-slate-700 bg-slate-800/80 px-2.5 py-1 text-[11px] text-slate-200 transition-colors hover:border-amber-400/50 hover:text-amber-300"
                >
                  {preset}
                </button>
              ))}
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <button
                type="submit"
                disabled={askLoading}
                data-testid="hero-ask-submit"
                className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {askLoading ? (
                  <Loader2 className="h-4 w-4 animate-spin" />
                ) : (
                  <Search className="h-4 w-4" />
                )}
                <span>{askLoading ? copy.hero.askingButton : copy.hero.askButton}</span>
              </button>
              <button
                type="button"
                disabled={jobStarting}
                onClick={() =>
                  void handleLaunchJob(
                    heroQuery.trim() || HERO_DEFAULT_QUERY,
                    heroCategory || null
                  )
                }
                data-testid="hero-run-job-btn"
                className="inline-flex items-center gap-2 rounded-xl border border-slate-600 bg-slate-800 px-4 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-slate-700 disabled:opacity-50"
              >
                {jobStarting ? (
                  <Loader2 className="h-4 w-4 animate-spin" />
                ) : (
                  <Play className="h-4 w-4 text-amber-400" />
                )}
                <span>{jobStarting ? copy.hero.startingJobButton : copy.hero.runJobButton}</span>
              </button>
            </div>
          </div>
        </form>

        {askError && (
          <div className="mt-4">
            <AlertBanner variant="error" message={askError} onDismiss={() => setAskError(null)} />
          </div>
        )}

        {/* Active 12-Step Job Tracker */}
        {activeJob && (
          <div
            data-testid="hero-job-tracker"
            className="mt-4 rounded-xl border border-slate-700 bg-slate-950/70 p-4 text-xs"
          >
            <div className="flex flex-wrap items-center justify-between gap-2">
              <span className="font-semibold text-amber-300">
                {copy.hero.jobTrackerTitle}: {activeJob.query}
              </span>
              <span
                className={`rounded-full border px-2.5 py-0.5 font-mono text-[11px] ${getStatusBadgeClass(
                  activeJob.status
                )}`}
              >
                {activeJob.status} · {copy.hero.jobStepLabel} {activeJob.current_step}/
                {activeJob.total_steps}
              </span>
            </div>
            <div className="mt-2 h-2 w-full overflow-hidden rounded-full bg-slate-800">
              <div
                className="h-full rounded-full bg-amber-500 transition-all"
                style={{
                  width: `${Math.min(
                    100,
                    Math.round((activeJob.current_step / Math.max(1, activeJob.total_steps)) * 100)
                  )}%`,
                }}
              />
            </div>
            {activeJob.recent_logs.length > 0 && (
              <div className="mt-3 space-y-1">
                <p className="font-semibold text-slate-400">{copy.hero.jobLogsTitle}:</p>
                {activeJob.recent_logs.slice(-4).map((log) => (
                  <div
                    key={log.id}
                    className="flex flex-wrap items-center justify-between gap-2 text-[11px] text-slate-300"
                  >
                    <span>
                      [{log.step_number ?? '•'}] <strong>{log.agent_name}</strong>: {log.action}
                    </span>
                    <span className="font-mono text-slate-400">
                      {log.status} ({log.duration_ms}ms)
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        {/* Hero Ask Response + Citations */}
        {askResult && (
          <div
            data-testid="hero-ask-result"
            className="mt-5 space-y-4 rounded-xl border border-slate-700 bg-white p-4 text-slate-900 dark:bg-slate-950 dark:text-slate-100"
          >
            <div className="flex flex-wrap items-center gap-2 text-xs">
              <span className="rounded-full border border-emerald-500/30 bg-emerald-500/10 px-2.5 py-0.5 font-mono font-semibold text-emerald-700 dark:text-emerald-300">
                {copy.hero.pipelineStepsLabel}: {askResult.pipeline_steps_completed}/12
              </span>
              <span className="rounded-full border border-cyan-500/30 bg-cyan-500/10 px-2.5 py-0.5 font-mono text-cyan-700 dark:text-cyan-300">
                {copy.hero.indexedDocsLabel}: {askResult.indexed_documents_count}
              </span>
              <span className="rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 font-mono text-slate-700 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-300">
                {copy.hero.engineLabel}: {askResult.engine_used}
              </span>
              {askResult.auto_discovered && (
                <span className="rounded-full border border-amber-500/30 bg-amber-500/10 px-2.5 py-0.5 font-medium text-amber-700 dark:text-amber-300">
                  {copy.hero.autoDiscoveredLabel}
                </span>
              )}
            </div>

            <MessageRenderer content={askResult.answer} />

            {askResult.citations.length > 0 && (
              <div className="border-t border-slate-200 pt-3 dark:border-slate-800">
                <h3 className="mb-2.5 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                  {copy.hero.citationsHeading} ({askResult.citations.length})
                </h3>
                <div className="grid grid-cols-1 gap-2.5 md:grid-cols-2">
                  {askResult.citations.map((cit) => (
                    <div
                      key={`${cit.document_id}-${cit.index}`}
                      className="rounded-xl border border-slate-200 bg-slate-50 p-3 text-xs dark:border-slate-800 dark:bg-slate-900"
                    >
                      <div className="flex items-start gap-2">
                        <span className="font-mono font-bold text-amber-600 dark:text-amber-400">
                          [{cit.index}]
                        </span>
                        <div className="min-w-0 flex-1">
                          <p className="font-semibold text-slate-900 dark:text-white">
                            {cit.original_title || cit.title}
                          </p>
                          {cit.uzbek_title && (
                            <p className="text-[11px] font-medium text-amber-700 dark:text-amber-300">
                              {cit.uzbek_title}
                            </p>
                          )}
                          <p className="mt-0.5 text-[11px] text-slate-500 dark:text-slate-400">
                            {cit.authors.slice(0, 3).join(', ')}
                            {cit.publication_year ? ` (${cit.publication_year})` : ''}
                            {cit.publisher ? ` · ${cit.publisher}` : ''} · {cit.chapter_page_ref}
                          </p>
                        </div>
                      </div>
                      <div className="mt-2 flex flex-wrap items-center gap-2">
                        <button
                          type="button"
                          onClick={() => setSelectedDocumentId(cit.document_id)}
                          className="inline-flex items-center gap-1 rounded-lg bg-amber-500/15 px-2.5 py-1 font-semibold text-amber-700 hover:bg-amber-500/25 dark:text-amber-300"
                        >
                          <Eye className="h-3.5 w-3.5" />
                          <span>{copy.hero.inspectDocument}</span>
                        </button>
                        <a
                          href={formatExternalHref(cit.doi_or_url || cit.url)}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1 text-slate-600 hover:underline dark:text-slate-300"
                        >
                          <ExternalLink className="h-3.5 w-3.5" />
                          <span>{copy.hero.openSource}</span>
                        </a>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </section>

      {/* 8 Sub-Sections Navigation */}
      <ModuleTabs tabs={tabs} activeTab={activeTab} onChange={setActiveTab} />

      {/* Active Sub-Section Panel */}
      <div>
        {activeTab === 'search' && (
          <LiteratureSearchTab
            copy={copy}
            isAuthenticated={isAuthenticated}
            onRequireAuth={notifyAuthRequired}
            onTranslateCandidate={handleTranslateCandidate}
            onRunPipelineForQuery={(q, cat) => void handleLaunchJob(q, cat)}
          />
        )}
        {activeTab === 'translate' && (
          <TranslationTab
            copy={copy}
            isAuthenticated={isAuthenticated}
            onRequireAuth={notifyAuthRequired}
            prefill={translationPrefill}
          />
        )}
        {activeTab === 'books' && (
          <DocumentsLibraryTab
            documentType="book"
            copy={copy}
            isAuthenticated={isAuthenticated}
            onInspectDocument={setSelectedDocumentId}
          />
        )}
        {activeTab === 'papers' && (
          <DocumentsLibraryTab
            documentType="paper"
            copy={copy}
            isAuthenticated={isAuthenticated}
            onInspectDocument={setSelectedDocumentId}
          />
        )}
        {activeTab === 'tutor' && (
          <RagTutorTab
            copy={copy}
            lang={answerLang}
            isAuthenticated={isAuthenticated}
            onRequireAuth={notifyAuthRequired}
            onInspectDocument={setSelectedDocumentId}
          />
        )}
        {activeTab === 'history' && (
          <TranslationHistoryTab
            copy={copy}
            isAuthenticated={isAuthenticated}
            isAdmin={isAdmin}
          />
        )}
        {activeTab === 'kb' && (
          <KnowledgeBaseTab
            copy={copy}
            isAuthenticated={isAuthenticated}
            onRequireAuth={notifyAuthRequired}
            onInspectDocument={setSelectedDocumentId}
          />
        )}
        {activeTab === 'monitor' && (
          <AgentMonitorTab copy={copy} isAuthenticated={isAuthenticated} isAdmin={isAdmin} />
        )}
      </div>

      {/* Shared Document Detail Modal (All 11 Metadata Fields + Chunks/Formulas/Tables) */}
      <DocumentDetailModal
        documentId={selectedDocumentId}
        onClose={() => setSelectedDocumentId(null)}
        copy={copy}
      />
    </div>
  );
};

export default ResearchCenterPage;
