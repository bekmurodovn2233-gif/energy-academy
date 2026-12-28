import type { I18nRecord, Language } from '../i18n/types';
import { apiClient } from './client';

export type ModuleType = 'thermal' | 'solar' | 'electrical' | 'audit';
export type CourseDifficulty = 'beginner' | 'intermediate' | 'advanced';

export interface CourseSummary {
  id: string;
  slug: string;
  module_type: ModuleType;
  title_i18n: I18nRecord;
  description_i18n: I18nRecord;
  difficulty: CourseDifficulty;
  duration_hours: number;
  linked_lab?: string | null;
  order_index: number;
  lesson_count: number;
  completed_count: number;
  progress_pct?: number;
}

export interface CourseListResponse {
  items: CourseSummary[];
}

export type LessonFormula =
  | string
  | {
      symbol?: string;
      label?: string;
      name?: string;
      name_i18n?: I18nRecord;
      expression?: string;
      formula?: string;
      unit?: string;
      description_i18n?: I18nRecord;
    };

export type I18nOptionsRecord = Partial<Record<Language, string[]>> &
  Record<string, string[] | undefined>;

export interface QuizQuestion {
  id: string;
  question_i18n: I18nRecord;
  options_i18n: I18nOptionsRecord;
}

export interface UserProgressResponse {
  id?: string;
  lesson_id: string;
  completed: boolean;
  quiz_score: number | null;
  attempts: number;
  completed_at?: string | null;
}

export interface LessonDetail {
  id: string;
  course_id: string;
  course_slug?: string;
  module_type?: ModuleType;
  order_index: number;
  title_i18n: I18nRecord;
  content_i18n: I18nRecord;
  formulas: LessonFormula[];
  quiz_questions?: QuizQuestion[];
  quiz_data?: QuizQuestion[];
  progress?: UserProgressResponse | null;
  completed?: boolean;
  quiz_score?: number | null;
}

export interface CourseDetail extends CourseSummary {
  lessons: LessonDetail[];
}

export interface QuizQuestionResult {
  question_id: string;
  selected_index?: number | null;
  is_correct: boolean;
  correct_index: number;
  explanation_i18n?: I18nRecord;
}

export interface QuizSubmitResponse {
  score_pct: number;
  correct_count: number;
  total_questions: number;
  passed: boolean;
  results: QuizQuestionResult[];
  progress: UserProgressResponse;
}

export interface ModuleProgressItem {
  module_type: ModuleType;
  course_slug?: string | null;
  title_i18n?: I18nRecord;
  completed_lessons: number;
  total_lessons: number;
  progress_pct: number;
  pct?: number;
  average_quiz_score?: number | null;
}

export interface ProgressSummary {
  overall_pct: number;
  completed_lessons: number;
  total_lessons: number;
  average_quiz_score: number | null;
  by_module: ModuleProgressItem[];
  calculations_count: number;
  lab_sessions_count: number;
}

export async function listCourses(moduleType?: ModuleType): Promise<CourseListResponse> {
  const { data } = await apiClient.get<CourseListResponse>('/courses', {
    params: moduleType ? { module_type: moduleType } : undefined,
  });
  return data;
}

export async function getCourseDetail(slug: string): Promise<CourseDetail> {
  const { data } = await apiClient.get<CourseDetail>(`/courses/${encodeURIComponent(slug)}`);
  return data;
}

export async function getLessonDetail(lessonId: string): Promise<LessonDetail> {
  const { data } = await apiClient.get<LessonDetail>(
    `/courses/lessons/${encodeURIComponent(lessonId)}`
  );
  return data;
}

export async function completeLesson(
  lessonId: string,
  completed = true
): Promise<UserProgressResponse> {
  const { data } = await apiClient.post<UserProgressResponse>(
    `/courses/lessons/${encodeURIComponent(lessonId)}/complete`,
    { completed }
  );
  return data;
}

export async function submitLessonQuiz(
  lessonId: string,
  answers: Record<string, number>
): Promise<QuizSubmitResponse> {
  const { data } = await apiClient.post<QuizSubmitResponse>(
    `/courses/lessons/${encodeURIComponent(lessonId)}/quiz`,
    { answers }
  );
  return data;
}

export async function getProgressSummary(): Promise<ProgressSummary> {
  const { data } = await apiClient.get<ProgressSummary>('/progress/summary');
  return data;
}

export const coursesApi = {
  listCourses,
  getCourseDetail,
  getLessonDetail,
  completeLesson,
  submitLessonQuiz,
  getProgressSummary,
};
