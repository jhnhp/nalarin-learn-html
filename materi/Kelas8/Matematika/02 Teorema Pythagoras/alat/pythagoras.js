/* Tiga alat untuk halaman Teorema Pythagoras: lemari, persegi, geser-segitiga. */
(() => {
  const {svg: S, el, tulis, buat, lapor} = Alat;
  const P = a => a.map(p => p.map(n => n.toFixed(2)).join(',')).join(' ');
  const geser = (nama, min, max, langkah, nilai) => el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${nilai}"></label>`);
  const bidang = (isi, w, h, ket) => { const s = S('svg', {viewBox: `0 0 ${w} ${h}`, class: 'bidang', role: 'img', 'aria-label': ket}); isi.appendChild(s); return s; };

  /* ---------- lemari 2,4 × 0,7 m yang ditegakkan ---------- */
  buat('lemari', isi => {
    const T = 2.4, L = .7, K = 70, X = 128, Y = 206;
    const s = bidang(isi, 360, 232, 'Lemari dilihat dari samping, diputar dari rebah sampai tegak di bawah langit-langit'); s.style.maxWidth = '540px'; s.style.margin = '0 auto';
    S('rect', {x: 0, y: Y, width: 360, height: 26, fill: 'var(--line-2)'}, s);
    const atap = S('rect', {x: 0, y: 0, width: 360, fill: 'var(--line-2)'}, s), tAtap = S('text', {x: 350, 'text-anchor': 'end', 'font-size': 13, 'font-weight': 600, fill: 'var(--muted)'}, s);
    const badan = S('polygon', {fill: 'color-mix(in srgb,#c98235 62%,var(--surface))', stroke: 'var(--ink)', 'stroke-width': 2, 'stroke-linejoin': 'round'}, s);
    const pintu = S('path', {fill: 'none', stroke: 'var(--ink)', 'stroke-width': 1.6, 'stroke-linecap': 'round', opacity: .65}, s);
    const diag = S('line', {stroke: 'var(--c)', 'stroke-width': 2.4, 'stroke-dasharray': '6 5'}, s), titik = S('circle', {r: 5}, s);
    const t1 = S('text', {'font-size': 13, 'font-weight': 700, 'text-anchor': 'middle', fill: 'var(--ink)'}, s), t2 = S('text', {'font-size': 13, 'font-weight': 700, 'text-anchor': 'middle', fill: 'var(--ink)'}, s);
    const g = geser('Kemiringan lemari', 0, 90, .5, 25), r = g.querySelector('input'), out = g.querySelector('output');
    const kot = el('<div class="geser"></div>'); kot.appendChild(g); isi.appendChild(kot);
    const seg = el('<div class="deret"><span class="segmen" role="group" aria-label="Tinggi langit-langit"><button type="button" data-t="2.45" aria-pressed="true">Langit-langit 2,45 m</button><button type="button" data-t="2.6" aria-pressed="false">2,60 m</button></span></div>'); isi.appendChild(seg);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    let H = 2.45, d = 25;
    const puncak = x => T * Math.sin(x * Math.PI / 180) + L * Math.cos(x * Math.PI / 180);
    const segar = () => {
      const mau = +r.value; let macet = false, x = d;   // bergerak setahap demi setahap supaya tidak melompati langit-langit
      const arah = Math.sign(mau - x); while(x !== mau){ const n = Math.abs(mau - x) < .25 ? mau : x + arah * .25; if(puncak(n) > H + 1e-9){ macet = true; break; } x = n; }
      d = x; if(macet) r.value = d; out.textContent = Math.round(d) + '°';
      const a = d * Math.PI / 180, c = Math.cos(a), i = Math.sin(a), q = (u, v) => [X + (u * c - v * i) * K, Y - (u * i + v * c) * K], ujung = q(T, L);
      badan.setAttribute('points', P([q(0, 0), q(T, 0), ujung, q(0, L)]));
      pintu.setAttribute('d', `M${q(.05, .09)}L${q(T - .05, .09)}M${q(1.08, .15)}L${q(1.32, .15)}`);
      atap.setAttribute('height', Y - H * K); tAtap.setAttribute('y', Y - H * K + 17); tAtap.textContent = `Langit-langit ${tulis(H, 2)} m`;
      [[diag, 'x1', X], [diag, 'y1', Y], [diag, 'x2', ujung[0]], [diag, 'y2', ujung[1]]].forEach(([e, k, v]) => e.setAttribute(k, v)); diag.style.display = macet ? '' : 'none';
      titik.setAttribute('cx', ujung[0]); titik.setAttribute('cy', ujung[1]); titik.setAttribute('fill', macet ? 'var(--bad)' : 'var(--c)');
      const ta = q(T * .46, L + .1), tb = q(T - .22, L / 2); t1.setAttribute('transform', `translate(${ta[0]} ${ta[1]}) rotate(${-d})`); t1.textContent = '2,4 m'; t2.setAttribute('x', tb[0]); t2.setAttribute('y', tb[1] + 5); t2.textContent = '0,7';
      kabar.className = 'kabar ' + (macet ? 'no' : d === 90 ? 'ok' : '');
      kabar.innerHTML = macet ? `<b>Tersangkut di ${Math.round(d)}°.</b> Sudut atasnya menyentuh langit-langit. Perhatikan garis putus-putus, jarak terjauh di lemari itu.`
        : d === 90 ? '<b>Berdiri.</b> Di ruangan ini lemarinya bisa diputar sampai tegak.' : `Titik tertinggi lemari sekarang <b>${tulis(puncak(d), 2)} m</b>.`;
      lapor(isi, {H, d, macet, puncak: puncak(d)});
    };
    r.oninput = segar; seg.querySelectorAll('button').forEach(b => b.onclick = () => { const baru = +b.dataset.t; if(puncak(d) > baru){ d = 25; r.value = 25; } H = baru; seg.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); segar(); });
    segar();
  });

  /* ---------- tiga persegi di sisi segitiga ---------- */
  buat('persegi', isi => {
    let K = 20, X = 146, Y = 254;
    const s = bidang(isi, 360, 320, 'Segitiga dengan persegi pada ketiga sisinya'); s.style.maxWidth = '460px'; s.style.margin = '0 auto';
    const warna = {a: 'var(--ok)', b: 'var(--warn)', c: 'var(--c)'}, kotak = {}, teks = {};
    for(const k of 'abc'){ kotak[k] = S('polygon', {fill: `color-mix(in srgb,${warna[k]} 24%,var(--surface))`, stroke: warna[k], 'stroke-width': 2, 'stroke-linejoin': 'round'}, s); }
    const tiga = S('polygon', {fill: 'var(--surface-2)', stroke: 'var(--ink)', 'stroke-width': 2.4, 'stroke-linejoin': 'round'}, s), siku = S('path', {fill: 'none', stroke: 'var(--ink)', 'stroke-width': 1.8}, s);
    for(const k of 'abc') teks[k] = S('text', {'text-anchor': 'middle', 'font-size': 16, 'font-weight': 700, fill: 'var(--ink)'}, s);
    const kot = el('<div class="geser"></div>'), ga = geser('Sisi a', 2, 5, 1, 3), gb = geser('Sisi b', 2, 5, 1, 2), gs = geser('Sudut di antara a dan b', 60, 120, 5, 70); [ga, gb, gs].forEach(g => kot.appendChild(g)); isi.appendChild(kot);
    const nilai = el('<div class="angka"><div>Luas persegi a + persegi b<b data-ab></b></div><div>Luas persegi c<b data-c></b></div></div>'); isi.appendChild(nilai);
    const der = el('<div class="deret"><button type="button" class="btn primary sm">Catat ke tabel</button><span class="muted" style="font-size:14px">Coba beberapa sudut, lalu ganti panjang sisinya.</span></div>'); isi.appendChild(der);
    const tabel = el('<table class="tabel hidden"><thead><tr><th>Sudut</th><th>a² + b²</th><th>c²</th><th>Selisih</th></tr></thead><tbody></tbody></table>'); isi.appendChild(tabel);
    const kabar = el('<div class="kabar hidden" aria-live="polite"></div>'); isi.appendChild(kabar);
    const v = g => +g.querySelector('input').value, catatan = [];
    let kini;
    // skala hanya bergantung pada a dan b, supaya gambarnya tidak ikut membesar saat sudutnya digeser
    const pas = (a, b) => { let x0 = 0, x1 = a, y1 = 0; for(let t = 60; t <= 120; t += 5){ const r = t * Math.PI / 180, c = Math.cos(r) * b, s = Math.sin(r) * b; x0 = Math.min(x0, c - s, -s); x1 = Math.max(x1, a + s, c + s); y1 = Math.max(y1, s + a - c, s + c, a - c); }
      K = Math.min(344 / (x1 - x0), 304 / (y1 + a)); X = 180 - (x0 + x1) / 2 * K; Y = 160 + (y1 - a) / 2 * K; };
    const segar = () => {
      const a = v(ga), b = v(gb), t = v(gs), r = t * Math.PI / 180, C = [0, 0], B = [a, 0], A = [b * Math.cos(r), b * Math.sin(r)], c2 = a * a + b * b - 2 * a * b * Math.cos(r);
      const px = p => [X + p[0] * K, Y - p[1] * K]; pas(a, b); const per = (p, q) => { const n = [q[1] - p[1], p[0] - q[0]]; return [p, q, [q[0] + n[0], q[1] + n[1]], [p[0] + n[0], p[1] + n[1]]]; };
      const bentuk = {a: per(C, B), b: per(A, C), c: per(B, A)};   // semua menghadap ke luar
      for(const k of 'abc'){ kotak[k].setAttribute('points', P(bentuk[k].map(px))); const m = px([0, 1].map(i => bentuk[k].reduce((j, p) => j + p[i], 0) / 4)); teks[k].setAttribute('x', m[0]); teks[k].setAttribute('y', m[1] + 6); }
      teks.a.textContent = a * a; teks.b.textContent = b * b; teks.c.textContent = tulis(c2, Math.abs(c2 - Math.round(c2)) < 1e-9 ? 0 : 1);
      tiga.setAttribute('points', P([C, B, A].map(px))); siku.setAttribute('d', t === 90 ? `M${X + 11} ${Y} v-11 h-11` : '');
      ga.querySelector('output').textContent = a; gb.querySelector('output').textContent = b; gs.querySelector('output').textContent = t + '°';
      nilai.querySelector('[data-ab]').textContent = a * a + b * b; nilai.querySelector('[data-c]').textContent = teks.c.textContent; kini = {t, ab: a * a + b * b, c2}; lapor(isi, kini);
    };
    kot.oninput = segar; segar();
    der.querySelector('button').onclick = () => {
      if(!catatan.some(x => x.t === kini.t && x.ab === kini.ab && Math.abs(x.c2 - kini.c2) < 1e-9)) catatan.push(kini); if(catatan.length > 6) catatan.shift();
      tabel.classList.remove('hidden'); tabel.tBodies[0].innerHTML = catatan.map(x => { const d = x.c2 - x.ab, sama = Math.abs(d) < 1e-9; return `<tr${sama ? ' style="background:var(--ok-soft)"' : ''}><td>${x.t}°</td><td>${x.ab}</td><td>${tulis(x.c2, sama ? 0 : 1)}</td><td>${sama ? '0' : (d > 0 ? '+' : '') + tulis(d, 1)}</td></tr>`; }).join('');
      const siku = catatan.filter(x => x.t === 90).length, lain = catatan.some(x => x.t !== 90); kabar.classList.toggle('hidden', catatan.length < 2);
      kabar.className = 'kabar' + (catatan.length < 2 ? ' hidden' : siku > 1 && lain ? ' ok' : '');
      kabar.textContent = siku > 1 && lain ? 'Berapa pun panjang sisinya, selisihnya nol hanya saat sudutnya 90°.' : siku ? (lain ? 'Selisihnya nol di 90°. Ganti panjang sisinya, lalu catat lagi di 90°. Masih nol?' : 'Sekarang coba sudut selain 90°.') : 'Belum ada yang selisihnya nol. Coba geser sudutnya lagi.';
    };
  });

  /* ---------- empat segitiga yang sama di dalam persegi (a + b) ---------- */
  buat('geser-segitiga', isi => {
    const a = 3, b = 5, n = a + b, K = 34, O = 14;
    const s = bidang(isi, 300, 300, 'Empat segitiga siku-siku di dalam sebuah persegi. Saat digeser, ruang kosongnya berubah dari satu persegi c menjadi dua persegi a dan b'); s.style.maxWidth = '380px'; s.style.margin = '0 auto';
    const px = p => [O + p[0] * K, O + p[1] * K], tengah = (x, y, t, k) => { const m = px([x, y]); return S('text', {x: m[0], y: m[1] + 8, 'text-anchor': 'middle', 'font-size': 23, 'font-weight': 800, fill: 'var(--ink)', class: k}, s, t); };
    S('rect', {x: O, y: O, width: n * K, height: n * K, fill: 'color-mix(in srgb,var(--warn) 22%,var(--surface))', stroke: 'var(--ink)', 'stroke-width': 2.4}, s);
    const bagian = [
      {p: [[0, 0], [a, 0], [0, b]], ke: [0, 0], dari: 0},
      {p: [[n, n], [b, n], [n, a]], ke: [-b, -a], dari: 0},
      {p: [[0, n], [0, b], [b, n]], ke: [a, 0], dari: 1},
      {p: [[n, 0], [n, a], [a, 0]], ke: [0, b], dari: 2}];
    bagian.forEach(x => x.e = S('polygon', {points: P(x.p.map(px)), fill: 'color-mix(in srgb,var(--c) 45%,var(--surface))', stroke: 'var(--ink)', 'stroke-width': 1.8, 'stroke-linejoin': 'round'}, s));
    const tc = tengah(n / 2, n / 2, 'c²'), ta = tengah(a / 2, b + a / 2, 'a²'), tb = tengah(a + b / 2, b / 2, 'b²');
    const kot = el('<div class="geser"></div>'), g = geser('Geser keempat segitiga', 0, 300, 1, 0), r = g.querySelector('input'); kot.appendChild(g); isi.appendChild(kot);
    const der = el('<div class="deret"><button type="button" class="btn primary sm">Geser otomatis</button></div>'); isi.appendChild(der);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar); let lama = '', pernah = false;
    const segar = () => { const t = +r.value / 100; g.querySelector('output').textContent = Math.round(t / 3 * 100) + '%';
      bagian.forEach(x => { const u = Math.min(1, Math.max(0, t - x.dari)); x.e.setAttribute('transform', `translate(${x.ke[0] * K * u} ${x.ke[1] * K * u})`); });
      tc.style.opacity = t < .02 ? 1 : 0; ta.style.opacity = tb.style.opacity = t > 2.98 ? 1 : 0;
      const k = t < .02 ? 'Yang kosong satu persegi miring. Sisinya adalah sisi miring segitiga, jadi luasnya c².' : t > 2.98 ? 'Yang kosong sekarang dua persegi: a² dan b². Segitiganya tetap empat dan kotak luarnya tetap sama, jadi luas yang kosong juga sama.' : 'Segitiganya hanya digeser. Tidak ada yang dipotong atau ditambah.'; if(k !== lama) kabar.textContent = lama = k; kabar.className = 'kabar' + (t > 2.98 ? ' ok' : ''); pernah = pernah || t > 2.98; lapor(isi, {t, pernah}); };
    r.oninput = segar; segar(); let jalan = 0;
    der.querySelector('button').onclick = () => { cancelAnimationFrame(jalan); const awal = +r.value, akhir = awal > 150 ? 0 : 300, lama = matchMedia('(prefers-reduced-motion:reduce)').matches ? 1 : 2600, m = performance.now(); const f = w => { const u = Math.min(1, (w - m) / lama); r.value = awal + (akhir - awal) * Math.max(0, u); segar(); if(u < 1) jalan = requestAnimationFrame(f); }; jalan = requestAnimationFrame(f); };
  });

  Alat.misi('lemari', {macet: k => k.macet, tegak: k => k.d === 90});
  Alat.misi('persegi', {pas: k => k.t === 90});
  Alat.misi('geser-segitiga', {geser: k => k.pernah});
})();
