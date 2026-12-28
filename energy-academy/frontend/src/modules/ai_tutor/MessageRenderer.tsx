import React from 'react';

export interface MessageRendererProps {
  content: string;
}

/**
 * Parses inline `code/formula` spans and **bold** spans safely into React elements
 * without dangerouslySetInnerHTML or external Markdown dependencies.
 */
function renderInlineTokens(text: string): React.ReactNode[] {
  const tokenRegex = /(`[^`]+`|\*\*[^*]+\*\*)/g;
  const parts = text.split(tokenRegex);

  return parts.map((part, idx) => {
    if (part.startsWith('`') && part.endsWith('`') && part.length >= 2) {
      return (
        <code
          key={idx}
          className="rounded bg-slate-900/90 px-1.5 py-0.5 font-mono text-xs text-cyan-300 dark:bg-slate-950"
        >
          {part.slice(1, -1)}
        </code>
      );
    }
    if (part.startsWith('**') && part.endsWith('**') && part.length >= 4) {
      return (
        <strong key={idx} className="font-semibold text-slate-900 dark:text-white">
          {part.slice(2, -2)}
        </strong>
      );
    }
    return <React.Fragment key={idx}>{part}</React.Fragment>;
  });
}

/**
 * Zero-dependency, XSS-safe engineering message renderer supporting:
 * - `### Heading`
 * - Numbered calculation steps (`1. ...`)
 * - Bullet points (`- ...` or `• ...`)
 * - Inline `formula` spans and `**bold**` text
 */
export const MessageRenderer: React.FC<MessageRendererProps> = ({ content }) => {
  const lines = content.split(/\r?\n/);

  return (
    <div className="space-y-2 text-sm leading-relaxed text-slate-700 dark:text-slate-200">
      {lines.map((rawLine, index) => {
        const line = rawLine.trim();
        if (!line) {
          return <div key={index} className="h-1" />;
        }

        if (line.startsWith('### ')) {
          return (
            <h4
              key={index}
              className="pt-1 text-sm font-bold tracking-tight text-slate-900 dark:text-cyan-300"
            >
              {renderInlineTokens(line.slice(4))}
            </h4>
          );
        }

        const numberedMatch = line.match(/^(\d+)\.\s+(.*)$/);
        if (numberedMatch) {
          return (
            <div key={index} className="flex items-start gap-2.5 pl-0.5">
              <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-cyan-500/15 font-mono text-[11px] font-bold text-cyan-700 dark:text-cyan-300">
                {numberedMatch[1]}
              </span>
              <p className="flex-1">{renderInlineTokens(numberedMatch[2])}</p>
            </div>
          );
        }

        if (line.startsWith('- ') || line.startsWith('• ')) {
          return (
            <div key={index} className="flex items-start gap-2 pl-1">
              <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-cyan-500" />
              <p className="flex-1">{renderInlineTokens(line.slice(2))}</p>
            </div>
          );
        }

        return <p key={index}>{renderInlineTokens(line)}</p>;
      })}
    </div>
  );
};
