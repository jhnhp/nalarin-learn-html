/* Alat bab Fluida, pelajaran 13-17: fluida yang mengalir. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_fluida.py.
   pipa, bernoulli, tangki, venturi, pitot, sayap. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi, lapis} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', TINTA = 'var(--ink)', AIR = '#4fa6d8', PEWARNA = '#c2185b', G = 10;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const garis = (d, w = TINTA, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`, kotak = (x, y, w, h, isi, a = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(Math.max(0, w))}" height="${r1(Math.max(0, h))}" fill="${isi}" ${a}/>`;
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  // hitungan dan satuannya pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (kPa|Pa|cm³|cm²|cm|mm|m\/s|km\/jam|m|kN|N|L\/s|L|kali|detik|°)(?![a-z])/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  // gerak yang terus berjalan selama alatnya terlihat: fn(detik); diam di satu saat kalau perangkatnya meminta sedikit gerak
  const hidup = (s, fn) => { let n = 0, awal; if(matchMedia('(prefers-reduced-motion: reduce)').matches) return fn(.3); const detak = kini => { awal ??= kini; fn((kini - awal) / 1000); n = requestAnimationFrame(detak); }; new IntersectionObserver(([e]) => { cancelAnimationFrame(n); if(e.isIntersecting) n = requestAnimationFrame(detak); }).observe(s); };
  // saluran yang lebarnya berubah: isi[i] = volume dari ujung kiri sampai x = a + i * u, untuk mencari letak garis tinta
  const saluran = (a, b, luas, u = 2) => { const n = Math.round((b - a) / u), isi = [0]; for(let i = 1; i <= n; i++) isi.push(isi[i - 1] + (luas(a + (i - 1) * u) + luas(a + i * u)) / 2 * u); return {penuh: isi[n], letak(v){ let p = 0, q = n; while(q - p > 1){ const m = p + q >> 1; isi[m] <= v ? p = m : q = m; } return a + (p + (v - isi[p]) / (isi[q] - isi[p] || 1)) * u; }}; };
  const mulus = (x, a, b) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }

  /* ---------- 13. pipa yang luasnya berubah: kiri selalu 12 cm², garis tinta dilepas tiap selang waktu yang sama ---------- */
  buat('pipa', isi => {
    const KIRI = 12, C = 92, tinggi = a => 40 * Math.sqrt(a / 12), X0 = 6, X3 = 354; let jejak = new Map(), lama = null, vJejak = 0, T = 0, pipa, titik = null;
    const s = bidang(isi, 346, 'Air berwarna mengalir di pipa yang luasnya berubah. Di bawahnya, grafik laju air di kanan terhadap luas bagian kanan'), [dasar, air] = lapis(s, ''), [atas] = lapis(s, ''), k = kendali(isi), a = geser(k, 'Luas bagian kanan', [3, 24, 1, 12], v => v + ' cm²', segar), v = geser(k, 'Laju di kiri', [.25, 1, .05, .5], x => desimal(x, 2) + ' m/s', segar), angka = hasil(isi, ['Laju di kanan', 'Debit']), kata = kabar(isi);
    const h = x => tinggi(KIRI) + (tinggi(a.v) - tinggi(KIRI)) * mulus(x, 150, 200), sisi = (p, q, d, tambah = 0) => { let o = ''; for(let x = p; x < q; x += 4) o += `L${r1(x)} ${r1(C + d * (h(x) + tambah))}`; return o + `L${r1(q)} ${r1(C + d * (h(q) + tambah))}`; }, badan = (p, q, tambah = 0) => 'M' + sisi(p, q, -1, tambah).slice(1) + [...sisi(p, q, 1, tambah).slice(1).split('L')].reverse().map(t => 'L' + t).join('') + 'Z';
    // selang garis tinta 0,5 detik; 1 m/s digambar 80 satuan per detik
    function alir(){
      if(!pipa) return; const satu = 80 * v.v * h(X0) ** 2 * .5, n = Math.floor(T / .5), f = T / .5 - n; let o = '', p = '';
      for(let i = 0; ; i++){ const isiKini = (f + i) * satu; if(isiKini > pipa.penuh + satu) break; const x = Math.min(X3, isiKini >= pipa.penuh ? X3 : pipa.letak(isiKini)), y = i ? pipa.letak(Math.min(pipa.penuh, isiKini - satu)) : X0; if((n - i) % 2 === 0 && x - y > .5) p += badan(y, x); if(isiKini < pipa.penuh) o += `M${r1(x)} ${r1(C - h(x))}V${r1(C + h(x))}`; }
      air.innerHTML = `<path d="${p}" fill="${PEWARNA}" fill-opacity=".2"/>` + garis(o, PEWARNA, 2.4);
    }
    function segar(){
      if(!v) return; const A = a.v, V = KIRI * v.v / A, Q = KIRI * v.v / 10; pipa = saluran(X0, X3, x => h(x) ** 2); if(vJejak !== v.v){ if(jejak.size > 1) lama = {v: vJejak, jejak}; jejak = new Map(); vJejak = v.v; } jejak.set(A, V);
      dasar.innerHTML = `<path d="${badan(X0, X3, 6)}" fill="#c3d0dc" fill-opacity=".55" stroke="#8496a8" stroke-width="1.6"/><path d="${badan(X0, X3)}" fill="${AIR}" fill-opacity=".42" stroke="#5f7488" stroke-width="1.6"/>`;
      let o = `<path d="M${sisi(X0 + 6, X3 - 6, -.62).slice(1)}" fill="none" stroke="#fff" stroke-width="3.4" stroke-opacity=".5" stroke-linecap="round"/>` + teks(76, 18, KIRI + ' cm²') + teks(276, 18, A + ' cm²') + panahTepi(46, 172, 46 + 24 * v.v + 12, 172, H, 5) + teks(46, 194, desimal(v.v, 2) + ' m/s', warna(H, 'text-anchor:start')) + panahTepi(236, 172, 236 + 24 * V + 12, 172, H, 5) + teks(236, 194, desimal(V, 2) + ' m/s', warna(H, 'text-anchor:start'));
      const X = q => 50 + 12 * q, Y = q => 312 - 21 * q, baris = d => [...d].map(([x, y]) => `<circle cx="${r1(X(x))}" cy="${r1(Y(y))}" r="3.6" fill="`), titik2 = (d, w, b) => baris(d).map(t => t + w + `" ${b}/>`).join('');
      o += garis([1, 2, 3, 4].map(q => `M50 ${Y(q)}H344`).join('') + [6, 12, 18, 24].map(q => `M${X(q)} 312V222`).join(''), 'var(--line-2)', 1.2) + garis('M50 220V312H348', TINTA, 2) + [0, 2, 4].map(q => kecil(44, Y(q) + 5, q, 'end')).join('') + [6, 12, 18, 24].map(q => kecil(X(q), 329, q)).join('') + kecil(56, 216, 'laju di kanan (m/s)', 'start', TINTA) + kecil(352, 344, 'luas di kanan (cm²)', 'end', TINTA);
      if(lama) o += titik2(lama.jejak, SAMAR, 'fill-opacity=".45"'); o += titik2(jejak, D, 'fill-opacity=".6"') + `<circle cx="${r1(X(A))}" cy="${r1(Y(V))}" r="6" fill="${D}" stroke="var(--surface)" stroke-width="2"/>`; atas.innerHTML = o; alir();
      angka(desimal(V, 2) + ' m/s', desimal(Q, 2) + ' L/s'); const b = A < KIRI ? KIRI / A : A / KIRI;
      kata(A === KIRI ? 'Luasnya sama, jadi lajunya sama. Coba sempitkan bagian kanan.' : `<b>${A < KIRI ? 'Menyempit' : 'Melebar'} ${desimal(b, 2)} kali, lajunya ${desimal(KIRI / A, 2)} kali.</b> Luas × laju tetap: ${KIRI} × ${desimal(v.v, 2)} = ${A} × ${desimal(V, 2)}.`, A === KIRI ? '' : 'ok'); lapor(isi, {A, V, v: v.v, Q});
    }
    segar(); hidup(s, t => { T = t; alir(); });
  });
  misi('pipa', {tiga: k => Math.abs(k.V - 3 * k.v) < 1e-9, debit: k => Math.abs(k.Q - .9) < 1e-9, pelan: k => k.V < k.v});

  /* ---------- 14. pipa dengan dua tabung tegak: 1 cm = 2,6 satuan, tekanan kiri selalu 4 kPa (kolom air 40 cm), kiri 12 cm² ---------- */
  buat('bernoulli', isi => {
    const X0 = 6, X3 = 354, Y0 = 200, S = 2.6, XA = 76, XB = 284, R = a => 22 * Math.sqrt(a / 12), W = {P: D, h: J, v: H}; let pipa, T = 0;
    const s = bidang(isi, 336, 'Air mengalir di pipa yang luas dan tingginya berubah. Tinggi air di dua tabung tegak menunjukkan tekanannya, dan dua batang di bawah menunjukkan energinya'), [dasar, air] = lapis(s, ''), [atas] = lapis(s, ''), k = kendali(isi), a = geser(k, 'Luas bagian kanan', [6, 18, 1, 12], v => v + ' cm²', segar), t = geser(k, 'Tinggi bagian kanan', [0, 15, 5, 0], v => v + ' cm', segar), v = geser(k, 'Laju di kiri', [.5, 1, .1, .8], x => desimal(x, 1) + ' m/s', segar), angka = hasil(isi, ['Tekanan kiri', 'Tekanan kanan']), kata = kabar(isi);
    const r = x => R(12) + (R(a.v) - R(12)) * mulus(x, 146, 206), y = x => Y0 - S * t.v * mulus(x, 130, 222), tepi = (p, q, d, u = 0) => { const o = []; for(let x = p; x < q; x += 4) o.push(`${r1(x)} ${r1(y(x) + d * (r(x) + u))}`); o.push(`${r1(q)} ${r1(y(q) + d * (r(q) + u))}`); return o; }, badan = (p, q, u = 0) => 'M' + [...tepi(p, q, -1, u), ...tepi(p, q, 1, u).reverse()].join('L') + 'Z';
    function alir(){
      if(!pipa) return; const satu = 90 * v.v * R(12) ** 2 * .4, f = T / .4 % 1; let o = '';
      for(let i = 0; (f + i) * satu < pipa.penuh; i++){ const x = pipa.letak((f + i) * satu); o += `M${r1(x)} ${r1(y(x) - r(x))}V${r1(y(x) + r(x))}`; } air.innerHTML = garis(o, PEWARNA, 2.2);
    }
    function segar(){
      if(!v) return; const V1 = v.v, V2 = 12 * V1 / a.v, P1 = 4, g1 = V1 * V1 / 2, g2 = V2 * V2 / 2, h2 = t.v / 10, P2 = P1 + g1 - g2 - h2; pipa = saluran(X0, X3, x => r(x) ** 2);   // kPa
      const tabung = (x, P) => { const at = y(x) - r(x), m = y(x) - P * 10 * S; return kotak(x - 8, 22, 16, at - 20, '#c3d0dc', 'fill-opacity=".35"') + kotak(x - 8, m, 16, at - m + 3, AIR, 'fill-opacity=".75"') + garis(`M${x - 8} 22V${r1(at)}M${x + 8} 22V${r1(at)}`, '#8496a8', 2); };
      dasar.innerHTML = `<path d="${badan(X0, X3, 5)}" fill="#c3d0dc" fill-opacity=".55" stroke="#8496a8" stroke-width="1.6"/>` + tabung(XA, P1) + tabung(XB, P2) + `<path d="${badan(X0, X3)}" fill="${AIR}" fill-opacity=".55"/>`;
      const Ya = Y0 - 40 * S, Yb = y(XB) - P2 * 10 * S, L = x => 14 + 26 * x, B = 62; let o = garis(`M${XA + 12} ${Ya}H${XB - 10}`, SAMAR, 1.6, 'stroke-dasharray="5 4"') + garis(`M${XB - 8} ${r1(Yb)}h16`, D, 3) + garis(`M${XA - 8} ${Ya}h16`, D, 3) + teks(XA - 14, Ya + 5, '4 kPa', warna(D, 'text-anchor:end')) + teks(XB + 13, Math.min(Yb + 5, y(XB) - r(XB) - 10), desimal(P2, 2) + ' kPa', warna(D, 'font-size:13px;text-anchor:start'));
      o += panahTepi(110, Y0, 110 + L(V1), Y0, H, 5) + panahTepi(306 - L(V2) / 2 + 6, y(300), 306 + L(V2) / 2 + 6, y(300), H, 5) + teks(110, Y0 + 39, desimal(V1, 1) + ' m/s', warna(H, 'text-anchor:start')) + teks(318, y(300) + R(a.v) + 17, desimal(V2, 2) + ' m/s', warna(H));
      [['kiri', P1, 0, g1], ['kanan', P2, h2, g2]].forEach(([n, p, h, g], i) => { let x = 50; const yy = 254 + 30 * i; o += teks(44, yy + 16, n, 'style="font-size:13px;text-anchor:end"'); for(const [j, q] of [['P', p], ['h', h], ['v', g]]){ if(q <= 0) continue; o += kotak(x, yy, B * q, 22, W[j], 'stroke="var(--surface)" stroke-width="1.4"'); if(B * q > 34) o += `<text x="${r1(x + B * q / 2)}" y="${yy + 16}" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">${desimal(q, 2)}</text>`; x += B * q; } });
      o += garis(`M${r1(50 + B * (P1 + g1))} 248V312`, TINTA, 1.6, 'stroke-dasharray="4 3"') + [['P', 50, 'tekanan'], ['h', 138, 'ketinggian'], ['v', 244, 'gerak (kPa)']].map(([j, x, n]) => kotak(x, 321, 10, 10, W[j], 'rx="2"') + kecil(x + 15, 331, n, 'start', TINTA)).join(''); atas.innerHTML = o; alir();
      angka(desimal(P1, 2) + ' kPa', desimal(P2, 2) + ' kPa'); const beda = P2 - P1, cepat = a.v < 12 ? 'Airnya makin cepat' : a.v > 12 ? 'Airnya makin lambat' : '', naik = t.v ? 'pipanya naik' : '';
      kata(Math.abs(beda) < 1e-9 ? 'Luas dan tingginya sama, jadi tekanannya sama.' : `<b>Tekanannya ${beda < 0 ? 'turun' : 'naik'} ${desimal(Math.abs(beda), 2)} kPa.</b> ${cepat && naik ? cepat + ' dan ' + naik : cepat || 'Pipanya naik, lajunya tetap'}. Panjang seluruh batangnya tetap.`, Math.abs(beda) < 1e-9 ? '' : 'ok'); lapor(isi, {A: a.v, h: t.v, P2, beda});
    }
    segar(); hidup(s, d => { T = d; alir(); });
  });
  misi('bernoulli', {sempit: k => k.A <= 8 && !k.h, naik: k => k.A === 12 && k.h === 15, lebih: k => k.beda > .005});

  /* ---------- 15. tangki berlubang: 1 m = 100 satuan, dasar tangki dan papan tempat air jatuh di y = 264, lubangnya di x = 103 ---------- */
  buat('tangki', isi => {
    const X0 = 103, LT = 264, HIJAU = 'var(--w-s)'; let jejak = new Map(), tinggi = null, T = 0, jalur = null;
    const s = bidang(isi, 312, 'Tangki kaca berisi air dengan satu lubang di dindingnya. Air memancar dari lubang itu lalu jatuh di papan berskala'), [dasar] = lapis(s, ''), [, atas] = lapis(s, gambar('tangki', 2, 34, 110, 250)), [pancar] = lapis(s, ''), k = kendali(isi), b = geser(k, 'Tinggi lubang', [.1, 1.9, .1, .3], v => desimal(v, 1) + ' m', segar), a = geser(k, 'Tinggi air', [1.2, 2, .2, 2], v => desimal(v, 1) + ' m', segar), angka = hasil(isi, ['Laju keluar', 'Jatuh sejauh']), kata = kabar(isi);
    s.setAttribute('viewBox', '0 32 360 276');
    const alur = (h, x) => `M${X0} ${r1(LT - 100 * h)}Q${r1(X0 + 50 * x)} ${r1(LT - 100 * h)} ${r1(X0 + 100 * x)} ${LT}`;
    function alir(){ if(jalur) pancar.innerHTML = garis(jalur, AIR, 6.5, 'stroke-linecap="round"') + garis(jalur, '#fff', 2.4, `stroke-dasharray="9 15" stroke-dashoffset="${r1(-T * 70 % 24)}" stroke-opacity=".85"`); else pancar.innerHTML = ''; }
    function segar(){
      if(!a) return; const H = a.v, h2 = b.v, h1 = +(H - h2).toFixed(2), keluar = h1 > .001, v = keluar ? Math.sqrt(2 * G * h1) : 0, x = keluar ? 2 * Math.sqrt(h1 * h2) : 0, Y = LT - 100 * h2, M = LT - 100 * H; if(tinggi !== H){ jejak = new Map(); tinggi = H; }
      dasar.innerHTML = kotak(14, M, 86, 100 * H, AIR, 'fill-opacity=".5"') + garis(`M14 ${M}H100`, AIR, 2.4); let o = kotak(2, LT, 356, 17, '#c98d55', 'rx="3" stroke="#8f5f36" stroke-width="1.2"') + garis('M8 270H352M8 275H352', '#a8723f', .9);
      for(let m = 0; m <= 2; m += .5) o += garis(`M${X0 + 100 * m} ${LT}v8`, TINTA, 1.8) + kecil(X0 + 100 * m, 299, desimal(m, 1) + (m === 2 ? ' m' : ''), 'middle', TINTA);
      for(const [h, q] of jejak) if(h !== h2) o += garis(alur(h, q), AIR, 2.4, 'stroke-opacity=".5"') + `<circle cx="${X0}" cy="${r1(LT - 100 * h)}" r="3" fill="${SAMAR}"/>`;
      const ukur = (p, q, w, t) => q - p < 9 ? '' : panahTepi(38, (p + q) / 2, 38, p + 1, w, 2) + panahTepi(38, (p + q) / 2, 38, q - 1, w, 2) + teks(45, (p + q) / 2 + 5, t, warna(w, 'font-size:13px;text-anchor:start')); if(keluar) o += ukur(M, Y, D, desimal(h1, 1) + ' m'); o += ukur(Y, LT, J, desimal(h2, 1) + ' m') + garis(`M20 ${r1(Y)}H100`, TINTA, 1.2, 'stroke-dasharray="3 3"') + `<circle cx="${X0 - 1}" cy="${r1(Y)}" r="4.6" fill="${TINTA}"/>`;
      if(keluar) o += panahTepi(X0 + 8, Y - 13, X0 + 14 + 9 * v, Y - 13, HIJAU, 4.5) + teks(X0 + 22 + 9 * v, Y - 8, desimal(v, 1) + ' m/s', warna(HIJAU, 'text-anchor:start')) + `<ellipse cx="${r1(X0 + 100 * x)}" cy="${LT}" rx="11" ry="3.4" fill="${AIR}"/>`; atas.innerHTML = o; jalur = keluar ? alur(h2, x) : null; alir();
      if(keluar) jejak.set(h2, x); const pasangan = keluar && Math.abs(H - 2 * h2) > .01 && [...jejak.keys()].some(h => Math.abs(h + h2 - H) < .001), tengah = Math.abs(H - 2 * h2) < .01, n = jejak.size;
      angka(keluar ? desimal(v, 1) + ' m/s' : '0', keluar ? desimal(x, 2) + ' m' : '–');
      kata(!keluar ? 'Lubangnya tidak lebih rendah dari muka air, jadi tidak ada air yang keluar.' : tengah && n >= 3 ? `<b>Ini yang paling jauh.</b> Lubangnya tepat di tengah tinggi air.` : pasangan ? `<b>Jatuh di tempat yang sama</b> dengan air dari lubang ${desimal(H - h2, 1)} m.` : h2 < H / 2 ? 'Lubangnya dalam, jadi airnya deras. Namun, air ini cepat sampai di papan.' : 'Lubangnya dangkal, jadi airnya pelan. Namun, air ini lama di udara.', keluar && (pasangan || tengah && n >= 3) ? 'ok' : ''); lapor(isi, {v: keluar ? v : 0, jauh: tengah && n >= 3, sama: pasangan});
    }
    segar(); hidup(s, t => { T = t; alir(); });
  });
  misi('tangki', {jauh: k => k.jauh, sama: k => k.sama, enam: k => Math.abs(k.v - 6) < 1e-6});

  /* ---------- 16a. venturimeter: pipa 12 cm² dengan leher 4, 6, atau 8 cm²; 1 cm kolom air = 2,6 satuan ---------- */
  buat('venturi', isi => {
    const X0 = 6, X3 = 354, Y0 = 176, S = 2.6, XA = 62, XB = 190, P1 = 40, R = a => 22 * Math.sqrt(a / 12), beda = (v, a) => v * v * ((12 / a) ** 2 - 1) / (2 * G) * 100, titik = new Map(), RAHASIA = [.7, .4, .8, .5]; let pipa, T = 0, rahasia = 0, ke = 0;
    const s = bidang(isi, 372, 'Air mengalir di pipa yang menyempit di tengah. Selisih tinggi air di dua tabung tegaknya digambar di grafik terhadap laju air'), [dasar, air] = lapis(s, ''), [atas] = lapis(s, ''), k = kendali(isi), v = geser(k, 'Laju di pipa lebar', [.1, .9, .1, .4], x => desimal(x, 1) + ' m/s', segar), a = geser(k, 'Luas leher', [4, 8, 2, 6], x => x + ' cm²', segar), angka = hasil(isi, ['Laju air', 'Selisih tinggi']), [tutup] = tombol(isi, ['Coba aliran rahasia', b => { rahasia = rahasia ? 0 : RAHASIA[ke++ % 4]; b.textContent = rahasia ? 'Buka pipanya' : 'Coba aliran rahasia'; if(rahasia) v.v = .1; segar(); }]), kata = kabar(isi);
    s.setAttribute('viewBox', '0 34 360 338');
    const r = x => R(12) + (R(a.v) - R(12)) * (mulus(x, 104, 156) - mulus(x, 226, 300)), tepi = (d, u = 0) => { const o = []; for(let x = X0; x <= X3; x += 4) o.push(`${x} ${r1(Y0 + d * (r(x) + u))}`); return o; }, badan = u => 'M' + [...tepi(-1, u), ...tepi(1, u).reverse()].join('L') + 'Z';
    function alir(){
      if(!pipa) return; if(rahasia){ air.innerHTML = ''; return; } const satu = 90 * v.v * R(12) ** 2 * .4, f = T / .4 % 1; let o = '';
      for(let i = 0; (f + i) * satu < pipa.penuh; i++){ const x = pipa.letak((f + i) * satu); o += `M${r1(x)} ${r1(Y0 - r(x))}V${r1(Y0 + r(x))}`; } air.innerHTML = garis(o, PEWARNA, 2.2);
    }
    function segar(){
      if(!a) return; const A = a.v, kini = rahasia || v.v, h = beda(kini, A), hv = beda(v.v, A), HIJAU = 'var(--w-s)'; pipa = saluran(X0, X3, x => r(x) ** 2); v.g.firstChild.textContent = rahasia ? 'Perkiraan lajumu' : 'Laju di pipa lebar';
      if(!titik.has(A)) titik.set(A, new Map()); const lama = titik.get(A); if(!rahasia) lama.set(v.v, h);
      const Ya = Y0 - P1 * S, Yb = Y0 - (P1 - h) * S, tabung = (x, y) => { const at = Y0 - r(x); return kotak(x - 8, 48, 16, at - 46, '#c3d0dc', 'fill-opacity=".35"') + kotak(x - 8, y, 16, at - y + 3, AIR, 'fill-opacity=".75"') + garis(`M${x - 8} 48V${r1(at)}M${x + 8} 48V${r1(at)}`, '#8496a8', 2); };
      dasar.innerHTML = `<path d="${badan(5)}" fill="#c3d0dc" fill-opacity=".55" stroke="#8496a8" stroke-width="1.6"/>` + tabung(XA, Ya) + tabung(XB, Yb) + `<path d="${badan(0)}" fill="${AIR}" fill-opacity=".55"/>`;
      let o = rahasia ? `<path d="${badan(5)}" fill="#8f9cab" stroke="#66758a" stroke-width="1.6"/><path d="M${tepi(-.6).slice(2, -2).join('L')}" fill="none" stroke="#fff" stroke-width="5" stroke-opacity=".45" stroke-linecap="round"/>` : panahTepi(92, Y0, 92 + 30 * kini + 10, Y0, HIJAU, 5) + panahTepi(XB - 6 - 15 * 12 * kini / A, Y0, XB + 2 + 15 * 12 * kini / A, Y0, HIJAU, 5);
      o += teks(XA, Y0 + 44, rahasia ? '? m/s' : desimal(kini, 1) + ' m/s', warna(HIJAU)) + (rahasia ? '' : teks(XB, Y0 + 44, desimal(12 * kini / A, 2) + ' m/s', warna(HIJAU))) + kecil(XA + 38, 60, '12 cm²', 'start', TINTA) + kecil(XB + 14, 60, A + ' cm²', 'start', TINTA);
      o += garis(`M${XA + 10} ${Ya}H${XB + 50}`, SAMAR, 1.6, 'stroke-dasharray="5 4"') + garis(`M${XB + 10} ${r1(Yb)}H${XB + 50}`, SAMAR, 1.6, 'stroke-dasharray="5 4"') + (h * S > 13 ? panahTepi(XB + 40, (Ya + Yb) / 2, XB + 40, Ya + 1, D, 2.4) + panahTepi(XB + 40, (Ya + Yb) / 2, XB + 40, Yb - 1, D, 2.4) : garis(`M${XB + 40} ${Ya}V${r1(Yb)}`, D, 3)) + teks(XB + 56, (Ya + Yb) / 2 + 5, desimal(h, 1) + ' cm', warna(D, 'text-anchor:start'));
      const X = q => 46 + 330 * q, Y = q => 340 - 2.8 * q, kurva = (b, w, a_) => { let p = ''; for(let q = 0; q <= .9001; q += .03) p += `${p ? 'L' : 'M'}${r1(X(q))} ${r1(Y(beda(q, b)))}`; return garis(p, w, 2, a_); };
      o += garis([10, 20, 30].map(q => `M46 ${Y(q)}H346`).join('') + [.3, .6, .9].map(q => `M${X(q)} 340V252`).join(''), 'var(--line-2)', 1.2) + garis('M46 250V340H350', TINTA, 2) + [0, 10, 20, 30].map(q => kecil(40, Y(q) + 5, q, 'end')).join('') + [.3, .6, .9].map(q => kecil(X(q), 356, desimal(q, 1))).join('') + kecil(52, 246, 'selisih tinggi (cm)', 'start', TINTA) + kecil(352, 370, 'laju di pipa lebar (m/s)', 'end', TINTA);
      for(const [b, isi_] of titik) if(b !== A){ if(isi_.size > 2) o += kurva(b, SAMAR, 'stroke-opacity=".35"'); for(const [q, y] of isi_) o += `<circle cx="${r1(X(q))}" cy="${r1(Y(y))}" r="3.4" fill="${SAMAR}" fill-opacity=".5"/>`; }
      if(lama.size > 2) o += kurva(A, D, 'stroke-opacity=".45"'); for(const [q, y] of lama) o += `<circle cx="${r1(X(q))}" cy="${r1(Y(y))}" r="3.8" fill="${D}" fill-opacity=".65"/>`;
      if(rahasia) o += garis(`M46 ${r1(Y(h))}H346`, D, 2.4, 'stroke-dasharray="6 4"') + garis(`M${r1(X(v.v))} 340V${r1(Y(hv))}`, SAMAR, 1.6, 'stroke-dasharray="4 3"'); o += `<circle cx="${r1(X(v.v))}" cy="${r1(Y(hv))}" r="6.4" fill="${rahasia ? 'var(--surface)' : D}" stroke="${rahasia ? D : 'var(--surface)'}" stroke-width="2.4"/>`; atas.innerHTML = o; alir();
      const tepat = rahasia && Math.abs(rahasia - v.v) < .001, separuh = [...lama].find(([q]) => Math.abs(2 * q - v.v) < .001), longgar = [...titik].some(([b, m]) => b > A && m.has(v.v)), sempit = !rahasia && longgar;
      angka(rahasia ? (tepat ? desimal(rahasia, 1) + ' m/s' : '?') : desimal(kini, 1) + ' m/s', desimal(h, 1) + ' cm');
      kata(rahasia ? (tepat ? `<b>Tepat, ${desimal(rahasia, 1)} m/s.</b> Kamu mengukur laju air tanpa melihat airnya.` : `Kalau lajunya ${desimal(v.v, 1)} m/s, selisihnya ${desimal(hv, 1)} cm. Yang terlihat di tabung ${desimal(h, 1)} cm.`) : separuh ? `<b>Lajunya 2 kali, selisihnya 4 kali.</b> Dari ${desimal(separuh[1], 1)} cm menjadi ${desimal(h, 1)} cm.` : sempit ? '<b>Lehernya lebih sempit, selisihnya lebih besar.</b> Air di leher lebih cepat, jadi tekanannya lebih kecil.' : 'Tekanan di leher lebih kecil, jadi air di tabungnya lebih rendah.', tepat || !rahasia && (separuh || sempit) ? 'ok' : ''); lapor(isi, {dua: !rahasia && !!separuh, sempit, tepat});
    }
    segar(); hidup(s, t => { T = t; alir(); });
  });
  misi('venturi', {dua: k => k.dua, sempit: k => k.sempit, rahasia: k => k.tepat});

  /* ---------- 16b. tabung Pitot terbelah dan pipa U berisi air: 1 cm = 4 satuan, udara 1,2 kg/m³ ---------- */
  buat('pitot', isi => {
    const YT = 56, DIAM = 180, S = 4, HIJAU = 'var(--w-s)', beda = v => 1.2 * v * v / (2 * 1000 * G) * 100, laju = h => Math.sqrt(2 * 1000 * G * h / 100 / 1.2); let T = 0, jebak = null, awal = 0;
    const s = bidang(isi, 300, 'Tabung Pitot terbelah di dalam aliran udara, tersambung ke pipa U berisi air dan penunjuk laju'), [udara, cair] = lapis(s, ''), [, atas] = lapis(s, gambar('alat-pitot', 0, 0, 360, 300)), k = kendali(isi), v = geser(k, 'Laju udara', [0, 60, 5, 20], x => x + ' m/s', segar), angka = hasil(isi, ['Laju udara', 'Laju terbaca']), [sumbat] = tombol(isi, ['Sumbat lubang depan', b => { if(jebak == null){ jebak = beda(v.v); awal = v.v; } else jebak = null; b.textContent = jebak == null ? 'Sumbat lubang depan' : 'Buka lubang depan'; segar(); }]), kata = kabar(isi);
    const arus = [-50, -37, -24, -11, 11, 24, 37, 50].map(d => { let p = ''; for(let x = 0; x <= 360; x += 6){ const q = mulus(x, 26, 84); p += `${p ? 'L' : 'M'}${x} ${r1(YT + Math.sign(d) * Math.sqrt(d * d + 22 * 22 * q))}`; } return p; }).join('');
    function alir(){ if(!v) return; const o = r1(-(T * 5 * v.v) % 34); udara.innerHTML = v.v ? garis(arus, '#7fb4dc', 2.4, `stroke-dasharray="16 18" stroke-dashoffset="${o}" stroke-linecap="round" stroke-opacity=".8"`) + (jebak == null ? garis(`M0 ${YT}H58`, D, 3, `stroke-dasharray="16 18" stroke-dashoffset="${o}" stroke-linecap="round"`) : '') : ''; }
    function segar(){
      if(!v) return; const h = jebak ?? beda(v.v), baca = laju(h), yL = DIAM - h * S / 2, yR = DIAM + h * S / 2, tersumbat = jebak != null, kuat = r1(.12 + .6 * Math.min(1, h / 21.6)) || .1;
      cair.innerHTML = `<path d="M140 ${r1(yL)}V226A40 40 0 0 0 220 226V${r1(yR)}" fill="none" stroke="${AIR}" stroke-width="20" stroke-opacity=".85"/>`;
      let o = kotak(64, 51, 196, 10, D, `fill-opacity="${kuat}"`) + kotak(82, 40, 168, 8, J, 'fill-opacity=".4"') + kotak(82, 64, 168, 8, J, 'fill-opacity=".4"');
      o += garis(`M34 84L58 62`, D, 1.6) + kecil(4, 98, 'udara', 'start', D) + kecil(4, 113, 'berhenti', 'start', D) + garis('M108 18V34', J, 1.6) + kecil(108, 13, 'udara lewat', 'middle', J);
      if(v.v) o += panahTepi(226, 14, 226 + 14 + 1.1 * v.v, 14, HIJAU, 5); if(tersumbat) o += `<circle cx="61" cy="${YT}" r="10" fill="#eef8ff" stroke="#8fc3e4" stroke-width="2"/><path d="M56 53l10 6M61 49v14M56 59l10-6" stroke="#5fa3cf" stroke-width="1.6"/>`;
      if(h > .05) o += garis(`M152 ${r1(yL)}H256M232 ${r1(yR)}H256`, SAMAR, 1.6, 'stroke-dasharray="5 4"'); o += (h * S > 13 ? panahTepi(247, DIAM, 247, yL + 1, D, 2.4) + panahTepi(247, DIAM, 247, yR - 1, D, 2.4) : '') + teks(262, DIAM + 5, desimal(h, 1) + ' cm', warna(D, 'text-anchor:start')) + kecil(180, 270, 'air', 'middle', TINTA);
      const CX = 316, CY = 238, q = l => (225 - 270 * Math.min(1, l / 60)) * Math.PI / 180, letak = (l, j) => `${r1(CX + j * Math.cos(q(l)))} ${r1(CY - j * Math.sin(q(l)))}`;
      o += `<circle cx="${CX}" cy="${CY}" r="35" fill="#1f2a3a" stroke="#8496a8" stroke-width="3"/>` + garis([0, 10, 20, 30, 40, 50, 60].map(l => `M${letak(l, 31)}L${letak(l, 25)}`).join(''), '#fff', 2) + `<text x="${CX}" y="${CY + 25}" font-size="13" font-weight="600" text-anchor="middle" fill="#fff">m/s</text>` + garis(`M${CX} ${CY}L${letak(baca, 26)}`, '#ffb347', 3.4, 'stroke-linecap="round"') + `<circle cx="${CX}" cy="${CY}" r="4" fill="#ffb347"/>` + kecil(CX, 292, 'penunjuk laju', 'middle', TINTA);
      atas.innerHTML = o; alir(); angka(v.v + ' m/s', Math.round(baca) + ' m/s'); const salah = tersumbat && v.v !== awal;
      kata(salah ? `<b>Penunjuknya salah.</b> Lajunya sekarang ${v.v} m/s, tetapi tekanan yang terjebak masih menunjukkan ${awal} m/s.` : tersumbat ? 'Udara terjebak di saluran dalam. Sekarang ubah lajunya.' : !v.v ? '<b>Kedua permukaannya sama tinggi.</b> Tanpa aliran udara, tekanannya sama.' : 'Udara yang berhenti menekan lebih kuat daripada udara yang lewat.', salah ? 'no' : !v.v && !tersumbat ? 'ok' : ''); lapor(isi, {v: v.v, h, tersumbat, salah});
    }
    segar(); hidup(s, t => { T = t; alir(); });
  });
  misi('pitot', {rata: k => !k.v && !k.tersumbat, sepuluh: k => k.v === 45 && !k.tersumbat, sumbat: k => k.salah});

  /* ---------- 17. penampang sayap di aliran udara (aliran Joukowski dengan syarat Kutta); gaya angkatnya nol di −4°. Sayap 41,5 m² dan pesawat 7.030 kg seperti N219 ---------- */
  buat('sayap', isi => {
    const K = 36, CX = 172, CY = 106, B = Math.PI / 45, R = 1.1 / Math.cos(B), MX = -.1, MY = 1.1 * Math.tan(B), LUAS = 41.5, BERAT = 70.3, DT = .05, HIJAU = 'var(--w-s)', arus = new Map(); let T = 0, asap = null, hasilAsap = null, henti = null;
    const s = bidang(isi, 212, 'Penampang sayap di aliran udara dari kiri. Garis-garis kecil menunjukkan arah dan laju udara, panah biru gaya angkat, panah jingga berat pesawat'), [dasar, udara] = lapis(s, `<clipPath id="sayap-bingkai"><rect width="360" height="212" rx="14"/></clipPath><rect width="360" height="212" rx="14" fill="var(--surface-2)"/>`), [atas] = lapis(s, ''), k = kendali(isi), v = geser(k, 'Laju pesawat', [30, 90, 5, 50], x => x + ' m/s', segar), a = geser(k, 'Sudut serang', [-4, 12, 1, 2], x => tulis(x) + '°', segar), angka = hasil(isi, ['Laju di atas', 'Laju di bawah']), [lepas] = tombol(isi, ['Lepaskan asap', lepaskan]), kata = kabar(isi);
    udara.setAttribute('clip-path', 'url(#sayap-bingkai)');
    // laju di titik t pada bidang lingkaran (arus datang berlaju 1 dengan sudut q), lalu dipindah ke bidang sayap
    const dari = (x, y, q) => { const p = x - MX, r = y - MY, n = p * p + r * r, c = Math.cos(q), d = Math.sin(q), g = 2 * R * Math.sin(q + B), k2x = (p * p - r * r) / (n * n), k2y = -2 * p * r / (n * n), wx = c - R * R * (c * k2x - d * k2y) + g * r / n, wy = -d - R * R * (c * k2y + d * k2x) + g * p / n, m = (x * x + y * y) ** 2, ex = 1 - (x * x - y * y) / m, ey = 2 * x * y / m, e = ex * ex + ey * ey; return [(wx * ex + wy * ey) / e, -(wy * ex - wx * ey) / e]; };
    function hitung(sudut){
      if(arus.has(sudut)) return arus.get(sudut); const q = sudut * Math.PI / 180, c = Math.cos(q), d = Math.sin(q), layar = (x, y) => [CX + K * (x * c + y * d), CY - K * (y * c - x * d)];
      const di = (X, Y) => { const p = (X - CX) / K, r = (CY - Y) / K, x = p * c - r * d, y = p * d + r * c, ax = x * x - y * y - 4, ay = 2 * x * y, m = Math.sqrt(Math.hypot(ax, ay)), t = Math.atan2(ay, ax) / 2, sx = m * Math.cos(t), sy = m * Math.sin(t), x1 = (x + sx) / 2, y1 = (y + sy) / 2, x2 = (x - sx) / 2, y2 = (y - sy) / 2, luar = Math.hypot(x1 - MX, y1 - MY) > Math.hypot(x2 - MX, y2 - MY), [u, w] = luar ? dari(x1, y1, q) : dari(x2, y2, q); return [K * (u * c + w * d), -K * (w * c - u * d)]; };
      const jalan = y0 => { const o = [[6, y0]]; for(let i = 0, X = 6, Y = y0; i < 330 && X < 380; i++){ const [p, r] = di(X, Y), [p2, r2] = di(X + p * DT / 2, Y + r * DT / 2); X += p2 * DT; Y += r2 * DT; o.push([X, Y]); } return o; };
      // bentuk sayap, dan rata-rata kuadrat lajunya di sisi atas dan bawah; selisihnya tepat sama dengan gaya angkat Bernoulli
      const N = 720, tepi = Array.from({length: N + 1}, (_, i) => { const t = -B + 2 * Math.PI * i / N, x = MX + R * Math.cos(t), y = MY + R * Math.sin(t), m = x * x + y * y; return [x + x / m, y - y / m]; }); let kiri = 0, at = 0, bw = 0; tepi.forEach((p, i) => { if(p[0] < tepi[kiri][0]) kiri = i; }); const lebar = 2 - tepi[kiri][0];
      for(let i = 0; i < N; i++){ const t = -B + 2 * Math.PI * (i + .5) / N, [u, w] = dari(MX + R * Math.cos(t), MY + R * Math.sin(t), q), n = (u * u + w * w) * Math.abs(tepi[i + 1][0] - tepi[i][0]) / lebar; if(i < kiri) at += n; else bw += n; }
      const h = {bentuk: 'M' + tepi.map(p => layar(...p).map(r1).join(' ')).join('L') + 'Z', depan: layar(...tepi[kiri]), belakang: layar(2, 0), va: Math.sqrt(at), vb: Math.sqrt(bw), garis: [...Array(15)].map((_, i) => jalan(8 + 14 * i)), asap: [...Array(50)].map((_, i) => jalan(8 + 4 * i))};
      h.pisah = h.asap.findIndex(p => { const t = p.find(([x]) => x >= CX); return t && t[1] > (h.depan[1] + h.belakang[1]) / 2; }); arus.set(sudut, h); return h;
    }
    const letak = (p, t) => { const i = Math.min(p.length - 2, Math.floor(t / DT)), f = Math.min(1, t / DT - i), [x, y] = p[i], [x2, y2] = p[i + 1]; return [x + (x2 - x) * f, y + (y2 - y) * f]; }, sampai = (p, x) => { const i = p.findIndex(t => t[0] >= x); return i < 0 ? p.length * DT : i * DT; };
    function alir(){
      if(!a) return; const h = hitung(a.v); let o = ''; const f = T * 1.5 * v.v / 50 % .6;
      for(const p of h.garis) for(let t = f; t < (p.length - 5) * DT; t += .6){ const [x, y] = letak(p, t), [x2, y2] = letak(p, t + .17); o += `M${r1(x)} ${r1(y)}L${r1(x2)} ${r1(y2)}`; }
      let g = garis(o, '#5f9fd0', 2.5, `stroke-linecap="round" stroke-opacity="${asap == null ? .85 : .3}"`);
      if(asap != null) for(const [i, j] of [[0, h.pisah], [h.pisah, h.asap.length]]) g += garis('M' + h.asap.slice(i, j).map(p => letak(p, asap)).filter(([x]) => x < 376).map(p => p.map(r1).join(' ')).join('L'), PEWARNA, 6, 'stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".8"');
      udara.innerHTML = g;
    }
    function lepaskan(){
      const h = hitung(a.v), xb = h.belakang[0], x0 = h.depan[0], batas = sampai(h.asap[Math.max(0, h.pisah - 3)], xb); if(henti) henti(); hasilAsap = null; asap = 0; lepas.disabled = true; gambarAtas();
      henti = gerakkan(3.4 * 50 / Math.max(40, v.v), (t) => { asap = batas * t / (3.4 * 50 / Math.max(40, v.v)); }, () => { asap = batas; hasilAsap = Math.round((letak(h.asap[Math.min(h.asap.length - 1, h.pisah + 2)], batas)[0] - x0) / (xb - x0) * 100); lepas.disabled = false; henti = null; gambarAtas(); alir(); });
    }
    function segar(){ if(henti) henti(); henti = null; asap = null; hasilAsap = null; if(!a) return; lepas.disabled = false; gambarAtas(); alir(); }
    function gambarAtas(){
      const h = hitung(a.v), U = v.v, va = h.va * U, vb = h.vb * U, F = Math.abs(a.v + 4) < .01 ? 0 : .6 * (va * va - vb * vb) * LUAS / 1000, X = CX - 34, naik = F >= BERAT, pj = q => Math.min(92, 56 * q / BERAT);
      let o = `<path d="${h.bentuk}" fill="#c9d3df" stroke="#66758a" stroke-width="2" stroke-linejoin="round"/>` + panahTepi(X, CY, X, CY + 56, J, 5.5) + (F > .5 ? panahTepi(X, CY, X, CY - pj(F), D, 5.5) : '') + `<circle cx="${X}" cy="${CY}" r="4" fill="${TINTA}"/>`;
      o += teks(X + 12, CY + 76, 'berat ' + desimal(BERAT, 1) + ' kN', warna(J, 'text-anchor:start;font-size:13px')) + teks(X + 12, 20, 'gaya angkat ' + desimal(F, 1) + ' kN', warna(D, 'text-anchor:start;font-size:13px')) + panahTepi(CX + 6, CY - 38, CX + 6 + 42 * h.va, CY - 38, HIJAU, 4.5) + panahTepi(CX + 6, CY + 40, CX + 6 + 42 * h.vb, CY + 40, HIJAU, 4.5);
      if(hasilAsap != null) o += kecil(h.belakang[0] + 14, h.belakang[1] - 26, hasilAsap < 94 ? 'sampai' : 'bersamaan', 'start', TINTA); atas.innerHTML = o; angka(desimal(va, 1) + ' m/s', desimal(vb, 1) + ' m/s');
      if(asap != null && hasilAsap == null) kata('Asapnya sedang melewati sayap …'); else if(hasilAsap != null) kata(hasilAsap < 94 ? `<b>Asap atas sampai lebih dulu.</b> Asap bawah baru menempuh ${hasilAsap}% panjang sayap.` : '<b>Hampir bersamaan.</b> Tanpa gaya angkat, laju di atas dan di bawah sayap sama.', 'ok');
      else kata(!F ? '<b>Tidak ada gaya angkat.</b> Laju di atas dan di bawah sayap sama.' : naik ? '<b>Pesawatnya terangkat.</b> Gaya angkatnya tidak kalah dari berat pesawat.' : `Belum terangkat. Gaya angkatnya masih kurang ${desimal(BERAT - F, 1)} kN.`, naik || !F ? 'ok' : ''); lapor(isi, {asap: hasilAsap != null && hasilAsap < 94, angkat: naik && U === 50, nol: !F});
    }
    segar(); hidup(s, t => { T = t; alir(); });
  });
  misi('sayap', {asap: k => k.asap, angkat: k => k.angkat, nol: k => k.nol});
})();
