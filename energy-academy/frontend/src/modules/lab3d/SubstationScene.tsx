import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import type { SubstationLabParams, SubstationLabTelemetry } from './physics';

export interface SubstationSceneProps {
  params: SubstationLabParams;
  telemetry: SubstationLabTelemetry;
  selectedComponent: string | null;
  onSelectComponent: (componentId: string) => void;
}

const setCursor = (cursor: 'pointer' | 'auto') => {
  if (typeof document !== 'undefined') {
    document.body.style.cursor = cursor;
  }
};

/**
 * Lab 3: 110/10 kV Electrical Substation 3D Scene (40 MVA Power Transformer + ONAF Fans + SF6 Breaker + HV Busbars).
 */
export const SubstationScene: React.FC<SubstationSceneProps> = ({
  params,
  telemetry,
  selectedComponent,
  onSelectComponent,
}) => {
  const fanRefs = useRef<Array<THREE.Group | null>>([]);
  const breakerArmRefs = useRef<Array<THREE.Group | null>>([]);

  useFrame((_state, delta) => {
    const dt = Math.min(delta, 0.05);
    const fanSpeed = (telemetry.coolingFanRpm / 60) * 0.45;
    for (const fan of fanRefs.current) {
      if (fan && fanSpeed > 0) {
        fan.rotation.x += fanSpeed * dt;
      }
    }

    const targetAngle = params.breakerClosed ? 0 : -0.78;
    const alpha = Math.min(1, dt * 7);
    for (const arm of breakerArmRefs.current) {
      if (arm) {
        arm.rotation.z = THREE.MathUtils.lerp(arm.rotation.z, targetAngle, alpha);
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

  const tankThermalEmissive =
    !params.breakerClosed
      ? '#000000'
      : telemetry.status === 'overload'
        ? '#ef4444'
        : telemetry.status === 'warning'
          ? '#f59e0b'
          : '#0f172a';
  const tankThermalIntensity =
    !params.breakerClosed
      ? 0
      : telemetry.status === 'overload'
        ? 0.55
        : telemetry.status === 'warning'
          ? 0.3
          : 0.05;

  const breakerLedColor = params.breakerClosed ? '#10b981' : '#f43f5e';
  const busbarEmissive = params.breakerClosed ? '#06b6d4' : '#000000';
  const busbarIntensity = params.breakerClosed ? 0.45 : 0;

  return (
    <group>
      {/* Substation crushed-stone yard pad */}
      <mesh position={[0, 0.06, 0]} receiveShadow>
        <boxGeometry args={[15.0, 0.12, 10.5]} />
        <meshStandardMaterial color="#1e293b" roughness={0.92} metalness={0.08} />
      </mesh>

      {/* 1. 40 MVA 110/10 kV Oil-Immersed Power Transformer */}
      <group position={[0.2, 0.12, 0.4]} {...selectProps('power_transformer')}>
        {/* Oil containment bund */}
        <mesh position={[0, 0.14, 0]} receiveShadow>
          <boxGeometry args={[4.2, 0.28, 3.2]} />
          <meshStandardMaterial color="#334155" roughness={0.85} />
        </mesh>

        {/* Main steel transformer tank */}
        <mesh position={[0, 1.55, 0]} castShadow receiveShadow>
          <boxGeometry args={[3.2, 2.55, 2.1]} />
          <meshStandardMaterial
            color="#475569"
            metalness={0.65}
            roughness={0.38}
            emissive={selectedComponent === 'power_transformer' ? '#38bdf8' : tankThermalEmissive}
            emissiveIntensity={
              selectedComponent === 'power_transformer' ? 0.38 : tankThermalIntensity
            }
          />
        </mesh>

        {/* Oil conservator expansion drum on top */}
        <mesh position={[0, 3.35, 0.55]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.42, 0.42, 2.5, 20]} />
          <meshStandardMaterial color="#64748b" metalness={0.7} roughness={0.32} />
        </mesh>

        {/* 3x 110 kV High-Voltage Porcelain Bushings */}
        {[-1.0, 0, 1.0].map((x) => (
          <group key={`hv-${x}`} position={[x, 3.45, -0.55]}>
            <mesh castShadow>
              <cylinderGeometry args={[0.1, 0.16, 1.45, 16]} />
              <meshStandardMaterial color="#92400e" roughness={0.3} metalness={0.2} />
            </mesh>
            <mesh position={[0, 0.78, 0]}>
              <sphereGeometry args={[0.12, 12, 12]} />
              <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.2} />
            </mesh>
          </group>
        ))}

        {/* 3x 10 kV Medium-Voltage Bushings */}
        {[-0.85, 0, 0.85].map((x) => (
          <mesh key={`mv-${x}`} position={[x, 3.05, 0.92]} rotation={[0.35, 0, 0]} castShadow>
            <cylinderGeometry args={[0.07, 0.1, 0.65, 14]} />
            <meshStandardMaterial color="#b45309" roughness={0.35} metalness={0.2} />
          </mesh>
        ))}
      </group>

      {/* 2. ONAF Cooling Radiator Banks & Spinning Fans */}
      <group position={[2.45, 0.12, 0.4]} {...selectProps('cooling_radiators')}>
        {[-0.65, 0, 0.65].map((zOffset, idx) => (
          <group key={`rad-${idx}`} position={[0, 1.45, zOffset]}>
            {/* Radiator fin bank */}
            <mesh castShadow>
              <boxGeometry args={[0.68, 2.05, 0.46]} />
              <meshStandardMaterial
                color="#334155"
                metalness={0.65}
                roughness={0.4}
                emissive={highlight('cooling_radiators')}
                emissiveIntensity={highlightIntensity('cooling_radiators')}
              />
            </mesh>
            {/* ONAF Fan shroud & spinning blades */}
            <group
              position={[0.42, -0.25, 0]}
              ref={(el) => {
                fanRefs.current[idx] = el;
              }}
            >
              <mesh rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.08, 0.08, 0.1, 12]} />
                <meshStandardMaterial color="#cbd5e1" metalness={0.8} roughness={0.2} />
              </mesh>
              {[0, 1, 2].map((b) => (
                <mesh key={b} rotation={[(b * Math.PI) / 1.5, 0, 0]}>
                  <boxGeometry args={[0.04, 0.56, 0.1]} />
                  <meshStandardMaterial
                    color={params.coolingFansEnabled && params.breakerClosed ? '#38bdf8' : '#64748b'}
                    metalness={0.6}
                    roughness={0.3}
                  />
                </mesh>
              ))}
            </group>
          </group>
        ))}
      </group>

      {/* 3. 110 kV SF6 Live-Tank Circuit Breaker */}
      <group position={[-4.2, 0.12, 0.4]} {...selectProps('circuit_breaker')}>
        {/* Steel support frame */}
        <mesh position={[0, 0.75, 0]} castShadow>
          <boxGeometry args={[1.35, 1.5, 2.7]} />
          <meshStandardMaterial
            color="#334155"
            metalness={0.6}
            roughness={0.45}
            emissive={highlight('circuit_breaker')}
            emissiveIntensity={highlightIntensity('circuit_breaker')}
          />
        </mesh>

        {/* Breaker status indicator bar */}
        <mesh position={[0.7, 1.15, 0]}>
          <boxGeometry args={[0.06, 0.3, 1.6]} />
          <meshStandardMaterial
            color={breakerLedColor}
            emissive={breakerLedColor}
            emissiveIntensity={1.6}
          />
        </mesh>

        {/* 3-phase SF6 interrupter poles + animated disconnect contact arms */}
        {[-0.95, 0, 0.95].map((zPos, idx) => (
          <group key={`pole-${idx}`} position={[0, 1.5, zPos]}>
            <mesh position={[0, 0.85, 0]} castShadow>
              <cylinderGeometry args={[0.14, 0.18, 1.7, 16]} />
              <meshStandardMaterial color="#94a3b8" metalness={0.5} roughness={0.35} />
            </mesh>
            <group
              position={[0, 1.7, 0]}
              ref={(el) => {
                breakerArmRefs.current[idx] = el;
              }}
            >
              <mesh position={[0.55, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.05, 0.05, 1.15, 12]} />
                <meshStandardMaterial
                  color="#e2e8f0"
                  metalness={0.85}
                  roughness={0.2}
                  emissive={breakerLedColor}
                  emissiveIntensity={0.3}
                />
              </mesh>
            </group>
          </group>
        ))}
      </group>

      {/* 4. 110 kV HV Busbars & Gantry Portal */}
      <group position={[0, 0.12, -2.9]} {...selectProps('hv_busbars')}>
        {/* Left & Right portal towers */}
        {[-4.6, 4.6].map((xPos) => (
          <mesh key={`tower-${xPos}`} position={[xPos, 2.4, 0]} castShadow>
            <boxGeometry args={[0.35, 4.8, 0.35]} />
            <meshStandardMaterial
              color="#64748b"
              metalness={0.7}
              roughness={0.35}
              emissive={highlight('hv_busbars')}
              emissiveIntensity={highlightIntensity('hv_busbars')}
            />
          </mesh>
        ))}
        {/* Horizontal gantry cross-beam */}
        <mesh position={[0, 4.7, 0]} castShadow>
          <boxGeometry args={[9.6, 0.28, 0.35]} />
          <meshStandardMaterial color="#64748b" metalness={0.7} roughness={0.35} />
        </mesh>

        {/* 3-phase aluminum busbars */}
        {[-0.45, 0, 0.45].map((zOff, idx) => (
          <mesh
            key={`bus-${idx}`}
            position={[0, 4.15, zOff]}
            rotation={[0, 0, Math.PI / 2]}
            castShadow
          >
            <cylinderGeometry args={[0.055, 0.055, 9.0, 14]} />
            <meshStandardMaterial
              color="#cbd5e1"
              metalness={0.85}
              roughness={0.2}
              emissive={selectedComponent === 'hv_busbars' ? '#38bdf8' : busbarEmissive}
              emissiveIntensity={selectedComponent === 'hv_busbars' ? 0.6 : busbarIntensity}
            />
          </mesh>
        ))}
      </group>
    </group>
  );
};
