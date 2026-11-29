// Words-pass queue for tools/words.html (inject into the page). Keeps results in TA.results[id].
(() => {
const S = window.TA; const GAMMA = 1.7;
S.queue = S.queue || []; S.results = S.results || {}; S.cur = S.cur || 'all done';
function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= n; len <<= 1) {
    const a = -2 * Math.PI / len, wr = Math.cos(a), wi = Math.sin(a);
    for (let i = 0; i < n; i += len) { let cr = 1, ci = 0;
      for (let k = 0; k < len / 2; k++) { const p = i + k, q = p + len / 2, tr = re[q] * cr - im[q] * ci, ti = re[q] * ci + im[q] * cr;
        re[q] = re[p] - tr; im[q] = im[p] - ti; re[p] += tr; im[p] += ti; const nr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nr; } }
  }
}
// 20 log bands 60–7500 Hz, 15 fps, dB, each band scaled p5..p99 -> 0..255; byte 0 = speaker (filled by builder)
S.eq = function (pcm) {
  const SR = 16000, N = 1024, hop = SR / 15, F = Math.floor(pcm.length / hop), B = 20;
  const edges = []; for (let b = 0; b <= B; b++) edges.push(Math.round(60 * Math.pow(7500 / 60, b / B) * N / SR));
  const win = new Float32Array(N).map((_, i) => 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N));
  const db = new Float32Array(F * B), re = new Float64Array(N), im = new Float64Array(N);
  for (let f = 0; f < F; f++) {
    const o = Math.floor(f * hop); for (let i = 0; i < N; i++) { re[i] = (pcm[o + i] || 0) * win[i]; im[i] = 0; }
    fft(re, im);
    for (let b = 0; b < B; b++) { let s = 0, lo = edges[b], hi = Math.max(edges[b + 1], lo + 1); for (let k = lo; k < hi; k++) s += re[k] * re[k] + im[k] * im[k];
      db[f * B + b] = 10 * Math.log10(s / (hi - lo) + 1e-10); }
  }
  const out = new Uint8Array(F * 21);
  for (let b = 0; b < B; b++) {
    const col = new Float32Array(F); for (let f = 0; f < F; f++) col[f] = db[f * B + b];
    const srt = Float32Array.from(col).sort(), lo = srt[Math.floor(F * 0.05)], hi = srt[Math.floor(F * 0.99)];
    for (let f = 0; f < F; f++) out[f * 21 + 1 + b] = Math.max(0, Math.min(255, Math.round(255 * Math.pow(Math.max(0, Math.min(1, (col[f] - lo) / (hi - lo || 1))), GAMMA))));
  }
  return out;
};
async function gz64(u8) {
  const s = new Blob([u8]).stream().pipeThrough(new CompressionStream('gzip'));
  const buf = new Uint8Array(await new Response(s).arrayBuffer()); let bin = '';
  for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode.apply(null, buf.subarray(i, i + 0x8000));
  return btoa(bin);
}
S.runQueue = async function () {
  while (S.queue.length) {
    const [id, url] = S.queue.shift(); S.cur = id; S.words = []; S.err = null;
    await S.run(url);
    if (S.state !== 'transcribed') { S.results[id] = 'ERROR ' + S.err; continue; }
    const w = S.words.map(x => [Math.round(x[0] * 100), Math.round(x[1] * 100), x[2]]);
    const eq = await gz64(S.eq(S.pcm));
    S.results[id] = JSON.stringify({ w, dur: S.dur }) + '|EQ:' + eq;
  }
  S.cur = 'all done';
};
S.part = (id, k, n) => { const s = S.results[id], L = Math.ceil(s.length / n); return 'PART' + k + '/' + n + '<<' + s.slice(k * L, (k + 1) * L) + '>>'; };
})();
