import { apiClient } from './client';

export const RESEARCH_TIMEOUT_MS = 120_000;

export type ResearchCategory =
  | 'thermal_power'
  | 'thermodynamics'
  | 'boilers_turbines'
  | 'solar_pv'
  | 'bess'
  | 'electrical_power'
  | 'energy_auditing'
  | 'energy_efficiency'
  | 'heat_transfer'
  | 'industrial_energy';

export type CopyrightMode =
  | 'full_translation_permitted'
  | 'needs_human_review'
  | 'excerpt_only';

export type DocumentType = 'paper' | 'book' | 'thesis' | 'report';
export type JobStatus = 'queued' | 'running' | 'completed' | 'partial' | 'failed';
export type ApprovalActionType =
  | 'verify_uncertain_source'
  | 'approve_translation'
  | 'delete_verified_doc';
export type ApprovalStatus = 'pending' | 'approved' | 'rejected';
export type LangCode = 'uz' | 'ru' | 'en';

// ---------------------------------------------------------------------------
// 1. Search & Autonomous Ask
// ---------------------------------------------------------------------------
export interface ResearchSearchRequest {
  query: string;
  category?: ResearchCategory | null;
  languages?: string[];
  providers?: string[] | null;
  limit?: number;
}

export interface CandidatePublicationItem {
  original_title: string;
  title: string;
  authors: string[];
  publication_year: number | null;
  publisher: string | null;
  language: string;
  doi: string | null;
  doi_or_url: string;
  url: string;
  pdf_url: string | null;
  license_info: string | null;
  is_oa: boolean;
  source_provider: string;
  document_type: string;
  abstract_original: string | null;
  citations_count: number;
  relevance_score: number;
}

export interface ProviderStatusItem {
  provider: string;
  language: string;
  status: string;
  count: number;
  total_available: number;
  latency_ms: number;
  error_message: string | null;
}

export interface ResearchSearchResponse {
  query: string;
  ru_query: string;
  en_query: string;
  category: string | null;
  total: number;
  duplicates_removed: number;
  providers_queried: string[];
  provider_statuses: ProviderStatusItem[];
  items: CandidatePublicationItem[];
}

export interface ResearchAskRequest {
  query: string;
  category?: ResearchCategory | null;
  lang?: LangCode;
  max_results?: number;
}

export interface ResearchSourceItem {
  document_id: string;
  original_title: string;
  uzbek_title: string | null;
  title: string;
  authors: string[];
  publication_year: number | null;
  publisher: string | null;
  language: string;
  doi: string | null;
  doi_or_url: string;
  url: string;
  license_info: string | null;
  copyright_mode: string;
  verification_status: string;
  translation_status: string;
  source_provider: string | null;
  chapter_page_refs: Array<Record<string, unknown>>;
}

export interface CitationOut {
  index: number;
  document_id: string;
  original_title: string;
  uzbek_title: string | null;
  title: string;
  authors: string[];
  publication_year: number | null;
  publisher: string | null;
  language: string;
  doi_or_url: string;
  url: string;
  license_info: string | null;
  chapter_page_ref: string;
  chapter_title: string | null;
  page_start: number | null;
  page_end: number | null;
  snippet: string | null;
  score: number | null;
  verification_status: string;
  translation_status: string;
}

export interface ResearchAskResponse {
  query: string;
  category: string | null;
  lang: string;
  job_id: string | null;
  answer: string;
  sources: ResearchSourceItem[];
  citations: CitationOut[];
  indexed_documents_count: number;
  pipeline_steps_completed: number;
  auto_discovered: boolean;
  engine_used: string;
}

// ---------------------------------------------------------------------------
// 2. Research Pipeline Jobs & Activity Logs
// ---------------------------------------------------------------------------
export interface ResearchJobCreateRequest {
  query: string;
  category?: ResearchCategory | null;
  languages?: string[];
  max_results?: number;
  limit_per_provider?: number;
  lang?: LangCode;
  auto_translate?: boolean;
}

export interface AgentActivityLogItem {
  id: string;
  job_id: string | null;
  document_id: string | null;
  agent_name: string;
  step_number: number | null;
  action: string;
  status: string;
  duration_ms: number;
  details: Record<string, unknown>;
  error_message: string | null;
  created_at: string;
}

export interface ResearchJobResponse {
  id: string;
  job_id: string;
  user_id: string | null;
  query: string;
  category: string | null;
  status: JobStatus;
  current_step: number;
  total_steps: number;
  stats: Record<string, unknown>;
  result_summary: Record<string, unknown>;
  created_at: string;
  completed_at: string | null;
  recent_logs: AgentActivityLogItem[];
}

// ---------------------------------------------------------------------------
// 3. Knowledge Base Documents (All 11 Required Metadata Fields)
// ---------------------------------------------------------------------------
export interface DocumentChunkItem {
  id: string;
  document_id: string;
  chunk_index: number;
  chapter_title: string | null;
  page_start: number | null;
  page_end: number | null;
  content_original: string;
  content_uzbek: string | null;
  formulas: Array<Record<string, unknown>>;
  tables: Array<Record<string, unknown>>;
}

export interface ResearchDocumentSummary {
  id: string;
  category: string | null;
  // 11 required metadata fields (ORIGINAL_REQUEST.md § 4)
  original_title: string;
  uzbek_title: string | null;
  authors: string[];
  publication_year: number | null;
  publisher: string | null;
  language: string;
  doi_or_url: string;
  license_info: string | null;
  translation_status: string;
  verification_status: string;
  chapter_page_refs: Array<Record<string, unknown>>;
  // Operational fields
  doi: string | null;
  source_provider: string | null;
  pdf_url: string | null;
  copyright_mode: string;
  credibility_score: number | null;
  validation_score: number | null;
  abstract_original: string | null;
  summary_uzbek: string | null;
  document_type: string;
  is_indexed: boolean;
  created_at: string;
  updated_at: string;
}

export interface ResearchDocumentDetail extends ResearchDocumentSummary {
  chunks: DocumentChunkItem[];
}

export interface ResearchDocumentListResponse {
  items: ResearchDocumentSummary[];
  total: number;
  limit: number;
  offset: number;
}

export interface ListDocumentsParams {
  limit?: number;
  offset?: number;
  category?: ResearchCategory | string;
  document_type?: DocumentType | string;
  language?: string;
  verification_status?: string;
  verified_only?: boolean;
  translation_status?: string;
  copyright_mode?: CopyrightMode | string;
  q?: string;
}

// ---------------------------------------------------------------------------
// 4. Russian -> Uzbek Engineering Translation & History
// ---------------------------------------------------------------------------
export interface TranslateRequest {
  text?: string | null;
  document_id?: string | null;
  source_lang?: string;
  target_lang?: string;
  license?: string | null;
  copyright_mode?: CopyrightMode | null;
  is_copyrighted_book?: boolean;
  include_bilingual?: boolean;
}

export interface TranslateResponse {
  id: string;
  document_id: string | null;
  source_lang: string;
  target_lang: string;
  source_text: string;
  translated_text: string;
  uzbek_title: string | null;
  copyright_mode: CopyrightMode;
  translation_status: string;
  copyright_notice: string | null;
  preserved_formulas: string[];
  preserved_si_units: string[];
  terminology_pairs: Array<Record<string, string>>;
  validation_report: Record<string, unknown>;
  engine_used: string;
  created_at: string;
}

export interface TranslationListResponse {
  items: TranslateResponse[];
  total: number;
  limit: number;
  offset: number;
}

export interface ListTranslationsParams {
  limit?: number;
  offset?: number;
  document_id?: string;
  all_users?: boolean;
}

// ---------------------------------------------------------------------------
// 5. Knowledge Base Hybrid Search & RAG AI Tutor
// ---------------------------------------------------------------------------
export interface KBSearchRequest {
  query: string;
  category?: ResearchCategory | null;
  language?: string | null;
  verified_only?: boolean;
  limit?: number;
}

export interface KBSearchHitItem {
  chunk_id: string;
  document_id: string;
  original_title: string;
  uzbek_title: string | null;
  authors: string[];
  publication_year: number | null;
  publisher: string | null;
  doi_or_url: string;
  language: string;
  license_info: string | null;
  verification_status: string;
  translation_status: string;
  copyright_mode: string;
  chapter_title: string | null;
  page_start: number | null;
  page_end: number | null;
  content_original: string;
  content_uzbek: string | null;
  formulas: Array<Record<string, unknown>>;
  score: number;
  rrf_score: number;
  vector_distance: number | null;
  fts_rank: number | null;
}

export interface KBSearchResponse {
  query: string;
  total: number;
  items: KBSearchHitItem[];
}

export interface RAGQueryRequest {
  query: string;
  lang?: LangCode;
  category?: ResearchCategory | null;
  top_k?: number;
  auto_discover_if_sparse?: boolean;
}

export interface RAGQueryResponse {
  query: string;
  lang: string;
  answer: string;
  citations: CitationOut[];
  retrieved_chunks_count: number;
  auto_discovered: boolean;
  ai_mode: string;
  engine_used: string;
}

// ---------------------------------------------------------------------------
// 6. Agent Activity Monitor & HITL Approval Queue
// ---------------------------------------------------------------------------
export interface ProviderRateLimitItem {
  provider: string;
  requests_made: number;
  rate_limit_hits: number;
  last_status: string;
  last_latency_ms: number;
  rate_limited_until: number | null;
  last_error: string | null;
}

export interface AgentActivityListResponse {
  items: AgentActivityLogItem[];
  total: number;
  limit: number;
  offset: number;
  rate_limits: ProviderRateLimitItem[];
  active_jobs: ResearchJobResponse[];
  pending_approvals_count: number;
}

export interface MonitorActivityParams {
  limit?: number;
  offset?: number;
  agent_name?: string;
  job_id?: string;
  status?: string;
}

export interface ApprovalItem {
  id: string;
  document_id: string;
  document_title: string | null;
  action_type: ApprovalActionType;
  reason: string;
  status: ApprovalStatus;
  reviewed_by: string | null;
  review_note: string | null;
  created_at: string;
  reviewed_at: string | null;
}

export interface ApprovalListResponse {
  items: ApprovalItem[];
  total: number;
  limit: number;
  offset: number;
}

export interface ListApprovalsParams {
  limit?: number;
  offset?: number;
  status?: ApprovalStatus | string;
  action_type?: ApprovalActionType | string;
}

export interface ApprovalDecisionRequest {
  decision: 'approved' | 'rejected';
  notes?: string | null;
}

// ---------------------------------------------------------------------------
// API Client Methods (All 13 /api/v1/research/* Endpoints)
// ---------------------------------------------------------------------------
function cleanParams<T extends object>(params?: T): Record<string, unknown> | undefined {
  if (!params) return undefined;
  const cleaned: Record<string, unknown> = {};
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== null && value !== '') {
      cleaned[key] = value;
    }
  }
  return cleaned;
}

export const researchApi = {
  async ask(payload: ResearchAskRequest): Promise<ResearchAskResponse> {
    const { data } = await apiClient.post<ResearchAskResponse>('/research/ask', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    return data;
  },

  async search(payload: ResearchSearchRequest): Promise<ResearchSearchResponse> {
    const { data } = await apiClient.post<ResearchSearchResponse>('/research/search', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    return data;
  },

  async createJob(payload: ResearchJobCreateRequest): Promise<ResearchJobResponse> {
    const { data } = await apiClient.post<ResearchJobResponse>('/research/jobs', payload);
    return data;
  },

  async getJob(jobId: string): Promise<ResearchJobResponse> {
    const { data } = await apiClient.get<ResearchJobResponse>(`/research/jobs/${jobId}`);
    return data;
  },

  async listDocuments(params?: ListDocumentsParams): Promise<ResearchDocumentListResponse> {
    const { data } = await apiClient.get<ResearchDocumentListResponse>('/research/documents', {
      params: cleanParams(params),
    });
    return data;
  },

  async getDocument(documentId: string): Promise<ResearchDocumentDetail> {
    const { data } = await apiClient.get<ResearchDocumentDetail>(
      `/research/documents/${documentId}`
    );
    return data;
  },

  async translate(payload: TranslateRequest): Promise<TranslateResponse> {
    const { data } = await apiClient.post<TranslateResponse>('/research/translate', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    return data;
  },

  async listTranslations(params?: ListTranslationsParams): Promise<TranslationListResponse> {
    const { data } = await apiClient.get<TranslationListResponse>('/research/translations', {
      params: cleanParams(params),
    });
    return data;
  },

  async searchKnowledgeBase(payload: KBSearchRequest): Promise<KBSearchResponse> {
    const { data } = await apiClient.post<KBSearchResponse>('/research/kb/search', payload);
    return data;
  },

  async tutorQuery(payload: RAGQueryRequest): Promise<RAGQueryResponse> {
    const { data } = await apiClient.post<RAGQueryResponse>('/research/tutor/query', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    return data;
  },

  async getMonitorActivity(params?: MonitorActivityParams): Promise<AgentActivityListResponse> {
    const { data } = await apiClient.get<AgentActivityListResponse>('/research/monitor/activity', {
      params: cleanParams(params),
    });
    return data;
  },

  async listApprovals(params?: ListApprovalsParams): Promise<ApprovalListResponse> {
    const { data } = await apiClient.get<ApprovalListResponse>('/research/approvals', {
      params: cleanParams(params),
    });
    return data;
  },

  async decideApproval(
    approvalId: string,
    payload: ApprovalDecisionRequest
  ): Promise<ApprovalItem> {
    const { data } = await apiClient.post<ApprovalItem>(
      `/research/approvals/${approvalId}/decision`,
      payload
    );
    return data;
  },
};
