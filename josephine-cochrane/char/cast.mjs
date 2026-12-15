// Outfits for the Cochrane short. Characters face LEFT in card space.
export const CAST = {
  jo: { type: 'dress', top: 0x2f7f86, topSh: 0x1f5f66, skirt: 0x2a747b, skirtSh: 0x1d5a60, trim: 0xd9c27a, puff: true, cuff: 0xefe6d2,
        collar: 0xefe6d2, brooch: 0xc9a24a, buttons: 0xd8c690, hair: 'bun', hairCol: 0x5a3622, shoes: 0x2a1c14, bodyW: 1.0, headR: 23 },
  jo_mourn: { type: 'dress', top: 0x26242a, topSh: 0x17161a, skirt: 0x222026, skirtSh: 0x141317, trim: 0x55505c, puff: true, cuff: 0xd8d2c4,
        collar: 0xd8d2c4, brooch: 0x9a9aa6, buttons: 0x6a6670, hair: 'bun', hairCol: 0x5a3622, shoes: 0x1a1410, headR: 23 },
  maid: { type: 'maid', top: 0x1d1d24, topSh: 0x121218, skirt: 0x1d1d24, skirtSh: 0x121218, apron: 0xf7f4ec, bib: 0xf7f4ec, cuff: 0xf7f4ec,
        collar: 0xf7f4ec, hair: 'maid', hairCol: 0xa8522c, hat: 'maid', bodyW: 0.92, bustle: 0.3, headR: 22 },
  george: { type: 'shirt', top: 0xd9cfb8, topSh: 0xb8ac94, vest: 0x5a4632, suspenders: 0x3a2a1e, trousers: 0x3c3a44, trousersSh: 0x2a2830,
        hem: 70, hair: 'short', hairCol: 0x2c2018, hat: 'cap', hatColor: 0x4a4a52, moustache: 0x2c2018, bare: true, headR: 23 },
  chef: { type: 'coat', top: 0xf7f5ee, topSh: 0xdcd8cc, double: true, buttons: 0xdedad0, trousers: 0x2e2e36, scarf: 0xc23b3b,
        hem: 58, hair: 'short', hairCol: 0x3a2a20, hat: 'toque', moustache: 0x3a2a20, bodyW: 1.15, headR: 24 },
  gent: { type: 'coat', top: 0x2e3442, topSh: 0x1f2430, trousers: 0x35353d, tie: 0x8a1c1c, hem: 56, hair: 'short', hairCol: 0x2a2018, hat: 'top', hatColor: 0x1a1a1e, headR: 23 },
  gent2:{ type: 'coat', top: 0x5a4632, topSh: 0x433423, vest: 0x8a6a3a, trousers: 0x3e3a34, hem: 60, hair: 'short', hairCol: 0x6a6a6a, hat: 'bowler', hatColor: 0x2a2018, moustache: 0x6a6a6a, headR: 23 },
  lady: { type: 'dress', top: 0x8a3a5a, topSh: 0x6a2a44, skirt: 0x7e3452, skirtSh: 0x5e263c, trim: 0xe8d8b0, puff: true, cuff: 0xf0e6d6, collar: 0xf0e6d6,
        hair: 'bun', hairCol: 0x2a1a12, hat: 'lady', hatColor: 0x3a2a40, hatFlower: 0xf0c040, headR: 22 },
  lady2:{ type: 'dress', top: 0x4a6a3a, topSh: 0x34502a, skirt: 0x44623a, skirtSh: 0x30482a, trim: 0xd8c690, puff: true, cuff: 0xf0e6d6, collar: 0xf0e6d6,
        hair: 'bun', hairCol: 0xb07a3a, hat: 'lady', hatColor: 0x6a4a2a, headR: 22 },
};
export const NEUTRAL = { look: 0, tilt: 0, gx: 0, gy: 0, lidL: 0, lidR: 0, lidBL: 0, lidBR: 0, browL: [0, 0], browR: [0, 0], open: 0, smile: 0.1 };
