// 06 roblox suburb: same scene as 05 (mom + kid meet dad) in the new Roblox-style neighbourhood kit (engine/kits/suburb).
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useMats, type Mats} from '../../engine/kits/grocery/store';
import {Suburb, RCar} from '../../engine/kits/suburb/suburb';
import {Roblox} from '../../engine/chars/roblox';
import {ROBLOX, type Stage} from './stage';
export const AUDIO: {voice: string | null; bed: string | null} = {voice: 'snow/voice.wav', bed: null};
export const useSetData = () => useMats();
type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = () => (<>
  <Suburb />
  <RCar p={[13.5, 0, 9.45]} ry={Math.PI} col="#d23b32" /><RCar p={[-14.5, 0, 9.45]} ry={Math.PI} col="#2f6fc0" /><RCar p={[-2, 0, 15.55]} ry={0} col="#f1f1ee" />
</>);
// snowman: front = +z. Every one faces a house and wears a red scarf.
const Ball = ({y, r, c = '#f4f8ff', x = 0, z = 0}: {y: number; r: number; c?: string; x?: number; z?: number}) => (
  <mesh position={[x, y, z]} castShadow receiveShadow><sphereGeometry args={[r, 24, 18]} /><meshStandardMaterial color={c} roughness={0.85} /></mesh>);
const Snowman = ({x, z}: {x: number; z: number}) => (
  <group position={[x, 0, z]} rotation={[0, 2.0, 0]}>
    <Ball y={0.38} r={0.42} /><Ball y={0.93} r={0.3} /><Ball y={1.37} r={0.24} />
    {[-0.085, 0.085].map((e) => <mesh key={e} position={[e, 1.42, 0.228]} rotation={[0, 0, Math.PI]}><torusGeometry args={[0.04, 0.009, 8, 16, Math.PI]} /><meshBasicMaterial color="#1c2026" /></mesh>)}
    <mesh position={[0, 1.35, 0.34]} rotation={[Math.PI / 2, 0, 0]} castShadow><coneGeometry args={[0.045, 0.22, 12]} /><meshStandardMaterial color="#f08a24" /></mesh>
    <mesh position={[0, 1.15, 0]} rotation={[Math.PI / 2, 0, 0]} castShadow><torusGeometry args={[0.2, 0.065, 10, 28]} /><meshStandardMaterial color="#d6232b" roughness={0.9} /></mesh>
    <mesh position={[0.1, 0.98, 0.29]} rotation={[-0.1, 0, 0.12]} castShadow><boxGeometry args={[0.12, 0.32, 0.05]} /><meshStandardMaterial color="#d6232b" /></mesh>
    <Ball y={0.98} z={0.295} r={0.028} c="#1c2026" /><Ball y={0.82} z={0.285} r={0.028} c="#1c2026" />
  </group>);
export const SNOW: [number, number][] = [[-10, 5.4], [-5, 5.4], [1.4, 5.6], [6.5, 5.4], [12, 5.4]];
export const SetAfter: React.FC<P> = ({f}) => (<>{SNOW.map(([x, z]) => <Snowman key={x} x={x} z={z} />)}{ROBLOX(f).map((c) => <Roblox key={c.who} c={c} />)}</>);
