import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import { en } from './en';
import { ru } from './ru';
import type { I18nRecord, Language, TranslationDictionary } from './types';
import { uz } from './uz';

export const LANG_STORAGE_KEY = 'eea_lang';

export const SUPPORTED_LANGUAGES: readonly Language[] = ['uz', 'ru', 'en'] as const;

export const dictionaries: Record<Language, TranslationDictionary> = {
  uz,
  ru,
  en,
};

export function isSupportedLanguage(value: unknown): value is Language {
  return value === 'uz' || value === 'ru' || value === 'en';
}

/**
 * Resolves a backend JSONB i18n object (e.g. `{ uz, ru, en }`) using fallback order:
 * requested `lang` -> `'en'` -> `'uz'` -> first non-empty string -> `''`.
 */
export function pickI18n(record: I18nRecord | null | undefined, lang: Language): string {
  if (!record || typeof record !== 'object') {
    return '';
  }
  const preferred = record[lang];
  if (typeof preferred === 'string' && preferred.trim().length > 0) {
    return preferred;
  }
  const enFallback = record.en;
  if (typeof enFallback === 'string' && enFallback.trim().length > 0) {
    return enFallback;
  }
  const uzFallback = record.uz;
  if (typeof uzFallback === 'string' && uzFallback.trim().length > 0) {
    return uzFallback;
  }
  for (const val of Object.values(record)) {
    if (typeof val === 'string' && val.trim().length > 0) {
      return val;
    }
  }
  return '';
}

interface I18nContextValue {
  lang: Language;
  setLang: (nextLang: Language) => void;
  t: TranslationDictionary;
  pickI18n: (record: I18nRecord | null | undefined) => string;
}

const I18nContext = createContext<I18nContextValue | undefined>(undefined);

function getInitialLanguage(): Language {
  if (typeof window === 'undefined') {
    return 'uz';
  }
  try {
    const stored = window.localStorage.getItem(LANG_STORAGE_KEY);
    if (isSupportedLanguage(stored)) {
      return stored;
    }
  } catch {
    // Ignore storage access errors
  }
  return 'uz';
}

export const I18nProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [lang, setLangState] = useState<Language>(getInitialLanguage);

  const setLang = useCallback((nextLang: Language) => {
    if (!isSupportedLanguage(nextLang)) return;
    setLangState(nextLang);
    try {
      window.localStorage.setItem(LANG_STORAGE_KEY, nextLang);
    } catch {
      // Ignore storage access errors
    }
  }, []);

  useEffect(() => {
    if (typeof document !== 'undefined') {
      document.documentElement.lang = lang;
    }
  }, [lang]);

  const pick = useCallback(
    (record: I18nRecord | null | undefined) => pickI18n(record, lang),
    [lang]
  );

  const value = useMemo<I18nContextValue>(
    () => ({
      lang,
      setLang,
      t: dictionaries[lang],
      pickI18n: pick,
    }),
    [lang, setLang, pick]
  );

  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>;
};

export function useI18n(): I18nContextValue {
  const ctx = useContext(I18nContext);
  if (!ctx) {
    throw new Error('useI18n must be used within an I18nProvider');
  }
  return ctx;
}
