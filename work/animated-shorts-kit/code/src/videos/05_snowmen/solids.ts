// solids for the checkers + gate waivers (suburb street: houses, lamps, parked cars, trees).
import {suburbSolids} from '../../engine/kits/suburb/suburb';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = suburbSolids();
export const LOGIC_SOLIDS: Box[] = SOLIDS.filter((b) => b[2] < 1.0 && b[6] !== 'lamp');
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
