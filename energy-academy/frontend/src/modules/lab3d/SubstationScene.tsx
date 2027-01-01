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
 * Reusable multi-shed porcelain/polymer high-voltage insulator string (izolyator girlyandasi).
 */
const InsulatorString: React.FC<{
  position: [number, number, number];
  shedCount?: number;
  height?: number;
  color?: string;
}> = ({ position, shedCount = 6, height = 0.82, color = '#7c2d12' }) => {
  const step = height / shedCount;
  return (
    <group position={position}>
      {/* Central porcelain/fiberglass core rod */}
      <mesh castShadow>
        <cylinderGeometry args={[0.045, 0.045, height, 12]} />
        <meshStandardMaterial color={color} roughness={0.28} metalness={0.15} />
      </mesh>
      {/* Ribbed ceramic/polymer weather sheds */}
      {Array.from({ length: shedCount }).map((_, idx) => {
        const y = -height / 2 + step * (idx + 0.5);
        return (
          <mesh key={idx} position={[0, y, 0]} castShadow>
            <cylinderGeometry args={[0.105, 0.13, 0.045, 14]} />
            <meshStandardMaterial color={color} roughness={0.24} metalness={0.18} />
          </mesh>
        );
      })}
      {/* Top & bottom galvanized metal end fittings */}
      <mesh position={[0, height / 2 + 0.04, 0]}>
        <cylinderGeometry args={[0.06, 0.06, 0.08, 10]} />
        <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.25} />
      </mesh>
      <mesh position={[0, -height / 2 - 0.04, 0]}>
        <cylinderGeometry args={[0.06, 0.06, 0.08, 10]} />
        <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.25} />
      </mesh>
    </group>
  );
};

/**
 * Lab 3: 110/10 kV Electrical Substation 3D Scene.
 * Steel gantry portals with suspended porcelain insulator strings, 110 kV busbars & disconnectors,
 * SF6 live-tank circuit breakers, 40 MVA power transformer (conservator, Buchholz relay,
 * ribbed HV/MV bushings, ONAF radiator banks + spinning fans), and 10 kV KRU switchgear building.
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

  const highlight = (id: string) => (selectedComponent === id ? '#0284c7' : '#000000');
  const highlightIntensity = (id: string) => (selectedComponent === id ? 0.35 : 0);

  const tankThermalEmissive =
    !params.breakerClosed
      ? '#000000'
      : telemetry.status === 'overload'
        ? '#ef4444'
        : telemetry.status === 'warning'
          ? '#f59e0b'
          : '#000000';
  const tankThermalIntensity =
    !params.breakerClosed
      ? 0
      : telemetry.status === 'overload'
        ? 0.48
        : telemetry.status === 'warning'
          ? 0.24
          : 0;

  const breakerLedColor = params.breakerClosed ? '#10b981' : '#ef4444';
  const busbarEmissive = params.breakerClosed ? '#0284c7' : '#000000';
  const busbarIntensity = params.breakerClosed ? 0.22 : 0;

  return (
    <group>
      {/* Substation crushed-granite gravel switchyard */}
      <mesh position={[0, 0.06, 0.6]} receiveShadow>
        <boxGeometry args={[16.8, 0.12, 12.6]} />
        <meshStandardMaterial color="#c8ced6" roughness={0.95} metalness={0.03} />
      </mesh>
      {/* Concrete cable trenches */}
      <mesh position={[-1.9, 0.128, 0.8]} receiveShadow>
        <boxGeometry args={[0.65, 0.02, 10.6]} />
        <meshStandardMaterial color="#94a3b8" roughness={0.85} />
      </mesh>
      <mesh position={[0, 0.128, 2.55]} receiveShadow>
        <boxGeometry args={[13.6, 0.02, 0.6]} />
        <meshStandardMaterial color="#94a3b8" roughness={0.85} />
      </mesh>

      {/* ===================================================================== */}
      {/* 1. 40 MVA 110/10 kV POWER TRANSFORMER (Kuch transformatori)           */}
      {/* ===================================================================== */}
      <group position={[0.1, 0.12, 0.2]} {...selectProps('power_transformer')}>
        {/* Concrete oil containment bund with steel grate */}
        <mesh position={[0, 0.15, 0]} castShadow receiveShadow>
          <boxGeometry args={[4.4, 0.3, 3.3]} />
          <meshStandardMaterial color="#8b95a2" roughness={0.88} />
        </mesh>
        <mesh position={[0, 0.31, 0]} receiveShadow>
          <boxGeometry args={[4.05, 0.03, 2.95]} />
          <meshStandardMaterial color="#475569" roughness={0.75} metalness={0.35} />
        </mesh>

        {/* Main heavy steel transformer tank */}
        <mesh position={[0, 1.62, 0]} castShadow receiveShadow>
          <boxGeometry args={[3.25, 2.6, 2.15]} />
          <meshStandardMaterial
            color="#64748b"
            metalness={0.62}
            roughness={0.38}
            emissive={selectedComponent === 'power_transformer' ? '#0284c7' : tankThermalEmissive}
            emissiveIntensity={
              selectedComponent === 'power_transformer' ? 0.35 : tankThermalIntensity
            }
          />
        </mesh>
        {/* Tank stiffening vertical ribs */}
        {[-1.2, -0.4, 0.4, 1.2].map((xRib) => (
          <mesh key={`trib-${xRib}`} position={[xRib, 1.62, 1.1]} castShadow>
            <boxGeometry args={[0.1, 2.45, 0.08]} />
            <meshStandardMaterial color="#475569" metalness={0.7} roughness={0.35} />
          </mesh>
        ))}

        {/* Oil Conservator Tank (Kengaytirgich baki) + Support Brackets + Buchholz Relay */}
        <group position={[0, 3.55, 0.55]}>
          {/* Steel support legs */}
          {[-0.95, 0.95].map((xLeg) => (
            <mesh key={`cleg-${xLeg}`} position={[xLeg, -0.45, 0]} castShadow>
              <boxGeometry args={[0.1, 0.72, 0.12]} />
              <meshStandardMaterial color="#475569" metalness={0.7} roughness={0.35} />
            </mesh>
          ))}
          {/* Main cylindrical conservator drum */}
          <mesh rotation={[0, 0, Math.PI / 2]} castShadow receiveShadow>
            <cylinderGeometry args={[0.44, 0.44, 2.55, 24]} />
            <meshStandardMaterial color="#94a3b8" metalness={0.68} roughness={0.3} />
          </mesh>
          {/* End caps & oil-level sight gauge */}
          <mesh position={[1.29, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
            <cylinderGeometry args={[0.2, 0.2, 0.04, 16]} />
            <meshStandardMaterial color="#e2e8f0" roughness={0.2} />
          </mesh>
          {/* Inclined pipe + Buchholz gas relay housing */}
          <mesh position={[-0.35, -0.48, -0.25]} rotation={[0.45, 0, 0]} castShadow>
            <cylinderGeometry args={[0.075, 0.075, 0.95, 12]} />
            <meshStandardMaterial color="#475569" metalness={0.75} roughness={0.32} />
          </mesh>
          <mesh position={[-0.35, -0.42, -0.22]} castShadow>
            <boxGeometry args={[0.26, 0.24, 0.26]} />
            <meshStandardMaterial color="#dc2626" metalness={0.45} roughness={0.35} />
          </mesh>
        </group>

        {/* 3x 110 kV High-Voltage Ribbed Porcelain Bushings */}
        {[-1.05, 0, 1.05].map((x) => (
          <group key={`hv-${x}`} position={[x, 3.65, -0.58]}>
            {/* Bushing turret */}
            <mesh position={[0, -0.68, 0]} castShadow>
              <cylinderGeometry args={[0.22, 0.25, 0.35, 16]} />
              <meshStandardMaterial color="#475569" metalness={0.7} roughness={0.35} />
            </mesh>
            <InsulatorString position={[0, 0.12, 0]} shedCount={8} height={1.38} color="#7c2d12" />
            {/* Aluminum corona ring & HV terminal */}
            <mesh position={[0, 0.88, 0]} rotation={[Math.PI / 2, 0, 0]}>
              <torusGeometry args={[0.2, 0.028, 10, 20]} />
              <meshStandardMaterial color="#e2e8f0" metalness={0.9} roughness={0.18} />
            </mesh>
            <mesh position={[0, 0.96, 0]}>
              <sphereGeometry args={[0.1, 12, 12]} />
              <meshStandardMaterial color="#e2e8f0" metalness={0.9} roughness={0.18} />
            </mesh>
          </group>
        ))}

        {/* 3x 10 kV Medium-Voltage Porcelain Bushings + Bus Duct Bridge to KRU */}
        {[-0.85, 0, 0.85].map((x) => (
          <group key={`mv-${x}`} position={[x, 3.12, 0.95]}>
            <group rotation={[0.32, 0, 0]}>
              <InsulatorString position={[0, 0.1, 0]} shedCount={4} height={0.62} color="#92400e" />
            </group>
            {/* 10 kV phase bus conductor bridging to KRU building */}
            <mesh position={[0, 0.42, 1.4]} rotation={[Math.PI / 2, 0, 0]} castShadow>
              <cylinderGeometry args={[0.04, 0.04, 2.55, 10]} />
              <meshStandardMaterial
                color="#d97706"
                metalness={0.85}
                roughness={0.22}
                emissive={busbarEmissive}
                emissiveIntensity={busbarIntensity}
              />
            </mesh>
          </group>
        ))}
      </group>

      {/* ===================================================================== */}
      {/* 2. ONAF COOLING RADIATOR BANKS & SPINNING FANS                        */}
      {/* ===================================================================== */}
      <group position={[2.45, 0.12, 0.2]} {...selectProps('cooling_radiators')}>
        {[-0.7, 0, 0.7].map((zOffset, idx) => (
          <group key={`rad-${idx}`} position={[0, 1.55, zOffset]}>
            {/* Upper & lower oil header pipes connecting to transformer tank */}
            <mesh position={[-0.45, 0.82, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
              <cylinderGeometry args={[0.09, 0.09, 0.7, 12]} />
              <meshStandardMaterial color="#475569" metalness={0.7} roughness={0.35} />
            </mesh>
            <mesh position={[-0.45, -0.82, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
              <cylinderGeometry args={[0.09, 0.09, 0.7, 12]} />
              <meshStandardMaterial color="#475569" metalness={0.7} roughness={0.35} />
            </mesh>

            {/* Multi-fin vertical radiator panels */}
            {[-0.18, -0.06, 0.06, 0.18].map((zFin) => (
              <mesh key={`rfin-${zFin}`} position={[0, 0, zFin]} castShadow>
                <boxGeometry args={[0.72, 2.1, 0.05]} />
                <meshStandardMaterial
                  color="#64748b"
                  metalness={0.68}
                  roughness={0.36}
                  emissive={highlight('cooling_radiators')}
                  emissiveIntensity={highlightIntensity('cooling_radiators')}
                />
              </mesh>
            ))}

            {/* Circular protective fan shroud */}
            <mesh position={[0.42, -0.25, 0]} rotation={[0, Math.PI / 2, 0]} castShadow>
              <torusGeometry args={[0.32, 0.035, 10, 24]} />
              <meshStandardMaterial color="#334155" metalness={0.75} roughness={0.32} />
            </mesh>

            {/* Spinning ONAF Cooling Fan Hub & Blades */}
            <group
              position={[0.44, -0.25, 0]}
              ref={(el) => {
                fanRefs.current[idx] = el;
              }}
            >
              <mesh rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.08, 0.08, 0.1, 12]} />
                <meshStandardMaterial color="#e2e8f0" metalness={0.85} roughness={0.2} />
              </mesh>
              {[0, 1, 2].map((b) => (
                <mesh key={b} rotation={[(b * Math.PI) / 1.5, 0, 0]}>
                  <boxGeometry args={[0.035, 0.56, 0.11]} />
                  <meshStandardMaterial
                    color={params.coolingFansEnabled && params.breakerClosed ? '#0284c7' : '#64748b'}
                    metalness={0.65}
                    roughness={0.28}
                  />
                </mesh>
              ))}
            </group>
          </group>
        ))}
      </group>

      {/* ===================================================================== */}
      {/* 3. 110 kV SF6 LIVE-TANK CIRCUIT BREAKER (Elegazli o'chirgich)         */}
      {/* ===================================================================== */}
      <group position={[-4.55, 0.12, 0.2]} {...selectProps('circuit_breaker')}>
        {/* Concrete foundation plinth */}
        <mesh position={[0, 0.14, 0]} castShadow receiveShadow>
          <boxGeometry args={[1.65, 0.28, 3.1]} />
          <meshStandardMaterial color="#8b95a2" roughness={0.88} />
        </mesh>
        {/* Galvanized steel support frame + local control mechanism box */}
        <mesh position={[0, 0.92, 0]} castShadow receiveShadow>
          <boxGeometry args={[1.15, 1.32, 2.55]} />
          <meshStandardMaterial
            color="#94a3b8"
            metalness={0.68}
            roughness={0.35}
            emissive={highlight('circuit_breaker')}
            emissiveIntensity={highlightIntensity('circuit_breaker')}
          />
        </mesh>

        {/* Breaker closed/open SCADA status LED bar */}
        <mesh position={[0.6, 1.2, 0]}>
          <boxGeometry args={[0.05, 0.28, 1.65]} />
          <meshStandardMaterial
            color={breakerLedColor}
            emissive={breakerLedColor}
            emissiveIntensity={1.6}
          />
        </mesh>

        {/* 3-Phase SF6 Interrupter Poles + T-Head Chambers + Animated Disconnect Arms */}
        {[-0.95, 0, 0.95].map((zPos, idx) => (
          <group key={`pole-${idx}`} position={[0, 1.58, zPos]}>
            {/* Ribbed porcelain/composite support insulator column */}
            <InsulatorString position={[0, 0.85, 0]} shedCount={9} height={1.65} color="#cbd5e1" />
            {/* SF6 T-head live-tank interrupter chamber */}
            <mesh position={[0, 1.78, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
              <cylinderGeometry args={[0.16, 0.16, 0.72, 16]} />
              <meshStandardMaterial color="#e2e8f0" metalness={0.78} roughness={0.22} />
            </mesh>
            {/* Animated metallic contact/disconnect blade */}
            <group
              position={[0.25, 1.78, 0]}
              ref={(el) => {
                breakerArmRefs.current[idx] = el;
              }}
            >
              <mesh position={[0.58, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
                <cylinderGeometry args={[0.048, 0.048, 1.2, 12]} />
                <meshStandardMaterial
                  color="#f1f5f9"
                  metalness={0.9}
                  roughness={0.18}
                  emissive={breakerLedColor}
                  emissiveIntensity={0.25}
                />
              </mesh>
            </group>
          </group>
        ))}
      </group>

      {/* ===================================================================== */}
      {/* 4. 110 kV STEEL GANTRY PORTALS, INSULATOR STRINGS & BUSBARS           */}
      {/* ===================================================================== */}
      <group position={[0, 0.12, -3.2]} {...selectProps('hv_busbars')}>
        {/* Left & Right lattice-style galvanized steel portal towers */}
        {[-5.0, 5.0].map((xTower) => (
          <group key={`tower-${xTower}`} position={[xTower, 0, 0]}>
            {/* Concrete tower footing */}
            <mesh position={[0, 0.18, 0]} castShadow receiveShadow>
              <boxGeometry args={[0.85, 0.36, 0.85]} />
              <meshStandardMaterial color="#8b95a2" roughness={0.88} />
            </mesh>
            {/* 4 steel corner legs */}
            {[
              [-0.24, -0.24],
              [0.24, -0.24],
              [-0.24, 0.24],
              [0.24, 0.24],
            ].map(([lx, lz], i) => (
              <mesh key={`leg-${i}`} position={[lx, 2.9, lz]} castShadow>
                <boxGeometry args={[0.08, 5.3, 0.08]} />
                <meshStandardMaterial
                  color="#94a3b8"
                  metalness={0.78}
                  roughness={0.32}
                  emissive={highlight('hv_busbars')}
                  emissiveIntensity={highlightIntensity('hv_busbars')}
                />
              </mesh>
            ))}
            {/* Horizontal lattice bracing rings */}
            {[1.2, 2.3, 3.4, 4.5, 5.4].map((yBrace) => (
              <mesh key={`br-${yBrace}`} position={[0, yBrace, 0]}>
                <boxGeometry args={[0.56, 0.06, 0.56]} />
                <meshStandardMaterial color="#64748b" metalness={0.75} roughness={0.35} />
              </mesh>
            ))}
            {/* Lightning rod spire */}
            <mesh position={[0, 6.2, 0]} castShadow>
              <cylinderGeometry args={[0.02, 0.05, 1.4, 8]} />
              <meshStandardMaterial color="#cbd5e1" metalness={0.85} roughness={0.25} />
            </mesh>
          </group>
        ))}

        {/* Horizontal gantry truss cross-beam */}
        <mesh position={[0, 5.35, 0]} castShadow>
          <boxGeometry args={[10.6, 0.36, 0.48]} />
          <meshStandardMaterial
            color="#94a3b8"
            metalness={0.78}
            roughness={0.32}
            emissive={highlight('hv_busbars')}
            emissiveIntensity={highlightIntensity('hv_busbars')}
          />
        </mesh>

        {/* Suspended 110 kV Porcelain Insulator Strings (Izolyator girlyandalari) */}
        {[-3.4, 0, 3.4].map((xIns) =>
          [-0.45, 0, 0.45].map((zOff, pIdx) => (
            <InsulatorString
              key={`susp-${xIns}-${pIdx}`}
              position={[xIns, 4.78, zOff]}
              shedCount={6}
              height={0.76}
              color="#7c2d12"
            />
          ))
        )}

        {/* 3-Phase 110 kV Aluminum Busbars */}
        {[-0.45, 0, 0.45].map((zOff, idx) => (
          <mesh
            key={`bus-${idx}`}
            position={[0, 4.32, zOff]}
            rotation={[0, 0, Math.PI / 2]}
            castShadow
          >
            <cylinderGeometry args={[0.055, 0.055, 9.8, 16]} />
            <meshStandardMaterial
              color="#e2e8f0"
              metalness={0.9}
              roughness={0.18}
              emissive={selectedComponent === 'hv_busbars' ? '#0284c7' : busbarEmissive}
              emissiveIntensity={selectedComponent === 'hv_busbars' ? 0.55 : busbarIntensity}
            />
          </mesh>
        ))}

        {/* 110 kV Disconnector Switches (Ajratkichlar) on steel support pedestals */}
        {[-1.05, 0, 1.05].map((xDisc, idx) => (
          <group key={`disc-${idx}`} position={[xDisc, 0, 1.55]}>
            <mesh position={[0, 0.95, 0]} castShadow>
              <boxGeometry args={[0.16, 1.9, 0.72]} />
              <meshStandardMaterial color="#64748b" metalness={0.75} roughness={0.35} />
            </mesh>
            <InsulatorString position={[0, 2.38, -0.24]} shedCount={5} height={0.85} color="#7c2d12" />
            <InsulatorString position={[0, 2.38, 0.24]} shedCount={5} height={0.85} color="#7c2d12" />
            {/* Disconnector copper/aluminum knife blade */}
            <mesh position={[0, 2.86, 0]} rotation={[Math.PI / 2, 0, 0]} castShadow>
              <cylinderGeometry args={[0.032, 0.032, 0.58, 10]} />
              <meshStandardMaterial color="#e2e8f0" metalness={0.9} roughness={0.18} />
            </mesh>
          </group>
        ))}
      </group>

      {/* ===================================================================== */}
      {/* 5. 10 kV SWITCHGEAR BUILDING (KRU — Komplekt Taqsimot Qurilmasi)      */}
      {/* ===================================================================== */}
      <group position={[0.1, 0.12, 4.45]}>
        {/* Concrete building plinth */}
        <mesh position={[0, 0.14, 0]} castShadow receiveShadow>
          <boxGeometry args={[7.4, 0.28, 2.85]} />
          <meshStandardMaterial color="#8b95a2" roughness={0.88} />
        </mesh>
        {/* Modular insulated sandwich-panel KRU building */}
        <mesh position={[0, 1.65, 0]} castShadow receiveShadow>
          <boxGeometry args={[7.0, 2.8, 2.5]} />
          <meshStandardMaterial color="#e2e8f0" roughness={0.55} metalness={0.18} />
        </mesh>
        {/* Architectural roof fascia overhang */}
        <mesh position={[0, 3.12, 0]} castShadow>
          <boxGeometry args={[7.35, 0.2, 2.85]} />
          <meshStandardMaterial color="#334155" metalness={0.55} roughness={0.4} />
        </mesh>
        {/* Safety blue-cyan engineering stripe */}
        <mesh position={[0, 2.75, 1.26]}>
          <boxGeometry args={[7.02, 0.18, 0.02]} />
          <meshStandardMaterial color="#0284c7" roughness={0.35} />
        </mesh>
        {/* Steel double access doors */}
        <mesh position={[-1.8, 1.15, 1.27]}>
          <boxGeometry args={[1.35, 1.85, 0.05]} />
          <meshStandardMaterial color="#475569" metalness={0.65} roughness={0.38} />
        </mesh>
        {/* Ventilation louver grilles */}
        {[1.1, 2.3].map((xVent) => (
          <mesh key={`vent-${xVent}`} position={[xVent, 1.95, 1.27]}>
            <boxGeometry args={[0.82, 0.56, 0.04]} />
            <meshStandardMaterial color="#64748b" metalness={0.6} roughness={0.45} />
          </mesh>
        ))}
        {/* 10 kV Wall Bushings on transformer-facing facade */}
        {[-0.85, 0, 0.85].map((xWall) => (
          <mesh key={`wb-${xWall}`} position={[xWall, 2.48, -1.32]} rotation={[Math.PI / 2, 0, 0]} castShadow>
            <cylinderGeometry args={[0.08, 0.1, 0.34, 12]} />
            <meshStandardMaterial color="#92400e" roughness={0.3} metalness={0.18} />
          </mesh>
        ))}
        {/* Exterior KRU status beacon */}
        <mesh position={[-1.8, 2.32, 1.32]}>
          <sphereGeometry args={[0.08, 12, 12]} />
          <meshStandardMaterial
            color={breakerLedColor}
            emissive={breakerLedColor}
            emissiveIntensity={1.5}
          />
        </mesh>
      </group>
    </group>
  );
};
