/* Alat bab Fluida, pelajaran 13-17: fluida yang mengalir. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_fluida.py.
   pipa, bernoulli. */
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
  const mulus = (x, a, b) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }  /* ---------- 13. pipa yang luasnya berubah: kiri selalu 12 cm², garis tinta dilepas tiap selang waktu yang sama ---------- */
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
  misi('pipa', {tiga: k => Math.abs(k.V - 3 * k.v) < 1e-9, debit: k => Math.abs(k.Q - .9) < 1e-9, pelan: k => k.V < k.v});  /* ---------- 14. pipa dengan dua tabung tegak: 1 cm = 2,6 satuan, tekanan kiri selalu 4 kPa (kolom air 40 cm), kiri 12 cm² ---------- */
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
      const Ya = Y0 - 40 * S, Yb = y(XB) - P2 * 10 * S, L = x => 14 + 26 * x, B = 62; let o = garis(`M${XA + 12} ${Ya}H${XB + 44}`, SAMAR, 1.6, 'stroke-dasharray="5 4"') + garis(`M${XB - 8} ${r1(Yb)}h16`, D, 3) + garis(`M${XA - 8} ${Ya}h16`, D, 3) + teks(XA - 14, Ya + 5, '4 kPa', warna(D, 'text-anchor:end')) + teks(XB - 14, Yb + 5, desimal(P2, 2) + ' kPa', warna(D, 'text-anchor:end'));
      o += panahTepi(110, Y0, 110 + L(V1), Y0, H, 5) + panahTepi(306 - L(V2) / 2 + 6, y(300), 306 + L(V2) / 2 + 6, y(300), H, 5) + teks(110, Y0 + 39, desimal(V1, 1) + ' m/s', warna(H, 'text-anchor:start')) + teks(318, y(300) + R(a.v) + 17, desimal(V2, 2) + ' m/s', warna(H));
      [['kiri', P1, 0, g1], ['kanan', P2, h2, g2]].forEach(([n, p, h, g], i) => { let x = 50; const yy = 254 + 30 * i; o += teks(44, yy + 16, n, 'style="font-size:13px;text-anchor:end"'); for(const [j, q] of [['P', p], ['h', h], ['v', g]]){ if(q <= 0) continue; o += kotak(x, yy, B * q, 22, W[j], 'stroke="var(--surface)" stroke-width="1.4"'); if(B * q > 34) o += `<text x="${r1(x + B * q / 2)}" y="${yy + 16}" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">${desimal(q, 2)}</text>`; x += B * q; } });
      o += garis(`M${r1(50 + B * (P1 + g1))} 248V312`, TINTA, 1.6, 'stroke-dasharray="4 3"') + [['P', 50, 'tekanan'], ['h', 138, 'ketinggian'], ['v', 244, 'gerak (kPa)']].map(([j, x, n]) => kotak(x, 321, 10, 10, W[j], 'rx="2"') + kecil(x + 15, 331, n, 'start', TINTA)).join(''); atas.innerHTML = o; alir();
      angka(desimal(P1, 2) + ' kPa', desimal(P2, 2) + ' kPa'); const beda = P2 - P1, cepat = a.v < 12 ? 'Airnya makin cepat' : a.v > 12 ? 'Airnya makin lambat' : '', naik = t.v ? 'pipanya naik' : '';
      kata(Math.abs(beda) < 1e-9 ? 'Luas dan tingginya sama, jadi tekanannya sama.' : `<b>Tekanannya ${beda < 0 ? 'turun' : 'naik'} ${desimal(Math.abs(beda), 2)} kPa.</b> ${cepat && naik ? cepat + ' dan ' + naik : cepat || 'Pipanya naik, lajunya tetap'}. Panjang seluruh batangnya tetap.`, Math.abs(beda) < 1e-9 ? '' : 'ok'); lapor(isi, {A: a.v, h: t.v, P2, beda});
    }
    segar(); hidup(s, d => { T = d; alir(); });
  });
  misi('bernoulli', {sempit: k => k.A <= 8 && !k.h, naik: k => k.A === 12 && k.h === 15, lebih: k => k.beda > .005});
})();
