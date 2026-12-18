// Outfits for the episode. Characters face LEFT in card space; the view drawn comes from the 3D scene.
import { SKIN, SKIN_SH } from './rig.mjs';
const GIRL = { type: 'dress', top: 0xe8dcb0, topSh: 0xc8b888, skirt: 0xe8dcb0, skirtSh: 0xc4b282, hemY: 42, bustle: 0, bare: true, sleeve: 0xe8dcb0, sleeveSh: 0xc8b888,
  trousers: SKIN, trousersSh: SKIN_SH, shoes: 0x8a5a32, hair: 'long', hairCol: 0x5a3a20, glasses: 0x2a2420, headR: 22, buttons: 0xb8a878 };
export const CAST = {
  girl: GIRL,
  girl_j: { ...GIRL, glasses: null, top: 0xd8ccaa, skirt: 0xd8ccaa, skirtSh: 0xb0a07a, topSh: 0xb8a880, sleeve: 0xd8ccaa, sleeveSh: 0xb8a880 },   // glasses lost, dress muddied
  mother: { type: 'dress', top: 0x2e5a7a, topSh: 0x1e4058, skirt: 0x2e5a7a, skirtSh: 0x1e4058, bustle: 0, hair: 'bun', hairCol: 0x3a2a1a, headR: 23, brooch: 0xd8c070 },
  man: { type: 'coat', top: 0x3a3e46, topSh: 0x262a30, vest: 0xe0dccf, trousers: 0x30343a, trousersSh: 0x1c1e22, tie: 0x5a2a1a, hem: 50, hair: 'short', hairCol: 0x2a2018, headR: 23 },
  pass1: { type: 'coat', top: 0x6a5a40, topSh: 0x4a3e2c, trousers: 0x4a4034, trousersSh: 0x2e281e, hem: 50, hair: 'short', hairCol: 0x8a8a84, glasses: 0x1a1a1a, headR: 23 },
  pass2: { type: 'dress', top: 0x7a2a3a, topSh: 0x5a1a28, skirt: 0x7a2a3a, skirtSh: 0x5a1a28, bustle: 0, hair: 'bun', hairCol: 0x1a1410, headR: 22 },
  pass3: { type: 'coat', top: 0x2a3a2a, topSh: 0x1a261a, trousers: 0x2a2a2a, trousersSh: 0x161616, hem: 50, hair: 'short', hairCol: 0x1a1410, moustache: 0x1a1410, headR: 23 },
  worker1: { type: 'coat', top: 0xc8b890, topSh: 0xa0906a, trousers: 0x4a4a3a, trousersSh: 0x2e2e24, hem: 40, hair: 'short', hairCol: 0x1a1410, hat: 'fedora', hatColor: 0xc8a868, hatBand: 0x5a3a1a, headR: 23 },
  worker2: { type: 'coat', top: 0x5a7a8a, topSh: 0x3e5a68, trousers: 0x3a3a30, trousersSh: 0x24241e, hem: 40, hair: 'short', hairCol: 0x2a1a10, moustache: 0x2a1a10, headR: 23 },
};
