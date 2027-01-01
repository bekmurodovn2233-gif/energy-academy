import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { AppProviders } from '../App';
import { authApi, type User } from '../api/auth';
import { clearTokens, setTokens } from '../api/client';
import {
  researchApi,
  type AgentActivityListResponse,
  type ApprovalItem,
  type KBSearchResponse,
  type RAGQueryResponse,
  type ResearchAskResponse,
  type ResearchDocumentDetail,
  type ResearchDocumentSummary,
  type ResearchJobResponse,
  type ResearchSearchResponse,
  type TranslateResponse,
} from '../api/research';
import { LANG_STORAGE_KEY } from '../i18n/I18nContext';
import ResearchCenterPage from '../modules/research_center';
import {
  formatExternalHref,
  getCopyrightBadgeClass,
  getStatusBadgeClass,
  HERO_DEFAULT_QUERY,
  RESEARCH_CATEGORIES,
  RESEARCH_CENTER_I18N,
} from '../modules/research_center/i18n';

const STUDENT_USER: User = {
  id: '11111111-1111-1111-1111-111111111111',
  username: 'azizbek_student',
  email: 'student@energyacademy.uz',
  full_name: 'Azizbek Karimov',
  role: 'student',
  preferred_lang: 'en',
  created_at: '2026-01-15T10:00:00Z',
};

const ADMIN_USER: User = {
  ...STUDENT_USER,
  id: '99999999-9999-9999-9999-999999999999',
  email: 'admin@energyacademy.uz',
  full_name: 'Prof. Rustamov',
  role: 'admin',
};

const MOCK_DOC_SUMMARY: ResearchDocumentSummary = {
  id: 'doc-uuid-1',
  category: 'boilers_turbines',
  original_title: 'Повышение КПД паровых котлов ТЭС',
  uzbek_title: "IES bug' qozonlarining FIKini oshirish",
  authors: ['А.И. Сидоров', 'В.П. Иванов'],
  publication_year: 2023,
  publisher: 'Энергоатомиздат',
  language: 'ru',
  doi_or_url: '10.1234/boiler.2023.01',
  license_info: 'CC-BY-4.0',
  translation_status: 'translated',
  verification_status: 'verified',
  chapter_page_refs: [{ chapter: 'Chapter 3: Economizers', page_start: 42, page_end: 58 }],
  doi: '10.1234/boiler.2023.01',
  source_provider: 'openalex',
  pdf_url: 'https://example.org/boiler.pdf',
  copyright_mode: 'full_translation_permitted',
  credibility_score: 0.92,
  validation_score: 0.95,
  abstract_original: 'Исследование тепловых потерь парового котла.',
  summary_uzbek: "Bug' qozoni issiqlik yo'qotishlarini kamaytirish tadqiqoti.",
  document_type: 'book',
  is_indexed: true,
  created_at: '2026-03-01T10:00:00Z',
  updated_at: '2026-03-01T10:05:00Z',
};

const MOCK_DOC_DETAIL: ResearchDocumentDetail = {
  ...MOCK_DOC_SUMMARY,
  chunks: [
    {
      id: 'chunk-1',
      document_id: 'doc-uuid-1',
      chunk_index: 0,
      chapter_title: 'Chapter 3: Economizers',
      page_start: 42,
      page_end: 45,
      content_original: 'КПД котла η = 100 - (q2 + q3 + q4 + q5 + q6).',
      content_uzbek: "Qozon FIKi η = 100 - (q2 + q3 + q4 + q5 + q6) formula bilan aniqlanadi.",
      formulas: [{ expression: 'η = 100 - (q2 + q3 + q4 + q5 + q6)' }],
      tables: [{ title: 'Heat loss breakdown' }],
    },
  ],
};

const MOCK_ASK_RESPONSE: ResearchAskResponse = {
  query: HERO_DEFAULT_QUERY,
  category: 'boilers_turbines',
  lang: 'uz',
  job_id: 'job-ask-1',
  answer:
    "### Bug' qozonlarining FIKini oshirish\n1. Ekonomayzer o'rnatish orqali chiqindi gaz haroratini pasaytirish.\n- Formula: `η = 100 - (q2 + q3 + q4 + q5 + q6)`",
  sources: [],
  citations: [
    {
      index: 1,
      document_id: 'doc-uuid-1',
      original_title: MOCK_DOC_SUMMARY.original_title,
      uzbek_title: MOCK_DOC_SUMMARY.uzbek_title,
      title: MOCK_DOC_SUMMARY.original_title,
      authors: MOCK_DOC_SUMMARY.authors,
      publication_year: 2023,
      publisher: 'Энергоатомиздат',
      language: 'ru',
      doi_or_url: '10.1234/boiler.2023.01',
      url: 'https://doi.org/10.1234/boiler.2023.01',
      license_info: 'CC-BY-4.0',
      chapter_page_ref: 'Chapter 3, pp. 42–45',
      chapter_title: 'Chapter 3',
      page_start: 42,
      page_end: 45,
      snippet: 'Ekonomayzer...',
      score: 0.94,
      verification_status: 'verified',
      translation_status: 'translated',
    },
  ],
  indexed_documents_count: 3,
  pipeline_steps_completed: 12,
  auto_discovered: true,
  engine_used: 'rag_deterministic',
};

const MOCK_SEARCH_RESPONSE: ResearchSearchResponse = {
  query: 'steam boiler efficiency',
  ru_query: 'КПД паровых котлов',
  en_query: 'steam boiler thermal efficiency',
  category: 'boilers_turbines',
  total: 1,
  duplicates_removed: 3,
  providers_queried: ['openalex', 'crossref'],
  provider_statuses: [
    {
      provider: 'openalex',
      language: 'ru',
      status: 'ok',
      count: 1,
      total_available: 24,
      latency_ms: 310,
      error_message: null,
    },
  ],
  items: [
    {
      original_title: 'Оптимизация теплового баланса парового котла',
      title: 'Оптимизация теплового баланса парового котла',
      authors: ['П.С. Петров'],
      publication_year: 2024,
      publisher: 'МЭИ',
      language: 'ru',
      doi: '10.5555/mpei.2024',
      doi_or_url: '10.5555/mpei.2024',
      url: 'https://doi.org/10.5555/mpei.2024',
      pdf_url: 'https://example.org/mpei.pdf',
      license_info: 'CC-BY-4.0',
      is_oa: true,
      source_provider: 'openalex',
      document_type: 'paper',
      abstract_original: 'Тепловой баланс котла при 13 МПа и 540 °C.',
      citations_count: 14,
      relevance_score: 0.89,
    },
  ],
};

const MOCK_TRANSLATION_EXCERPT: TranslateResponse = {
  id: 'tr-uuid-1',
  document_id: null,
  source_lang: 'ru',
  target_lang: 'uz',
  source_text: 'Термический КПД η = 1 - T_2/T_1 при 13 МПа и 540 °C.',
  translated_text: 'Termik FIK η = 1 - T_2/T_1, 13 МПа va 540 °C da.',
  uzbek_title: null,
  copyright_mode: 'excerpt_only',
  translation_status: 'excerpt_translated',
  copyright_notice: 'Copyrighted book: only permitted excerpt translated.',
  preserved_formulas: ['η = 1 - T_2/T_1', 'Q = m * c * ΔT'],
  preserved_si_units: ['МПа', '°C', 'кВт'],
  terminology_pairs: [{ ru: 'паровой котел', uz: "bug' qozoni" }],
  validation_report: { passed: true, score: 0.96 },
  engine_used: 'glossary_engine',
  created_at: '2026-03-02T12:00:00Z',
};

const MOCK_KB_RESPONSE: KBSearchResponse = {
  query: 'economizer',
  total: 1,
  items: [
    {
      chunk_id: 'chunk-kb-1',
      document_id: 'doc-uuid-1',
      original_title: MOCK_DOC_SUMMARY.original_title,
      uzbek_title: MOCK_DOC_SUMMARY.uzbek_title,
      authors: MOCK_DOC_SUMMARY.authors,
      publication_year: 2023,
      publisher: 'Энергоатомиздат',
      doi_or_url: '10.1234/boiler.2023.01',
      language: 'ru',
      license_info: 'CC-BY-4.0',
      verification_status: 'verified',
      translation_status: 'translated',
      copyright_mode: 'full_translation_permitted',
      chapter_title: 'Chapter 3: Economizers',
      page_start: 42,
      page_end: 45,
      content_original: 'Экономайзер снижает температуру уходящих газов.',
      content_uzbek: 'Ekonomayzer chiqindi gazlar haroratini pasaytiradi.',
      formulas: [{ expression: 'Q = m * c * ΔT' }],
      score: 0.91,
      rrf_score: 0.0325,
      vector_distance: 0.1421,
      fts_rank: 0.7812,
    },
  ],
};

const MOCK_RAG_RESPONSE: RAGQueryResponse = {
  query: 'How do economizers improve boiler efficiency?',
  lang: 'en',
  answer: '### Economizer Impact\n1. Recovers flue gas heat to preheat feedwater.',
  citations: MOCK_ASK_RESPONSE.citations,
  retrieved_chunks_count: 4,
  auto_discovered: false,
  ai_mode: 'deterministic',
  engine_used: 'rag_deterministic',
};

const MOCK_APPROVAL_ITEM: ApprovalItem = {
  id: 'app-uuid-1',
  document_id: 'doc-uuid-1',
  document_title: 'Uncertain Boiler Handbook',
  action_type: 'verify_uncertain_source',
  reason: 'License metadata incomplete — requires human review',
  status: 'pending',
  reviewed_by: null,
  review_note: null,
  created_at: '2026-03-02T14:00:00Z',
  reviewed_at: null,
};

const MOCK_ACTIVITY_RESPONSE: AgentActivityListResponse = {
  items: [
    {
      id: 'log-1',
      job_id: 'job-1',
      document_id: 'doc-uuid-1',
      agent_name: 'ResearchAgent',
      step_number: 1,
      action: 'search_providers',
      status: 'completed',
      duration_ms: 420,
      details: {},
      error_message: null,
      created_at: '2026-03-02T14:01:00Z',
    },
  ],
  total: 1,
  limit: 50,
  offset: 0,
  rate_limits: [
    {
      provider: 'openalex',
      requests_made: 5,
      rate_limit_hits: 0,
      last_status: 'ok',
      last_latency_ms: 210,
      rate_limited_until: null,
      last_error: null,
    },
  ],
  active_jobs: [
    {
      id: 'job-active-1',
      job_id: 'job-active-1',
      user_id: STUDENT_USER.id,
      query: HERO_DEFAULT_QUERY,
      category: 'boilers_turbines',
      status: 'running',
      current_step: 6,
      total_steps: 12,
      stats: {},
      result_summary: {},
      created_at: '2026-03-02T14:00:00Z',
      completed_at: null,
      recent_logs: [],
    },
  ],
  pending_approvals_count: 1,
};

function renderPage() {
  return render(
    <AppProviders>
      <MemoryRouter>
        <ResearchCenterPage />
      </MemoryRouter>
    </AppProviders>
  );
}

function collectLeafKeys(obj: unknown, prefix = ''): string[] {
  if (typeof obj !== 'object' || obj === null || Array.isArray(obj)) {
    return [prefix];
  }
  return Object.entries(obj as Record<string, unknown>)
    .flatMap(([k, v]) => collectLeafKeys(v, prefix ? `${prefix}.${k}` : k))
    .sort();
}

describe('AI Research Center (M5) — i18n, Guest Safety, 8 Sub-Sections & RBAC', () => {
  beforeEach(() => {
    clearTokens();
    window.localStorage.setItem(LANG_STORAGE_KEY, 'en');
  });

  afterEach(() => {
    vi.restoreAllMocks();
    clearTokens();
  });

  it('maintains 100% trilingual key parity across UZ, RU, and EN plus badge helpers', () => {
    const uzKeys = collectLeafKeys(RESEARCH_CENTER_I18N.uz);
    const ruKeys = collectLeafKeys(RESEARCH_CENTER_I18N.ru);
    const enKeys = collectLeafKeys(RESEARCH_CENTER_I18N.en);
    expect(uzKeys).toEqual(enKeys);
    expect(ruKeys).toEqual(enKeys);
    expect(RESEARCH_CATEGORIES).toHaveLength(10);

    expect(formatExternalHref('10.1234/test')).toBe('https://doi.org/10.1234/test');
    expect(formatExternalHref('https://arxiv.org/abs/1234')).toBe('https://arxiv.org/abs/1234');
    expect(formatExternalHref('')).toBe('#');
    expect(getCopyrightBadgeClass('full_translation_permitted')).toContain('emerald');
    expect(getCopyrightBadgeClass('needs_human_review')).toContain('amber');
    expect(getCopyrightBadgeClass('excerpt_only')).toContain('rose');
    expect(getStatusBadgeClass('verified')).toContain('emerald');
    expect(getStatusBadgeClass('failed')).toContain('rose');
    expect(getStatusBadgeClass('pending')).toContain('amber');
  });

  it('renders cleanly for guests with Sign-In CTA and fires ZERO protected GET requests', async () => {
    const listDocsSpy = vi.spyOn(researchApi, 'listDocuments');
    const activitySpy = vi.spyOn(researchApi, 'getMonitorActivity');
    const askSpy = vi.spyOn(researchApi, 'ask');

    renderPage();

    expect(screen.getByText('AI Research Center')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /Sign in/i })).toHaveAttribute('href', '/login');
    expect(screen.getAllByRole('tab')).toHaveLength(8);

    // Clicking hero search as guest should NOT fire researchApi.ask
    await userEvent.click(screen.getByTestId('hero-ask-submit'));
    expect(askSpy).not.toHaveBeenCalled();
    expect(listDocsSpy).not.toHaveBeenCalled();
    expect(activitySpy).not.toHaveBeenCalled();
  });

  it('runs Hero Autonomous Search with student query and opens DocumentDetailModal showing all 11 metadata fields', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    const askSpy = vi.spyOn(researchApi, 'ask').mockResolvedValue(MOCK_ASK_RESPONSE);
    const getDocSpy = vi.spyOn(researchApi, 'getDocument').mockResolvedValue(MOCK_DOC_DETAIL);

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    const heroInput = screen.getByTestId('hero-research-input');
    await userEvent.clear(heroInput);
    await userEvent.type(heroInput, HERO_DEFAULT_QUERY);
    await userEvent.click(screen.getByTestId('hero-ask-submit'));

    await waitFor(() => expect(askSpy).toHaveBeenCalledTimes(1));
    expect(askSpy).toHaveBeenCalledWith(
      expect.objectContaining({ query: HERO_DEFAULT_QUERY })
    );

    const resultPanel = await screen.findByTestId('hero-ask-result');
    expect(within(resultPanel).getByText(/12\/12/)).toBeInTheDocument();
    expect(within(resultPanel).getByText(/Повышение КПД паровых котлов ТЭС/)).toBeInTheDocument();

    // Open DocumentDetailModal from citation
    await userEvent.click(within(resultPanel).getByRole('button', { name: /Inspect Document/i }));
    await waitFor(() => expect(getDocSpy).toHaveBeenCalledWith('doc-uuid-1'));

    const modalContent = await screen.findByTestId('document-detail-content');
    // Verify all 11 required metadata fields + chunks/formulas render
    expect(within(modalContent).getByText('Повышение КПД паровых котлов ТЭС')).toBeInTheDocument();
    expect(within(modalContent).getByText("IES bug' qozonlarining FIKini oshirish")).toBeInTheDocument();
    expect(within(modalContent).getByText(/А\.И\. Сидоров/)).toBeInTheDocument();
    expect(within(modalContent).getByText('2023')).toBeInTheDocument();
    expect(within(modalContent).getByText('Энергоатомиздат')).toBeInTheDocument();
    expect(within(modalContent).getByText('10.1234/boiler.2023.01')).toBeInTheDocument();
    expect(within(modalContent).getByText('CC-BY-4.0')).toBeInTheDocument();
    expect(within(modalContent).getByText(/Chapter 3: Economizers \(pp\. 42–58\)/)).toBeInTheDocument();
    expect(within(modalContent).getByText('η = 100 - (q2 + q3 + q4 + q5 + q6)')).toBeInTheDocument();
  });

  it('launches 12-step background pipeline job from Hero bar', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    const completedJob: ResearchJobResponse = {
      id: 'job-bg-1',
      job_id: 'job-bg-1',
      user_id: STUDENT_USER.id,
      query: HERO_DEFAULT_QUERY,
      category: null,
      status: 'completed',
      current_step: 12,
      total_steps: 12,
      stats: {},
      result_summary: {},
      created_at: '2026-03-02T14:00:00Z',
      completed_at: '2026-03-02T14:01:00Z',
      recent_logs: MOCK_ACTIVITY_RESPONSE.items,
    };
    const createJobSpy = vi.spyOn(researchApi, 'createJob').mockResolvedValue(completedJob);

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    await userEvent.click(screen.getByTestId('hero-run-job-btn'));
    await waitFor(() => expect(createJobSpy).toHaveBeenCalledTimes(1));

    const tracker = await screen.findByTestId('hero-job-tracker');
    expect(within(tracker).getByText(/completed · Step 12\/12/i)).toBeInTheDocument();
    expect(within(tracker).getByText(/ResearchAgent/)).toBeInTheDocument();
  });

  it('exercises Tab 1 (Literature Search) and hands off candidate to Tab 2 (RU→UZ Translation with copyright warning & formula/SI chips)', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    vi.spyOn(researchApi, 'search').mockResolvedValue(MOCK_SEARCH_RESPONSE);
    const translateSpy = vi.spyOn(researchApi, 'translate').mockResolvedValue(MOCK_TRANSLATION_EXCERPT);

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    // Tab 1: Search
    const searchPanel = screen.getByTestId('tab-panel-search');
    await userEvent.type(
      within(searchPanel).getByRole('textbox', { name: /Search Engineering Literature/i }),
      'steam boiler efficiency'
    );
    await userEvent.click(within(searchPanel).getByRole('button', { name: /Search Literature/i }));

    expect(
      await within(searchPanel).findByText('Оптимизация теплового баланса парового котла')
    ).toBeInTheDocument();
    expect(within(searchPanel).getByText('КПД паровых котлов')).toBeInTheDocument();

    // Handoff to Tab 2
    await userEvent.click(within(searchPanel).getByRole('button', { name: /Translate Excerpt/i }));
    const trPanel = await screen.findByTestId('tab-panel-translate');

    // Submit translation
    await userEvent.click(within(trPanel).getByRole('button', { name: /Translate to Uzbek/i }));
    await waitFor(() => expect(translateSpy).toHaveBeenCalledTimes(1));

    const trResult = await screen.findByTestId('translation-result');
    expect(
      within(trResult).getByText('Copyrighted book: only permitted excerpt translated.')
    ).toBeInTheDocument();
    expect(within(trResult).getByText('η = 1 - T_2/T_1')).toBeInTheDocument();
    expect(within(trResult).getByText('МПа')).toBeInTheDocument();
    expect(within(trResult).getByText("bug' qozoni")).toBeInTheDocument();
  });

  it('exercises Tabs 3, 4, 5, 6, 7 (Books, Papers, RAG Tutor, Translation History, Verified KB)', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    vi.spyOn(researchApi, 'listDocuments').mockResolvedValue({
      items: [MOCK_DOC_SUMMARY],
      total: 1,
      limit: 10,
      offset: 0,
    });
    vi.spyOn(researchApi, 'tutorQuery').mockResolvedValue(MOCK_RAG_RESPONSE);
    vi.spyOn(researchApi, 'listTranslations').mockResolvedValue({
      items: [MOCK_TRANSLATION_EXCERPT],
      total: 1,
      limit: 10,
      offset: 0,
    });
    vi.spyOn(researchApi, 'searchKnowledgeBase').mockResolvedValue(MOCK_KB_RESPONSE);

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    // Tab 3: Books
    await userEvent.click(screen.getByRole('tab', { name: /Scientific Books/i }));
    expect(await screen.findByTestId('tab-panel-books')).toBeInTheDocument();
    expect(await screen.findByText('Повышение КПД паровых котлов ТЭС')).toBeInTheDocument();

    // Tab 4: Papers
    await userEvent.click(screen.getByRole('tab', { name: /Research Papers/i }));
    expect(await screen.findByTestId('tab-panel-papers')).toBeInTheDocument();

    // Tab 5: RAG Tutor
    await userEvent.click(screen.getByRole('tab', { name: /AI Tutor \(RAG\)/i }));
    const tutorPanel = await screen.findByTestId('tab-panel-tutor');
    await userEvent.type(
      within(tutorPanel).getByRole('textbox', { name: /AI Engineering Tutor/i }),
      'How do economizers improve boiler efficiency?'
    );
    await userEvent.click(within(tutorPanel).getByRole('button', { name: /Ask Tutor/i }));
    expect(
      await within(tutorPanel).findByText(/Recovers flue gas heat to preheat feedwater/)
    ).toBeInTheDocument();

    // Tab 6: Translation History
    await userEvent.click(screen.getByRole('tab', { name: /Translation History/i }));
    const histPanel = await screen.findByTestId('tab-panel-history');
    expect(await within(histPanel).findByText(/Termik FIK/)).toBeInTheDocument();
    await userEvent.click(within(histPanel).getByRole('button', { name: /Details/i }));
    expect(within(histPanel).getByText('Source text')).toBeInTheDocument();

    // Tab 7: Verified Knowledge Base
    await userEvent.click(screen.getByRole('tab', { name: /Verified KB/i }));
    const kbPanel = await screen.findByTestId('tab-panel-kb');
    await userEvent.type(
      within(kbPanel).getByRole('textbox', { name: /Verified Knowledge Base/i }),
      'economizer'
    );
    await userEvent.click(within(kbPanel).getByRole('button', { name: /Hybrid Search/i }));
    expect(await within(kbPanel).findByText(/RRF Score: 0\.0325/)).toBeInTheDocument();
    expect(within(kbPanel).getByText(/Vector Distance: 0\.1421/)).toBeInTheDocument();
    expect(within(kbPanel).getByText(/FTS Rank: 0\.7812/)).toBeInTheDocument();
  });

  it('enforces HITL RBAC in Tab 8: student sees read-only badge, admin can Approve/Reject', async () => {
    // 1. Student view: read-only
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    vi.spyOn(researchApi, 'getMonitorActivity').mockResolvedValue(MOCK_ACTIVITY_RESPONSE);
    vi.spyOn(researchApi, 'listApprovals').mockResolvedValue({
      items: [MOCK_APPROVAL_ITEM],
      total: 1,
      limit: 30,
      offset: 0,
    });

    const { unmount } = renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    await userEvent.click(screen.getByRole('tab', { name: /Agent Monitor/i }));
    const monitorPanel = await screen.findByTestId('tab-panel-monitor');
    expect(await within(monitorPanel).findByText('Uncertain Boiler Handbook')).toBeInTheDocument();
    expect(within(monitorPanel).getByTestId('hitl-readonly-badge')).toBeInTheDocument();
    expect(within(monitorPanel).queryByRole('button', { name: /^Approve$/i })).not.toBeInTheDocument();
    unmount();

    // 2. Admin view: Approve button enabled and calls decideApproval
    vi.spyOn(authApi, 'getMe').mockResolvedValue(ADMIN_USER);
    const decideSpy = vi.spyOn(researchApi, 'decideApproval').mockResolvedValue({
      ...MOCK_APPROVAL_ITEM,
      status: 'approved',
      review_note: 'Verified by admin',
    });

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());
    await userEvent.click(screen.getByRole('tab', { name: /Agent Monitor/i }));

    const adminMonitor = await screen.findByTestId('tab-panel-monitor');
    expect(await within(adminMonitor).findByText('Uncertain Boiler Handbook')).toBeInTheDocument();
    expect(within(adminMonitor).queryByTestId('hitl-readonly-badge')).not.toBeInTheDocument();

    const notesInput = within(adminMonitor).getByPlaceholderText(/Review notes/i);
    await userEvent.type(notesInput, 'Verified by admin');
    await userEvent.click(within(adminMonitor).getByRole('button', { name: /^Approve$/i }));

    await waitFor(() =>
      expect(decideSpy).toHaveBeenCalledWith('app-uuid-1', {
        decision: 'approved',
        notes: 'Verified by admin',
      })
    );
  });

  it('displays AlertBanner when researchApi.ask rejects with an API error', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    vi.spyOn(researchApi, 'ask').mockRejectedValue(new Error('Upstream provider timeout'));

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    await userEvent.click(screen.getByTestId('hero-ask-submit'));
    expect(await screen.findByText('Upstream provider timeout')).toBeInTheDocument();
  });

  it('covers Hero presets, Translation sample/controls, DocumentsLibrary filters & pagination, and RAG Tutor clear/inspect', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(STUDENT_USER);
    const listDocsSpy = vi.spyOn(researchApi, 'listDocuments').mockResolvedValue({
      items: [MOCK_DOC_SUMMARY],
      total: 15,
      limit: 10,
      offset: 0,
    });
    const getDocSpy = vi.spyOn(researchApi, 'getDocument').mockResolvedValue(MOCK_DOC_DETAIL);
    const translateSpy = vi
      .spyOn(researchApi, 'translate')
      .mockRejectedValueOnce(new Error('Translation service unavailable'));
    vi.spyOn(researchApi, 'tutorQuery').mockResolvedValue(MOCK_RAG_RESPONSE);

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    // Click a Hero preset chip and verify input updates
    const firstEnPreset = RESEARCH_CENTER_I18N.en.hero.presets[0];
    const presetBtn = screen.getByRole('button', { name: firstEnPreset });
    await userEvent.click(presetBtn);
    expect(screen.getByTestId('hero-research-input')).toHaveValue(firstEnPreset);

    // Tab 2: Load Formula & SI Sample, toggle checkboxes, trigger error path
    await userEvent.click(screen.getByRole('tab', { name: /RU→UZ Translation/i }));
    const trPanel = await screen.findByTestId('tab-panel-translate');
    await userEvent.click(within(trPanel).getByRole('button', { name: /Load Formula & SI Sample/i }));
    await userEvent.click(within(trPanel).getByLabelText(/Copyrighted book/i));
    await userEvent.click(within(trPanel).getByLabelText(/Include bilingual/i));
    await userEvent.selectOptions(within(trPanel).getByLabelText(/Copyright mode/i), 'excerpt_only');
    await userEvent.click(within(trPanel).getByRole('button', { name: /Translate to Uzbek/i }));
    await waitFor(() => expect(translateSpy).toHaveBeenCalledTimes(1));
    expect(await within(trPanel).findByText('Translation service unavailable')).toBeInTheDocument();

    // Tab 3: Books filters, pagination, and View Details
    await userEvent.click(screen.getByRole('tab', { name: /Scientific Books/i }));
    const booksPanel = await screen.findByTestId('tab-panel-books');
    expect(await within(booksPanel).findByText('Повышение КПД паровых котлов ТЭС')).toBeInTheDocument();
    await userEvent.click(within(booksPanel).getByRole('button', { name: /Next/i }));
    await waitFor(() =>
      expect(listDocsSpy).toHaveBeenCalledWith(expect.objectContaining({ offset: 10 }))
    );
    await userEvent.click(within(booksPanel).getByRole('button', { name: /Previous/i }));
    await userEvent.type(within(booksPanel).getByPlaceholderText(/Search by title/i), 'boiler');
    await userEvent.click(within(booksPanel).getByRole('button', { name: /Refresh/i }));
    await userEvent.click(within(booksPanel).getByRole('button', { name: /View Details & Chunks/i }));
    await waitFor(() => expect(getDocSpy).toHaveBeenCalledWith('doc-uuid-1'));
    await userEvent.click(screen.getByRole('button', { name: /^Close$/i }));

    // Tab 5: RAG Tutor clear thread & controls
    await userEvent.click(screen.getByRole('tab', { name: /AI Tutor \(RAG\)/i }));
    const tutorPanel = await screen.findByTestId('tab-panel-tutor');
    await userEvent.click(within(tutorPanel).getByLabelText(/Auto-discover/i));
    await userEvent.type(
      within(tutorPanel).getByRole('textbox', { name: /AI Engineering Tutor/i }),
      'Boiler losses?'
    );
    await userEvent.click(within(tutorPanel).getByRole('button', { name: /Ask Tutor/i }));
    expect(
      await within(tutorPanel).findByText(/Recovers flue gas heat to preheat feedwater/)
    ).toBeInTheDocument();
    await userEvent.click(within(tutorPanel).getByRole('button', { name: /Clear thread/i }));
    expect(
      within(tutorPanel).getByText(/Ask a question to receive a cited engineering response/i)
    ).toBeInTheDocument();
  });

  it('covers Admin TranslationHistory all_users toggle and AgentMonitor Reject & filter controls', async () => {
    setTokens('access-tok', 'refresh-tok');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(ADMIN_USER);
    const listTrSpy = vi.spyOn(researchApi, 'listTranslations').mockResolvedValue({
      items: [MOCK_TRANSLATION_EXCERPT],
      total: 12,
      limit: 10,
      offset: 0,
    });
    const actSpy = vi.spyOn(researchApi, 'getMonitorActivity').mockResolvedValue(MOCK_ACTIVITY_RESPONSE);
    vi.spyOn(researchApi, 'listApprovals').mockResolvedValue({
      items: [MOCK_APPROVAL_ITEM],
      total: 1,
      limit: 30,
      offset: 0,
    });
    const decideSpy = vi.spyOn(researchApi, 'decideApproval').mockResolvedValue({
      ...MOCK_APPROVAL_ITEM,
      status: 'rejected',
      review_note: 'Insufficient license',
    });

    renderPage();
    await waitFor(() => expect(screen.queryByRole('link', { name: /Sign in/i })).not.toBeInTheDocument());

    // Tab 6: Admin all_users toggle + pagination
    await userEvent.click(screen.getByRole('tab', { name: /Translation History/i }));
    const histPanel = await screen.findByTestId('tab-panel-history');
    await userEvent.click(within(histPanel).getByLabelText(/All users \(Admin\)/i));
    await waitFor(() =>
      expect(listTrSpy).toHaveBeenCalledWith(expect.objectContaining({ all_users: true }))
    );
    await userEvent.click(within(histPanel).getByRole('button', { name: /Next/i }));

    // Tab 8: Admin Reject + agent filter + refresh
    await userEvent.click(screen.getByRole('tab', { name: /Agent Monitor/i }));
    const monPanel = await screen.findByTestId('tab-panel-monitor');
    expect(await within(monPanel).findByText('Uncertain Boiler Handbook')).toBeInTheDocument();
    await userEvent.type(within(monPanel).getByPlaceholderText(/Filter by agent name/i), 'Research');
    await waitFor(() =>
      expect(actSpy).toHaveBeenCalledWith(expect.objectContaining({ agent_name: 'Research' }))
    );
    await userEvent.click(within(monPanel).getByRole('button', { name: /^Reject$/i }));
    await waitFor(() =>
      expect(decideSpy).toHaveBeenCalledWith('app-uuid-1', {
        decision: 'rejected',
        notes: null,
      })
    );
  });
});
