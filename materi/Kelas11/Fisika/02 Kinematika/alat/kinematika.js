/* Alat bab Kinematika. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_kinematika.py.
   Pelajaran 1-4: acuan, pulang-pergi, pengamat, perahu.
   Pelajaran 5-9: perbesar, tanda, gapeka, remot, jarak-henti, kejar.
   Pelajaran 10-13: lempar-atas, dua-koin, selang, tendangan.
   Pelajaran 14-16: korsel, gir, gasing.
   Warna: biru lintasan, jingga perpindahan, hijau kecepatan, merah bata percepatan, ungu posisi dan resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, goyang, lapis, panah, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', A = 'var(--w-h)', R = 'var(--w-r)', SAMAR = 'var(--muted)', SALAH = 'var(--bad)', GELAP = '#0a0f2c';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const garis = (d, w, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`;
  // "Δr = −300î + 400ĵ" dan "30 km/jam" pindah baris bersama-sama, tidak patah di tengahnya; "ke-10" juga
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (m|km|cm|s|jam|menit|detik|petak|rad|rpm|kali|putaran|gigi)\b/g, '$1\u00a0$2').replace(/\bke-(?=\d)/g, 'ke\u2011');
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
      atas.innerHTML = o; t.tBodies[0].innerHTML = [['r₂ (akhir)', bx - ox, by - oy, R], ['r₁ (awal)', ax - ox, ay - oy, R], ['Δr = r₂ − r₁', dx, dy, J]].map(([h, a, b, w]) => `<tr><td style="font-weight:700"><span style="display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:7px;background:${w}"></span>${rapat(h)}</td><td>${tulis(a * 100)}</td><td>${tulis(b * 100)}</td></tr>`).join('');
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

  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan
  const kisi = ({cx, cy, ux, uy = ux, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, nx = 's', ny = '', tx, ty = v => tulis(v)}) => {
    const X = a => r1(cx + a * ux), Y = b => r1(cy - b * uy), T = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`)); let o = '', label = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx){ o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="var(--line)"/>`; label += T(X(i), Y(y0) + 16, tx ? tx(i) : tulis(i) + (nx && i + lx > x1 ? ' ' + nx : '')); }
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly){ o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="var(--line)"/>`; if(j || y0 < 0) label += T(X(x0) - 6, Y(j) + 4.5, ty(j), 'end'); }
    o += `<path d="M${X(x0)} ${Y(0)}H${X(x1) + 6}M${X(x0)} ${Y(y0)}V${Y(y1) - 6}" stroke="var(--ink)" stroke-width="1.8"/>`;
    label += T(X(x0) - 4, Y(y1) - 11, ny, 'start');
    // kurva y = f(t) untuk t dari p sampai q, dipotong di tepi bidang
    const kurva = (f, w, p = x0, q = x1, a = '', tebal = 3.2) => { let d = ''; for(let i = 0; i <= 120; i++){ const v = p + (q - p) * i / 120; d += (i ? 'L' : 'M') + r1(cx + v * ux) + ' ' + r1(Math.max(-600, Math.min(1200, cy - f(v) * uy))); } const u = X(x0), v = Y(y1), l = r1(X(x1) - u), t = r1(Y(y0) - v); return `<svg x="${u}" y="${v}" width="${l}" height="${t}" viewBox="${u} ${v} ${l} ${t}"><path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" stroke-linejoin="round" ${a}/></svg>`; };
    return {o, label, X, Y, kurva, titik: (a, b, w, r) => bulat(X(a), Y(b), w, r)};
  };

  /* ---------- 5. dari garis potong ke garis singgung ---------- */
  buat('perbesar', isi => {
    const F = [{f: t => t * t, v: t => 2 * t, k: kisi({cx: 34, cy: 212, ux: 33, uy: 5.3, x: [0, 6], y: [0, 36], ly: 6, ny: 'x (m)'}), e: 5.3 / 33}, {f: t => 6 * t - t * t, v: t => 6 - 2 * t, k: kisi({cx: 34, cy: 212, ux: 33, uy: 19, x: [0, 6], y: [0, 10], ly: 2, ny: 'x (m)'}), e: 19 / 33}], S = [2, 1, .5, .1, .01]; let n = 0, lihat = new Set();
    const pilih = segmen(isi, 'Benda yang diamati', ['Mobil', 'Bola'], i => { n = i; lihat = new Set(); segar(); }), s = bidang(isi, 236, 'Grafik posisi terhadap waktu dengan garis yang memotong kurva di dua titik, dan kaca pembesar di sampingnya'); s.style.marginTop = '12px';
    const k = kendali(isi), t = geser(k, 'Saat yang diamati (t)', [0, 4, .5, 3], v => desimal(v) + ' s', () => { lihat = new Set(); segar(); }), d = geser(k, 'Selang waktu (Δt)', [0, 4, 1, 0], i => desimal(S[i]) + ' s', () => segar()), angka = hasil(isi, ['Δx (m)', 'Δx/Δt (m/s)']), kata = kabar(isi);
    function segar(){
      const {f, v, k: g, e} = F[n], a = t.v, q = S[d.v], b = a + q, m = (f(b) - f(a)) / q, L = u => f(a) + m * (u - a), A = [g.X(a), g.Y(f(a))], B = [g.X(b), g.Y(f(b))]; lihat.add(d.v);
      let o = g.o + g.label + g.kurva(f, D) + g.kurva(L, H, 0, 6, '', 2.6) + (q >= .5 ? garis(`M${A}H${B[0]}V${B[1]}`, J, 2, 'stroke-dasharray="3 4"') : '') + bulat(...B, J, 5) + bulat(...A, D, 5.5);
      // kaca pembesar: jari-jari 54 di (300, 92), memuat selang [a - 0,3Δt, b + 0,3Δt] dengan perbandingan sumbu yang sama
      const z = 72 / q, w = z * e, X = u => 300 + (u - a - q / 2) * z, Y = u => 92 - (u - f(a) - (f(b) - f(a)) / 2) * w; let c = ''; for(let i = 0; i <= 60; i++){ const u = a - q * .6 + q * 2.2 * i / 60; c += (i ? 'L' : 'M') + r1(X(u)) + ' ' + r1(Math.max(-500, Math.min(700, Y(f(u))))); }
      const r = Math.min(26, Math.max(6, 54 * 33 / z)), p = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2], l = Math.hypot(300 - p[0], 92 - p[1]);
      if(q < 2) o += `<circle cx="${p[0]}" cy="${p[1]}" r="${r1(r)}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + garis(`M${r1(p[0] + (300 - p[0]) * r / l)} ${r1(p[1] + (92 - p[1]) * r / l)}L${r1(300 - (300 - p[0]) * 54 / l)} ${r1(92 - (92 - p[1]) * 54 / l)}`, 'var(--ink)', 1.4, 'opacity=".5"');
      o += `<clipPath id="kaca-pembesar"><circle cx="300" cy="92" r="54"/></clipPath><circle cx="300" cy="92" r="54" fill="var(--surface)"/><g clip-path="url(#kaca-pembesar)">${garis(c, D, 4)}${garis(`M${r1(X(a - q))} ${r1(Y(L(a - q)))}L${r1(X(b + q))} ${r1(Y(L(b + q)))}`, H, 2.6)}${garis(`M${r1(X(a))} ${r1(Y(f(a)))}H${r1(X(b))}V${r1(Y(f(b)))}`, J, 2, 'stroke-dasharray="3 4"')}${bulat(X(b), Y(f(b)), J, 5)}${bulat(X(a), Y(f(a)), D, 5.5)}</g><circle cx="300" cy="92" r="54" fill="none" stroke="var(--ink)" stroke-width="3"/>` + teks(300, 166, 'diperbesar', warna(SAMAR, 'font-size:13px'));
      s.innerHTML = o; const x = f(b) - f(a); angka(desimal(x, 4), desimal(m, 2));
      kata(d.v === 0 ? `${n ? 'Bola didorong naik lalu turun lagi.' : 'Mobil mulai melaju dari diam.'} Dalam ${desimal(q)} detik ini, rata-ratanya ${desimal(m)} m/s. Garis hijau memotong kurva di dua titik.` : d.v < 4 ? `Rata-ratanya ${desimal(m)} m/s. Di kaca pembesar, kurva dan garisnya makin rapat.` : `Di kaca pembesar, kurvanya tampak lurus. Kecepatan sesaatnya mendekati ${desimal(v(a))} m/s${Math.abs(v(a)) < 1e-9 ? ', jadi bola berhenti sesaat' : ''}.`, d.v === 4 ? 'ok' : ''); lapor(isi, {n, t: a, d: d.v, lihat: lihat.size});
    }
    pilih(0); segar();
  });
  misi('perbesar', {kecil: k => k.n === 0 && k.t === 3 && k.d === 4, tujuh: k => k.n === 0 && k.t === 3.5 && k.d === 4, diam: k => k.n === 1 && k.t === 3 && k.d === 4});

  /* ---------- 6. tanda kecepatan dan percepatan, 4 detik ---------- */
  buat('tanda', isi => {
    const s = bidang(isi, 290, 'Troli di lintasan mendatar dengan panah hijau kecepatan dan panah merah bata percepatan. Di bawahnya grafik kecepatan terhadap waktu'), k = kendali(isi), arah = (v, u) => !v ? '0 ' + u : `${v < 0 ? '← ' : ''}${desimal(v)} ${u}${v > 0 ? ' →' : ''}`;
    const v0 = geser(k, 'Kecepatan awal', [-3, 3, 1, 2], v => arah(v, 'm/s'), () => siap()), a = geser(k, 'Percepatan', [-1, 1, .5, .5], v => arah(v, 'm/s²'), () => siap()); let henti = () => {}; deret(isi, ['Jalankan', () => mulai()]);
    const angka = hasil(isi, ['Kecepatan awal', 'Setelah 4 s']), kata = kabar(isi), g = kisi({cx: 40, cy: 200, ux: 74, uy: 8.4, x: [0, 4], y: [-8, 8], ly: 4, ny: 'v (m/s)'}), X = x => 180 + x * 6.2;
    function gambarkan(t){
      const v = v0.v + a.v * t, x = X(v0.v * t + a.v * t * t / 2); let o = `<path d="M8 82H352" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>`;
      for(let i = -20; i <= 20; i += 5) o += garis(`M${X(i)} 82v5`, SAMAR, 1.4) + (i % 10 ? '' : teks(X(i), 101, tulis(i) + (i === 20 ? ' m' : ''), warna(SAMAR, 'font-size:13px;font-weight:600')));
      o += gambar('troli', x - 36, 48, 72, 36); const p = (u, y, w, h, q) => u ? panahTepi(x - Math.sign(u) * 4, y, x + Math.sign(u) * (12 + Math.abs(u) * q), y, w, 4.6) + teks(x - Math.sign(u) * 16, y + 5, h, warna(w, 'font-size:15px')) : teks(x, y + 5, h + ' = 0', warna(w, 'font-size:14px'));
      o += p(+v.toFixed(2), 34, H, 'v', 5) + p(a.v, 12, A, 'a', 24) + g.o + g.label + garis(`M${g.X(0)} ${g.Y(v0.v)}L${g.X(4)} ${g.Y(v0.v + 4 * a.v)}`, H, 2, 'stroke-dasharray="2 6" stroke-linecap="round" opacity=".6"') + garis(`M${g.X(0)} ${g.Y(v0.v)}L${g.X(t)} ${g.Y(v)}`, H, 3.6, 'stroke-linecap="round"') + g.titik(t, v, H, 6);
      s.innerHTML = o;
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata('Tebak dulu: makin cepat, makin lambat, atau berbalik arah?'); lapor(isi, {}); };
    function mulai(){
      const u = v0.v, p = a.v, balik = p ? -u / p : 0; henti(); angka('…', '…'); henti = gerakkan(4, gambarkan, () => { const v = u + 4 * p; angka(desimal(u) + ' m/s', desimal(v) + ' m/s');
        kata(!p ? (u ? 'Percepatannya nol, jadi kecepatannya tetap.' : 'Troli diam.') : !u ? 'Dari keadaan diam, troli bergerak searah percepatannya, makin cepat.' : u * p > 0 ? 'Arah v dan a sama, jadi troli makin cepat.' : balik < 4 ? `Arah v dan a berlawanan. Troli melambat, berhenti sesaat di detik ke-${desimal(balik)}, lalu makin cepat ke arah sebaliknya.` : balik === 4 ? 'Arah v dan a berlawanan. Troli melambat dan tepat berhenti di detik ke-4.' : 'Arah v dan a berlawanan, jadi troli makin lambat.', 'ok'); lapor(isi, {u, a: p, balik}); });
    }
    siap();
  });
  misi('tanda', {cepat: k => k.u < 0 && k.a < 0, lambat: k => k.u < 0 && k.a > 0, balik: k => k.u && k.balik === 2});

  /* ---------- 7. jadwal dua kereta di jalur tunggal: grafik posisi terhadap waktu ---------- */
  buat('gapeka', isi => {
    const MERAH = '#dc3d32', KUNING = '#cf8f00', s = bidang(isi, 340, 'Jalur kereta sepanjang 30 kilometer dengan satu stasiun di kilometer 18. Di bawahnya grafik posisi kedua kereta terhadap waktu'), k = kendali(isi);
    const v = geser(k, 'Kelajuan kereta kuning', [40, 120, 10, 60], x => x + ' km/jam', () => siap()), b = geser(k, 'Kereta kuning berangkat', [0, 20, 1, 0], x => 'menit ke-' + x, () => siap()); let henti = () => {}; deret(isi, ['Jalankan', () => mulai()]);
    const angka = hasil(isi, ['Menit bertemu', 'Km bertemu']), kata = kabar(isi), g = kisi({cx: 46, cy: 314, ux: 9.6, uy: 6.8, x: [0, 30], y: [0, 30], lx: 5, ly: 6, nx: '', ny: 'km'}), X = x => 34 + x * 9.8;
    const kuning = t => 30 - Math.max(0, t - b.v) * v.v / 60, temu = () => { const u = v.v / 60, t = (30 + u * b.v) / (1 + u); return {t, x: t}; };
    function gambarkan(t, jadi){
      const {t: T, x} = temu(), pas = Math.abs(x - 18) < 1e-6, p = kuning(t), sp = pas && Math.abs(p - 18) < 3.4 ? 14 * Math.min(1, (3.4 - Math.abs(p - 18)) / 1.2) : 0;
      let o = `<path d="M${X(-3)} 62H${X(33)}M${X(12.6)} 62L${X(14.4)} 48H${X(21.6)}L${X(23.4)} 62" fill="none" stroke="var(--ink)" stroke-width="2.4" stroke-linejoin="round"/>` + `<rect x="${X(15)}" y="8" width="${r1(6 * 9.8)}" height="19" rx="5" fill="var(--ink)"/><text x="${X(18)}" y="22" font-size="13" font-weight="700" text-anchor="middle" fill="var(--surface)">Stasiun</text>` + garis(`M${X(15.6)} 27v4M${X(20.4)} 27v4`, 'var(--ink)', 2);
      o += `<svg x="0" y="26" width="360" height="40" viewBox="0 26 360 40">` + (p > -4 ? gambar('kereta-kuning', X(p) - 32, 44 - sp, 64, 19.2) : '') + gambar('kereta-merah', X(t) - 32, 44, 64, 19.2) + '</svg>' + teks(X(0), 80, 'km 0', warna(SAMAR, 'font-size:13px;font-weight:600')) + teks(X(30) - 4, 80, 'km 30', warna(SAMAR, 'font-size:13px;font-weight:600'));
      o += g.o + `<rect x="${g.X(0)}" y="${g.Y(18) - 6}" width="${r1(30 * 9.6)}" height="12" fill="var(--ink)" opacity=".13"/>` + g.label + teks(g.X(0) - 7, g.Y(0) + 16, 'menit', warna(SAMAR, 'font-size:13px;font-weight:600;text-anchor:end')) + teks(g.X(.4), g.Y(18) - 10, 'stasiun', warna('var(--ink)', 'font-size:13px;text-anchor:start'));
      const M = [g.X(0), g.Y(0)], K = [g.X(b.v), g.Y(30)], uj = Math.min(30, b.v + 1800 / v.v), pr = garis(`M${M}L${g.X(30)} ${g.Y(30)}`, MERAH, 2, 'stroke-dasharray="2 6" stroke-linecap="round" opacity=".7"') + garis(`M${g.X(0)} ${g.Y(30)}H${K[0]}L${g.X(uj)} ${g.Y(kuning(uj))}`, KUNING, 2, 'stroke-dasharray="2 6" stroke-linecap="round" opacity=".7"');
      o += pr + garis(`M${M}L${g.X(t)} ${g.Y(t)}`, MERAH, 4, 'stroke-linecap="round"') + (t ? garis(`M${g.X(0)} ${g.Y(30)}H${g.X(Math.min(t, b.v))}` + (t > b.v ? `L${g.X(Math.min(t, uj))} ${g.Y(kuning(Math.min(t, uj)))}` : ''), KUNING, 4, 'stroke-linecap="round" stroke-linejoin="round"') : '');
      if(jadi) o += `<circle cx="${g.X(T)}" cy="${g.Y(x)}" r="10" fill="none" stroke="${pas ? H : SALAH}" stroke-width="4"/>`; s.innerHTML = o;
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata('Kereta merah berangkat di menit ke-0 dengan 60 km/jam. Atur kereta kuning, lalu jalankan.'); lapor(isi, {}); };
    function mulai(){
      const {t: T, x} = temu(), u = v.v / 60, pas = Math.abs(x - 18) < 1e-6, dekat = (23.2 + u * b.v) / (1 + u), ujung = pas ? 30 : dekat < b.v ? 23.2 : dekat; henti(); angka('…', '…'); henti = gerakkan(ujung / 6, t => gambarkan(t * 6), () => { gambarkan(ujung, true); const tanda = Math.abs(T - +T.toFixed(1)) > 1e-9 ? '≈ ' : ''; angka(tanda + desimal(T, 1), tanda + desimal(x, 1));
        kata(pas ? 'Aman. Kereta kuning masuk rel kedua, dan keduanya berpapasan di stasiun.' : `Berhenti! Kalau diteruskan, keduanya bertemu di km ${desimal(x, 1)}, padahal relnya di sana hanya satu.`, pas ? 'ok' : 'no'); lapor(isi, {pas, v: v.v, b: b.v}); });
    }
    siap();
  });
  misi('gapeka', {silang: k => k.pas && k.v === 60, cepat: k => k.pas && k.v === 90, telat: k => k.pas && k.b === 9});

  /* ---------- 8. kecepatan mobil remot di empat saat; luas grafiknya perpindahan ---------- */
  buat('remot', isi => {
    const s = bidang(isi, 262, 'Mobil remot di garis bilangan, dan grafik kecepatannya terhadap waktu selama 9 detik. Luas antara grafik dan sumbu waktu diarsir'), k = kendali(isi), T = [0, 3, 6, 9], V = [2, 3, 0, -2].map((v, i) => geser(k, `v saat t = ${T[i]} s`, [-4, 4, 1, v], x => tulis(x) + ' m/s', () => siap())); let henti = () => {}; deret(isi, ['Jalankan', () => mulai()]);
    const angka = hasil(isi, ['Perpindahan', 'Jarak']), kata = kabar(isi), g = kisi({cx: 40, cy: 168, ux: 33.5, uy: 18, x: [0, 9], y: [-4, 4], lx: 3, ly: 2, ny: 'v (m/s)'}), X = x => 180 + x * 4;
    const v = t => { const i = Math.min(2, Math.floor(t / 3)), q = t / 3 - i; return V[i].v * (1 - q) + V[i + 1].v * q; };
    // titik-titik grafik, termasuk saat garisnya memotong sumbu waktu, lalu luas setiap daerah yang tandanya sama
    const titik = () => { const P = []; for(let i = 0; i < 3; i++){ const a = V[i].v, b = V[i + 1].v; P.push([T[i], a]); if(a * b < 0) P.push([T[i] + 3 * a / (a - b), 0]); } P.push([9, V[3].v]); return P; };
    const daerah = () => { const P = titik(), R = []; for(let i = 1; i < P.length; i++){ const [a, p] = P[i - 1], [b, q] = P[i], L = (p + q) / 2 * (b - a), z = R[R.length - 1]; if(!L) continue; if(z && z.L * L > 0 && z.b === a){ z.L += L; z.b = b; } else R.push({a, b, L}); } return R; };
    const letak = t => { let x = 0, a = 0; for(const i of [0, 1, 2]){ if(t <= T[i]) break; a = Math.min(t, T[i] + 3); x += (v(T[i] + 1e-12) + v(a - 1e-12)) / 2 * (a - T[i]); } return x; };
    function gambarkan(t, jadi){
      const x = letak(t); let o = `<path d="M8 50H352" stroke="var(--ink)" stroke-width="2.4" stroke-linecap="round"/>`; for(let i = -30; i <= 30; i += 10) o += garis(`M${X(i)} 50v5`, SAMAR, 1.4) + teks(X(i), 69, tulis(i) + (i === 30 ? ' m' : ''), warna(SAMAR, 'font-size:13px;font-weight:600'));
      o += garis(`M${X(0)} 44V12`, SAMAR, 1.6, 'stroke-dasharray="3 4"') + (t ? garis(`M${X(0)} 57H${r1(X(x))}`, J, 4) : '') + gambar('remot-samping', X(x) - 26, 26, 52, 26) + g.o;
      const P = titik(), d = []; for(let i = 1; i < P.length; i++){ const [a, p] = P[i - 1], [b, q] = P[i]; if(!p && !q) continue; d.push(`<path d="M${g.X(a)} ${g.Y(0)}V${g.Y(p)}L${g.X(b)} ${g.Y(q)}V${g.Y(0)}Z" fill="${J}" opacity="${p + q > 0 ? .34 : .16}"/>`); }
      o += d.join('') + g.label + garis('M' + T.map((t, i) => g.X(t) + ' ' + g.Y(V[i].v)).join('L'), H, 3.6, 'stroke-linejoin="round" stroke-linecap="round"') + T.map((t, i) => g.titik(t, V[i].v, H, 5)).join('');
      if(t && !jadi) o += garis(`M${r1(g.X(t))} ${g.Y(-4)}V${g.Y(4)}`, 'var(--ink)', 1.6) + g.titik(t, v(t), 'var(--ink)', 5);
      if(jadi) o += daerah().map(({L, a, b}) => b - a < 1.2 ? '' : teks(g.X((a + b) / 2), g.Y(0) + (L > 0 ? 17 : -8), `${L > 0 ? '+' : '−'}${desimal(Math.abs(L), 1)} m`)).join(''); s.innerHTML = o;
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata('Atur kecepatannya, lalu tebak di mana mobilnya berhenti.'); lapor(isi, {}); };
    function mulai(){
      henti(); angka('…', '…'); henti = gerakkan(5.4, t => gambarkan(t / .6), () => { gambarkan(9, true); const R = daerah(), dx = R.reduce((j, r) => j + r.L, 0), jarak = R.reduce((j, r) => j + Math.abs(r.L), 0), balik = R.reduce((j, r, i) => j + (i && R[i - 1].L * r.L < 0 ? 1 : 0), 0), nol = Math.abs(dx) < 1e-9; angka((nol ? '0' : desimal(dx, 1)) + ' m', desimal(jarak, 1) + ' m');
        kata(!jarak ? 'Kecepatannya selalu nol, jadi mobilnya diam.' : balik ? `Mobil berbalik arah ${balik} kali, yaitu saat grafiknya memotong sumbu waktu. ${nol ? 'Luas kedua sisinya sama besar, jadi mobil kembali ke tempat semula.' : 'Luas di bawah sumbu dikurangkan dari perpindahannya.'}` : dx > 0 ? 'Mobil tidak pernah mundur, jadi jarak dan perpindahannya sama.' : 'Seluruh luasnya di bawah sumbu. Mobil hanya mundur.', 'ok'); lapor(isi, {dx, jarak, balik, nol, mundur: jarak && R.every(r => r.L < 0)}); });
    }
    siap();
  });
  misi('remot', {pulang: k => k.nol && k.jarak > 0, mundur: k => k.mundur && Math.abs(k.dx + 9) < 1e-9, balik: k => k.balik === 2});

  /* ---------- 9. jarak henti: 3 satuan = 1 m, bola di 35 m ---------- */
  buat('jarak-henti', isi => {
    const s = bidang(isi, 170, 'Mobil di jalan perumahan mendekati bola yang jaraknya 35 meter. Di bawahnya batang jarak reaksi dan jarak pengereman'), [, atas] = lapis(s, gambar('jalan-samping', 0, -22, 360, 96)); let basah = 0, coba = [], henti = () => {};
    const jalan = segmen(isi, 'Keadaan jalan', ['Jalan kering', 'Jalan basah'], i => { basah = i; siap(); }), k = kendali(isi), v = geser(k, 'Kelajuan', [20, 80, 10, 50], x => x + ' km/jam', () => siap()), r = geser(k, 'Waktu reaksi', [.5, 2.5, .5, 1], x => desimal(x) + ' s', () => siap());
    deret(isi, ['Bola muncul', () => mulai()]); const kata = kabar(isi), t = el('<table class="tabel"><thead><tr><th scope="col">km/jam</th><th scope="col">Reaksi (m)</th><th scope="col">Rem (m)</th><th scope="col">Henti (m)</th></tr></thead><tbody></tbody></table>'); t.hidden = true; isi.appendChild(t); isi.querySelector('.deret').style.marginTop = '12px';
    const X = x => 52 + x * 2.5, hitung = () => { const u = v.v / 3.6, a = basah ? 4 : 7; return {u, a, s1: u * r.v, s2: u * u / 2 / a, T: r.v + u / a}; };
    function gambarkan(q, jalan){
      const {u, a, s1, s2} = hitung(), x = q < r.v ? u * q : s1 + u * (q - r.v) - a * (q - r.v) ** 2 / 2, j1 = Math.min(x, s1), j2 = Math.max(0, x - s1); let o = `<circle cx="${X(35)}" cy="55" r="6.5" fill="#fbf5ea" stroke="#d9372e" stroke-width="2.6"/><path d="M${X(35)} 52l3 2.2l-1.2 3.4h-3.6l-1.2 -3.4z" fill="#d9372e"/>` + `<svg x="0" y="0" width="360" height="74" viewBox="0 0 360 74">${gambar('mobil', X(x) - 49, 37, 48, 24)}</svg>`;
      if(jalan && q >= r.v) o += teks(X(x) - 25, 15, 'rem!', warna(A));
      o += `<rect x="${X(0)}" y="90" width="300" height="24" rx="4" fill="var(--line)"/><rect x="${X(0)}" y="90" width="${r1(j1 * 2.5)}" height="24" rx="3" fill="${D}"/><rect x="${r1(X(j1))}" y="90" width="${r1(j2 * 2.5)}" height="24" rx="3" fill="${A}"/>` + garis(`M${X(35)} 66V120`, 'var(--ink)', 1.8, 'stroke-dasharray="3 4"');
      for(let i = 0; i <= 120; i += 20) o += garis(`M${X(i)} 120v5`, SAMAR, 1.4) + teks(i === 120 ? 340 : X(i), 139, i + (i === 120 ? ' m' : ''), warna(SAMAR, 'font-size:13px;font-weight:600'));
      o += `<circle cx="58" cy="159" r="6" fill="${D}"/><circle cx="174" cy="159" r="6" fill="${A}"/>` + teks(69, 164, 'jarak reaksi', 'style="text-anchor:start;font-size:13.5px"') + teks(185, 164, 'jarak pengereman', 'style="text-anchor:start;font-size:13.5px"'); atas.innerHTML = o;
    }
    const m = x => `${desimal(x, 1)} m`, siap = () => { henti(); gambarkan(0); kata('Bolanya 35 m di depan mobil. Tebak dulu, apakah mobilnya sempat berhenti?'); lapor(isi, {}); };
    function mulai(){
      const {u, a, s1, s2, T} = hitung(), H0 = s1 + s2, aman = H0 < 35; henti(); henti = gerakkan(T, q => gambarkan(q, true), () => { coba.push({v: v.v, r: r.v, basah, s1, s2}); t.hidden = false; t.tBodies[0].innerHTML = coba.slice(-4).reverse().map(c => `<tr><td style="white-space:nowrap">${c.v}${c.basah ? ' basah' : ''}</td><td>${tulis(c.s1, 1)}</td><td>${tulis(c.s2, 1)}</td><td>${tulis(c.s1 + c.s2, 1)}</td></tr>`).join('');
        const sisa = 35 - s1, lewat = sisa <= 0 ? u : Math.sqrt(Math.max(0, u * u - 2 * a * sisa)); kata(aman ? `Berhenti ${m(35 - H0)} sebelum bola.` : `Tidak sempat. Saat sampai di bola, mobilnya masih melaju ${desimal(lewat * 3.6, 0)} km/jam.`, aman ? 'ok' : 'no');
        const sama = coba.filter(c => c.basah === basah); lapor(isi, {v: v.v, r: r.v, basah, aman, dua: [30, 60].every(q => sama.some(c => c.v === q))}); });
    }
    jalan(0); siap();
  });
  misi('jarak-henti', {dua: k => k.dua, reaksi: k => k.v === 60 && !k.basah && k.aman, hujan: k => k.basah && k.r === 1 && k.v === 40 && k.aman});

  /* ---------- 9b. motor mulai bergerak saat mobil lewat ---------- */
  buat('kejar', isi => {
    const s = bidang(isi, 318, 'Mobil dan motor di jalan yang sama, dan grafik posisi keduanya terhadap waktu'), [, atas] = lapis(s, gambar('jalan-samping', 0, -16, 360, 96)), k = kendali(isi), v = geser(k, 'Kelajuan mobil (tetap)', [6, 16, 2, 16], x => x + ' m/s', () => siap()), a = geser(k, 'Percepatan motor', [2, 4, .5, 2], x => desimal(x) + ' m/s²', () => siap()); let henti = () => {}, coba = [];
    deret(isi, ['Jalankan', () => mulai()]); const angka = hasil(isi, ['Waktu menyusul', 'Kelajuan motor']), kata = kabar(isi), g = kisi({cx: 40, cy: 274, ux: 18.4, uy: .62, x: [0, 16], y: [0, 260], lx: 2, ly: 50, ny: 'x (m)'});
    function gambarkan(t){
      const T = 2 * v.v / a.v, L = v.v * T, X = x => 40 + x / L * 262, p = v.v * t, q = a.v * t * t / 2; atas.innerHTML = gambar('mobil', X(p) - 26, 40, 52, 26) + gambar('motor-samping', X(q) - 16, 37.2, 32, 34.7) + g.o + g.label + g.kurva(u => v.v * u, D, 0, T, 'stroke-dasharray="2 6" stroke-linecap="round" opacity=".6"', 2) + g.kurva(u => a.v * u * u / 2, R, 0, T, 'stroke-dasharray="2 6" stroke-linecap="round" opacity=".6"', 2) + (t ? g.kurva(u => v.v * u, D, 0, t) + g.kurva(u => a.v * u * u / 2, R, 0, t) : '') + g.titik(t, p, D) + g.titik(t, q, R) + `<circle cx="110" cy="308" r="6" fill="${D}"/><circle cx="196" cy="308" r="6" fill="${R}"/>` + teks(121, 313, 'mobil', 'style="text-anchor:start"') + teks(207, 313, 'motor', 'style="text-anchor:start"');
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata('Motor mulai bergerak dari diam tepat saat mobil lewat di sampingnya.'); lapor(isi, {}); };
    function mulai(){
      const T = 2 * v.v / a.v, kira = Math.abs(T - +T.toFixed(1)) > 1e-9 ? '≈ ' : ''; henti(); angka('…', '…'); henti = gerakkan(T / 2, t => gambarkan(t * 2), () => { if(!coba.some(c => c[0] === v.v && c[1] === a.v)) coba.push([v.v, a.v]); angka(kira + desimal(T, 1) + ' s', desimal(a.v * T) + ' m/s'); kata(`Posisinya sama saat kedua grafik berpotongan. Saat itu motor melaju ${desimal(a.v * T)} m/s, dan mobil ${v.v} m/s.`, 'ok'); lapor(isi, {T, banyak: coba.length}); });
    }
    siap();
  });
  misi('kejar', {delapan: k => Math.abs(k.T - 8) < 1e-9, dua: k => k.banyak >= 2});

  /* ---------- 10. kunci dilempar lurus ke atas: ke balkon, lalu dari atap ---------- */
  buat('lempar-atas', isi => {
    // u: satuan gambar per meter; tanah, nol, dan xk: letak tanah, titik y = 0, dan jalur kuncinya
    const M = [{u: 30, tanah: 276, nol: 240, xk: 106, y0: 0, v: [2, 11, 5], batas: [3.2, 'balkon'], q: 3, g: kisi({cx: 190, cy: 240, ux: 60, uy: 30, x: [0, 2.6], y: [0, 7], ny: 'y (m)'})},
      {u: 14, tanah: 262, nol: 262, xk: 116, y0: 12, v: [-8, 8, 0], batas: [12, 'atap'], q: 1.6, g: kisi({cx: 190, cy: 262, ux: 60, uy: 14, x: [0, 2.6], y: [0, 16], ly: 4, ny: 'y (m)'})}];
    let n = 0, henti = () => {}, jadi = false; function lama(){ return n ? (v0.v + Math.sqrt(v0.v ** 2 + 240)) / 10 : v0.v / 5; }
    const pilih = segmen(isi, 'Tempat melempar', ['Ke balkon', 'Dari atap'], i => ganti(i)), s = bidang(isi, 298, 'Kunci dilempar lurus ke atas di samping gedung, dengan panah hijau kecepatan dan panah merah bata percepatan. Di sampingnya grafik ketinggian kunci terhadap waktu'); s.style.marginTop = '12px'; const [dasar, atas] = lapis(s, '');
    const k = kendali(isi), v0 = geser(k, 'Kecepatan awal', [2, 11, 1, 5], v => v ? `${Math.abs(v)} m/s ke ${v > 0 ? 'atas' : 'bawah'}` : 'dilepas saja', () => siap()), w = geser(k, 'Waktu', [0, 1, .05, 0], v => desimal(Math.min(v, lama())) + ' s', () => lihat());
    deret(isi, ['Lempar', () => mulai()]); const angka = hasil(isi, ['Ketinggian y (m)', 'Kecepatan v (m/s)']), kata = kabar(isi), kira = (x, maks = 1) => (Math.abs(x - +x.toFixed(maks)) > 1e-9 ? '≈ ' : '') + desimal(x, maks);
    const letak = t => { const y = M[n].y0 + v0.v * t - 5 * t * t, v = v0.v - 10 * t; return {y: Math.abs(y) < 1e-9 ? 0 : y, v: Math.abs(v) < 1e-9 ? 0 : v}; };
    function ganti(i){
      n = i; const {tanah, xk, v: [a, b, c]} = M[n], z = M[n].u / 30, orang = gambar('pelempar', 0, 0, 64, 60), gedung = gambar('gedung', 0, 0, 276, 352); v0.r.min = a; v0.r.max = b; v0.v = c;
      dasar.innerHTML = n ? `<g transform="translate(91 ${r1(tanah - 151.2 - 58 * z)}) scale(${z})">${orang}</g><g transform="translate(130.5 ${r1(tanah - 342 * z)}) scale(${-z} ${z})">${gedung}</g>` : `<g transform="translate(${xk - 238} ${tanah - 342})">${gedung}</g><g transform="translate(${xk + 45} ${tanah - 58}) scale(-1 1)">${orang}</g>`; siap();
    }
    function gambarkan(t){
      const {u, nol, xk, batas: [tinggi, nama], q, g} = M[n], {y, v} = letak(t), Y = nol - y * u, f = a => letak(a).y, b = n ? 17 : 20;
      let o = g.o + garis(`M${g.X(0)} ${g.Y(tinggi)}H${g.X(2.6)}`, SAMAR, 1.8, 'stroke-dasharray="6 5"') + g.label + (jadi ? g.kurva(f, D, 0, lama(), 'opacity=".35" stroke-dasharray="2 6" stroke-linecap="round"') : '') + (t ? g.kurva(f, D, 0, t) : '') + teks(g.X(2.6), g.Y(tinggi) - 7, nama, warna(SAMAR, 'font-size:13px;text-anchor:end'));
      for(let i = 1; i * .2 < t - 1e-9; i++){ const a = f(i * .2); o += bulat(xk, nol - a * u, D, 3.4) + g.titik(i * .2, a, D, 3.6); }
      o += gambar('kunci', xk - b / 2, Y - b * .62, b, b * 1.25) + (v ? panahTepi(xk + 16, Y, xk + 16, Y - v * q, H, 4.4) + teks(xk + 26, Y - v * q + (v > 0 ? 6 : 4), 'v', warna(H, 'font-size:15px')) : teks(xk + 15, Y - 12, 'v = 0', warna(H, 'text-anchor:start'))) + panahTepi(xk + 38, Y, xk + 38, Y + 10 * q, A, 4.4) + teks(xk + 48, Y + 10 * q + 2, 'a', warna(A, 'font-size:15px')) + g.titik(t, y, D, 6); atas.innerHTML = o; angka(desimal(y), desimal(v, 1));
    }
    const kabari = t => { const {v} = letak(t); lapor(isi, {n, v0: v0.v, v, t, jadi, T: lama()}); };
    function siap(){ henti(); jadi = false; w.r.max = Math.ceil(lama() / .05 - 1e-6) * .05; w.v = 0; gambarkan(0); kata(n ? 'Tanganmu 12 m di atas tanah. Pilih kecepatan awalnya, lalu lempar.' : 'Tangan temanmu 3,2 m di atas tanganmu. Pilih kecepatan awalnya, lalu lempar.'); lapor(isi, {}); }
    function lihat(){
      henti(); const t = Math.min(w.v, lama()), {v} = letak(t); gambarkan(t);
      kata(!v ? 'Di titik tertinggi v = 0, tetapi a tetap 10 m/s² ke bawah.' : v > 0 ? 'Kuncinya naik. Arah v dan a berlawanan, jadi kuncinya makin lambat.' : 'Kuncinya turun. Arah v dan a sama, jadi kuncinya makin cepat.', v ? '' : 'ok'); const lalu = jadi; jadi = false; kabari(t); jadi = lalu;
    }
    function mulai(){
      const u = v0.v, tangkap = !n && u === 8, T = tangkap ? .8 : lama(), akhir = Math.abs(letak(T).v); henti(); jadi = false; kata('Perhatikan panah hijau dan panah merahnya.');
      henti = gerakkan(T, t => { w.v = t; gambarkan(t); }, () => { jadi = true; gambarkan(T); kabari(T);
        kata(n ? `Tiba di tanah setelah ${kira(T)} s dengan kelajuan ${kira(akhir)} m/s.${u > 0 ? ` Saat turun melewati tanganmu, kelajuannya kembali ${u} m/s.` : u < 0 ? ` Kalau dilempar ke atas ${-u} m/s, kelajuan tibanya sama.` : ''}` : tangkap ? 'Tertangkap! Kuncinya berhenti sesaat tepat di tangan temanmu.' : u < 8 ? `Puncaknya hanya ${desimal(u * u / 20)} m. Kuncinya kembali ke tanganmu dengan kelajuan ${u} m/s.` : `Terlalu kencang. Di depan temanmu kuncinya masih melaju ${kira(Math.sqrt(u * u - 64))} m/s, jadi susah ditangkap.`, n || tangkap ? 'ok' : 'no'); });
    }
    pilih(0); ganti(0);
  });
  misi('lempar-atas', {pas: k => k.jadi && k.n === 0 && k.v0 === 8, puncak: k => k.n === 1 && k.v0 > 0 && k.t > 0 && !k.v, atap: k => k.jadi && k.n === 1 && Math.abs(k.T - 2) < 1e-9});

  /* ---------- 11. koin emas disentil mendatar, koin perak dilepas di saat yang sama; 100 satuan = 1 m ---------- */
  buat('dua-koin', isi => {
    // O: tempat koin lepas, sedikit di luar tepi meja; piringnya 1,2 m dari sana
    const L = 158, O = 82, h = [.45, .8, 1.25]; let n = 1, henti = () => {}, coba = [];
    const pilih = segmen(isi, 'Tinggi meja', h.map(x => desimal(x) + ' m'), i => { n = i; siap(); }), s = bidang(isi, 172, 'Dua koin jatuh dari tepi meja: yang perak lurus ke bawah, yang emas disentil mendatar. Piring kecil menunggu di lantai'), [dasar, atas] = lapis(s, ''); s.style.marginTop = '12px';
    const k = kendali(isi), v = geser(k, 'Kelajuan sentilan', [0, 5, .2, 2], x => x ? desimal(x) + ' m/s' : 'tidak disentil', () => siap()); deret(isi, ['Sentil', () => mulai()]); const angka = hasil(isi, ['Waktu jatuh', 'Jarak dari meja']), kata = kabar(isi), lama = () => Math.sqrt(h[n] / 5);
    const latar = () => { dasar.innerHTML = `<svg x="0" y="0" width="360" height="${L}" viewBox="0 0 360 ${L}">${gambar('meja', O - 94, L - h[n] * 100 - 8, 90, 140)}</svg><rect x="0" y="${L}" width="360" height="9" rx="3" fill="var(--line-2)"/>` + gambar('piring', O + 103, L - 10, 34, 12) + garis(`M5 ${L - 2}h8m-4 0V${r1(L - h[n] * 100 + 13)}m-4 0h8`, SAMAR, 1.6) + teks(33, L - h[n] * 50 + 10, rapat(desimal(h[n]) + ' m'), warna(SAMAR, 'font-size:13px')); };
    // t: detik sejak lepas; jejak kedua koin ditinggalkan setiap 0,1 detik
    function gambarkan(t){
      const y0 = L - h[n] * 100, P = a => [O + v.v * a * 100, y0 + 500 * a * a], koin = (w, x, y, a = '') => gambar('koin-' + w, x - 11.5, y - 9, 23, 12.8, a), x = P(t)[0], y = P(t)[1]; let o = '';
      if(t && v.v) o += garis('M' + Array.from({length: 25}, (_, i) => P(t * i / 24).map(r1).join(' ')).join('L'), D, 2, 'opacity=".7"');
      for(let i = 1; i * .1 < t - 1e-9; i++){ const [a, b] = P(i * .1); if(v.v) o += garis(`M${O} ${r1(b - 2)}H${r1(a)}`, SAMAR, 1.4, 'stroke-dasharray="2 4"') + koin('emas', a, b, 'opacity=".55"'); o += koin('perak', O, b, 'opacity=".55"'); }
      if(t && v.v) o += garis(`M${O} ${r1(y - 2)}H${r1(x)}`, SAMAR, 1.4, 'stroke-dasharray="2 4"');
      o += t ? koin('perak', O, y) + koin('emas', x, y) : koin('perak', O - 37, y0 + 1) + koin('emas', O - 13, y0 + 1) + (v.v ? panahTepi(O + 6, y0 - 4, O + 10 + v.v * 14, y0 - 4, H, 4.4) + teks(O + 19 + v.v * 14, y0 + 1, 'v₀', warna(H, 'font-size:15px;text-anchor:start')) : '') + garis(`M${O} ${L - 14}h120m-120 -5v10m120 -10v10`, SAMAR, 1.6) + teks(O + 60, L - 21, '1,2 m', warna(SAMAR, 'font-size:13px')); atas.innerHTML = o + teks(352, 20, rapat('t = ' + tulis(t, 2) + ' s'), 'style="text-anchor:end"');
    }
    function siap(){ henti(); latar(); gambarkan(0); angka('…', '…'); kata('Koin mana yang lebih dulu tiba di lantai? Tebak, lalu sentil.'); lapor(isi, {}); }
    function mulai(){
      const T = lama(), x = v.v * T, kena = Math.abs(x - 1.2) < .05, t = desimal(T, 1); henti(); angka('…', '…'); kata('Diperlambat 5 kali. Bandingkan tinggi kedua koinnya.');
      henti = gerakkan(T * 5, a => gambarkan(a / 5), () => { coba.push([n, v.v]); const sama = new Set(coba.filter(c => c[0] === n && c[1]).map(c => c[1])).size; angka(t + ' s', desimal(x) + ' m');
        kata(!v.v ? `Keduanya jatuh lurus dan tiba bersama setelah ${t} s.` : kena ? `Masuk piring! Kedua koin tetap tiba bersama, setelah ${t} s.` : `Keduanya tiba bersama setelah ${t} s. Koin emas ${x < 1.2 ? 'belum sampai ke' : 'melewati'} piringnya.`, kena ? 'ok' : ''); lapor(isi, {n, kena, sama}); });
    }
    pilih(1); siap();
  });
  misi('dua-koin', {sama: k => k.sama >= 2, piring: k => k.kena && k.n === 1, tinggi: k => k.kena && k.n === 2});

  /* ---------- 12. selang air: kelajuannya tetap 10 m/s, hanya sudutnya yang diubah; 30 satuan = 1 m ---------- */
  buat('selang', isi => {
    const X0 = 26, Y0 = 178, S = 30, rad = c => c * Math.PI / 180, vx = c => 10 * Math.cos(rad(c)), vy = c => 10 * Math.sin(rad(c)), lama = c => vy(c) / 5, jauh = c => vx(c) * lama(c), kira = x => (Math.abs(x - +x.toFixed(1)) > 1e-9 ? '≈ ' : '') + desimal(x, 1);
    const titik = (c, t) => [X0 + vx(c) * t * S, Y0 - (vy(c) * t - 5 * t * t) * S], jalur = (c, t, tebal, lain) => garis('M' + Array.from({length: 41}, (_, i) => titik(c, t * i / 40).map(r1).join(' ')).join('L'), D, tebal, lain), Vx = 'v<sub>x</sub>', Vy = 'v<sub>y</sub>', kecil = t => `v<tspan dy="4" style="font-size:12px">${t}</tspan>`;
    const g = kisi({cx: 40, cy: 332, ux: 3.4, uy: 8, x: [0, 90], y: [0, 10], lx: 15, ly: 5, tx: v => v + '°', ny: 'jarak (m)'}), dicoba = new Set(), redup = warna(SAMAR, 'font-size:13px;font-weight:600'); let henti = () => {}, jadi = false, puncak = false;
    const s = bidang(isi, 354, 'Selang di kiri menyemprotkan air melengkung ke bedeng bunga di kanan. Di bawahnya grafik jarak air untuk setiap sudut yang sudah dicoba'), [, atas] = lapis(s, gambar('bak', 32, Y0 - 12, 324, 36) + [5, 10].map(m => gambar('rumpun', X0 + m * S - 22, Y0 - 34, 44, 38)).join('') + garis(`M${X0} ${Y0 + 26}h300` + Array.from({length: 11}, (_, i) => `M${X0 + i * S} ${Y0 + 26}v5`).join(''), SAMAR, 1.4) + Array.from({length: 11}, (_, i) => i % 5 ? '' : teks(X0 + i * S, Y0 + 45, i === 10 ? '10 m' : i, redup)).join('') + g.o + g.label + teks(g.X(90), g.Y(0) - 7, 'sudut', warna(SAMAR, 'font-size:13px;font-weight:600;text-anchor:end')));
    const k = kendali(isi), a = geser(k, 'Sudut selang', [10, 80, 5, 25], v => v + '°', () => siap()), q = geser(k, 'Ikuti satu tetes', [0, 100, 5, 0], v => !v ? 'di ujung selang' : v < 50 ? 'naik' : v === 50 ? 'di puncak' : v < 100 ? 'turun' : 'mendarat', () => ikuti()); deret(isi, ['Semprot', () => mulai()]); const angka = hasil(isi, ['Titik tertinggi', 'Jarak']), kata = kabar(isi);
    // t: detik sejak air keluar; ikut: benar kalau satu tetes sedang diikuti
    function gambarkan(t, ikut){
      const c = a.v, T = lama(c), R = jauh(c), e = 23 * Math.cos(rad(c)), f = 23 * Math.sin(rad(c)), tegak = [X0 + R * S / 2, Y0 - vy(c) ** 2 / 20 * S]; let o = '';
      dicoba.forEach(d => { if(d !== c || !jadi) o += jalur(d, lama(d), 1.8, 'opacity=".5" stroke-dasharray="2 5" stroke-linecap="round"'); o += g.titik(d, jauh(d), J, d === c && jadi ? 7 : 5); });
      if(jadi) o += (ikut ? '' : garis(`M${r1(tegak[0])} ${r1(tegak[1] + 5)}V${Y0}`, J, 1.8, 'stroke-dasharray="4 4"')) + panahTepi(X0, Y0 + 26, X0 + R * S, Y0 + 26, J, 4) + [[-10, -5], [-5, -11], [4, -10], [10, -4], [0, -16]].map(([x, y]) => `<circle cx="${r1(X0 + R * S + x)}" cy="${Y0 + y}" r="2" fill="${D}"/>`).join('');
      if(t || jadi) o += jalur(c, jadi ? T : t, 5, `stroke-linecap="round" opacity="${ikut ? .45 : .9}"`);
      o += garis(`M-4 ${Y0 + 46}Q${r1(X0 - e * 1.5)} ${r1(Y0 + f * 1.5 + 14)} ${r1(X0 - e)} ${r1(Y0 + f)}`, '#37a06b', 5.5, 'stroke-linecap="round"') + `<g transform="translate(${X0} ${Y0}) rotate(${-c})">${gambar('nosel', -23.2, -5.6, 24, 11.2)}</g>`;
      if(!t && !jadi) o += panahTepi(X0, Y0, X0 + vx(c) * 4.5, Y0 - vy(c) * 4.5, H, 4.4) + teks(X0 + vx(c) * 4.5 + 13, Y0 - vy(c) * 4.5 + (c > 60 ? 10 : 2), kecil('0'), warna(H, 'font-size:15px'));
      if(ikut){ const [x, y] = titik(c, t), u = vx(c) * 4.5, v = (vy(c) - 10 * t) * 4.5; o += panahTepi(x, y, x + u, y, H, 4) + teks(x + u + 11, y + 4, kecil('x'), warna(H, 'font-size:15px')) + (Math.abs(v) > 1 ? panahTepi(x, y, x, y - v, H, 4) + teks(x - 11, y - v + (v > 0 ? 2 : 6), kecil('y'), warna(H, 'font-size:15px')) : '') + bulat(x, y, D, 6.5); }
      atas.innerHTML = o;
    }
    const lengkap = () => { dicoba.add(a.v); jadi = true; angka(kira(vy(a.v) ** 2 / 20) + ' m', kira(jauh(a.v)) + ' m'); }, kabari = () => lapor(isi, {dua: dicoba.has(15) && dicoba.has(75), jauh: dicoba.has(45) && dicoba.size >= 3, puncak});
    function siap(){ henti(); jadi = false; q.v = 0; gambarkan(0); angka('…', '…'); kata('Pilih sudutnya, lalu semprotkan airnya.'); }
    function mulai(){
      const c = a.v, T = lama(c), R = jauh(c), z = Math.max(1, .8 / T); henti(); jadi = false; q.v = 0; angka('…', '…'); kata('Perhatikan di mana airnya mendarat.');
      henti = gerakkan(T * z, t => gambarkan(t / z), () => { lengkap(); gambarkan(T); const banyak = dicoba.has(45) && dicoba.size >= 3, pasangan = c !== 45 && dicoba.has(90 - c);
        kata(pasangan ? `${c}° dan ${90 - c}° mendarat di tempat yang sama: ${kira(R)} m.` : c === 45 ? (banyak ? 'Dari semua sudut yang kamu coba, 45° yang paling jauh.' : 'Sampai 10 m! Coba sudut lain. Adakah yang lebih jauh?') : Math.abs(R - 5) < .5 ? 'Bunga di 5 m tersiram. Masih ada satu sudut lain yang sampai di sini.' : Math.abs(R - 10) < .75 ? 'Bunga paling jauh tersiram! Bisakah airnya lebih jauh lagi?' : 'Titik jingganya sudah masuk grafik. Coba sudut lain.', pasangan || c === 45 && banyak ? 'ok' : ''); kabari(); });
    }
    function ikuti(){
      const c = a.v, t = lama(c) * q.v / 100, x = desimal(vx(c), 1); henti(); lengkap(); gambarkan(t, true); if(q.v === 50) puncak = true;
      kata(q.v === 50 ? `Di puncak ${Vy} = 0. Airnya tetap maju dengan ${Vx} ${c === 60 ? '=' : '≈'} ${x} m/s.` : q.v < 50 ? `Naik: panah ${Vy} makin pendek, panah ${Vx} tidak berubah.` : `Turun: panah ${Vy} makin panjang ke bawah, panah ${Vx} tetap.`, q.v === 50 ? 'ok' : ''); kabari();
    }
    siap(); lapor(isi, {});
  });
  misi('selang', {dua: k => k.dua, jauh: k => k.jauh, puncak: k => k.puncak});

  /* ---------- 13. tendangan bebas 20 m: lewat di atas pagar betis, turun sebelum mistar; 14,5 satuan = 1 m ---------- */
  buat('tendangan', isi => {
    // pagar betis 1,9 m di 9,15 m, mistar 2,44 m di 20 m; bolanya butuh sela 0,1 m
    const X0 = 38, Y0 = 142, S = 14.5, XP = X0 + 9.15 * S, XG = X0 + 20 * S, arah = () => { const r = a.v * Math.PI / 180; return [v.v * Math.cos(r), v.v * Math.sin(r)]; }, di = x => { const [p, q] = arah(), t = x / p; return q * t - 5 * t * t; };
    let henti = () => {}, lama = []; const s = bidang(isi, 180, 'Lapangan bola dari samping: penendang di kiri, pagar betis di tengah, dan gawang di kanan. Bolanya melengkung sesuai kelajuan dan sudutnya');
    const ukur = (x, t, n) => garis(`M${x - 4} ${Y0}h8m-4 0V${r1(Y0 - t * S)}m-4 0h8`, SAMAR, 1.5) + teks(x - 7, Y0 - 9, n, warna(SAMAR, 'font-size:13px;text-anchor:end')), redup = warna(SAMAR, 'font-size:13px;font-weight:600');
    const [, atas] = lapis(s, gambar('lapangan', 0, Y0 - 6, 360, 24) + gambar('penendang', X0 - 33, Y0 - 30, 40, 32) + gambar('pagar-betis', XP - 11, Y0 - 32, 26, 34) + gambar('gawang', XG - 5, Y0 - 42, 44, 44) + ukur(XP - 20, 1.9, '1,9 m') + ukur(XG - 13, 2.44, '2,44 m') + [[X0, 'bola'], [XP, '9,15 m'], [XG, '20 m']].map(([x, t]) => garis(`M${r1(x)} ${Y0 + 19}v5`, SAMAR, 1.5) + teks(x, Y0 + 36, t, redup)).join(''));
    const k = kendali(isi), v = geser(k, 'Kelajuan', [10, 30, 1, 20], x => x + ' m/s', () => siap()), a = geser(k, 'Sudut', [10, 60, 1, 30], x => x + '°', () => siap()); deret(isi, ['Tendang', () => mulai()]); const angka = hasil(isi, ['Di pagar betis', 'Di garis gawang']), kata = kabar(isi);
    const jejak = ([p, q], T, tebal, lain) => garis('M' + Array.from({length: 41}, (_, i) => { const t = T * i / 40; return r1(X0 + p * t * S) + ' ' + r1(Y0 - 3 - (q * t - 5 * t * t) * S); }).join('L'), D, tebal, lain);
    // T: lama di lintasan; sesudah itu bolanya jatuh tegak dari tempat membenturnya
    function gambarkan(t, T){
      const [p, q] = arah(), u = Math.min(t, T), x = p * u, tinggi = Math.max(0, q * u - 5 * u * u), sisa = t - T, y = sisa > 0 ? Math.max(0, tinggi - 5 * sisa * sisa) : tinggi; let o = lama.map(([w, L]) => jejak(w, L, 1.8, 'opacity=".45" stroke-dasharray="2 5" stroke-linecap="round"')).join('');
      o += t ? jejak([p, q], u, 2.8) : panahTepi(X0, Y0 - 3, X0 + p * 1.9, Y0 - 3 - q * 1.9, H, 4.4) + teks(X0 + p * 1.9 + 12, Y0 - 3 - q * 1.9, 'v₀', warna(H, 'font-size:15px')); atas.innerHTML = o + gambar('bola', X0 + x * S - 6, Y0 - 9.5 - y * S, 12, 12);
    }
    const siap = () => { henti(); gambarkan(0, 1); angka('…', '…'); kata('Lewati pagar betis, lalu turun sebelum mistar.'); lapor(isi, {}); };
    function mulai(){
      const [p, q] = arah(), udara = q / 5, w = di(9.15), g = di(20), m = x => desimal(x, 2) + ' m', mendarat = udara * p, hasilnya = mendarat < 9.15 ? 'pendek' : w < 2 ? 'pagar' : mendarat < 20 ? 'kurang' : Math.abs(g - 2.44) < .1 ? 'mistar' : g > 2.44 ? 'lewat' : 'gol';
      const T = {pendek: udara, pagar: 8.8 / p, kurang: udara, mistar: 19.7 / p, lewat: 24 / p, gol: Math.min(udara, 21.3 / p)}[hasilnya], akhir = Math.max(0, q * T - 5 * T * T), jatuh = hasilnya === 'lewat' ? 0 : Math.sqrt(akhir / 5); henti(); angka('…', '…'); kata('Ikuti bolanya.');
      henti = gerakkan(T + jatuh, t => gambarkan(t, T), () => { lama = [...lama, [[p, q], T]].slice(-3); const sampai = !['pendek', 'pagar'].includes(hasilnya); angka(hasilnya === 'pendek' ? '–' : m(w), sampai && hasilnya !== 'kurang' ? m(g) : '–');
        kata({pendek: 'Jatuh sebelum pagar betis.', pagar: `Kena pagar betis. Di sana bolanya baru setinggi ${m(w)}.`, kurang: `Lewat pagar betis, tetapi jatuh ${desimal(20 - mendarat, 1)} m di depan gawang.`, mistar: 'Membentur mistar! Turunkan sedikit.', lewat: `Melambung di atas mistar. Di garis gawang tingginya masih ${m(g)}.`, gol: 'Gol! Bolanya naik melewati pagar, lalu turun ke bawah mistar.'}[hasilnya], hasilnya === 'gol' ? 'ok' : 'no'); lapor(isi, {gol: hasilnya === 'gol', v: v.v, a: a.v}); });
    }
    siap();
  });
  misi('tendangan', {sudut: k => k.gol && k.v === 20, laju: k => k.gol && k.a === 30, lambung: k => k.gol && k.a >= 50});

  /* ---------- 14. komidi putar dari atas; 22 satuan = 1 m, kuda putih selalu 2 m dari pusat ---------- */
  buat('korsel', isi => {
    const C = [180, 134], S = 22, kira = (x, maks = 2) => (Math.abs(x - +x.toFixed(maks)) > 1e-9 ? '≈ ' : '') + desimal(x, maks), as = r => 4 * Math.PI ** 2 * r / T.v ** 2, laju = r => 2 * Math.PI * r / T.v;
    let henti = () => {}, sudut = -.5, lihat = new Set(); const s = bidang(isi, 268, 'Komidi putar dari atas dengan kuda putih dan kuda kuning. Panah hijau kecepatannya mengikuti lingkaran, panah merah bata percepatannya selalu ke pusat'), [, atas] = lapis(s, ''), k = kendali(isi);
    const T = geser(k, 'Waktu satu putaran', [4, 12, 1, 8], v => v + ' s', () => ubah()), r = geser(k, 'Jarak kuda kuning', [1.5, 5, .5, 3], v => desimal(v) + ' m', () => ubah()); deret(isi, ['Putar sekali', () => mulai()]);
    const t = el('<table class="tabel"><thead><tr><th scope="col">Kuda</th><th scope="col">jarak (m)</th><th scope="col">v (m/s)</th><th scope="col">a<sub style="font-size:12px">s</sub> (m/s²)</th></tr></thead><tbody></tbody></table>'); isi.appendChild(t); const angka = hasil(isi, ['Frekuensi f (Hz)', 'Kecepatan sudut ω (rad/s)']), kata = kabar(isi);
    // satu kuda di jarak q dan sudut a: jejak 1 detik, badannya, lalu panah v dan panah percepatan
    function kuda(nama, q, a, huruf){
      const R = q * S, w = 2 * Math.PI / T.v, P = (z, b) => [C[0] + z * Math.cos(b), C[1] - z * Math.sin(b)], [x, y] = P(R, a), [x0, y0] = P(R, a - w), ux = -Math.sin(a), uy = -Math.cos(a), v = laju(q) * 7, n = Math.max(9, as(q) * 5), [o, m] = P(R - 9, a), [p, z] = P(R - 9 - n, a), X = x + ux * (24 + v), Y = y + uy * (24 + v);
      return garis(`M${r1(x0)} ${r1(y0)}A${R} ${R} 0 ${w > Math.PI ? 1 : 0} 0 ${r1(x)} ${r1(y)}`, D, 4.5, 'stroke-linecap="round"') + `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(-a * 180 / Math.PI - 90)})">${gambar(nama, -29, -13, 57, 26)}</g>` + panahTepi(x + ux * 24, y + uy * 24, X, Y, H, 4) + panahTepi(o, m, p, z, A, 4)
        + (huruf ? teks(X + ux * 9 + Math.cos(a) * 7, Y + uy * 9 + 5 - Math.sin(a) * 7, 'v', warna(H, 'font-size:16px')) + teks(p + ux * 13, z + uy * 13 + 5, 'a<tspan dy="4" style="font-size:12px">s</tspan>', warna(A, 'font-size:16px')) : '');
    }
    function gambarkan(){
      const a = sudut, g = b => [C[0] + 114 * Math.cos(b), C[1] - 114 * Math.sin(b)].map(r1).join(' '); atas.innerHTML = `<g transform="translate(${C}) rotate(${r1(-a * 180 / Math.PI)})">${gambar('korsel', -118, -118, 236, 236)}</g>` + garis(`M${g(a)}L${g(a + Math.PI)}`, GELAP, 1.4, 'opacity=".45" stroke-dasharray="3 4"') + kuda('kuda-putih', 2, a + Math.PI) + kuda('kuda-kuning', r.v, a, true);
      t.tBodies[0].innerHTML = [['Putih', 2], ['Kuning', r.v]].map(([n, q]) => `<tr><td style="font-weight:700">${n}</td><td>${desimal(q)}</td><td>${desimal(laju(q))}</td><td>${desimal(as(q))}</td></tr>`).join(''); angka(kira(1 / T.v, 3), kira(2 * Math.PI / T.v));
    }
    const kabari = lain => lapor(isi, {r: r.v, T: T.v, ...lain});
    function ubah(){
      henti(); gambarkan(); kata(T.v === 4 ? 'Waktu putarannya setengah dari 8 s. Kelajuannya 2 kali, percepatannya 4 kali.' : r.v === 4 ? 'Jarak kuda kuning 2 kali kuda putih, jadi kelajuannya juga 2 kali.' : r.v === 2 ? 'Jaraknya sama, jadi semua angkanya juga sama.' : 'Garis biru adalah jejak selama 1 detik.', T.v === 4 || r.v === 4 ? 'ok' : ''); kabari({});
    }
    function mulai(){
      const awal = sudut, L = T.v; henti(); kata('Perhatikan garis putus-putusnya. Kedua kuda berputar bersama.');
      henti = gerakkan(L, d => { sudut = awal + 2 * Math.PI * d / L; gambarkan(); }, () => { sudut = awal; gambarkan(); kata(`Keduanya kembali bersamaan setelah ${L} s. Kuda putih menempuh ${kira(4 * Math.PI, 1)} m, kuda kuning ${kira(2 * Math.PI * r.v, 1)} m.`, 'ok'); kabari({sekali: r.v !== 2}); });
    }
    gambarkan(); kata('Garis biru adalah jejak selama 1 detik. Kuda mana yang lebih kencang?'); lapor(isi, {});
  });
  misi('korsel', {sekali: k => k.sekali, dua: k => k.r === 4, empat: k => k.T === 4});

  /* ---------- 15. gir depan 48 gigi memutar gir belakang lewat rantai; jarak antargigi 8,1 satuan ---------- */
  buat('gir', isi => {
    const G = [12, 16, 24, 48], B = [98, 102], P = [262, 102], R = 62, jari = n => R * n / 48, sela = 2 * Math.PI * R / 48; let n = 1, henti = () => {}, putar = 0, jalan = false;
    isi.appendChild(el('<div style="font-weight:700;font-size:14.5px;margin-bottom:8px">Banyak gigi gir belakang</div>')); const pilih = segmen(isi, 'Banyak gigi gir belakang', G.map(String), i => { n = i; siap(); }), s = bidang(isi, 204, 'Roda belakang sepeda dengan gir kecil di tengahnya, dihubungkan rantai ke gir depan yang diputar pedal'), [dasar, atas] = lapis(s, ''); s.style.marginTop = '12px'; const k = kendali(isi), kayuh = geser(k, 'Kayuhan per menit', [30, 90, 15, 45], v => v + ' putaran', () => siap());
    deret(isi, ['Kayuh satu putaran', () => mulai()]); const angka = hasil(isi, ['Pedal (rpm)', 'Roda (rpm)']), kata = kabar(isi);
    // gir bergigi N berpusat di (0, 0)
    const bentuk = N => { const q = jari(N), h = sela * .5, p = 2 * Math.PI / N; return 'M' + Array.from({length: N}, (_, i) => [[q - h * .55, -.32], [q + h, -.14], [q + h, .14], [q - h * .55, .32]].map(([a, e]) => r1(a * Math.cos(p * (i + e))) + ' ' + r1(a * Math.sin(p * (i + e)))).join('L')).join('L') + 'Z'; };
    // rantai: garis lurus atas, busur gir depan, garis lurus bawah, busur gir belakang
    const rantai = () => { const a = jari(G[n]), d = P[0] - B[0], b = Math.asin((R - a) / d), c = Math.cos(b), z = Math.sin(b); return {d: `M${r1(B[0] - a * z)} ${r1(B[1] - a * c)}L${r1(P[0] - R * z)} ${r1(P[1] - R * c)}A${R} ${R} 0 1 1 ${r1(P[0] - R * z)} ${r1(P[1] + R * c)}L${r1(B[0] - a * z)} ${r1(B[1] + a * c)}A${r1(a)} ${r1(a)} 0 ${b < 0 ? 1 : 0} 1 ${r1(B[0] - a * z)} ${r1(B[1] - a * c)}`, b, a, lurus: d * c}; };
    // letak mata rantai jingga setelah rantai bergerak sejauh q dari ujung kiri garis lurus atas
    const letak = q => { const {b, a, lurus} = rantai(), depan = R * (Math.PI + 2 * b), belakang = a * (Math.PI - 2 * b), L = 2 * lurus + depan + belakang; q = ((q % L) + L) % L; const busur = (O, j, w) => [O[0] + j * Math.cos(w), O[1] + j * Math.sin(w)], A = busur(B, a, -Math.PI / 2 - b), Z = busur(P, R, -Math.PI / 2 - b), M = busur(P, R, Math.PI / 2 + b), N = busur(B, a, Math.PI / 2 + b), antara = (u, v, f) => [u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f];
      return q < lurus ? antara(A, Z, q / lurus) : (q -= lurus) < depan ? busur(P, R, -Math.PI / 2 - b + q / R) : (q -= depan) < lurus ? antara(M, N, q / lurus) : busur(B, a, Math.PI / 2 + b + (q - lurus) / a); };
    const BAJA = '#b9c2d0', TEPI = '#79839a', gir = (N, O, w, lubang) => `<g transform="translate(${O}) rotate(${r1(w)})"><path d="${bentuk(N)}" fill="${BAJA}" stroke="${TEPI}" stroke-width="1"/>${lubang ? Array.from({length: 5}, (_, i) => `<circle cx="${r1(38 * Math.cos(i * 1.2566))}" cy="${r1(38 * Math.sin(i * 1.2566))}" r="11" fill="${TEPI}"/>`).join('') : ''}<circle r="${lubang ? 9 : 5}" fill="#4a5160"/></g>`;
    function gambarkan(){
      const w = putar * 360, e = w - 62, u = w * 48 / G[n], {d} = rantai(), [x, y] = letak(20 + putar * 48 * sela), jeruji = Array.from({length: 12}, (_, i) => `M0 0L${r1(84 * Math.cos(i * Math.PI / 6))} ${r1(84 * Math.sin(i * Math.PI / 6))}`).join('');
      atas.innerHTML = `<g transform="translate(${B}) rotate(${r1(u)})"><circle r="90" fill="none" stroke="#59606e" stroke-width="9"/><circle r="84" fill="none" stroke="${BAJA}" stroke-width="3"/><path d="${jeruji}" stroke="#9aa3b4" stroke-width="1.4"/><circle cx="0" cy="-90" r="6.5" fill="#fff" stroke="#0a0f2c" stroke-width="2"/></g>` + `<g transform="translate(${P}) rotate(${r1(e)})"><path d="M0 0V84M0 0V-84" stroke="${TEPI}" stroke-width="7" stroke-linecap="round" opacity=".55"/></g>` + gir(48, P, w, true) + gir(G[n], B, u) + garis(d, '#59606e', 5.4) + garis(d, '#e4e8ef', 2, `stroke-dasharray="3.6 ${r1(sela - 3.6)}" stroke-dashoffset="${r1(-putar * 48 * sela)}"`)
        + `<g transform="translate(${P}) rotate(${r1(e)})"><path d="M0 0V84" stroke="#59606e" stroke-width="7" stroke-linecap="round"/><circle r="6" fill="#e4e8ef"/>${[84, -84].map(z => `<g transform="translate(0 ${z}) rotate(${r1(-e)})"><rect x="-14" y="-4" width="28" height="8" rx="3" fill="#2b2f38" stroke="#9aa3b4" stroke-width="1"/></g>`).join('')}</g>` + bulat(x, y, D, 6.5) + panahTepi(P[0] - 22, 26, P[0] + 26, 26, H, 4) + panahTepi(B[0] + jari(G[n]) * .2 - 22, 90 - jari(G[n]), B[0] + jari(G[n]) * .2 + 26, 90 - jari(G[n]), H, 4) + teks(P[0] - 33, 31, 'v', warna(H, 'font-size:16px')) + teks(B[0] + jari(G[n]) * .2 - 33, 95 - jari(G[n]), 'v', warna(H, 'font-size:16px'));
    }
    const banding = () => 48 / G[n];
    function siap(){ henti(); putar = 0; dasar.innerHTML = ''; gambarkan(); angka(kayuh.v, '…'); kata('Tebak dulu: berapa kali rodanya berputar kalau pedalnya berputar sekali?'); lapor(isi, {}); }
    function mulai(){
      const L = 60 / kayuh.v, b = banding(); henti(); putar = 0; angka(kayuh.v, '…'); kata('Hitung putaran titik putih di bannya.');
      henti = gerakkan(L, d => { putar = d / L; gambarkan(); }, () => { putar = 0; gambarkan(); angka(kayuh.v, tulis(kayuh.v * b)); kata(b === 1 ? 'Kedua girnya sama besar, jadi roda dan pedal berputar sama cepat.' : `Rantai melewati 48 gigi. Gir ${G[n]} gigi berputar 48 : ${G[n]} = ${b} kali.`, 'ok'); lapor(isi, {b, roda: kayuh.v * b}); });
    }
    pilih(1); siap();
  });
  misi('gir', {tiga: k => k.b === 3, sama: k => k.b === 1, cepat: k => k.roda === 240});

  /* ---------- 16. gasing yang melambat, dengan grafik ω-t; luas di bawah garisnya sudut yang ditempuh ---------- */
  buat('gasing', isi => {
    const O = [70, 92], g = kisi({cx: 186, cy: 166, ux: 18.5, uy: 7.8, x: [0, 8], y: [0, 16], lx: 2, ly: 4, ny: 'ω (rad/s)'}), sudut = t => w.v * t - a.v * t * t / 2, lama = () => w.v / a.v, kira = x => (Math.abs(x - +x.toFixed(1)) > 1e-9 ? '≈ ' : '') + desimal(x, 1);
    let henti = () => {}, coba = []; const s = bidang(isi, 192, 'Gasing dari atas di kiri, dan grafik kecepatan sudutnya terhadap waktu di kanan. Garisnya turun lurus sampai nol'), [, atas] = lapis(s, g.o + g.label), k = kendali(isi);
    const w = geser(k, 'Kecepatan sudut awal', [4, 16, 1, 8], v => v + ' rad/s', () => siap()), a = geser(k, 'Perlambatan sudut', [2, 4, .5, 4], v => desimal(v) + ' rad/s²', () => siap()); deret(isi, ['Putar', () => mulai()]); const angka = hasil(isi, ['Berhenti setelah', 'Sudut tempuh']), kata = kabar(isi);
    function gambarkan(t){
      const T = lama(), v = w.v - a.v * t, S = sudut(t), arah = S - Math.PI / 2, busur = v > .05 ? (() => { const L = Math.min(2.6, v * .2), e = arah + .35, f = z => [O[0] + 67 * Math.cos(z), O[1] + 67 * Math.sin(z)].map(r1).join(' '); return garis(`M${f(e - L)}A67 67 0 0 1 ${f(e)}`, H, 4, 'stroke-linecap="round"'); })() : '';
      atas.innerHTML = `<g transform="translate(${O}) rotate(${r1(S * 180 / Math.PI)})">${gambar('gasing-atas', -62, -62, 124, 124)}<circle cx="0" cy="-52" r="6" fill="#fff" stroke="#0a0f2c" stroke-width="2"/></g>` + busur + (t ? `<path d="M${g.X(0)} ${g.Y(0)}V${g.Y(w.v)}L${g.X(t)} ${g.Y(v)}V${g.Y(0)}Z" fill="${J}" opacity=".3"/>` : '') + g.kurva(x => w.v - a.v * x, H, 0, T) + (t ? g.titik(t, v, H, 5.5) : '');
    }
    const siap = () => { henti(); gambarkan(0); angka('…', '…'); kata('Berapa putaran sampai gasingnya berhenti? Tebak, lalu putar.'); lapor(isi, {}); };
    function mulai(){
      const T = lama(), S = sudut(T); henti(); angka('…', '…'); kata('Hitung putaran titik putihnya.');
      henti = gerakkan(T, t => gambarkan(t), () => { const empat = coba.find(c => c[1] === a.v && (c[0] * 2 === w.v || w.v * 2 === c[0])); coba.push([w.v, a.v]); angka(kira(T) + ' s', kira(S) + ' rad'); kata(`Luas jingganya ${kira(S)} rad, atau sekitar ${desimal(S / 2 / Math.PI, 1)} putaran.${empat ? ' Dua kali kecepatan awalnya, empat kali sudutnya.' : ''}`, empat ? 'ok' : ''); lapor(isi, {T, S, empat: !!empat}); });
    }
    siap();
  });
  misi('gasing', {lima: k => Math.abs(k.T - 5) < 1e-9, luas: k => Math.abs(k.S - 36) < 1e-9, empat: k => k.empat});
})();
