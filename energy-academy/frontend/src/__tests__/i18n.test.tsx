import React from 'react';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it } from 'vitest';
import {
  dictionaries,
  I18nProvider,
  LANG_STORAGE_KEY,
  pickI18n,
  useI18n,
} from '../i18n/I18nContext';

function collectLeafPaths(obj: Record<string, unknown>, prefix = ''): string[] {
  const paths: string[] = [];
  for (const key of Object.keys(obj).sort()) {
    const fullKey = prefix ? `${prefix}.${key}` : key;
    const value = obj[key];
    if (value && typeof value === 'object' && !Array.isArray(value)) {
      paths.push(...collectLeafPaths(value as Record<string, unknown>, fullKey));
    } else {
      paths.push(fullKey);
    }
  }
  return paths;
}

function collectLeafValues(obj: Record<string, unknown>, prefix = ''): Array<[string, unknown]> {
  const entries: Array<[string, unknown]> = [];
  for (const key of Object.keys(obj)) {
    const fullKey = prefix ? `${prefix}.${key}` : key;
    const value = obj[key];
    if (value && typeof value === 'object' && !Array.isArray(value)) {
      entries.push(...collectLeafValues(value as Record<string, unknown>, fullKey));
    } else {
      entries.push([fullKey, value]);
    }
  }
  return entries;
}

const I18nProbe: React.FC = () => {
  const { lang, setLang, t, pickI18n: pick } = useI18n();
  return (
    <div>
      <span data-testid="current-lang">{lang}</span>
      <span data-testid="nav-research">{t.nav.researchCenter}</span>
      <span data-testid="picked-value">
        {pick({ uz: 'Issiqlik kursi', ru: 'Курс ТЭС', en: 'Thermal Course' })}
      </span>
      <button type="button" onClick={() => setLang('uz')}>
        Switch UZ
      </button>
      <button type="button" onClick={() => setLang('ru')}>
        Switch RU
      </button>
      <button type="button" onClick={() => setLang('en')}>
        Switch EN
      </button>
    </div>
  );
};

describe('i18n trilingual dictionary and context', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  it('maintains 100% deep key parity across uz, ru, and en dictionaries', () => {
    const uzKeys = collectLeafPaths(dictionaries.uz as unknown as Record<string, unknown>);
    const ruKeys = collectLeafPaths(dictionaries.ru as unknown as Record<string, unknown>);
    const enKeys = collectLeafPaths(dictionaries.en as unknown as Record<string, unknown>);

    expect(uzKeys.length).toBeGreaterThan(80);
    expect(ruKeys).toEqual(uzKeys);
    expect(enKeys).toEqual(uzKeys);
  });

  it('contains zero empty or whitespace-only translation strings in uz, ru, and en', () => {
    for (const [locale, dict] of Object.entries(dictionaries)) {
      const leaves = collectLeafValues(dict as unknown as Record<string, unknown>);
      for (const [keyPath, value] of leaves) {
        expect(typeof value, `${locale}.${keyPath} must be a string`).toBe('string');
        expect((value as string).trim().length, `${locale}.${keyPath} must not be empty`).toBeGreaterThan(0);
      }
    }
  });

  it('defaults to uz and switches dynamically across uz, ru, and en with persistence', async () => {
    const user = userEvent.setup();
    render(
      <I18nProvider>
        <I18nProbe />
      </I18nProvider>
    );

    expect(screen.getByTestId('current-lang')).toHaveTextContent('uz');
    expect(screen.getByTestId('nav-research')).toHaveTextContent('AI Tadqiqot Markazi');
    expect(screen.getByTestId('picked-value')).toHaveTextContent('Issiqlik kursi');

    await user.click(screen.getByRole('button', { name: 'Switch RU' }));
    expect(screen.getByTestId('current-lang')).toHaveTextContent('ru');
    expect(screen.getByTestId('nav-research')).toHaveTextContent('AI Исследовательский центр');
    expect(screen.getByTestId('picked-value')).toHaveTextContent('Курс ТЭС');
    expect(window.localStorage.getItem(LANG_STORAGE_KEY)).toBe('ru');

    await user.click(screen.getByRole('button', { name: 'Switch EN' }));
    expect(screen.getByTestId('current-lang')).toHaveTextContent('en');
    expect(screen.getByTestId('nav-research')).toHaveTextContent('AI Research Center');
    expect(screen.getByTestId('picked-value')).toHaveTextContent('Thermal Course');
    expect(window.localStorage.getItem(LANG_STORAGE_KEY)).toBe('en');
  });

  it('resolves pickI18n using fallback chain lang -> en -> uz -> any -> empty', () => {
    expect(pickI18n({ uz: 'UZ', ru: 'RU', en: 'EN' }, 'ru')).toBe('RU');
    expect(pickI18n({ uz: 'UZ', en: 'EN' }, 'ru')).toBe('EN');
    expect(pickI18n({ uz: 'UZ' }, 'ru')).toBe('UZ');
    expect(pickI18n({ de: 'DE' }, 'en')).toBe('DE');
    expect(pickI18n(null, 'uz')).toBe('');
    expect(pickI18n(undefined, 'uz')).toBe('');
    expect(pickI18n({}, 'uz')).toBe('');
  });
});
