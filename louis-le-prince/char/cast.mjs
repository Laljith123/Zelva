// Outfits for the Louis Le Prince short. Characters face LEFT in card space.
export const CAST = {
  louis: { type: 'coat', top: 0x2a2d38, topSh: 0x1b1d25, vest: 0x5a2a2a, trousers: 0x4a4752, trousersSh: 0x27252c, tie: 0x161418, hem: 44, bodyW: 1.02,
           hair: 'short', hairCol: 0x2b1d15, hat: 'top', hatColor: 0x17161a, hatBand: 0x3a3238, moustache: 0x2b1d15, beard: 0x2b1d15, headR: 23, spine: 47, armW: 5.8 },
  albert: { type: 'coat', top: 0x5a4632, topSh: 0x433423, vest: 0x8a6a3a, trousers: 0x3e3a34, hem: 56, hair: 'short', hairCol: 0x2b1d15, hat: 'bowler',
           hatColor: 0x2a2018, moustache: 0x2b1d15, headR: 23 },
  porter: { type: 'coat', top: 0x2c3a52, topSh: 0x1e2a3c, buttons: 0xc9a24a, trousers: 0x2c3a52, hem: 62, hair: 'short', hairCol: 0x4a3a2a, hat: 'cap',
           hatColor: 0x2c3a52, moustache: 0x4a3a2a, headR: 23 },
  lady: { type: 'dress', top: 0x6a2a3a, topSh: 0x4e1e2b, skirt: 0x62283a, skirtSh: 0x481c2a, trim: 0xe8d8b0, puff: true, cuff: 0xf0e6d6, collar: 0xf0e6d6,
           hair: 'bun', hairCol: 0x3a2416, hat: 'lady', hatColor: 0x2a2a34, hatFlower: 0xe8c050, headR: 22 },
  // Leeds garden, October 1888 (the Roundhay Garden Scene): his son Adolphe, his wife's parents Joseph and Sarah Whitley, their friend Harriet Hartley
  adolphe: { type: 'coat', top: 0x6a5a48, topSh: 0x4e4234, vest: 0xb8a070, trousers: 0x5a544c, trousersSh: 0x3a3630, tie: 0x2a2030, hem: 54, hair: 'short', hairCol: 0x3a2618, headR: 22 },
  joseph: { type: 'coat', top: 0x26242a, topSh: 0x18171c, vest: 0x3a3440, trousers: 0x4a4650, trousersSh: 0x2a2830, hem: 40, hair: 'short', hairCol: 0xd8d4cc, moustache: 0xe0dcd4, beard: 0xe0dcd4, headR: 23, hat: 'top', hatColor: 0x1a191e, hatBand: 0x2a2830 },
  sarah: { type: 'dress', top: 0x2a2630, topSh: 0x1c1a22, skirt: 0x2e2a34, skirtSh: 0x1e1c24, trim: 0x8a8090, cuff: 0xe8e0d0, collar: 0xe8e0d0, hair: 'bun', hairCol: 0xc8c2b8, headR: 22 },
  harriet: { type: 'dress', top: 0x4a5a7a, topSh: 0x34405a, skirt: 0x46567a, skirtSh: 0x323e5a, trim: 0xe8d8b0, puff: true, cuff: 0xf0e6d6, collar: 0xf0e6d6, hair: 'bun', hairCol: 0x5a3a22, hat: 'lady', hatColor: 0x3a2a24, hatFlower: 0xe07a8a, headR: 22 },
  // New Jersey 1891: Edison and his visitors; New York 1898: the court
  edison: { type: 'coat', top: 0x3a3a3e, topSh: 0x26262a, vest: 0x5a5658, trousers: 0x3e3c40, trousersSh: 0x26252a, tie: 0x161418, hem: 50, hair: 'short', hairCol: 0x9a968e, headR: 24, bodyW: 1.05 },
  visitor1: { type: 'coat', top: 0x4a3a2a, topSh: 0x342818, vest: 0x8a7050, trousers: 0x3a3630, hem: 54, hair: 'short', hairCol: 0x2a1c12, hat: 'bowler', hatColor: 0x2a2018, moustache: 0x2a1c12, headR: 23 },
  visitor2: { type: 'dress', top: 0x5a3a5a, topSh: 0x402840, skirt: 0x563858, skirtSh: 0x3e2840, trim: 0xe8d8b0, puff: true, cuff: 0xf0e6d6, collar: 0xf0e6d6, hair: 'bun', hairCol: 0x2a1a10, hat: 'lady', hatColor: 0x222230, hatFlower: 0xf0d060, headR: 22 },
  reporter: { type: 'coat', top: 0x5a5448, topSh: 0x403c34, vest: 0x7a6a50, trousers: 0x4a463e, hem: 56, hair: 'short', hairCol: 0x6a4a2a, hat: 'cap', hatColor: 0x4a4438, moustache: 0x6a4a2a, headR: 23 },
  judge: { type: 'coat', top: 0x141418, topSh: 0x0c0c10, trousers: 0x141418, trousersSh: 0x0c0c10, hem: 20, hair: 'short', hairCol: 0xb8b4ac, moustache: 0xc8c4bc, headR: 23, bodyW: 1.08 },
  lawyer: { type: 'coat', top: 0x22242c, topSh: 0x16181e, vest: 0x40424a, trousers: 0x2a2c34, trousersSh: 0x1a1c22, tie: 0x6a1a1a, hem: 46, hair: 'short', hairCol: 0x1a1410, moustache: 0x1a1410, headR: 23 },
};
export const NEUTRAL = { look: 0, tilt: 0, gx: 0, gy: 0, lidL: 0, lidR: 0, lidBL: 0, lidBR: 0, browL: [0, 0], browR: [0, 0], open: 0, smile: 0.1 };
