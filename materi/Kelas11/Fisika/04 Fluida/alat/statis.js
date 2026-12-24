/* Alat bab Fluida, pelajaran 1-11: fluida diam dan fluida kental. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_fluida.py.
   paku, menyelam, sedotan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi, lapis} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', TINTA = 'var(--ink)', AIR = '#4fa6d8', G = 10, P0 = 1e5;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const garis = (d, w = TINTA, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`, kotak = (x, y, w, h, isi, a = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(Math.max(0, w))}" height="${r1(Math.max(0, h))}" fill="${isi}" ${a}/>`;
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  // hitungan dan satuannya pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (kPa|Pa|atm|cm|mm|m|N|kg|J|juta|kali|paku|detik)\b/g, '$1\u00a0$2').replace(/juta Pa/g, 'juta\u00a0Pa');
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
    function lepas(){ if(henti || !h.v) return; const dari = h.v; bl.disabled = true; henti = gerakkan(1.2 + dari * .07, t => { buih = {dari, di: dari * (1 - t / (1.2 + dari * .07))}; segar(); }, () => { henti = null; bl.disabled = false; buih = {dari, di: 0, tiba: true}; segar(); }); }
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
})();
