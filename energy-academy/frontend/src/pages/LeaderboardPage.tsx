import React, { useEffect, useState } from 'react';
import { Award, Crown, Flame, Medal, Sun, Trophy, Zap, ClipboardCheck } from 'lucide-react';
import {
  certificatesApi,
  LeaderboardEntry,
  LeaderboardResponse,
} from '../api/certificates';
import { extractApiError } from '../api/client';

type TabKey = 'overall' | 'thermal' | 'solar' | 'electrical' | 'audit';

const TABS: Array<{
  key: TabKey;
  label: string;
  icon: React.ComponentType<{ className?: string }>;
}> = [
  { key: 'overall', label: 'Umumiy reyting', icon: Trophy },
  { key: 'thermal', label: 'Issiqlik energetikasi', icon: Flame },
  { key: 'solar', label: 'Quyosh energetikasi', icon: Sun },
  { key: 'electrical', label: 'Elektr energetikasi', icon: Zap },
  { key: 'audit', label: 'Energiya auditi', icon: ClipboardCheck },
];

export const LeaderboardPage: React.FC = () => {
  const [activeTab, setActiveTab] = useState<TabKey>('overall');
  const [data, setData] = useState<LeaderboardResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;
    const load = async () => {
      setLoading(true);
      setError(null);
      try {
        const res = await certificatesApi.getLeaderboard();
        if (mounted) setData(res);
      } catch (err) {
        if (mounted) {
          setError(extractApiError(err, 'Reyting ma’lumotlarini yuklab bo‘lmadi.'));
        }
      } finally {
        if (mounted) setLoading(false);
      }
    };
    void load();
    return () => {
      mounted = false;
    };
  }, []);

  const rows: LeaderboardEntry[] = data ? data[activeTab] : [];

  return (
    <div className="mx-auto max-w-5xl space-y-6 py-4">
      <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900/80 sm:p-8">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-4">
            <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-amber-500/15 text-amber-500">
              <Trophy className="h-6 w-6" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-slate-900 dark:text-white">
                Akademiya Reytingi (Leaderboard)
              </h1>
              <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
                Yakuniy muhandislik imtihonlaridan rasmiy sertifikat olgan eng ilg‘or ishtirokchilar.
              </p>
            </div>
          </div>
        </div>

        {/* 5 Tabs */}
        <div className="mt-6 flex gap-2 overflow-x-auto pb-1 sm:flex-wrap sm:overflow-visible sm:pb-0">
          {TABS.map((tab) => {
            const Icon = tab.icon;
            const active = activeTab === tab.key;
            return (
              <button
                key={tab.key}
                type="button"
                onClick={() => setActiveTab(tab.key)}
                className={`inline-flex shrink-0 items-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition ${
                  active
                    ? 'bg-sky-600 text-white shadow-sm'
                    : 'border border-slate-200 bg-slate-50 text-slate-700 hover:bg-slate-100 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-300 dark:hover:bg-slate-800'
                }`}
              >
                <Icon className="h-4 w-4" />
                {tab.label}
              </button>
            );
          })}
        </div>
      </div>

      {loading && (
        <div className="rounded-3xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500 dark:border-slate-800 dark:bg-slate-900/70 dark:text-slate-400">
          Reyting yuklanmoqda...
        </div>
      )}

      {error && !loading && (
        <div className="rounded-3xl border border-rose-500/30 bg-rose-500/10 p-6 text-sm text-rose-700 dark:text-rose-300">
          {error}
        </div>
      )}

      {!loading && !error && rows.length === 0 && (
        <div className="rounded-3xl border border-slate-200 bg-white p-10 text-center dark:border-slate-800 dark:bg-slate-900/70">
          <Award className="mx-auto h-10 w-10 text-slate-400" />
          <h3 className="mt-3 text-base font-semibold text-slate-900 dark:text-white">
            Hozircha bu bo‘limda sertifikat sohiblari yo‘q
          </h3>
          <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
            10 ta mavzuni yakunlang va yakuniy imtihondan kamida 70% to‘plab birinchi bo‘ling!
          </p>
        </div>
      )}

      {!loading && !error && rows.length > 0 && (
        <div className="overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-sm dark:border-slate-800 dark:bg-slate-900/80">
          <div className="overflow-x-auto">
            <table className="w-full min-w-[540px] text-left text-sm">
              <thead className="border-b border-slate-200 bg-slate-50/80 text-xs uppercase tracking-wider text-slate-500 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-400">
                <tr>
                  <th className="px-5 py-3.5">O‘rin</th>
                  <th className="px-5 py-3.5">Ishtirokchi</th>
                  <th className="px-5 py-3.5">Natija</th>
                  <th className="px-5 py-3.5">Sertifikatlar</th>
                  <th className="px-5 py-3.5">Maqom</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-200/70 dark:divide-slate-800">
                {rows.map((entry) => (
                  <tr
                    key={`${activeTab}-${entry.username}-${entry.rank}`}
                    className={`transition hover:bg-slate-50/80 dark:hover:bg-slate-800/40 ${
                      entry.rank === 1 ? 'bg-amber-500/[0.04] dark:bg-amber-500/[0.05]' : ''
                    }`}
                  >
                    <td className="px-5 py-4 font-bold">
                      {entry.rank === 1 ? (
                        <span className="inline-flex h-8 w-8 items-center justify-center rounded-full bg-amber-500/20 text-amber-600 dark:text-amber-400">
                          <Crown className="h-4 w-4" />
                        </span>
                      ) : entry.rank === 2 ? (
                        <span className="inline-flex h-8 w-8 items-center justify-center rounded-full bg-slate-300/40 text-slate-600 dark:bg-slate-700/60 dark:text-slate-300">
                          <Medal className="h-4 w-4" />
                        </span>
                      ) : entry.rank === 3 ? (
                        <span className="inline-flex h-8 w-8 items-center justify-center rounded-full bg-orange-500/20 text-orange-600 dark:text-orange-400">
                          <Medal className="h-4 w-4" />
                        </span>
                      ) : (
                        <span className="px-2 font-mono text-slate-600 tabular-nums dark:text-slate-400">
                          #{entry.rank}
                        </span>
                      )}
                    </td>
                    <td className="px-5 py-4">
                      <p className="font-semibold text-slate-900 dark:text-white">
                        {entry.full_name}
                      </p>
                      <p className="font-mono text-xs text-slate-500 dark:text-slate-400">
                        @{entry.username}
                      </p>
                    </td>
                    <td className="px-5 py-4 font-mono font-bold text-emerald-600 tabular-nums dark:text-emerald-400">
                      {Math.round(entry.score_pct)}%
                    </td>
                    <td className="px-5 py-4 font-medium text-slate-700 tabular-nums dark:text-slate-300">
                      {entry.certificates_count} ta
                    </td>
                    <td className="px-5 py-4">
                      <div className="flex flex-wrap gap-1.5">
                        {entry.has_master && (
                          <span className="inline-flex items-center gap-1 rounded-full bg-amber-500/20 px-2.5 py-0.5 text-xs font-semibold text-amber-700 dark:text-amber-300">
                            <Crown className="h-3 w-3" /> Master
                          </span>
                        )}
                        {entry.is_distinction ? (
                          <span className="inline-flex items-center gap-1 rounded-full bg-sky-500/15 px-2.5 py-0.5 text-xs font-semibold text-sky-700 dark:text-sky-300">
                            Imtiyozli
                          </span>
                        ) : (
                          <span className="inline-flex items-center gap-1 rounded-full bg-slate-200/70 px-2.5 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-300">
                            Standart
                          </span>
                        )}
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};

export default LeaderboardPage;
