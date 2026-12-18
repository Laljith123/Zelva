// Outfits for the episode (Paris, 1925). Characters face LEFT in card space; the view drawn comes from the 3D scene.
import { SKIN, SKIN_SH } from './rig.mjs';
// the con man: charcoal suit, grey waistcoat, dark red tie, thin moustache, black hair; a grey fedora outdoors
const CON = { type: 'coat', top: 0x2a2c34, topSh: 0x1a1c22, vest: 0x6a6c74, trousers: 0x2a2c34, trousersSh: 0x18191e, tie: 0x7a1a22, hem: 50,
  hair: 'short', hairCol: 0x111014, moustache: 0x111014, headR: 23, collar: 0xf2efe6 };
// the dealer: brown three-piece suit, round glasses, bowler hat outdoors, a little stout
const DEAL = { type: 'coat', top: 0x6a4a2e, topSh: 0x4c341e, vest: 0x8a6a44, trousers: 0x5e4228, trousersSh: 0x3e2a18, tie: 0x2a3a5a, hem: 52,
  hair: 'short', hairCol: 0x6a5a48, moustache: 0x5a4a38, glasses: 0x2a2018, headR: 23, bodyW: 1.12 };
export const CAST = {
  con: { ...CON, hat: 'fedora', hatColor: 0x4a4a50, hatBand: 0x1a1a1e },
  con_bare: CON,
  dealer: DEAL,
  dealer_hat: { ...DEAL, hat: 'bowler', hatColor: 0x16140f, hatBand: 0x0a0908 },
  d2: { type: 'coat', top: 0x3a4436, topSh: 0x262e24, vest: 0x5a6450, trousers: 0x343c30, trousersSh: 0x20261e, tie: 0x5a1a1a, hem: 50, hair: 'short', hairCol: 0xb8b4aa, moustache: 0xc8c4ba, headR: 23 },
  d3: { type: 'coat', top: 0x1e2838, topSh: 0x141a26, vest: 0xd8d2c4, trousers: 0x1e2838, trousersSh: 0x121822, tie: 0x8a6a1a, hem: 50, hair: 'short', hairCol: 0x2a1a10, headR: 23 },
  d4: { type: 'coat', top: 0x5a5a5e, topSh: 0x3e3e42, vest: 0x7a7a80, trousers: 0x4a4a4e, trousersSh: 0x2e2e32, tie: 0x1a3a2a, hem: 50, hair: 'short', hairCol: 0x8a5a2a, glasses: 0x1a1a1a, headR: 23 },
  d5: { type: 'coat', top: 0x3a2a2a, topSh: 0x261a1a, vest: 0xc8b88a, trousers: 0x2e2222, trousersSh: 0x1c1414, tie: 0x1a1a3a, hem: 50, hair: 'short', hairCol: 0x1a1410, moustache: 0x1a1410, headR: 23, bodyW: 1.08 },
  cop: { type: 'coat', top: 0x1a2240, topSh: 0x10162c, trousers: 0x1a2240, trousersSh: 0x10162c, buttons: 0xc9a24a, hem: 58, collar: 0x8a1a1a,
    hair: 'short', hairCol: 0x2a1a10, moustache: 0x2a1a10, hat: 'peaked', hatColor: 0x1a2240, hatBand: 0x8a1a1a, badge: 0xc9a24a, headR: 23 },
};
