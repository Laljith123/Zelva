import fs from 'fs';
process.env.CARD_SIZE = '800';
const { character, renderPNG } = await import('/home/user/cj/char/rig.mjs');
const { CAST, NEUTRAL } = await import('/home/user/cj/char/cast.mjs');
const O = { ...CAST.gent, hat: null, moustache: 0x2a2018, tie: 0x1a1a1e, top: 0x26262c, topSh: 0x18181c, hairCol: 0x2a2018 };
const P = { t: 0, outfit: O, face: { ...NEUTRAL, look: 0.25, smile: 0.25, browL: [0.5, 0], browR: [0.5, 0] }, hands: { B: [6, -40, 0], F: [-6, -40, 0] } };
fs.writeFileSync('/home/user/cj/char/portrait_raw.png', renderPNG(character(P)));
