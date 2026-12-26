/* Alat bab Fluida, pelajaran 1-11: fluida diam dan fluida kental. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_fluida.py.
   paku, menyelam, sedotan, pipa-u, manometer, dongkrak, timbang, bak, dua-cairan, selaput, kapiler, pelat, jatuh. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi, lapis} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', TINTA = 'var(--ink)', AIR = '#4fa6d8', G = 10, P0 = 1e5;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // baris tulisan b digeser ke atas atau ke bawah kalau dilewati garis permukaan di ketinggian y
  const hindari = (b, ...y) => y.reduce((b, y) => b - y > -5 && b - y < 13 ? y + (b - y < 4 ? -7 : 15) : b, b);
  const garis = (d, w = TINTA, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`, kotak = (x, y, w, h, isi, a = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(Math.max(0, w))}" height="${r1(Math.max(0, h))}" fill="${isi}" ${a}/>`;
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  // hitungan dan satuannya pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (kPa|Pa|atm|cm|mm|ms|m|mN|N|kg|gram|g|J|juta|kali|paku|detik)\b/g, '$1\u00a0$2').replace(/juta Pa/g, 'juta\u00a0Pa');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };

  /* ---------- 1. balon ditekan di atas paku: ujung tiap paku 0,5 mm², karetnya tembus di atas 4 juta Pa ---------- */
  buat('paku', isi => {
    const s = bidang(isi, 204, 'Balon ditekan papan di atas deretan paku yang tajam'), k = kendali(isi), n = geser(k, 'Jumlah paku', [1, 20, 1, 3], v => v * v + ' paku', segar), f = geser(k, 'Gaya tekan', [5, 200, 5, 10], v => v + ' N', segar), angka = hasil(isi, ['Gaya tiap paku', 'Tekanan (juta Pa)']), kata = kabar(isi);
    const SOBEK = [[52, 150, 20], [84, 122, -35], [118, 152, 60], [136, 104, 10], [268, 154, 15], [288, 120, -50], [318, 148, 35], [246, 100, 100]];
    function segar(){
      if(!f) return; const b = n.v, N = b * b, F = f.v, satu = F / N, p = satu * 2, pecah = p > 4, x = i => b === 1 ? 180 : 105 + 150 * i / (b - 1), baris = (y, w, dx) => Array.from({length: b}, (_, i) => `<path d="M${r1(x(i) + dx - 1.7)} ${y + 20}V${y + 7}L${r1(x(i) + dx)} ${y}L${r1(x(i) + dx + 1.7)} ${y + 7}V${y + 20}Z" fill="${w}"/>`).join('');
      const T = pecah ? 0 : 126 - .2 * F, L = 126 + .28 * F, atas = pecah ? 176 : 188 - T; let o = b > 1 ? baris(183, '#c3c9d4', 3) : '';
      if(pecah) for(const [a, c, q] of SOBEK) o += `<path d="M-13 3C-8 -8 4 -6 13 -4C8 3 2 8 -13 3Z" fill="#d43a30" transform="translate(${a} ${c}) rotate(${q})"/>`; if(pecah) o += teks(180, 92, 'Dor!', warna(BURUK, 'font-size:24px'));
      else o += `<path d="M${r1(180 + L / 2 - 4)} ${r1(188 - T / 2)}l13 -6v12z" fill="#b7352a"/>` + gambar('balon', 180 - L / 1.8, 188 - T / 2 - T / 1.8, L / .9, T / .9, 'preserveAspectRatio="none"');
      o += baris(186, '#7b8494', 0) + kotak(56, 204, 248, 17, '#b98350', 'rx="4"') + garis('M56 210H304M56 216H304', '#8f5f36', 1) + kotak(72, atas - 11, 216, 11, '#d9a86c', 'rx="3" stroke="#8f5f36"');
      const u = 16 + F * .17; s.innerHTML = `<g transform="translate(0 -22)">${o + panahTepi(180, atas - 11 - u, 180, atas - 12, D, 6) + teks(196, atas - 15 - u / 2 + 6, F + ' N', warna(D, 'font-size:16px;text-anchor:start'))}</g>`; angka(desimal(satu, satu < .1 ? 3 : 2) + ' N', desimal(p, 2));
      kata(pecah ? `<b>Balonnya pecah.</b> ${N === 1 ? 'Satu paku menanggung semua gaya itu sendirian' : `Hanya ${N} paku yang berbagi ${F} N`}, jadi tekanannya ${desimal(p, 1)} juta Pa.` : `Balonnya utuh. Gaya ${F} N dibagi ${N} paku, jadi tiap paku hanya menekan ${desimal(satu, satu < .1 ? 3 : 2)} N.`, pecah ? 'no' : 'ok'); lapor(isi, {F, b, pecah});
    }
    segar();
  });
  misi('paku', {pecah: k => k.pecah && k.F <= 10, tahan: k => !k.pecah && k.F >= 100, sedikit: k => k.F === 150 && k.b === 9});

  /* ---------- 2. menyelam: 1 m = 6 satuan, muka laut di y = 40 ---------- */
  buat('menyelam', isi => {
    const Z = [['Air tawar', 1000], ['Air laut', 1030], ['Laut Mati', 1240]], coba = {}; let j = 0, henti = null, buih = null;
    const pilih = segmen(isi, 'Jenis air', Z.map(z => z[0]), i => { j = i; batal(); segar(); }), s = bidang(isi, 330, 'Penyelam di bawah permukaan laut, dengan panah tekanan dari segala arah dan batang tekanan total'), [, atas] = lapis(s, gambar('laut-potong', 0, 0, 360, 330)), k = kendali(isi), h = geser(k, 'Kedalaman', [0, 40, 1, 5], v => v + ' m', () => { batal(); segar(); });
    s.style.marginTop = '12px'; const [bl] = tombol(isi, ['Lepaskan gelembung', () => lepas()]), angka = hasil(isi, ['Air (Pa)', 'Air + udara (Pa)']), kata = kabar(isi), Y = m => 40 + 6 * m, tekan = m => P0 + Z[j][1] * G * m;
    const batal = () => { if(henti) henti(); henti = null; buih = null; bl.disabled = false; };
    function lepas(){ if(bl.disabled || !h.v) return; const dari = h.v; bl.disabled = true; henti = gerakkan(1.2 + dari * .07, t => { buih = {dari, di: dari * (1 - t / (1.2 + dari * .07))}; segar(); }, () => { henti = null; bl.disabled = false; buih = {dari, di: 0, tiba: true}; segar(); }); }
    function segar(){
      if(!h) return; const m = h.v, ph = Z[j][1] * G * m, p = P0 + ph, y = Y(m), u = 7 + 4.2 * p / P0, X = 137; (coba[m] = coba[m] || new Set()).add(j); let o = '';
      for(const t of [0, 10, 20, 30, 40]) o += garis(`M6 ${Y(t)}h9`, 'var(--surface)', 5) + garis(`M7 ${Y(t)}h7`, TINTA, 2) + teks(19, Y(t) + 5, t + ' m', 'style="font-size:13px;text-anchor:start"');
      if(m > 2) o += kotak(X - 22, 40, 44, y - 52, '#fff', 'fill-opacity=".2"') + garis(`M${X - 22} 40V${r1(y - 12)}M${X + 22} 40V${r1(y - 12)}`, '#fff', 1.6, 'stroke-dasharray="5 4"'); if(m >= 14) o += teks(X + 28, (40 + y) / 2, 'kolom air', 'style="font-size:13px;text-anchor:start"');
      o += gambar('perenang', X - 45, y - 20, 90, 40) + panahTepi(X, y - 14 - u, X, y - 13, D, 4.5) + panahTepi(X, y + 14 + u, X, y + 13, D, 4.5) + panahTepi(X - 47 - u, y, X - 46, y, D, 4.5) + panahTepi(X + 48 + u, y, X + 47, y, D, 4.5);
      if(buih){ const r = 6 * Math.cbrt(tekan(40) / tekan(buih.di)), yb = Math.max(Y(buih.di), 40 + r * .3); o += `<circle cx="250" cy="${r1(yb)}" r="${r1(r)}" fill="#eafaff" fill-opacity=".55" stroke="#fff" stroke-width="1.8"/><circle cx="${r1(250 - r * .35)}" cy="${r1(yb - r * .35)}" r="${r1(r * .2)}" fill="#fff"/>` + garis(`M250 ${r1(Y(buih.dari))}V${r1(yb + r + 3)}`, '#fff', 1.4, 'stroke-dasharray="2 5"'); }
      const satu = 46, a = 320 - satu, b = r1(a - satu * ph / P0); o += kotak(312, b - 2, 28, 322 - b, 'var(--surface)', 'rx="4"') + kotak(314, a, 24, satu, J) + kotak(314, b, 24, a - b, D) + teks(326, b - 9, desimal(p / P0, 1) + ' atm') + teks(306, a + 28, 'udara', warna(J, 'font-size:13px;text-anchor:end')) + (m > 4 ? teks(306, (a + b) / 2 + 5, 'air', warna(D, 'font-size:13px;text-anchor:end')) : ''); atas.innerHTML = o;
      angka(tulis(Math.round(ph)), tulis(Math.round(p))); const kali = buih && desimal(tekan(buih.dari) / tekan(buih.di), 1);
      kata(buih ? (buih.tiba ? `<b>Sampai di permukaan.</b> Tekanannya tinggal tekanan udara, dan volume gelembung itu menjadi ${kali} kali semula.` : `Gelembungnya di kedalaman ${desimal(buih.di, 0)} m. Tekanannya berkurang, volumenya ${kali} kali semula.`) : m ? `Tekanan air: ${tulis(Z[j][1])} × 10 × ${m} = ${tulis(ph)} Pa. Totalnya ${desimal(p / P0, 2)} kali tekanan udara.` : 'Di permukaan, yang menekan hanya udara.', buih && buih.tiba ? 'ok' : ''); lapor(isi, {m, j, p, tiba: buih && buih.tiba, dari: buih ? buih.dari : 0, dua: coba[m].has(0) && coba[m].has(2)});
    }
    pilih(0); segar();
  });
  misi('menyelam', {tiga: k => k.p === 3e5, buih: k => k.tiba && k.dari >= 30, garam: k => k.m === 40 && k.dua});

  /* ---------- 4. sedotan setinggi 12 m: muka minuman di y = 264, 1 m = 19,25 satuan, mulut anak di (147, 33); gelasnya diperbesar ---------- */
  buat('sedotan', isi => {
    const Z = [['Air', 'air', 1000, '#3f9df0'], ['Minyak', 'minyak', 900, '#f0ae22'], ['Madu', 'madu', 1400, '#c96a1c']], coba = {}; let j = 0;
    const pilih = segmen(isi, 'Minuman', Z.map(z => z[0]), i => { j = i; segar(); }), s = bidang(isi, 300, 'Anak di balkon lantai empat menyedot minuman dari gelas di halaman lewat sedotan setinggi 12 meter'), [, atas] = lapis(s, gambar('gedung', 0, 0, 360, 300)), k = kendali(isi), p = geser(k, 'Tekanan di mulut', [0, 100, 1, 100], v => v + ' kPa', segar), angka = hasil(isi, ['Selisih tekanan', 'Tinggi minuman']), kata = kabar(isi);
    s.style.marginTop = '12px'; const Y = m => 264 - 19.25 * m, PIPA = 'M147 33L156 26Q176 14 176 40V279';
    function segar(){
      if(!p) return; const [, nama, rho, w] = Z[j], d = 100 - p.v, h = d * 1000 / (rho * G), y = Y(h); if(d) (coba[d] = coba[d] || new Set()).add(j); let o = '';
      o += `<path d="M157 246L160 282Q160 285 163 285H189Q192 285 192 282L195 246Z" fill="#fff" fill-opacity=".45"/><path d="M158.6 264L160.3 281Q160.6 284 163.6 284H188.4Q191.4 284 191.7 281L193.4 264Z" fill="${w}" fill-opacity=".85"/>` + garis('M157 246L160 282Q160 285 163 285H189Q192 285 192 282L195 246', '#3c5468', 1.8);
      o += garis(PIPA, '#3c5468', 11) + garis(PIPA, '#eef7fc', 8.4) + (d ? garis(`M176 279V${r1(y)}`, w, 8.4) : garis('M176 279V264', w, 8.4)) + garis('M173.4 40V276', '#fff', 1.4, 'stroke-opacity=".7"');
      for(let m = 0; m <= 12; m++) o += garis(`M${m % 2 ? 187 : 185} ${r1(Y(m))}H${m % 2 ? 193 : 197}`, TINTA, 1.6); for(const m of [2, 4, 6, 8, 10, 12]) o += teks(202, Y(m) + 5, m + ' m', 'style="font-size:13px;text-anchor:start"');
      if(d) o += `<path d="M184 ${r1(y)}l9 -5.5v11z" fill="${w}" stroke="#fff" stroke-width="1.4"/>`;
      o += panahTepi(150, 238, 150, 262, J, 5) + panahTepi(202, 238, 202, 262, J, 5) + teks(142, 246, 'udara luar', warna(J, 'font-size:13px;text-anchor:end')) + teks(142, 262, '100 kPa', warna(J, 'font-size:13px;text-anchor:end')); atas.innerHTML = o; angka(d + ' kPa', desimal(h, 2) + ' m');
      kata(!d ? 'Tekanan di mulut sama dengan di luar, jadi tidak ada yang mendorong minumannya naik.' : !p.v ? `<b>Hampa.</b> Isapannya tidak bisa lebih kuat lagi. Yang mendorong hanya udara luar, dan ${nama} berhenti di ${desimal(h, 1)} m.` : `Udara luar menekan ${d} kPa lebih kuat, jadi ${nama} terdorong naik ${desimal(h, 2)} m.`, !d ? '' : !p.v ? 'no' : 'ok'); lapor(isi, {p: p.v, j, h, dua: d >= 10 && coba[d].has(0) && coba[d].has(2)});
    }
    pilih(0); segar();
  });
  misi('sedotan', {tiga: k => k.j === 0 && Math.abs(k.h - 3) < .01, hampa: k => k.j === 0 && k.p === 0, dua: k => k.dua});

  /* ---------- 5. pipa U: kaki di x = 125 dan 235, tengah lengkung y = 205, 1 cm = 5 satuan, isi awal 10 cm di atas lengkung ---------- */
  const MINYAK = '#f0b030', RAKSA = '#8f98a6', BIRU = '#3f9df0', KILAP = (x, a, b) => b - a > 6 ? garis(`M${x} ${r1(a + 3)}V${r1(b - 2)}`, '#fff', 3, 'stroke-opacity=".5" stroke-linecap="round"') : '';
  // isi pipa U dari ketinggian ya di kaki kiri lewat lengkung sampai yb di kaki kanan; w = setengah lebar dalamnya
  const isiU = (xa, xb, y0, ya, yb, isinya, w = 14.4) => { const R = (xb - xa) / 2; return `<path d="M${xa - w} ${r1(ya)}V${y0}A${R + w} ${R + w} 0 0 0 ${xb + w} ${y0}V${r1(yb)}H${xb - w}V${y0}A${R - w} ${R - w} 0 0 1 ${xa + w} ${y0}V${r1(ya)}Z" fill="${isinya}" fill-opacity=".9"/>`; };
  const kolom = (x, a, b, w, l = 14.4) => b > a ? kotak(x - l, a, 2 * l, b - a, w, 'fill-opacity=".9"') + KILAP(x - 8, a, b) : '';
  const ukur = (x, a, b, w = TINTA) => { const d = `M${x - 4} ${r1(a)}h8M${x - 4} ${r1(b)}h8M${x} ${r1(a)}V${r1(b)}`; return garis(d, 'var(--surface)', 5) + garis(d, w, 1.8); };
  buat('pipa-u', isi => {
    let raksa = false; const pilih = segmen(isi, 'Isi awal pipa', ['Isi awal air', 'Isi awal raksa'], i => { raksa = !!i; b.g.style.display = raksa ? '' : 'none'; segar(); }), s = bidang(isi, 300, 'Pipa U berisi zat cair, minyak dituang di kaki kiri'), [, atas] = lapis(s, gambar('pipa-u', 0, 0, 360, 300)), k = kendali(isi), a = geser(k, 'Minyak di kaki kiri', [0, 20, 1, 6], v => v + ' cm', segar), b = geser(k, 'Air di kaki kanan', [0, 20, 1, 0], v => v + ' cm', segar), angka = hasil(isi, ['Tekanan minyak', 'Tekanan air']), kata = kabar(isi);
    s.style.marginTop = '12px'; const Y = c => 205 - 5 * c;
    function segar(){
      if(!b) return; const m = a.v, t = raksa ? b.v : 0, d = raksa ? (900 * m - 1000 * t) / 27200 : .45 * m, ka = 10 - d, kb = 10 + d, y = Y(Math.min(ka, kb)); let o = isiU(125, 235, 205, Y(ka), Y(kb), raksa ? RAKSA : BIRU) + KILAP(117, Y(ka), 205) + KILAP(227, Y(kb), 205) + kolom(125, Y(ka + m), Y(ka), MINYAK) + kolom(235, Y(kb + t), Y(kb), BIRU);
      o += garis(`M62 ${r1(y)}H298`, 'var(--surface)', 4.4) + garis(`M62 ${r1(y)}H298`, D, 2, 'stroke-dasharray="6 4"');
      if(m) o += ukur(96, Y(ka + m), Y(ka), J) + teks(88, (Y(ka + m) + Y(ka)) / 2 + 5, m + ' cm', warna(J, 'text-anchor:end'));
      if(t) o += ukur(264, Y(kb + t), Y(kb), D) + teks(272, (Y(kb + t) + Y(kb)) / 2 + 5, t + ' cm', warna(D, 'text-anchor:start'));
      if(!raksa && m) o += ukur(264, Y(kb), y, D) + teks(272, (Y(kb) + y) / 2 + 5, desimal(2 * d, 1) + ' cm', warna(D, 'text-anchor:start'));
      o += teks(180, 248, raksa ? 'raksa' : 'air', 'style="font-size:13px"') + (m ? teks(125, Y(ka + m) - 8, 'minyak', warna(J, 'font-size:13px')) : '') + (t ? teks(235, Y(kb + t) - 8, 'air', warna(D, 'font-size:13px')) : ''); atas.innerHTML = o;
      const pm = 90 * m, pt = raksa ? 100 * t : 200 * d; angka(tulis(pm) + ' Pa', tulis(Math.round(pt)) + ' Pa');
      kata(!m && !t ? 'Kedua permukaannya sama tinggi. Tuang minyak di kaki kiri.' : !raksa ? `Di garis biru tekanannya sama: 900 × ${m} = 1.000 × ${desimal(2 * d, 1)}. Permukaan minyak ${desimal(m - 2 * d, 1)} cm lebih tinggi.` : pm === pt ? `<b>Raksanya sama tinggi,</b> karena 900 × ${m} = 1.000 × ${t}.` : `Tekanan di ${pm > pt ? 'kiri' : 'kanan'} lebih besar, jadi raksa di ${pm > pt ? 'kanan' : 'kiri'} ${desimal(2 * Math.abs(d), 2)} cm lebih tinggi.`, m && (!raksa || pm === pt) ? 'ok' : ''); lapor(isi, {raksa, m, t, rata: raksa && m > 0 && pm === pt});
    }
    pilih(0); b.g.style.display = 'none'; segar();
  });
  misi('pipa-u', {selisih: k => !k.raksa && k.m === 15, berat: k => k.raksa && k.m === 20 && !k.t, rata: k => k.rata});

  /* ---------- 5. manometer raksa: kaki di x = 175 dan 275, tengah lengkung y = 218, 1 cm = 2 satuan, setimbang di y = 140 ---------- */
  buat('manometer', isi => {
    const s = bidang(isi, 300, 'Manometer raksa yang kaki kirinya tersambung ke tabung gas dan kaki kanannya terbuka'), [, atas] = lapis(s, gambar('manometer', 0, 0, 360, 300)), k = kendali(isi), g = geser(k, 'Tekanan gas', [.4, 1.6, .1, 1.3], v => desimal(v, 1) + ' atm', segar), angka = hasil(isi, ['Tekanan udara', 'Tekanan gas']), kata = kabar(isi);
    function segar(){
      if(!g) return; const p = Math.round(g.v * 10) / 10, d = Math.round((p - 1) * 760) / 10, ya = 140 + d, yb = 140 - d, c = desimal(Math.abs(d), 1), u = 12 + 22 * p; let o = isiU(175, 275, 218, ya, yb, RAKSA) + KILAP(167, ya, 218) + KILAP(267, yb, 218);
      if(d){ const t = `M194 ${r1(ya)}H308M256 ${r1(yb)}H308`; o += garis(t, 'var(--surface)', 4) + garis(t, D, 1.8, 'stroke-dasharray="5 4"') + ukur(302, ya, yb) + teks(357, (ya + yb) / 2 + 5, c + ' cm', 'style="font-size:13px;text-anchor:end"'); }
      o += panahTepi(175, ya - 5 - u, 175, ya - 3, J, 6) + panahTepi(275, yb - 39, 275, yb - 3, D, 6) + teks(62, 246, 'gas', 'style="font-size:16px"') + kecil(275, 22, 'terbuka', 'middle', TINTA); atas.innerHTML = o; angka('1 atm', desimal(p, 1) + ' atm');
      kata(!d ? '<b>Sama tinggi.</b> Tekanan gas sama dengan tekanan udara, yaitu 76 cm raksa.' : `Raksa di kaki terbuka ${c} cm lebih ${d > 0 ? 'tinggi' : 'rendah'}. Tekanan gas 76 ${d > 0 ? '+' : '−'} ${c} = ${desimal(76 + d, 1)} cm raksa.`, d ? '' : 'ok'); lapor(isi, {p});
    }
    segar();
  });
  misi('manometer', {satu: k => k.p === 1, lebih: k => k.p === 1.5, kurang: k => k.p === .8});

  /* ---------- 6. dongkrak hidrolik: 1 cm = 5 satuan untuk garis tengah pengisap dan geraknya; pengisap kecil 10 cm², sekali tekan 20 cm ---------- */
  buat('dongkrak', isi => {
    const BEBAN = [['Motor', 1500], ['Mobil', 10000]], X1 = 56, X2 = 232, BAJA = '#7b8494'; let j = 1, naik = 0, turun = 0, henti = null, akhir = '';
    segmen(isi, 'Beban', BEBAN.map(b => b[0]), i => { j = i; mulai(); })(j);
    const s = bidang(isi, 300, 'Dongkrak hidrolik: pengisap kecil di kiri ditekan, pengisap besar di kanan mengangkat beban'), [dasar, atas] = lapis(s, gambar('motor-samping', X2 - 48, 160 - 53, 96, 54) + gambar('mobil-samping', X2 - 70, 160 - 65, 140, 66)), k = kendali(isi), F = geser(k, 'Gaya tekan', [10, 500, 10, 100], v => v + ' N', mulai), A = geser(k, 'Luas pengisap besar', [50, 500, 50, 200], v => v + ' cm²', mulai), [bt, br] = tombol(isi, ['Tekan 20 cm', tekan], ['Turunkan', mulai]), angka = hasil(isi, ['Tekanan minyak', 'Gaya angkat']), kata = kabar(isi);
    s.style.marginTop = '12px'; const nama = () => BEBAN[j][0].toLowerCase(), W = () => BEBAN[j][1], angkat = () => F.v * A.v / 10;
    function mulai(){ if(henti) henti(); henti = null; naik = turun = 0; akhir = ''; bt.disabled = false; segar(); }
    function tekan(){
      const kuat = angkat() >= W(), h2 = 200 / A.v, dari = naik, ke = Math.min(10, naik + h2); if(bt.disabled || dari >= 10) return; bt.disabled = true; akhir = '';
      henti = gerakkan(kuat ? 1.5 : .5, t => { if(!kuat) turun = .3 * Math.sin(Math.PI * t / .5); else if(t < 1){ const q = t * t * (3 - 2 * t); turun = 20 * q; naik = dari + (ke - dari) * q; } else { turun = 20 * (1 - (t - 1) / .5); naik = ke; } segar(); }, () => { henti = null; bt.disabled = false; turun = 0; if(kuat) naik = ke; akhir = kuat ? 'naik' : 'diam'; segar(); if(kuat) lapor(isi, {j, F: F.v, h2, naik: true}); });
    }
    function segar(){
      const w = r => 2.5 * Math.sqrt(4 * r / Math.PI), w1 = w(10), w2 = w(A.v), y1 = 140 + 5 * turun, y2 = 236 - 5 * naik, L = 160 - 5 * naik, p = F.v / 10, F2 = angkat(), u = 7 + p * .22, kali = A.v / 10; dasar.setAttribute('transform', `translate(0 ${r1(-5 * naik)})`); [...dasar.children].forEach((g, i) => { g.style.display = i === j ? '' : 'none'; });
      let o = `<path d="M${r1(X1 - w1)} ${r1(y1)}V274H${r1(X2 + w2)}V${r1(y2)}H${r1(X2 - w2)}V250H${r1(X1 + w1)}V${r1(y1)}Z" fill="${MINYAK}" fill-opacity=".85"/>` + garis(`M${r1(X1 - w1 - 2.5)} 120V276.5H${r1(X2 + w2 + 2.5)}V178M${r1(X1 + w1 + 2.5)} 120V247.5H${r1(X2 - w2 - 2.5)}V178`, BAJA, 5, 'stroke-linejoin="round" stroke-linecap="round"');
      o += kotak(X1 - 3, y1 - 72, 6, 64, BAJA) + kotak(X1 - w1, y1 - 10, 2 * w1, 10, '#4a5261', 'rx="2"') + kotak(X1 - 14, y1 - 77, 28, 6, '#4a5261', 'rx="3"') + kotak(X2 - 11, L + 7, 22, y2 - L - 15, '#aeb6c2') + kotak(X2 - w2, y2 - 10, 2 * w2, 10, '#4a5261', 'rx="2"') + kotak(X2 - 66, L, 132, 8, '#4a5261', 'rx="3"');
      // tiap panah kecil mewakili tekanan minyak, panjangnya sama di kedua pengisap
      const n = Math.max(1, Math.round(2 * w2 / 14)); o += panahTepi(X1, y1 + 3 + u, X1, y1 + 2, D, 3.4); for(let i = 0; i < n; i++){ const x = X2 + (i - (n - 1) / 2) * 14; o += panahTepi(x, y2 + 3 + u, x, y2 + 2, D, 3.4); }
      const v = 14 + F.v * .05; o += panahTepi(X1, y1 - 78 - v, X1, y1 - 78, D, 6) + teks(X1 + 16, y1 - 78 - v / 2 + 1, F.v + ' N', warna(D, 'text-anchor:start')) + panahTepi(X2, y2 - 12, X2, L + 10, D, 6 + 8 * Math.min(1, F2 / 25000));
      o += teks(X2 - (j ? 0 : 6), L - (j ? 70 : 60), 'berat ' + tulis(W()) + ' N', warna(J)) + teks(116, 267, desimal(p, 0) + ' N/cm²', 'style="font-size:13px"') + kecil(X1, 294, '10 cm²', 'middle', TINTA) + kecil(X2, 294, A.v + ' cm²', 'middle', TINTA);
      if(naik > .05) o += garis(`M${X2 + 70} 160H352`, SAMAR, 1.4, 'stroke-dasharray="4 4"') + garis(`M${X2 + 70} ${r1(L)}H352`, TINTA, 1.4) + teks(354, L - 6, desimal(naik, 1) + ' cm', 'style="font-size:13px;text-anchor:end"'); atas.innerHTML = o;
      angka(desimal(p, 0) + ' N/cm²', tulis(F2) + ' N'); const cukup = F2 >= W();
      kata(akhir === 'naik' ? (naik >= 10 ? '<b>Sudah setinggi 10 cm.</b> Turunkan dulu untuk mencoba lagi.' : `<b>${BEBAN[j][0]} naik ${desimal(200 / A.v, 1)} cm tiap tekan.</b> Minyak 10 × 20 = 200 cm³ yang pindah menyebar di luas ${A.v} cm².`) : akhir === 'diam' ? `<b>${BEBAN[j][0]} tidak terangkat.</b> Gaya angkatnya ${tulis(F2)} N, masih di bawah beratnya.` : `Tekanannya sama, ${desimal(p, 0)} N/cm². Luasnya ${desimal(kali, 0)} kali, jadi gayanya ${desimal(kali, 0)} × ${F.v} = ${tulis(F2)} N. ${cukup ? 'Cukup untuk mengangkat ' + nama() + '.' : 'Belum cukup untuk ' + nama() + '.'}`, akhir === 'naik' || (!akhir && cukup) ? 'ok' : akhir === 'diam' ? 'no' : '');
    }
    segar();
  });
  misi('dongkrak', {mobil: k => k.naik && k.j === 1 && k.F <= 250, dua: k => k.naik && !k.j && k.h2 === 2, kecil: k => k.naik && !k.j && k.F === 30});

  /* ---------- 7. menimbang benda di dalam zat cair: 1 cm = 5 satuan, muka air semula di y = 215, bejana x = 100-200, gelas x = 240-292 ---------- */
  buat('timbang', isi => {
    // nama, volume (cm³), massa jenis, gambar, lebar dan tinggi gambar, simpul tali, atas dan bawah badannya, skala
    const B = [['Batu kecil', 400, 2600, 'batu', 64, 56, 5, 8, 53, .93], ['Batu besar', 800, 2600, 'batu', 64, 56, 5, 8, 53, 1.17], ['Besi', 400, 7800, 'besi', 48, 56, 4, 12, 54, 1.02]], Z = [['Air', 1000, BIRU], ['Air garam', 1200, '#38b0a8'], ['Minyak', 800, MINYAK]], coba = new Set(); let b = 0, c = 0, tumpah = 0, henti = null, alir = false;
    segmen(isi, 'Benda', B.map(x => x[0]), i => { b = i; ulang(); })(0); segmen(isi, 'Zat cair', Z.map(x => x[0]), i => { c = i; ulang(); })(0); isi.lastElementChild.style.marginTop = '8px';
    const s = bidang(isi, 360, 'Benda digantung di neraca pegas dan diturunkan ke bejana berpancuran; zat cair yang terdesak tumpah ke gelas'), [, atas] = lapis(s, ''), k = kendali(isi), d = geser(k, 'Turunkan benda', [0, 20, 1, 0], v => v + ' cm', segar), angka = hasil(isi, ['Bacaan neraca', 'Cairan tumpah']), kata = kabar(isi);
    s.style.marginTop = '12px'; const N = v => desimal(v, 1) + ' N';
    function ulang(){ if(henti) henti(); alir = false; tumpah = 0; segar(); }
    function segar(){
      const [nama, V, rho, img, iw, ih, simpul, dari, sampai, q] = B[b], [cair, rc, w] = Z[c], dasar = 215 + 5 * d.v, tinggi = (sampai - dari) * q, W = rho * V * 1e-5; if(!d.v){ tumpah = 0; alir = false; }
      // muka air turun sedikit kalau bendanya diangkat lagi, karena sebagian isinya sudah tumpah
      let muka = 215, celup = 0; for(let i = 0; i < 12; i++){ const t = Math.min(1, Math.max(0, (dasar - muka) / tinggi)); celup = V * (img === 'besi' ? t : t * t * (3 - 2 * t)); muka = 215 + Math.max(0, tumpah - celup) / 314 * 5; }
      if(celup > tumpah + 1){ tumpah = celup; alir = true; if(henti) henti(); henti = gerakkan(.6, () => {}, () => { alir = false; segar(); }); }
      const FA = rc * celup * 1e-5, T = W - FA, FT = rc * tumpah * 1e-5, penuh = celup >= V - .5, x = 150, y0 = dasar - sampai * q, ys = y0 + simpul * q, kait = ys - 48, yn = kait - 106, yg = 325 - tumpah / 91.6 * 5;
      let o = garis(`M${x} 0V${r1(yn + 4)}M${x} ${r1(kait)}V${r1(ys)}`, '#b98a58', 1.8) + gambar('neraca-pegas', x - 22, yn, 44, 112); for(let i = 0; i <= 7; i++) o += garis(`M${x + 4} ${r1(yn + 26 + i * 60 / 7)}h${i % 2 ? 4 : 7}`, '#59606e', 1.2); const yj = yn + 26 + T / 35 * 60; o += garis(`M${x - 9} ${r1(yj)}H${x + 5}`, '#d6322b', 3, 'stroke-linecap="round"') + teks(x + 27, yn + 62, N(T), 'style="font-size:16px;text-anchor:start"');
      o += gambar(img, x - iw * q / 2, y0, iw * q, ih * q) + kotak(100, muka, 100, 325 - muka, w, 'fill-opacity=".45"') + garis(`M100 ${r1(muka)}H200`, w, 2.4) + (tumpah > 1 ? kotak(240.5, yg, 51, 325 - yg, w, 'fill-opacity=".6"') + garis(`M240.5 ${r1(yg)}H291.5`, w, 2.2) : '') + (alir ? garis(`M243 227Q256 232 258 ${r1(yg)}`, w, 5, 'stroke-linecap="round" stroke-opacity=".85"') : '') + gambar('bejana-pancur', 0, 190, 360, 160);
      const yt = (y0 + dari * q + dasar) / 2; if(FA > .05) o += panahTepi(x, yt + 6 + 1.6 * FA, x, yt - 6 - 1.6 * FA, D, 6);
      const S = 3.1, h1 = W * S, h2 = T * S; o += kotak(12, 324 - h1, 24, h1, J, 'rx="2"') + kotak(54, 324 - h2, 24, h2, '#9aa3b0', 'rx="2"') + kotak(54, 324 - h1, 24, h1 - h2, D, 'rx="2"') + teks(24, 356, 'berat', warna(J, 'font-size:13px')) + kecil(68, 356, 'neraca') + (FA > .05 ? teks(66, 317 - h1, 'apung', warna(D, 'font-size:13px')) : '');
      if(tumpah > 1) o += teks(298, 296, N(FT), warna(D, 'font-size:15px;text-anchor:start')) + kecil(298, 314, tulis(Math.round(tumpah)) + ' cm³', 'start'); atas.innerHTML = o; angka(N(T), N(FT)); if(penuh && !c) coba.add(b);
      kata(!d.v ? `Di udara, neraca menunjukkan berat ${nama.toLowerCase()}: ${N(W)}.` : FT - FA > .05 ? `${nama} sebagian terangkat lagi. Yang tercelup tinggal ${tulis(Math.round(celup))} cm³, jadi gaya apungnya ${N(FA)}.` : penuh ? `<b>Tercelup seluruhnya.</b> Bacaannya berkurang ${N(FA)}, sama dengan berat ${tulis(V)} cm³ ${cair.toLowerCase()} yang tumpah.` : `Baru sebagian yang tercelup. Bacaannya berkurang ${N(FA)}, sama dengan berat ${cair.toLowerCase()} yang tumpah.`, penuh ? 'ok' : ''); lapor(isi, {b, c, penuh, sama: coba.has(0) && coba.has(2), FA: Math.round(FA * 10) / 10});
    }
    segar();
  });
  misi('timbang', {tumpah: k => k.penuh && !k.c, sama: k => k.sama, garam: k => k.penuh && k.FA === 9.6});

  /* ---------- 8. bak: ruang dalamnya x = 40-320, dasar y = 270; 1 cm = 7 satuan, luas alasnya 800 cm², isinya 22 cm; benda 10 x 10 x 10 cm ---------- */
  const GARAM = '#38b0a8', cairnya = r => r < 1000 ? ['minyak', MINYAK] : r > 1000 ? ['air garam', GARAM] : ['air', BIRU], persen = v => desimal(100 * v, 0) + '%';
  // gerak menuju ketinggian baru: yang terapung mengayun lalu tenang, yang tenggelam makin cepat sampai dasar
  const menuju = (dari, ke, jatuh, t) => jatuh ? dari + (ke - dari) * Math.min(1, (t / .9) ** 2) : ke + (dari - ke) * Math.exp(-2.4 * t) * Math.cos(5 * t);
  const pasirnya = m => { const h = 35 * (m - .15); return `M8 73V${r1(73 - h)}Q24 ${r1(70 - h)} 40 ${r1(72.5 - h)}T72 ${r1(73 - h)}V73Z`; };
  buat('bak', isi => {
    let es = false, cair = 0, y = 170, henti = null, lebur = null; const pilih = segmen(isi, 'Benda', ['Kotak pasir', 'Es batu'], i => { es = !!i; tukar(); }), s = bidang(isi, 300, 'Kotak berisi pasir atau es batu di dalam bak berisi cairan, dengan panah berat dan gaya apung');
    const [gb, gc] = lapis(s, '<path fill="#d9b36c"/>' + gambar('kotak-bekal', 0, 0, 80, 80)), [ge] = lapis(s, gambar('es-batu', 0, 0, 80, 80)), [, atas] = lapis(s, gambar('akuarium', 0, 0, 360, 300)), k = kendali(isi), m = geser(k, 'Massa kotak dan pasir', [.2, 1.6, .05, .6], v => desimal(v, 2) + ' kg', gerak), rc = geser(k, 'Massa jenis cairan', [800, 1200, 50, 1000], v => tulis(v) + ' kg/m³', gerak), [tl] = tombol(isi, ['Cairkan esnya', lebutkan]), angka = hasil(isi, ['Benda (kg/m³)', 'Gaya apung (N)']), kata = kabar(isi);
    s.style.marginTop = '12px'; s.setAttribute('viewBox', '0 44 360 256'); const rho = () => es ? 920 : Math.round(m.v * 1000), bagian = () => Math.min(1, rho() / rc.v), muka = f => 270 - 7 * (22 + (1000 * f * (1 - cair) + 920 * cair) / 800);
    const tuju = () => { const q = rho() / rc.v; return q > 1 ? 270 : q === 1 ? Math.min(250, Math.max(y, muka(1) + 90)) : muka(q) + 70 * q; };
    function tukar(){ if(lebur) lebur(); lebur = null; cair = 0; m.g.style.display = es ? 'none' : ''; tl.parentNode.style.display = es ? '' : 'none'; tl.textContent = 'Cairkan esnya'; tl.disabled = false; gerak(); }
    function gerak(){ if(lebur) return; if(cair){ cair = 0; tl.textContent = 'Cairkan esnya'; } if(henti) henti(); const dari = y, ke = tuju(), jatuh = rho() > rc.v; henti = gerakkan(2.2, t => { y = Math.min(270, menuju(dari, ke, jatuh, t)); segar(); }, () => { y = ke; segar(); }); }
    function lebutkan(){ if(cair){ cair = 0; y = tuju(); tl.textContent = 'Cairkan esnya'; segar(); return; } if(henti) henti(); y = tuju(); tl.disabled = true; let jalan = true; const h = gerakkan(3, t => { cair = t / 3; const q = Math.cbrt(1 - cair); y = rho() > rc.v ? 270 - 5.75 * cair : muka(bagian()) + 70 * q * bagian(); segar(); }, () => { jalan = false; lebur = null; cair = 1; tl.disabled = false; tl.textContent = 'Bekukan lagi'; segar(); }); lebur = jalan ? h : null; }
    function segar(){
      const rb = rho(), r = rc.v, [nama, w] = cairnya(r), q = Math.cbrt(1 - cair), L = 70 * q, f = Math.min(1, Math.max(0, L > 1 ? (y - muka(bagian())) / L : 0)), ym = muka(cair ? bagian() : f), W = rb / 100 * (1 - cair), FA = r / 100 * bagian() * (1 - cair), geserkan = `translate(140 ${r1(y - 75)})`; gb.style.display = es ? 'none' : ''; ge.style.display = es && q > .02 ? '' : 'none'; if(es) ge.setAttribute('transform', geserkan + ` translate(${r1(40 - 40 * q)} ${r1(75 - 75 * q)}) scale(${q.toFixed(3)})`); else { gb.setAttribute('transform', geserkan); gb.firstChild.setAttribute('d', pasirnya(m.v)); }
      gc.innerHTML = kotak(40, ym, 280, 270 - ym, w, 'fill-opacity=".4"') + garis(`M40 ${r1(ym)}H320`, w, 2.6) + (cair && r < 1000 ? kotak(40, 270 - 8.05 * cair, 280, 8.05 * cair, BIRU, 'fill-opacity=".7"') : '');
      let o = ''; for(const c of [10, 20, 30]) o += garis(`M40 ${270 - 7 * c}h9`, TINTA, 2) + kecil(33, 275 - 7 * c, c, 'end', TINTA); o += kecil(33, 254, 'cm', 'end') + teks(54, 262, nama, 'style="font-size:13px;text-anchor:start"');
      const yc = y - L / 2; if(cair < .02) o += panahTepi(194, yc, 194, yc + 4 * W, J, 6) + panahTepi(166, yc, 166, yc - 4 * FA, D, 6) + teks(226, hindari(yc + 14, ym), 'berat ' + desimal(W, 1) + ' N', warna(J, 'text-anchor:start')) + teks(134, hindari(yc - 6, ym), 'apung ' + desimal(FA, 1) + ' N', warna(D, 'text-anchor:end'));
      if(cair){ const y0 = 270 - 7 * (22 + 1000 * bagian() / 800); o += garis(`M40 ${r1(y0)}H320`, BURUK, 2, 'stroke-dasharray="6 5"') + teks(316, y0 - 8, 'sebelum mencair', warna(BURUK, 'font-size:13px;text-anchor:end')); } atas.innerHTML = o; angka(tulis(rb), cair === 1 ? '–' : desimal(FA, 1)); const V = Math.round(1000 * bagian());
      kata(cair === 1 ? (r === 1000 ? '<b>Permukaannya tetap.</b> Es 920 g mendesak 920 g air, lalu mencair menjadi 920 g air juga.' : V < 920 ? `<b>Permukaannya naik.</b> Air lelehannya 920 cm³, padahal es tadi hanya mendesak ${tulis(V)} cm³ air garam.` : `<b>Permukaannya turun.</b> Air lelehannya 920 cm³, padahal es tadi mendesak ${tulis(V)} cm³ minyak.`) : cair ? 'Esnya sedang mencair. Perhatikan permukaannya.' : rb < r ? `<b>Terapung.</b> Gaya apungnya sama dengan beratnya. Yang tercelup ${tulis(rb)} : ${tulis(r)} = ${persen(rb / r)}.` : rb === r ? '<b>Melayang.</b> Massa jenisnya sama, jadi benda ini tenang di kedalaman mana pun.' : `<b>Tenggelam.</b> Sudah tercelup seluruhnya, tetapi gaya apungnya ${desimal(FA, 1)} N masih kalah dari berat ${desimal(W, 1)} N.`, cair === 1 || rb <= r ? 'ok' : ''); lapor(isi, {es, rb, r, cair});
    }
    pilih(0); tl.parentNode.style.display = 'none'; y = tuju(); segar();
  });
  misi('bak', {melayang: k => !k.es && k.rb === 1000 && k.r === 1000, garam: k => !k.es && k.rb >= 1100 && k.rb < k.r, es: k => k.es && k.cair === 1 && k.r === 1000});

  /* ---------- 8. dua cairan di bak yang sama: air y = 186-270, minyak y = 102-186, masing-masing 12 cm ---------- */
  buat('dua-cairan', isi => {
    let y = 214, henti = null; const s = bidang(isi, 300, 'Kotak berisi pasir di dalam bak berisi air di bawah dan minyak di atas'); s.setAttribute('viewBox', '0 44 360 256'); const [gb, gc] = lapis(s, '<path fill="#d9b36c"/>' + gambar('kotak-bekal', 0, 0, 80, 80)), [, atas] = lapis(s, gambar('akuarium', 0, 0, 360, 300)), k = kendali(isi), m = geser(k, 'Massa jenis kotak', [700, 1100, 20, 820], v => tulis(v) + ' kg/m³', gerak), angka = hasil(isi, ['Di minyak', 'Di air']), kata = kabar(isi);
    const letak = r => r < 800 ? 102 + 70 * r / 800 : r > 1000 ? 270 : 186 + 70 * (r - 800) / 200;
    function gerak(){ if(henti) henti(); const dari = y, ke = letak(m.v), jatuh = m.v > 1000; henti = gerakkan(2, t => { y = Math.min(270, menuju(dari, ke, jatuh, t)); segar(); }, () => { y = ke; segar(); }); }
    function segar(){
      const r = m.v, bawah = r > 1000 ? 1 : Math.max(0, (r - 800) / 200), minyak = r < 800 ? r / 800 : 1 - bawah, W = r / 100, Fm = 8 * minyak, Fa = 10 * bawah; gb.setAttribute('transform', `translate(140 ${r1(y - 75)})`); gb.firstChild.setAttribute('d', pasirnya(r / 1000));
      gc.innerHTML = kotak(40, 186, 280, 84, BIRU, 'fill-opacity=".42"') + kotak(40, 102, 280, 84, MINYAK, 'fill-opacity=".42"') + garis('M40 186H320', BIRU, 2.4) + garis('M40 102H320', MINYAK, 2.4);
      const yc = y - 35, um = 5 * Fm, ua = 5 * Fa; atas.innerHTML = teks(312, 120, 'minyak 800', 'style="font-size:13px;text-anchor:end"') + teks(54, 262, 'air 1.000', 'style="font-size:13px;text-anchor:start"') + panahTepi(198, yc, 198, yc + 5 * W, J, 6) + (Fa > .05 ? panahTepi(162, yc, 162, yc - ua, D, 6) : '') + (Fm > .05 ? panahTepi(162, yc - ua - (Fa > .05 ? 2 : 0), 162, yc - ua - um - (Fa > .05 ? 2 : 0), '#c98a10', 6) : '') + teks(226, hindari(yc + 20, 102, 186), 'berat ' + desimal(W, 1) + ' N', warna(J, 'text-anchor:start')) + (Fa > .05 ? teks(134, hindari(yc + 6, 186), 'air ' + desimal(Fa, 1) + ' N', warna(D, 'text-anchor:end')) : '') + (Fm > .05 ? teks(134, Math.min(179, hindari(yc - (Fa > .05 ? 16 : 4), 102)), 'minyak ' + desimal(Fm, 1) + ' N', warna('#c98a10', 'text-anchor:end')) : '');
      angka(persen(minyak), persen(bawah)); kata(r > 1000 ? '<b>Tenggelam ke dasar.</b> Kotaknya lebih rapat daripada air.' : r < 800 ? `<b>Terapung di minyak.</b> Hanya ${persen(minyak)} yang tercelup, karena kotaknya lebih ringan daripada minyak.` : r === 1000 ? '<b>Melayang di air.</b> Massa jenisnya sama dengan air.' : r === 800 ? '<b>Melayang di minyak.</b> Massa jenisnya sama dengan minyak.' : `Berat ${desimal(W, 1)} N ditopang berdua: ${desimal(Fm, 1)} N oleh minyak dan ${desimal(Fa, 1)} N oleh air.`, r <= 1000 ? 'ok' : ''); lapor(isi, {r});
    }
    y = letak(m.v); segar();
  });
  misi('dua-cairan', {separuh: k => k.r === 900, delapan: k => k.r === 960, dasar: k => k.r === 1020})  /* ---------- 9. selaput sabun: bingkai kawat di tengah x = 100, 1 cm = 14 satuan; tegangan permukaannya 0,03 N/m dan selaputnya bersisi dua, jadi 1 cm kawat menahan 0,6 mN ---------- */
  buat('selaput', isi => {
    const titik = new Map(); let y = 122, keadaan = 'awal', lebar = false, pecah = 0, henti = null;
    const s = bidang(isi, 276, 'Selaput sabun pada bingkai kawat yang tergantung di statif, ditarik sebuah pemberat, di samping grafik beban terhadap panjang kawat'), [, atas] = lapis(s, '<defs><linearGradient id="selaput-sabun" x1="0" y1="0" x2="0" y2="1">' + [[0, '#e9edf5', .3], [.12, '#ffd98a', .75], [.26, '#ff9fd0', .7], [.4, '#8fd0ff', .7], [.54, '#a4f0b8', .65], [.68, '#ffc3e4', .65], [.84, '#a8dcff', .7], [1, '#d7f7c8', .7]].map(([o, w, a]) => `<stop offset="${o}" stop-color="${w}" stop-opacity="${a}"/>`).join('') + '</linearGradient></defs>' + gambar('statif', 0, 0, 200, 276));
    const k = kendali(isi), l = geser(k, 'Panjang kawat geser', [3, 10, 1, 4], v => v + ' cm', celup), f = geser(k, 'Beban', [.6, 6.6, .3, 1.2], v => desimal(v, 1) + ' mN', celup), [bt] = tombol(isi, ['Lebarkan selaputnya', lebarkan]), angka = hasil(isi, ['Tiap 1 cm kawat', 'Titik di grafik']), kata = kabar(isi), tahan = () => .6 * l.v, seimbang = () => Math.abs(f.v - tahan()) < .01;
    function celup(){
      if(henti) henti(); henti = null; y = 122; lebar = false; pecah = 0; if(seimbang()){ keadaan = 'diam'; titik.set(l.v, f.v); return segar(); }
      const turun = f.v > tahan(), laju = Math.min(150, Math.max(34, 42 * Math.abs(f.v - tahan()))), ke = turun ? 200 : 54, lama = Math.abs(ke - 122) / laju; keadaan = turun ? 'turun' : 'naik';
      henti = gerakkan(lama, t => { y = 122 + (ke - 122) * t / lama; segar(); }, () => { y = ke; if(!turun) return segar(); keadaan = 'pecah'; henti = gerakkan(.55, t => { pecah = t / .55; segar(); }, () => { pecah = 1; segar(); }); });
    }
    function lebarkan(){ if(keadaan !== 'diam') return; if(henti) henti(); const dari = y, ke = lebar ? 122 : 164; lebar = !lebar; henti = gerakkan(1, t => { y = dari + (ke - dari) * (1 - (1 - t) ** 2); segar(); }, () => { y = ke; segar(); }); }
    function segar(){
      if(!f) return; const L = l.v, F = f.v, T = tahan(), a = 100 - 7 * L, b = 100 + 7 * L, utuh = keadaan !== 'pecah', diam = keadaan === 'diam', kawat = (d, t) => garis(d, '#566072', t, 'stroke-linecap="round" stroke-linejoin="round"') + garis(d, '#e6ebf2', t * .32, 'stroke-linecap="round" stroke-linejoin="round" transform="translate(-.5 -.6)"'); let o = garis('M100 33V44', '#566072', 3);
      if(utuh) o += kotak(a, 45, b - a, y - 45, 'url(#selaput-sabun)') + (y > 74 ? garis(`M${a + 7} ${r1(y - 12)}V${r1(y - 12 - .45 * (y - 60))}`, '#fff', 3, 'stroke-linecap="round" stroke-opacity=".75"') : ''); else for(let i = 0; i < 12; i++){ const x = a + (b - a) * (i + .5) / 12, h = 60 + (i * 53) % 128, r = 1.6 + (i % 3) * .7; if(pecah < 1) o += `<circle cx="${r1(x)}" cy="${r1(Math.min(258, h + 150 * pecah * pecah))}" r="${r}" fill="#8fd0ff" stroke="#fff" stroke-width=".8" opacity="${r1(1 - .5 * pecah)}"/>`; }
      o += kawat(`M${a} 210V44H${b}V210`, 4.4) + kawat(`M${a - 7} 210h7M${b} 210h7`, 4.4); const q = .55 + .4 * Math.cbrt(F / 6.6), yb = y + 1 + 52 * q, xl = L > 7 ? 0 : b + 7; o += gambar('pemberat', 100 - 20 * q, y - 4 * q + 1, 40 * q, 60 * q) + kawat(`M${a - 7} ${r1(y)}H${b + 7}`, 5);
      if(utuh && y > 100) o += panahTepi(100, y - 3, 100, y - 5 - 7.5 * T, D, 6) + teks(xl || 110, y - 14, 'selaput', warna(D, 'font-size:13px;text-anchor:start')); if(y < 190) o += panahTepi(100, yb, 100, yb + 2 + 7.5 * F, J, 6) + teks(xl || 124, yb - 9, 'beban', warna(J, 'font-size:13px;text-anchor:start'));
      const X = v => 232 + 11 * v, Y = v => 200 - 22 * v; o += garis('M' + [2, 4, 6].map(v => `232 ${Y(v)}H346`).join('M') + 'M' + [5, 10].map(v => `${X(v)} 200V60`).join('M'), 'var(--line-2)', 1.2) + garis('M232 54V200H350', TINTA, 2) + [2, 4, 6].map(v => kecil(226, Y(v) + 5, v, 'end')).join('') + [0, 5, 10].map(v => kecil(X(v), 217, v)).join('') + kecil(214, 42, 'beban (mN)', 'start', TINTA) + kecil(350, 236, 'kawat (cm)', 'end', TINTA);
      if(titik.size > 1) o += garis(`M232 200L${X(10.6)} ${Y(6.36)}`, D, 2, 'stroke-dasharray="6 5"'); for(const [x, v] of titik) o += `<circle cx="${X(x)}" cy="${r1(Y(v))}" r="${diam && x === L ? 6.5 : 4.8}" fill="${D}" stroke="var(--surface)" stroke-width="2"/>`; atas.innerHTML = o;
      bt.disabled = !diam; bt.textContent = lebar ? 'Kembalikan' : 'Lebarkan selaputnya'; angka(diam ? desimal(F / L, 1) + ' mN' : '–', titik.size + ' titik');
      kata(keadaan === 'awal' ? 'Kawatnya masih dipegang. Ubah bebannya untuk melepas.' : diam ? (lebar ? '<b>Tetap diam.</b> Selaput yang lebih lebar menarik sama kuat. Karet tidak begitu.' : `<b>Diam.</b> Kawat ${L} cm menahan ${desimal(F, 1)} mN. ${titik.size > 1 ? 'Titik-titiknya segaris lewat nol.' : 'Titiknya masuk ke grafik.'}`) : keadaan === 'naik' ? '<b>Selaputnya menang.</b> Kawatnya tertarik ke atas sampai selaputnya menutup.' : keadaan === 'turun' ? 'Bebannya menang. Selaputnya melebar dan makin tipis …' : `<b>Selaputnya pecah.</b> Beban ${desimal(F, 1)} mN terlalu berat untuk kawat ${L} cm.`, diam ? 'ok' : keadaan === 'pecah' ? 'no' : ''); lapor(isi, {L, diam, lebar, n: titik.size});
    }
    segar();
  });
  misi('selaput', {diam: k => k.diam && k.L === 5, lebar: k => k.diam && k.lebar, titik: k => k.n >= 3});

  /* ---------- 10. pipa kapiler: muka cairan di cawan y = 206, 1 cm = 14 satuan; setengah lebar pipa di gambar 4 + 10 r (r dalam mm), jadi pipanya diperbesar ---------- */
  buat('kapiler', isi => {
    const Z = [['Air', 'air', 1000, .072, 0, BIRU, 'kaca'], ['Alkohol', 'alkohol', 800, .022, 0, '#e77fb0', 'kaca'], ['Raksa', 'raksa', 13600, .465, 140, RAKSA, 'kaca'], ['Air+lilin', 'air', 1000, .072, 107, BIRU, 'lilin']], coba = Z.map(() => new Set()); let j = 0, y = 0, henti = null;
    const pilih = segmen(isi, 'Cairan', Z.map(z => z[0]), i => { j = i; gerak(); }), s = bidang(isi, 300, 'Pipa kapiler di dalam cawan berisi cairan di sebelah penggaris, dan kaca pembesar yang memperlihatkan bentuk permukaan cairannya'), [, atas] = lapis(s, gambar('cawan', 0, 0, 200, 300)), [, lensa] = lapis(s, ''), [, depan] = lapis(s, gambar('lup', 206, 22, 150, 200)); s.style.marginTop = '12px';
    const k = kendali(isi), r = geser(k, 'Jari-jari pipa', [.12, 1.2, .06, .6], v => desimal(v, 2) + ' mm', gerak), angka = hasil(isi, ['Kenaikan h', 'r × h (mm·cm)']), kata = kabar(isi), rh = () => { const [, , rho, g, q] = Z[j]; return 2 * g * Math.cos(q * Math.PI / 180) / (rho * G) * 1e5; }, tinggi = () => rh() / r.v;
    function gerak(){ if(!r) return; if(henti) henti(); const dari = y, ke = 206 - 14 * tinggi(); henti = gerakkan(.9, t => { y = dari + (ke - dari) * (1 - (1 - t / .9) ** 3); segar(); }, () => { y = ke; coba[j].add(r.v); segar(true); }); }
    // cairan di dalam pipa: tengah permukaannya di yt, dindingnya di c - w dan c + w, sampai kedalaman yb
    const isiPipa = (c, w, yt, yb, q, warnanya) => { const cos = Math.cos(q * Math.PI / 180), lekuk = w * (1 - Math.sin(q * Math.PI / 180)) / Math.abs(cos), R = r1(w / Math.abs(cos)), tepi = r1(yt - Math.sign(cos) * lekuk), busur = `M${r1(c - w)} ${tepi}A${R} ${R} 0 0 ${cos > 0 ? 0 : 1} ${r1(c + w)} ${tepi}`; return [`<path d="${busur}V${yb}H${r1(c - w)}Z" fill="${warnanya}" fill-opacity=".72"/>` + garis(busur, warnanya, 2.2), tepi]; };
    function segar(tiba){
      const [, nama, , , q, w, dinding] = Z[j], h = (206 - y) / 14, l = 4 + 10 * r.v, a = 80 - l, b = 80 + l, naik = q < 90, lilin = dinding === 'lilin';
      let o = kotak(24.5, 206, a - 29.5, 70, w, 'fill-opacity=".45"') + kotak(b + 5, 206, 130.5 - b, 70, w, 'fill-opacity=".45"') + kotak(a - 5, 270, b - a + 10, 6, w, 'fill-opacity=".45"') + garis(`M24.5 206H${r1(a - 5)}M${r1(b + 5)} 206H135.5`, w, 2.2);
      o += isiPipa(80, l, y, 270, q, w)[0] + [a - 5, b].map(x => kotak(x, 22, 5, 248, lilin ? '#efd890' : '#cfe8f2', 'fill-opacity=".85" stroke="#7da9bd" stroke-width="1"')).join('');
      for(let c = -4; c <= 12; c++) o += garis(`M150 ${206 - 14 * c}h${c % 5 ? 6 : 10}`, '#4a3714', c % 5 ? 1.2 : 2);
      for(const c of [0, 5, 10]) o += `<text x="167" y="${210.5 - 14 * c}" font-size="13" font-weight="700" text-anchor="middle" fill="#4a3714">${c}</text>`;
      const xp = b > 90 ? 122 : 114; if(Math.abs(h) > .3) o += garis(`M${r1(b + 7)} ${r1(y)}H150`, D, 1.6, 'stroke-dasharray="4 3"'); if(Math.abs(h) > .8) o += panahTepi(xp, 206, xp, y, D, 4.5);
      atas.innerHTML = o + `<circle cx="80" cy="${r1(y)}" r="${r1(l + 9)}" fill="none" stroke="${TINTA}" stroke-width="1.6"/>`;
      // isi kaca pembesar: pusat (276, 92), jari-jari 60
      const [air, tepi] = isiPipa(276, 34, naik ? 109 : lilin ? 89 : 84, 160, q, w), cx = lilin ? 307 : 310, u = q * Math.PI / 180, m = [250, tepi + (naik ? 17 : 13)], la = naik ? 27 : lilin ? 13 : 10, lk = naik ? 11 : lilin ? 15 : 20;
      let p = '<clipPath id="lensa-kapiler"><circle cx="276" cy="92" r="60"/></clipPath><g clip-path="url(#lensa-kapiler)">' + kotak(212, 28, 128, 128, 'var(--surface)') + air + [230, 310].map(x => kotak(x, 28, 12, 128, '#cfe8f2', 'fill-opacity=".9" stroke="#7da9bd" stroke-width="1.4"')).join('') + (lilin ? kotak(242, 28, 3, 128, '#e2b93f') + kotak(307, 28, 3, 128, '#e2b93f') : '');
      p += garis(`M${cx} ${tepi}l${r1(-30 * Math.sin(u))} ${r1(30 * Math.cos(u))}`, TINTA, 2, 'stroke-dasharray="5 3"') + (q ? garis(`M${cx} ${r1(tepi + 15)}A15 15 0 0 1 ${r1(cx - 15 * Math.sin(u))} ${r1(tepi + 15 * Math.cos(u))}`, TINTA, 2) + teks(cx - 21, tepi + 26, 'θ', 'style="font-size:15px"') : '');
      lensa.innerHTML = p + panahTepi(m[0], m[1], m[0] - la, m[1], D, 4.5) + panahTepi(m[0], m[1], m[0] + lk, m[1] + lk, J, 4.5) + `<circle cx="${m[0]}" cy="${r1(m[1])}" r="4.5" fill="var(--ink)" stroke="var(--surface)" stroke-width="1.5"/></g>`;
      depan.innerHTML = garis(`M${r1(80 + l + 9)} ${r1(y)}L213 ${r1(92 + Math.max(-14, Math.min(26, (y - 92) * .2)))}`, SAMAR, 1.4, 'stroke-dasharray="2 4"') + teks(204, 186, 'adhesi', warna(D, 'font-size:13px;text-anchor:start')) + teks(204, 206, 'kohesi', warna(J, 'font-size:13px;text-anchor:start')) + teks(204, 232, 'θ = ' + q + '°', 'style="text-anchor:start"') + teks(204, 256, 'meniskus ' + (naik ? 'cekung' : 'cembung'), 'style="font-size:13px;text-anchor:start"');
      angka(desimal(tinggi(), 1) + ' cm', desimal(rh(), 2)); const n = coba[j].size, H = desimal(Math.abs(tinggi()), 1);
      kata(`<b>${naik ? 'Naik' : 'Turun'} ${H} cm.</b> ` + (n >= 3 && tiba ? `Hasil r × h selalu ${desimal(rh(), 2)}. Pipa dua kali lebih sempit, ${naik ? 'naiknya' : 'turunnya'} dua kali lipat.` : naik ? `Adhesi ${nama} ke kaca lebih kuat daripada kohesinya, jadi tepinya tertarik naik.` : `Kohesi ${nama} lebih kuat daripada adhesinya ke ${dinding}, jadi ${nama} menjauhi dindingnya.`), naik ? 'ok' : ''); lapor(isi, {j, h: tiba ? tinggi() : null, n});
    }
    pilih(0); y = 206 - 14 * tinggi(); coba[0].add(r.v); segar(true);
  });
  misi('kapiler', {tinggi: k => k.j === 0 && k.h !== null && Math.abs(k.h - 8) < .01, turun: k => k.j === 3 && k.h !== null, tetap: k => k.n >= 3});

  /* ---------- 11. pelat ditarik di atas lapisan cairan: alasnya di y = 196, tebal lapisan 1 mm = 24 satuan, luas pelat 0,02 m² ---------- */
  buat('pelat', isi => {
    const Z = [['Oli', 'Oli', .25, '#b9772a'], ['Gliserin', 'Gliserin', 1.5, '#6fbbe0'], ['Madu', 'Madu', 5, '#e8a317']], deret = new Map(); let j = 2, dx = 0, usai = false, henti = null, lalu = null, kini = null, dobel = false;
    const pilih = segmen(isi, 'Cairan', Z.map(z => z[0]), i => { j = i; tarik(); }), s = bidang(isi, 236, 'Pelat baja ditarik ke kanan di atas lapisan cairan. Garis tinta di dalam cairan menjadi miring, di samping grafik gaya terhadap laju'), [, bawah] = lapis(s, ''), [plat, atas] = lapis(s, gambar('pelat-baja', 0, 0, 130, 30)); s.style.marginTop = '12px'; s.insertBefore(Alat.svg('g'), s.firstChild).innerHTML = gambar('alas-geser', 2, 190, 210, 40);
    const k = kendali(isi), v = geser(k, 'Laju pelat', [.05, .4, .05, .1], x => desimal(x, 2) + ' m/s', tarik), h = geser(k, 'Tebal lapisan', [2, 5, 1, 4], x => x + ' mm', tarik), [bt] = tombol(isi, ['Tarik lagi', () => tarik()]), angka = hasil(isi, ['Gaya tarik', 'Laju di tengah']), kata = kabar(isi), gaya = () => Z[j][2] * .02 * v.v / h.v * 1000, kunci = () => j + '-' + h.v, angkaF = x => desimal(x, x < 1 ? 2 : 1);
    function tarik(){
      if(!h) return; if(henti) henti(); usai = false; dx = 0; const lama = .18 / v.v; henti = gerakkan(lama, t => { dx = 40 * t / lama; segar(); }, () => {
        dx = 40; usai = true; const F = gaya(), d = deret.get(kunci()) || new Map(); d.set(v.v, F); deret.delete(kunci()); deret.set(kunci(), d); if(!kini || kini.j !== j || kini.v !== v.v || kini.h !== h.v){ lalu = kini; kini = {j, v: v.v, h: h.v, F}; } dobel = !!lalu && lalu.j === j && lalu.v === v.v && Math.abs(F - 2 * lalu.F) < 1e-6; segar(); });
    }
    function segar(){
      const V = v.v, T = h.v, F = gaya(), yb = 196 - 24 * T, w = Z[j][3], x0 = 52, tinta = '#c2185b', d = deret.get(kunci());
      bawah.innerHTML = kotak(14, yb, 190, 196 - yb, w, 'fill-opacity=".55"') + garis(`M14 ${yb}H204`, w, 1.6) + garis(`M${x0} ${yb}V196`, tinta, 1.6, 'stroke-dasharray="4 4" stroke-opacity=".7"') + garis(`M${x0} 196L${r1(x0 + dx)} ${yb}`, tinta, 4) + [.25, .5, .75].map(q => { const y = 196 - (196 - yb) * q; return dx * q > 7 ? panahTepi(x0, y, x0 + dx * q, y, H, 3) : ''; }).join('');
      plat.setAttribute('transform', `translate(${r1(12 + dx)} ${yb - 23})`); let o = panahTepi(142 + dx, yb - 7, 154 + dx + 1.7 * F, yb - 7, D, 5.5) + teks(142 + dx, yb - 18, angkaF(F) + ' N', warna(D, 'text-anchor:start')) + panahTepi(24 + dx, yb - 32, 40 + dx + 60 * V, yb - 32, H, 4.5) + teks(30 + dx, yb - 42, 'laju', warna(H, 'font-size:13px;text-anchor:start'));
      if(usai) o += teks(x0 + 27, 196 - (196 - yb) / 2 + 5, 'setengah laju pelat', warna(H, 'font-size:13px;text-anchor:start'));
      const X = a => 250 + 250 * a, Y = a => 190 - 7 * a; o += garis(`M250 ${Y(10)}H354M250 ${Y(20)}H354M${X(.2)} 190V46M${X(.4)} 190V46`, 'var(--line-2)', 1.2) + garis('M250 40V190H356', TINTA, 2) + [0, 10, 20].map(a => kecil(244, Y(a) + 5, a, 'end')).join('') + [.2, .4].map(a => kecil(X(a), 207, desimal(a, 1))).join('') + kecil(228, 28, 'gaya (N)', 'start', TINTA) + kecil(356, 226, 'laju (m/s)', 'end', TINTA);
      for(const [n, t] of [...deret].slice(-4)){ const aktif = n === kunci(), p = [...t].sort((a, b) => a[0] - b[0]), [a, b] = p[p.length - 1], c = aktif ? D : SAMAR, q = Math.min(.42 / a, 20.6 / b); o += garis(`M250 190L${r1(X(a * q))} ${r1(Y(b * q))}`, c, 1.8, `stroke-dasharray="5 4"${aktif ? '' : ' stroke-opacity=".5"'}`) + p.map(([x, y]) => `<circle cx="${r1(X(x))}" cy="${r1(Y(y))}" r="${aktif ? 4.8 : 3.6}" fill="${c}" ${aktif ? 'stroke="var(--surface)" stroke-width="1.8"' : 'fill-opacity=".55"'}/>`).join(''); }
      atas.innerHTML = o; angka(angkaF(F) + ' N', desimal(V / 2, 3) + ' m/s'); bt.disabled = !usai; const nama = Z[j][1], n = d ? d.size : 0;
      kata(!usai ? `${nama} mulai terseret pelat …` : dobel && lalu.h !== T ? `<b>Gayanya dua kali lipat.</b> Lapisannya menipis dari ${lalu.h} mm menjadi ${T} mm.` : lalu && lalu.j !== j && lalu.v === V && lalu.h === T ? `<b>${nama} butuh ${angkaF(F)} N.</b> ${Z[lalu.j][1]} tadi ${F > lalu.F ? 'hanya' : 'sampai'} ${angkaF(lalu.F)} N.` : n > 1 ? `<b>Perlu ${angkaF(F)} N.</b> ${n} titik ini segaris lewat nol: laju dua kali, gaya dua kali.` : `<b>Perlu ${angkaF(F)} N.</b> Lapisan teratas ikut pelat, lapisan terbawah diam.`, usai ? 'ok' : ''); lapor(isi, {j, F, n, usai, celah: usai && dobel && lalu.h !== T});
    }
    pilih(2); tarik();
  });
  misi('pelat', {garis: k => k.usai && k.n >= 3, celah: k => k.celah, ringan: k => k.usai && k.j === 2 && k.F < 1.5});

  /* ---------- 12. bola baja jatuh di gelas ukur berisi cairan kental: 1 cm = 10 satuan, tanda 0 di y = 66 ---------- */
  buat('jatuh', isi => {
    const Z = [['Gliserin', 'gliserin', 1260, 1.5, '#6fbbe0'], ['Minyak jarak', 'minyak', 960, 1, '#d8c545'], ['Madu', 'madu', 1400, 5, '#e8a317']], B = 7800, KALI = [1, 2, 5, 10, 20, 50, 100, 200], jejak = new Map(), coba = {}; let j = 0, henti = null, t = 0, turun = 0, tahap = 0, kali = 1, lalu = null, banding = null;
    const pilih = segmen(isi, 'Cairan', Z.map(z => z[0]), i => { j = i; siap(); }), s = bidang(isi, 316, 'Bola baja jatuh di gelas ukur berisi cairan kental. Di sebelahnya, ketiga gaya pada bola dan grafik laju terhadap waktu'), [, bawah] = lapis(s, ''), [, atas] = lapis(s, gambar('gelas-ukur', 8, 4, 100, 300)); s.style.marginTop = '12px';
    const k = kendali(isi), R = geser(k, 'Jari-jari bola', [.5, 3, .5, 3], v => desimal(v, 1) + ' mm', siap), [bt] = tombol(isi, ['Jatuhkan', () => jatuh()]), angka = hasil(isi, ['Laju (cm/s)', 'Percepatan (m/s²)']), kata = kabar(isi);
    const akhir = (i, r) => 2 * r * r * G * (B - Z[i][2]) / (9 * Z[i][3]) * 1e-4, tau = (i, r) => 2 * r * r * B / (9 * Z[i][3]) * 1e-3, besar = r => 2.2 + 1.9 * r, angkaV = v => desimal(v, v < 1 ? 2 : 1);   // cm/s dan ms, r dalam mm
    function siap(){ if(!R) return; if(henti) henti(); henti = null; t = turun = tahap = 0; banding = null; bt.disabled = false; segar(); }
    function jatuh(){
      if(bt.disabled) return; siap(); bt.disabled = true; const r = R.v, V = akhir(j, r), T = tau(j, r), dasar = (212 - besar(r)) / 10; tahap = 1; kali = 25;
      henti = gerakkan(2, d => { t = d * 40; turun = V * (t - T * (1 - Math.exp(-t / T))) / 1000; segar(); }, () => {
        const awal = turun, sisa = (dasar - awal) / V; tahap = 2; kali = KALI.find(n => sisa / n <= 4.5) || 500;
        henti = gerakkan(sisa / kali, d => { turun = awal + V * d * kali; segar(); }, () => { henti = null; tahap = 3; turun = dasar; const n = j + '-' + r; jejak.delete(n); jejak.set(n, {j, r, V}); (coba[j] = coba[j] || new Set()).add(r); banding = lalu; lalu = {j, r, V}; bt.disabled = false; segar(); });
      });
    }
    function segar(){
      const r = R.v, V = akhir(j, r), T = tau(j, r), v = tahap > 1 ? V : tahap ? V * (1 - Math.exp(-t / T)) : 0, w = Z[j][4], rb = besar(r), y = 66 + 10 * turun;
      bawah.innerHTML = kotak(36, 50, 44, 229, w, 'fill-opacity=".5"') + garis('M36 50H80', w, 2) + gambar('bola-baja', 58 - rb / .92, y - rb / .92, rb / .46, rb / .46);
      let o = [0, 5, 10, 15, 20].map(c => garis(`M36 ${66 + 10 * c}h9`, TINTA, 1.8) + teks(31, 71 + 10 * c, c, 'style="font-size:13px;text-anchor:end"')).join('') + kecil(31, 40, 'cm', 'end');
      // gaya pada bola yang diperbesar: berat selalu 90 satuan, dan panah ke atas ditumpuk supaya bisa dibandingkan
      const q = 12 + 5 * r, X = 150, C = 170, a = 90 * Z[j][2] / B, f = (90 - a) * v / V, y1 = C - q, y2 = y1 - a, rata = tahap > 1 || v > .985 * V;
      o += gambar('bola-baja', X - q / .92, C - q / .92, q / .46, q / .46) + panahTepi(X, C + q, X, C + q + 90, J, 5.5) + teks(X + 10, C + q + 52, 'berat', warna(J, 'text-anchor:start')) + panahTepi(X, y1, X, y2, D, 5.5) + teks(X + 10, y1 - a / 2 + 3, 'apung', warna(D, 'text-anchor:start'));
      if(f > 5) o += panahTepi(X, y2 - 1, X, y2 - f, BURUK, 5.5); if(f > 24) o += teks(X + 10, y2 - f / 2 + 2, 'gesek', warna(BURUK, 'text-anchor:start'));
      o += garis(`M${X - 20} ${y1 - 90}h40`, rata ? 'var(--ok)' : SAMAR, 2.2, 'stroke-dasharray="5 4"') + kecil(X + 2, y1 - 98, rata ? 'sama dengan berat' : 'panjang panah berat', 'middle', rata ? 'var(--ok)' : SAMAR);
      // grafik laju terhadap waktu
      const PX = m => 242 + 1.38 * m, PY = c => 232 - 11.4 * c, lengkung = (V, T, n) => Array.from({length: 41}, (_, i) => n * i / 40).map((m, i) => (i ? 'L' : 'M') + r1(PX(m)) + ' ' + r1(PY(V * (1 - Math.exp(-m / T))))).join('');
      o += garis([5, 10, 15].map(c => `M242 ${PY(c)}H354`).join('') + `M${PX(40)} 232V60M${PX(80)} 232V60`, 'var(--line-2)', 1.2) + garis('M242 54V232H356', TINTA, 2) + [0, 5, 10, 15].map(c => kecil(236, PY(c) + 5, c, 'end')).join('') + [0, 40, 80].map(m => kecil(PX(m) - (m === 80 ? 3 : 0), 249, m)).join('') + kecil(356, 42, 'laju (cm/s)', 'end', TINTA) + kecil(356, 268, 'waktu (ms)', 'end', TINTA);
      const label = []; if(tahap) label.push([PY(V), desimal(r, 1) + ' mm', D]);
      for(const [n, d] of [...jejak].slice(-5).reverse()){ if(n === j + '-' + r) continue; o += garis(lengkung(d.V, tau(d.j, d.r), 80), SAMAR, 1.8, 'stroke-opacity=".65"'); const Y = PY(d.V); if(label.every(l => Math.abs(l[0] - Y) > 15)) label.push([Y, (d.j === j ? '' : Z[d.j][1] + ' ') + desimal(d.r, 1) + ' mm', SAMAR]); }
      if(tahap) o += garis(lengkung(V, T, t), D, 3.4) + `<circle cx="${r1(PX(t))}" cy="${r1(PY(v))}" r="4.8" fill="${D}" stroke="var(--surface)" stroke-width="1.8"/>`;
      o += (tahap > 1 ? label : label.slice(1)).map(([Y, l, c]) => kecil(353, Y - 7, l, 'end', c)).join(''); if(tahap === 1 || tahap === 2) o += kecil(298, 300, tahap === 1 ? 'diperlambat 25 kali' : kali === 1 ? 'waktu nyata' : `dipercepat ${kali} kali`, 'middle', TINTA);
      atas.innerHTML = o; angka(angkaV(v), tahap ? desimal(tahap > 1 ? 0 : G * (1 - Z[j][2] / B) * Math.exp(-t / T), 1) : '–');
      let p = ''; if(banding && banding.j === j && banding.r !== r){ const [b, c] = [r, banding.r].sort((m, n) => n - m), u = b / c; p = `Jari-jari bola ${desimal(b, 1)} mm itu ${desimal(u, 1)} kali bola ${desimal(c, 1)} mm, dan lajunya ${desimal(u * u, 1)} kali.`; } else if(banding && banding.j !== j && banding.r === r) p = `Di ${Z[banding.j][1]} tadi, bola yang sama turun ${angkaV(banding.V)} cm/s.`;
      kata(tahap === 0 ? `Bola ${desimal(r, 1)} mm siap dijatuhkan. Baru ada berat dan gaya apung, belum ada gaya gesek.` : tahap === 1 ? 'Makin cepat bola turun, makin besar geseknya, dan makin kecil percepatannya.' : tahap === 2 ? '<b>Seimbang.</b> Apung ditambah gesek sama dengan berat, jadi lajunya tetap.' : `<b>Laju akhirnya ${angkaV(V)} cm/s.</b> ${p || 'Sejak ketiga gayanya seimbang, laju itu tidak berubah lagi.'}`, tahap === 3 ? 'ok' : ''); lapor(isi, {j, r, V, usai: tahap === 3, empat: tahap === 3 && [1.5, 3].includes(r) && coba[j].has(1.5) && coba[j].has(3)});
    }
    pilih(0); siap();
  });
  misi('jatuh', {seimbang: k => k.usai && k.j === 0 && k.r === 3, empat: k => k.empat, kental: k => k.usai && k.r === 3 && k.V < 3});
})();
