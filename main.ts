import * as fs from 'fs';
const f = fs.readdirSync('/input')[0];
const b = fs.readFileSync('/input/' + f);
let w = 0, pending = false, lineStart = true;
for (let r = 0; r < b.length; r++) {
  const c = b[r];
  if (c === 32 || c === 9) { if (!lineStart) pending = true; }
  else if (c === 10) { pending = false; lineStart = true; b[w++] = 10; }
  else { if (pending) { b[w++] = 32; pending = false; } lineStart = false; b[w++] = c; }
}
fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync('/output/' + f.replace(/\.[^.]*$/, '') + '.out', b.subarray(0, w));
