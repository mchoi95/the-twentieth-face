// "Try anything": reads what somebody typed and finds the closest thing the story knows how to do.
const FIXES = [[/\bpls\b/g, 'please'], [/\bim\b/g, "i'm"], [/[’‘]/g, "'"], [/[“”]/g, '"']];
export function clean(s) { let t = ' ' + s.toLowerCase().trim() + ' '; for (const [a, b] of FIXES) t = t.replace(a, b); return t.replace(/\s+/g, ' ').trim(); }
export function phrase(s) { let t = s.trim().replace(/\s+/g, ' ').slice(0, 90); t = t.replace(/^(i (want|try|would like|'d like) to|i'?ll|i will|i|let me|let's|try to|can i|could i) /i, ''); t = t.charAt(0).toUpperCase() + t.slice(1); return /[.!?”"]$/.test(t) ? t : t + '.'; }
export function match(text, ideas) { const t = clean(text); for (const i of ideas) if (i.re.test(t)) return i; return null; }
