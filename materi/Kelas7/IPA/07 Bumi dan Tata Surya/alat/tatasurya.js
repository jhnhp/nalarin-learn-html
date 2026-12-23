/* Alat bab Bumi dan Tata Surya: pelajaran 1 sampai 3. Letak Bumi dan Mars dihitung dari unsur orbit rata-rata JPL (epoch J2000). */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, sikap} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_tatasurya7.py dan adegan_bumi7.py
  const J = 'var(--w-j)', RAD = Math.PI / 180;
  const LANGIT = '#0c1530', TINTA = '#eef3ff', REDUP = '#a9b6d8';   // panel langit malam, sama di tema terang dan gelap
  const kata = (x, y, t, k = {}) => `<text x="${x}" y="${y}" font-size="${k.u || 13}" font-weight="${k.b || 600}" fill="${k.w || 'var(--ink)'}" text-anchor="${k.a || 'middle'}"${k.tepi ? ` paint-order="stroke" stroke="${k.tepi}" stroke-width="4" stroke-linejoin="round"` : ''}>${t}</text>`;
  const planet = (i, x, y, w, k = '') => sikap(GAMBAR + 'planet.webp', w, w, 9, `x="${(x - w / 2).toFixed(1)}" y="${(y - w / 2).toFixed(1)}" ${k}`).replace('viewBox="0 ', `viewBox="${i * w} `);   // 0 Matahari, 1 Merkurius, … 8 Neptunus
  const kabarBaru = isi => { const p = el('<p aria-live="polite" style="margin:10px 0 0;min-height:3em"></p>'); isi.appendChild(p); return p; };
  const kotakGeser = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, nama, fn) => { const d = el(`<div class="deret"><button type="button" class="btn">${nama}</button></div>`); isi.appendChild(d); d.firstElementChild.onclick = fn; return d.firstElementChild; };
  // bintang kecil yang letaknya selalu sama
  const bintik = (x0, y0, w, h, n, benih = 7) => { let a = benih; const r = () => (a = a * 16807 % 2147483647) / 2147483647; return Array.from({length: n}, () => `<circle cx="${(x0 + w * r()).toFixed(1)}" cy="${(y0 + h * r()).toFixed(1)}" r="${(.4 + .8 * r() ** 3).toFixed(2)}" fill="#dfe8ff" opacity="${(.3 + .5 * r()).toFixed(2)}"/>`).join(''); };
  const putar = (isi, tampilJalan, lama, fn) => {   // tombol Jalankan / Berhenti
    let henti = null; const b = tombol(isi, 'Jalankan', () => { if(henti){ henti(); henti = null; b.textContent = 'Jalankan'; return; } b.textContent = 'Berhenti'; const awal = tampilJalan(); henti = Alat.gerakkan(lama * (1 - awal), t => fn(awal + t / lama), () => { henti = null; b.textContent = 'Jalankan'; }); }); return () => { if(henti){ henti(); henti = null; b.textContent = 'Jalankan'; } };
  };

  /* ---------- 1. Bumi menyalip Mars ---------- */
  const ORBIT = {bumi: [1.00000261, .01671123, 100.46457166, 35999.37244981, 102.93768193, .32327364, 0, 0, 0], mars: [1.52371034, .0933941, -4.55343205, 19140.30268499, -23.94362959, .44441088, 1.84969142, 49.55953891, -.29257343]};
  function letak(o, jd){   // koordinat ekliptika terhadap Matahari, dalam satuan astronomi
    const T = (jd - 2451545) / 36525, [a, e, L0, L1, w0, w1, inc, n0, n1] = o, w = w0 + w1 * T, n = n0 + n1 * T; let M = (((L0 + L1 * T - w) % 360) + 540) % 360 - 180, E = M * RAD; for(let i = 0; i < 8; i++) E = M * RAD + e * Math.sin(E);
    const x = a * (Math.cos(E) - e), y = a * Math.sqrt(1 - e * e) * Math.sin(E), p = (w - n) * RAD, N = n * RAD, I = inc * RAD, u = x * Math.cos(p) - y * Math.sin(p), v = x * Math.sin(p) + y * Math.cos(p);
    return [u * Math.cos(N) - v * Math.cos(I) * Math.sin(N), u * Math.sin(N) + v * Math.cos(I) * Math.cos(N), v * Math.sin(I)];
  }
  const AWAL = 2461345.5, HARI = 236;   // 1 November 2026 pukul 07.00 WIB; ujungnya 25 Juni 2027
  const mars = h => { const b = letak(ORBIT.bumi, AWAL + h), m = letak(ORBIT.mars, AWAL + h), d = [0, 1, 2].map(i => m[i] - b[i]), j = Math.hypot(...d); return {b, m, j, bujur: Math.atan2(d[1], d[0]) / RAD, lintang: Math.asin(d[2] / j) / RAD}; };
  const BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
  const tanggal = h => { const d = new Date(Date.UTC(2026, 10, 1 + h)); return `${d.getUTCDate()} ${BULAN[d.getUTCMonth()]} ${d.getUTCFullYear()}`; };
  // bintang di dekat Mars waktu itu: bujur dan lintang ekliptika (J2000), terang
  const SINGA = [[149.83, .46, 3.2], [149.6, 8.81, 2.6], [147.9, 4.87, 1.9], [152.55, 5.9, .9], [162.3, 9.67, 1.9], [161.3, 6.1, 1.2], [157.7, .15, 1.3], [143.2, .4, 1.2], [140.4, -2.2, 1], [133.6, -5.1, 1.2], [128.7, .07, 1.2], [127.5, 3.2, 1.2], [132.3, 7.3, 1], [168.6, 1.3, 1.1], [171.0, -4.4, 1]];
  buat('mundur', isi => {
    const PX = 66, C = [180, 103], B0 = 150.5, X = b => 180 + 6.7 * (b - 149), Y = l => 310 + 6.7 * (l - 3);   // orbit dilihat dari utara; langitnya seperti dari Indonesia sambil menghadap ke utara: timur di kanan, utara di bawah
    const s = bidang(isi, 362, 'Atas: orbit Bumi dan Mars dilihat dari atas, dengan garis pandang dari Bumi ke Mars. Bawah: letak Mars di antara bintang, seperti yang terlihat dari Bumi.');
    const di = p => { const r = Math.hypot(p[0], p[1]) * PX, a = Math.atan2(p[1], p[0]) - B0 * RAD; return [C[0] + r * Math.sin(a), C[1] + r * Math.cos(a)]; };
    const jalur = (o, lama) => `<path d="M${Array.from({length: 121}, (_, i) => di(letak(o, AWAL + lama * i / 120)).map(v => v.toFixed(1)).join(' ')).join('L')}Z" fill="none" stroke="#5a75b8" stroke-width="1.6"/>`;
    const [, atas] = lapis(s, `<clipPath id="mundur-a"><rect width="360" height="246" rx="10"/></clipPath><clipPath id="mundur-b"><rect y="254" width="360" height="106" rx="10"/></clipPath><rect width="360" height="246" rx="10" fill="${LANGIT}"/><rect y="254" width="360" height="106" rx="10" fill="${LANGIT}"/><g clip-path="url(#mundur-a)">${bintik(0, 0, 360, 246, 60)}${jalur(ORBIT.bumi, 365.26)}${jalur(ORBIT.mars, 686.98)}</g>${planet(0, ...C, 58)}<g clip-path="url(#mundur-b)">${bintik(0, 254, 360, 106, 70, 91)}${SINGA.map(([b, l, r]) => `<circle cx="${X(b).toFixed(1)}" cy="${Y(l).toFixed(1)}" r="${r}" fill="#fff"/>`).join('')}</g>` + kata(10, 20, 'Dilihat dari atas', {a: 'start', w: TINTA, b: 700}) + kata(10, 272, 'Dilihat dari Bumi', {a: 'start', w: TINTA, b: 700}) + kata(X(149.83) + 5, Y(.46) - 6, 'Regulus', {w: REDUP, a: 'start'}));
    const kot = kotakGeser(isi), g = geser(kot, 'Tanggal', [0, HARI, 1, 0], tanggal, () => { berhenti(); gambar(); }), berhenti = putar(isi, () => g.v >= HARI ? 0 : g.v / HARI, 13, q => { g.v = Math.round(q * HARI); gambar(); }), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Jarak Bumi ke Mars', 'Gerak Mars di langit']);
    function gambar(){
      const h = g.v, k = mars(h), laju = mars(h + 1).bujur - mars(h - 1).bujur, arah = Math.abs(laju) < .05 ? 0 : Math.sign(laju), [bx, by] = di(k.b), [mx, my] = di(k.m), L = Math.hypot(mx - bx, my - by), ux = (mx - bx) / L, uy = (my - by) / L, t = Math.min(uy > .01 ? (240 - by) / uy : 400, ux > .01 ? (350 - bx) / ux : 400, ux < -.01 ? (10 - bx) / ux : 400);
      const jejak = Array.from({length: Math.floor(h / 7) + 1}, (_, i) => mars(i * 7)).map(q => `<circle cx="${X(q.bujur).toFixed(1)}" cy="${Y(q.lintang).toFixed(1)}" r="2.1" fill="#ff8a5c"/>`).join('');
      atas.innerHTML = `<g clip-path="url(#mundur-a)">${Alat.panah(bx, by, bx + ux * t, by + uy * t, '#ffb347', 2.4)}</g>${planet(3, bx, by, 27)}${planet(4, mx, my, 21)}` + kata(bx + (bx < 180 ? -14 : 14), by + 4, 'Bumi', {w: TINTA, a: bx < 180 ? 'end' : 'start', tepi: LANGIT}) + kata(mx + (mx < 180 ? -12 : 12), my + (my > 205 ? 1 : 4), 'Mars', {w: TINTA, a: mx < 180 ? 'end' : 'start', tepi: LANGIT}) + `<g clip-path="url(#mundur-b)">${jejak}${planet(4, X(k.bujur), Y(k.lintang), 17)}${arah ? Alat.panah(X(k.bujur) + arah * 8, Y(k.lintang) - arah * 16, X(k.bujur) + arah * 36, Y(k.lintang) - arah * 16, arah > 0 ? '#7fd0ff' : '#ffb347', 3.4) : ''}</g>`;
      kabar.textContent = arah < 0 ? 'Bumi sedang menyalip. Garis pandangnya berayun ke kiri, jadi Mars tampak mundur, padahal di orbitnya ia tetap maju.' : arah === 0 ? 'Garis pandangnya sebentar tidak berayun. Mars tampak diam di antara bintang.' : h < 90 ? 'Bumi mengejar Mars dari belakang. Garis pandangnya berayun ke kanan.' : 'Bumi sudah jauh di depan. Garis pandangnya berayun ke kanan lagi.';
      isiAngka(tulis(Math.round(k.j * 149.5979)) + ' juta km', arah > 0 ? 'maju' : arah < 0 ? 'mundur' : 'diam'); lapor(isi, {h, arah, j: k.j});
    }
    gambar();
  });
  misi('mundur', {mundur: k => k.arah < 0, dekat: k => k.j < .6785, maju: k => k.arah > 0 && k.h > 140});

  /* ---------- 1b. Venus di dua model ---------- */
  buat('venus', isi => {
    let model = 0; const lihat = [new Set(), new Set()], terang = [0, 0], M = [104, 92], R = 71, RB = 60, s = bidang(isi, 242, 'Kiri: letak Matahari, Venus, dan Bumi. Kanan: Venus seperti yang terlihat di teleskop.');
    const [, atas] = lapis(s, `<rect width="208" height="232" rx="10" fill="${LANGIT}"/>${bintik(0, 0, 208, 232, 44)}<circle cx="284" cy="104" r="71" fill="#0a0f1f" stroke="#7b8296" stroke-width="7"/><circle cx="284" cy="104" r="76" fill="none" stroke="#c9ced8" stroke-width="2"/>`);
    const pilih = segmen(isi, 'Yang ada di pusat', ['Matahari di pusat', 'Bumi di pusat'], i => { model = i; gambar(); }), g = geser(kotakGeser(isi), 'Letak Venus di lingkarannya', [0, 360, 5, 90], v => v + '°', () => { berhenti(); gambar(); }), berhenti = putar(isi, () => g.v >= 360 ? 0 : g.v / 360, 11, q => { g.v = Math.round(q * 72) * 5; gambar(); }), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Bagian yang terang', 'Terbesar sejauh ini']);
    function gambar(){
      const a = g.v * RAD, B = model ? [104, 206] : [104, 197], S = model ? [104, 30] : M, V = model ? [104 + RB * Math.sin(a), 116 + RB * Math.cos(a)] : [M[0] + R * Math.sin(a), M[1] + R * Math.cos(a)];
      const vs = [S[0] - V[0], S[1] - V[1]], vb = [B[0] - V[0], B[1] - V[1]], j = Math.hypot(...vb), kos = (vs[0] * vb[0] + vs[1] * vb[1]) / (Math.hypot(...vs) * j), f = (1 + kos) / 2, r = 44 * (model ? 30 : 34) / j, sisi = V[0] > 104.5 ? -1 : 1;
      lihat[model].add(Math.round(g.v / 30) % 12); terang[model] = Math.max(terang[model], f); const X = 284, Y = 104, n = v => v.toFixed(2);
      // bagian terang: setengah lingkaran di sisi Matahari, lalu batas gelap-terang berbentuk setengah elips
      const fase = `M${X} ${n(Y - r)}A${n(r)} ${n(r)} 0 0 ${sisi > 0 ? 1 : 0} ${X} ${n(Y + r)}A${n(Math.max(.01, Math.abs(kos) * r))} ${n(r)} 0 0 ${(kos > 0) === (sisi > 0) ? 1 : 0} ${X} ${n(Y - r)}Z`;
      const garis = (p, q, w, putus = '') => `<path d="M${n(p[0])} ${n(p[1])}L${n(q[0])} ${n(q[1])}" stroke="${w}" stroke-width="2"${putus}/>`;
      atas.innerHTML = (model ? `<circle cx="104" cy="206" r="90" fill="none" stroke="#5a75b8" stroke-width="1.4" stroke-dasharray="3 4" clip-path="inset(0)"/><circle cx="104" cy="116" r="${RB}" fill="none" stroke="#5a75b8" stroke-width="1.6"/>` : `<circle cx="104" cy="92" r="${R}" fill="none" stroke="#5a75b8" stroke-width="1.6"/><path d="M14 146A105 105 0 0 0 194 146" fill="none" stroke="#5a75b8" stroke-width="1.6"/>`) + garis(S, V, '#ffd34d') + garis(V, B, '#8fd3ff', ' stroke-dasharray="4 4"') + planet(0, ...S, model ? 40 : 46) + planet(2, ...V, 24) + planet(3, ...B, 26) + kata(B[0] + 16, B[1] + (model ? 14 : 18), 'Bumi', {w: TINTA, a: 'start', tepi: LANGIT}) + (Math.abs(V[0] - 104) > 48 ? kata(V[0], V[1] + (V[1] < 116 ? -16 : 24), 'Venus', {w: TINTA, tepi: LANGIT}) : kata(V[0] + (V[0] < 104 ? -14 : 14), V[1] + 4, 'Venus', {w: TINTA, a: V[0] < 104 ? 'end' : 'start', tepi: LANGIT})) + kata(S[0] + (model ? 20 : 0), S[1] + (model ? 4 : 30), 'Matahari', {w: TINTA, a: model ? 'start' : 'middle', tepi: LANGIT}) + `<circle cx="${X}" cy="${Y}" r="${n(r)}" fill="#1b2136"/><path d="${fase}" fill="#fff3cf"/>` + kata(284, 204, 'Di teleskop', {b: 700});
      kabar.textContent = f < .03 ? 'Sisi terangnya membelakangi Bumi, jadi Venus tidak terlihat.' : f < .3 ? 'Venus berada di antara kita dan Matahari. Yang terlihat hanya sabit.' : f < .7 ? 'Kita melihat kira-kira separuh sisi terangnya.' : 'Venus berada di seberang Matahari. Sisi terangnya menghadap kita, tetapi tampak kecil karena jauh.';
      isiAngka(Math.round(f * 100) + '%', Math.round(terang[model] * 100) + '%'); lapor(isi, {model, f, r, putaran: lihat[1].size});
    }
    pilih(0); gambar();
  });
  misi('venus', {sabit: k => !k.model && k.f > .02 && k.f < .25, penuh: k => !k.model && k.f > .95, buntu: k => k.model === 1 && k.putaran >= 11});
})();
