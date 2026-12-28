import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { AppProviders, AppRoutes } from '../App';
import { authApi, type User } from '../api/auth';
import {
  ACCESS_TOKEN_KEY,
  apiClient,
  extractApiError,
  REFRESH_TOKEN_KEY,
  setTokens,
} from '../api/client';
import { LANG_STORAGE_KEY } from '../i18n/I18nContext';

const mockUser: User = {
  id: '11111111-1111-1111-1111-111111111111',
  username: 'sardor_eng',
  email: null,
  full_name: 'Sardor Rahimov',
  role: 'engineer',
  preferred_lang: 'en',
  is_active: true,
  login_count: 3,
  created_at: '2026-01-15T10:00:00Z',
};

const mockFounder: User = {
  id: '99999999-9999-9999-9999-999999999999',
  username: 'founder',
  email: null,
  full_name: 'Energy Academy Founder',
  role: 'admin',
  preferred_lang: 'uz',
  is_active: true,
  login_count: 10,
  created_at: '2026-01-01T08:00:00Z',
};

function renderAppAt(initialEntries: string[]) {
  return render(
    <AppProviders>
      <MemoryRouter initialEntries={initialEntries}>
        <AppRoutes />
      </MemoryRouter>
    </AppProviders>
  );
}

describe('Authentication flows (username + password), RequireAuth, Founder RBAC, and ProfilePage', () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
    // Prevent real network calls on dashboard mount
    vi.spyOn(apiClient, 'get').mockRejectedValue(new Error('offline in unit test'));
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('redirects unauthenticated users from /dashboard to /login', async () => {
    renderAppAt(['/dashboard']);

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: 'Tizimga kirish' })).toBeInTheDocument();
    });
  });

  it('validates login form and logs in with username+password with token persistence and lang sync', async () => {
    const user = userEvent.setup();
    const loginSpy = vi.spyOn(authApi, 'login').mockResolvedValue({
      access_token: 'acc-token-123',
      refresh_token: 'ref-token-456',
      token_type: 'bearer',
      user: mockUser,
    });

    renderAppAt(['/login']);

    // Submit short username first
    await user.type(screen.getByLabelText('Login (foydalanuvchi nomi)'), 'ab');
    await user.type(screen.getByLabelText('Parol'), '12345');
    await user.click(screen.getByRole('button', { name: 'Kirish' }));

    expect(screen.getByRole('alert')).toHaveTextContent(
      'Login kamida 3 ta belgi (harf, raqam, nuqta, chiziqcha) bo‘lishi kerak.'
    );
    expect(loginSpy).not.toHaveBeenCalled();

    // Fix username, keep short password
    await user.clear(screen.getByLabelText('Login (foydalanuvchi nomi)'));
    await user.type(screen.getByLabelText('Login (foydalanuvchi nomi)'), 'sardor_eng');
    await user.click(screen.getByRole('button', { name: 'Kirish' }));
    expect(screen.getByRole('alert')).toHaveTextContent(
      'Parol kamida 8 ta belgidan iborat bo‘lishi kerak.'
    );

    // Enter valid password and submit
    await user.clear(screen.getByLabelText('Parol'));
    await user.type(screen.getByLabelText('Parol'), 'StrongPass123!');
    await user.click(screen.getByRole('button', { name: 'Kirish' }));

    await waitFor(() => {
      expect(loginSpy).toHaveBeenCalledWith({
        username: 'sardor_eng',
        password: 'StrongPass123!',
      });
    });

    expect(window.localStorage.getItem(ACCESS_TOKEN_KEY)).toBe('acc-token-123');
    expect(window.localStorage.getItem(REFRESH_TOKEN_KEY)).toBe('ref-token-456');
    // preferred_lang ('en') should sync automatically
    expect(window.localStorage.getItem(LANG_STORAGE_KEY)).toBe('en');

    await waitFor(() => {
      expect(screen.getByText(/Welcome back, Sardor Rahimov/i)).toBeInTheDocument();
    });
  });

  it('validates and submits registration form using username+password without email', async () => {
    const user = userEvent.setup();
    const registerSpy = vi.spyOn(authApi, 'register').mockResolvedValue({
      access_token: 'reg-acc-1',
      refresh_token: 'reg-ref-1',
      token_type: 'bearer',
      user: {
        ...mockUser,
        username: 'dilshod_uz',
        full_name: 'Dilshod Karimov',
        role: 'student',
        preferred_lang: 'ru',
      },
    });

    renderAppAt(['/register']);

    await user.type(screen.getByLabelText('To‘liq ism-sharif'), 'Dilshod Karimov');
    await user.type(screen.getByLabelText('Login (foydalanuvchi nomi)'), 'dilshod_uz');
    await user.type(screen.getByLabelText('Parol'), 'SecurePass123!');
    await user.selectOptions(screen.getByLabelText('Mutaxassislik roli'), 'student');
    await user.selectOptions(screen.getByLabelText('Asosiy til'), 'ru');
    await user.click(screen.getByRole('button', { name: 'Ro‘yxatdan o‘tish' }));

    await waitFor(() => {
      expect(registerSpy).toHaveBeenCalledWith({
        full_name: 'Dilshod Karimov',
        username: 'dilshod_uz',
        password: 'SecurePass123!',
        role: 'student',
        preferred_lang: 'ru',
      });
    });

    expect(window.localStorage.getItem(ACCESS_TOKEN_KEY)).toBe('reg-acc-1');
    expect(window.localStorage.getItem(LANG_STORAGE_KEY)).toBe('ru');
  });

  it('shows Founder Panel navigation link only for admin role', async () => {
    setTokens('founder-access', 'founder-refresh');
    vi.spyOn(authApi, 'getMe').mockResolvedValue(mockFounder);

    renderAppAt(['/profile']);

    await waitFor(() => {
      expect(screen.getByText('Founder Paneli')).toBeInTheDocument();
    });
  });

  it('allows updating profile and logging out with token cleanup', async () => {
    const user = userEvent.setup();
    setTokens('existing-access', 'existing-refresh');

    vi.spyOn(authApi, 'getMe').mockResolvedValue(mockUser);
    const updateSpy = vi.spyOn(authApi, 'updateMe').mockResolvedValue({
      ...mockUser,
      full_name: 'Sardor R. Updated',
      preferred_lang: 'uz',
    });
    const logoutSpy = vi.spyOn(authApi, 'logout').mockResolvedValue({ status: 'logged_out' });

    renderAppAt(['/profile']);

    await waitFor(() => {
      expect(screen.getByDisplayValue('Sardor Rahimov')).toBeInTheDocument();
    });

    const nameInput = screen.getByLabelText('Full Name');
    await user.clear(nameInput);
    await user.type(nameInput, 'Sardor R. Updated');
    await user.selectOptions(screen.getByLabelText('Interface Language'), 'uz');
    await user.click(screen.getByRole('button', { name: 'Save Changes' }));

    await waitFor(() => {
      expect(updateSpy).toHaveBeenCalledWith({
        full_name: 'Sardor R. Updated',
        preferred_lang: 'uz',
      });
    });

    // Now log out (language switched to uz)
    await user.click(screen.getByRole('button', { name: 'Tizimdan chiqish' }));

    await waitFor(() => {
      expect(logoutSpy).toHaveBeenCalledWith('existing-refresh');
    });
    expect(window.localStorage.getItem(ACCESS_TOKEN_KEY)).toBeNull();
    expect(window.localStorage.getItem(REFRESH_TOKEN_KEY)).toBeNull();
  });

  it('extracts error messages cleanly via extractApiError', () => {
    expect(extractApiError(new Error('Boom'), 'Fallback')).toBe('Boom');
    expect(extractApiError('unknown', 'Fallback')).toBe('Fallback');
  });

  it('invokes all authApi endpoints with expected REST paths and username payloads', async () => {
    const postSpy = vi.spyOn(apiClient, 'post').mockResolvedValue({
      data: {
        access_token: 'a1',
        refresh_token: 'r1',
        token_type: 'bearer',
        user: mockUser,
        status: 'logged_out',
      },
    });
    const getSpy = vi.spyOn(apiClient, 'get').mockResolvedValue({ data: mockUser });
    const patchSpy = vi.spyOn(apiClient, 'patch').mockResolvedValue({ data: mockUser });

    await authApi.register({
      username: 'test_user',
      full_name: 'Test User',
      password: 'Password123!',
      role: 'student',
      preferred_lang: 'uz',
    });
    expect(postSpy).toHaveBeenCalledWith(
      '/auth/register',
      expect.objectContaining({ username: 'test_user' })
    );

    await authApi.login({ username: 'test_user', password: 'Password123!' });
    expect(postSpy).toHaveBeenCalledWith('/auth/login', {
      username: 'test_user',
      password: 'Password123!',
    });

    await authApi.refresh('ref-tok');
    expect(postSpy).toHaveBeenCalledWith('/auth/refresh', { refresh_token: 'ref-tok' });

    await authApi.logout('ref-tok');
    expect(postSpy).toHaveBeenCalledWith('/auth/logout', { refresh_token: 'ref-tok' });

    const me = await authApi.getMe();
    expect(getSpy).toHaveBeenCalledWith('/auth/me');
    expect(me.username).toBe(mockUser.username);

    await authApi.updateMe({ full_name: 'Updated Name', preferred_lang: 'ru' });
    expect(patchSpy).toHaveBeenCalledWith('/auth/me', {
      full_name: 'Updated Name',
      preferred_lang: 'ru',
    });
  });
});
