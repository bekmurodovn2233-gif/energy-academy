import React, { useEffect, useRef, useState } from 'react';
import { Canvas } from '@react-three/fiber';
import { Grid, OrbitControls } from '@react-three/drei';
import * as THREE from 'three';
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
 * Shared Three.js / R3F viewport with bright industrial daylight studio lighting
 * (100% offline procedural PBR setup, no external HDRI CDN), soft shadows, OrbitControls,
 * architectural ground grid, camera reset, fullscreen toggle, WebGL context-loss recovery,
 * and WebGLErrorBoundary protection.
 */
export const LabCanvasShell: React.FC<LabCanvasShellProps> = ({
  children,
  resetCameraLabel,
  telemetryFallback,
  cameraPosition = [12.5, 8.2, 12.5],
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
      className={`relative w-full overflow-hidden rounded-2xl border border-slate-300/90 bg-gradient-to-b from-[#d9e7f4] to-[#c7d6e6] shadow-inner dark:border-slate-700/80 ${
        isFullscreen ? 'h-screen rounded-none' : 'h-[360px] sm:h-[450px] lg:h-[520px]'
      }`}
    >
      <div className="absolute top-3 right-3 z-10 flex items-center gap-2">
        <button
          type="button"
          onClick={handleResetCamera}
          className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300/90 bg-white/85 px-3 py-1.5 text-xs font-semibold text-slate-800 shadow-sm backdrop-blur transition-colors hover:border-cyan-500 hover:bg-white dark:border-slate-700 dark:bg-slate-900/85 dark:text-slate-100 dark:hover:border-cyan-400"
        >
          <RotateCcw className="h-3.5 w-3.5" />
          <span>{resetCameraLabel}</span>
        </button>
        <button
          type="button"
          onClick={() => void handleToggleFullscreen()}
          aria-label={isFullscreen ? 'Exit fullscreen' : 'Fullscreen'}
          className="inline-flex items-center justify-center rounded-lg border border-slate-300/90 bg-white/85 p-1.5 text-slate-800 shadow-sm backdrop-blur transition-colors hover:border-cyan-500 hover:bg-white dark:border-slate-700 dark:bg-slate-900/85 dark:text-slate-100 dark:hover:border-cyan-400"
        >
          {isFullscreen ? <Minimize2 className="h-3.5 w-3.5" /> : <Maximize2 className="h-3.5 w-3.5" />}
        </button>
      </div>

      {contextLost && (
        <div className="absolute inset-0 z-20 flex flex-col items-center justify-center gap-3 bg-slate-900/85 p-6 text-center backdrop-blur-sm">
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
          shadows="percentage"
          dpr={[1, 2]}
          gl={{
            antialias: true,
            toneMapping: THREE.ACESFilmicToneMapping,
            toneMappingExposure: 1.04,
          }}
          camera={{ position: cameraPosition, fov: 44, near: 0.2, far: 120 }}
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
          {/* Bright industrial daylight blue-gray studio atmosphere */}
          <color attach="background" args={['#dbe7f3']} />
          <fog attach="fog" args={['#dbe7f3', 32, 72]} />

          {/* Bright 3-point + hemisphere industrial studio lighting */}
          <ambientLight intensity={0.5} color="#f8fafc" />
          <hemisphereLight args={['#e0f2fe', '#94a3b8', 0.85]} />

          {/* Key sunlight with high-resolution soft shadows */}
          <directionalLight
            position={[14, 22, 12]}
            intensity={1.75}
            color="#fffdf5"
            castShadow
            shadow-mapSize-width={2048}
            shadow-mapSize-height={2048}
            shadow-camera-left={-15}
            shadow-camera-right={15}
            shadow-camera-top={15}
            shadow-camera-bottom={-15}
            shadow-camera-near={1}
            shadow-camera-far={55}
            shadow-bias={-0.0004}
            shadow-normalBias={0.025}
          />

          {/* Cool sky fill light */}
          <directionalLight position={[-14, 11, -10]} intensity={0.62} color="#bae6fd" />

          {/* Subtle industrial rim light */}
          <directionalLight position={[0, 8, -16]} intensity={0.42} color="#e2e8f0" />

          {/* Ground apron receiving soft shadows */}
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]} receiveShadow>
            <planeGeometry args={[90, 90]} />
            <meshStandardMaterial color="#cfd8e3" roughness={0.94} metalness={0.03} />
          </mesh>

          <Grid
            position={[0, -0.005, 0]}
            args={[44, 44]}
            cellSize={1}
            cellThickness={0.55}
            cellColor="#aebbc9"
            sectionSize={4}
            sectionThickness={1.0}
            sectionColor="#8596aa"
            fadeDistance={42}
            fadeStrength={1.2}
          />

          <OrbitControls
            ref={controlsRef}
            makeDefault
            enableDamping
            dampingFactor={0.06}
            maxPolarAngle={Math.PI / 2.04}
            minDistance={4.5}
            maxDistance={30}
            target={[0, 1.4, 0]}
          />

          {children}
        </Canvas>
      </WebGLErrorBoundary>
    </div>
  );
};
