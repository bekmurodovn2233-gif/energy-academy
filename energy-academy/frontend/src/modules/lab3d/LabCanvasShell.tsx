import React, { useEffect, useRef, useState } from 'react';
import { Canvas } from '@react-three/fiber';
import { Grid, OrbitControls } from '@react-three/drei';
import { Maximize2, Minimize2, RotateCcw } from 'lucide-react';
import type { ComponentRef } from 'react';
import { WebGLErrorBoundary } from '../../components/ui/WebGLErrorBoundary';
import { useI18n } from '../../i18n/I18nContext';

export interface LabCanvasShellProps {
  children: React.ReactNode;
  resetCameraLabel: string;
  telemetryFallback?: React.ReactNode;
  cameraPosition?: [number, number, number];
}

/**
 * Shared Three.js / R3F viewport with 100% offline procedural lighting (no CDN HDRIs),
 * OrbitControls, ground grid, camera reset, fullscreen toggle, WebGL context-loss recovery,
 * and WebGLErrorBoundary protection.
 */
export const LabCanvasShell: React.FC<LabCanvasShellProps> = ({
  children,
  resetCameraLabel,
  telemetryFallback,
  cameraPosition = [11, 7.5, 11],
}) => {
  const { t } = useI18n();
  const containerRef = useRef<HTMLDivElement>(null);
  const controlsRef = useRef<ComponentRef<typeof OrbitControls>>(null);
  const [canvasKey, setCanvasKey] = useState(0);
  const [contextLost, setContextLost] = useState(false);
  const [isFullscreen, setIsFullscreen] = useState(false);

  useEffect(() => {
    const onFullscreenChange = () => {
      setIsFullscreen(document.fullscreenElement === containerRef.current);
    };
    document.addEventListener('fullscreenchange', onFullscreenChange);
    return () => {
      document.removeEventListener('fullscreenchange', onFullscreenChange);
      document.body.style.cursor = 'auto';
    };
  }, []);

  const handleResetCamera = () => {
    if (controlsRef.current && typeof controlsRef.current.reset === 'function') {
      controlsRef.current.reset();
    } else {
      setCanvasKey((k) => k + 1);
    }
  };

  const handleToggleFullscreen = async () => {
    const el = containerRef.current;
    if (!el) return;
    try {
      if (document.fullscreenElement === el) {
        await document.exitFullscreen();
      } else if (typeof el.requestFullscreen === 'function') {
        await el.requestFullscreen();
      }
    } catch {
      // Ignore browser fullscreen permission errors
    }
  };

  return (
    <div
      ref={containerRef}
      className={`relative w-full overflow-hidden rounded-2xl border border-slate-800 bg-slate-950 shadow-inner ${
        isFullscreen ? 'h-screen rounded-none' : 'h-[340px] sm:h-[440px] lg:h-[500px]'
      }`}
    >
      <div className="absolute top-3 right-3 z-10 flex items-center gap-2">
        <button
          type="button"
          onClick={handleResetCamera}
          className="inline-flex items-center gap-1.5 rounded-lg border border-slate-700 bg-slate-900/90 px-3 py-1.5 text-xs font-medium text-slate-200 backdrop-blur transition-colors hover:border-cyan-500/60 hover:text-white"
        >
          <RotateCcw className="h-3.5 w-3.5" />
          <span>{resetCameraLabel}</span>
        </button>
        <button
          type="button"
          onClick={() => void handleToggleFullscreen()}
          aria-label={isFullscreen ? 'Exit fullscreen' : 'Fullscreen'}
          className="inline-flex items-center justify-center rounded-lg border border-slate-700 bg-slate-900/90 p-1.5 text-slate-200 backdrop-blur transition-colors hover:border-cyan-500/60 hover:text-white"
        >
          {isFullscreen ? <Minimize2 className="h-3.5 w-3.5" /> : <Maximize2 className="h-3.5 w-3.5" />}
        </button>
      </div>

      {contextLost && (
        <div className="absolute inset-0 z-20 flex flex-col items-center justify-center gap-3 bg-slate-950/90 p-6 text-center backdrop-blur-sm">
          <p className="text-sm font-semibold text-amber-400">{t.errors.webglTitle}</p>
          <button
            type="button"
            onClick={() => {
              setContextLost(false);
              setCanvasKey((k) => k + 1);
            }}
            className="rounded-lg bg-amber-500 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-amber-400"
          >
            {t.common.retry}
          </button>
        </div>
      )}

      <WebGLErrorBoundary
        fallbackTitle={t.errors.webglTitle}
        fallbackMessage={t.errors.webglMessage}
        telemetryFallback={telemetryFallback}
      >
        <Canvas
          key={canvasKey}
          shadows
          dpr={[1, 2]}
          camera={{ position: cameraPosition, fov: 45 }}
          onCreated={({ gl }) => {
            const dom = gl.domElement;
            const handleLost = (event: Event) => {
              event.preventDefault();
              setContextLost(true);
            };
            const handleRestored = () => {
              setContextLost(false);
            };
            dom.addEventListener('webglcontextlost', handleLost, false);
            dom.addEventListener('webglcontextrestored', handleRestored, false);
          }}
        >
          <color attach="background" args={['#090e1a']} />
          <fog attach="fog" args={['#090e1a', 26, 55]} />

          {/* 100% offline procedural studio & industrial lighting */}
          <ambientLight intensity={0.45} />
          <hemisphereLight args={['#bae6fd', '#1e293b', 0.65]} />
          <directionalLight
            position={[12, 18, 10]}
            intensity={1.25}
            castShadow
            shadow-mapSize-width={1024}
            shadow-mapSize-height={1024}
          />
          <pointLight position={[-8, 6, -6]} intensity={0.55} color="#38bdf8" />

          <Grid
            position={[0, -0.01, 0]}
            args={[32, 32]}
            cellSize={1}
            cellThickness={0.5}
            cellColor="#1e293b"
            sectionSize={4}
            sectionThickness={1}
            sectionColor="#334155"
            fadeDistance={34}
            fadeStrength={1}
          />

          <OrbitControls
            ref={controlsRef}
            makeDefault
            enableDamping
            maxPolarAngle={Math.PI / 2.05}
            minDistance={4}
            maxDistance={28}
          />

          {children}
        </Canvas>
      </WebGLErrorBoundary>
    </div>
  );
};
