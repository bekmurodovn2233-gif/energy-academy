import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import type * as THREE from 'three';
import type { ThermalLabTelemetry } from './physics';

export interface ThermalTurbineSceneProps {
  telemetry: ThermalLabTelemetry;
  selectedComponent: string | null;
  onSelectComponent: (componentId: string) => void;
}

const setCursor = (cursor: 'pointer' | 'auto') => {
  if (typeof document !== 'undefined') {
    document.body.style.cursor = cursor;
  }
};

/**
 * Lab 1: Thermal Power Plant 3D Scene (Boiler + HP/IP/LP Steam Turbine + Generator + Condenser).
 * Uses pure Three.js primitives and live physics-driven animation & thermal glow.
 */
export const ThermalTurbineScene: React.FC<ThermalTurbineSceneProps> = ({
  telemetry,
  selectedComponent,
  onSelectComponent,
}) => {
  const rotorRef = useRef<THREE.Group>(null);
  const glow = telemetry.thermalGlowIntensity;

  useFrame((_state, delta) => {
    if (rotorRef.current) {
      // Visually legible angular velocity proportional to turbine RPM
      const radPerSec = (telemetry.turbineRpm / 60) * 0.22;
      rotorRef.current.rotation.x += radPerSec * Math.min(delta, 0.05);
    }
  });

  const boilerEmissive = glow > 0.72 ? '#ef4444' : '#f97316';
  const statusLedColor =
    telemetry.status === 'critical'
      ? '#f43f5e'
      : telemetry.status === 'warning'
        ? '#f59e0b'
        : '#10b981';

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

  return (
    <group>
      {/* Concrete turbine hall foundation pad */}
      <mesh position={[0, 0.08, 0.3]} receiveShadow>
        <boxGeometry args={[14.5, 0.16, 8.2]} />
        <meshStandardMaterial color="#1e293b" roughness={0.9} metalness={0.1} />
      </mesh>

      {/* 1. Steam Boiler & Combustion Furnace */}
      <group position={[-4.6, 0.16, 0]} {...selectProps('boiler')}>
        {/* Main refractory furnace housing */}
        <mesh position={[0, 2.2, 0]} castShadow receiveShadow>
          <boxGeometry args={[2.8, 4.4, 2.8]} />
          <meshStandardMaterial
            color="#334155"
            metalness={0.55}
            roughness={0.45}
            emissive={highlight('boiler')}
            emissiveIntensity={highlightIntensity('boiler')}
          />
        </mesh>

        {/* Glowing combustion viewport scaled by thermalGlowIntensity */}
        <mesh position={[0, 1.4, 1.42]}>
          <boxGeometry args={[1.6, 1.3, 0.08]} />
          <meshStandardMaterial
            color="#fb923c"
            emissive={boilerEmissive}
            emissiveIntensity={0.45 + glow * 2.4}
            roughness={0.25}
          />
        </mesh>
        <pointLight
          position={[0, 1.5, 2.0]}
          color={boilerEmissive}
          intensity={0.5 + glow * 3.0}
          distance={7}
        />

        {/* Upper steam drum */}
        <mesh position={[0, 4.75, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.62, 0.62, 2.7, 24]} />
          <meshStandardMaterial
            color="#475569"
            metalness={0.7}
            roughness={0.3}
            emissive={highlight('boiler')}
            emissiveIntensity={highlightIntensity('boiler')}
          />
        </mesh>

        {/* Flue gas exhaust stack */}
        <mesh position={[-0.95, 5.9, -0.75]} castShadow>
          <cylinderGeometry args={[0.32, 0.42, 3.0, 20]} />
          <meshStandardMaterial color="#64748b" metalness={0.6} roughness={0.4} />
        </mesh>
      </group>

      {/* Main Superheated Steam Header Pipe (Boiler -> Turbine) */}
      <group>
        <mesh position={[-2.4, 4.4, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.18, 0.18, 4.6, 16]} />
          <meshStandardMaterial
            color="#94a3b8"
            metalness={0.75}
            roughness={0.28}
            emissive="#f97316"
            emissiveIntensity={0.1 + glow * 0.45}
          />
        </mesh>
        <mesh position={[-0.25, 3.15, 0]} castShadow>
          <cylinderGeometry args={[0.18, 0.18, 2.65, 16]} />
          <meshStandardMaterial
            color="#94a3b8"
            metalness={0.75}
            roughness={0.28}
            emissive="#f97316"
            emissiveIntensity={0.1 + glow * 0.45}
          />
        </mesh>
      </group>

      {/* 2. Multi-Stage Steam Turbine (HP / IP / LP) */}
      <group position={[0.1, 1.55, 0]} {...selectProps('steam_turbine')}>
        {/* Support pedestals */}
        <mesh position={[-1.5, -0.9, 0]} castShadow>
          <boxGeometry args={[0.6, 1.1, 1.8]} />
          <meshStandardMaterial color="#334155" metalness={0.5} roughness={0.5} />
        </mesh>
        <mesh position={[1.5, -0.9, 0]} castShadow>
          <boxGeometry args={[0.6, 1.1, 1.8]} />
          <meshStandardMaterial color="#334155" metalness={0.5} roughness={0.5} />
        </mesh>

        {/* Semi-transparent cutaway casing ribs */}
        <mesh position={[-0.95, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.78, 0.62, 1.15, 24]} />
          <meshStandardMaterial
            color="#64748b"
            metalness={0.7}
            roughness={0.3}
            transparent
            opacity={0.42}
            emissive={highlight('steam_turbine')}
            emissiveIntensity={highlightIntensity('steam_turbine')}
          />
        </mesh>
        <mesh position={[0.55, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[1.08, 0.8, 1.75, 24]} />
          <meshStandardMaterial
            color="#475569"
            metalness={0.7}
            roughness={0.3}
            transparent
            opacity={0.38}
            emissive={highlight('steam_turbine')}
            emissiveIntensity={highlightIntensity('steam_turbine')}
          />
        </mesh>

        {/* Rotating Multi-Stage Turbine Rotor */}
        <group ref={rotorRef}>
          {/* Central steel shaft */}
          <mesh rotation={[0, 0, Math.PI / 2]} castShadow>
            <cylinderGeometry args={[0.16, 0.16, 4.1, 20]} />
            <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.2} />
          </mesh>

          {/* 5 expansion blade stages (HP -> LP) */}
          {[-1.2, -0.65, -0.1, 0.5, 1.1].map((xPos, idx) => {
            const bladeRadius = 0.48 + idx * 0.12;
            return (
              <group key={xPos} position={[xPos, 0, 0]}>
                <mesh rotation={[0, 0, Math.PI / 2]}>
                  <cylinderGeometry args={[bladeRadius * 0.45, bladeRadius * 0.45, 0.12, 16]} />
                  <meshStandardMaterial color="#94a3b8" metalness={0.8} roughness={0.25} />
                </mesh>
                {[0, 1, 2, 3, 4, 5].map((b) => (
                  <mesh
                    key={b}
                    rotation={[(b * Math.PI) / 3, 0, 0]}
                    position={[0, 0, 0]}
                    castShadow
                  >
                    <boxGeometry args={[0.08, bladeRadius * 2, 0.14]} />
                    <meshStandardMaterial
                      color="#38bdf8"
                      metalness={0.8}
                      roughness={0.2}
                      emissive="#0284c7"
                      emissiveIntensity={0.25}
                    />
                  </mesh>
                ))}
              </group>
            );
          })}
        </group>
      </group>

      {/* 3. Synchronous Turbogenerator */}
      <group position={[4.3, 1.55, 0]} {...selectProps('generator')}>
        {/* Base plinth */}
        <mesh position={[0, -0.95, 0]} castShadow>
          <boxGeometry args={[2.8, 1.0, 2.0]} />
          <meshStandardMaterial color="#1e293b" metalness={0.4} roughness={0.6} />
        </mesh>
        {/* Main stator cylinder */}
        <mesh rotation={[0, 0, Math.PI / 2]} castShadow receiveShadow>
          <cylinderGeometry args={[0.92, 0.92, 2.4, 28]} />
          <meshStandardMaterial
            color="#0f766e"
            metalness={0.65}
            roughness={0.32}
            emissive={highlight('generator')}
            emissiveIntensity={highlightIntensity('generator')}
          />
        </mesh>
        {/* Exciter housing */}
        <mesh position={[1.6, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.48, 0.48, 0.85, 20]} />
          <meshStandardMaterial color="#334155" metalness={0.7} roughness={0.35} />
        </mesh>
        {/* Live status LED ring */}
        <mesh position={[-1.22, 0, 0]} rotation={[0, Math.PI / 2, 0]}>
          <torusGeometry args={[0.95, 0.06, 12, 32]} />
          <meshStandardMaterial
            color={statusLedColor}
            emissive={statusLedColor}
            emissiveIntensity={1.6}
          />
        </mesh>
      </group>

      {/* 4. Vacuum Surface Condenser */}
      <group position={[0.4, 0.82, 2.85]} {...selectProps('condenser')}>
        {/* Condenser cylindrical shell */}
        <mesh rotation={[0, 0, Math.PI / 2]} castShadow receiveShadow>
          <cylinderGeometry args={[0.68, 0.68, 3.0, 24]} />
          <meshStandardMaterial
            color="#0369a1"
            metalness={0.6}
            roughness={0.35}
            emissive={highlight('condenser')}
            emissiveIntensity={highlightIntensity('condenser')}
          />
        </mesh>
        {/* Exhaust steam duct from LP turbine */}
        <mesh position={[0.1, 0.45, -1.4]} rotation={[Math.PI / 2.4, 0, 0]} castShadow>
          <cylinderGeometry args={[0.32, 0.36, 2.2, 16]} />
          <meshStandardMaterial color="#475569" metalness={0.6} roughness={0.4} />
        </mesh>
        {/* Cooling water intake & discharge manifolds */}
        <mesh position={[-1.7, -0.1, 0]} rotation={[0, 0, Math.PI / 2]}>
          <cylinderGeometry args={[0.2, 0.2, 0.7, 16]} />
          <meshStandardMaterial color="#06b6d4" metalness={0.5} roughness={0.3} />
        </mesh>
        <mesh position={[1.7, -0.1, 0]} rotation={[0, 0, Math.PI / 2]}>
          <cylinderGeometry args={[0.2, 0.2, 0.7, 16]} />
          <meshStandardMaterial color="#0284c7" metalness={0.5} roughness={0.3} />
        </mesh>
      </group>
    </group>
  );
};
