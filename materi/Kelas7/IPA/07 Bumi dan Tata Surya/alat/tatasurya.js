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
  // benda di gambar yang bisa ditekan dengan jari atau papan ketik
  const titikTekan = (x, y, r, nama, i, dalam) => `<g role="button" tabindex="0" aria-label="${nama}" data-i="${i}" style="cursor:pointer"><circle cx="${x}" cy="${y}" r="${r}" fill="transparent"/>${dalam}</g>`;
  const dengarkan = (s, fn) => { const ke = e => { const t = e.target.closest('[data-i]'); if(t) fn(+t.dataset.i); }; s.addEventListener('click', ke); s.addEventListener('keydown', e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); ke(e); } }); };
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

  /* ---------- 2. planet dengan skala. Garis tengah (km), jarak (juta km), dan lama setahun (hari) dari lembar fakta NASA ---------- */
  const NAMA = ['Matahari', 'Merkurius', 'Venus', 'Bumi', 'Mars', 'Jupiter', 'Saturnus', 'Uranus', 'Neptunus'], LEBAR = [1391400, 4879, 12104, 12756, 6792, 142984, 120536, 51118, 49528], JAUH = [0, 57.9, 108.2, 149.6, 228, 778.5, 1432, 2867, 4515], SETAHUN = [0, 88, 224.7, 365.25, 687, 4331, 10747, 30589, 59800];
  const bola = (i, x, y, d) => planet(i, x, y, d / (i === 6 ? .393 : .783));   // d garis tengah bolanya; kotak Saturnus memuat cincinnya
  buat('skala', isi => {
    const BUMI = [['Merica', .5], ['Kelereng', 1.5], ['Bola pingpong', 4]], LANTAI = 214, JALAN = 302, X = i => 16 + 326 * JAUH[i] / 4515, s = bidang(isi, 342, 'Atas: Bumi dan benda yang dipilih, diukur dengan penggaris. Bawah: jalan lurus dari Matahari ke benda itu.');
    let p = 3, u = 1, kini = null, henti = null;
    const [dasar, atas] = lapis(s, `<clipPath id="skala-a"><rect y="50" width="360" height="190" rx="10"/></clipPath><rect y="50" width="360" height="190" rx="10" fill="${LANGIT}"/>${bintik(0, 50, 360, 160, 50, 23)}<g class="ukur" clip-path="url(#skala-a)"></g><g class="pilihan"></g><image href="${GAMBAR}jalan.webp" y="${JALAN - 17}" width="360" height="34"/>`), ukur = dasar.querySelector('.ukur'), pilihan = dasar.querySelector('.pilihan');
    isi.appendChild(el('<p style="margin:12px 0 6px;font-weight:600">Bumi dikecilkan menjadi:</p>'));
    const pilih = segmen(isi, 'Bumi dikecilkan menjadi', BUMI.map(b => b[0]), i => { u = i; pindah(); }), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Lebarnya', 'Jarak dari Matahari']);
    const cm = i => LEBAR[i] / LEBAR[3] * BUMI[u][1], sasaran = () => { const b = cm(3), d = cm(p); return {z: p === 3 ? 96 / b : Math.min(128 / Math.max(b, d), (p ? 292 : 250) / (b + d * (p === 6 ? 2.13 : 1))), x: X(p)}; };
    function lukis(z, x, jalan){
      const b = cm(3) * z, d = cm(p) * z, lebar = p === 6 ? d * 2.13 : d, W = p === 3 ? b : b + 26 + lebar + (p ? 0 : 58), x0 = 180 - W / 2, xb = x0 + b / 2, xp = p === 3 ? xb : x0 + b + 26 + lebar / 2, n = [.1, .2, .5, 1, 2, 5, 10, 20, 50, 100].find(v => v * z >= 44) || 200, garis = [];
      for(let i = 0; i * n / 5 * z < 334; i++){ const gx = (13 + i * n / 5 * z).toFixed(1); garis.push(`<path d="M${gx} ${LANTAI}v${i % 5 ? 5 : 9}" stroke="#3b2a07" stroke-width="1.3"/>` + (i % 5 || i * n / 5 * z > 300 ? '' : kata(gx, LANTAI + 21, i ? tulis(i / 5 * n, n < 1 ? 1 : 0) : '0', {w: '#3b2a07', b: 700}))); }
      const nama = (i, xx, dd) => kata(Math.max(34, Math.min(326, xx)), LANTAI - Math.max(dd, 4) - 8, NAMA[i], {w: TINTA, tepi: LANGIT});
      ukur.innerHTML = bola(3, xb, LANTAI - Math.max(b, 2.6) / 2, Math.max(b, 2.6)) + (p === 3 ? '' : bola(p, xp, LANTAI - d / 2, d)) + (p ? '' : sikap(GAMBAR + 'orang-jalan.webp', 174.5 * z / 2, 174.5 * z, 8, `x="${(xp + d / 2 - 12).toFixed(1)}" y="${(LANTAI - 168 * z).toFixed(1)}"`).replace('viewBox="0 ', `viewBox="${4 * 174.5 * z / 2} `)) + nama(3, xb, b) + (p === 3 ? '' : nama(p, xp, d)) + `<rect x="4" y="${LANTAI}" width="352" height="26" fill="#efbf55"/>${garis.join('')}${kata(348, LANTAI + 21, 'cm', {w: '#3b2a07', b: 700, a: 'end'})}`;
      const f = jalan ? Math.floor(x / 5) % 8 : 4;
      atas.innerHTML = kata(180, JALAN + 35, 'Jarak dari Matahari di sepanjang jalan lurus', {w: 'var(--muted)'}) + planet(0, 16, JALAN - 18, 22) + NAMA.map((_, i) => !i || i === p ? '' : i < 5 ? `<circle cx="${X(i).toFixed(1)}" cy="${JALAN - 14}" r="1.6" fill="var(--muted)"/>` : planet(i, X(i), JALAN - 17, i === 6 ? 24 : 14)).join('') + (p ? planet(p, Math.max(26, Math.min(346, X(p))), JALAN - 42, p === 6 ? 40 : 26) : '') + sikap(GAMBAR + 'orang-jalan.webp', 15, 30, 8, `x="${(x - 7.5).toFixed(1)}" y="${JALAN - 27}"`).replace('viewBox="0 ', `viewBox="${f * 15} `);
    }
    function pindah(){
      if(henti) henti(); const t = sasaran(), a = kini || t; pilihan.innerHTML = NAMA.map((n, i) => titikTekan(20 + 40 * i, 24, 20, n, i, `<circle cx="${20 + 40 * i}" cy="24" r="17" fill="${i === p ? 'color-mix(in srgb, var(--w-j) 24%, transparent)' : 'none'}" stroke="${i === p ? J : 'none'}" stroke-width="2"/>` + planet(i, 20 + 40 * i, 24, i === 6 ? 38 : 29))).join('');
      const m = JAUH[p] * 1e6 / LEBAR[3] * BUMI[u][1] / 100, menit = Math.round(m / 5000 * 60), r = LEBAR[p] / LEBAR[3], jalan = menit < 1 ? 'kurang dari satu menit' : menit < 60 ? menit + ' menit' : `${Math.floor(menit / 60)} jam${menit % 60 ? ` ${menit % 60} menit` : ''}`;
      kabar.innerHTML = p === 3 ? '<b>Bumi</b> jadi pembandingnya. Tekan planet lain di atas.' : `Lebar <b>${NAMA[p]}</b> ${tulis(r, r < 1 ? 2 : r < 20 ? 1 : 0)} kali lebar Bumi. ` + (p ? `Berjalan kaki dari Matahari ke sana butuh ${jalan}.` : 'Orang di sampingnya setinggi 160 cm.');
      isiAngka(tulis(cm(p), cm(p) < 20 ? 1 : 0) + ' cm', m < 1000 ? Math.round(m) + ' m' : tulis(m / 1000, 1) + ' km'); lapor(isi, {p, u, m, cm: cm(p)});
      if(!kini || kini.z === t.z && kini.x === t.x){ kini = t; return lukis(t.z, t.x, false); }
      henti = Alat.gerakkan(.8, q => { const e = q / .8, h = e * e * (3 - 2 * e); kini = {z: a.z * (t.z / a.z) ** h, x: a.x + (t.x - a.x) * h}; lukis(kini.z, kini.x, e < 1 && a.x !== t.x); }, () => { henti = null; kini = t; lukis(t.z, t.x, false); });
    }
    dengarkan(dasar, i => { const f = document.activeElement; p = i; pindah(); if(f && f.closest && f.closest('svg')) pilihan.querySelector(`[data-i="${i}"]`).focus(); }); pilih(1); pindah();
  });
  misi('skala', {jupiter: k => k.u === 1 && k.p === 5, matahari: k => k.u === 1 && k.p === 0, jauh: k => k.u === 1 && k.m > 5000});

  /* ---------- 2b. umur di planet lain ---------- */
  buat('umur', isi => {
    const s = bidang(isi, 256, 'Delapan planet, masing-masing mengelilingi Matahari menurut lama setahunnya.'), P = i => [45 + 90 * ((i - 1) % 4), 38 + 126 * (i > 4)], R = 28;
    const [, atas] = lapis(s, `<rect width="360" height="248" rx="10" fill="${LANGIT}"/>${bintik(0, 0, 360, 248, 70, 41)}` + NAMA.map((n, i) => { if(!i) return ''; const [x, y] = P(i); return `<circle cx="${x}" cy="${y}" r="${R}" fill="none" stroke="#46598c" stroke-width="1.6"/>${planet(0, x, y, 18)}${kata(x, y + 50, n, {w: REDUP})}`; }).join(''));
    const g = geser(kotakGeser(isi), 'Umurmu di Bumi', [0, 90, .5, 0], v => tulis(v, v % 1 ? 1 : 0) + ' tahun', () => { berhenti(); gambar(g.v); }), berhenti = putar(isi, () => g.v >= 90 ? 0 : g.v / 90, 16, q => { g.v = Math.round(q * 180) / 2; gambar(q * 90); }), kabar = kabarBaru(isi);
    function gambar(v){
      const umur = SETAHUN.map(h => h ? v * 365.25 / h : 0), baru = umur.map((x, i) => i > 3 && x >= 1 && x % 1 < .06 ? `${NAMA[i]} (ke-${Math.floor(x)})` : '').filter(Boolean);
      atas.innerHTML = umur.map((x, i) => { if(!i) return ''; const [cx, cy] = P(i), f = x % 1, a = 2 * Math.PI * f, px = cx - R * Math.sin(a), py = cy - R * Math.cos(a); return (f > .002 ? `<path d="M${cx} ${cy - R}A${R} ${R} 0 ${f > .5 ? 1 : 0} 0 ${px.toFixed(2)} ${py.toFixed(2)}" fill="none" stroke="#ffb347" stroke-width="3" stroke-linecap="round"/>` : '') + planet(i, px, py, i === 6 ? 30 : 19) + kata(cx, cy + 70, tulis(x, x < 100 ? 1 : 0), {w: x >= 1 && f < .06 && i > 3 ? '#ffb347' : TINTA, b: 800, u: 17}); }).join('');
      kabar.innerHTML = !v ? 'Kamu baru lahir. Geser umurmu, lalu lihat berapa kali tiap planet sudah berkeliling.' : baru.length ? `Baru saja berulang tahun di <b>${baru.join(', ')}</b>.` : umur[8] < 1 && v > 60 ? 'Belum pernah ada orang yang sempat berulang tahun di Neptunus.' : `Di Merkurius kamu sudah berulang tahun ${Math.floor(umur[1])} kali.`; lapor(isi, {v, umur});
    }
    gambar(0);
  });
  const pertama = i => k => k.umur[i] >= 1 && k.umur[i] < 1.06;
  misi('umur', {jupiter: pertama(5), saturnus: pertama(6), uranus: pertama(7)});

  /* ---------- 3. batu masuk ke atmosfer. Perhitungan sederhana: hambatan udara, dan batu yang menguap makin cepat selama masih melesat ---------- */
  const udara = h => 1.29 * Math.exp(-h / 7.5), V0 = 18, DH = .05;   // kepadatan udara (kg/m³) di ketinggian h km, kecepatan masuk (km/detik), langkah hitung (km)
  function jatuh(r, uap){   // jari-jari awal (m) dan mudahnya menguap (detik²/km²); hasilnya [kecepatan, sisa massa, terang] dari 120 km sampai 0
    let v = V0, m = 1, puncak = 0; const L = [];
    for(let i = 0; i <= 120 / DH; i++){
      const h = 120 - i * DH, R = r * Math.cbrt(Math.max(m, 1e-7)), akhir = Math.min(v, Math.sqrt(8 * R * 3000 * 9.8 / (3 * udara(h))) / 1000), w = Math.max(akhir, v * Math.exp(-.5 * udara(h) * 3 / (4 * R * 3000) * DH * 1000 / Math.SQRT1_2)), n = w > 3 ? Math.min(m, Math.exp(-uap * (V0 * V0 - w * w) / 2)) : m, c = (m - n) * v ** 3;
      L.push([w, n, c]); puncak = Math.max(puncak, c); v = w; m = n;
    }
    L.forEach(q => { q[2] /= puncak; }); return L;
  }
  const lingkaranIsi = (nama, warna) => `<radialGradient id="${nama}">${warna.map(([o, w, k]) => `<stop offset="${o}" stop-color="${w}" stop-opacity="${k}"/>`).join('')}</radialGradient>`;
  buat('jatuh', isi => {
    const BATU = [['Pasir', '1 mm', .0005, .1], ['Kerikil', '5 cm', .025, .042], ['Bongkah', '1,5 m', .75, .02]].map(b => ({nama: b[0], lebar: b[1], L: jatuh(b[2], b[3])})), Y = h => 12 + 3.45 * (120 - h), X = h => 46 + (120 - h) * 1.05, LUP = [236, 128, 62];
    let j = 0; const s = bidang(isi, 460, 'Langit dari ketinggian 120 km sampai tanah. Batu jatuh miring dari kiri atas; kaca pembesar di kanan menunjukkan sisanya.');
    const [, atas] = lapis(s, `<defs><linearGradient id="jatuh-langit" x1="0" y1="0" x2="0" y2="1">${[[0, '#04060f'], [.2, '#070d22'], [.45, '#122a5c'], [.68, '#2f66ab'], [.86, '#86bbea'], [1, '#cbe6f8']].map(([o, w]) => `<stop offset="${o}" stop-color="${w}"/>`).join('')}</linearGradient>${lingkaranIsi('jatuh-nyala', [[0, '#fff', 1], [.25, '#ffe9a8', .95], [.6, '#ff9a3c', .45], [1, '#ff7a1c', 0]])}<clipPath id="jatuh-tanah"><rect y="365" width="360" height="90"/></clipPath><clipPath id="jatuh-lup"><circle cx="${LUP[0]}" cy="${LUP[1]}" r="${LUP[2]}"/></clipPath><clipPath id="jatuh-bingkai"><rect width="360" height="452" rx="10"/></clipPath></defs><g clip-path="url(#jatuh-bingkai)"><rect width="360" height="452" fill="url(#jatuh-langit)"/>${bintik(0, 0, 360, 170, 60, 77)}<image href="${GAMBAR}tanah-langit.webp" y="322" width="360" height="130" clip-path="url(#jatuh-tanah)"/></g>${[120, 100, 80, 60, 40, 20].map(h => `<path d="M344 ${Y(h)}h10" stroke="#fff" stroke-width="1.6"/>` + kata(340, Y(h) + 5, h + ' km', {a: 'end', w: '#fff', tepi: 'rgba(8,16,40,.55)'})).join('')}`);
    const pilih = segmen(isi, 'Ukuran batunya', BATU.map(b => b.nama), i => { j = i; berhenti(); gambar(); }), g = geser(kotakGeser(isi), 'Turunkan batunya', [0, 120, 1, 0], v => 120 - v + ' km', () => { berhenti(); gambar(); }), berhenti = putar(isi, () => g.v >= 120 ? 0 : g.v / 120, 9, q => { g.v = Math.round(q * 120); gambar(120 * q); }), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Kecepatan', 'Sisa batunya']);
    function gambar(d = g.v){
      const L = BATU[j].L, h = 120 - d, ambil = t => L[Math.min(L.length - 1, Math.max(0, Math.round((120 - t) / DH)))], [v, m, c] = ambil(h), habis = m < .002, sampai = h <= 0 && !habis, menyala = c > .1, padam = !habis && !menyala && m < .97, x = X(h), y = Y(h), k = Math.cbrt(m), w = [84, 92, 100][j] * k;
      let ekor = ''; for(let t = Math.min(120, h + 34); t > h + .01; t -= 1.4){ const e = ambil(t)[2] * (1 - (t - h) / 34); if(e > .015) ekor += `<path d="M${X(t).toFixed(1)} ${Y(t).toFixed(1)}L${X(Math.max(h, t - 1.7)).toFixed(1)} ${Y(Math.max(h, t - 1.7)).toFixed(1)}" stroke="#ffe2a0" stroke-width="${(1.4 + 4.2 * e).toFixed(1)}" stroke-linecap="round" opacity="${Math.min(1, e * 1.3).toFixed(2)}"/>`; }
      const batu = (bx, by, u) => sikap(GAMBAR + 'batu-angkasa.webp', u, u, 4, `x="${(bx - u / 2).toFixed(1)}" y="${(by - u / 2).toFixed(1)}"`).replace('viewBox="0 ', `viewBox="${j * u} `), [lx, ly, lr] = LUP, sudut = Math.atan2(3.45, 1.05), dx = Math.cos(sudut), dy = Math.sin(sudut);
      const panas = menyala ? `<g transform="translate(${lx} ${ly}) rotate(${sudut * 180 / Math.PI})"><ellipse cx="${(w * .30).toFixed(1)}" rx="${(w * .58).toFixed(1)}" ry="${(w * .72).toFixed(1)}" fill="url(#jatuh-nyala)" opacity="${(.3 + .6 * c).toFixed(2)}"/>${[-.34, -.12, .12, .34].map(q => `<path d="M${(-w * .25).toFixed(1)} ${(q * w).toFixed(1)}L${(-w * (.55 + .5 * c)).toFixed(1)} ${(q * w * 1.15).toFixed(1)}" stroke="#ffb35a" stroke-width="3" stroke-linecap="round" opacity="${(.25 + .6 * c).toFixed(2)}"/>`).join('')}</g>` : '';
      const debu = habis ? Array.from({length: 14}, (_, i) => `<circle cx="${(lx - 34 + (i * 37) % 70).toFixed(0)}" cy="${(ly - 30 + (i * 53) % 62).toFixed(0)}" r="${1 + i % 3 * .5}" fill="#cdbfae" opacity=".8"/>`).join('') : '';
      atas.innerHTML = ekor + (menyala ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(5 + 13 * c).toFixed(1)}" fill="url(#jatuh-nyala)"/>` : '') + (habis ? '' : sampai ? `<ellipse cx="${x}" cy="${y + 3}" rx="12" ry="3.6" fill="#6b4a2c"/>` + batu(x, y - 2, 17) : `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.4" fill="#e8dccb" stroke="#3b2f22" stroke-width=".8"/>`) + (habis ? '' : `<path d="M${(x + 6 * Math.sign(lx - x)).toFixed(1)} ${y.toFixed(1)}L${(lx + (x - lx) / Math.hypot(x - lx, y - ly) * lr).toFixed(1)} ${(ly + (y - ly) / Math.hypot(x - lx, y - ly) * lr).toFixed(1)}" stroke="#fff" stroke-width="1.3" stroke-dasharray="3 4" opacity=".7"/>`) + `<circle cx="${lx}" cy="${ly}" r="${lr}" fill="#0b1430"/><g clip-path="url(#jatuh-lup)">${debu}${habis ? '' : batu(lx, ly, w)}${panas}</g><circle cx="${lx}" cy="${ly}" r="${lr}" fill="none" stroke="#d5dbea" stroke-width="4"/>` + kata(lx, ly + lr + 18, habis ? 'habis' : 'lebar awal ' + BATU[j].lebar, {w: '#fff', tepi: 'rgba(8,16,40,.55)'});
      kabar.innerHTML = habis ? '<b>Meteor</b> itu sudah padam. Batunya habis menguap, tinggal debu halus.' : sampai ? '<b>Meteorit.</b> Sisa batunya sampai ke tanah.' : menyala ? '<b>Meteor.</b> Udara di depannya termampatkan dan menjadi sangat panas. Permukaan batunya menguap sambil bercahaya.' : padam ? 'Cahayanya padam. Batunya sudah melambat dan jatuh seperti batu biasa.' : '<b>Meteoroid.</b> Udaranya masih terlalu tipis, jadi belum ada cahaya.';
      isiAngka(habis ? '–' : v < 1 ? Math.round(v * 1000 / 10) * 10 + ' m/s' : tulis(v, 1) + ' km/s', habis ? 'habis' : tulis(m * 100, m < .1 ? 1 : 0) + '%'); lapor(isi, {j, h, c, habis, sampai});
    }
    pilih(0); gambar();
  });
  misi('jatuh', {nyala: k => k.j === 0 && k.c > .25, habis: k => k.j === 1 && k.habis, sampai: k => k.sampai});

  /* ---------- 3b. komet dan ekornya. Orbit contoh: jarak rata-rata 3 satuan astronomi, kelonjongan 0,8 ---------- */
  buat('komet', isi => {
    const A = 3, E = .8, B = A * .6, K = 41, M = [122, 140], TAHUN = A ** 1.5, s = bidang(isi, 272, 'Komet mengelilingi Matahari di orbit yang sangat lonjong. Kaca pembesar di kanan atas menunjukkan intinya.');
    const di = u => [M[0] - K * A * (Math.cos(u) - E), M[1] + K * B * Math.sin(u)], jarak = u => A * (1 - E * Math.cos(u)), cari = t => { let u = t; for(let i = 0; i < 12; i++) u -= (u - E * Math.sin(u) - t) / (1 - E * Math.cos(u)); return u; };
    const [, atas] = lapis(s, `<defs>${lingkaranIsi('komet-kabut', [[0, '#f4fbff', .95], [.3, '#cfeaff', .6], [1, '#9fd0ff', 0]])}<clipPath id="komet-lup"><circle cx="312" cy="46" r="38"/></clipPath><clipPath id="komet-bingkai"><rect width="360" height="264" rx="10"/></clipPath></defs><rect width="360" height="264" rx="10" fill="${LANGIT}"/>${bintik(0, 0, 360, 264, 90, 5)}<circle cx="${M[0]}" cy="${M[1]}" r="${K}" fill="none" stroke="#5a75b8" stroke-width="1.4" stroke-dasharray="3 4"/><path d="M${Array.from({length: 91}, (_, i) => di(i * 4 * RAD).map(v => v.toFixed(1)).join(' ')).join('L')}Z" fill="none" stroke="#7f95cc" stroke-width="1.6"/>${planet(0, ...M, 30)}${kata(M[0] + 6, M[1] + K + 17, 'orbit Bumi', {w: REDUP, tepi: LANGIT})}`);
    const g = geser(kotakGeser(isi), 'Waktu', [0, 360, 3, 141], v => tulis((v * RAD + E * Math.sin(v * RAD)) / (2 * Math.PI) * TAHUN, 1) + ' tahun', () => { berhenti(); gambar(); }), mulai = v => { const u = Math.PI + v * RAD; return (u - E * Math.sin(u) - Math.PI) / (2 * Math.PI); }, berhenti = putar(isi, () => g.v >= 360 ? 0 : mulai(g.v), 12, q => { const u = cari(Math.PI + q * 2 * Math.PI); g.v = Math.round((u - Math.PI) / RAD / 3) * 3; gambar((u - Math.PI) / RAD); }), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Jarak dari Matahari', 'Kecepatan']);
    function gambar(v = g.v){
      const u = Math.PI + v * RAD, r = jarak(u), [x, y] = di(u), [x2, y2] = di(u + .02), G = Math.hypot(x2 - x, y2 - y), gx = (x2 - x) / G, gy = (y2 - y) / G, L = r < 3 ? 92 * (.6 / r) ** 1.35 * Math.min(1, (3 - r) / .8) : 0, ux = (x - M[0]) / (K * r), uy = (y - M[1]) / (K * r), cepat = 29.78 * Math.sqrt(2 / r - 1 / A), menjauh = Math.sin(u) > 0 && v > 180 && v < 360, n = q => q.toFixed(1);
      // ekor gas lurus menjauhi Matahari; ekor debu melengkung ke belakang gerak kometnya
      const P = Array.from({length: 13}, (_, i) => { const q = i / 12; return [x + ux * L * .86 * q - gx * L * .34 * q * q, y + uy * L * .86 * q - gy * L * .34 * q * q, 2.2 + L * .13 * q]; }), sisi = t => P.map((q, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(12, i + 1)], H = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return `${n(q[0] - t * (b[1] - a[1]) / H * q[2])} ${n(q[1] + t * (b[0] - a[0]) / H * q[2])}`; });
      const ekor = L > 2 ? `<defs><linearGradient id="komet-debu" gradientUnits="userSpaceOnUse" x1="${n(x)}" y1="${n(y)}" x2="${n(P[12][0])}" y2="${n(P[12][1])}"><stop offset="0" stop-color="#fff1cf" stop-opacity=".95"/><stop offset="1" stop-color="#ffd98f" stop-opacity="0"/></linearGradient><linearGradient id="komet-gas" gradientUnits="userSpaceOnUse" x1="${n(x)}" y1="${n(y)}" x2="${n(x + ux * L)}" y2="${n(y + uy * L)}"><stop offset="0" stop-color="#8fd3ff"/><stop offset="1" stop-color="#5fb4ff" stop-opacity="0"/></linearGradient></defs><path d="M${sisi(1).join('L')}L${sisi(-1).reverse().join('L')}Z" fill="url(#komet-debu)"/><path d="M${n(x)} ${n(y)}L${n(x + ux * L)} ${n(y + uy * L)}" stroke="url(#komet-gas)" stroke-width="3.4" stroke-linecap="round"/>` : '', aktif = L / 92, W = 62;
      atas.innerHTML = `<g clip-path="url(#komet-bingkai)">${ekor}</g>` + (L > 2 ? `<circle cx="${n(x)}" cy="${n(y)}" r="${n(4 + 7 * aktif)}" fill="url(#komet-kabut)"/>` : '') + `<circle cx="${n(x)}" cy="${n(y)}" r="2.6" fill="#e9eef7"/>` + Alat.panah(x + gx * 7, y + gy * 7, x + gx * (16 + cepat * .62), y + gy * (16 + cepat * .62), '#63d69a', 3.2) + `<circle cx="312" cy="46" r="38" fill="#0a1024"/><g clip-path="url(#komet-lup)">` + (L > 2 ? `<circle cx="312" cy="46" r="${n(30 + 22 * aktif)}" fill="url(#komet-kabut)" opacity="${n(.35 + .6 * aktif)}"/>${[-.7, -.25, .2, .65, 1.1].map((q, i) => { const a = Math.atan2(M[1] - y, M[0] - x) + q - .2; return `<path d="M${n(312 + 16 * Math.cos(a))} ${n(46 + 16 * Math.sin(a))}l${n((10 + 16 * aktif) * Math.cos(a))} ${n((10 + 16 * aktif) * Math.sin(a))}" stroke="#eaf6ff" stroke-width="${2 + i % 2}" stroke-linecap="round" opacity="${n(.3 + .6 * aktif)}"/>`; }).join('')}` : '') + sikap(GAMBAR + 'batu-angkasa.webp', W, W, 4, `x="${312 - W / 2}" y="${46 - W / 2}"`).replace('viewBox="0 ', `viewBox="${3 * W} `) + '</g><circle cx="312" cy="46" r="38" fill="none" stroke="#d5dbea" stroke-width="3"/>' + kata(312, 99, 'intinya', {w: REDUP, tepi: LANGIT}) + kata(10, 20, 'Panah hijau: arah gerak', {w: '#8fe3b8', a: 'start', tepi: LANGIT});
      kabar.innerHTML = L < 2 ? 'Intinya beku. Komet ini belum punya ekor.' : r < .68 ? 'Paling dekat dengan Matahari. Esnya paling banyak menguap, jadi ekornya paling panjang.' : menjauh ? 'Komet bergerak menjauhi Matahari, dan ekornya berada <b>di depan</b>.' : 'Es di permukaannya menguap dan membawa debu. Ekornya tertinggal di belakang.';
      isiAngka(tulis(Math.round(r * 149.6)) + ' juta km', tulis(cepat, 0) + ' km/s'); lapor(isi, {r, L, menjauh});
    }
    gambar();
  });
  misi('komet', {beku: k => k.L < 2, panjang: k => k.r < .68, depan: k => k.menjauh && k.L > 12 && k.r > .68});
})();
