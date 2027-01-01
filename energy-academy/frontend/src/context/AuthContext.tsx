import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import axios from 'axios';
import { Navigate, useLocation } from 'react-router-dom';
import {
  authApi,
  type LoginPayload,
  type RegisterPayload,
  type UpdateProfilePayload,
  type User,
} from '../api/auth';
import {
  AUTH_EXPIRED_EVENT,
  clearTokens,
  getAccessToken,
  getRefreshToken,
  setTokens,
} from '../api/client';
import { isSupportedLanguage, useI18n } from '../i18n/I18nContext';

interface AuthContextValue {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (payload: LoginPayload) => Promise<User>;
  register: (payload: RegisterPayload) => Promise<User>;
  logout: () => Promise<void>;
  updateProfile: (payload: UpdateProfilePayload) => Promise<User>;
  refreshUser: () => Promise<User | null>;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

function isAuthRejection(err: unknown): boolean {
  const status = axios.isAxiosError(err) ? err.response?.status : undefined;
  return status === 401 || status === 403;
}

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const { setLang } = useI18n();

  const syncUserLanguage = useCallback(
    (u: User | null) => {
      if (u && isSupportedLanguage(u.preferred_lang)) {
        setLang(u.preferred_lang);
      }
    },
    [setLang]
  );

  useEffect(() => {
    const handleAuthExpired = () => {
      setUser(null);
    };
    window.addEventListener(AUTH_EXPIRED_EVENT, handleAuthExpired);
    return () => {
      window.removeEventListener(AUTH_EXPIRED_EVENT, handleAuthExpired);
    };
  }, []);

  const refreshUser = useCallback(async (): Promise<User | null> => {
    const token = getAccessToken();
    if (!token) {
      setUser(null);
      return null;
    }
    try {
      const me = await authApi.getMe();
      setUser(me);
      syncUserLanguage(me);
      return me;
    } catch (err) {
      if (isAuthRejection(err)) {
        clearTokens();
        setUser(null);
      }
      return null;
    }
  }, [syncUserLanguage]);

  useEffect(() => {
    let active = true;
    const init = async () => {
      if (!getAccessToken()) {
        if (active) setIsLoading(false);
        return;
      }
      try {
        const me = await authApi.getMe();
        if (active) {
          setUser(me);
          syncUserLanguage(me);
        }
      } catch (err) {
        if (isAuthRejection(err)) {
          clearTokens();
          if (active) setUser(null);
        }
      } finally {
        if (active) setIsLoading(false);
      }
    };
    void init();
    return () => {
      active = false;
    };
  }, [syncUserLanguage]);

  const login = useCallback(
    async (payload: LoginPayload): Promise<User> => {
      const res = await authApi.login(payload);
      setTokens(res.access_token, res.refresh_token);
      setUser(res.user);
      syncUserLanguage(res.user);
      return res.user;
    },
    [syncUserLanguage]
  );

  const register = useCallback(
    async (payload: RegisterPayload): Promise<User> => {
      const res = await authApi.register(payload);
      setTokens(res.access_token, res.refresh_token);
      setUser(res.user);
      syncUserLanguage(res.user);
      return res.user;
    },
    [syncUserLanguage]
  );

  const logout = useCallback(async (): Promise<void> => {
    const refreshToken = getRefreshToken();
    try {
      if (refreshToken) {
        await authApi.logout(refreshToken);
      }
    } catch {
      // Clear local session even if server revoke call fails
    } finally {
      clearTokens();
      setUser(null);
    }
  }, []);

  const updateProfile = useCallback(
    async (payload: UpdateProfilePayload): Promise<User> => {
      const updated = await authApi.updateMe(payload);
      setUser(updated);
      syncUserLanguage(updated);
      return updated;
    },
    [syncUserLanguage]
  );

  const value = useMemo<AuthContextValue>(
    () => ({
      user,
      isAuthenticated: Boolean(user),
      isLoading,
      login,
      register,
      logout,
      updateProfile,
      refreshUser,
    }),
    [user, isLoading, login, register, logout, updateProfile, refreshUser]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return ctx;
}

export const RequireAuth: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, isLoading } = useAuth();
  const { t } = useI18n();
  const location = useLocation();

  if (isLoading) {
    return (
      <div className="flex min-h-[40vh] items-center justify-center">
        <div className="flex items-center gap-3 rounded-xl border border-slate-200 bg-white px-5 py-3 text-sm text-slate-600 shadow-sm dark:border-slate-800 dark:bg-slate-900 dark:text-slate-300">
          <span className="h-4 w-4 animate-spin rounded-full border-2 border-amber-500 border-t-transparent" />
          <span>{t.common.loading}</span>
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  return <>{children}</>;
};
