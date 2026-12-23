/* Alat bab Perubahan Iklim. Bendanya render Blender, adegannya di contoh/blender/adegan_iklim.py.
   cuaca, selimut, karbon, setara, albedo, karang, rob, enso, nyamuk, ozon, kota. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', AIR = '#4fa6d8', CAHAYA = '#f2b01e';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, tanda = (v, d = 1) => (v > 0 ? '+' : '') + desimal(v, d);
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  // satu kotak ke-k dari lembar gambar selebar W; tiap kotaknya u x v
  const potong = (n, W, T, k, u, v, x, y, w, h, lain = '') => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" viewBox="${k * u} 0 ${u} ${v}" ${lain}><image href="${GAMBAR}${n}.webp" width="${W}" height="${T}"/></svg>`;
  // kotak-kotak gambar yang bisa diketuk
  const ketuk = (s, kunci, fn) => s.querySelectorAll(`[data-${kunci}]`).forEach(q => { const f = () => fn(+q.getAttribute('data-' + kunci)); q.onclick = f; q.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); f(); s.querySelector(`[data-${kunci}="${q.getAttribute('data-' + kunci)}"]`).focus(); } }; });

  /* ---------- 1. cuaca dan iklim: suhu rata-rata tahunan dua kota rekaan ---------- */
  buat('cuaca', isi => {
    const N = 40, acak = i => { const q = Math.sin(i * 127.1 + 11.7) * 43758.5453; return q - Math.floor(q); }, S = [0, 1].map(j => Array.from({length: N}, (_, i) => 26.6 + (j ? .025 * i : 0) + 1.0 * (acak(i + 91 * j) - .5) + .22 * Math.sin(i * 1.3 + j)));
    let j = 0; const pilih = segmen(isi, 'Kota', ['Kota A', 'Kota B'], i => { j = i; segar(); }), s = bidang(isi, 208, 'Grafik suhu rata-rata tahunan. Bagian yang kamu pilih diberi garis arah.'); s.style.marginTop = '12px'; const k = kendali(isi), n = geser(k, 'Banyak tahun yang dilihat', [1, 30, 1, 1], v => v + ' tahun', segar), m = geser(k, 'Mulai dari tahun ke-', [1, 40, 1, 8], v => v, segar), angka = hasil(isi, ['Rata-rata potongan ini', 'Arah garisnya']), kata = kabar(isi);
    function segar(){
      if(!m) return; const awal = Math.min(m.v, N - n.v + 1), A = S[j], P = A.slice(awal - 1, awal - 1 + n.v), rata = P.reduce((a, b) => a + b, 0) / n.v, xm = (n.v - 1) / 2, lereng = n.v < 3 ? null : P.reduce((a, b, i) => a + (i - xm) * (b - rata), 0) / P.reduce((a, _, i) => a + (i - xm) ** 2, 0); if(awal !== m.v) m.v = awal;
      const X = i => 42 + i * 7.9, Y = v => 176 - (v - 25.5) * 52; let o = `<rect x="${r1(X(awal - 1) - 4)}" y="14" width="${r1((n.v - 1) * 7.9 + 8)}" height="162" rx="4" fill="${D}" fill-opacity=".12"/>`; [26, 27, 28].forEach(v => { o += `<path d="M36 ${Y(v)}H356" stroke="var(--line)" stroke-width="1.2"/>` + kecil(32, Y(v) + 4.5, v, 'end'); }); o += `<path d="M36 14V176H356" fill="none" stroke="var(--ink)" stroke-width="1.8"/>` + kecil(4, 12, '°C', 'start') + [1, 10, 20, 30, 40].map(i => kecil(X(i - 1), 193, i)).join('') + kecil(196, 206, 'tahun ke-');
      o += A.map((v, i) => { const kena = i >= awal - 1 && i < awal - 1 + n.v; return `<circle cx="${r1(X(i))}" cy="${r1(Y(v))}" r="${kena ? 4 : 2.6}" fill="${kena ? D : SAMAR}" fill-opacity="${kena ? 1 : .4}"/>`; }).join(''); if(lereng !== null) o += `<path d="M${r1(X(awal - 1))} ${r1(Y(rata - lereng * xm))}L${r1(X(awal + n.v - 2))} ${r1(Y(rata + lereng * xm))}" stroke="${lereng > 0 ? J : H}" stroke-width="4" stroke-linecap="round"/>`; s.innerHTML = o;
      angka(desimal(rata, 1) + ' °C', lereng === null ? 'belum bisa' : `${tanda(lereng * 10)} °C per 10 tahun`); kata(n.v < 3 ? 'Satu atau dua tahun belum menunjukkan arah apa pun.' : n.v < 15 ? 'Potongan pendek mudah berubah arah. Geser tahun mulainya, lalu lihat garisnya.' : n.v < 30 ? 'Makin panjang catatannya, makin tenang garisnya.' : j ? 'Dalam 30 tahun, kota ini jelas makin hangat.' : 'Dalam 30 tahun, garisnya hampir datar. Iklim kota ini tetap.', n.v === 30 ? 'ok' : ''); lapor(isi, {j, n: n.v, lereng});
    }
    pilih(0); segar();
  });
  misi('cuaca', {tipu: k => k.j === 1 && k.n >= 3 && k.n <= 10 && k.lereng < -.03, tetap: k => k.j === 0 && k.n === 30, naik: k => k.j === 1 && k.n === 30});

  /* ---------- 2. selimut gas rumah kaca: panas masuk dan keluar ----------
     Suhu setimbang 14 °C pada 280 ppm, naik 3 °C setiap CO2 dua kali lipat (disederhanakan). Panas dalam W/m². */
  buat('selimut', isi => {
    const MASUK = 240, L = 3.7 / 3; let j = 1, T = 14, henti = null; const pilih = segmen(isi, 'Planet', ['Tanpa gas rumah kaca', 'Dengan gas rumah kaca'], i => { j = i; stop(); T = setimbang(); segar(); }), s = bidang(isi, 230, 'Cahaya Matahari masuk ke Bumi, dan panas keluar menembus selimut gas rumah kaca'); s.style.marginTop = '12px'; const k = kendali(isi), c = geser(k, 'Karbon dioksida', [280, 1120, 70, 280], v => tulis(v) + ' ppm', () => { stop(); segar(); }), [bt] = tombol(isi, ['Biarkan waktu berjalan', () => jalan()]), angka = hasil(isi, ['Panas masuk', 'Panas keluar', 'Suhu rata-rata']), kata = kabar(isi);
    const setimbang = () => j ? 14 + 3 * Math.log2(c.v / 280) : -18, keluar = () => MASUK - L * (setimbang() - T);
    const stop = () => { if(henti) henti(); henti = null; bt.disabled = false; };
    const jalan = () => { if(henti) return; const T0 = T, T1 = setimbang(); bt.disabled = true; henti = Alat.gerakkan(3, t => { T = T1 + (T0 - T1) * (1 - t / 3) ** 2; segar(false); }, () => { henti = null; bt.disabled = false; T = T1; segar(); }); };
    function segar(kabari = true){
      const Q = keluar(), sisa = MASUK - Q, dingin = T < 0; c.r.disabled = !j; let o = `<rect x="0" y="0" width="360" height="207" fill="${AIR}" fill-opacity=".10"/>`; if(j){ const n = Math.round(c.v / 28), p = Math.min(.5, .12 + c.v / 3000); o += `<rect x="0" y="70" width="360" height="72" fill="${J}" fill-opacity="${r1(p * 10) / 10 * .6}"/>`; for(let i = 0; i < n; i++) o += `<circle cx="${r1(8 + i * .618034 % 1 * 344)}" cy="${r1(76 + i * .754878 % 1 * 60)}" r="2.6" fill="#8a4b1c" fill-opacity=".75"/>`; }
      o += gambar('bumi-darat', 0, 170, 360, 60) + (dingin ? '<rect x="0" y="168" width="360" height="40" fill="#eaf6fd" fill-opacity=".72"/>' : '') + Alat.panahTepi(76, 8, 76, 178, CAHAYA, 13) + Alat.panahTepi(238, 178, 238, 10, J, 5 + 8 * Math.max(0, 1 - sisa / 9)); if(j) o += Alat.panahTepi(268, 104, 300, 176, J, 4 + c.v / 200) + kecil(312, 160, 'kembali', 'start').replace('x="312"', 'x="356"').replace('text-anchor:start', 'text-anchor:end') ;
      o += teks(96, 32, 'cahaya masuk', warna('var(--ink)', 'font-size:13px;text-anchor:start')) + teks(258, 32, 'panas keluar', warna('var(--ink)', 'font-size:13px;text-anchor:start')) + (sisa > .05 ? teks(158, 164, `tertinggal ${tanda(sisa)}`, warna(BURUK)) : '') + (j ? kecil(158, 110, 'gas rumah kaca') : kecil(158, 110, 'tanpa gas rumah kaca')); s.innerHTML = o;
      angka(MASUK + ' W/m²', desimal(Q, 1) + ' W/m²', desimal(T, 1) + ' °C'); kata(!j ? 'Semua panas dari permukaan langsung lepas. Airnya membeku.' : sisa > .05 ? '<b>Belum seimbang.</b> Panas yang masuk lebih banyak daripada yang keluar, jadi Bumi terus menghangat.' : c.v > 280 ? '<b>Seimbang lagi</b>, tetapi pada suhu yang lebih tinggi.' : 'Seimbang. Suhunya tetap.', !j ? '' : sisa > .05 ? 'no' : 'ok'); if(kabari) lapor(isi, {j, c: c.v, T, sisa});
    }
    pilih(1); segar();
  });
  misi('selimut', {beku: k => k.j === 0, timbun: k => k.j === 1 && k.sisa > 2, seimbang: k => k.j === 1 && k.c === 560 && Math.abs(k.sisa) < .05});

  /* ---------- 3. sumber dan penyerap karbon, miliar ton CO2 per tahun (dibulatkan dari rata-rata 2015–2024) ---------- */
  buat('karbon', isi => {
    const DARAT = 9, LAUT = 12, s = bidang(isi, 216, 'Karbon dioksida naik dari kota dan lahan yang dibakar, dan diserap hutan serta laut'), k = kendali(isi), f = geser(k, 'Bahan bakar fosil', [0, 45, 1, 38], v => v + ' miliar ton', segar), b = geser(k, 'Pembukaan hutan', [0, 10, 1, 4], v => v + ' miliar ton', segar), t = geser(k, 'Hutan baru menyerap', [0, 8, 1, 0], v => v + ' miliar ton', segar), angka = hasil(isi, ['Sumber', 'Penyerap', 'Tersisa di udara']), kata = kabar(isi);
    function segar(){
      if(!t) return; const masuk = f.v + b.v, serap = DARAT + LAUT + t.v, sisa = masuk - serap, tebal = v => 3 + v * .42, naik = (x, y0, v) => v ? Alat.panahTepi(x, y0, x, 62, J, tebal(v)) + teks(x + 14 + tebal(v) / 2, 100, v, warna(J, 'text-anchor:start')) : '', turun = (x, y1, v) => Alat.panahTepi(x, 64, x, y1, H, tebal(v)) + teks(x + 14 + tebal(v) / 2, 100, v, warna(H, 'text-anchor:start'));
      const n = Math.max(0, Math.min(90, 45 + sisa * 1.6)); let o = `<rect x="4" y="4" width="352" height="54" rx="12" fill="${J}" fill-opacity="${r1(.08 + n / 90 * .22) || .1}" stroke="var(--line-2)"/>`; for(let i = 0; i < n; i++) o += `<circle cx="${r1(12 + i * .618034 % 1 * 336)}" cy="${r1(11 + i * .754878 % 1 * 40)}" r="2.4" fill="#8a4b1c" fill-opacity=".6"/>`;
      s.innerHTML = o + teks(180, 36, `CO₂ di udara ${sisa > 0 ? 'bertambah' : sisa < 0 ? 'berkurang' : 'tetap'}`, 'style="font-size:15px"') + gambar('neraca-darat', 0, 126, 360, 90) + naik(48, 138, f.v) + naik(108, 172, b.v) + turun(204, 146, DARAT + t.v) + turun(312, 188, LAUT);
      angka(masuk + ' miliar ton', serap + ' miliar ton', tanda(sisa, 0) + ' miliar ton'); kata(sisa > 0 ? `CO₂ di udara naik kira-kira <b>${desimal(sisa / 7.8, 1)} ppm</b> dalam setahun.` : sisa === 0 ? '<b>Seimbang.</b> Yang dilepas sama dengan yang diserap. Ini yang disebut emisi nol bersih.' : 'Penyerapnya menang. CO₂ di udara mulai turun.', sisa > 0 ? '' : 'ok'); lapor(isi, {f: f.v, b: b.v, t: t.v, sisa});
    }
    segar();
  });
  misi('karbon', {hutan: k => k.f === 38 && k.b === 0 && k.t === 8, seimbang: k => k.sisa === 0 && k.f > 0, turun: k => k.sisa < 0 && k.f > 0});

  /* ---------- 4. menyetarakan pembakaran ---------- */
  buat('setara', isi => {
    const B = [['Heptana', 'C₇H₁₆', 7, 16, 0], ['Pentana', 'C₅H₁₂', 5, 12, 0], ['Etanol', 'C₂H₅OH', 2, 6, 1]]; let j = 0; const pilih = segmen(isi, 'Bahan bakar', B.map(x => x[0]), i => { j = i; [o2, co, h2].forEach(g => { g.v = 1; }); segar(); }), s = bidang(isi, 226, 'Molekul sebelum dan sesudah pembakaran, dan banyak atomnya'); s.style.marginTop = '12px'; const k = kendali(isi), o2 = geser(k, 'Oksigen, O₂', [1, 12, 1, 1], v => v, segar), co = geser(k, 'Karbon dioksida, CO₂', [1, 8, 1, 1], v => v, segar), h2 = geser(k, 'Air, H₂O', [1, 9, 1, 1], v => v, segar), kata = kabar(isi);
    const susun = (n, m, x, y, lebar = 4) => Array.from({length: n}, (_, i) => potong('molekul', 420, 40, m, 60, 40, x + i % lebar * 41, y + Math.floor(i / lebar) * 25, 42, 28)).join('');
    function segar(){
      if(!h2) return; const [, rumus, C, HH, O] = B[j], kiri = [C, HH, O + 2 * o2.v], kanan = [co.v, 2 * h2.v, 2 * co.v + h2.v], pas = kiri.map((v, i) => v === kanan[i]);
      let o = `<rect x="2" y="2" width="168" height="144" rx="12" fill="var(--surface-2)"/><rect x="190" y="2" width="168" height="144" rx="12" fill="var(--surface-2)"/>` + potong('bahan-bakar', 390, 40, j, 130, 40, 17, 8, 138, 42.5) + susun(o2.v, 0, 3, 60) + susun(co.v, 1, 192, 8) + susun(h2.v, 2, 192, 66) + Alat.panah(171, 74, 189, 74, 'var(--ink)', 3);
      ['C', 'H', 'O'].forEach((a, i) => { const y = 168 + i * 24, w = pas[i] ? H : BURUK; o += `<rect x="${166 - 118 * Math.min(1, kiri[i] / 26)}" y="${y - 13}" width="${r1(118 * Math.min(1, kiri[i] / 26))}" height="17" rx="4" fill="${w}" fill-opacity=".35"/><rect x="194" y="${y - 13}" width="${r1(118 * Math.min(1, kanan[i] / 26))}" height="17" rx="4" fill="${w}" fill-opacity=".35"/>` + teks(180, y, a, 'style="font-size:15px"') + teks(24, y, kiri[i], warna(w)) + teks(336, y, kanan[i], warna(w)); }); s.innerHTML = o;
      const setara = pas.every(Boolean), t = v => v === 1 ? '' : v + ' '; kata(`${rumus} + ${t(o2.v)}O₂ → ${t(co.v)}CO₂ + ${t(h2.v)}H₂O. ` + (setara ? '<b>Setara.</b> Semua atom yang masuk ada di hasilnya.' : `Atom ${['C', 'H', 'O'].filter((_, i) => !pas[i]).join(', ')} belum sama.`), setara ? 'ok' : ''); lapor(isi, {j, setara});
    }
    pilih(0); segar();
  });
  misi('setara', {heptana: k => k.j === 0 && k.setara, pentana: k => k.j === 1 && k.setara, etanol: k => k.j === 2 && k.setara});

  /* ---------- 5. umpan balik es: es memantulkan 65%, laut terbuka 6% ---------- */
  buat('albedo', isi => {
    let j = 0, es, T, n; const serap = e => 100 - (e * .65 + (100 - e) * .06), S0 = serap(100), pilih = segmen(isi, 'Umpan balik', ['Panas tambahan diabaikan', 'Panas tambahan dihitung'], i => { j = i; ulang(); }), s = bidang(isi, 246, 'Bongkah es di laut gelap dilihat dari atas, dan batang cahaya yang dipantulkan serta diserap'), [, atas] = (s.style.marginTop = '12px', Alat.lapis(s, gambar('laut-gelap', 0, 0, 360, 200, 'preserveAspectRatio="none"'))), k = kendali(isi), w = geser(k, 'Pemanasan awal', [0, 2, .5, 0], v => desimal(v, 1) + ' °C', () => ulang()), [bm] = tombol(isi, ['Musim panas berikutnya', () => { if(n >= 6) return; n++; es = Math.max(0, 100 - 20 * T); T = w.v + (j ? .04 * (serap(es) - S0) : 0); segar(); }], ['Ulang', () => ulang()]), angka = hasil(isi, ['Es tersisa', 'Cahaya diserap', 'Kenaikan suhu']), kata = kabar(isi);
    const ulang = () => { if(!w) return; es = 100; T = w.v; n = 0; segar(); };
    function segar(){
      const q = Math.sqrt(es / 100), P = 100 - serap(es); let o = ''; for(let i = 0; i < 12; i++){ const x = 45 + i % 4 * 90, y = 34 + Math.floor(i / 4) * 66; o += `<g transform="translate(${x} ${y}) rotate(${i * 180 % 360}) scale(${r1(q * 100) / 100})">${gambar('bongkah', -48, -37, 96, 74)}</g>`; }
      o += `<rect x="4" y="210" width="${r1(352 * P / 100)}" height="16" fill="#cfe9f7" stroke="var(--line-2)"/><rect x="${r1(4 + 352 * P / 100)}" y="210" width="${r1(352 * (1 - P / 100))}" height="16" fill="${J}"/>` + kecil(4, 242, `dipantulkan ${desimal(P, 0)}%`, 'start') + teks(356, 242, `diserap ${desimal(100 - P, 0)}%`, warna(J, 'font-size:13px;text-anchor:end')); atas.innerHTML = o; bm.disabled = n >= 6 || !w.v;
      angka(desimal(es, 0) + '%', desimal(100 - P, 0) + '%', tanda(T, 2) + ' °C'); kata(!w.v ? 'Beri pemanasan awal dulu, lalu lewati beberapa musim panas.' : !n ? 'Tekan <b>Musim panas berikutnya</b>.' : j ? `Musim ke-${n}. Laut gelap yang terbuka menyerap lebih banyak cahaya, lalu ikut mencairkan sisa esnya.` : `Musim ke-${n}. Esnya berkurang sekali, lalu berhenti.`, n >= 6 ? 'ok' : ''); lapor(isi, {j, w: w.v, n, es});
    }
    pilih(0); ulang();
  });
  misi('albedo', {biasa: k => k.j === 0 && k.w === 1 && k.n >= 5, balik: k => k.j === 1 && k.w === 1 && k.n >= 5, separuh: k => k.n > 0 && k.es < 50});

  /* ---------- 6a. karang: panas x lama, satuannya derajat-minggu ---------- */
  buat('karang', isi => {
    const s = bidang(isi, 178, 'Karang, dan grafik panas yang terkumpul setiap minggu'), k = kendali(isi), a = geser(k, 'Suhu air di atas batas biasa', [0, 3, .5, 0], v => tanda(v) + ' °C', segar), m = geser(k, 'Lama panasnya', [0, 12, 1, 4], v => v + ' minggu', segar), angka = hasil(isi, ['Panas terkumpul', 'Keadaan karang']), kata = kabar(isi);
    function segar(){
      if(!m) return; const laju = a.v >= 1 ? a.v : 0, d = laju * m.v, i = d >= 8 ? 2 : d >= 4 ? 1 : 0, X = q => 222 + q * 10.8, Y = q => 146 - Math.min(13, q) * 9.4; let o = `<rect x="0" y="0" width="184" height="152" rx="12" fill="${AIR}" fill-opacity=".28"/>` + potong('karang-tiga', 360, 100, i, 120, 100, 2, 0, 180, 150); o += `<rect x="222" y="${r1(Y(8))}" width="132" height="${r1(Y(4) - Y(8))}" fill="${J}" fill-opacity=".16"/><rect x="222" y="${r1(Y(13))}" width="132" height="${r1(Y(8) - Y(13))}" fill="${BURUK}" fill-opacity=".16"/>` + kecil(217, Y(4) + 4.5, 4, 'end') + kecil(217, Y(8) + 4.5, 8, 'end') + kecil(217, 150, 0, 'end') + `<path d="M222 20V146H356" fill="none" stroke="var(--ink)" stroke-width="1.8"/>` + kecil(288, 164, 'minggu') + kecil(354, 164, 12, 'end') + kecil(194, 14, 'panas terkumpul', 'start');
      const akhir = Math.min(m.v, laju ? 13 / laju : 99); o += `<path d="M${X(0)} ${Y(0)}L${r1(X(akhir))} ${r1(Y(laju * akhir))}" stroke="${D}" stroke-width="3.4" stroke-linecap="round"/><circle cx="${r1(X(akhir))}" cy="${r1(Y(laju * akhir))}" r="6" fill="${D}" stroke="var(--surface)" stroke-width="2"/>`; s.innerHTML = o;
      angka(desimal(d, 1), ['sehat', 'memutih', 'banyak yang mati'][i]); kata(i === 0 ? (a.v > 0 && !laju ? 'Kurang dari 1 °C masih bisa ditahan karang.' : 'Warnanya berasal dari alga yang tinggal di dalam karang.') : i === 1 ? 'Alganya terusir. Karangnya <b>belum mati</b> dan bisa pulih kalau airnya segera mendingin.' : 'Terlalu lama tanpa alga, karangnya kelaparan.', i === 2 ? 'no' : ''); lapor(isi, {a: a.v, m: m.v, d, i});
    }
    segar();
  });
  misi('karang', {tahan: k => k.a === .5 && k.m === 12, putih: k => k.i === 1, cepat: k => k.i === 2 && k.m <= 4});

  /* ---------- 6b. laut naik dan tanah turun; 1 m = 30 satuan gambar ---------- */
  buat('rob', isi => {
    const s = bidang(isi, 200, 'Rumah di tepi pantai dan tinggi air laut terhadap tanah'), k = kendali(isi), a = geser(k, 'Laut naik setiap tahun', [0, 12, 2, 4], v => v + ' mm', segar), b = geser(k, 'Tanah turun setiap tahun', [0, 10, 2, 0], v => v + ' cm', segar), t = geser(k, 'Waktu', [0, 30, 5, 0], v => v + ' tahun', segar), angka = hasil(isi, ['Karena laut naik', 'Karena tanah turun', 'Jumlahnya']), kata = kabar(isi);
    function segar(){
      if(!t) return; const L = a.v / 10 * t.v, T = b.v * t.v, h = L + T, y = 150 - h * .3; s.innerHTML = '<clipPath id="rob-air"><path d="M0 0H360V135H125L85 152L0 184Z"/></clipPath>' + gambar('rumah-pantai', 0, 0, 360, 200) + `<rect x="0" y="${r1(y)}" width="360" height="${r1(200 - y)}" fill="#2f86c0" fill-opacity=".62" clip-path="url(#rob-air)"/><path d="M0 150H88" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="4 4"/>` + (h ? `<rect x="30" y="${r1(150 - T * .3)}" width="13" height="${r1(T * .3)}" fill="${J}"/><rect x="30" y="${r1(y)}" width="13" height="${r1(L * .3)}" fill="${D}"/>` : '') + kecil(50, 146, 'muka laut awal', 'start').replace('x="50"', 'x="4"').replace('y="146"', 'y="166"') + (h ? teks(50, Math.max(16, y + 5), desimal(h, 0) + ' cm', 'style="text-anchor:start"') : '');
      angka(desimal(L, 1) + ' cm', desimal(T, 0) + ' cm', desimal(h, 1) + ' cm'); kata(h > 100 ? '<b>Air masuk ke dalam rumah.</b>' : h > 50 ? 'Halamannya terendam, dan air menyentuh fondasi.' : 'Halamannya masih kering.', h > 100 ? 'no' : ''); lapor(isi, {a: a.v, b: b.v, t: t.v, L, T, h});
    }
    segar();
  });
  misi('rob', {laut: k => k.b === 0 && k.a === 12 && k.t === 30, lantai: k => k.h > 100, sepuluh: k => k.a > 0 && k.T > 10 * k.L});

  /* ---------- 7. El Nino dan La Nina ---------- */
  buat('enso', isi => {
    const lewat = new Set(), s = bidang(isi, 200, 'Penampang Samudra Pasifik: Indonesia di kiri dan Amerika Selatan di kanan'), k = kendali(isi), a = geser(k, 'Angin pasat ke arah barat', [0, 4, 1, 2], v => ['sangat lemah', 'lemah', 'biasa', 'kuat', 'sangat kuat'][v], segar), angka = hasil(isi, ['Keadaan', 'Hujan di Indonesia', 'Hujan di Amerika Selatan']), kata = kabar(isi);
    function segar(){
      const p = (a.v - 2) / 2, xc = p < 0 ? 104 - p * 122 : 104 - p * 22, kiri = 50 + 16 * p, kanan = 18 - 14 * p, hujan = .55 + .45 * p, nama = p <= -.5 ? 'El Niño' : p >= .5 ? 'La Niña' : 'Netral'; if(a.v === 0) lewat.add('el'); if(a.v === 4) lewat.add('la');
      let o = `<defs><linearGradient id="enso-hangat" gradientUnits="userSpaceOnUse" x1="44" x2="316"><stop offset="0" stop-color="${p < -.6 ? '#f0a24a' : '#e8542c'}"/><stop offset="${r1((xc - 44) / 272 * 100) / 100}" stop-color="#e8542c"/><stop offset="${Math.min(1, r1((xc - 44) / 272 * 100) / 100 + .38)}" stop-color="${p < -.6 ? '#e8842c' : '#f0b45a'}"/><stop offset="1" stop-color="${p < 0 ? '#f0b45a' : '#9fd0e6'}"/></linearGradient></defs><rect x="40" y="99" width="280" height="96" fill="#2c6fa8"/><path d="M40 99H320V${r1(99 + kanan)}Q180 ${r1(99 + (kiri + kanan) / 2 + 3)} 40 ${r1(99 + kiri)}Z" fill="url(#enso-hangat)"/>` + '<rect x="296" y="191" width="34" height="9" fill="#7d5d40"/>' + gambar('pasifik', 0, 0, 360, 200);
      const n = 3 + Math.round(2 * Math.abs(p)), wx = xc - 46; for(let i = 0; i < 6 + n; i++) o += `<path d="M${r1(wx + 18 + i * .618 % 1 * 58)} ${r1(58 + i * .755 % 1 * 26)}l-3 9" stroke="${D}" stroke-width="2.4" stroke-linecap="round"/>`; o += gambar('awan', wx, 16, 92, 46) + Alat.panahTepi(316, 14, 316 - 34 - a.v * 24, 14, 'var(--ink)', 3 + a.v * 1.1) + kecil(338, 34, 'angin') + teks(180, 126, '', '') + `<text x="180" y="184" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">air dingin</text><text x="${r1(Math.max(96, Math.min(250, xc)))}" y="115" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">air hangat</text>` + `<text x="32" y="150" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">Indo-</text><text x="32" y="165" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">nesia</text><text x="332" y="150" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">Ame-</text><text x="332" y="165" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">rika</text>`;
      s.innerHTML = o; angka(nama, hujan < .2 ? 'jauh berkurang' : hujan < .5 ? 'berkurang' : hujan < .7 ? 'seperti biasa' : hujan < .9 ? 'bertambah' : 'jauh bertambah', p <= -.9 ? 'jauh bertambah' : p < 0 ? 'bertambah' : p === 0 ? 'seperti biasa' : 'berkurang'); kata(p < 0 ? 'Angin melemah. Air hangat bergeser ke timur, dan awan hujannya ikut pindah menjauhi Indonesia.' : p > 0 ? 'Angin menguat. Air hangat menumpuk di dekat Indonesia, jadi awan hujannya banyak di sini.' : 'Angin mendorong air hangat ke arah Indonesia, seperti tahun-tahun biasa.', ''); lapor(isi, {a: a.v, lewat: lewat.size});
    }
    segar();
  });
  misi('enso', {el: k => k.a === 0, la: k => k.a === 4, netral: k => k.a === 2 && k.lewat === 2});

  /* ---------- 8. batas ketinggian malaria: 27 °C di pantai, turun 0,6 °C setiap naik 100 m, parasit perlu 20 °C ---------- */
  buat('nyamuk', isi => {
    const DESA = [500, 1000, 1400, 1800], s = bidang(isi, 240, 'Lereng gunung dengan empat desa dan batas ketinggian yang cukup hangat untuk parasit malaria'), [, atas] = Alat.lapis(s, gambar('lereng', 0, 0, 360, 240)), k = kendali(isi), a = geser(k, 'Pemanasan', [0, 4, .5, 0], v => tanda(v) + ' °C', segar), m = geser(k, 'Letak termometer', [0, 2000, 100, 300], v => tulis(v) + ' m', segar), angka = hasil(isi, ['Suhu di termometer', 'Batas malaria', 'Desa berisiko']), kata = kabar(isi);
    function segar(){
      if(!m) return; const X = h => 60 + .12 * h, Y = h => 210 - .085 * h, T = 27 + a.v - .006 * m.v, batas = (7 + a.v) / .006, kena = DESA.filter(h => h <= batas).length, hb = Math.min(2120, batas), yb = Y(hb); let o = `<path d="M0 ${r1(yb)}H${r1(X(hb))}L60 210H0Z" fill="${BURUK}" fill-opacity=".17"/><path d="M0 ${r1(yb)}H${r1(X(hb))}" stroke="${BURUK}" stroke-width="2.6" stroke-dasharray="7 5"/>` + teks(6, yb - 8, `${tulis(Math.round(batas))} m`, warna(BURUK, 'text-anchor:start'));
      DESA.forEach(h => { const y = Y(h) + 26; o += `<text x="${r1(X(h) + 24)}" y="${r1(y)}" font-size="13" font-weight="700" text-anchor="start" fill="#fff">${tulis(h)} m</text>`; if(h <= batas) o += `<circle cx="${r1(X(h) - 26)}" cy="${r1(Y(h) - 14)}" r="9" fill="${BURUK}" stroke="var(--surface)" stroke-width="2"/><text x="${r1(X(h) - 26)}" y="${r1(Y(h) - 9.4)}" font-size="13" font-weight="800" text-anchor="middle" fill="#fff">!</text>`; });
      const x = X(m.v) - 46, y = Y(m.v); o += `<path d="M${r1(x + 8)} ${r1(y)}H${r1(X(m.v))}" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="3 3"/><rect x="${r1(x - 6)}" y="${r1(y - 34)}" width="12" height="36" rx="6" fill="var(--surface)" stroke="var(--ink)" stroke-width="1.8"/><circle cx="${r1(x)}" cy="${r1(y)}" r="8" fill="${BURUK}" stroke="var(--ink)" stroke-width="1.8"/><rect x="${r1(x - 2.5)}" y="${r1(y - Math.min(28, T))}" width="5" height="${r1(Math.min(28, T))}" fill="${BURUK}"/>`; atas.innerHTML = o;
      angka(desimal(T, 1) + ' °C', tulis(Math.round(batas)) + ' m', kena + ' dari 4'); kata(kena === 4 ? '<b>Semua desa berada di bawah batasnya.</b>' : `Di atas garis merah terlalu dingin untuk parasitnya. Desa di ${tulis(DESA[kena])} m masih terlindung suhu.`, kena === 4 ? 'no' : ''); lapor(isi, {a: a.v, m: m.v, T, kena});
    }
    segar();
  });
  misi('nyamuk', {tiga: k => k.kena === 3, cari: k => k.a === 2 && Math.abs(k.T - 20) < .05, semua: k => k.kena === 4});

  /* ---------- 9. satu atom klorin dan ozon ---------- */
  buat('ozon', isi => {
    const N = 40; let n = 0, f = 0; const mol = (m, x, y, u = 1, lain = '') => potong('molekul', 420, 40, m, 60, 40, x - 30 * u, y - 20 * u, 60 * u, 40 * u, lain), s = bidang(isi, 208, 'Empat puluh molekul ozon dan satu atom klorin'), [b1, b2] = tombol(isi, ['Langkah berikutnya', () => { if(f) f = 0; else if(n < N){ n++; f = 1; } segar(); }], ['Lakukan 10 putaran', () => { n = Math.min(N, n + 10); f = 0; segar(); }], ['Ulang', () => { n = 0; f = 0; segar(); }]), angka = hasil(isi, ['Ozon tersisa', 'Ozon rusak', 'Atom klorin']), kata = kabar(isi);
    function segar(){
      let o = ''; for(let i = 0; i < N; i++) o += mol(i < n ? 0 : 3, 20 + i % 10 * 35.5, 15 + Math.floor(i / 10) * 25, .58, i < n ? 'opacity=".28"' : ''); o += `<rect x="4" y="112" width="352" height="66" rx="12" fill="var(--surface-2)" stroke="var(--line-2)"/>`;
      const plus = x => teks(x, 150, '+', 'style="font-size:20px"'), panah = Alat.panah(166, 145, 194, 145, 'var(--ink)', 3); o += f ? mol(5, 42, 145) + plus(78) + mol(3, 122, 145) + panah + mol(4, 236, 145) + plus(278) + mol(0, 320, 145) : n ? mol(4, 42, 145) + plus(84) + mol(6, 122, 145) + panah + mol(5, 236, 145) + plus(278) + mol(0, 320, 145) : mol(5, 180, 145, 1.1);
      o += (f ? [[42, 'Cl'], [122, 'O₃'], [236, 'ClO'], [320, 'O₂']] : n ? [[42, 'ClO'], [122, 'O'], [236, 'Cl'], [320, 'O₂']] : [[180, 'satu atom klorin']]).map(([x, t]) => teks(x, 196, t)).join(''); s.innerHTML = o; b1.disabled = n >= N && !f; b2.disabled = n >= N;
      angka(N - n, n, f ? 'terikat di ClO' : '1, bebas lagi'); kata(f ? 'Klorin mengambil satu atom oksigen dari ozon. Ozonnya menjadi O₂.' : n === N ? '<b>Semua ozon rusak</b>, dan klorinnya masih utuh.' : n ? 'ClO bertemu atom O. Klorinnya lepas lagi dan siap merusak ozon berikutnya.' : 'Sinar ultraviolet baru saja melepaskan klorin ini dari molekul CFC.', n === N && !f ? 'no' : ''); lapor(isi, {n, f});
    }
    segar();
  });
  misi('ozon', {satu: k => k.n >= 1 && k.f === 0, sepuluh: k => k.n >= 10, habis: k => k.n === 40 && k.f === 0});

  /* ---------- 10. rencana kota pesisir: anggaran 10, angkanya contoh ---------- */
  buat('kota', isi => {
    const R = [['Panel surya', 4, 16, 0], ['Bus listrik', 3, 12, 0], ['Hutan kota', 2, 6, 4], ['Kompos', 1, 5, 0], ['Bakau', 2, 4, 16], ['Tanggul', 5, 0, 28], ['Kolam hujan', 2, 0, 12], ['Sirene', 1, 0, 8]], ya = R.map(() => false); let penuh = false; const s = bidang(isi, 196, 'Delapan rencana kota. Ketuk untuk memilih atau membatalkan.'), angka = hasil(isi, ['Anggaran terpakai', 'Emisi turun', 'Kerugian banjir turun']), kata = kabar(isi);
    const jumlah = i => R.reduce((a, x, k) => a + (ya[k] ? x[i] : 0), 0);
    function segar(){
      s.innerHTML = R.map((x, i) => { const X = i % 4 * 90, Y = i > 3 ? 98 : 0; return `<g data-aksi="${i}" tabindex="0" role="button" aria-pressed="${ya[i]}" aria-label="${x[0]}, biaya ${x[1]}" style="cursor:pointer"><rect x="${X + 3}" y="${Y + 3}" width="84" height="91" rx="12" fill="${ya[i] ? H : 'var(--surface-2)'}" fill-opacity="${ya[i] ? .18 : 1}" stroke="${ya[i] ? H : 'var(--line-2)'}" stroke-width="${ya[i] ? 2.6 : 1.2}"/>` + potong('aksi', 480, 60, i, 60, 60, X + 17, Y + 5, 56, 56) + teks(X + 45, Y + 73, x[0], 'style="font-size:13px"') + kecil(X + 45, Y + 88, `biaya ${x[1]}`) + '</g>'; }).join('');
      ketuk(s, 'aksi', i => { penuh = !ya[i] && jumlah(1) + R[i][1] > 10; if(!penuh) ya[i] = !ya[i]; segar(); }); const B = jumlah(1), E = jumlah(2), L = jumlah(3); angka(`${B} dari 10`, E + '%', L + '%');
      kata(penuh ? 'Anggarannya tidak cukup. Batalkan dulu salah satu pilihanmu.' : !B ? 'Ketuk rencana yang ingin kamu bangun.' : E >= 25 && L >= 25 ? '<b>Rencananya lengkap.</b> Penyebabnya dikurangi, dan warganya terlindung.' : !L ? 'Emisinya turun, tetapi warga pesisir belum terlindung dari banjir.' : !E ? 'Warganya terlindung, tetapi kota ini tetap menambah gas rumah kaca.' : 'Masih bisa diperbaiki. Coba tukar salah satu pilihanmu.', penuh ? 'no' : E >= 25 && L >= 25 ? 'ok' : ''); lapor(isi, {B, E, L});
    }
    segar();
  });
  misi('kota', {emisi: k => k.E >= 30, lindung: k => k.L >= 45, lengkap: k => k.E >= 25 && k.L >= 25});
})();
