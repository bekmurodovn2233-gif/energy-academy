import { afterEach, describe, expect, it, vi } from 'vitest';
import { apiClient } from '../api/client';
import { RESEARCH_TIMEOUT_MS, researchApi } from '../api/research';

describe('researchApi — All 13 /api/v1/research/* Endpoints', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('1. POST /research/ask uses 120s timeout', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: {
        query: "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
        category: 'boilers_turbines',
        lang: 'uz',
        job_id: 'job-1',
        answer: 'Javob',
        sources: [],
        citations: [],
        indexed_documents_count: 2,
        pipeline_steps_completed: 12,
        auto_discovered: true,
        engine_used: 'rag_deterministic',
      },
    });

    const payload = {
      query: "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
      category: 'boilers_turbines' as const,
      lang: 'uz' as const,
      max_results: 5,
    };
    const res = await researchApi.ask(payload);

    expect(postSpy).toHaveBeenCalledWith('/research/ask', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    expect(RESEARCH_TIMEOUT_MS).toBe(120_000);
    expect(res.pipeline_steps_completed).toBe(12);
  });

  it('2. POST /research/search uses 120s timeout', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: {
        query: 'boiler efficiency',
        ru_query: 'КПД парового котла',
        en_query: 'steam boiler efficiency',
        category: null,
        total: 1,
        duplicates_removed: 2,
        providers_queried: ['openalex'],
        provider_statuses: [],
        items: [],
      },
    });

    const payload = { query: 'boiler efficiency', languages: ['ru', 'en'], limit: 10 };
    const res = await researchApi.search(payload);

    expect(postSpy).toHaveBeenCalledWith('/research/search', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    expect(res.duplicates_removed).toBe(2);
  });

  it('3. POST /research/jobs creates background pipeline job', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: { id: 'job-22', job_id: 'job-22', status: 'queued', current_step: 0, total_steps: 12 },
    });

    const payload = { query: 'Rankine cycle', lang: 'uz' as const, auto_translate: true };
    const res = await researchApi.createJob(payload);

    expect(postSpy).toHaveBeenCalledWith('/research/jobs', payload);
    expect(res.job_id).toBe('job-22');
  });

  it('4. GET /research/jobs/{job_id} fetches job status', async () => {
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValueOnce({
      data: { id: 'job-22', job_id: 'job-22', status: 'completed', current_step: 12, total_steps: 12 },
    });

    const res = await researchApi.getJob('job-22');
    expect(getSpy).toHaveBeenCalledWith('/research/jobs/job-22');
    expect(res.status).toBe('completed');
  });

  it('5. GET /research/documents cleans empty query params', async () => {
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValueOnce({
      data: { items: [], total: 0, limit: 10, offset: 0 },
    });

    await researchApi.listDocuments({
      document_type: 'book',
      limit: 10,
      offset: 0,
      q: '',
      language: undefined,
    });

    expect(getSpy).toHaveBeenCalledWith('/research/documents', {
      params: { document_type: 'book', limit: 10, offset: 0 },
    });
  });

  it('6. GET /research/documents/{document_id} fetches document detail with chunks', async () => {
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValueOnce({
      data: { id: 'doc-1', original_title: 'Steam Boilers', chunks: [] },
    });

    const res = await researchApi.getDocument('doc-1');
    expect(getSpy).toHaveBeenCalledWith('/research/documents/doc-1');
    expect(res.original_title).toBe('Steam Boilers');
  });

  it('7. POST /research/translate uses 120s timeout', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: {
        id: 'tr-1',
        copyright_mode: 'excerpt_only',
        preserved_formulas: ['η = 1 - T_2/T_1'],
        preserved_si_units: ['МПа', '°C'],
      },
    });

    const payload = {
      text: 'Термический КПД η = 1 - T_2/T_1 при 13 МПа и 540 °C',
      is_copyrighted_book: true,
    };
    const res = await researchApi.translate(payload);

    expect(postSpy).toHaveBeenCalledWith('/research/translate', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    expect(res.copyright_mode).toBe('excerpt_only');
  });

  it('8. GET /research/translations lists persisted translations', async () => {
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValueOnce({
      data: { items: [], total: 0, limit: 10, offset: 0 },
    });

    await researchApi.listTranslations({ limit: 10, offset: 0, all_users: true });
    expect(getSpy).toHaveBeenCalledWith('/research/translations', {
      params: { limit: 10, offset: 0, all_users: true },
    });
  });

  it('9. POST /research/kb/search runs hybrid pgvector + FTS search', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: { query: 'boiler', total: 0, items: [] },
    });

    const payload = { query: 'boiler', verified_only: true, limit: 10 };
    await researchApi.searchKnowledgeBase(payload);
    expect(postSpy).toHaveBeenCalledWith('/research/kb/search', payload);
  });

  it('10. POST /research/tutor/query uses 120s timeout', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: { query: 'Rankine', lang: 'uz', answer: 'Answer', citations: [] },
    });

    const payload = { query: 'Rankine', lang: 'uz' as const, top_k: 5 };
    await researchApi.tutorQuery(payload);
    expect(postSpy).toHaveBeenCalledWith('/research/tutor/query', payload, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
  });

  it('11. GET /research/monitor/activity passes filters', async () => {
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValueOnce({
      data: { items: [], total: 0, limit: 50, offset: 0, rate_limits: [], active_jobs: [], pending_approvals_count: 0 },
    });

    await researchApi.getMonitorActivity({ limit: 50, agent_name: 'ResearchAgent', status: 'completed' });
    expect(getSpy).toHaveBeenCalledWith('/research/monitor/activity', {
      params: { limit: 50, agent_name: 'ResearchAgent', status: 'completed' },
    });
  });

  it('12. GET /research/approvals passes status filter', async () => {
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValueOnce({
      data: { items: [], total: 0, limit: 20, offset: 0 },
    });

    await researchApi.listApprovals({ status: 'pending', limit: 20 });
    expect(getSpy).toHaveBeenCalledWith('/research/approvals', {
      params: { status: 'pending', limit: 20 },
    });
  });

  it('13. POST /research/approvals/{approval_id}/decision submits admin decision', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValueOnce({
      data: { id: 'app-1', status: 'approved', review_note: 'Verified source' },
    });

    const res = await researchApi.decideApproval('app-1', {
      decision: 'approved',
      notes: 'Verified source',
    });
    expect(postSpy).toHaveBeenCalledWith('/research/approvals/app-1/decision', {
      decision: 'approved',
      notes: 'Verified source',
    });
    expect(res.status).toBe('approved');
  });
});
