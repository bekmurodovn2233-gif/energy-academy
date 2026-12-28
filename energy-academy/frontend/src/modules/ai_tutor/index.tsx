import React, { useCallback, useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Bot,
  Calculator,
  ClipboardCheck,
  Cpu,
  Flame,
  MessageSquare,
  Plus,
  Send,
  Sparkles,
  Sun,
  Trash2,
  User as UserIcon,
  Zap,
} from 'lucide-react';
import {
  aiTutorApi,
  type EngineMode,
  type TopicModule,
  type TutorConversation,
  type TutorMessage,
} from '../../api/aiTutor';
import { extractApiError } from '../../api/client';
import { AlertBanner } from '../../components/ui/AlertBanner';
import { useToast } from '../../components/ui/ToastProvider';
import { useAuth } from '../../context/AuthContext';
import { useI18n } from '../../i18n/I18nContext';
import { AI_TUTOR_I18N } from './i18n';
import { MessageRenderer } from './MessageRenderer';

interface ReplyExtras {
  formulas_used: string[];
  suggested_followups: string[];
}

const TOPICS: TopicModule[] = ['general', 'thermal', 'solar', 'electrical', 'audit'];

const TOPIC_ICONS: Record<TopicModule, React.ReactNode> = {
  general: <Sparkles className="h-3.5 w-3.5" />,
  thermal: <Flame className="h-3.5 w-3.5" />,
  solar: <Sun className="h-3.5 w-3.5" />,
  electrical: <Zap className="h-3.5 w-3.5" />,
  audit: <ClipboardCheck className="h-3.5 w-3.5" />,
};

const AiTutorPage: React.FC = () => {
  const { lang, t } = useI18n();
  const { isAuthenticated, isLoading: authLoading } = useAuth();
  const toast = useToast();
  const copy = AI_TUTOR_I18N[lang];

  const [selectedTopic, setSelectedTopic] = useState<TopicModule>('general');
  const [conversations, setConversations] = useState<TutorConversation[]>([]);
  const [activeConversationId, setActiveConversationId] = useState<string | null>(null);
  const [messages, setMessages] = useState<TutorMessage[]>([]);
  const [extrasByMessageId, setExtrasByMessageId] = useState<Record<string, ReplyExtras>>({});
  const [activeEngineMode, setActiveEngineMode] = useState<EngineMode>('deterministic');

  const [inputText, setInputText] = useState('');
  const [loadingList, setLoadingList] = useState(false);
  const [loadingConversation, setLoadingConversation] = useState(false);
  const [creatingConv, setCreatingConv] = useState(false);
  const [isSending, setIsSending] = useState(false);
  const [deletingId, setDeletingId] = useState<string | null>(null);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  const fetchConversations = useCallback(async () => {
    if (!isAuthenticated) {
      setConversations([]);
      return;
    }
    setLoadingList(true);
    setErrorMessage(null);
    try {
      const res = await aiTutorApi.listConversations({ limit: 50 });
      setConversations(res.items);
    } catch (err) {
      setErrorMessage(extractApiError(err, t.errors.generic));
    } finally {
      setLoadingList(false);
    }
  }, [isAuthenticated, t.errors.generic]);

  useEffect(() => {
    if (!authLoading && isAuthenticated) {
      void fetchConversations();
    } else if (!authLoading && !isAuthenticated) {
      setConversations([]);
      setActiveConversationId(null);
      setMessages([]);
    }
  }, [authLoading, isAuthenticated, fetchConversations]);

  const handleSelectConversation = async (conv: TutorConversation) => {
    setLoadingConversation(true);
    setErrorMessage(null);
    try {
      const detail = await aiTutorApi.getConversation(conv.id);
      setActiveConversationId(detail.id);
      setSelectedTopic(detail.topic_module);
      setMessages(detail.messages);
      const lastAssistant = [...detail.messages]
        .reverse()
        .find((m) => m.role === 'assistant' && m.engine_mode);
      if (lastAssistant?.engine_mode === 'gemini' || lastAssistant?.engine_mode === 'deterministic') {
        setActiveEngineMode(lastAssistant.engine_mode);
      }
    } catch (err) {
      setErrorMessage(extractApiError(err, t.errors.generic));
    } finally {
      setLoadingConversation(false);
    }
  };

  const handleCreateConversation = async () => {
    if (!isAuthenticated || creatingConv) return;
    setCreatingConv(true);
    setErrorMessage(null);
    try {
      const created = await aiTutorApi.createConversation({
        topic_module: selectedTopic,
      });
      setConversations((prev) => [created, ...prev]);
      setActiveConversationId(created.id);
      setMessages([]);
      toast.success(copy.toasts.conversationCreated);
    } catch (err) {
      setErrorMessage(extractApiError(err, t.errors.generic));
    } finally {
      setCreatingConv(false);
    }
  };

  const handleDeleteConversation = async (e: React.MouseEvent, conversationId: string) => {
    e.stopPropagation();
    if (deletingId) return;
    setDeletingId(conversationId);
    setErrorMessage(null);
    try {
      await aiTutorApi.deleteConversation(conversationId);
      setConversations((prev) => prev.filter((c) => c.id !== conversationId));
      if (activeConversationId === conversationId) {
        setActiveConversationId(null);
        setMessages([]);
      }
      toast.success(copy.toasts.conversationDeleted);
    } catch (err) {
      setErrorMessage(extractApiError(err, t.errors.generic));
    } finally {
      setDeletingId(null);
    }
  };

  const submitPrompt = async (promptText: string) => {
    const trimmed = promptText.trim();
    if (!trimmed || !isAuthenticated || isSending) return;

    setIsSending(true);
    setErrorMessage(null);
    try {
      const res = await aiTutorApi.sendMessage({
        conversation_id: activeConversationId,
        message: trimmed,
        lang,
        topic_module: selectedTopic,
      });

      setMessages((prev) => [...prev, res.user_message, res.assistant_message]);
      setExtrasByMessageId((prev) => ({
        ...prev,
        [res.assistant_message.id]: {
          formulas_used: res.formulas_used,
          suggested_followups: res.suggested_followups,
        },
      }));
      setActiveEngineMode(res.engine_mode);
      setInputText('');

      if (!activeConversationId) {
        setActiveConversationId(res.conversation_id);
        setConversations((prev) => {
          if (prev.some((c) => c.id === res.conversation_id)) {
            return prev;
          }
          const newConv: TutorConversation = {
            id: res.conversation_id,
            user_id: '',
            topic_module: selectedTopic,
            title: trimmed.slice(0, 80),
            created_at: res.user_message.created_at,
            updated_at: res.assistant_message.created_at,
          };
          return [newConv, ...prev];
        });
      }
    } catch (err) {
      setErrorMessage(extractApiError(err, t.errors.generic));
    } finally {
      setIsSending(false);
    }
  };

  const handleFormSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    void submitPrompt(inputText);
  };

  const handleQuickPromptClick = (prompt: string) => {
    if (!isAuthenticated) {
      setInputText(prompt);
      return;
    }
    void submitPrompt(prompt);
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      void submitPrompt(inputText);
    }
  };

  const lastAssistantMsg = [...messages].reverse().find((m) => m.role === 'assistant');
  const latestExtras = lastAssistantMsg ? extrasByMessageId[lastAssistantMsg.id] : undefined;

  return (
    <div className="space-y-6" data-testid="ai-tutor-page">
      {/* Header */}
      <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div className="flex items-start gap-3">
          <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-indigo-500 to-cyan-500 text-white shadow-lg shadow-indigo-500/20">
            <Bot className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">
              {t.modules.aiTutor.title}
            </h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">
              {t.modules.aiTutor.description}
            </p>
          </div>
        </div>

        {/* Active Engine Mode Badge */}
        <div
          data-testid="engine-mode-badge"
          title={copy.engine.modeHint}
          className={`inline-flex items-center gap-1.5 self-start rounded-full border px-3 py-1.5 text-xs font-semibold ${
            activeEngineMode === 'gemini'
              ? 'border-violet-500/30 bg-violet-500/10 text-violet-700 dark:text-violet-300'
              : 'border-cyan-500/30 bg-cyan-500/10 text-cyan-700 dark:text-cyan-300'
          }`}
        >
          {activeEngineMode === 'gemini' ? (
            <Sparkles className="h-3.5 w-3.5" />
          ) : (
            <Cpu className="h-3.5 w-3.5" />
          )}
          <span>
            {activeEngineMode === 'gemini'
              ? copy.engine.geminiLabel
              : copy.engine.deterministicLabel}
          </span>
        </div>
      </div>

      {/* Guest Auth Banner (zero 401 noise on mount) */}
      {!authLoading && !isAuthenticated && (
        <div
          data-testid="ai-tutor-auth-banner"
          className="rounded-2xl border border-cyan-500/30 bg-cyan-500/5 p-4"
        >
          <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h2 className="text-sm font-semibold text-slate-900 dark:text-white">
                {copy.auth.loginBannerTitle}
              </h2>
              <p className="mt-0.5 text-xs text-slate-600 dark:text-slate-300">
                {copy.auth.loginBannerMessage}
              </p>
            </div>
            <div className="flex shrink-0 items-center gap-2">
              <Link
                to="/login"
                className="rounded-xl bg-cyan-600 px-4 py-2 text-xs font-semibold text-white transition-colors hover:bg-cyan-500"
              >
                {copy.auth.loginCta}
              </Link>
              <Link
                to="/register"
                className="rounded-xl border border-slate-300 bg-white px-4 py-2 text-xs font-semibold text-slate-700 transition-colors hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-200"
              >
                {copy.auth.registerCta}
              </Link>
            </div>
          </div>
        </div>
      )}

      {/* Main 2-Column Workspace */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-[290px_1fr]">
        {/* Left Sidebar: Conversations */}
        <aside
          data-testid="tutor-sidebar"
          className="flex flex-col rounded-2xl border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900/70"
        >
          <div className="mb-3 flex items-center justify-between">
            <h2 className="flex items-center gap-2 text-sm font-semibold text-slate-900 dark:text-white">
              <MessageSquare className="h-4 w-4 text-cyan-500" />
              {copy.sidebar.title}
            </h2>
            <button
              type="button"
              data-testid="new-conversation-btn"
              disabled={!isAuthenticated || creatingConv}
              onClick={() => void handleCreateConversation()}
              className="inline-flex items-center gap-1 rounded-lg bg-cyan-600 px-2.5 py-1.5 text-xs font-semibold text-white transition-colors hover:bg-cyan-500 disabled:opacity-50"
            >
              <Plus className="h-3.5 w-3.5" />
              {copy.sidebar.newConversation}
            </button>
          </div>

          <div className="flex-1 space-y-1.5 overflow-y-auto lg:max-h-[540px]">
            {loadingList ? (
              <p className="py-4 text-center text-xs text-slate-500">{t.common.loading}</p>
            ) : conversations.length === 0 ? (
              <p className="py-6 text-center text-xs text-slate-500 dark:text-slate-400">
                {copy.sidebar.empty}
              </p>
            ) : (
              conversations.map((conv) => {
                const isActive = conv.id === activeConversationId;
                return (
                  <div
                    key={conv.id}
                    role="button"
                    tabIndex={0}
                    onClick={() => void handleSelectConversation(conv)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter' || e.key === ' ') {
                        e.preventDefault();
                        void handleSelectConversation(conv);
                      }
                    }}
                    data-testid={`conversation-item-${conv.id}`}
                    className={`group flex cursor-pointer items-center justify-between gap-2 rounded-xl border px-3 py-2.5 text-left transition-colors ${
                      isActive
                        ? 'border-cyan-500/60 bg-cyan-500/10 text-slate-900 dark:text-white'
                        : 'border-transparent bg-slate-50 text-slate-700 hover:border-slate-200 dark:bg-slate-950/50 dark:text-slate-300 dark:hover:border-slate-800'
                    }`}
                  >
                    <div className="min-w-0 flex-1">
                      <p className="truncate text-xs font-semibold">{conv.title}</p>
                      <span className="mt-0.5 inline-flex items-center gap-1 text-[10px] font-medium uppercase tracking-wider text-slate-500 dark:text-slate-400">
                        {copy.topics[conv.topic_module]?.shortLabel ?? conv.topic_module}
                      </span>
                    </div>
                    <button
                      type="button"
                      data-testid={`delete-conversation-${conv.id}`}
                      aria-label={copy.sidebar.deleteAriaLabel}
                      disabled={deletingId === conv.id}
                      onClick={(e) => void handleDeleteConversation(e, conv.id)}
                      className="rounded-lg p-1 text-slate-400 transition-colors hover:bg-rose-500/10 hover:text-rose-500 disabled:opacity-50"
                    >
                      <Trash2 className="h-3.5 w-3.5" />
                    </button>
                  </div>
                );
              })
            )}
          </div>
        </aside>

        {/* Right Chat Workspace */}
        <section
          data-testid="tutor-chat-area"
          className="flex flex-col rounded-2xl border border-slate-200 bg-white shadow-sm dark:border-slate-800 dark:bg-slate-900/70"
        >
          {/* Topic Module Selector */}
          <div
            data-testid="topic-selector"
            className="flex flex-wrap items-center gap-1.5 border-b border-slate-200 px-4 py-3 dark:border-slate-800"
          >
            {TOPICS.map((topic) => {
              const active = selectedTopic === topic;
              return (
                <button
                  key={topic}
                  type="button"
                  data-testid={`topic-btn-${topic}`}
                  onClick={() => setSelectedTopic(topic)}
                  className={`inline-flex items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-medium transition-colors ${
                    active
                      ? 'border-cyan-500 bg-cyan-500/15 text-cyan-700 dark:text-cyan-300'
                      : 'border-slate-200 bg-slate-50 text-slate-600 hover:border-slate-300 dark:border-slate-700 dark:bg-slate-800/60 dark:text-slate-300'
                  }`}
                >
                  {TOPIC_ICONS[topic]}
                  <span>{copy.topics[topic].shortLabel}</span>
                </button>
              );
            })}
          </div>

          {/* Message Stream */}
          <div className="flex-1 space-y-4 overflow-y-auto p-5 min-h-[380px] max-h-[560px]">
            {errorMessage && (
              <AlertBanner
                variant="error"
                message={errorMessage}
                onDismiss={() => setErrorMessage(null)}
              />
            )}

            {loadingConversation ? (
              <p className="py-10 text-center text-sm text-slate-500">{t.common.loading}</p>
            ) : messages.length === 0 ? (
              <div className="space-y-5 py-4">
                <div className="text-center">
                  <div className="mx-auto mb-3 flex h-12 w-12 items-center justify-center rounded-2xl bg-cyan-500/10 text-cyan-600 dark:text-cyan-400">
                    <Calculator className="h-6 w-6" />
                  </div>
                  <h2 className="text-lg font-bold text-slate-900 dark:text-white">
                    {copy.chat.welcomeTitle}
                  </h2>
                  <p className="mx-auto mt-1 max-w-lg text-sm text-slate-600 dark:text-slate-400">
                    {copy.chat.welcomeSubtitle}
                  </p>
                  <p className="mt-1 text-xs text-cyan-700 dark:text-cyan-400">
                    {copy.topics[selectedTopic].description}
                  </p>
                </div>

                {/* Quick Engineering Prompts */}
                <div className="space-y-2">
                  <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                    {copy.chat.quickPromptsTitle}
                  </h3>
                  <div className="grid grid-cols-1 gap-2">
                    {copy.quickPrompts[selectedTopic].map((prompt, idx) => (
                      <button
                        key={idx}
                        type="button"
                        data-testid="quick-prompt-btn"
                        disabled={isSending}
                        onClick={() => handleQuickPromptClick(prompt)}
                        className="rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2.5 text-left text-xs font-medium text-slate-700 transition-colors hover:border-cyan-500/50 hover:bg-cyan-500/5 dark:border-slate-800 dark:bg-slate-950/60 dark:text-slate-200"
                      >
                        {prompt}
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            ) : (
              <div className="space-y-4">
                {messages.map((msg) => {
                  const isUser = msg.role === 'user';
                  return (
                    <div
                      key={msg.id}
                      className={`flex gap-3 ${isUser ? 'justify-end' : 'justify-start'}`}
                    >
                      {!isUser && (
                        <div className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-cyan-500/15 text-cyan-600 dark:text-cyan-400">
                          <Bot className="h-4 w-4" />
                        </div>
                      )}
                      <div
                        className={`max-w-[85%] rounded-2xl px-4 py-3 ${
                          isUser
                            ? 'bg-gradient-to-br from-cyan-600 to-indigo-600 text-white'
                            : 'border border-slate-200 bg-slate-50 dark:border-slate-800 dark:bg-slate-950/70'
                        }`}
                      >
                        <div className="mb-1 flex items-center justify-between gap-3 text-[11px] opacity-80">
                          <span className="font-semibold">
                            {isUser ? copy.chat.youLabel : copy.chat.tutorLabel}
                          </span>
                          {!isUser && msg.engine_mode && (
                            <span className="rounded bg-slate-200/80 px-1.5 py-0.5 font-mono text-[10px] text-slate-700 dark:bg-slate-800 dark:text-cyan-300">
                              {msg.engine_mode}
                            </span>
                          )}
                        </div>
                        {isUser ? (
                          <p className="whitespace-pre-wrap text-sm">{msg.content}</p>
                        ) : (
                          <MessageRenderer content={msg.content} />
                        )}
                      </div>
                      {isUser && (
                        <div className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-indigo-500/15 text-indigo-600 dark:text-indigo-400">
                          <UserIcon className="h-4 w-4" />
                        </div>
                      )}
                    </div>
                  );
                })}

                {/* Formulas Used Panel */}
                {latestExtras && latestExtras.formulas_used.length > 0 && (
                  <div
                    data-testid="formulas-used-panel"
                    className="rounded-xl border border-cyan-500/20 bg-slate-950/90 p-3.5"
                  >
                    <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-cyan-400">
                      {copy.chat.formulasTitle}
                    </h3>
                    <div className="flex flex-wrap gap-2">
                      {latestExtras.formulas_used.map((formula, idx) => (
                        <code
                          key={idx}
                          className="rounded-lg border border-slate-800 bg-slate-900 px-2.5 py-1 font-mono text-xs text-cyan-200"
                        >
                          {formula}
                        </code>
                      ))}
                    </div>
                  </div>
                )}

                {/* Suggested Follow-ups */}
                {latestExtras && latestExtras.suggested_followups.length > 0 && (
                  <div data-testid="suggested-followups" className="space-y-2">
                    <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                      {copy.chat.followupsTitle}
                    </h3>
                    <div className="flex flex-wrap gap-2">
                      {latestExtras.suggested_followups.map((q, idx) => (
                        <button
                          key={idx}
                          type="button"
                          disabled={isSending || !isAuthenticated}
                          onClick={() => void submitPrompt(q)}
                          className="rounded-xl border border-cyan-500/30 bg-cyan-500/5 px-3 py-1.5 text-left text-xs font-medium text-cyan-800 transition-colors hover:bg-cyan-500/15 disabled:opacity-50 dark:text-cyan-300"
                        >
                          {q}
                        </button>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>

          {/* Chat Composer */}
          <form
            onSubmit={handleFormSubmit}
            className="border-t border-slate-200 p-4 dark:border-slate-800"
          >
            <div className="flex items-end gap-2">
              <textarea
                rows={2}
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                onKeyDown={handleKeyDown}
                disabled={!isAuthenticated || isSending}
                placeholder={copy.chat.inputPlaceholder}
                data-testid="tutor-message-input"
                className="flex-1 resize-none rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-cyan-500 focus:outline-none disabled:cursor-not-allowed disabled:opacity-60 dark:border-slate-700 dark:bg-slate-950 dark:text-white"
              />
              <button
                type="submit"
                disabled={!isAuthenticated || isSending || !inputText.trim()}
                data-testid="tutor-send-btn"
                className="inline-flex h-[44px] items-center gap-2 rounded-xl bg-gradient-to-r from-cyan-600 to-indigo-600 px-4 text-sm font-semibold text-white shadow-sm transition-opacity hover:opacity-95 disabled:cursor-not-allowed disabled:opacity-50"
              >
                <Send className="h-4 w-4" />
                <span>{isSending ? copy.chat.sending : copy.chat.sendButton}</span>
              </button>
            </div>
          </form>
        </section>
      </div>
    </div>
  );
};

export default AiTutorPage;
