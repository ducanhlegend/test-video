// 05 roblox test staging: mom + kid walk in from the left (street side of the sidewalk), dad from the right (shop side);
// they spot each other, wave, pass, the kid looks back and waves again. Roblox characters live in ROBLOX(f) (engine/chars/roblox).
import {TOTAL, shotAt, type V3} from '../../engine/core/clock';
import {SHOTS} from './data';
import {PersonP} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
import type {RobloxP} from '../../engine/chars/roblox';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: CartP[]; extra: string[]; cars: CarP[]; meters: MeterP[]; things: Things; clock: number; nStoryCars: number};
export function stage(f: number): Stage {
  const K: CarP[] = [{p: [12.5, 0, 9.45], ry: Math.PI, col: '#2f4f6a'}, {p: [-13.5, 0, 9.45], ry: Math.PI, col: '#a8443a'}, {p: [-3, 0, 16.95], ry: 0, col: '#d8b45a'}];
  return {people: [], carts: [], extra: [], cars: K, meters: [], things: {}, clock: 9 + f / 30 / 120, nStoryCars: K.length};
}
export function ROBLOX(f: number): RobloxP[] {
  const t = f / 30, d = SHOTS[shotAt(f).name], lt = t - d.at;
  return d.cast.map((c: any) => {
    const go = (c.v ?? 0) * lt, jit = c.shiver || c.chat ? Math.sin(t * 55) * 0.012 : 0;
    return {who: c.who, p: [c.x + Math.sin(c.ry) * go + jit, 0, c.z + Math.cos(c.ry) * go], ry: c.ry, expr: c.e,
      walk: go / 0.45, stepLen: 0.45, talk: c.chat ? (Math.sin(t * 38) > 0 ? 0.7 : 0) : c.talk ? Math.abs(Math.sin(t * 13)) * 0.7 : 0,
      lean: c.v && c.v < 1 ? 0.18 : 0,
      arms: c.hush ? {flex: 1.5, abd: 0.1, elbow: 2.1, k: 0.85} : undefined} as RobloxP;
  });
}
