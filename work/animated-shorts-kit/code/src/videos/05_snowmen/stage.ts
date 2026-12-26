// 05 roblox test staging: mom + kid walk in from the left (street side of the sidewalk), dad from the right (shop side);
// they spot each other, wave, pass, the kid looks back and waves again. Roblox characters live in ROBLOX(f) (engine/chars/roblox).
import {TOTAL, shotAt, type V3} from '../../engine/core/clock';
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
  const t = f / 30;
  const c = (who: any, x: number, z: number, ry: number, expr: any, extra: any = {}): RobloxP => ({who, p: [x, 0, z], ry, expr, ...extra});
  if (t < 4.11) return [];
  if (t < 5.95) return [c('mom', -0.9, 6.6, 0.5, 'worried'), c('kid', 0.1, 7.0, -0.2, 'worried')];
  if (t < 7.4) return [c('dad', 0, 6.6, 0.2, 'worried')];
  if (t < 8.89) return [c('maya', 0, 6.6, 0.1, t > 7.4 + 0.7 ? 'worried' : 'smile')];
  const d = (t - 8.89) * 0.6;
  return [c('kid', -1.6 + d, 7.3, Math.PI / 2, 'worried', {walk: d / 0.4, stepLen: 0.4}), c('leo', -2.6 + d, 7.3, Math.PI / 2, 'worried', {walk: d / 0.4, stepLen: 0.4})];
}
