import type { Language } from '../i18n/types';
import { apiClient } from './client';

export type TopicModule = 'thermal' | 'solar' | 'electrical' | 'audit' | 'general';
export type EngineMode = 'gemini' | 'deterministic';

export interface TutorMessage {
  id: string;
  conversation_id: string;
  role: 'user' | 'assistant';
  content: string;
  engine_mode: string | null;
  created_at: string;
}

export interface TutorConversation {
  id: string;
  user_id: string;
  topic_module: TopicModule;
  title: string;
  created_at: string;
  updated_at: string;
}

export interface TutorConversationDetail extends TutorConversation {
  messages: TutorMessage[];
}

export interface TutorConversationListResponse {
  items: TutorConversation[];
  total: number;
  limit: number;
  offset: number;
}

export interface TutorChatPayload {
  conversation_id?: string | null;
  message: string;
  lang: Language;
  topic_module: TopicModule;
  title?: string;
}

export interface TutorChatResponse {
  conversation_id: string;
  reply?: string;
  user_message: TutorMessage;
  assistant_message: TutorMessage;
  engine_mode: EngineMode;
  formulas_used: string[];
  suggested_followups: string[];
}

export const aiTutorApi = {
  async listConversations(params?: {
    topic_module?: TopicModule;
    limit?: number;
    offset?: number;
  }): Promise<TutorConversationListResponse> {
    const response = await apiClient.get<TutorConversationListResponse>(
      '/ai-tutor/conversations',
      { params }
    );
    return response.data;
  },

  async createConversation(payload: {
    topic_module: TopicModule;
    title?: string;
  }): Promise<TutorConversation> {
    const response = await apiClient.post<TutorConversation>('/ai-tutor/conversations', payload);
    return response.data;
  },

  async getConversation(conversationId: string): Promise<TutorConversationDetail> {
    const response = await apiClient.get<TutorConversationDetail>(
      `/ai-tutor/conversations/${conversationId}`
    );
    return response.data;
  },

  async deleteConversation(conversationId: string): Promise<void> {
    await apiClient.delete(`/ai-tutor/conversations/${conversationId}`);
  },

  async sendMessage(payload: TutorChatPayload): Promise<TutorChatResponse> {
    const response = await apiClient.post<TutorChatResponse>('/ai-tutor/chat', payload);
    return response.data;
  },
};
