import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Award,
  BookOpen,
  Box,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Circle,
  Clock,
  FunctionSquare,
  HelpCircle,
  Lock,
  RotateCcw,
  XCircle,
} from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  completeLesson,
  getCourseDetail,
  listCourses,
  submitLessonQuiz,
  type CourseDetail,
  type LessonDetail,
  type LessonFormula,
  type ModuleType,
  type QuizQuestion,
  type QuizSubmitResponse,
} from '../../../api/courses';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { LoadingSkeleton } from '../../../components/ui/LoadingSkeleton';
import { useToast } from '../../../components/ui/ToastProvider';
import { useAuth } from '../../../context/AuthContext';
import { useI18n } from '../../../i18n/I18nContext';
import { FinalExamSection } from './FinalExamSection';
import type { Language } from '../../../i18n/types';
import { SHARED_I18N } from './sharedI18n';

export interface ModuleCourseTabProps {
  moduleType: ModuleType;
  accentColor?: 'orange' | 'yellow' | 'sky' | 'emerald';
}

function getQuizOptions(question: QuizQuestion, lang: Language): string[] {
  const opts = question.options_i18n;
  if (!opts || typeof opts !== 'object') return [];
  return opts[lang] ?? opts.en ?? opts.uz ?? Object.values(opts).find(Array.isArray) ?? [];
}

function isLessonCompleted(lesson: LessonDetail): boolean {
  return Boolean(lesson.progress?.completed ?? lesson.completed);
}

function getLessonScore(lesson: LessonDetail): number | null {
  const score = lesson.progress?.quiz_score ?? lesson.quiz_score;
  return typeof score === 'number' ? score : null;
}

const ACCENT_RING: Record<NonNullable<ModuleCourseTabProps['accentColor']>, string> = {
  orange: 'border-orange-500/40 bg-orange-500/10 text-orange-600 dark:text-orange-400',
  yellow: 'border-yellow-500/40 bg-yellow-500/10 text-yellow-700 dark:text-yellow-400',
  sky: 'border-sky-500/40 bg-sky-500/10 text-sky-600 dark:text-sky-400',
  emerald: 'border-emerald-500/40 bg-emerald-500/10 text-emerald-600 dark:text-emerald-400',
};

const ACCENT_BAR: Record<NonNullable<ModuleCourseTabProps['accentColor']>, string> = {
  orange: 'bg-orange-500',
  yellow: 'bg-yellow-500',
  sky: 'bg-sky-500',
  emerald: 'bg-emerald-500',
};

export const ModuleCourseTab: React.FC<ModuleCourseTabProps> = ({
  moduleType,
  accentColor = 'orange',
}) => {
  const { lang, t, pickI18n } = useI18n();
  const { isAuthenticated } = useAuth();
  const toast = useToast();
  const s = SHARED_I18N[lang];

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [course, setCourse] = useState<CourseDetail | null>(null);
  const [selectedLessonId, setSelectedLessonId] = useState<string | null>(null);
  const [selectedAnswers, setSelectedAnswers] = useState<Record<string, number>>({});
  const [quizResult, setQuizResult] = useState<QuizSubmitResponse | null>(null);
  const [submittingQuiz, setSubmittingQuiz] = useState(false);
  const [markingComplete, setMarkingComplete] = useState(false);

  const loadCourse = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const listRes = await listCourses(moduleType);
      const firstCourse = listRes.items?.[0];
      if (!firstCourse) {
        setCourse(null);
        setSelectedLessonId(null);
        return;
      }
      const detail = await getCourseDetail(firstCourse.slug);
      const sortedLessons = [...(detail.lessons ?? [])].sort(
        (a, b) => a.order_index - b.order_index
      );
      setCourse({ ...detail, lessons: sortedLessons });
      setSelectedLessonId((prev) =>
        prev && sortedLessons.some((l) => l.id === prev) ? prev : (sortedLessons[0]?.id ?? null)
      );
    } catch (err) {
      setError(extractApiError(err, t.errors.generic));
    } finally {
      setLoading(false);
    }
  }, [moduleType, t.errors.generic]);

  useEffect(() => {
    void loadCourse();
  }, [loadCourse]);

  const activeLesson = useMemo(() => {
    if (!course?.lessons?.length) return null;
    return course.lessons.find((l) => l.id === selectedLessonId) ?? course.lessons[0];
  }, [course, selectedLessonId]);

  const activeIndex = useMemo(() => {
    if (!course?.lessons?.length || !activeLesson) return -1;
    return course.lessons.findIndex((l) => l.id === activeLesson.id);
  }, [course, activeLesson]);

  const selectLesson = (lessonId: string) => {
    setSelectedLessonId(lessonId);
    setSelectedAnswers({});
    setQuizResult(null);
  };

  const handleMarkComplete = async () => {
    if (!activeLesson || !isAuthenticated) return;
    setMarkingComplete(true);
    try {
      const progress = await completeLesson(activeLesson.id, true);
      setCourse((prev) => {
        if (!prev) return prev;
        const lessons = prev.lessons.map((l) =>
          l.id === activeLesson.id ? { ...l, completed: true, progress } : l
        );
        const completedCount = lessons.filter(isLessonCompleted).length;
        return { ...prev, lessons, completed_count: completedCount };
      });
      toast.success(s.markedCompleteToast);
    } catch (err) {
      toast.error(extractApiError(err, t.errors.generic));
    } finally {
      setMarkingComplete(false);
    }
  };

  const handleQuizSubmit = async () => {
    if (!activeLesson || !isAuthenticated) return;
    const questions = activeLesson.quiz_questions ?? activeLesson.quiz_data ?? [];
    if (questions.length === 0) return;

    const allAnswered = questions.every((q) => typeof selectedAnswers[q.id] === 'number');
    if (!allAnswered) {
      toast.info(s.answerAllHint);
      return;
    }

    setSubmittingQuiz(true);
    try {
      const result = await submitLessonQuiz(activeLesson.id, selectedAnswers);
      setQuizResult(result);
      setCourse((prev) => {
        if (!prev) return prev;
        const lessons = prev.lessons.map((l) =>
          l.id === activeLesson.id
            ? {
                ...l,
                completed: result.progress.completed,
                quiz_score: result.progress.quiz_score,
                progress: result.progress,
              }
            : l
        );
        const completedCount = lessons.filter(isLessonCompleted).length;
        return { ...prev, lessons, completed_count: completedCount };
      });
      if (result.passed) {
        toast.success(`${s.quizPassed} (${Math.round(result.score_pct)}%)`);
      } else {
        toast.info(`${s.quizFailed} (${Math.round(result.score_pct)}%)`);
      }
    } catch (err) {
      toast.error(extractApiError(err, t.errors.generic));
    } finally {
      setSubmittingQuiz(false);
    }
  };

  const renderFormulaCard = (formula: LessonFormula, idx: number) => {
    if (typeof formula === 'string') {
      return (
        <div
          key={idx}
          className="rounded-lg border border-slate-200 bg-slate-50 px-3.5 py-2.5 font-mono text-sm text-slate-900 dark:border-slate-800 dark:bg-slate-950/70 dark:text-amber-300"
        >
          {formula}
        </div>
      );
    }
    const label =
      formula.symbol ||
      (formula.name_i18n ? pickI18n(formula.name_i18n) : formula.name || formula.label || '');
    const expr = formula.expression || formula.formula || '';
    const desc = formula.description_i18n ? pickI18n(formula.description_i18n) : '';

    return (
      <div
        key={idx}
        className="rounded-lg border border-slate-200 bg-slate-50 p-3 dark:border-slate-800 dark:bg-slate-950/70"
      >
        {(label || formula.unit) && (
          <div className="mb-1 flex items-center justify-between gap-2">
            {label ? (
              <span className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                {label}
              </span>
            ) : (
              <span />
            )}
            {formula.unit && (
              <span className="rounded bg-slate-200/80 px-1.5 py-0.5 font-mono text-[11px] text-slate-600 dark:bg-slate-800 dark:text-slate-400">
                {formula.unit}
              </span>
            )}
          </div>
        )}
        <div className="font-mono text-sm font-semibold text-amber-600 dark:text-amber-300">
          {expr}
        </div>
        {desc && <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">{desc}</p>}
      </div>
    );
  };

  if (loading) {
    return (
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        <div className="lg:col-span-4">
          <LoadingSkeleton lines={5} />
        </div>
        <div className="lg:col-span-8">
          <LoadingSkeleton lines={8} />
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="space-y-4">
        <AlertBanner variant="error" message={error} />
        <button
          type="button"
          onClick={() => void loadCourse()}
          className="inline-flex items-center gap-2 rounded-lg bg-amber-500 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-amber-400"
        >
          <RotateCcw className="h-4 w-4" />
          {t.common.retry}
        </button>
      </div>
    );
  }

  if (!course) {
    return <AlertBanner variant="info" message={s.noCoursesFound} />;
  }

  const totalLessons = course.lessons.length;
  const completedLessons = course.lessons.filter(isLessonCompleted).length;
  const progressPct = totalLessons > 0 ? Math.round((completedLessons / totalLessons) * 100) : 0;

  return (
    <div className="space-y-6" data-testid={`course-tab-${moduleType}`}>
      {/* Course Header Card */}
      <div className="rounded-xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="space-y-2">
            <div className="flex flex-wrap items-center gap-2">
              <span
                className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold ${ACCENT_RING[accentColor]}`}
              >
                {s.difficultyLabels[course.difficulty] ?? course.difficulty}
              </span>
              <span className="inline-flex items-center gap-1 rounded-full bg-slate-100 px-2.5 py-0.5 font-mono text-xs text-slate-600 dark:bg-slate-800 dark:text-slate-300">
                <Clock className="h-3.5 w-3.5" />
                {course.duration_hours} {s.hoursUnit}
              </span>
            </div>
            <h2 className="text-xl font-bold text-slate-900 dark:text-white">
              {pickI18n(course.title_i18n)}
            </h2>
            <p className="max-w-3xl text-sm text-slate-600 dark:text-slate-400">
              {pickI18n(course.description_i18n)}
            </p>
          </div>

          <div className="flex flex-col items-end gap-2">
            {course.linked_lab && (
              <Link
                to="/lab3d"
                className="inline-flex items-center gap-2 rounded-lg border border-cyan-500/40 bg-cyan-500/10 px-3 py-1.5 text-xs font-semibold text-cyan-700 transition hover:bg-cyan-500/20 dark:text-cyan-300"
              >
                <Box className="h-4 w-4" />
                {s.open3dLab}
              </Link>
            )}
            <div className="w-48">
              <div className="mb-1 flex items-center justify-between text-xs">
                <span className="text-slate-500 dark:text-slate-400">{s.progressLabel}</span>
                <span className="font-mono font-semibold text-slate-900 tabular-nums dark:text-white">
                  {completedLessons}/{totalLessons} ({progressPct}%)
                </span>
              </div>
              <div className="h-2 overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800">
                <div
                  className={`h-full transition-all ${ACCENT_BAR[accentColor]}`}
                  style={{ width: `${progressPct}%` }}
                />
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Lessons + Active Content Grid */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* Lesson List Sidebar */}
        <aside className="space-y-2 lg:col-span-4">
          <div className="rounded-xl border border-slate-200 bg-white/95 p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
            <h3 className="mb-3 flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              <BookOpen className="h-4 w-4" />
              {s.lessonsTitle}
            </h3>
            <div className="space-y-1.5">
              {course.lessons.map((lesson, idx) => {
                const isSelected = activeLesson?.id === lesson.id;
                const done = isLessonCompleted(lesson);
                const score = getLessonScore(lesson);

                return (
                  <button
                    key={lesson.id}
                    type="button"
                    data-testid={`lesson-item-${lesson.id}`}
                    onClick={() => selectLesson(lesson.id)}
                    className={`flex w-full items-start gap-3 rounded-lg border px-3 py-2.5 text-left transition ${
                      isSelected
                        ? 'border-amber-500/60 bg-amber-500/10 text-slate-900 dark:text-white'
                        : 'border-transparent hover:bg-slate-100 dark:hover:bg-slate-800/70'
                    }`}
                  >
                    <span className="mt-0.5 shrink-0">
                      {done ? (
                        <CheckCircle2 className="h-4 w-4 text-emerald-500" />
                      ) : (
                        <Circle className="h-4 w-4 text-slate-400" />
                      )}
                    </span>
                    <div className="min-w-0 flex-1">
                      <div className="text-[11px] font-mono uppercase text-slate-500 dark:text-slate-400">
                        {s.lessonPrefix} {idx + 1}
                      </div>
                      <div className="text-sm font-medium text-slate-900 dark:text-slate-100">
                        {pickI18n(lesson.title_i18n)}
                      </div>
                      <div className="mt-1 flex flex-wrap items-center gap-1.5">
                        {done && (
                          <span
                            data-testid={`lesson-completed-badge-${lesson.id}`}
                            className="inline-flex items-center rounded-full bg-emerald-500/15 px-2 py-0.5 text-[10px] font-semibold text-emerald-700 dark:text-emerald-300"
                          >
                            {s.completedBadge}
                          </span>
                        )}
                        {score !== null && (
                          <span className="inline-flex items-center rounded-full bg-sky-500/15 px-2 py-0.5 font-mono text-[10px] font-semibold text-sky-700 tabular-nums dark:text-sky-300">
                            {Math.round(score)}%
                          </span>
                        )}
                      </div>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>
        </aside>

        {/* Active Lesson Content + Formulas + Quiz */}
        <div className="space-y-6 lg:col-span-8">
          {activeLesson && (
            <>
              <article className="rounded-xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
                <div className="mb-4 flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-4 dark:border-slate-800">
                  <div>
                    <span className="font-mono text-xs uppercase text-amber-600 dark:text-amber-400">
                      {s.lessonPrefix} {activeIndex + 1} / {totalLessons}
                    </span>
                    <h3 className="mt-1 text-xl font-bold text-slate-900 dark:text-white">
                      {pickI18n(activeLesson.title_i18n)}
                    </h3>
                  </div>

                  {isLessonCompleted(activeLesson) ? (
                    <span
                      data-testid="active-lesson-completed-badge"
                      className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/30 bg-emerald-500/15 px-3 py-1 text-xs font-semibold text-emerald-700 dark:text-emerald-300"
                    >
                      <CheckCircle2 className="h-4 w-4" />
                      {s.completedBadge}
                    </span>
                  ) : isAuthenticated ? (
                    <button
                      type="button"
                      onClick={() => void handleMarkComplete()}
                      disabled={markingComplete}
                      className="inline-flex items-center gap-2 rounded-lg border border-emerald-500/40 bg-emerald-500/10 px-3 py-1.5 text-xs font-semibold text-emerald-700 transition hover:bg-emerald-500/20 disabled:opacity-50 dark:text-emerald-300"
                    >
                      <CheckCircle2 className="h-4 w-4" />
                      {s.markComplete}
                    </button>
                  ) : null}
                </div>

                {/* Lesson body */}
                <div className="prose prose-slate dark:prose-invert max-w-none space-y-3 text-sm leading-relaxed text-slate-700 dark:text-slate-300">
                  {pickI18n(activeLesson.content_i18n)
                    .split('\n\n')
                    .filter((para) => para.trim().length > 0)
                    .map((para, idx) => (
                      <p key={idx} className="whitespace-pre-line">
                        {para}
                      </p>
                    ))}
                </div>

                {/* Key Formulas */}
                {Array.isArray(activeLesson.formulas) && activeLesson.formulas.length > 0 && (
                  <div className="mt-6 border-t border-slate-100 pt-5 dark:border-slate-800">
                    <h4 className="mb-3 flex items-center gap-2 text-sm font-semibold text-slate-900 dark:text-white">
                      <FunctionSquare className="h-4 w-4 text-amber-500" />
                      {s.formulasTitle}
                    </h4>
                    <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                      {activeLesson.formulas.map((f, idx) => renderFormulaCard(f, idx))}
                    </div>
                  </div>
                )}

                {/* Prev / Next Lesson Stepper */}
                <div className="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 dark:border-slate-800">
                  <button
                    type="button"
                    disabled={activeIndex <= 0}
                    onClick={() => {
                      if (activeIndex > 0) selectLesson(course.lessons[activeIndex - 1].id);
                    }}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-40 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
                  >
                    <ChevronLeft className="h-4 w-4" />
                    {s.previousLesson}
                  </button>
                  <button
                    type="button"
                    disabled={activeIndex < 0 || activeIndex >= totalLessons - 1}
                    onClick={() => {
                      if (activeIndex < totalLessons - 1) {
                        selectLesson(course.lessons[activeIndex + 1].id);
                      }
                    }}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-40 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
                  >
                    {s.nextLesson}
                    <ChevronRight className="h-4 w-4" />
                  </button>
                </div>
              </article>

              {/* Interactive Quiz Card */}
              {(() => {
                const quizQuestions = activeLesson.quiz_questions ?? activeLesson.quiz_data ?? [];
                if (quizQuestions.length === 0) return null;
                return (
                <section
                  data-testid="lesson-quiz-section"
                  className="rounded-xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
                >
                  <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <h4 className="flex items-center gap-2 text-base font-bold text-slate-900 dark:text-white">
                        <HelpCircle className="h-5 w-5 text-amber-500" />
                        {s.quizTitle}
                      </h4>
                      <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                        {s.quizSubtitle}
                      </p>
                    </div>
                    {quizResult && (
                      <div
                        data-testid="quiz-result-badge"
                        className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 font-mono text-xs font-semibold tabular-nums ${
                          quizResult.passed
                            ? 'border-emerald-500/40 bg-emerald-500/15 text-emerald-700 dark:text-emerald-300'
                            : 'border-rose-500/40 bg-rose-500/15 text-rose-700 dark:text-rose-300'
                        }`}
                      >
                        <Award className="h-4 w-4" />
                        {s.quizScoreLabel}: {Math.round(quizResult.score_pct)}% (
                        {quizResult.correct_count}/{quizResult.total_questions})
                      </div>
                    )}
                  </div>

                  {!isAuthenticated && (
                    <div className="mb-4 flex flex-wrap items-center justify-between gap-3 rounded-lg border border-amber-500/30 bg-amber-500/10 p-3 text-xs text-amber-900 dark:text-amber-200">
                      <span className="flex items-center gap-2">
                        <Lock className="h-4 w-4 shrink-0" />
                        {s.loginToTrack}
                      </span>
                      <Link
                        to="/login"
                        className="rounded-md bg-amber-500 px-3 py-1 font-semibold text-slate-950 hover:bg-amber-400"
                      >
                        {s.goToLogin}
                      </Link>
                    </div>
                  )}

                  <div className="space-y-5">
                    {quizQuestions.map((q, qIdx) => {
                      const options = getQuizOptions(q, lang);
                      const chosen = selectedAnswers[q.id];
                      const graded = quizResult?.results.find((r) => r.question_id === q.id);

                      return (
                        <div
                          key={q.id}
                          className="rounded-lg border border-slate-200 p-4 dark:border-slate-800"
                        >
                          <p className="mb-3 text-sm font-semibold text-slate-900 dark:text-white">
                            {qIdx + 1}. {pickI18n(q.question_i18n)}
                          </p>
                          <div className="space-y-2">
                            {options.map((optText, optIdx) => {
                              const isSelected = chosen === optIdx;
                              let optStyle =
                                'border-slate-200 bg-slate-50 text-slate-800 hover:border-amber-400 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-200';
                              if (graded) {
                                if (optIdx === graded.correct_index) {
                                  optStyle =
                                    'border-emerald-500 bg-emerald-500/15 text-emerald-900 dark:text-emerald-200';
                                } else if (isSelected && !graded.is_correct) {
                                  optStyle =
                                    'border-rose-500 bg-rose-500/15 text-rose-900 dark:text-rose-200';
                                }
                              } else if (isSelected) {
                                optStyle =
                                  'border-amber-500 bg-amber-500/15 text-slate-950 dark:text-white';
                              }

                              return (
                                <label
                                  key={optIdx}
                                  className={`flex cursor-pointer items-center gap-3 rounded-lg border px-3 py-2 text-sm transition ${optStyle}`}
                                >
                                  <input
                                    type="radio"
                                    name={`quiz-${q.id}`}
                                    checked={isSelected}
                                    onChange={() =>
                                      setSelectedAnswers((prev) => ({
                                        ...prev,
                                        [q.id]: optIdx,
                                      }))
                                    }
                                    className="h-4 w-4 accent-amber-500"
                                  />
                                  <span className="flex-1">{optText}</span>
                                  {graded && optIdx === graded.correct_index && (
                                    <CheckCircle2 className="h-4 w-4 text-emerald-500" />
                                  )}
                                  {graded && isSelected && !graded.is_correct && (
                                    <XCircle className="h-4 w-4 text-rose-500" />
                                  )}
                                </label>
                              );
                            })}
                          </div>
                          {graded?.explanation_i18n && (
                            <p className="mt-2.5 rounded-md bg-slate-100 px-3 py-2 text-xs text-slate-700 dark:bg-slate-800/80 dark:text-slate-300">
                              {pickI18n(graded.explanation_i18n)}
                            </p>
                          )}
                        </div>
                      );
                    })}
                  </div>

                  <div className="mt-5 flex flex-wrap items-center gap-3">
                    <button
                      type="button"
                      data-testid="submit-quiz-btn"
                      disabled={!isAuthenticated || submittingQuiz}
                      onClick={() => void handleQuizSubmit()}
                      className="inline-flex items-center gap-2 rounded-lg bg-amber-500 px-5 py-2.5 text-sm font-semibold text-slate-950 transition hover:bg-amber-400 disabled:cursor-not-allowed disabled:opacity-50"
                    >
                      {submittingQuiz ? s.submittingQuiz : s.submitQuiz}
                    </button>
                    {quizResult && (
                      <button
                        type="button"
                        onClick={() => {
                          setSelectedAnswers({});
                          setQuizResult(null);
                        }}
                        className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300 px-4 py-2.5 text-sm font-medium text-slate-700 hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
                      >
                        <RotateCcw className="h-4 w-4" />
                        {s.retakeQuiz}
                      </button>
                    )}
                  </div>
                </section>
                );
              })()}
            </>
          )}
        </div>
      </div>
      <FinalExamSection
        courseSlug={course.slug}
        completedLessonsCount={completedLessons}
        totalLessonsCount={totalLessons}
      />
    </div>
  );
};
