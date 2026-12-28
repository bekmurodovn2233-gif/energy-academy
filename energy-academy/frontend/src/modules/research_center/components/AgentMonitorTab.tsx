import React, { useCallback, useEffect, useState } from 'react';
import {
  Activity,
  Check,
  Clock,
  Cpu,
  Loader2,
  RefreshCw,
  ShieldAlert,
  X,
} from 'lucide-react';
import { extractApiError } from '../../../api/client';
import {
  researchApi,
  type AgentActivityListResponse,
  type ApprovalItem,
  type ApprovalStatus,
} from '../../../api/research';
import { AlertBanner } from '../../../components/ui/AlertBanner';
import { KpiCard } from '../../../components/ui/KpiCard';
import { useToast } from '../../../components/ui/ToastProvider';
import { getStatusBadgeClass, type ResearchCenterCopy } from '../i18n';

export interface AgentMonitorTabProps {
  copy: ResearchCenterCopy;
  isAuthenticated: boolean;
  isAdmin: boolean;
}

export const AgentMonitorTab: React.FC<AgentMonitorTabProps> = ({
  copy,
  isAuthenticated,
  isAdmin,
}) => {
  const m = copy.monitorTab;
  const toast = useToast();
  const [activity, setActivity] = useState<AgentActivityListResponse | null>(null);
  const [approvals, setApprovals] = useState<ApprovalItem[]>([]);
  const [agentFilter, setAgentFilter] = useState('');
  const [statusFilter, setStatusFilter] = useState('');
  const [approvalStatusFilter, setApprovalStatusFilter] = useState<ApprovalStatus | ''>('');
  const [autoRefresh, setAutoRefresh] = useState(false);
  const [notesById, setNotesById] = useState<Record<string, string>>({});
  const [submittingId, setSubmittingId] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadData = useCallback(async () => {
    if (!isAuthenticated) return;
    setLoading(true);
    setError(null);
    try {
      const [actRes, appRes] = await Promise.all([
        researchApi.getMonitorActivity({
          limit: 50,
          offset: 0,
          agent_name: agentFilter.trim() || undefined,
          status: statusFilter || undefined,
        }),
        researchApi.listApprovals({
          limit: 30,
          offset: 0,
          status: approvalStatusFilter || undefined,
        }),
      ]);
      setActivity(actRes);
      setApprovals(appRes.items);
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setLoading(false);
    }
  }, [isAuthenticated, agentFilter, statusFilter, approvalStatusFilter, copy.common.errorFallback]);

  useEffect(() => {
    void loadData();
  }, [loadData]);

  useEffect(() => {
    if (!autoRefresh || !isAuthenticated) return;
    const timer = window.setInterval(() => {
      void loadData();
    }, 10_000);
    return () => window.clearInterval(timer);
  }, [autoRefresh, isAuthenticated, loadData]);

  const handleDecision = async (approvalId: string, decision: 'approved' | 'rejected') => {
    if (!isAdmin) return;
    setSubmittingId(approvalId);
    setError(null);
    try {
      const updated = await researchApi.decideApproval(approvalId, {
        decision,
        notes: notesById[approvalId]?.trim() || null,
      });
      setApprovals((prev) => prev.map((item) => (item.id === updated.id ? updated : item)));
      toast.success(m.decisionSuccess);
      void loadData();
    } catch (err) {
      setError(extractApiError(err, copy.common.errorFallback));
    } finally {
      setSubmittingId(null);
    }
  };

  return (
    <div className="space-y-5" data-testid="tab-panel-monitor">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-bold text-slate-900 dark:text-white">{m.title}</h2>
          <p className="text-sm text-slate-600 dark:text-slate-400">{m.subtitle}</p>
        </div>
        <div className="flex items-center gap-3">
          <label className="inline-flex items-center gap-1.5 text-xs text-slate-700 dark:text-slate-300">
            <input
              type="checkbox"
              checked={autoRefresh}
              onChange={(e) => setAutoRefresh(e.target.checked)}
              className="rounded border-slate-300 text-amber-500 focus:ring-amber-500"
            />
            <span>{m.autoRefreshLabel}</span>
          </label>
          <button
            type="button"
            onClick={() => void loadData()}
            disabled={loading || !isAuthenticated}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:opacity-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200"
          >
            <RefreshCw className={`h-3.5 w-3.5 ${loading ? 'animate-spin' : ''}`} />
            <span>{m.refreshBtn}</span>
          </button>
        </div>
      </div>

      {error && <AlertBanner variant="error" message={error} onDismiss={() => setError(null)} />}

      {/* KPI Row */}
      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <KpiCard
          label={m.kpiTotalLogs}
          value={activity?.total ?? 0}
          icon={<Activity className="h-5 w-5" />}
          accent="cyan"
        />
        <KpiCard
          label={m.kpiActiveJobs}
          value={activity?.active_jobs.length ?? 0}
          icon={<Cpu className="h-5 w-5" />}
          accent="amber"
        />
        <KpiCard
          label={m.kpiPendingApprovals}
          value={activity?.pending_approvals_count ?? 0}
          icon={<ShieldAlert className="h-5 w-5" />}
          accent="rose"
        />
        <KpiCard
          label={m.kpiProviders}
          value={activity?.rate_limits.length ?? 0}
          icon={<Clock className="h-5 w-5" />}
          accent="emerald"
        />
      </div>

      {/* Active Jobs */}
      <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
        <h3 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
          {m.activeJobsTitle}
        </h3>
        {!activity || activity.active_jobs.length === 0 ? (
          <p className="text-xs text-slate-500 dark:text-slate-400">{m.noActiveJobs}</p>
        ) : (
          <div className="space-y-3">
            {activity.active_jobs.map((job) => {
              const pct = Math.min(
                100,
                Math.round((job.current_step / Math.max(1, job.total_steps)) * 100)
              );
              return (
                <div
                  key={job.id}
                  className="rounded-lg border border-slate-200 bg-slate-50 p-3 text-xs dark:border-slate-800 dark:bg-slate-950/60"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-semibold text-slate-900 dark:text-white">{job.query}</span>
                    <span
                      className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${getStatusBadgeClass(
                        job.status
                      )}`}
                    >
                      {job.status} · {job.current_step}/{job.total_steps}
                    </span>
                  </div>
                  <div className="mt-2 h-2 w-full overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800">
                    <div
                      className="h-full rounded-full bg-amber-500 transition-all"
                      style={{ width: `${pct}%` }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>

      {/* HITL Approval Queue */}
      <div
        className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900"
        data-testid="hitl-approvals-section"
      >
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap items-center gap-2">
            <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              {m.approvalsTitle}
            </h3>
            {!isAdmin && (
              <span
                data-testid="hitl-readonly-badge"
                className="rounded-full border border-amber-500/30 bg-amber-500/10 px-2.5 py-0.5 text-[11px] font-medium text-amber-700 dark:text-amber-300"
              >
                {m.adminOnlyBadge}
              </span>
            )}
          </div>
          <select
            value={approvalStatusFilter}
            onChange={(e) => setApprovalStatusFilter(e.target.value as ApprovalStatus | '')}
            className="rounded-lg border border-slate-300 bg-white px-2.5 py-1 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
          >
            <option value="">{m.allStatuses}</option>
            <option value="pending">pending</option>
            <option value="approved">approved</option>
            <option value="rejected">rejected</option>
          </select>
        </div>

        {approvals.length === 0 ? (
          <p className="text-xs text-slate-500 dark:text-slate-400">{m.noApprovals}</p>
        ) : (
          <div className="space-y-3">
            {approvals.map((item) => (
              <div
                key={item.id}
                className="rounded-lg border border-slate-200 bg-slate-50/70 p-3 text-xs dark:border-slate-800 dark:bg-slate-950/60"
              >
                <div className="flex flex-wrap items-start justify-between gap-2">
                  <div>
                    <p className="font-semibold text-slate-900 dark:text-white">
                      {item.document_title || item.document_id}
                    </p>
                    <p className="mt-0.5 text-slate-600 dark:text-slate-300">{item.reason}</p>
                    {item.review_note && (
                      <p className="mt-1 italic text-slate-500 dark:text-slate-400">
                        Note: {item.review_note}
                      </p>
                    )}
                  </div>
                  <div className="flex items-center gap-1.5">
                    <span className="rounded bg-slate-200 px-2 py-0.5 font-mono text-[11px] text-slate-700 dark:bg-slate-800 dark:text-slate-300">
                      {item.action_type}
                    </span>
                    <span
                      className={`rounded-full border px-2 py-0.5 text-[11px] font-medium ${getStatusBadgeClass(
                        item.status
                      )}`}
                    >
                      {item.status}
                    </span>
                  </div>
                </div>

                {isAdmin && item.status === 'pending' && (
                  <div className="mt-3 flex flex-col gap-2 border-t border-slate-200 pt-2.5 dark:border-slate-800 sm:flex-row">
                    <input
                      type="text"
                      value={notesById[item.id] ?? ''}
                      onChange={(e) =>
                        setNotesById((prev) => ({ ...prev, [item.id]: e.target.value }))
                      }
                      placeholder={m.notesPlaceholder}
                      className="flex-1 rounded-lg border border-slate-300 bg-white px-2.5 py-1.5 text-xs dark:border-slate-700 dark:bg-slate-900 dark:text-white"
                    />
                    <div className="flex items-center gap-2">
                      <button
                        type="button"
                        disabled={submittingId === item.id}
                        onClick={() => void handleDecision(item.id, 'approved')}
                        className="inline-flex items-center gap-1 rounded-lg bg-emerald-600 px-3 py-1.5 font-semibold text-white hover:bg-emerald-500 disabled:opacity-50"
                      >
                        {submittingId === item.id ? (
                          <Loader2 className="h-3.5 w-3.5 animate-spin" />
                        ) : (
                          <Check className="h-3.5 w-3.5" />
                        )}
                        <span>{m.approveBtn}</span>
                      </button>
                      <button
                        type="button"
                        disabled={submittingId === item.id}
                        onClick={() => void handleDecision(item.id, 'rejected')}
                        className="inline-flex items-center gap-1 rounded-lg bg-rose-600 px-3 py-1.5 font-semibold text-white hover:bg-rose-500 disabled:opacity-50"
                      >
                        <X className="h-3.5 w-3.5" />
                        <span>{m.rejectBtn}</span>
                      </button>
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Provider Rate Limits */}
      <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
        <h3 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
          {m.rateLimitsTitle}
        </h3>
        {!activity || activity.rate_limits.length === 0 ? (
          <p className="text-xs text-slate-500 dark:text-slate-400">{m.noRateLimits}</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead>
                <tr className="border-b border-slate-200 text-slate-500 dark:border-slate-800 dark:text-slate-400">
                  <th className="pb-2 pr-3">Provider</th>
                  <th className="pb-2 pr-3">Requests</th>
                  <th className="pb-2 pr-3">429 Hits</th>
                  <th className="pb-2 pr-3">Status</th>
                  <th className="pb-2">Latency</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {activity.rate_limits.map((rl) => (
                  <tr key={rl.provider}>
                    <td className="py-2 pr-3 font-semibold text-slate-900 dark:text-white">
                      {rl.provider}
                    </td>
                    <td className="py-2 pr-3 font-mono">{rl.requests_made}</td>
                    <td className="py-2 pr-3 font-mono text-rose-600 dark:text-rose-400">
                      {rl.rate_limit_hits}
                    </td>
                    <td className="py-2 pr-3">
                      <span
                        className={`rounded-full border px-2 py-0.5 text-[11px] ${getStatusBadgeClass(
                          rl.last_status
                        )}`}
                      >
                        {rl.last_status}
                      </span>
                    </td>
                    <td className="py-2 font-mono">{rl.last_latency_ms} ms</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* Agent Activity Logs */}
      <div className="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
            {m.logsTitle}
          </h3>
          <div className="flex flex-wrap items-center gap-2">
            <input
              type="text"
              value={agentFilter}
              onChange={(e) => setAgentFilter(e.target.value)}
              placeholder={m.agentFilterPlaceholder}
              className="rounded-lg border border-slate-300 bg-white px-2.5 py-1 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            />
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="rounded-lg border border-slate-300 bg-white px-2.5 py-1 text-xs dark:border-slate-700 dark:bg-slate-950 dark:text-white"
            >
              <option value="">{m.allStatuses}</option>
              <option value="completed">completed</option>
              <option value="running">running</option>
              <option value="failed">failed</option>
            </select>
          </div>
        </div>

        {!activity || activity.items.length === 0 ? (
          <p className="text-xs text-slate-500 dark:text-slate-400">{m.noLogs}</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead>
                <tr className="border-b border-slate-200 text-slate-500 dark:border-slate-800 dark:text-slate-400">
                  <th className="pb-2 pr-3">Agent</th>
                  <th className="pb-2 pr-3">Step</th>
                  <th className="pb-2 pr-3">Action</th>
                  <th className="pb-2 pr-3">Status</th>
                  <th className="pb-2 pr-3">Duration</th>
                  <th className="pb-2">Time</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {activity.items.map((log) => (
                  <tr key={log.id}>
                    <td className="py-2 pr-3 font-semibold text-slate-900 dark:text-white">
                      {log.agent_name}
                    </td>
                    <td className="py-2 pr-3 font-mono">{log.step_number ?? '—'}</td>
                    <td className="py-2 pr-3 text-slate-700 dark:text-slate-300">
                      {log.action}
                      {log.error_message && (
                        <span className="ml-2 text-rose-500">({log.error_message})</span>
                      )}
                    </td>
                    <td className="py-2 pr-3">
                      <span
                        className={`rounded-full border px-2 py-0.5 text-[11px] ${getStatusBadgeClass(
                          log.status
                        )}`}
                      >
                        {log.status}
                      </span>
                    </td>
                    <td className="py-2 pr-3 font-mono">{log.duration_ms} ms</td>
                    <td className="py-2 font-mono text-[11px] text-slate-500">
                      {new Date(log.created_at).toLocaleTimeString()}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};
