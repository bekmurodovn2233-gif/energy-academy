import React from 'react';
import { Box, Activity } from 'lucide-react';

interface WebGLErrorBoundaryProps {
  children: React.ReactNode;
  fallbackTitle?: string;
  fallbackMessage?: string;
  telemetryFallback?: React.ReactNode;
}

interface WebGLErrorBoundaryState {
  hasError: boolean;
}

export class WebGLErrorBoundary extends React.Component<
  WebGLErrorBoundaryProps,
  WebGLErrorBoundaryState
> {
  constructor(props: WebGLErrorBoundaryProps) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(): WebGLErrorBoundaryState {
    return { hasError: true };
  }

  render() {
    if (this.state.hasError) {
      return (
        <div
          role="alert"
          data-testid="webgl-fallback"
          className="flex h-full min-h-[320px] flex-col items-center justify-center rounded-2xl border border-cyan-500/30 bg-slate-900/90 p-6 text-center text-slate-200"
        >
          <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-cyan-500/15 text-cyan-400">
            <Box className="h-6 w-6" />
          </div>
          <h3 className="mt-4 text-base font-semibold text-white">
            {this.props.fallbackTitle ?? 'WebGL 3D Context Unavailable'}
          </h3>
          <p className="mt-1.5 max-w-md text-sm text-slate-400">
            {this.props.fallbackMessage ??
              '3D hardware acceleration is unavailable. Live 2D engineering telemetry remains active.'}
          </p>
          {this.props.telemetryFallback ? (
            <div className="mt-5 w-full max-w-lg">{this.props.telemetryFallback}</div>
          ) : (
            <div className="mt-4 inline-flex items-center gap-2 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-3 py-1 text-xs font-medium text-emerald-300">
              <Activity className="h-3.5 w-3.5" />
              <span>2D Telemetry Mode Active</span>
            </div>
          )}
        </div>
      );
    }

    return this.props.children;
  }
}
