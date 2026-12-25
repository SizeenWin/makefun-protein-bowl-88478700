import * as fs from 'fs';
const f = fs.readdirSync('/input')[0];
const lines = fs.readFileSync('/input/' + f, 'utf8').split('\n');
const out: string[] = [];
for (const line of lines) {
  if (!line.trim()) continue;
  try {
    const v = JSON.parse(line);
    if (v !== null && typeof v === 'object' && !Array.isArray(v)) out.push(line);
  } catch {}
}
fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync('/output/' + f.replace(/\.[^.]*$/, '') + '.out', out.length ? out.join('\n') + '\n' : '');
