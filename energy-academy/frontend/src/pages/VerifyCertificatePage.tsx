import React, { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import {
  Award,
  CheckCircle2,
  Download,
  ExternalLink,
  Search,
  ShieldAlert,
  ShieldCheck,
  XCircle,
} from 'lucide-react';
import {
  certificatesApi,
  PublicVerifyResponse,
  resolveCertificateImageUrl,
  resolveCertificatePdfUrl,
} from '../api/certificates';
import { extractApiError } from '../api/client';

function formatUzDate(iso?: string | null): string {
  if (!iso) return '—';
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  const dd = String(d.getDate()).padStart(2, '0');
  const mm = String(d.getMonth() + 1).padStart(2, '0');
  return `${dd}.${mm}.${d.getFullYear()}`;
}

export const VerifyCertificatePage: React.FC = () => {
  const { serial } = useParams<{ serial?: string }>();
  const navigate = useNavigate();

  const [query, setQuery] = useState(serial ?? '');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<PublicVerifyResponse | null>(null);

  const runVerify = async (serialCode: string) => {
    const clean = serialCode.trim().toUpperCase();
    if (!clean) return;
    setLoading(true);
    setError(null);
    try {
      const data = await certificatesApi.verifyCertificate(clean);
      setResult(data);
    } catch (err) {
      setResult(null);
      setError(extractApiError(err, 'Sertifikatni tekshirishda xatolik yuz berdi.'));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (serial) {
      setQuery(serial);
      void runVerify(serial);
    }
  }, [serial]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const clean = query.trim().toUpperCase();
    if (!clean) return;
    navigate(`/verify/${encodeURIComponent(clean)}`);
  };

  return (
    <div className="mx-auto max-w-3xl space-y-6 py-4">
      <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/80 sm:p-8">
        <div className="flex items-start gap-4">
          <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-sky-500/15 text-sky-600 dark:text-sky-400">
            <ShieldCheck className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">
              Sertifikat haqiqiyligini tekshirish
            </h1>
            <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
              Ish beruvchilar va tashkilotlar uchun Energy Academy UZ rasmiy sertifikat reyestri.
              Seriya raqamini kiriting (masalan:{' '}
              <span className="font-mono font-semibold text-slate-800 dark:text-slate-200">
                EA-2027-T001
              </span>
              ).
            </p>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="mt-6 flex flex-col gap-3 sm:flex-row">
          <div className="relative flex-1">
            <Search className="pointer-events-none absolute left-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Seriya raqami (EA-2027-T001)"
              className="w-full rounded-xl border border-slate-300 bg-slate-50 py-3 pl-10 pr-4 font-mono text-sm uppercase text-slate-900 outline-none focus:border-sky-500 focus:ring-2 focus:ring-sky-500/20 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
          </div>
          <button
            type="submit"
            disabled={loading || !query.trim()}
            className="inline-flex items-center justify-center gap-2 rounded-xl bg-sky-600 px-6 py-3 text-sm font-semibold text-white transition hover:bg-sky-500 disabled:opacity-50"
          >
            {loading ? 'Tekshirilmoqda...' : 'Tekshirish'}
          </button>
        </form>

        {error && (
          <div className="mt-5 rounded-2xl border border-rose-500/30 bg-rose-500/10 p-4 text-sm text-rose-700 dark:text-rose-300">
            {error}
          </div>
        )}
      </div>

      {result && result.status === 'valid' && (
        <div
          className={`rounded-3xl border p-6 shadow-md sm:p-8 ${
            result.is_master
              ? 'border-amber-500/50 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 text-white'
              : result.is_distinction
                ? 'border-amber-400/50 bg-white dark:bg-slate-900/90'
                : 'border-emerald-500/40 bg-white dark:bg-slate-900/90'
          }`}
        >
          <div className="flex flex-wrap items-center justify-between gap-3">
            <span className="inline-flex items-center gap-2 rounded-full bg-emerald-500/15 px-3.5 py-1.5 text-xs font-bold text-emerald-600 dark:text-emerald-400">
              <CheckCircle2 className="h-4 w-4" />
              RASMIY TASDIQLANGAN SERTIFIKAT
            </span>
            <span
              className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-xs font-semibold ${
                result.is_master
                  ? 'bg-amber-400/20 text-amber-300'
                  : result.is_distinction
                    ? 'bg-amber-500/15 text-amber-600 dark:text-amber-300'
                    : 'bg-sky-500/15 text-sky-600 dark:text-sky-300'
              }`}
            >
              <Award className="h-3.5 w-3.5" />
              {result.is_master
                ? 'Master Akademik Sertifikat'
                : result.is_distinction
                  ? 'Imtiyozli (Excellence)'
                  : 'Standart (Completion)'}
            </span>
          </div>

          <div className="mt-6 grid gap-3.5 sm:grid-cols-2">
            {[
              {
                label: 'Ishtirokchi',
                value: result.recipient_name,
                valueClass: result.is_master
                  ? 'text-lg font-bold text-white'
                  : 'text-lg font-bold text-slate-900 dark:text-white',
              },
              {
                label: 'Yo‘nalish / Kurs',
                value: result.course_title_uz,
                valueClass: result.is_master
                  ? 'text-lg font-bold text-white'
                  : 'text-lg font-bold text-slate-900 dark:text-white',
              },
              {
                label: 'Yakuniy natija',
                value: `${result.score_pct != null ? `${Math.round(result.score_pct)}%` : '—'}${result.is_distinction ? ' (Imtiyozli)' : ''}`,
                valueClass: result.is_master
                  ? 'text-lg font-bold text-emerald-400 tabular-nums'
                  : 'text-lg font-bold text-emerald-600 tabular-nums dark:text-emerald-400',
              },
              {
                label: 'Seriya raqami va sana',
                value: `${result.serial_number} • ${formatUzDate(result.issued_at)}`,
                valueClass: result.is_master
                  ? 'font-mono text-base font-bold text-amber-300 tabular-nums'
                  : 'font-mono text-base font-bold text-slate-900 tabular-nums dark:text-white',
              },
            ].map((field) => (
              <div
                key={field.label}
                className={`rounded-2xl border p-4 ${
                  result.is_master
                    ? 'border-amber-500/25 bg-white/5'
                    : 'border-slate-200/80 bg-slate-50/80 dark:border-slate-800 dark:bg-slate-950/60'
                }`}
              >
                <p
                  className={`text-xs font-medium uppercase tracking-wider ${
                    result.is_master ? 'text-slate-300' : 'text-slate-500 dark:text-slate-400'
                  }`}
                >
                  {field.label}
                </p>
                <p className={`mt-1 ${field.valueClass}`}>{field.value}</p>
              </div>
            ))}
          </div>

          <div
            className={`mt-6 overflow-hidden rounded-2xl border shadow-lg ${
              result.is_master
                ? 'border-amber-500/30 bg-slate-950'
                : 'border-slate-200/80 bg-slate-100/60 dark:border-slate-800 dark:bg-slate-950/60'
            }`}
          >
            <img
              src={resolveCertificateImageUrl(result.serial_number)}
              alt={`Energy Academy UZ — ${result.serial_number}`}
              className="block h-auto w-full"
              loading="eager"
            />
          </div>

          <div
            className={`mt-6 flex flex-wrap items-center justify-between gap-3 border-t pt-5 ${
              result.is_master ? 'border-slate-800' : 'border-slate-200/60 dark:border-slate-800'
            }`}
          >
            <p
              className={`text-xs ${
                result.is_master ? 'text-slate-300' : 'text-slate-500 dark:text-slate-400'
              }`}
            >
              Beruvchi tashkilot:{' '}
              <strong
                className={result.is_master ? 'text-white' : 'text-slate-700 dark:text-slate-200'}
              >
                Energy Academy UZ
              </strong>{' '}
              • Asoschi: Bekmurodov Nurmuhammad
            </p>
            <a
              href={resolveCertificatePdfUrl(result.serial_number, result.pdf_url)}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-sky-600 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-sky-500 sm:w-auto"
            >
              <Download className="h-4 w-4" />
              Rasmiy A4 PDF yuklab olish
              <ExternalLink className="h-3.5 w-3.5" />
            </a>
          </div>
        </div>
      )}

      {result && result.status === 'revoked' && (
        <div className="rounded-3xl border border-amber-500/40 bg-amber-500/10 p-6">
          <div className="flex items-start gap-3">
            <ShieldAlert className="mt-0.5 h-6 w-6 shrink-0 text-amber-500" />
            <div>
              <h2 className="text-lg font-bold text-amber-800 dark:text-amber-300">
                Sertifikat bekor qilingan ({result.serial_number})
              </h2>
              <p className="mt-1 text-sm text-amber-900/80 dark:text-amber-200/80">
                {result.revoked_reason || 'Ushbu sertifikat ma’muriyat qarori bilan bekor qilingan.'}
              </p>
            </div>
          </div>
        </div>
      )}

      {result && result.status === 'not_found' && (
        <div className="rounded-3xl border border-rose-500/40 bg-rose-500/10 p-6">
          <div className="flex items-start gap-3">
            <XCircle className="mt-0.5 h-6 w-6 shrink-0 text-rose-500" />
            <div>
              <h2 className="text-lg font-bold text-rose-800 dark:text-rose-300">
                Sertifikat topilmadi
              </h2>
              <p className="mt-1 text-sm text-rose-900/80 dark:text-rose-200/80">
                <span className="font-mono font-semibold">{result.serial_number}</span> seriya raqamiga ega rasmiy sertifikat bazada mavjud emas.
              </p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default VerifyCertificatePage;
