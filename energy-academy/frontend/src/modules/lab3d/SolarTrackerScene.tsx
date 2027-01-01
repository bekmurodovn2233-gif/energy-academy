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

const ROW_Z = [-2.85, 0, 2.85];
const COL_X = [-4.6, -2.35, -0.1, 2.15];

/**
 * Lab 2: Utility-Scale Solar PV Power Plant (Quyosh FES) 3D Scene.
 * Features aluminum-framed PV cell-grid modules, concrete support piers,
 * animated single-axis torque-tube trackers, galvanized cable trays,
 * central grid-tie inverter station, and 20ft BESS battery storage container.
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

  const highlight = (id: string) => (selectedComponent === id ? '#0284c7' : '#000000');
  const highlightIntensity = (id: string) => (selectedComponent === id ? 0.35 : 0);

  const irrFactor = Math.min(1, telemetry.effectiveIrradianceWm2 / 1000);
  const inverterGlow = Math.min(2.2, 0.35 + (telemetry.acPowerKw / 55) * 1.8);

  return (
    <group>
      {/* Compacted gravel solar farm yard */}
      <mesh position={[0.4, 0.05, 0]} receiveShadow>
        <boxGeometry args={[17.2, 0.1, 10.6]} />
        <meshStandardMaterial color="#d2cec4" roughness={0.95} metalness={0.02} />
      </mesh>
      {/* Concrete perimeter service road strip */}
      <mesh position={[4.0, 0.105, 0]} receiveShadow>
        <boxGeometry args={[1.3, 0.015, 10.4]} />
        <meshStandardMaterial color="#a8b1bc" roughness={0.86} metalness={0.05} />
      </mesh>

      {/* 1. Diurnal Sun Source */}
      <group position={telemetry.sunPosition} {...selectProps('sun_source')}>
        <mesh>
          <sphereGeometry args={[0.92, 28, 28]} />
          <meshStandardMaterial
            color="#fef08a"
            emissive="#f59e0b"
            emissiveIntensity={selectedComponent === 'sun_source' ? 2.8 : 2.1}
          />
        </mesh>
        {/* Soft solar corona halo */}
        <mesh>
          <sphereGeometry args={[1.25, 20, 20]} />
          <meshStandardMaterial color="#fde68a" transparent opacity={0.22} roughness={1} />
        </mesh>
        <pointLight
          color="#fffbeb"
          intensity={1.6 + telemetry.effectiveIrradianceWm2 / 420}
          distance={38}
        />
      </group>

      {/* 2. 3x4 Single-Axis PV Tracker Array */}
      <group position={[-0.6, 0.1, 0]} {...selectProps('pv_array')}>
        {ROW_Z.map((zPos, rowIdx) => (
          <React.Fragment key={`row-${rowIdx}`}>
            {/* Galvanized DC cable tray running along each tracker row to the inverter */}
            <mesh position={[1.45, 0.06, zPos + 1.05]} castShadow receiveShadow>
              <boxGeometry args={[11.2, 0.06, 0.18]} />
              <meshStandardMaterial color="#94a3b8" metalness={0.75} roughness={0.35} />
            </mesh>
            {/* Red/Black DC home-run cables inside tray */}
            <mesh position={[1.45, 0.1, zPos + 1.01]}>
              <boxGeometry args={[11.1, 0.025, 0.035]} />
              <meshStandardMaterial color="#dc2626" roughness={0.5} />
            </mesh>
            <mesh position={[1.45, 0.1, zPos + 1.09]}>
              <boxGeometry args={[11.1, 0.025, 0.035]} />
              <meshStandardMaterial color="#1e293b" roughness={0.5} />
            </mesh>

            {COL_X.map((xPos, colIdx) => {
              const flatIdx = rowIdx * COL_X.length + colIdx;
              return (
                <group key={`${rowIdx}-${colIdx}`} position={[xPos, 0, zPos]}>
                  {/* Cast-in-place concrete foundation pier */}
                  <mesh position={[0, 0.16, 0]} castShadow receiveShadow>
                    <cylinderGeometry args={[0.2, 0.24, 0.32, 14]} />
                    <meshStandardMaterial color="#9ca3af" roughness={0.9} metalness={0.05} />
                  </mesh>
                  {/* Galvanized steel driven H-post */}
                  <mesh position={[0, 0.78, 0]} castShadow>
                    <boxGeometry args={[0.11, 1.15, 0.13]} />
                    <meshStandardMaterial color="#94a3b8" metalness={0.78} roughness={0.3} />
                  </mesh>
                  {/* Slew-drive tracker actuator housing */}
                  <mesh position={[0, 1.32, 0]} castShadow>
                    <boxGeometry args={[0.22, 0.22, 0.26]} />
                    <meshStandardMaterial color="#334155" metalness={0.7} roughness={0.35} />
                  </mesh>

                  {/* Rotating torque-tube + aluminum-framed PV module table */}
                  <group
                    position={[0, 1.44, 0]}
                    ref={(el) => {
                      trackerRefs.current[flatIdx] = el;
                    }}
                  >
                    {/* Main galvanized torque tube */}
                    <mesh rotation={[Math.PI / 2, 0, 0]} castShadow>
                      <cylinderGeometry args={[0.055, 0.055, 2.05, 12]} />
                      <meshStandardMaterial color="#cbd5e1" metalness={0.82} roughness={0.25} />
                    </mesh>
                    {/* Cross mounting purlins */}
                    {[-0.65, 0.65].map((zPurlin) => (
                      <mesh key={`p-${zPurlin}`} position={[0, 0.05, zPurlin]} castShadow>
                        <boxGeometry args={[1.68, 0.04, 0.06]} />
                        <meshStandardMaterial color="#94a3b8" metalness={0.8} roughness={0.3} />
                      </mesh>
                    ))}
                    {/* Anodized aluminum outer frame */}
                    <mesh position={[0, 0.1, 0]} castShadow receiveShadow>
                      <boxGeometry args={[1.76, 0.055, 2.02]} />
                      <meshStandardMaterial
                        color="#e2e8f0"
                        metalness={0.85}
                        roughness={0.22}
                        emissive={highlight('pv_array')}
                        emissiveIntensity={highlightIntensity('pv_array')}
                      />
                    </mesh>
                    {/* Monocrystalline silicon glass PV laminate */}
                    <mesh position={[0, 0.132, 0]}>
                      <boxGeometry args={[1.66, 0.016, 1.92]} />
                      <meshPhysicalMaterial
                        color="#102a68"
                        metalness={0.65}
                        roughness={0.14}
                        clearcoat={0.75}
                        clearcoatRoughness={0.12}
                        emissive="#1d4ed8"
                        emissiveIntensity={0.08 + irrFactor * 0.3}
                      />
                    </mesh>
                    {/* Fine silver cell-grid busbar lines (X & Z) */}
                    {[-0.55, 0, 0.55].map((xLine) => (
                      <mesh key={`gx-${xLine}`} position={[xLine, 0.142, 0]}>
                        <boxGeometry args={[0.015, 0.004, 1.92]} />
                        <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.25} />
                      </mesh>
                    ))}
                    {[-0.64, -0.21, 0.21, 0.64].map((zLine) => (
                      <mesh key={`gz-${zLine}`} position={[0, 0.142, zLine]}>
                        <boxGeometry args={[1.66, 0.004, 0.015]} />
                        <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.25} />
                      </mesh>
                    ))}
                  </group>
                </group>
              );
            })}
          </React.Fragment>
        ))}

        {/* Main north-south collector cable tray into Inverter Skid */}
        <mesh position={[5.35, 0.06, 0.5]} castShadow receiveShadow>
          <boxGeometry args={[0.24, 0.06, 7.6]} />
          <meshStandardMaterial color="#94a3b8" metalness={0.75} roughness={0.35} />
        </mesh>
      </group>

      {/* 3. Central Grid-Tie Inverter Station + BESS Container */}
      <group position={[6.1, 0.1, 0.2]} {...selectProps('inverter')}>
        {/* Reinforced concrete equipment pad */}
        <mesh position={[0, 0.12, 0]} castShadow receiveShadow>
          <boxGeometry args={[2.8, 0.24, 6.8]} />
          <meshStandardMaterial color="#94a3b8" roughness={0.85} metalness={0.05} />
        </mesh>

        {/* Central Inverter Cabinet (front side, z = 1.8) */}
        <group position={[0, 0.24, 1.85]}>
          <mesh position={[0, 1.0, 0]} castShadow receiveShadow>
            <boxGeometry args={[1.65, 2.0, 1.85]} />
            <meshStandardMaterial
              color="#e2e8f0"
              metalness={0.45}
              roughness={0.35}
              emissive={highlight('inverter')}
              emissiveIntensity={highlightIntensity('inverter')}
            />
          </mesh>
          {/* Top roof sun-canopy */}
          <mesh position={[0, 2.08, 0]} castShadow>
            <boxGeometry args={[1.82, 0.1, 2.02]} />
            <meshStandardMaterial color="#475569" metalness={0.65} roughness={0.35} />
          </mesh>
          {/* Cooling louver grille */}
          <mesh position={[-0.84, 1.0, 0]}>
            <boxGeometry args={[0.04, 1.2, 1.1]} />
            <meshStandardMaterial color="#334155" metalness={0.6} roughness={0.5} />
          </mesh>
          {/* DC Combiner Box */}
          <mesh position={[-0.95, 0.95, 0.65]} castShadow>
            <boxGeometry args={[0.3, 0.78, 0.52]} />
            <meshStandardMaterial color="#cbd5e1" metalness={0.55} roughness={0.35} />
          </mesh>
          {/* Live AC Output Telemetry LED Bar */}
          <mesh position={[0, 1.68, 0.94]}>
            <boxGeometry args={[1.05, 0.14, 0.04]} />
            <meshStandardMaterial
              color="#10b981"
              emissive="#10b981"
              emissiveIntensity={inverterGlow}
            />
          </mesh>
        </group>

        {/* 20ft Industrial BESS (Battery Energy Storage System) Container (z = -1.35) */}
        <group position={[0, 0.24, -1.35]}>
          <mesh position={[0, 1.15, 0]} castShadow receiveShadow>
            <boxGeometry args={[1.95, 2.3, 3.6]} />
            <meshStandardMaterial
              color="#f1f5f9"
              metalness={0.42}
              roughness={0.36}
              emissive={highlight('inverter')}
              emissiveIntensity={highlightIntensity('inverter')}
            />
          </mesh>
          {/* Teal/Cyan BESS brand accent stripe */}
          <mesh position={[-0.985, 1.75, 0]}>
            <boxGeometry args={[0.02, 0.24, 3.55]} />
            <meshStandardMaterial color="#0284c7" roughness={0.35} />
          </mesh>
          {/* Corrugated container ribs */}
          {[-1.3, -0.65, 0, 0.65, 1.3].map((zRib) => (
            <mesh key={`brib-${zRib}`} position={[-0.99, 1.0, zRib]}>
              <boxGeometry args={[0.04, 1.85, 0.08]} />
              <meshStandardMaterial color="#cbd5e1" metalness={0.5} roughness={0.4} />
            </mesh>
          ))}
          {/* Roof HVAC thermal management units */}
          {[-0.85, 0.85].map((zHvac) => (
            <mesh key={`hvac-${zHvac}`} position={[0, 2.48, zHvac]} castShadow>
              <boxGeometry args={[1.15, 0.36, 0.95]} />
              <meshStandardMaterial color="#64748b" metalness={0.65} roughness={0.35} />
            </mesh>
          ))}
          {/* BESS Status LED indicator */}
          <mesh position={[-0.99, 1.98, 1.35]}>
            <boxGeometry args={[0.04, 0.14, 0.45]} />
            <meshStandardMaterial
              color="#06b6d4"
              emissive="#06b6d4"
              emissiveIntensity={0.8 + irrFactor * 1.1}
            />
          </mesh>
        </group>
      </group>
    </group>
  );
};
