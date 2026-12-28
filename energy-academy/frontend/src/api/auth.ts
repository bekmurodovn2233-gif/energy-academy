import type { Language } from '../i18n/types';
import { apiClient } from './client';

export type UserRole = 'student' | 'engineer' | 'admin';

export interface User {
  id: string;
  username: string;
  email?: string | null;
  full_name: string;
  role: UserRole;
  preferred_lang: Language;
  is_active?: boolean;
  last_login_at?: string | null;
  last_seen_at?: string | null;
  login_count?: number;
  created_at: string;
}

export interface AuthResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user: User;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface RegisterPayload {
  username: string;
  email?: string;
  full_name: string;
  password: string;
  preferred_lang?: Language;
  role?: 'student' | 'engineer';
}

export interface LoginPayload {
  username: string;
  email?: string;
  password: string;
}

export interface UpdateProfilePayload {
  full_name?: string;
  preferred_lang?: Language;
  current_password?: string;
  new_password?: string;
}

export const authApi = {
  async register(payload: RegisterPayload): Promise<AuthResponse> {
    const { data } = await apiClient.post<AuthResponse>('/auth/register', payload);
    return data;
  },

  async login(payload: LoginPayload): Promise<AuthResponse> {
    const { data } = await apiClient.post<AuthResponse>('/auth/login', payload);
    return data;
  },

  async refresh(refreshToken: string): Promise<TokenResponse> {
    const { data } = await apiClient.post<TokenResponse>('/auth/refresh', {
      refresh_token: refreshToken,
    });
    return data;
  },

  async logout(refreshToken: string): Promise<{ status: string }> {
    const { data } = await apiClient.post<{ status: string }>('/auth/logout', {
      refresh_token: refreshToken,
    });
    return data;
  },

  async getMe(): Promise<User> {
    const { data } = await apiClient.get<User>('/auth/me');
    return data;
  },

  async updateMe(payload: UpdateProfilePayload): Promise<User> {
    const { data } = await apiClient.patch<User>('/auth/me', payload);
    return data;
  },
};
