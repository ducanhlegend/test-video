// 05 roblox test camera: ONE continuous take (Ricks Clips grammar: no cuts, moving camera, push-ins).
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
export const PROPS: Props = {};
export const TAKES: Take[] = [
  {name: 'street', why: 'street', keys: [K(0, ['pos:1.4,0.8,5.6,3.2'], 'FS', 60, 14, 42, {push: 1.12})]},
  {name: 'asleep', why: 'asleep', keys: [K(2.11, ['pos:1.4,1.2,5.6,0.8'], 'CU', 65, 3, 32, {push: 1.12})]},
  {name: 'shout', why: 'shout', keys: [K(4.11, ['pos:-0.2,0.9,6.6,1.6'], 'MS', 25, 6, 36, {push: 1.08})]},
  {name: 'slam', why: 'slam', keys: [K(5.95, ['pos:0,1.1,6.6,1.0'], 'CU', 15, 3, 34, {push: 1.1})]},
  {name: 'sing', why: 'sing', keys: [K(7.4, ['pos:0,1.1,6.6,1.0'], 'MS', -15, 5, 34, {push: 1.1})]},
  {name: 'tiptoe', why: 'tiptoe', keys: [K(8.89, ['pos:0,0.8,6.6,2.0'], 'FS', 40, 8, 38, {push: 1.08})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
