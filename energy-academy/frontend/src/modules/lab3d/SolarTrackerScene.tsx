import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import type { SolarLabParams, SolarLabTelemetry } from './physics';

export interface SolarTrackerSceneProps {
  params: SolarLabParams;
  telemetry: SolarLabTelemetry;
  selectedComponent: string | null;
  onSelectComponent: (componentId: string) => void;
}

const setCursor = (cursor: 'pointer' | 'auto') => {
  if (typeof document !== 'undefined') {
    document.body.style.cursor = cursor;
  }
};

const ROW_Z = [-2.6, 0, 2.6];
const COL_X = [-4.2, -2.0, 0.2, 2.4];

/**
 * Lab 2: Solar PV Power Plant 3D Scene (Diurnal Sun Arc + 3x4 Single-Axis Tracker Array + Inverter).
 * Tilts smoothly toward telemetry.effectiveTiltDeg and scales illumination with effectiveIrradianceWm2.
 */
export const SolarTrackerScene: React.FC<SolarTrackerSceneProps> = ({
  params,
  telemetry,
  selectedComponent,
  onSelectComponent,
}) => {
  const trackerRefs = useRef<Array<THREE.Group | null>>([]);
  const targetTiltRad = (telemetry.effectiveTiltDeg * Math.PI) / 180;
  // Orient panel tilt east in morning, west in afternoon when tracking is enabled
  const sunDirectionSign = params.trackingEnabled && params.sunHour < 12 ? -1 : 1;

  useFrame((_state, delta) => {
    const desiredRotation = targetTiltRad * 0.85 * sunDirectionSign;
    const alpha = Math.min(1, delta * 5);
    for (const grp of trackerRefs.current) {
      if (grp) {
        grp.rotation.z = THREE.MathUtils.lerp(grp.rotation.z, desiredRotation, alpha);
      }
    }
  });

  const selectProps = (id: string) => ({
    onClick: (e: { stopPropagation: () => void }) => {
      e.stopPropagation();
      onSelectComponent(id);
    },
    onPointerOver: () => setCursor('pointer'),
    onPointerOut: () => setCursor('auto'),
  });

  const highlight = (id: string) => (selectedComponent === id ? '#38bdf8' : '#000000');
  const highlightIntensity = (id: string) => (selectedComponent === id ? 0.35 : 0);

  const irrFactor = Math.min(1, telemetry.effectiveIrradianceWm2 / 1000);
  const inverterGlow = Math.min(2.2, 0.35 + (telemetry.acPowerKw / 55) * 1.8);

  return (
    <group>
      {/* Solar farm gravel pad */}
      <mesh position={[0, 0.04, 0]} receiveShadow>
        <boxGeometry args={[15.5, 0.08, 10.0]} />
        <meshStandardMaterial color="#1e293b" roughness={0.95} metalness={0.05} />
      </mesh>

      {/* 1. Diurnal Sun Source */}
      <group position={telemetry.sunPosition} {...selectProps('sun_source')}>
        <mesh>
          <sphereGeometry args={[0.95, 24, 24]} />
          <meshStandardMaterial
            color="#fde047"
            emissive="#fbbf24"
            emissiveIntensity={selectedComponent === 'sun_source' ? 2.8 : 2.1}
          />
        </mesh>
        <pointLight
          color="#fde68a"
          intensity={1.5 + telemetry.effectiveIrradianceWm2 / 450}
          distance={36}
        />
      </group>

      {/* 2. 3x4 Single-Axis PV Tracker Array */}
      <group position={[-0.6, 0.08, 0]} {...selectProps('pv_array')}>
        {ROW_Z.map((zPos, rowIdx) =>
          COL_X.map((xPos, colIdx) => {
            const flatIdx = rowIdx * COL_X.length + colIdx;
            return (
              <group key={`${rowIdx}-${colIdx}`} position={[xPos, 0, zPos]}>
                {/* Galvanized steel pedestal */}
                <mesh position={[0, 0.65, 0]} castShadow>
                  <cylinderGeometry args={[0.08, 0.1, 1.3, 12]} />
                  <meshStandardMaterial color="#64748b" metalness={0.7} roughness={0.35} />
                </mesh>

                {/* Rotating torque-tube + PV table */}
                <group
                  position={[0, 1.32, 0]}
                  ref={(el) => {
                    trackerRefs.current[flatIdx] = el;
                  }}
                >
                  {/* Torque tube */}
                  <mesh rotation={[Math.PI / 2, 0, 0]} castShadow>
                    <cylinderGeometry args={[0.05, 0.05, 1.85, 10]} />
                    <meshStandardMaterial color="#94a3b8" metalness={0.75} roughness={0.3} />
                  </mesh>
                  {/* Aluminum module frame */}
                  <mesh position={[0, 0.08, 0]} castShadow receiveShadow>
                    <boxGeometry args={[1.65, 0.06, 1.9]} />
                    <meshStandardMaterial
                      color="#cbd5e1"
                      metalness={0.75}
                      roughness={0.25}
                      emissive={highlight('pv_array')}
                      emissiveIntensity={highlightIntensity('pv_array')}
                    />
                  </mesh>
                  {/* Monocrystalline silicon PV cell surface */}
                  <mesh position={[0, 0.12, 0]}>
                    <boxGeometry args={[1.55, 0.02, 1.8]} />
                    <meshStandardMaterial
                      color="#1e3a8a"
                      metalness={0.8}
                      roughness={0.18}
                      emissive="#1d4ed8"
                      emissiveIntensity={0.08 + irrFactor * 0.35}
                    />
                  </mesh>
                </group>
              </group>
            );
          })
        )}
      </group>

      {/* 3. Central Grid-Tie Inverter Station */}
      <group position={[5.4, 0.08, 1.2]} {...selectProps('inverter')}>
        {/* Concrete equipment skid */}
        <mesh position={[0, 0.12, 0]} receiveShadow>
          <boxGeometry args={[2.2, 0.24, 2.4]} />
          <meshStandardMaterial color="#334155" roughness={0.85} />
        </mesh>
        {/* Main inverter cabinet */}
        <mesh position={[0, 1.15, 0]} castShadow receiveShadow>
          <boxGeometry args={[1.5, 1.85, 1.6]} />
          <meshStandardMaterial
            color="#475569"
            metalness={0.6}
            roughness={0.35}
            emissive={highlight('inverter')}
            emissiveIntensity={highlightIntensity('inverter')}
          />
        </mesh>
        {/* DC combiner box */}
        <mesh position={[-0.85, 0.95, 0]} castShadow>
          <boxGeometry args={[0.28, 0.75, 0.65]} />
          <meshStandardMaterial color="#64748b" metalness={0.65} roughness={0.35} />
        </mesh>
        {/* Live AC output LED bar */}
        <mesh position={[0, 1.65, 0.82]}>
          <boxGeometry args={[0.95, 0.14, 0.04]} />
          <meshStandardMaterial
            color="#10b981"
            emissive="#10b981"
            emissiveIntensity={inverterGlow}
          />
        </mesh>
      </group>
    </group>
  );
};
