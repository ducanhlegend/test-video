import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useMats, type Mats} from '../../engine/kits/grocery/store';
import {Suburb} from '../../engine/kits/suburb/suburb';
import {Roblox} from '../../engine/chars/roblox';
import {shotAt} from '../../engine/core/clock';
import {ROBLOX, type Stage} from './stage';
import {SHOTS} from './data';
export const AUDIO: {voice: string | null; bed: string | null} = {voice: 'snow/full.wav', bed: null};
export const useSetData = () => useMats();
type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
type V = [number, number, number];
const Mat = ({c, e = 0}: {c: string; e?: number}) => <meshStandardMaterial color={c} roughness={0.8} emissive={c} emissiveIntensity={e} />;
const Ball = ({p, r, c = '#f4f8ff', e = 0}: {p: V; r: number; c?: string; e?: number}) => (<mesh position={p} castShadow><sphereGeometry args={[r, 20, 14]} /><Mat c={c} e={e} /></mesh>);
const Box = ({p, s, c, rz = 0, e = 0}: {p: V; s: V; c: string; rz?: number; e?: number}) => (<mesh position={p} rotation={[0, 0, rz]} castShadow><boxGeometry args={s} /><Mat c={c} e={e} /></mesh>);
const Ring = ({y, r, c}: {y: number; r: number; c: string}) => (<mesh position={[0, y, 0]} rotation={[Math.PI / 2, 0, 0]} castShadow><torusGeometry args={[r, 0.065, 10, 28]} /><Mat c={c} /></mesh>);
/** open: 0 = asleep, 1 = eyes open. Front = +z. */
const Snowman = ({x, z, ry, open, scarf, tilt = 0, hop = 0}: {x: number; z: number; ry: number; open: number; scarf: boolean; tilt?: number; hop?: number}) => (
  <group position={[x, hop, z]} rotation={[0, ry, 0]}>
    <Ball p={[0, 0.38, 0]} r={0.42} /><Ball p={[0, 0.93, 0]} r={0.3} />
    <group position={[0, 1.15, 0]} rotation={[0, 0, tilt]}>
      <Ball p={[0, 0.22, 0]} r={0.24} />
      {[-0.085, 0.085].map((e) => open > 0 ? <Ball key={e} p={[e, 0.27, 0.225]} r={0.025 + 0.012 * open} c="#101418" />
        : <mesh key={e} position={[e, 0.27, 0.228]} rotation={[0, 0, Math.PI]}><torusGeometry args={[0.04, 0.009, 8, 16, Math.PI]} /><meshBasicMaterial color="#1c2026" /></mesh>)}
      <mesh position={[0, 0.2, 0.34]} rotation={[Math.PI / 2, 0, 0]}><coneGeometry args={[0.045, 0.22, 12]} /><Mat c="#f08a24" /></mesh>
    </group>
    {scarf && <><Ring y={1.15} r={0.2} c="#d6232b" /><Box p={[0.1, 0.98, 0.29]} s={[0.12, 0.32, 0.05]} c="#d6232b" rz={0.12} /></>}
    <Ball p={[0, 0.92, 0.3]} r={0.028} c="#1c2026" />
  </group>);
const TALL: Record<string, number> = {mom: 1.15, dad: 1.25, ollie: 1.12, mrsgreen: 1.08, leo: 0.82};
export const SetBefore: React.FC<P> = ({f}) => <Suburb night={!!SHOTS[shotAt(f).name].night} />;
export const SetAfter: React.FC<P> = ({f, cam}) => {
  const d = SHOTS[shotAt(f).name], t = f / 30, lt = t - d.at, pr = d.props, people = ROBLOX(f);
  const first = d.cast[0] ?? d.snow[0] ?? {x: 1.4, z: 5.6};
  const k = new THREE.Vector3(cam.x - first.x, 0, cam.z - first.z).normalize().applyAxisAngle(new THREE.Vector3(0, 1, 0), 0.8);
  return (<>
    {d.snow.map((s: any, i: number) => { const go = (s.v ?? 0) * lt;
      return <Snowman key={i} x={s.x + Math.sin(s.ry) * go} z={s.z + Math.cos(s.ry) * go} ry={s.ry} scarf={s.sc !== false} tilt={s.tilt}
        open={s.eyes === 2 ? Math.min(1, Math.max(0, (lt - 1.2) * 3)) : s.eyes ?? 0} hop={s.v ? Math.abs(Math.sin(t * 6 + i)) * 0.07 : 0} />; })}
    {people.map((c, i) => { const q = d.cast[i], h = TALL[c.who] ?? 1; return (<React.Fragment key={i + c.who}>
      <Roblox c={c} />
      <group position={c.p} rotation={[0, c.ry, 0]}>
        {q.coats && ['#3f6f4a', '#c98a2b', '#35507d'].slice(0, q.coats === 2 ? 2 : 3).map((col, n) => <Ring key={col} y={0.92 - n * 0.14} r={0.19 + n * 0.03} c={col} />)}
        {(q.scarf || q.coats) && <><Ring y={1.04 * h} r={0.17} c="#d6232b" /><Box p={[0.1, 0.84 * h, 0.27]} s={[0.11, 0.34, 0.05]} c="#d6232b" rz={0.1} /></>}
        {pr.whistle && c.who === 'sam' && <Box p={[0, 0.82, 0.26]} s={[0.13, 0.07, 0.06]} c="#e8c23a" e={0.3} />}
      </group>
    </React.Fragment>); })}
    {pr.dog && <group position={[0.5 + Math.sin(t * 3) * 0.02, 0, 6.9]} rotation={[0, -1.2, 0]}>
      <Box p={[0, 0.3, 0]} s={[0.26, 0.26, 0.55]} c="#9a6a3c" /><Box p={[0, 0.55, 0.32]} s={[0.28, 0.26, 0.28]} c="#9a6a3c" />
      <Box p={[0, 0.51, 0.5]} s={[0.14, 0.11, 0.12]} c="#3b2a1c" />
      {[-0.09, 0.09].map((x) => <React.Fragment key={x}><Box p={[x, 0.09, 0.18]} s={[0.08, 0.18, 0.08]} c="#7d5430" /><Box p={[x, 0.09, -0.18]} s={[0.08, 0.18, 0.08]} c="#7d5430" /><Box p={[x, 0.73, 0.3]} s={[0.07, 0.13, 0.05]} c="#5c3d22" /></React.Fragment>)}
    </group>}
    {pr.fire && <group position={[pr.fire[0], 0, pr.fire[1]]}>
      {[[-0.15, 0.5], [0.12, 0.7], [0.25, 0.4], [-0.02, 0.95]].map(([x, h], i) => <mesh key={i} position={[x, h / 2 * (1 + 0.15 * Math.sin(t * 17 + i)), (i % 2) * 0.12]}><coneGeometry args={[0.18, h, 10]} /><Mat c={i % 2 ? '#ffb020' : '#ff5a12'} e={1.6} /></mesh>)}
      <pointLight position={[0, 0.8, 0.4]} intensity={12} distance={8} color="#ff8a30" /></group>}
    {pr.balls && Array.from({length: 7}, (_, i) => { const u = (lt * 1.6 + i / 7) % 1, a = pr.balls === 2 ? [3.6, 7.0] : [-0.9, 7.0];
      const end = pr.balls === 2 ? 1.9 : 1.75; return <Ball key={i} p={[a[0] + (end - a[0]) * u, 0.9 + Math.sin(u * Math.PI) * 0.6 + (i % 3) * 0.08, 7 + ((i % 3) - 1) * 0.15]} r={0.09} />; })}
    {pr.frost && Array.from({length: 90}, (_, i) => <Ball key={i} p={[((i * 37) % 90) / 9 - 4, 3 - ((t * 0.5 + i * 0.17) % 3), 4.5 + ((i * 53) % 70) / 16]} r={0.015} e={0.8} />)}
    {pr.porch && <><Ball p={[-0.9, 1.9, 5.4]} r={0.12} c="#ffd27a" e={2} /><pointLight position={[-0.6, 1.8, 6]} intensity={7} distance={6} color="#ffc070" /></>}
    {pr.sun && <pointLight position={[first.x + 1.5, 2.6, first.z + 1.5]} intensity={5} distance={6} color="#ffd9a0" />}
    {d.night && <pointLight position={[first.x + k.x * 1.4, 1.7, first.z + k.z * 1.4]} intensity={8} distance={5} color="#dfe6ff" />}
  </>);
};
