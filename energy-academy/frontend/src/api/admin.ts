import { apiClient } from './client';

export interface CourseCompletionStat {
  course_slug: string;
  module_type: string;
  title_uz: string;
  total_lessons: number;
  users_started: number;
  users_passed: number;
}

export interface AdminOverviewResponse {
  total_users: number;
  students_count: number;
  engineers_count: number;
  admins_count: number;
  online_now_count: number;
  active_24h_count: number;
  active_7d_count: number;
  inactive_users_count: number;
  disabled_users_count: number;
  total_lessons_completed: number;
  total_calculations: number;
  total_lab_sessions: number;
  total_ai_conversations: number;
  open_books_total: number;
  open_books_downloaded: number;
  course_stats: CourseCompletionStat[];
  generated_at: string;
}

export interface AdminUserRow {
  id: string;
  username: string;
  email?: string | null;
  full_name: string;
  role: 'student' | 'engineer' | 'admin';
  preferred_lang: string;
  is_active: boolean;
  activity_status: 'online' | 'active' | 'inactive';
  login_count: number;
  last_login_at?: string | null;
  last_seen_at?: string | null;
  created_at: string;
  lessons_completed: number;
  courses_passed: number;
  calculations_count: number;
  lab_sessions_count: number;
}

export interface AdminUserListResponse {
  total: number;
  items: AdminUserRow[];
}

export interface OpenBookEntry {
  id: string;
  domain: string;
  filename: string;
  title: string;
  author: string;
  license: string;
  url: string;
  summary_uz: string;
  downloaded: boolean;
  size_bytes: number;
}

export type AdminCertificateModule = 'thermal' | 'solar' | 'electrical' | 'audit' | 'master';
export type AdminCertificateTier = 'standard' | 'distinction' | 'master';

export interface AdminCertificateKpi {
  total_issued: number;
  distinction_count: number;
  master_count: number;
  revoked_count: number;
  top_module?: string | null;
}

export interface AdminCertificateRow {
  id: string;
  serial_number: string;
  user_id: string;
  username: string;
  recipient_name: string;
  module_type: string;
  course_title_uz: string;
  score_pct: number;
  is_distinction: boolean;
  is_master: boolean;
  status: 'valid' | 'revoked';
  revoked_reason?: string | null;
  issued_at: string;
}

export interface AdminCertificateListResponse {
  kpi: AdminCertificateKpi;
  total: number;
  items: AdminCertificateRow[];
}

export interface AdminSupportTicketRow {
  id: string;
  username?: string | null;
  contact_info?: string | null;
  category: string;
  message: string;
  status: 'open' | 'resolved';
  admin_note?: string | null;
  created_at: string;
  resolved_at?: string | null;
}

export const adminApi = {
  async getOverview(): Promise<AdminOverviewResponse> {
    const { data } = await apiClient.get<AdminOverviewResponse>('/admin/overview');
    return data;
  },

  async listUsers(params: {
    q?: string;
    status_filter?: 'all' | 'online' | 'active' | 'inactive';
    role_filter?: 'all' | 'student' | 'engineer' | 'admin';
  }): Promise<AdminUserListResponse> {
    const { data } = await apiClient.get<AdminUserListResponse>('/admin/users', { params });
    return data;
  },

  async updateUserStatus(userId: string, is_active: boolean): Promise<{ status: string; detail: string }> {
    const { data } = await apiClient.patch<{ status: string; detail: string }>(
      `/admin/users/${userId}/status`,
      { is_active }
    );
    return data;
  },

  async updateUserFullName(userId: string, full_name: string): Promise<{ status: string; detail: string }> {
    const { data } = await apiClient.patch<{ status: string; detail: string }>(
      `/admin/users/${userId}/full-name`,
      { full_name }
    );
    return data;
  },

  async resetUserPassword(userId: string, new_password: string): Promise<{ status: string; detail: string }> {
    const { data } = await apiClient.post<{ status: string; detail: string }>(
      `/admin/users/${userId}/reset-password`,
      { new_password }
    );
    return data;
  },

  async getOpenBooks(): Promise<{ total: number; items: OpenBookEntry[] }> {
    const { data } = await apiClient.get<{ total: number; items: OpenBookEntry[] }>('/admin/open-books');
    return data;
  },

  async downloadUsersCsv(): Promise<Blob> {
    const { data } = await apiClient.get<Blob>('/admin/users/export.csv', {
      responseType: 'blob',
    });
    return data;
  },

  async listCertificates(params?: {
    q?: string;
    module_type?: string;
    tier?: 'all' | 'standard' | 'distinction' | 'master';
    status_filter?: 'all' | 'valid' | 'revoked';
  }): Promise<AdminCertificateListResponse> {
    const { data } = await apiClient.get<AdminCertificateListResponse>('/admin/certificates', {
      params,
    });
    return data;
  },

  async fetchCertificatePreviewBlob(params: {
    module_type: AdminCertificateModule;
    tier: AdminCertificateTier;
    format: 'png' | 'pdf';
  }): Promise<Blob> {
    const { data } = await apiClient.get<Blob>('/admin/certificates/preview', {
      params,
      responseType: 'blob',
    });
    return data;
  },

  async issueCertificate(payload: {
    user_id: string;
    module_type: AdminCertificateModule;
    score_pct: number;
  }): Promise<{ status: string; certificate: AdminCertificateRow }> {
    const { data } = await apiClient.post<{ status: string; certificate: AdminCertificateRow }>(
      '/admin/certificates/issue',
      payload
    );
    return data;
  },

  async downloadCertificatesCsv(): Promise<Blob> {
    const { data } = await apiClient.get<Blob>('/admin/certificates/export.csv', {
      responseType: 'blob',
    });
    return data;
  },

  async updateCertificateStatus(
    certId: string,
    status: 'valid' | 'revoked',
    reason?: string
  ): Promise<{ status: string; serial_number: string }> {
    const { data } = await apiClient.patch<{ status: string; serial_number: string }>(
      `/admin/certificates/${certId}/status`,
      { status, reason }
    );
    return data;
  },

  async listSupportTickets(): Promise<{ total: number; items: AdminSupportTicketRow[] }> {
    const { data } = await apiClient.get<{ total: number; items: AdminSupportTicketRow[] }>(
      '/admin/support-tickets'
    );
    return data;
  },

  async updateSupportTicket(
    ticketId: string,
    status: 'open' | 'resolved',
    admin_note?: string
  ): Promise<{ id: string; status: string }> {
    const { data } = await apiClient.patch<{ id: string; status: string }>(
      `/admin/support-tickets/${ticketId}`,
      { status, admin_note }
    );
    return data;
  },
};
