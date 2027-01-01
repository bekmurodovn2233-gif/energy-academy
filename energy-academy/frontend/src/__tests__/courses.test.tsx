import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import * as authApiModule from '../api/auth';
import { clearTokens, setTokens } from '../api/client';
import * as coursesApiModule from '../api/courses';
import { ToastProvider } from '../components/ui/ToastProvider';
import { AuthProvider } from '../context/AuthContext';
import { I18nProvider, LANG_STORAGE_KEY, useI18n } from '../i18n/I18nContext';
import { ModuleCourseTab } from '../modules/thermal/shared/ModuleCourseTab';

const MOCK_USER: authApiModule.User = {
  id: 'u-2',
  username: 'dilshod_student',
  email: 'student@eea.uz',
  full_name: 'Dilshod Student',
  role: 'student',
  preferred_lang: 'uz',
  created_at: '2026-01-01T00:00:00Z',
};

const MOCK_COURSE_DETAIL: coursesApiModule.CourseDetail = {
  id: 'course-1',
  slug: 'thermal-power-engineering',
  module_type: 'thermal',
  title_i18n: {
    uz: 'Issiqlik elektr stansiyalari asoslari',
    ru: 'Основы тепловых электростанций',
    en: 'Fundamentals of Thermal Power Plants',
  },
  description_i18n: {
    uz: 'Rankin sikli va bug‘ turbinalari kursi',
    ru: 'Курс по циклу Ренкина и паровым турбинам',
    en: 'Course on Rankine cycle and steam turbines',
  },
  difficulty: 'intermediate',
  duration_hours: 12,
  linked_lab: 'thermal_turbine',
  order_index: 1,
  lesson_count: 2,
  completed_count: 0,
  progress_pct: 0,
  lessons: [
    {
      id: 'lesson-1',
      course_id: 'course-1',
      course_slug: 'thermal-power-engineering',
      module_type: 'thermal',
      order_index: 1,
      title_i18n: {
        uz: 'Rankin sikli termodinamikasi',
        ru: 'Термодинамика цикла Ренкина',
        en: 'Rankine Cycle Thermodynamics',
      },
      content_i18n: {
        uz: 'Rankin sikli issiqlik elektr stansiyalarining asosiy siklidir.',
        ru: 'Цикл Ренкина является основным циклом ТЭС.',
        en: 'The Rankine cycle is the fundamental thermodynamic cycle of steam power plants.',
      },
      formulas: [
        {
          symbol: 'η_th',
          expression: 'η_th = ((h₁ - h₂) - (h₄ - h₃)) / (h₁ - h₄)',
          unit: '%',
          description_i18n: {
            uz: 'Rankin sikli termik FIK',
            ru: 'Термический КПД цикла Ренкина',
            en: 'Rankine cycle thermal efficiency',
          },
        },
        {
          expression: 'b_e = 122.83 / η_net',
          unit: 'g/kWh',
        },
      ],
      quiz_questions: [
        {
          id: 'q1',
          question_i18n: {
            uz: 'Rankin siklida bug‘ qayerda kengayadi?',
            ru: 'Где расширяется пар в цикле Ренкина?',
            en: 'Where does steam expand in a Rankine cycle?',
          },
          options_i18n: {
            uz: ['Bug‘ turbinasida', 'Nasosda', 'Kondensatorda'],
            ru: ['В паровой турбине', 'В насосе', 'В конденсаторе'],
            en: ['Steam turbine', 'Feedwater pump', 'Condenser'],
          },
        },
        {
          id: 'q2',
          question_i18n: {
            uz: 'Kondensator bosimi pasaysa FIK qanday o‘zgaradi?',
            ru: 'Как меняется КПД при снижении давления в конденсаторе?',
            en: 'How does efficiency change when condenser pressure decreases?',
          },
          options_i18n: {
            uz: ['Oshadi', 'Kamayadi', 'O‘zgarmaydi'],
            ru: ['Увеличивается', 'Уменьшается', 'Не меняется'],
            en: ['Increases', 'Decreases', 'Remains constant'],
          },
        },
      ],
      completed: false,
      quiz_score: null,
    },
    {
      id: 'lesson-2',
      course_id: 'course-1',
      order_index: 2,
      title_i18n: {
        uz: 'Bug‘ qozonlari va FIK',
        ru: 'Паровые котлы и КПД',
        en: 'Steam Boilers and Efficiency',
      },
      content_i18n: {
        uz: 'Bug‘ qozoni yoqilg‘i kimyoviy energiyasini bug‘ energiyasiga aylantiradi.',
        ru: 'Паровой котёл преобразует энергию топлива в энергию пара.',
        en: 'A steam boiler converts fuel chemical energy into high-enthalpy steam.',
      },
      formulas: ['η_b = Q_useful / Q_fuel × 100%'],
      quiz_questions: [],
      completed: false,
      quiz_score: null,
    },
  ],
};

const LanguageSwitcherHarness: React.FC = () => {
  const { setLang } = useI18n();
  return (
    <div>
      <button type="button" onClick={() => setLang('uz')}>
        Switch UZ
      </button>
      <button type="button" onClick={() => setLang('ru')}>
        Switch RU
      </button>
      <button type="button" onClick={() => setLang('en')}>
        Switch EN
      </button>
      <ModuleCourseTab moduleType="thermal" accentColor="orange" />
    </div>
  );
};

function renderCourseHarness() {
  return render(
    <I18nProvider>
      <ToastProvider>
        <AuthProvider>
          <MemoryRouter>
            <LanguageSwitcherHarness />
          </MemoryRouter>
        </AuthProvider>
      </ToastProvider>
    </I18nProvider>
  );
}

describe('ModuleCourseTab — Trilingual Courses, Lessons & Quizzes', () => {
  beforeEach(() => {
    vi.restoreAllMocks();
    clearTokens();
    window.localStorage.setItem(LANG_STORAGE_KEY, 'uz');
  });

  it('renders backend quiz_questions & formula symbol/unit, switches uz/ru/en, and navigates lessons', async () => {
    vi.spyOn(coursesApiModule, 'listCourses').mockResolvedValue({
      items: [MOCK_COURSE_DETAIL],
    });
    vi.spyOn(coursesApiModule, 'getCourseDetail').mockResolvedValue(MOCK_COURSE_DETAIL);

    renderCourseHarness();

    await waitFor(() => {
      expect(screen.getByText('Issiqlik elektr stansiyalari asoslari')).toBeInTheDocument();
    });
    // Backend FormulaItem symbol & unit both render
    expect(screen.getByText('η_th')).toBeInTheDocument();
    expect(screen.getByText('%')).toBeInTheDocument();
    expect(screen.getByText('g/kWh')).toBeInTheDocument();
    expect(screen.getByText('η_th = ((h₁ - h₂) - (h₄ - h₃)) / (h₁ - h₄)')).toBeInTheDocument();
    // Unauthenticated quiz lock banner renders
    expect(screen.getByTestId('lesson-quiz-section')).toBeInTheDocument();
    expect(screen.getByTestId('submit-quiz-btn')).toBeDisabled();

    const user = userEvent.setup();

    // Switch to Russian
    await user.click(screen.getByRole('button', { name: 'Switch RU' }));
    expect(screen.getByText('Основы тепловых электростанций')).toBeInTheDocument();
    expect(screen.getByText('Цикл Ренкина является основным циклом ТЭС.')).toBeInTheDocument();

    // Switch to English
    await user.click(screen.getByRole('button', { name: 'Switch EN' }));
    expect(screen.getByText('Fundamentals of Thermal Power Plants')).toBeInTheDocument();
    expect(
      screen.getByText(
        'The Rankine cycle is the fundamental thermodynamic cycle of steam power plants.'
      )
    ).toBeInTheDocument();

    // Navigate via Next & Previous stepper buttons
    await user.click(screen.getByRole('button', { name: /next lesson/i }));
    expect(
      screen.getByText('A steam boiler converts fuel chemical energy into high-enthalpy steam.')
    ).toBeInTheDocument();
    expect(screen.getByText('η_b = Q_useful / Q_fuel × 100%')).toBeInTheDocument();

    await user.click(screen.getByRole('button', { name: /previous lesson/i }));
    expect(screen.getAllByText('Rankine Cycle Thermodynamics').length).toBeGreaterThanOrEqual(1);
  });

  it('handles loading error with Retry and empty course list gracefully', async () => {
    const listSpy = vi
      .spyOn(coursesApiModule, 'listCourses')
      .mockRejectedValueOnce(new Error('Network down'))
      .mockResolvedValueOnce({ items: [] });

    renderCourseHarness();

    await waitFor(() => {
      expect(screen.getByRole('alert')).toBeInTheDocument();
    });

    const user = userEvent.setup();
    await user.click(screen.getByRole('button', { name: /qayta urinish|retry|повторить/i }));

    await waitFor(() => {
      expect(listSpy).toHaveBeenCalledTimes(2);
      expect(screen.getByRole('alert')).toBeInTheDocument();
    });
  });

  it('allows authenticated user to mark complete, validate unanswered quiz, fail/retake, and pass quiz', async () => {
    setTokens('valid-access-token', 'valid-refresh-token');
    vi.spyOn(authApiModule.authApi, 'getMe').mockResolvedValue({
      ...MOCK_USER,
      preferred_lang: 'en',
    });
    vi.spyOn(coursesApiModule, 'listCourses').mockResolvedValue({
      items: [MOCK_COURSE_DETAIL],
    });
    vi.spyOn(coursesApiModule, 'getCourseDetail').mockResolvedValue(MOCK_COURSE_DETAIL);
    const completeSpy = vi.spyOn(coursesApiModule, 'completeLesson').mockResolvedValue({
      lesson_id: 'lesson-2',
      completed: true,
      quiz_score: null,
      attempts: 0,
    });
    const quizSpy = vi
      .spyOn(coursesApiModule, 'submitLessonQuiz')
      .mockResolvedValueOnce({
        score_pct: 50,
        correct_count: 1,
        total_questions: 2,
        passed: false,
        results: [
          {
            question_id: 'q1',
            selected_index: 0,
            is_correct: true,
            correct_index: 0,
            explanation_i18n: { en: 'Steam expands in the turbine.' },
          },
          {
            question_id: 'q2',
            selected_index: 1,
            is_correct: false,
            correct_index: 0,
            explanation_i18n: { en: 'Lower condenser pressure increases efficiency.' },
          },
        ],
        progress: {
          lesson_id: 'lesson-1',
          completed: false,
          quiz_score: 50,
          attempts: 1,
        },
      })
      .mockResolvedValueOnce({
        score_pct: 100,
        correct_count: 2,
        total_questions: 2,
        passed: true,
        results: [
          {
            question_id: 'q1',
            selected_index: 0,
            is_correct: true,
            correct_index: 0,
            explanation_i18n: { en: 'Steam expands in the turbine.' },
          },
          {
            question_id: 'q2',
            selected_index: 0,
            is_correct: true,
            correct_index: 0,
            explanation_i18n: { en: 'Lower condenser pressure increases efficiency.' },
          },
        ],
        progress: {
          lesson_id: 'lesson-1',
          completed: true,
          quiz_score: 100,
          attempts: 2,
        },
      });

    renderCourseHarness();

    await waitFor(() => {
      expect(screen.getByText('Fundamentals of Thermal Power Plants')).toBeInTheDocument();
    });

    const user = userEvent.setup();

    // Clicking submit without answering all questions does not call API
    await user.click(screen.getByTestId('submit-quiz-btn'));
    expect(quizSpy).not.toHaveBeenCalled();

    // First attempt: fail (50%)
    await user.click(screen.getByLabelText('Steam turbine'));
    await user.click(screen.getByLabelText('Decreases'));
    await user.click(screen.getByTestId('submit-quiz-btn'));

    await waitFor(() => {
      expect(screen.getByTestId('quiz-result-badge')).toHaveTextContent('50%');
    });

    // Click Retake Quiz
    await user.click(screen.getByRole('button', { name: /retake quiz/i }));
    expect(screen.queryByTestId('quiz-result-badge')).not.toBeInTheDocument();

    // Second attempt: pass (100%)
    await user.click(screen.getByLabelText('Steam turbine'));
    await user.click(screen.getByLabelText('Increases'));
    await user.click(screen.getByTestId('submit-quiz-btn'));

    await waitFor(() => {
      expect(quizSpy).toHaveBeenLastCalledWith('lesson-1', { q1: 0, q2: 0 });
      expect(screen.getByTestId('quiz-result-badge')).toHaveTextContent('100%');
    });
    expect(screen.getByTestId('active-lesson-completed-badge')).toBeInTheDocument();
    expect(screen.getByTestId('lesson-completed-badge-lesson-1')).toBeInTheDocument();

    // Go to lesson 2 and click Mark Lesson Complete
    await user.click(screen.getByTestId('lesson-item-lesson-2'));
    await user.click(screen.getByRole('button', { name: /mark lesson complete/i }));
    await waitFor(() => {
      expect(completeSpy).toHaveBeenCalledWith('lesson-2', true);
    });
  });
});
