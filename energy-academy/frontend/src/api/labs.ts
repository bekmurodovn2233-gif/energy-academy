import { apiClient } from './client';

export type LabType = 'thermal_turbine' | 'solar_tracker' | 'substation_110kv';

export interface LabSessionCreatePayload {
  lab_type: LabType;
  name?: string;
  title?: string;
  notes?: string;
  parameters: Record<string, unknown>;
  telemetry: Record<string, unknown>;
  metrics?: Record<string, unknown>;
}

export interface LabSession {
  id: string;
  user_id: string;
  lab_type: LabType;
  name?: string | null;
  title: string | null;
  notes: string | null;
  parameters: Record<string, unknown>;
  metrics: Record<string, unknown>;
  telemetry: Record<string, unknown>;
  created_at: string;
}

export interface LabSessionListResponse {
  items: LabSession[];
  total: number;
  limit: number;
  offset: number;
}

export const labsApi = {
  async listSessions(params?: {
    lab_type?: LabType;
    limit?: number;
    offset?: number;
  }): Promise<LabSessionListResponse> {
    const response = await apiClient.get<LabSessionListResponse>('/labs/sessions', { params });
    return response.data;
  },

  async createSession(payload: LabSessionCreatePayload): Promise<LabSession> {
    const response = await apiClient.post<LabSession>('/labs/sessions', payload);
    return response.data;
  },

  async getSession(sessionId: string): Promise<LabSession> {
    const response = await apiClient.get<LabSession>(`/labs/sessions/${sessionId}`);
    return response.data;
  },

  async deleteSession(sessionId: string): Promise<void> {
    await apiClient.delete(`/labs/sessions/${sessionId}`);
  },
};
