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
 * Lab 1: Thermal Power Plant (IES) 3D Scene.
 * Detailed industrial boiler with buckstays & stack, insulated steam piping with flanges & valves,
 * multi-stage HP/IP/LP steam turbine with cutaway rotor, synchronous generator, surface condenser,
 * and hyperbolic cooling tower (gradirnya).
 */
export const ThermalTurbineScene: React.FC<ThermalTurbineSceneProps> = ({
  telemetry,
  selectedComponent,
  onSelectComponent,
}) => {
  const rotorRef = useRef<THREE.Group>(null);
  const plumeRef = useRef<THREE.Group>(null);
  const glow = telemetry.thermalGlowIntensity;

  useFrame((state, delta) => {
    const dt = Math.min(delta, 0.05);
    if (rotorRef.current) {
      const radPerSec = (telemetry.turbineRpm / 60) * 0.24;
      rotorRef.current.rotation.x += radPerSec * dt;
    }
    if (plumeRef.current) {
      const t = state.clock.elapsedTime;
      plumeRef.current.position.y = 4.65 + Math.sin(t * 1.4) * 0.14;
      plumeRef.current.rotation.y = t * 0.18;
    }
  });

  const boilerEmissive = glow > 0.72 ? '#ef4444' : '#f97316';
  const statusLedColor =
    telemetry.status === 'critical'
      ? '#ef4444'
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

  const highlight = (id: string) => (selectedComponent === id ? '#0284c7' : '#000000');
  const highlightIntensity = (id: string) => (selectedComponent === id ? 0.35 : 0);

  return (
    <group>
      {/* Reinforced concrete turbine hall foundation slab */}
      <mesh position={[0, 0.09, 0.4]} receiveShadow castShadow>
        <boxGeometry args={[16.2, 0.18, 9.8]} />
        <meshStandardMaterial color="#b7c0ca" roughness={0.88} metalness={0.05} />
      </mesh>
      {/* Industrial epoxy turbine-hall deck finish */}
      <mesh position={[0, 0.185, 0.1]} receiveShadow>
        <boxGeometry args={[15.4, 0.02, 8.8]} />
        <meshStandardMaterial color="#94a3b8" roughness={0.72} metalness={0.12} />
      </mesh>
      {/* Safety walkway stripes */}
      {[-3.9, 4.1].map((zStripe) => (
        <mesh key={zStripe} position={[0, 0.198, zStripe]} receiveShadow>
          <boxGeometry args={[14.8, 0.008, 0.14]} />
          <meshStandardMaterial color="#eab308" roughness={0.6} metalness={0.1} />
        </mesh>
      ))}

      {/* ===================================================================== */}
      {/* 1. STEAM BOILER & FURNACE (Qozon agregati)                            */}
      {/* ===================================================================== */}
      <group position={[-4.8, 0.19, -0.2]} {...selectProps('boiler')}>
        {/* Concrete boiler pedestal */}
        <mesh position={[0, 0.18, 0]} castShadow receiveShadow>
          <boxGeometry args={[3.5, 0.36, 3.4]} />
          <meshStandardMaterial color="#7d8896" roughness={0.9} />
        </mesh>

        {/* Main insulated boiler casing */}
        <mesh position={[0, 2.4, 0]} castShadow receiveShadow>
          <boxGeometry args={[3.0, 4.3, 2.9]} />
          <meshStandardMaterial
            color="#5b6777"
            metalness={0.55}
            roughness={0.42}
            emissive={highlight('boiler')}
            emissiveIntensity={highlightIntensity('boiler')}
          />
        </mesh>

        {/* Vertical structural steel buckstays (ribs) */}
        {[-1.35, -0.45, 0.45, 1.35].map((xRib) => (
          <React.Fragment key={`rib-${xRib}`}>
            <mesh position={[xRib, 2.4, 1.48]} castShadow>
              <boxGeometry args={[0.12, 4.35, 0.12]} />
              <meshStandardMaterial color="#334155" metalness={0.75} roughness={0.35} />
            </mesh>
            <mesh position={[xRib, 2.4, -1.48]} castShadow>
              <boxGeometry args={[0.12, 4.35, 0.12]} />
              <meshStandardMaterial color="#334155" metalness={0.75} roughness={0.35} />
            </mesh>
          </React.Fragment>
        ))}

        {/* Horizontal structural bands & maintenance catwalk */}
        {[1.15, 2.75, 4.25].map((yBand) => (
          <mesh key={`band-${yBand}`} position={[0, yBand, 0]} castShadow>
            <boxGeometry args={[3.22, 0.12, 3.12]} />
            <meshStandardMaterial color="#3b4859" metalness={0.7} roughness={0.38} />
          </mesh>
        ))}
        {/* Front service catwalk platform */}
        <mesh position={[0, 2.72, 1.85]} castShadow receiveShadow>
          <boxGeometry args={[3.1, 0.08, 0.65]} />
          <meshStandardMaterial color="#64748b" metalness={0.65} roughness={0.45} />
        </mesh>
        {/* Safety handrail */}
        <mesh position={[0, 3.2, 2.15]}>
          <boxGeometry args={[3.1, 0.05, 0.05]} />
          <meshStandardMaterial color="#eab308" metalness={0.35} roughness={0.4} />
        </mesh>
        {[-1.45, -0.5, 0.5, 1.45].map((xPost) => (
          <mesh key={`post-${xPost}`} position={[xPost, 2.98, 2.15]}>
            <cylinderGeometry args={[0.022, 0.022, 0.5, 8]} />
            <meshStandardMaterial color="#eab308" metalness={0.35} roughness={0.4} />
          </mesh>
        ))}

        {/* Furnace burner viewport (glowing combustion chamber) */}
        <mesh position={[0, 1.55, 1.47]}>
          <boxGeometry args={[1.65, 1.15, 0.12]} />
          <meshStandardMaterial color="#1e293b" metalness={0.8} roughness={0.3} />
        </mesh>
        <mesh position={[0, 1.55, 1.54]}>
          <boxGeometry args={[1.45, 0.95, 0.04]} />
          <meshStandardMaterial
            color="#fdba74"
            emissive={boilerEmissive}
            emissiveIntensity={0.65 + glow * 2.4}
            roughness={0.2}
          />
        </mesh>
        <pointLight
          position={[0, 1.6, 2.1]}
          color={boilerEmissive}
          intensity={0.7 + glow * 2.8}
          distance={6.5}
        />

        {/* Upper cylindrical steam drum with hemispherical ends */}
        <group position={[0, 4.95, 0]}>
          <mesh rotation={[0, 0, Math.PI / 2]} castShadow receiveShadow>
            <cylinderGeometry args={[0.64, 0.64, 2.65, 28]} />
            <meshStandardMaterial
              color="#94a3b8"
              metalness={0.78}
              roughness={0.26}
              emissive={highlight('boiler')}
              emissiveIntensity={highlightIntensity('boiler')}
            />
          </mesh>
          {[-1.32, 1.32].map((xCap) => (
            <mesh key={`cap-${xCap}`} position={[xCap, 0, 0]} castShadow>
              <sphereGeometry args={[0.64, 20, 16]} />
              <meshStandardMaterial color="#94a3b8" metalness={0.78} roughness={0.26} />
            </mesh>
          ))}
          {/* Safety relief valves on steam drum */}
          {[-0.6, 0.6].map((xVal) => (
            <mesh key={`srv-${xVal}`} position={[xVal, 0.82, 0]} castShadow>
              <cylinderGeometry args={[0.08, 0.11, 0.42, 12]} />
              <meshStandardMaterial color="#dc2626" metalness={0.5} roughness={0.35} />
            </mesh>
          ))}
        </group>

        {/* Industrial flue gas exhaust stack with aviation warning stripes */}
        <group position={[-1.05, 5.2, -1.05]}>
          <mesh position={[0, 1.1, 0]} castShadow>
            <cylinderGeometry args={[0.36, 0.48, 3.6, 24]} />
            <meshStandardMaterial color="#cbd5e1" metalness={0.3} roughness={0.55} />
          </mesh>
          <mesh position={[0, 2.35, 0]}>
            <cylinderGeometry args={[0.38, 0.40, 0.45, 24]} />
            <meshStandardMaterial color="#dc2626" roughness={0.5} />
          </mesh>
          <mesh position={[0, 1.45, 0]}>
            <cylinderGeometry args={[0.41, 0.43, 0.45, 24]} />
            <meshStandardMaterial color="#dc2626" roughness={0.5} />
          </mesh>
        </group>
      </group>

      {/* ===================================================================== */}
      {/* INSULATED MAIN STEAM HEADER PIPING (with Flanges & Gate Valves)       */}
      {/* ===================================================================== */}
      <group>
        {/* Horizontal high-pressure insulated steam header */}
        <mesh position={[-2.4, 4.75, -0.2]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.21, 0.21, 4.7, 20]} />
          <meshStandardMaterial
            color="#cbd5e1"
            metalness={0.82}
            roughness={0.24}
            emissive="#f97316"
            emissiveIntensity={0.05 + glow * 0.3}
          />
        </mesh>
        {/* Elbow bend sphere */}
        <mesh position={[-0.08, 4.75, -0.2]} castShadow>
          <sphereGeometry args={[0.24, 16, 16]} />
          <meshStandardMaterial color="#94a3b8" metalness={0.8} roughness={0.28} />
        </mesh>
        {/* Vertical drop steam line to HP turbine inlet */}
        <mesh position={[-0.08, 3.55, -0.2]} castShadow>
          <cylinderGeometry args={[0.2, 0.2, 2.4, 20]} />
          <meshStandardMaterial
            color="#cbd5e1"
            metalness={0.82}
            roughness={0.24}
            emissive="#f97316"
            emissiveIntensity={0.05 + glow * 0.3}
          />
        </mesh>

        {/* Bolted pipe flanges along horizontal & vertical steam lines */}
        {[-3.2, -1.8, -0.6].map((xFlange) => (
          <mesh key={`fl-h-${xFlange}`} position={[xFlange, 4.75, -0.2]} rotation={[0, 0, Math.PI / 2]} castShadow>
            <cylinderGeometry args={[0.31, 0.31, 0.1, 18]} />
            <meshStandardMaterial color="#475569" metalness={0.8} roughness={0.32} />
          </mesh>
        ))}
        {[4.1, 3.1].map((yFlange) => (
          <mesh key={`fl-v-${yFlange}`} position={[-0.08, yFlange, -0.2]} castShadow>
            <cylinderGeometry args={[0.3, 0.3, 0.1, 18]} />
            <meshStandardMaterial color="#475569" metalness={0.8} roughness={0.32} />
          </mesh>
        ))}

        {/* Main Steam Stop Valve (actuated red gate valve + handwheel) */}
        <group position={[-1.8, 4.75, -0.2]}>
          <mesh castShadow>
            <cylinderGeometry args={[0.28, 0.28, 0.5, 16]} />
            <meshStandardMaterial color="#b91c1c" metalness={0.55} roughness={0.35} />
          </mesh>
          <mesh position={[0, 0.45, 0]} castShadow>
            <cylinderGeometry args={[0.06, 0.06, 0.55, 12]} />
            <meshStandardMaterial color="#e2e8f0" metalness={0.85} roughness={0.2} />
          </mesh>
          <mesh position={[0, 0.72, 0]} rotation={[Math.PI / 2, 0, 0]} castShadow>
            <torusGeometry args={[0.24, 0.035, 10, 24]} />
            <meshStandardMaterial color="#dc2626" metalness={0.45} roughness={0.35} />
          </mesh>
        </group>

        {/* Steel pipe support column */}
        <mesh position={[-2.2, 2.45, -0.2]} castShadow>
          <boxGeometry args={[0.16, 4.5, 0.16]} />
          <meshStandardMaterial color="#475569" metalness={0.7} roughness={0.4} />
        </mesh>
      </group>

      {/* ===================================================================== */}
      {/* 2. MULTI-STAGE STEAM TURBINE (HP / IP / LP Cylinders)                 */}
      {/* ===================================================================== */}
      <group position={[0.35, 1.65, -0.2]} {...selectProps('steam_turbine')}>
        {/* Concrete & steel turbine foundation pedestals */}
        {[-1.75, 0.0, 1.75].map((xPed) => (
          <mesh key={`ped-${xPed}`} position={[xPed, -0.92, 0]} castShadow receiveShadow>
            <boxGeometry args={[0.68, 1.12, 2.2]} />
            <meshStandardMaterial color="#64748b" metalness={0.35} roughness={0.6} />
          </mesh>
        ))}

        {/* Horizontal bolted casing flange plate */}
        <mesh position={[0, 0, 0]} castShadow receiveShadow>
          <boxGeometry args={[3.75, 0.14, 2.35]} />
          <meshStandardMaterial color="#475569" metalness={0.75} roughness={0.32} />
        </mesh>

        {/* HP Cylinder Casing (solid lower + semi-transparent glass cutaway upper) */}
        <mesh position={[-1.05, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.84, 0.68, 1.25, 28]} />
          <meshPhysicalMaterial
            color="#94a3b8"
            metalness={0.65}
            roughness={0.22}
            transparent
            opacity={0.45}
            emissive={highlight('steam_turbine')}
            emissiveIntensity={highlightIntensity('steam_turbine')}
          />
        </mesh>

        {/* LP Double-Flow Cylinder Casing */}
        <mesh position={[0.65, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[1.18, 0.88, 1.95, 28]} />
          <meshPhysicalMaterial
            color="#64748b"
            metalness={0.65}
            roughness={0.24}
            transparent
            opacity={0.42}
            emissive={highlight('steam_turbine')}
            emissiveIntensity={highlightIntensity('steam_turbine')}
          />
        </mesh>

        {/* Overhead HP->LP Crossover Steam Pipe */}
        <mesh position={[-0.2, 1.32, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.16, 0.16, 1.65, 16]} />
          <meshStandardMaterial color="#cbd5e1" metalness={0.82} roughness={0.25} />
        </mesh>
        {[-0.95, 0.55].map((xCross) => (
          <mesh key={`cross-${xCross}`} position={[xCross, 1.02, 0]} castShadow>
            <cylinderGeometry args={[0.16, 0.16, 0.65, 16]} />
            <meshStandardMaterial color="#cbd5e1" metalness={0.82} roughness={0.25} />
          </mesh>
        ))}

        {/* Rotating Multi-Stage Turbine Rotor */}
        <group ref={rotorRef}>
          {/* Precision forged steel main shaft */}
          <mesh rotation={[0, 0, Math.PI / 2]} castShadow>
            <cylinderGeometry args={[0.17, 0.17, 4.45, 24]} />
            <meshStandardMaterial color="#e2e8f0" metalness={0.92} roughness={0.16} />
          </mesh>

          {/* 5 Expansion Blade Stages (HP -> LP) */}
          {[-1.35, -0.75, -0.1, 0.55, 1.2].map((xPos, idx) => {
            const bladeRadius = 0.5 + idx * 0.13;
            return (
              <group key={xPos} position={[xPos, 0, 0]}>
                <mesh rotation={[0, 0, Math.PI / 2]}>
                  <cylinderGeometry args={[bladeRadius * 0.45, bladeRadius * 0.45, 0.14, 18]} />
                  <meshStandardMaterial color="#94a3b8" metalness={0.88} roughness={0.2} />
                </mesh>
                {[0, 1, 2, 3, 4, 5, 6, 7].map((b) => (
                  <mesh key={b} rotation={[(b * Math.PI) / 4, 0, 0]} castShadow>
                    <boxGeometry args={[0.07, bladeRadius * 2, 0.13]} />
                    <meshStandardMaterial
                      color="#0284c7"
                      metalness={0.85}
                      roughness={0.18}
                      emissive="#0369a1"
                      emissiveIntensity={0.2}
                    />
                  </mesh>
                ))}
              </group>
            );
          })}
        </group>
      </group>

      {/* ===================================================================== */}
      {/* 3. SYNCHRONOUS TURBOGENERATOR (Turbogenerator)                        */}
      {/* ===================================================================== */}
      <group position={[4.7, 1.65, -0.2]} {...selectProps('generator')}>
        {/* Heavy concrete plinth */}
        <mesh position={[0, -0.96, 0]} castShadow receiveShadow>
          <boxGeometry args={[3.1, 1.05, 2.3]} />
          <meshStandardMaterial color="#7d8896" roughness={0.85} metalness={0.1} />
        </mesh>

        {/* Main stator cylinder (industrial teal-blue steel) */}
        <mesh rotation={[0, 0, Math.PI / 2]} castShadow receiveShadow>
          <cylinderGeometry args={[0.98, 0.98, 2.55, 32]} />
          <meshStandardMaterial
            color="#0f766e"
            metalness={0.65}
            roughness={0.3}
            emissive={highlight('generator')}
            emissiveIntensity={highlightIntensity('generator')}
          />
        </mesh>

        {/* External cooling stator ribs */}
        {[-0.9, -0.45, 0, 0.45, 0.9].map((xFin) => (
          <mesh key={`gfin-${xFin}`} position={[xFin, 0, 0]} rotation={[0, Math.PI / 2, 0]} castShadow>
            <torusGeometry args={[1.0, 0.045, 10, 32]} />
            <meshStandardMaterial color="#115e59" metalness={0.7} roughness={0.35} />
          </mesh>
        ))}

        {/* Top HV terminal bushing box */}
        <mesh position={[0, 1.15, 0]} castShadow>
          <boxGeometry args={[1.1, 0.48, 0.95]} />
          <meshStandardMaterial color="#334155" metalness={0.6} roughness={0.38} />
        </mesh>

        {/* Brushless exciter housing */}
        <mesh position={[1.72, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.52, 0.52, 0.95, 24]} />
          <meshStandardMaterial color="#475569" metalness={0.72} roughness={0.32} />
        </mesh>

        {/* Live SCADA status LED ring */}
        <mesh position={[-1.3, 0, 0]} rotation={[0, Math.PI / 2, 0]}>
          <torusGeometry args={[1.02, 0.065, 14, 36]} />
          <meshStandardMaterial
            color={statusLedColor}
            emissive={statusLedColor}
            emissiveIntensity={1.6}
          />
        </mesh>
      </group>

      {/* ===================================================================== */}
      {/* 4. SURFACE CONDENSER & HYPERBOLIC COOLING TOWER (Kondensator/Gradirnya)*/}
      {/* ===================================================================== */}
      <group position={[0.5, 0.85, 2.75]} {...selectProps('condenser')}>
        {/* Condenser concrete saddle supports */}
        {[-1.0, 1.0].map((xSad) => (
          <mesh key={`sad-${xSad}`} position={[xSad, -0.42, 0]} castShadow receiveShadow>
            <boxGeometry args={[0.38, 0.52, 1.35]} />
            <meshStandardMaterial color="#64748b" roughness={0.85} />
          </mesh>
        ))}

        {/* Main cylindrical vacuum condenser shell */}
        <mesh rotation={[0, 0, Math.PI / 2]} castShadow receiveShadow>
          <cylinderGeometry args={[0.72, 0.72, 3.1, 28]} />
          <meshStandardMaterial
            color="#0284c7"
            metalness={0.58}
            roughness={0.32}
            emissive={highlight('condenser')}
            emissiveIntensity={highlightIntensity('condenser')}
          />
        </mesh>

        {/* Bolted waterbox end domes */}
        {[-1.58, 1.58].map((xEnd) => (
          <mesh key={`end-${xEnd}`} position={[xEnd, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
            <cylinderGeometry args={[0.78, 0.78, 0.14, 24]} />
            <meshStandardMaterial color="#334155" metalness={0.75} roughness={0.35} />
          </mesh>
        ))}

        {/* Exhaust steam neck duct from LP turbine */}
        <mesh position={[0.1, 0.52, -1.5]} rotation={[Math.PI / 2.35, 0, 0]} castShadow>
          <cylinderGeometry args={[0.34, 0.4, 2.25, 20]} />
          <meshStandardMaterial color="#64748b" metalness={0.68} roughness={0.35} />
        </mesh>

        {/* Cooling water supply & return pipes */}
        <mesh position={[2.2, -0.1, 0.1]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.18, 0.18, 1.4, 16]} />
          <meshStandardMaterial color="#06b6d4" metalness={0.55} roughness={0.3} />
        </mesh>
        <mesh position={[-1.95, -0.1, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <cylinderGeometry args={[0.18, 0.18, 0.9, 16]} />
          <meshStandardMaterial color="#0369a1" metalness={0.55} roughness={0.3} />
        </mesh>

        {/* Hyperbolic Natural-Draft Cooling Tower (Gradirnya) */}
        <group position={[4.15, -0.66, 0.25]}>
          {/* Cooling water collection basin */}
          <mesh position={[0, 0.24, 0]} castShadow receiveShadow>
            <cylinderGeometry args={[1.65, 1.72, 0.48, 28]} />
            <meshStandardMaterial color="#94a3b8" roughness={0.85} />
          </mesh>
          <mesh position={[0, 0.49, 0]}>
            <cylinderGeometry args={[1.52, 1.52, 0.04, 24]} />
            <meshStandardMaterial color="#0ea5e9" roughness={0.18} metalness={0.2} />
          </mesh>
          {/* Lower flared concrete shell */}
          <mesh position={[0, 1.75, 0]} castShadow receiveShadow>
            <cylinderGeometry args={[1.05, 1.55, 2.15, 28]} />
            <meshStandardMaterial
              color="#cbd5e1"
              roughness={0.82}
              metalness={0.05}
              emissive={highlight('condenser')}
              emissiveIntensity={highlightIntensity('condenser')}
            />
          </mesh>
          {/* Upper hyperbolic throat & rim */}
          <mesh position={[0, 3.6, 0]} castShadow receiveShadow>
            <cylinderGeometry args={[1.22, 1.05, 1.6, 28]} />
            <meshStandardMaterial
              color="#d8e0e8"
              roughness={0.8}
              metalness={0.05}
              emissive={highlight('condenser')}
              emissiveIntensity={highlightIntensity('condenser')}
            />
          </mesh>
          {/* Soft rising cooling vapor plume */}
          <group ref={plumeRef} position={[0, 4.65, 0]}>
            <mesh position={[0, 0, 0]}>
              <sphereGeometry args={[0.85, 16, 16]} />
              <meshStandardMaterial color="#f8fafc" transparent opacity={0.48} roughness={1} />
            </mesh>
            <mesh position={[0.42, 0.45, -0.15]}>
              <sphereGeometry args={[0.68, 16, 16]} />
              <meshStandardMaterial color="#f1f5f9" transparent opacity={0.34} roughness={1} />
            </mesh>
            <mesh position={[-0.35, 0.35, 0.2]}>
              <sphereGeometry args={[0.6, 16, 16]} />
              <meshStandardMaterial color="#f8fafc" transparent opacity={0.3} roughness={1} />
            </mesh>
          </group>
        </group>
      </group>
    </group>
  );
};
