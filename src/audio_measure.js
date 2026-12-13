/* Measure and compare voice clips in the browser (no ffmpeg needed). Paste into the page console or run it with Playwright's page.evaluate.
 * Used for the Year 2 snake and ladder game. Needs the clips as base64 in an object AUDIO = { key: "<base64 mp3>" } or as URLs.
 *
 *   const trim = await measureTrim(AUDIO);            // { key: [startSeconds, endSeconds] }  -> save as trim.json, play only that part
 *   const d = await compareClips(urlA, urlB);         // spectral DTW distance, smaller = more alike (compare within ONE voice)
 *   const tail = await compareClips(urlA, urlB, 0.5); // compare only the last 0.5 s (the last word of a sentence)
 *
 * Reading the numbers: identical text gives about 0.5; a different word is usually above 2. Rank a clip against all candidates
 * (all 26 letters, or bull / bawl / bowl) and look at which one it is closest to. A clip that is much longer than its peers
 * (letters E and N respelled as "ee", "en") is suspect.
 */
const _ac = () => new (window.AudioContext || window.webkitAudioContext)({sampleRate: 16000});
const _b64 = s => { const b = atob(s), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a.buffer; };

async function measureTrim(AUDIO, thr = 0.012, padBefore = 0.06, padAfter = 0.14) {
  const ac = _ac(), out = {};
  for (const k of Object.keys(AUDIO)) {
    const ab = await ac.decodeAudioData(_b64(AUDIO[k])), x = ab.getChannelData(0), w = Math.floor(ab.sampleRate * 0.01);
    let first = -1, last = -1;
    for (let i = 0, idx = 0; i < x.length; i += w, idx++) {
      let s = 0; const e = Math.min(x.length, i + w);
      for (let j = i; j < e; j++) s += Math.abs(x[j]);
      if (s / (e - i) > thr) { if (first < 0) first = idx; last = idx; }
    }
    out[k] = [Math.max(0, +(first * 0.01 - padBefore).toFixed(2)), +Math.min(ab.duration, (last + 1) * 0.01 + padAfter).toFixed(2)];
  }
  return out;
}

function _fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) { let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= n; len <<= 1) {
    const ang = -2 * Math.PI / len;
    for (let i = 0; i < n; i += len) for (let k = 0; k < len / 2; k++) {
      const wr = Math.cos(ang * k), wi = Math.sin(ang * k), ur = re[i + k], ui = im[i + k];
      const vr = re[i + k + len / 2] * wr - im[i + k + len / 2] * wi, vi = re[i + k + len / 2] * wi + im[i + k + len / 2] * wr;
      re[i + k] = ur + vr; im[i + k] = ui + vi; re[i + k + len / 2] = ur - vr; im[i + k + len / 2] = ui - vi;
    }
  }
}
const _mel = h => 2595 * Math.log10(1 + h / 700), _imel = m => 700 * (10 ** (m / 2595) - 1);
const _FB = (() => {
  const nm = 24, n = 512, sr = 16000, pts = [];
  for (let i = 0; i < nm + 2; i++) pts.push(_imel(_mel(80) + (_mel(7600) - _mel(80)) * i / (nm + 1)));
  const bins = pts.map(f => Math.floor((n + 1) * f / sr)), F = [];
  for (let m = 1; m <= nm; m++) {
    const row = new Float32Array(n / 2 + 1);
    for (let k = bins[m - 1]; k < bins[m]; k++) row[k] = (k - bins[m - 1]) / (bins[m] - bins[m - 1]);
    for (let k = bins[m]; k < bins[m + 1]; k++) row[k] = (bins[m + 1] - k) / (bins[m + 1] - bins[m]);
    F.push(row);
  }
  return F;
})();

function _speechSpan(x) {
  const w = 160, env = [];
  for (let i = 0; i < x.length; i += w) { let s = 0; for (let j = i; j < Math.min(x.length, i + w); j++) s += Math.abs(x[j]); env.push(s / w); }
  const a = env.findIndex(v => v > 0.015), b = env.length - 1 - [...env].reverse().findIndex(v => v > 0.015);
  return [a * 0.01, (b + 1) * 0.01];
}
function _features(x, from, to) {
  const out = [];
  for (let s = Math.floor(from * 16000); s + 512 <= Math.floor(to * 16000); s += 160) {
    const re = new Float32Array(512), im = new Float32Array(512);
    for (let i = 0; i < 512; i++) re[i] = x[s + i] * (0.5 - 0.5 * Math.cos(2 * Math.PI * i / 511));
    _fft(re, im);
    const p = new Float32Array(257); for (let k = 0; k <= 256; k++) p[k] = re[k] * re[k] + im[k] * im[k];
    out.push(_FB.map(r => { let a = 0; for (let k = 0; k < 257; k++) a += r[k] * p[k]; return Math.log(a + 1e-8); }));
  }
  const mean = new Array(24).fill(0); out.forEach(f => f.forEach((v, i) => mean[i] += v / out.length));
  return out.map(f => f.map((v, i) => v - mean[i]));
}
function _dtw(A, B) {
  const n = A.length, m = B.length, d = (a, b) => { let s = 0; for (let i = 0; i < a.length; i++) { const t = a[i] - b[i]; s += t * t; } return Math.sqrt(s); };
  let prev = new Array(m + 1).fill(Infinity); prev[0] = 0;
  for (let i = 1; i <= n; i++) { const cur = new Array(m + 1).fill(Infinity); for (let j = 1; j <= m; j++) cur[j] = d(A[i - 1], B[j - 1]) + Math.min(prev[j], cur[j - 1], prev[j - 1]); prev = cur; }
  return prev[m] / (n + m);
}
async function _load(u) { const ac = _ac(); const buf = typeof u === 'string' && u.startsWith('data:') ? _b64(u.split(',')[1]) : await (await fetch(u)).arrayBuffer(); return (await ac.decodeAudioData(buf)).getChannelData(0); }
async function compareClips(urlA, urlB, tailSeconds = 0) {
  const [a, b] = [await _load(urlA), await _load(urlB)];
  const f = x => { const [s, e] = _speechSpan(x); return _features(x, tailSeconds ? Math.max(s, e - tailSeconds) : s, e); };
  return +_dtw(f(a), f(b)).toFixed(2);
}
