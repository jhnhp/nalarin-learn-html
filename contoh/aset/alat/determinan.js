/* Alat untuk halaman determinan: dua vektor kolom diseret, luas jajargenjangnya dibaca. */
(() => {
  const {svg: S, el, tulis, buat, seret, lapor} = Alat;
  buat('ubin', isi => {
    const K = 30, O = 142, A = 218, px = p => [O + p[0] * K, A - p[1] * K], P = a => a.map(p => px(p).join(',')).join(' ');
    const s = S('svg', {viewBox: '0 0 360 360', class: 'bidang', role: 'group', 'aria-label': 'Petak koordinat dengan dua panah yang bisa diseret'}); s.style.maxWidth = '480px'; s.style.margin = '0 auto'; isi.appendChild(s);
    for(let i = -4; i <= 7; i++){ const x = O + i * K, y = A - i * K, w = i ? 'var(--line)' : 'var(--muted)', t = i ? 1 : 1.5; S('line', {x1: x, y1: 0, x2: x, y2: 360, stroke: w, 'stroke-width': t}, s); S('line', {x1: 0, y1: y, x2: 360, y2: y, stroke: w, 'stroke-width': t}, s); }
    // jarak terdekat dari kotak tulisan 48 × 18 ke sebuah ruas garis
    const jarak = (cx, cy, [x1, y1], [x2, y2]) => { let m = 1e9; for(let i = 0; i <= 16; i++){ const x = x1 + (x2 - x1) * i / 16, y = y1 + (y2 - y1) * i / 16; m = Math.min(m, Math.hypot(Math.max(Math.abs(x - cx) - 24, 0), Math.max(Math.abs(y - cy) - 9, 0))); } return m; };
    const ARAH = [...Array(12)].map((_, i) => [Math.cos(i * Math.PI / 6), Math.sin(i * Math.PI / 6)]);
    const tempat = (v, u, lain) => { const q = px(v), j = px([v[0] + u[0], v[1] + u[1]]), o = px([0, 0]), r = px(u), ruas = [[o, q], [o, r], [q, j], [r, j], [[0, A], [360, A]], [[O, 0], [O, 360]]], n = Math.hypot(...v) || 1; let baik = null;
      for(const [c, k] of ARAH){ const x = q[0] + c * 38, y = q[1] - k * 24; if(x < 26 || x > 334 || y < 12 || y > 348) continue; let m = Math.min(12, ...ruas.map(z => jarak(x, y, ...z)), Math.hypot(Math.max(Math.abs(r[0] - x) - 24, 0), Math.max(Math.abs(r[1] - y) - 9, 0)) - 9); if(lain) m = Math.min(m, Math.max(Math.abs(lain[0] - x) - 50, Math.abs(lain[1] - y) - 18)); const nilai = m + (c * v[0] + k * v[1]) / n * 2.5; if(!baik || nilai > baik.nilai) baik = {nilai, x, y}; }
      return baik ? [baik.x, baik.y] : [q[0], q[1] - 24]; };
    const F = [[.2, .12], [.4, .12], [.4, .44], [.7, .44], [.7, .6], [.4, .6], [.4, .74], [.8, .74], [.8, .9], [.2, .9]];
    const jajar = S('polygon', {'stroke-width': 2, 'stroke-linejoin': 'round'}, s), hurufB = S('polygon', {fill: 'var(--ink)', opacity: .72}, s);
    S('polygon', {points: P([[0, 0], [1, 0], [1, 1], [0, 1]]), fill: 'color-mix(in srgb,#2f7bff 45%,transparent)', stroke: '#2f7bff', 'stroke-width': 1.8}, s);
    const V = [{p: [3, 1], w: 'var(--bad)', n: 'merah'}, {p: [1, 2], w: 'var(--ok)', n: 'hijau'}];
    V.forEach(v => { v.garis = S('line', {x1: O, y1: A, stroke: v.w, 'stroke-width': 3.4, 'stroke-linecap': 'round'}, s); v.g = S('g', {tabindex: 0, role: 'button'}, s); v.g.style.outline = 'none';
      S('circle', {r: 24, fill: 'transparent'}, v.g); v.bulat = S('circle', {r: 9, fill: v.w, stroke: 'var(--surface)', 'stroke-width': 2.5}, v.g); v.teks = S('text', {'font-size': 14, 'font-weight': 700, 'text-anchor': 'middle', fill: 'var(--ink)', stroke: 'var(--surface)', 'stroke-width': 4, 'paint-order': 'stroke'}, s); v.teks.style.pointerEvents = 'none'; });
    const pilih = el('<div class="deret"><span class="segmen" role="group" aria-label="Contoh cepat"></span></div>'); isi.appendChild(pilih);
    [['Ubin tadi', [3, 1], [1, 2]], ['Diputar', [0, 1], [-1, 0]], ['Terbalik', [1, 2], [3, 1]], ['Gepeng', [4, 2], [2, 1]]].forEach(([n, a, b]) => { const t = el(`<button type="button">${n}</button>`); t.onclick = () => { V[0].p = a.slice(); V[1].p = b.slice(); segar(); }; pilih.firstElementChild.appendChild(t); });
    const nilai = el('<div class="angka"><div>Matriksnya<b data-m></b></div><div>a × d<b data-ad></b></div><div>b × c<b data-bc></b></div><div>Luas (petak)<b data-l></b></div></div>'); isi.appendChild(nilai);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const der = el('<div class="deret"><button type="button" class="btn primary sm">Catat ke tabel</button></div>'); isi.appendChild(der);
    const tabel = el('<table class="tabel hidden"><thead><tr><th>Panah merah, hijau</th><th>a × d</th><th>b × c</th><th>Luas</th></tr></thead><tbody></tbody></table>'); isi.appendChild(tabel); const baris = [];
    const n = x => tulis(x, 0); let kini;
    function segar(){
      const [[a, c], [b, d]] = V.map(v => v.p), det = a * d - b * c, w = det === 0 ? 'var(--bad)' : det < 0 ? '#8b5cf6' : 'var(--warn)', M = p => [a * p[0] + b * p[1], c * p[0] + d * p[1]];
      jajar.setAttribute('points', P([[0, 0], [1, 0], [1, 1], [0, 1]].map(M))); jajar.setAttribute('fill', `color-mix(in srgb,${w} 34%,transparent)`); jajar.setAttribute('stroke', w); hurufB.setAttribute('points', P(F.map(M)));
      let lain = null; V.forEach((v, i) => { const q = px(v.p); v.garis.setAttribute('x2', q[0]); v.garis.setAttribute('y2', q[1]); v.g.setAttribute('transform', `translate(${q[0]} ${q[1]})`); v.g.setAttribute('aria-label', `Panah ${v.n}, ujungnya di (${n(v.p[0])}, ${n(v.p[1])}). Geser dengan tombol panah.`);
        lain = tempat(v.p, V[1 - i].p, lain); v.teks.setAttribute('x', lain[0]); v.teks.setAttribute('y', lain[1] + 5); v.teks.textContent = `(${n(v.p[0])}, ${n(v.p[1])})`; });
      nilai.querySelector('[data-m]').innerHTML = `<span style="display:inline-grid;grid-template-columns:auto auto;gap:0 14px;border-inline:2px solid;border-radius:9px;padding:0 9px;font-size:18px;line-height:1.35;text-align:right"><span>${n(a)}</span><span>${n(b)}</span><span>${n(c)}</span><span>${n(d)}</span></span>`;
      nilai.querySelector('[data-ad]').textContent = n(a * d); nilai.querySelector('[data-bc]').textContent = n(b * c); nilai.querySelector('[data-l]').textContent = n(Math.abs(det));
      kabar.className = 'kabar' + (det === 0 ? ' no' : ''); kabar.innerHTML = det === 0 ? '<b>Gepeng.</b> Kedua panah segaris, jadi ubinnya tidak punya luas lagi.' : det < 0 ? `<b>Terbalik.</b> Huruf F-nya tampak seperti di cermin. Luasnya ${n(-det)} petak, dan a × d − b × c hasilnya ${n(det)}.` : `Ubin 1 petak menjadi <b>${n(det)} petak</b>. Huruf F-nya tidak terbalik.`.replace('menjadi <b>1 petak</b>', 'tetap <b>1 petak</b>');
      kini = {t: `(${n(a)}, ${n(c)}), (${n(b)}, ${n(d)})`, ad: a * d, bc: b * c, l: Math.abs(det)}; lapor(isi, {det, a, b, c, d});
    }
    const jepit = x => Math.max(-4, Math.min(4, Math.round(x)));
    V.forEach(v => { seret(s, v.g, (x, y) => { const p = [jepit((x - O) / K), jepit((A - y) / K)]; if(p[0] || p[1]){ v.p = p; segar(); } });
      v.g.onfocus = () => v.bulat.setAttribute('stroke', 'var(--ink)'); v.g.onblur = () => v.bulat.setAttribute('stroke', 'var(--surface)');
      v.g.onkeydown = e => { const k = {ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1]}[e.key]; if(!k) return; e.preventDefault(); const p = [jepit(v.p[0] + k[0]), jepit(v.p[1] + k[1])]; if(p[0] || p[1]){ v.p = p; segar(); } }; });
    der.querySelector('button').onclick = () => { if(!baris.some(x => x.t === kini.t)) baris.push(kini); if(baris.length > 6) baris.shift(); tabel.classList.remove('hidden'); tabel.tBodies[0].innerHTML = baris.map(x => `<tr><td>${x.t}</td><td>${n(x.ad)}</td><td>${n(x.bc)}</td><td>${n(x.l)}</td></tr>`).join(''); };
    segar();
  });
})();
