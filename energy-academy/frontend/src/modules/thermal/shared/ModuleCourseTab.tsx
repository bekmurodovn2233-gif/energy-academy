import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import 'katex/dist/katex.min.css';
import {
  Award,
  BookOpen,
  Box,
  CheckCircle2,
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  Circle,
  Clock,
  FunctionSquare,
  HelpCircle,
  Lightbulb,
  List,
  Lock,
  RotateCcw,
  X,
  XCircle,
  ZoomIn,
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

interface TocHeading {
  id: string;
  text: string;
}

const READER_UI_COPY: Record<
  Language,
  {
    tocTitle: string;
    outlineToggle: string;
    minRead: string;
    zoomLabel: string;
    figurePrefix: string;
    noteBadge: string;
    jumpToQuiz: string;
    closeLightbox: string;
  }
> = {
  uz: {
    tocTitle: "Bo'limlar indeksi",
    outlineToggle: 'Darslar mundarijasi',
    minRead: 'daq',
    zoomLabel: 'Kattalashtirish',
    figurePrefix: 'Rasm',
    noteBadge: 'Muhandislik eslatma',
    jumpToQuiz: "Mavzu testiga o'tish",
    closeLightbox: 'Yopish',
  },
  ru: {
    tocTitle: 'Содержание урока',
    outlineToggle: 'Список уроков',
    minRead: 'мин',
    zoomLabel: 'Увеличить',
    figurePrefix: 'Рис.',
    noteBadge: 'Инженерная заметка',
    jumpToQuiz: 'Перейти к тесту',
    closeLightbox: 'Закрыть',
  },
  en: {
    tocTitle: 'In this lesson',
    outlineToggle: 'Course Outline',
    minRead: 'min',
    zoomLabel: 'Zoom',
    figurePrefix: 'Figure',
    noteBadge: 'Engineering Note',
    jumpToQuiz: 'Jump to Quiz',
    closeLightbox: 'Close',
  },
};

function slugifyHeading(text: string): string {
  return (
    text
      .toLowerCase()
      .replace(/[`*_~$]/g, '')
      .replace(/[^a-z0-9\u0400-\u04ff]+/gi, '-')
      .replace(/^-+|-+$/g, '') || 'section'
  );
}

function extractTocHeadings(markdown: string): TocHeading[] {
  const headings: TocHeading[] = [];
  const counts: Record<string, number> = {};
  let inFence = false;
  for (const rawLine of markdown.split('\n')) {
    const line = rawLine.trim();
    if (line.startsWith('```')) {
      inFence = !inFence;
      continue;
    }
    if (inFence) continue;
    const match = /^##\s+(.+?)\s*#*$/.exec(line);
    if (!match) continue;
    const cleanText = match[1].replace(/\*\*(.+?)\*\*/g, '$1').replace(/`(.+?)`/g, '$1').trim();
    if (!cleanText) continue;
    const base = slugifyHeading(cleanText);
    const n = counts[base] ?? 0;
    counts[base] = n + 1;
    headings.push({
      id: n === 0 ? `sec-${base}` : `sec-${base}-${n}`,
      text: cleanText,
    });
  }
  return headings;
}

function flattenReactText(node: React.ReactNode): string {
  if (typeof node === 'string' || typeof node === 'number') return String(node);
  if (Array.isArray(node)) return node.map(flattenReactText).join('');
  if (React.isValidElement<{ children?: React.ReactNode }>(node)) {
    return flattenReactText(node.props.children);
  }
  return '';
}

function estimateReadMinutes(text: string): number {
  const words = text.trim().split(/\s+/).filter(Boolean).length;
  return Math.max(4, Math.ceil(words / 180));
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
  const [mobileOutlineOpen, setMobileOutlineOpen] = useState(false);
  const [lightboxImage, setLightboxImage] = useState<{ src: string; alt: string } | null>(null);
  const readerCopy = READER_UI_COPY[lang];

  useEffect(() => {
    if (!lightboxImage) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setLightboxImage(null);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [lightboxImage]);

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
      {(() => {
        const activeMarkdown = activeLesson ? pickI18n(activeLesson.content_i18n) : '';
        const tocHeadings = extractTocHeadings(activeMarkdown);
        const activeQuizCount = activeLesson
          ? (activeLesson.quiz_questions ?? activeLesson.quiz_data ?? []).length
          : 0;
        const h2SlugCounts: Record<string, number> = {};

        return (
          <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
            {/* Lesson List Sidebar + In-Page TOC */}
            <aside className="space-y-4 lg:sticky lg:top-20 lg:col-span-4 lg:self-start">
              <div className="rounded-2xl border border-slate-200 bg-white/95 p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
                <button
                  type="button"
                  onClick={() => setMobileOutlineOpen((prev) => !prev)}
                  className="flex w-full items-center justify-between gap-2 text-left lg:pointer-events-none"
                >
                  <span className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-600 dark:text-slate-300">
                    <BookOpen className="h-4 w-4 text-amber-500" />
                    {s.lessonsTitle}
                    <span className="rounded-full bg-slate-100 px-2 py-0.5 font-mono text-[10px] font-semibold text-slate-600 tabular-nums dark:bg-slate-800 dark:text-slate-300">
                      {completedLessons}/{totalLessons}
                    </span>
                  </span>
                  <ChevronDown
                    className={`h-4 w-4 text-slate-500 transition-transform lg:hidden ${
                      mobileOutlineOpen ? 'rotate-180' : ''
                    }`}
                  />
                </button>

                <div
                  className={`mt-3 space-y-1.5 ${mobileOutlineOpen ? 'block' : 'hidden lg:block'}`}
                >
                  {course.lessons.map((lesson, idx) => {
                    const isSelected = activeLesson?.id === lesson.id;
                    const done = isLessonCompleted(lesson);
                    const score = getLessonScore(lesson);
                    const numLabel = String(idx + 1).padStart(2, '0');
                    const estMins = estimateReadMinutes(pickI18n(lesson.content_i18n));

                    return (
                      <button
                        key={lesson.id}
                        type="button"
                        data-testid={`lesson-item-${lesson.id}`}
                        onClick={() => {
                          selectLesson(lesson.id);
                          setMobileOutlineOpen(false);
                        }}
                        className={`flex w-full items-start gap-3 rounded-xl border px-3 py-2.5 text-left transition ${
                          isSelected
                            ? 'border-amber-500/60 bg-amber-500/10 text-slate-900 ring-1 ring-amber-500/25 dark:text-white'
                            : 'border-transparent hover:bg-slate-100/90 dark:hover:bg-slate-800/70'
                        }`}
                      >
                        <span
                          className={`mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center rounded-lg font-mono text-[11px] font-bold tabular-nums ${
                            done
                              ? 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300'
                              : isSelected
                                ? 'bg-amber-500 text-slate-950'
                                : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-400'
                          }`}
                        >
                          {done ? <CheckCircle2 className="h-3.5 w-3.5" /> : numLabel}
                        </span>
                        <div className="min-w-0 flex-1">
                          <div className="flex items-center justify-between gap-2 text-[10px] font-mono uppercase text-slate-500 dark:text-slate-400">
                            <span>
                              {s.lessonPrefix} {numLabel}
                            </span>
                            <span className="inline-flex items-center gap-0.5 tabular-nums">
                              <Clock className="h-2.5 w-2.5" />
                              {estMins} {readerCopy.minRead}
                            </span>
                          </div>
                          <div className="mt-0.5 text-sm font-medium leading-snug text-slate-900 dark:text-slate-100">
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
                            {!done && isSelected && (
                              <Circle className="h-2 w-2 fill-amber-500 text-amber-500" />
                            )}
                          </div>
                        </div>
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* In-Page TOC (Auto-extracted from ## headings) */}
              {tocHeadings.length > 0 && (
                <div className="rounded-2xl border border-slate-200 bg-white/95 p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/90">
                  <h4 className="mb-2.5 flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-600 dark:text-slate-300">
                    <List className="h-3.5 w-3.5 text-amber-500" />
                    {readerCopy.tocTitle}
                  </h4>
                  <nav aria-label={readerCopy.tocTitle} className="space-y-1">
                    {tocHeadings.map((h, i) => (
                      <button
                        key={h.id}
                        type="button"
                        onClick={() => {
                          document
                            .getElementById(h.id)
                            ?.scrollIntoView({ behavior: 'smooth', block: 'start' });
                        }}
                        className="flex w-full items-start gap-2 rounded-lg px-2.5 py-1.5 text-left text-xs font-medium text-slate-600 transition hover:bg-amber-500/10 hover:text-amber-700 dark:text-slate-400 dark:hover:text-amber-300"
                      >
                        <span className="mt-0.5 font-mono text-[10px] text-slate-400 tabular-nums dark:text-slate-500">
                          {i + 1}.
                        </span>
                        <span className="leading-snug">{h.text}</span>
                      </button>
                    ))}
                  </nav>
                </div>
              )}
            </aside>

            {/* Active Lesson Content + Formulas + Quiz */}
            <div className="space-y-6 lg:col-span-8">
              {activeLesson && (
                <>
                  <article className="rounded-2xl border border-slate-200 bg-white/95 p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900/90 sm:p-7">
                    <div className="mb-5 flex flex-wrap items-center justify-between gap-3 border-b border-slate-200/80 pb-4 dark:border-slate-800">
                      <div>
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="font-mono text-xs font-semibold uppercase text-amber-600 dark:text-amber-400">
                            {s.lessonPrefix} {String(activeIndex + 1).padStart(2, '0')} /{' '}
                            {String(totalLessons).padStart(2, '0')}
                          </span>
                          <span className="inline-flex items-center gap-1 rounded-full bg-slate-100 px-2 py-0.5 font-mono text-[11px] text-slate-600 tabular-nums dark:bg-slate-800 dark:text-slate-300">
                            <Clock className="h-3 w-3" />
                            {estimateReadMinutes(activeMarkdown)} {readerCopy.minRead}
                          </span>
                        </div>
                        <h3 className="mt-1.5 text-xl font-bold tracking-tight text-slate-900 dark:text-white sm:text-2xl">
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

                    {/* Lesson body (Markdown + LaTeX / KaTeX, XSS-safe without rehype-raw) */}
                    <div className="lesson-markdown max-w-none space-y-4 text-[15px] leading-7 text-slate-700 dark:text-slate-300">
                      <ReactMarkdown
                        remarkPlugins={[remarkGfm, remarkMath]}
                        rehypePlugins={[rehypeKatex]}
                        components={{
                          h1: ({ children }) => (
                            <h1 className="mt-6 mb-3 text-xl font-bold tracking-tight text-slate-900 dark:text-white">
                              {children}
                            </h1>
                          ),
                          h2: ({ children }) => {
                            const base = slugifyHeading(flattenReactText(children));
                            const n = h2SlugCounts[base] ?? 0;
                            h2SlugCounts[base] = n + 1;
                            const headingId = n === 0 ? `sec-${base}` : `sec-${base}-${n}`;
                            return (
                              <h2
                                id={headingId}
                                className="mt-7 mb-3 scroll-mt-24 border-b border-slate-200 pb-2 text-lg font-bold tracking-tight text-slate-900 dark:border-slate-800 dark:text-white"
                              >
                                {children}
                              </h2>
                            );
                          },
                          h3: ({ children }) => (
                            <h3 className="mt-5 mb-2 text-base font-semibold text-slate-900 dark:text-amber-300">
                              {children}
                            </h3>
                          ),
                          h4: ({ children }) => (
                            <h4 className="mt-4 mb-1.5 text-sm font-semibold uppercase tracking-wide text-slate-700 dark:text-slate-200">
                              {children}
                            </h4>
                          ),
                          p: ({ children }) => (
                            <p className="leading-7 text-slate-700 dark:text-slate-300">
                              {children}
                            </p>
                          ),
                          strong: ({ children }) => (
                            <strong className="font-semibold text-slate-900 dark:text-white">
                              {children}
                            </strong>
                          ),
                          ul: ({ children }) => (
                            <ul className="my-2.5 list-disc space-y-1.5 pl-6 text-slate-700 marker:text-amber-500 dark:text-slate-300">
                              {children}
                            </ul>
                          ),
                          ol: ({ children }) => (
                            <ol className="my-2.5 list-decimal space-y-1.5 pl-6 text-slate-700 marker:font-semibold marker:text-amber-600 dark:text-slate-300 dark:marker:text-amber-400">
                              {children}
                            </ol>
                          ),
                          li: ({ children }) => <li className="leading-7">{children}</li>,
                          blockquote: ({ children }) => (
                            <blockquote className="my-4 rounded-r-xl border-l-4 border-amber-500 bg-amber-50/80 px-4 py-3.5 text-sm text-slate-800 shadow-xs dark:bg-amber-500/10 dark:text-slate-200">
                              <div className="mb-1.5 flex items-center gap-1.5 text-[11px] font-bold uppercase tracking-wider text-amber-700 dark:text-amber-300">
                                <Lightbulb className="h-3.5 w-3.5" />
                                <span>{readerCopy.noteBadge}</span>
                              </div>
                              <div className="space-y-1.5">{children}</div>
                            </blockquote>
                          ),
                          img: ({ src, alt }) => {
                            if (!src) return null;
                            const caption = (alt || '').trim();
                            return (
                              <figure className="group my-5 overflow-hidden rounded-2xl border border-slate-200 bg-slate-50/90 shadow-sm transition hover:border-amber-500/50 dark:border-slate-800 dark:bg-slate-950/70">
                                <button
                                  type="button"
                                  onClick={() => setLightboxImage({ src, alt: caption })}
                                  className="relative block w-full cursor-zoom-in overflow-hidden bg-white p-3 dark:bg-slate-950"
                                >
                                  <img
                                    src={src}
                                    alt={caption || readerCopy.figurePrefix}
                                    loading="lazy"
                                    className="mx-auto max-h-[420px] w-full object-contain transition-transform duration-200 group-hover:scale-[1.01]"
                                  />
                                  <span className="absolute right-3 top-3 inline-flex items-center gap-1 rounded-lg border border-slate-200/90 bg-white/90 px-2.5 py-1 text-[11px] font-semibold text-slate-700 shadow-xs backdrop-blur-xs transition group-hover:border-amber-500/50 group-hover:text-amber-700 dark:border-slate-700 dark:bg-slate-900/90 dark:text-slate-200 dark:group-hover:text-amber-300">
                                    <ZoomIn className="h-3.5 w-3.5" />
                                    {readerCopy.zoomLabel}
                                  </span>
                                </button>
                                {caption && (
                                  <figcaption className="border-t border-slate-200/80 px-4 py-2.5 text-xs text-slate-600 dark:border-slate-800 dark:text-slate-400">
                                    <span className="mr-1.5 font-semibold text-amber-700 dark:text-amber-400">
                                      {readerCopy.figurePrefix}:
                                    </span>
                                    {caption}
                                  </figcaption>
                                )}
                              </figure>
                            );
                          },
                          table: ({ children }) => (
                            <div className="my-5 overflow-x-auto rounded-xl border border-slate-200 shadow-xs dark:border-slate-800">
                              <table className="min-w-full divide-y divide-slate-200 text-left text-xs dark:divide-slate-800">
                                {children}
                              </table>
                            </div>
                          ),
                          thead: ({ children }) => (
                            <thead className="bg-slate-100/90 text-slate-800 dark:bg-slate-800/90 dark:text-slate-100">
                              {children}
                            </thead>
                          ),
                          tbody: ({ children }) => (
                            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/80">
                              {children}
                            </tbody>
                          ),
                          tr: ({ children }) => (
                            <tr className="odd:bg-white even:bg-slate-50/75 dark:odd:bg-slate-900/50 dark:even:bg-slate-800/35">
                              {children}
                            </tr>
                          ),
                          th: ({ children }) => (
                            <th className="px-3.5 py-2.5 font-semibold whitespace-nowrap">
                              {children}
                            </th>
                          ),
                          td: ({ children }) => (
                            <td className="px-3.5 py-2.5 text-slate-700 dark:text-slate-300">
                              {children}
                            </td>
                          ),
                          code: ({ className, children, ...props }) => {
                            const isBlock = Boolean(className?.includes('language-'));
                            if (isBlock) {
                              return (
                                <code
                                  className={`block overflow-x-auto rounded-xl bg-slate-900 p-3.5 font-mono text-xs text-cyan-200 dark:bg-slate-950 ${className ?? ''}`}
                                  {...props}
                                >
                                  {children}
                                </code>
                              );
                            }
                            return (
                              <code
                                className="rounded bg-slate-100 px-1.5 py-0.5 font-mono text-[13px] text-amber-800 dark:bg-slate-800 dark:text-amber-300"
                                {...props}
                              >
                                {children}
                              </code>
                            );
                          },
                          pre: ({ children }) => (
                            <pre className="my-3.5 overflow-x-auto rounded-xl bg-slate-900 p-0 dark:bg-slate-950">
                              {children}
                            </pre>
                          ),
                          hr: () => <hr className="my-6 border-slate-200 dark:border-slate-800" />,
                        }}
                      >
                        {activeMarkdown}
                      </ReactMarkdown>
                    </div>

                    {/* Key Formulas */}
                    {Array.isArray(activeLesson.formulas) && activeLesson.formulas.length > 0 && (
                      <div className="mt-6 border-t border-slate-200/80 pt-5 dark:border-slate-800">
                        <h4 className="mb-3 flex items-center gap-2 text-sm font-semibold text-slate-900 dark:text-white">
                          <FunctionSquare className="h-4 w-4 text-amber-500" />
                          {s.formulasTitle}
                        </h4>
                        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                          {activeLesson.formulas.map((f, idx) => renderFormulaCard(f, idx))}
                        </div>
                      </div>
                    )}

                    {/* Prev / Jump to Quiz / Next Lesson Stepper */}
                    <div className="mt-6 flex flex-wrap items-center justify-between gap-2.5 border-t border-slate-200/80 pt-4 dark:border-slate-800">
                      <button
                        type="button"
                        disabled={activeIndex <= 0}
                        onClick={() => {
                          if (activeIndex > 0) selectLesson(course.lessons[activeIndex - 1].id);
                        }}
                        className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 px-3.5 py-2 text-xs font-semibold text-slate-700 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-40 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
                      >
                        <ChevronLeft className="h-4 w-4" />
                        {s.previousLesson}
                      </button>

                      {activeQuizCount > 0 && (
                        <button
                          type="button"
                          onClick={() => {
                            document
                              .getElementById('lesson-quiz-section')
                              ?.scrollIntoView({ behavior: 'smooth', block: 'start' });
                          }}
                          className="inline-flex items-center gap-1.5 rounded-xl border border-amber-500/40 bg-amber-500/10 px-3.5 py-2 text-xs font-semibold text-amber-700 transition hover:bg-amber-500/20 dark:text-amber-300"
                        >
                          <HelpCircle className="h-4 w-4" />
                          {readerCopy.jumpToQuiz} ({activeQuizCount})
                        </button>
                      )}

                      <button
                        type="button"
                        disabled={activeIndex < 0 || activeIndex >= totalLessons - 1}
                        onClick={() => {
                          if (activeIndex < totalLessons - 1) {
                            selectLesson(course.lessons[activeIndex + 1].id);
                          }
                        }}
                        className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 px-3.5 py-2 text-xs font-semibold text-slate-700 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-40 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
                      >
                        {s.nextLesson}
                        <ChevronRight className="h-4 w-4" />
                      </button>
                    </div>
                  </article>

                  {/* Interactive Quiz Card */}
                  {(() => {
                    const quizQuestions =
                      activeLesson.quiz_questions ?? activeLesson.quiz_data ?? [];
                    if (quizQuestions.length === 0) return null;
                    return (
                      <section
                        id="lesson-quiz-section"
                        data-testid="lesson-quiz-section"
                        className="scroll-mt-24 rounded-2xl border border-slate-200 bg-white/95 p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/90"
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
        );
      })()}
      <FinalExamSection
        courseSlug={course.slug}
        completedLessonsCount={completedLessons}
        totalLessonsCount={totalLessons}
      />

      {/* Full-Screen Engineering Figure Lightbox Modal */}
      {lightboxImage && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={lightboxImage.alt || readerCopy.figurePrefix}
          onClick={() => setLightboxImage(null)}
          className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-4 backdrop-blur-sm"
        >
          <div
            onClick={(e) => e.stopPropagation()}
            className="relative max-h-[92vh] max-w-[94vw] overflow-hidden rounded-2xl border border-slate-700 bg-white shadow-2xl dark:bg-slate-900"
          >
            <button
              type="button"
              onClick={() => setLightboxImage(null)}
              aria-label={readerCopy.closeLightbox}
              className="absolute right-3 top-3 z-10 inline-flex h-9 w-9 items-center justify-center rounded-full border border-slate-200 bg-white/90 text-slate-700 shadow-sm transition hover:bg-slate-100 dark:border-slate-700 dark:bg-slate-900/90 dark:text-slate-200 dark:hover:bg-slate-800"
            >
              <X className="h-5 w-5" />
            </button>
            <div className="bg-white p-3 dark:bg-slate-950">
              <img
                src={lightboxImage.src}
                alt={lightboxImage.alt || readerCopy.figurePrefix}
                className="max-h-[80vh] max-w-[90vw] object-contain"
              />
            </div>
            {lightboxImage.alt && (
              <div className="border-t border-slate-200 px-4 py-3 text-xs text-slate-700 dark:border-slate-800 dark:text-slate-300">
                <span className="mr-1.5 font-semibold text-amber-700 dark:text-amber-400">
                  {readerCopy.figurePrefix}:
                </span>
                {lightboxImage.alt}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};
