/* Alat bab Kinematika. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_kinematika.py.
   Pelajaran 1-4: acuan, pulang-pergi, pengamat, perahu.
   Warna: biru lintasan, jingga perpindahan, hijau kecepatan, merah bata percepatan, ungu posisi dan resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, goyang, lapis, panah, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', A = 'var(--w-h)', R = 'var(--w-r)', SAMAR = 'var(--muted)', SALAH = 'var(--bad)', GELAP = '#0a0f2c';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const garis = (d, w, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`;
  // "Δr = −300î + 400ĵ" dan "30 km/jam" pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (m|km|cm|s|jam|menit|detik|petak)\b/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t]) => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const kurung = v => v < 0 ? `(${desimal(v)})` : desimal(v);
  // vektor dalam komponen: "−300î + 400ĵ"
  const vek = (a, b, maks = 1) => `${desimal(a, maks)}î ${b < 0 ? '−' : '+'} ${desimal(Math.abs(b), maks)}ĵ`;

  /* ---------- 1. posisi dari tiga titik acuan, satu petak 100 m ---------- */
  buat('acuan', isi => {
    const T = [['Masjid', 1, 2, 36, 214], ['Sekolah', 8, 3, 324, 178], ['Pasar', 4, 5, 183, 33]], X = a => 18 + 36 * a, Y = b => 234 - 36 * b, bersih = () => { jalur = [[6, 1]]; arah = 0; lihat = new Set([n]); };
    let n = 0, jalur, arah, lihat; bersih();
    const pilih = segmen(isi, 'Titik acuan', T.map(t => t[0]), i => { n = i; lihat.add(i); segar(); }), s = bidang(isi, 252, 'Peta kota berpetak dengan masjid, sekolah, dan pasar. Panah ungu menunjukkan posisi awal dan akhir ojek dari titik acuan, dan panah jingga perpindahannya'); s.style.marginTop = '12px';
    const [, atas] = lapis(s, gambar('peta', 0, 0, 360, 252)), jalan = (dx, dy, sudut) => () => { const [x, y] = jalur[jalur.length - 1], a = x + dx, b = y + dy; if(a < 0 || a > 9 || b < 0 || b > 6) return goyang(s); jalur.push([a, b]); arah = sudut; lihat = new Set([n]); segar(); };
    deret(isi, ['← Barat', jalan(-1, 0, 180)], ['Timur →', jalan(1, 0, 0)], ['↑ Utara', jalan(0, 1, -90)], ['↓ Selatan', jalan(0, -1, 90)], ['Ulang', () => { bersih(); segar(); }]);
    const t = el('<table class="tabel"><thead><tr><th scope="col">Dalam meter</th><th scope="col">timur (î)</th><th scope="col">utara (ĵ)</th></tr></thead><tbody></tbody></table>'); isi.appendChild(t);
    const angka = hasil(isi, ['Jarak', 'Besar Δr']), kata = kabar(isi), m = v => rapat(tulis(v * 100) + ' m');
    // nama vektor di samping tengah panahnya, di sisi yang menjauhi titik hindar
    const nama = ([x0, y0], [x1, y1], [hx, hy], h, w) => { const L = Math.hypot(x1 - x0, y1 - y0); if(!L) return ''; const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, u = -(y1 - y0) / L, v = (x1 - x0) / L, sisi = u * (hx - mx) + v * (hy - my) > 0 ? -14 : 14; return teks(mx + u * sisi, my + v * sisi + 5, h, warna(w, 'font-size:16px')); };
    function segar(){
      const [, ox, oy] = T[n], [ax, ay] = jalur[0], [bx, by] = jalur[jalur.length - 1], dx = bx - ax, dy = by - ay, jarak = jalur.length - 1, O = [X(ox), Y(oy)], P = [X(ax), Y(ay)], Q = [X(bx), Y(by)], pindah = dx || dy;
      let o = garis(`M12 ${O[1]}H352M${O[0]} 240V10`, GELAP, 1.4, 'opacity=".55" stroke-dasharray="2 4"') + (jarak ? garis('M' + jalur.map(([a, b]) => X(a) + ' ' + Y(b)).join('L'), D, 5, 'stroke-linecap="round" stroke-linejoin="round"') : '') + T.map(([h, , , x, y], i) => teks(x, y, h, warna(i === n ? 'var(--ink)' : SAMAR, 'font-size:13.5px'))).join('');
      o += panahTepi(...O, ...P, R, 3.4) + (pindah ? panahTepi(...O, ...Q, R, 3.4) + panahTepi(...P, ...Q, J, 4.6) : '') + `<g transform="translate(${Q}) rotate(${arah})">${gambar('ojek-atas', -26, -26, 52, 52)}</g>` + (pindah ? bulat(...P, GELAP, 4.5) : '');
      o += nama(O, P, pindah ? Q : [180, 0], 'r₁', R) + (pindah ? nama(O, Q, P, 'r₂', R) + nama(P, Q, O, 'Δr', J) : '') + `<circle cx="${O[0]}" cy="${O[1]}" r="8" fill="none" stroke="${GELAP}" stroke-width="3"/>` + bulat(...O, '#fff', 4);
      atas.innerHTML = o; t.tBodies[0].innerHTML = [['r₂ (akhir)', bx - ox, by - oy, R], ['r₁ (awal)', ax - ox, ay - oy, R], ['Δr = r₂ − r₁', dx, dy, J]].map(([h, a, b, w]) => `<tr><td style="font-weight:700;color:${w}">${rapat(h)}</td><td>${tulis(a * 100)}</td><td>${tulis(b * 100)}</td></tr>`).join('');
      angka(m(jarak), m(Math.round(Math.hypot(dx, dy) * 100) / 100)); const v = `Δr = ${vek(dx * 100, dy * 100)}`;
      kata(!jarak ? 'Jalankan ojeknya dengan tombol arah.' : lihat.size > 1 ? `Dari ${T[n][0].toLowerCase()}, kedua posisinya berubah. Perpindahannya tetap ${v}.` : pindah ? `${v} meter. Sekarang ganti titik acuannya.` : 'Ojeknya kembali ke tempat semula. Jaraknya tetap dihitung, perpindahannya nol.'); lapor(isi, {jarak, dx, dy, lihat: lihat.size});
    }
    pilih(0); segar();
  });
  misi('acuan', {ganti: k => k.jarak >= 2 && (k.dx || k.dy) && k.lihat === 3, lima: k => k.dx === -3 && k.dy === 4, pulang: k => k.jarak >= 8 && !k.dx && !k.dy});

  /* ---------- 2. pulang-pergi lewat tol 60 km ---------- */
  buat('pulang-pergi', isi => {
    const s = bidang(isi, 196, 'Mobil di jalan tol dari rumah ke kota. Di bawahnya batang jarak dan batang waktu untuk berangkat dan pulang'), [, atas] = lapis(s, gambar('tol-samping', 0, 0, 360, 96)), k = kendali(isi), kmj = v => v + ' km/jam';
    const a = geser(k, 'Kelajuan berangkat', [20, 120, 10, 60], kmj, () => siap()), b = geser(k, 'Kelajuan pulang', [20, 120, 10, 60], kmj, () => siap());
    let henti = () => {}; deret(isi, ['Jalankan', () => mulai()]); const angka = hasil(isi, ['Waktu total', 'Rata-rata (km/jam)']), kata = kabar(isi);
    const lama = j => { const m = Math.round(j * 60), kira = Math.abs(j * 60 - m) > 1e-6 ? '≈ ' : ''; return rapat(kira + [m >= 60 ? Math.floor(m / 60) + ' jam' : '', m % 60 ? m % 60 + ' menit' : ''].filter(Boolean).join(' ')); };
    // t: jam sejak berangkat; T1 dan T2 lama berangkat dan pulang
    function gambarkan(t){
      const T1 = 60 / a.v, T2 = 60 / b.v, balik = t > T1, d = balik ? 60 - (t - T1) * b.v : t * a.v, x = 36 + d / 60 * 262, X = 64, p = 48, s1 = Math.min(t, T1) * p, s2 = Math.max(0, t - T1) * p, j1 = Math.min(t * a.v, 60) * 2.4, j2 = balik ? (t - T1) * b.v * 2.4 : 0;
      const batang = (y, l1, l2, t1, t2) => `<rect x="${X}" y="${y}" width="288" height="22" rx="4" fill="var(--line)"/><rect x="${X}" y="${y}" width="${r1(l1)}" height="22" rx="4" fill="${D}"/><rect x="${r1(X + l1)}" y="${y}" width="${r1(l2)}" height="22" rx="4" fill="${D}" opacity=".5"/>` + (l1 > 58 ? `<text x="${r1(X + l1 / 2)}" y="${y + 16}" font-size="13.5" font-weight="700" text-anchor="middle" fill="var(--surface)">${t1}</text>` : '') + (l2 > 58 ? `<text x="${r1(X + l1 + l2 / 2)}" y="${y + 16}" font-size="13.5" font-weight="700" text-anchor="middle" fill="var(--ink)">${t2}</text>` : '');
      let o = `<g transform="translate(${r1(x)} 0)${balik ? ' scale(-1 1)' : ''}">${gambar('mobil', -26, 58, 52, 26)}</g>` + batang(110, j1, j2, 'berangkat', 'pulang') + batang(148, s1, s2, 'berangkat', 'pulang') + teks(56, 126, 'Jarak', warna(SAMAR, 'text-anchor:end')) + teks(56, 164, 'Waktu', warna(SAMAR, 'text-anchor:end'));
      for(let i = 0; i <= 6; i++) o += garis(`M${X + p * i} 170v5`, SAMAR, 1.4) + (i < 6 ? teks(X + p * i, 189, i, warna(SAMAR, 'font-size:13px;font-weight:600')) : teks(359, 189, '6 jam', warna(SAMAR, 'font-size:13px;font-weight:600;text-anchor:end')));
      atas.innerHTML = o;
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata('Tebak dulu kelajuan rata-ratanya, lalu jalankan mobilnya.'); lapor(isi, {}); };
    function mulai(){
      const T1 = 60 / a.v, T2 = 60 / b.v, T = T1 + T2, r = 120 / T; henti(); angka('…', '…'); kata('Mobilnya berangkat, lalu kembali ke rumah.');
      henti = gerakkan(T * .9, t => gambarkan(t / .9), () => { const kira = Math.abs(r - Math.round(r)) > 1e-9 ? '≈ ' : ''; angka(lama(T), kira + desimal(r, 1));
        kata(a.v === b.v ? `Kedua kelajuannya sama, jadi rata-ratanya juga ${a.v} km/jam.` : `Di ${Math.min(a.v, b.v)} km/jam mobilnya butuh ${lama(Math.max(T1, T2))}, di ${Math.max(a.v, b.v)} km/jam hanya ${lama(Math.min(T1, T2))}. Rata-ratanya lebih dekat ke yang lambat.`); lapor(isi, {a: a.v, b: b.v, r}); });
    }
    siap();
  });
  misi('pulang-pergi', {macet: k => k.a === 30 && k.b === 90, sama: k => Math.abs(k.r - 72) < 1e-6 && k.a !== k.b, mentok: k => k.a === 30 && k.b === 120});

  /* ---------- 3. dua kereta dilihat dari peron, dari kereta merah, dan dari kereta kuning ---------- */
  buat('pengamat', isi => {
    const N = ['peron', 'kereta merah', 'kereta kuning'], arah = v => !v ? 'diam' : v < 0 ? `← ${-v} m/s` : `${v} m/s →`; let n = 0, henti = () => {};
    const pilih = segmen(isi, 'Pengamat', ['Peron', 'Merah', 'Kuning'], i => { n = i; siap(); }), s = bidang(isi, 190, 'Stasiun dengan kereta merah dan kereta kuning di dua rel sejajar, dilihat oleh pengamat yang dipilih'); s.style.marginTop = '12px';
    const k = kendali(isi), a = geser(k, 'Kereta merah', [-30, 30, 5, 20], arah, () => siap()), b = geser(k, 'Kereta kuning', [-30, 30, 5, 10], arah, () => siap()); deret(isi, ['Jalankan', () => mulai()]);
    const angka = hasil(isi, ['Peron', 'Kereta merah', 'Kereta kuning']), kata = kabar(isi), P = 1.7, V = i => [0, a.v, b.v][i];
    // t detik: setiap benda bergeser menurut kecepatannya terhadap pengamat
    function gambarkan(t, jadi){
      const u = [0, 1, 2].map(i => V(i) - V(n)), g = ((u[0] * t * P) % 360 + 360) % 360, x = [0, 180 + u[1] * t * P, 180 + u[2] * t * P], Y = [30, 84, 160];
      let o = gambar('stasiun', g - 362, 0, 364, 190) + gambar('stasiun', g - 2, 0, 364, 190) + gambar('kereta-merah', x[1] - 80, 84 - 36, 160, 48) + gambar('kereta-kuning', x[2] - 80, 160 - 36, 160, 48);
      const mata = [150, 32, x[1], 40, x[2], 116].slice(n * 2, n * 2 + 2); o += `<g transform="translate(${r1(mata[0])} ${mata[1]})">${teks(0, -10, 'pengamat')}<path d="M-7 -5h14l-7 8z" fill="var(--ink)" stroke="var(--surface)" stroke-width="2" paint-order="stroke"/></g>`;
      if(jadi) [1, 2, 0].forEach(i => { if(i === n || !u[i]) return; const q = i ? Math.max(60, Math.min(300, x[i])) : 60, y = [14, 108, 181][i], l = Math.sign(u[i]) * (16 + Math.abs(u[i]) * 1.1); o += panahTepi(q - l / 2, y, q + l / 2, y, H, 5); });
      s.innerHTML = o; return u;
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…', '…'); kata(`Kamu melihat dari ${N[n]}. Tebak dulu arah gerak benda lain, lalu jalankan.`); lapor(isi, {}); };
    function mulai(){
      henti(); henti = gerakkan(2.6, t => gambarkan(t), () => { const u = gambarkan(2.6, true); angka(...u.map(v => arah(v)));
        kata(n === 0 ? 'Dari peron, kecepatannya sama dengan angka di penggeser.' : `Menurut ${N[n]}: ${desimal(V(3 - n))} − ${kurung(V(n))} = ${desimal(u[3 - n])} m/s. ${N[3 - n][0].toUpperCase() + N[3 - n].slice(1)} tampak ${u[3 - n] ? 'bergerak ke ' + (u[3 - n] < 0 ? 'kiri' : 'kanan') : 'diam'}.`); lapor(isi, {n, a: a.v, b: b.v}); });
    }
    pilih(0); siap();
  });
  misi('pengamat', {diam: k => k.n > 0 && k.a === k.b && k.a !== 0, mundur: k => k.n === 1 && k.b > 0 && k.a > k.b, lima: k => k.n === 1 && k.b - k.a === -50});

  /* ---------- 4. menyeberangi sungai selebar 100 m; 1 m = 1,8 satuan ---------- */
  buat('perahu', isi => {
    const X0 = 90, Y0 = 235, P = 1.8, V = 16, haluan = v => v ? `${Math.abs(v)}° ke ${v < 0 ? 'hulu' : 'hilir'}` : 'tegak lurus', s = bidang(isi, 290, 'Sungai selebar 100 meter dari atas dengan dua dermaga yang berseberangan. Panah hijau kecepatan perahu, jingga arus, dan ungu resultannya'), [, atas] = lapis(s, gambar('sungai', 0, 0, 360, 290));
    const k = kendali(isi), v = geser(k, 'Kelajuan perahu', [2, 6, .5, 4], x => desimal(x) + ' m/s', () => siap()), w = geser(k, 'Kelajuan arus', [0, 5, .5, 2], x => desimal(x) + ' m/s', () => siap()), h = geser(k, 'Arah haluan', [-60, 60, 5, 0], haluan, () => siap()); let henti = () => {}, coba = [];
    deret(isi, ['Seberangkan', () => mulai()], ['Hapus jejak', () => { coba = []; siap(); }]); const angka = hasil(isi, ['Waktu', 'Hanyut']), kata = kabar(isi), t = el('<table class="tabel"><thead><tr><th scope="col">Haluan</th><th scope="col">Arus</th><th scope="col">Waktu</th><th scope="col">Hanyut</th></tr></thead><tbody></tbody></table>'); isi.appendChild(t);
    const hitung = () => { const r = h.v * Math.PI / 180, x = v.v * Math.sin(r), y = v.v * Math.cos(r); return {x, y, u: x + w.v, T: 100 / y}; };
    function gambarkan(q, jalan){
      const {x, y, u, T} = hitung(), L = [X0 + u * T * q * P, Y0 - 180 * q], jejak = (c, a) => garis(`M${X0} ${Y0}L${r1(X0 + c.hanyut * P)} 55`, D, 3, `stroke-dasharray="2 7" stroke-linecap="round" opacity="${a}"`);
      let o = '<svg x="0" y="0" width="360" height="290" viewBox="0 0 360 290">' + coba.slice(-4).map(c => jejak(c, .55)).join('');
      if(jalan) o += garis(`M${X0} ${Y0}L${r1(L[0])} ${r1(L[1])}`, D, 4, 'stroke-linecap="round"');
      const A0 = [X0, Y0 - 4], B = [X0 + x * V, Y0 - 4 - y * V], C = [B[0] + w.v * V, B[1]]; if(!jalan) o += panahTepi(...A0, ...C, R, 5) + panahTepi(...A0, ...B, H, 4.6) + panahTepi(...B, ...C, J, 4.6);
      o += `<g transform="translate(${r1(L[0])} ${r1(L[1])}) rotate(${h.v - 90})">${gambar('perahu-atas', -24, -24, 48, 48, jalan ? '' : 'opacity=".55"')}</g></svg>`;
      for(let i = 0; i < 3; i++) o += w.v ? panahTepi(236 + 38 * i, 204, 236 + 38 * i + 6 + w.v * 4, 204, J, 3) : ''; o += teks(284, 226, w.v ? 'arah arus' : 'tidak ada arus', warna('var(--ink)', 'font-size:13px'));
      atas.innerHTML = o;
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata(w.v ? 'Ungu adalah jumlah vektor hijau dan jingga. Ke sanalah perahu bergerak.' : 'Tanpa arus, perahu bergerak searah haluannya.'); tulisTabel(); lapor(isi, {}); };
    const satuan = (x, sat, d = 1) => (Math.abs(x - +x.toFixed(d)) > 1e-9 ? '≈ ' : '') + desimal(x, d) + ' ' + sat, geserKe = x => Math.abs(x) < .05 ? '0 m' : satuan(Math.abs(x), 'm') + (x < 0 ? ' ke hulu' : ' ke hilir');
    function tulisTabel(){ t.hidden = !coba.length; t.tBodies[0].innerHTML = coba.slice(-4).reverse().map(c => `<tr><td>${haluan(c.h)}</td><td>${desimal(c.w)} m/s</td><td>${desimal(c.T, 1)} s</td><td>${desimal(c.hanyut, 0)} m</td></tr>`).join(''); }
    function mulai(){
      const {u, T} = hitung(), hanyut = Math.abs(u * T) < 1e-9 ? 0 : u * T; henti(); angka('…', '…');
      henti = gerakkan(Math.min(4, T / 10), q => gambarkan(q / Math.min(4, T / 10), true), () => { coba.push({v: v.v, w: w.v, h: h.v, T, hanyut}); angka(satuan(T, 's'), geserKe(hanyut)); tulisTabel();
        kata(Math.abs(hanyut) <= 3 ? (w.v ? 'Tepat di dermaga. Haluan ke hulu menghapus dorongan arus.' : 'Tepat di dermaga, karena tidak ada arus.') : hanyut > 0 ? `Tiba ${desimal(hanyut, 0)} m di hilir dermaga${hanyut > 146 ? ', jauh di luar gambar' : ''}.` : `Tiba ${desimal(-hanyut, 0)} m di hulu dermaga. Haluannya terlalu miring.`, Math.abs(hanyut) <= 3 ? 'ok' : '');
        const lurus = coba.filter(c => c.h === 0 && c.v === v.v); lapor(isi, {hanyut, w: w.v, v: v.v, arus: new Set(lurus.map(c => c.w)).size, arah: new Set(coba.filter(c => c.w === w.v && c.v === v.v).map(c => c.h)).size}); });
    }
    siap();
  });
  misi('perahu', {waktu: k => k.arus >= 2, tepat: k => k.w >= 1 && Math.abs(k.hanyut) <= 3, kalah: k => k.w > k.v && k.arah >= 2});
})();
