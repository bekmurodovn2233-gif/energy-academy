import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  AlertTriangle,
  Award,
  CheckCircle2,
  Clock,
  Crown,
  Download,
  ExternalLink,
  Linkedin,
  Lock,
  Play,
  Send,
  ShieldCheck,
  Sparkles,
  Timer,
} from 'lucide-react';
import {
  buildLinkedInAddCertUrl,
  buildTelegramShareUrl,
  CertificateResponse,
  certificatesApi,
  FinalExamStatusResponse,
  FinalExamSubmitResponse,
  resolveCertificatePdfUrl,
} from '../../../api/certificates';
import { extractApiError } from '../../../api/client';
import { useAuth } from '../../../context/AuthContext';
import { useI18n } from '../../../i18n/I18nContext';

interface FinalExamSectionProps {
  courseSlug: string;
  completedLessonsCount: number;
  totalLessonsCount: number;
}

function formatDuration(totalSec: number): string {
  const s = Math.max(0, Math.floor(totalSec));
  const hrs = Math.floor(s / 3600);
  const mins = Math.floor((s % 3600) / 60);
  const secs = s % 60;
  if (hrs > 0) {
    return `${String(hrs).padStart(2, '0')}:${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
  }
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
}

const EarnedCertificateCard: React.FC<{ cert: CertificateResponse; isMasterBanner?: boolean }> = ({
  cert,
  isMasterBanner = false,
}) => {
  const pdfUrl = resolveCertificatePdfUrl(cert.serial_number, cert.pdf_url);
  const linkedinUrl = buildLinkedInAddCertUrl(cert);
  const telegramUrl = buildTelegramShareUrl(cert);

  return (
    <div
      className={`rounded-2xl border p-5 shadow-sm ${
        isMasterBanner || cert.is_master
          ? 'border-amber-400/60 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 text-white'
          : cert.is_distinction
            ? 'border-amber-400/50 bg-amber-50/60 dark:bg-amber-950/20'
            : 'border-emerald-500/40 bg-emerald-50/60 dark:bg-emerald-950/20'
      }`}
    >
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div className="flex items-center gap-3">
          <div
            className={`flex h-11 w-11 items-center justify-center rounded-xl ${
              isMasterBanner || cert.is_master
                ? 'bg-amber-400/20 text-amber-300'
                : cert.is_distinction
                  ? 'bg-amber-500/20 text-amber-600 dark:text-amber-300'
                  : 'bg-emerald-500/20 text-emerald-600 dark:text-emerald-300'
            }`}
          >
            {isMasterBanner || cert.is_master ? (
              <Crown className="h-6 w-6" />
            ) : (
              <Award className="h-6 w-6" />
            )}
          </div>
          <div>
            <p className="text-xs font-bold uppercase tracking-wider text-amber-600 dark:text-amber-400">
              {isMasterBanner || cert.is_master
                ? 'MASTER AKADEMIK SERTIFIKAT'
                : cert.is_distinction
                  ? 'IMTIYOZLI SERTIFIKAT (EXCELLENCE)'
                  : 'RASMIY SERTIFIKAT (COMPLETION)'}
            </p>
            <h4
              className={`text-lg font-bold ${
                isMasterBanner || cert.is_master
                  ? 'text-white'
                  : 'text-slate-900 dark:text-white'
              }`}
            >
              {cert.course_title_uz}
            </h4>
            <p
              className={`mt-0.5 text-xs ${
                isMasterBanner || cert.is_master
                  ? 'text-slate-300'
                  : 'text-slate-600 dark:text-slate-300'
              }`}
            >
              Ishtirokchi: <strong>{cert.recipient_name}</strong> • Natija:{' '}
              <strong>{Math.round(cert.score_pct)}%</strong> • Seriya:{' '}
              <span className="font-mono font-semibold">{cert.serial_number}</span>
            </p>
          </div>
        </div>
      </div>

      <div className="mt-4 flex flex-wrap gap-2.5">
        <a
          href={pdfUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 rounded-xl bg-sky-600 px-4 py-2 text-xs font-semibold text-white transition hover:bg-sky-500"
        >
          <Download className="h-4 w-4" />
          A4 PDF yuklab olish
        </a>
        <a
          href={linkedinUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 rounded-xl bg-[#0A66C2] px-4 py-2 text-xs font-semibold text-white transition hover:opacity-90"
        >
          <Linkedin className="h-4 w-4" />
          LinkedIn profilga qo‘shish
        </a>
        <a
          href={telegramUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 rounded-xl bg-sky-500/15 px-4 py-2 text-xs font-semibold text-sky-700 transition hover:bg-sky-500/25 dark:text-sky-300"
        >
          <Send className="h-4 w-4" />
          Telegramda ulashish
        </a>
        <Link
          to={`/verify/${encodeURIComponent(cert.serial_number)}`}
          className="inline-flex items-center gap-1.5 rounded-xl border border-slate-300 px-3.5 py-2 text-xs font-semibold text-slate-700 transition hover:bg-slate-100 dark:border-slate-700 dark:text-slate-200 dark:hover:bg-slate-800"
        >
          <ShieldCheck className="h-4 w-4" />
          Tekshirish sahifasi
          <ExternalLink className="h-3 w-3" />
        </Link>
      </div>
    </div>
  );
};

export const FinalExamSection: React.FC<FinalExamSectionProps> = ({
  courseSlug,
  completedLessonsCount,
  totalLessonsCount,
}) => {
  const { isAuthenticated } = useAuth();
  const { lang } = useI18n();

  const [status, setStatus] = useState<FinalExamStatusResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [examStarted, setExamStarted] = useState(false);
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [submitting, setSubmitting] = useState(false);
  const [submitResult, setSubmitResult] = useState<FinalExamSubmitResponse | null>(null);
  const [secondsLeft, setSecondsLeft] = useState<number>(20 * 60);
  const [cooldownLeft, setCooldownLeft] = useState<number>(0);

  const autoSubmitTriggeredRef = useRef(false);

  const loadExamStatus = useCallback(async () => {
    if (!isAuthenticated || !courseSlug) return;
    setLoading(true);
    setError(null);
    try {
      const data = await certificatesApi.getFinalExam(courseSlug);
      setStatus(data);
      setCooldownLeft(data.remaining_seconds || 0);
      setSecondsLeft((data.time_limit_minutes || 20) * 60);
    } catch (err) {
      setError(extractApiError(err, 'Yakuniy imtihon holatini yuklab bo‘lmadi.'));
    } finally {
      setLoading(false);
    }
  }, [courseSlug, isAuthenticated]);

  useEffect(() => {
    void loadExamStatus();
  }, [loadExamStatus, completedLessonsCount]);

  // Cooldown countdown tick
  useEffect(() => {
    if (cooldownLeft <= 0) return;
    const id = window.setInterval(() => {
      setCooldownLeft((prev) => (prev <= 1 ? 0 : prev - 1));
    }, 1000);
    return () => window.clearInterval(id);
  }, [cooldownLeft]);

  const handleSubmit = useCallback(async () => {
    if (!status || submitting) return;
    setSubmitting(true);
    setError(null);
    try {
      const payloadAnswers: Record<string, number> = { ...answers };
      // Ensure at least one answer key exists on timeout auto-submit
      if (Object.keys(payloadAnswers).length === 0 && status.questions.length > 0) {
        payloadAnswers[status.questions[0].id] = -1;
      }
      const res = await certificatesApi.submitFinalExam(courseSlug, payloadAnswers);
      setSubmitResult(res);
      setExamStarted(false);
      await loadExamStatus();
    } catch (err) {
      setError(extractApiError(err, 'Imtihon javoblarini yuborishda xatolik yuz berdi.'));
    } finally {
      setSubmitting(false);
    }
  }, [answers, courseSlug, loadExamStatus, status, submitting]);

  // Active 20-minute exam countdown
  useEffect(() => {
    if (!examStarted || submitResult) return;
    const id = window.setInterval(() => {
      setSecondsLeft((prev) => {
        if (prev <= 1) {
          if (!autoSubmitTriggeredRef.current) {
            autoSubmitTriggeredRef.current = true;
            void handleSubmit();
          }
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(id);
  }, [examStarted, submitResult, handleSubmit]);

  const answeredCount = useMemo(() => Object.keys(answers).length, [answers]);

  if (!isAuthenticated) {
    return (
      <div className="mt-8 rounded-2xl border border-sky-500/30 bg-sky-500/5 p-5">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-sky-500/15 text-sky-600 dark:text-sky-400">
              <Award className="h-5 w-5" />
            </div>
            <div>
              <h3 className="text-base font-bold text-slate-900 dark:text-white">
                Yakuniy muhandislik imtihoni va rasmiy sertifikat
              </h3>
              <p className="text-xs text-slate-600 dark:text-slate-400">
                10 ta mavzuni yakunlab, 15 savollik imtihondan 70%+ natija bilan QR-kodli rasmiy A4 PDF sertifikat oling.
              </p>
            </div>
          </div>
          <Link
            to="/login"
            className="rounded-xl bg-sky-600 px-4 py-2 text-xs font-semibold text-white transition hover:bg-sky-500"
          >
            Kirish / Ro‘yxatdan o‘tish
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="mt-8 space-y-4 rounded-3xl border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/70">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-amber-500/15 text-amber-500">
            <Award className="h-6 w-6" />
          </div>
          <div>
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">
              Yakuniy sertifikatlash imtihoni (15 savol • 20 daqiqa)
            </h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              70%–89%: Standart sertifikat • 90%–100%: Imtiyozli sertifikat • 4 ta kurs = Master sertifikat
            </p>
          </div>
        </div>
        {examStarted && (
          <div
            className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 font-mono text-sm font-bold ${
              secondsLeft <= 120
                ? 'animate-pulse bg-rose-500/15 text-rose-600 dark:text-rose-400'
                : 'bg-sky-500/15 text-sky-700 dark:text-sky-300'
            }`}
          >
            <Timer className="h-4 w-4" />
            {formatDuration(secondsLeft)}
          </div>
        )}
      </div>

      {loading && (
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Imtihon holati tekshirilmoqda...
        </p>
      )}

      {error && (
        <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 p-3.5 text-sm text-rose-700 dark:text-rose-300">
          {error}
        </div>
      )}

      {/* Existing or newly earned certificate */}
      {submitResult?.master_certificate && (
        <EarnedCertificateCard cert={submitResult.master_certificate} isMasterBanner />
      )}
      {submitResult?.certificate ? (
        <EarnedCertificateCard cert={submitResult.certificate} />
      ) : (
        status?.existing_certificate && (
          <EarnedCertificateCard cert={status.existing_certificate} />
        )
      )}

      {/* Submit result feedback (especially AI weak-topic guidance on failure or imperfect score) */}
      {submitResult && (
        <div
          className={`rounded-2xl border p-4 ${
            submitResult.passed
              ? 'border-emerald-500/30 bg-emerald-500/10'
              : 'border-amber-500/40 bg-amber-500/10'
          }`}
        >
          <div className="flex items-center gap-2 font-bold text-slate-900 dark:text-white">
            {submitResult.passed ? (
              <CheckCircle2 className="h-5 w-5 text-emerald-500" />
            ) : (
              <AlertTriangle className="h-5 w-5 text-amber-500" />
            )}
            Natija: {Math.round(submitResult.score_pct)}% ({submitResult.correct_count}/
            {submitResult.total_questions})
          </div>
          <p className="mt-1.5 text-sm text-slate-700 dark:text-slate-200">
            {submitResult.ai_summary_uz}
          </p>

          {submitResult.weak_topics.length > 0 && (
            <div className="mt-3 space-y-2 rounded-xl border border-slate-200/70 bg-white/70 p-3.5 dark:border-slate-800 dark:bg-slate-950/60">
              <p className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-sky-600 dark:text-sky-400">
                <Sparkles className="h-3.5 w-3.5" />
                AI Zaif mavzular tahlili (kalitlarsiz tavsiya)
              </p>
              {submitResult.weak_topics.map((wt) => (
                <div
                  key={wt.lesson_order}
                  className="text-xs text-slate-700 dark:text-slate-300"
                >
                  <span className="font-semibold">
                    {wt.lesson_order}-dars ({wt.lesson_title}):
                  </span>{' '}
                  {wt.advice_uz}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Gating lock / No exam / Cooldown / Start button */}
      {status && !status.has_exam && (
        <div className="rounded-2xl border border-slate-200 bg-slate-50 p-4 text-sm text-slate-600 dark:border-slate-800 dark:bg-slate-950/50 dark:text-slate-400">
          Ushbu modulning 10 darslik o‘quv qo‘llanmasi va yakuniy imtihoni tez orada bazaga yuklanadi.
        </div>
      )}

      {status && status.has_exam && !status.unlocked && (
        <div className="rounded-2xl border border-slate-200 bg-slate-50 p-4 dark:border-slate-800 dark:bg-slate-950/50">
          <div className="flex items-center gap-2.5 text-sm font-semibold text-slate-800 dark:text-slate-200">
            <Lock className="h-4 w-4 text-amber-500" />
            Imtihon qulflangan: barcha {status.total_lessons || totalLessonsCount} ta mavzu testini
            topshiring ({status.completed_lessons}/{status.total_lessons || totalLessonsCount})
          </div>
          <div className="mt-3 h-2 w-full overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800">
            <div
              className="h-full rounded-full bg-amber-500 transition-all"
              style={{
                width: `${Math.min(
                  100,
                  Math.round(
                    ((status.completed_lessons || 0) /
                      Math.max(1, status.total_lessons || totalLessonsCount)) *
                      100
                  )
                )}%`,
              }}
            />
          </div>
        </div>
      )}

      {status && status.has_exam && status.unlocked && cooldownLeft > 0 && !examStarted && (
        <div className="rounded-2xl border border-amber-500/40 bg-amber-500/10 p-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2 text-sm font-semibold text-amber-800 dark:text-amber-300">
              <Clock className="h-4 w-4" />
              Qayta topshirish cheklovi (24 soat) faol
            </div>
            <span className="rounded-lg bg-amber-500/20 px-3 py-1 font-mono text-sm font-bold text-amber-800 dark:text-amber-200">
              {formatDuration(cooldownLeft)}
            </span>
          </div>
          {status.last_attempt && status.last_attempt.weak_topics.length > 0 && (
            <div className="mt-3 space-y-1.5 text-xs text-slate-700 dark:text-slate-300">
              <p className="font-semibold">
                Oxirgi urinish ({Math.round(status.last_attempt.score_pct)}%) bo‘yicha takrorlash
                tavsiya etiladigan mavzular:
              </p>
              {status.last_attempt.weak_topics.map((wt) => (
                <p key={wt.lesson_order}>
                  • <strong>{wt.lesson_order}-dars:</strong> {wt.lesson_title} ({wt.wrong_count} ta
                  xato)
                </p>
              ))}
            </div>
          )}
        </div>
      )}

      {status &&
        status.has_exam &&
        status.unlocked &&
        cooldownLeft <= 0 &&
        !examStarted &&
        status.questions.length > 0 && (
          <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-emerald-500/30 bg-emerald-500/5 p-4">
            <div className="text-sm text-slate-700 dark:text-slate-300">
              <p className="font-semibold text-slate-900 dark:text-white">
                {status.existing_certificate
                  ? 'Natijangizni yaxshilash uchun qayta topshirishingiz mumkin'
                  : 'Barcha 10 ta mavzu yakunlandi — yakuniy imtihon ochildi!'}
              </p>
              <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                15 ta tasodifiy aralashtirilgan savol • 20 daqiqa vaqt • O‘tish bali: 70%
              </p>
            </div>
            <button
              type="button"
              onClick={() => {
                autoSubmitTriggeredRef.current = false;
                setSubmitResult(null);
                setAnswers({});
                setSecondsLeft((status.time_limit_minutes || 20) * 60);
                setExamStarted(true);
              }}
              className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-emerald-500"
            >
              <Play className="h-4 w-4" />
              Imtihonni boshlash
            </button>
          </div>
        )}

      {/* Active Exam Questions */}
      {examStarted && status && (
        <div className="space-y-4 pt-2">
          <div className="flex items-center justify-between text-xs font-semibold text-slate-500 dark:text-slate-400">
            <span>
              Belgilangan javoblar: {answeredCount} / {status.questions.length}
            </span>
            <span>Diqqat: vaqt tugaganda javoblar avtomatik yuboriladi</span>
          </div>

          <div className="space-y-4">
            {status.questions.map((q, idx) => {
              const qText = q.question_i18n[lang] || q.question_i18n.uz || '';
              const selected = answers[q.id];
              return (
                <div
                  key={q.id}
                  className="rounded-2xl border border-slate-200 bg-slate-50/70 p-4 dark:border-slate-800 dark:bg-slate-950/60"
                >
                  <p className="text-sm font-semibold text-slate-900 dark:text-white">
                    {idx + 1}. {qText}
                  </p>
                  <div className="mt-3 grid gap-2 sm:grid-cols-2">
                    {q.options.map((opt) => {
                      const optText = opt.text_i18n[lang] || opt.text_i18n.uz || '';
                      const isChosen = selected === opt.option_key;
                      return (
                        <button
                          key={opt.option_key}
                          type="button"
                          onClick={() =>
                            setAnswers((prev) => ({ ...prev, [q.id]: opt.option_key }))
                          }
                          className={`rounded-xl border px-3.5 py-2.5 text-left text-xs font-medium transition ${
                            isChosen
                              ? 'border-sky-500 bg-sky-500/15 text-sky-900 dark:text-sky-200'
                              : 'border-slate-200 bg-white text-slate-700 hover:border-slate-300 dark:border-slate-800 dark:bg-slate-900 dark:text-slate-300 dark:hover:border-slate-700'
                          }`}
                        >
                          {optText}
                        </button>
                      );
                    })}
                  </div>
                </div>
              );
            })}
          </div>

          <div className="flex flex-wrap items-center justify-end gap-3 pt-2">
            <button
              type="button"
              onClick={() => setExamStarted(false)}
              disabled={submitting}
              className="rounded-xl border border-slate-300 px-4 py-2.5 text-sm font-semibold text-slate-700 transition hover:bg-slate-100 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
            >
              Bekor qilish
            </button>
            <button
              type="button"
              onClick={() => void handleSubmit()}
              disabled={submitting || answeredCount < status.questions.length}
              className="inline-flex items-center gap-2 rounded-xl bg-sky-600 px-6 py-2.5 text-sm font-semibold text-white transition hover:bg-sky-500 disabled:opacity-50"
            >
              {submitting
                ? 'Tekshirilmoqda...'
                : `Imtihonni yakunlash (${answeredCount}/${status.questions.length})`}
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
