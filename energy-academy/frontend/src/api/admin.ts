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
};
