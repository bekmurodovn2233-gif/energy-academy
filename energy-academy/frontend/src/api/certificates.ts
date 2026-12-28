import { API_BASE_URL, apiClient } from './client';

export interface ExamQuestionOptionPublic {
  option_key: number;
  text_i18n: Record<string, string>;
}

export interface ExamQuestionPublic {
  id: string;
  lesson_order: number;
  question_i18n: Record<string, string>;
  options: ExamQuestionOptionPublic[];
}

export interface WeakTopicAdvice {
  lesson_order: number;
  lesson_title: string;
  wrong_count: number;
  advice_uz: string;
}

export interface CertificateResponse {
  id: string;
  serial_number: string;
  module_type: string;
  recipient_name: string;
  course_title_uz: string;
  score_pct: number;
  is_distinction: boolean;
  is_master: boolean;
  status: string;
  revoked_reason?: string | null;
  issued_at: string;
  pdf_url: string;
  verify_url: string;
}

export interface ExamAttemptSummary {
  id: string;
  score_pct: number;
  correct_count: number;
  total_questions: number;
  passed: boolean;
  is_distinction: boolean;
  weak_topics: WeakTopicAdvice[];
  attempted_at: string;
  next_retake_at?: string | null;
}

export interface FinalExamStatusResponse {
  course_slug: string;
  course_title_uz: string;
  module_type: string;
  total_lessons: number;
  completed_lessons: number;
  unlocked: boolean;
  has_exam: boolean;
  time_limit_minutes: number;
  passing_score_pct: number;
  distinction_score_pct: number;
  cooldown_active: boolean;
  next_retake_at?: string | null;
  remaining_seconds: number;
  existing_certificate?: CertificateResponse | null;
  last_attempt?: ExamAttemptSummary | null;
  questions: ExamQuestionPublic[];
}

export interface FinalExamSubmitResponse {
  score_pct: number;
  correct_count: number;
  total_questions: number;
  passed: boolean;
  is_distinction: boolean;
  weak_topics: WeakTopicAdvice[];
  ai_summary_uz: string;
  next_retake_at?: string | null;
  certificate?: CertificateResponse | null;
  master_certificate?: CertificateResponse | null;
}

export interface MyCertificatesResponse {
  certificates: CertificateResponse[];
  completed_modules: string[];
  total_modules: number;
  has_master: boolean;
}

export interface PublicVerifyResponse {
  found: boolean;
  serial_number: string;
  status: 'valid' | 'revoked' | 'not_found';
  recipient_name?: string | null;
  course_title_uz?: string | null;
  module_type?: string | null;
  score_pct?: number | null;
  is_distinction: boolean;
  is_master: boolean;
  issued_at?: string | null;
  revoked_reason?: string | null;
  pdf_url?: string | null;
}

export interface LeaderboardEntry {
  rank: number;
  full_name: string;
  username: string;
  score_pct: number;
  certificates_count: number;
  is_distinction: boolean;
  has_master: boolean;
}

export interface LeaderboardResponse {
  overall: LeaderboardEntry[];
  thermal: LeaderboardEntry[];
  solar: LeaderboardEntry[];
  electrical: LeaderboardEntry[];
  audit: LeaderboardEntry[];
}

export interface SupportTicketPayload {
  username?: string;
  contact_info?: string;
  category: 'password_reset' | 'name_fix' | 'bug' | 'other';
  message: string;
}

export interface SupportTicketResponse {
  id: string;
  user_id?: string | null;
  username?: string | null;
  contact_info?: string | null;
  category: string;
  message: string;
  status: string;
  admin_note?: string | null;
  created_at: string;
  resolved_at?: string | null;
}

export function resolveCertificatePdfUrl(serialNumber: string, fallbackUrl?: string | null): string {
  if (fallbackUrl && /^https?:\/\//i.test(fallbackUrl)) {
    return fallbackUrl;
  }
  const base = API_BASE_URL.replace(/\/$/, '');
  return `${base}/certificates/${encodeURIComponent(serialNumber)}/pdf`;
}

export function resolveCertificateImageUrl(serialNumber: string): string {
  const base = API_BASE_URL.replace(/\/$/, '');
  return `${base}/certificates/${encodeURIComponent(serialNumber)}/image`;
}

export function buildLinkedInAddCertUrl(cert: {
  course_title_uz: string;
  serial_number: string;
  issued_at: string;
  verify_url?: string;
  is_distinction?: boolean;
  is_master?: boolean;
}): string {
  const issued = new Date(cert.issued_at);
  const year = Number.isNaN(issued.getTime()) ? new Date().getFullYear() : issued.getFullYear();
  const month = Number.isNaN(issued.getTime()) ? new Date().getMonth() + 1 : issued.getMonth() + 1;
  const certTitle = cert.is_master
    ? 'Energy Academy UZ — Master Muhandis (4 ta yo‘nalish)'
    : `${cert.course_title_uz}${cert.is_distinction ? ' (Imtiyozli)' : ''}`;
  const verifyLink =
    cert.verify_url || `${window.location.origin}/verify/${encodeURIComponent(cert.serial_number)}`;

  const params = new URLSearchParams({
    startTask: 'CERTIFICATION_NAME',
    name: certTitle,
    organizationName: 'Energy Academy UZ',
    issueYear: String(year),
    issueMonth: String(month),
    certId: cert.serial_number,
    certUrl: verifyLink,
  });
  return `https://www.linkedin.com/profile/add?${params.toString()}`;
}

export function buildTelegramShareUrl(cert: {
  course_title_uz: string;
  serial_number: string;
  score_pct: number;
  verify_url?: string;
  is_distinction?: boolean;
  is_master?: boolean;
}): string {
  const verifyLink =
    cert.verify_url || `${window.location.origin}/verify/${encodeURIComponent(cert.serial_number)}`;
  const badge = cert.is_master
    ? 'Master Akademik Sertifikat'
    : cert.is_distinction
      ? `${cert.course_title_uz} (Imtiyozli sertifikat)`
      : `${cert.course_title_uz} sertifikati`;
  const text = `Energy Academy UZ platformasida "${badge}" ni ${Math.round(cert.score_pct)}% natija bilan qo‘lga kiritdim! Seriya: ${cert.serial_number}`;
  const params = new URLSearchParams({
    url: verifyLink,
    text,
  });
  return `https://t.me/share/url?${params.toString()}`;
}

export const certificatesApi = {
  async getFinalExam(courseSlug: string): Promise<FinalExamStatusResponse> {
    const { data } = await apiClient.get<FinalExamStatusResponse>(
      `/courses/${encodeURIComponent(courseSlug)}/final-exam`
    );
    return data;
  },

  async submitFinalExam(
    courseSlug: string,
    answers: Record<string, number>
  ): Promise<FinalExamSubmitResponse> {
    const { data } = await apiClient.post<FinalExamSubmitResponse>(
      `/courses/${encodeURIComponent(courseSlug)}/final-exam/submit`,
      { answers }
    );
    return data;
  },

  async getMyCertificates(): Promise<MyCertificatesResponse> {
    const { data } = await apiClient.get<MyCertificatesResponse>('/certificates/my');
    return data;
  },

  async verifyCertificate(serialNumber: string): Promise<PublicVerifyResponse> {
    const { data } = await apiClient.get<PublicVerifyResponse>(
      `/certificates/${encodeURIComponent(serialNumber.trim())}/verify`
    );
    return data;
  },

  async getLeaderboard(): Promise<LeaderboardResponse> {
    const { data } = await apiClient.get<LeaderboardResponse>('/leaderboard');
    return data;
  },

  async createSupportTicket(payload: SupportTicketPayload): Promise<SupportTicketResponse> {
    const { data } = await apiClient.post<SupportTicketResponse>('/support/tickets', payload);
    return data;
  },
};
