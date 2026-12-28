/* Alat bab Energi Terbarukan. Bendanya render Blender, adegannya di contoh/blender/adegan_energi.py.
   bak, kelapa, lintasan, ketel, rumah, panel, angin, mikrohidro, pasang, panas-bumi, biogas, simpan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', AIR = '#4fa6d8';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  const potong = (n, W, T, k, u, v, x, y, w, h, lain = '') => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" viewBox="${k * u} 0 ${u} ${v}" ${lain}><image href="${GAMBAR}${n}.webp" width="${W}" height="${T}"/></svg>`;
  // batang energi bertumpuk: [[nilai, warna, nama]], jumlahnya memenuhi lebar w
  const batang = (x, y, w, h, isi, jumlah) => { let p = x; return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="var(--surface-2)" stroke="var(--line-2)"/>` + isi.map(([v, c]) => { const l = w * v / jumlah, o = l > .3 ? `<rect x="${r1(p)}" y="${y}" width="${r1(l)}" height="${h}" fill="${c}"/>` : ''; p += l; return o; }).join(''); };

  /* ---------- 1. pengisian dan pemakaian ---------- */
  buat('bak', isi => {
    const S = [['Air waduk', 8, AIR, 'Diisi hujan setiap tahun.'], ['Kayu hutan', 3, '#8a5f3e', 'Pohon tumbuh lagi, tetapi perlu waktu.'], ['Batu bara', 0, '#2b2b32', 'Terbentuk dalam jutaan tahun, jadi pengisiannya hampir nol.']]; let j = 0; const pilih = segmen(isi, 'Sumber energi', S.map(x => x[0]), i => { j = i; segar(); }), s = bidang(isi, 178, 'Bak dengan keran masuk dan keran keluar, dan isinya setelah beberapa tahun'); s.style.marginTop = '12px'; const k = kendali(isi), a = geser(k, 'Dipakai setiap tahun', [0, 10, 1, 5], v => v + ' satuan', segar), b = geser(k, 'Waktu', [0, 50, 5, 0], v => v + ' tahun', segar), angka = hasil(isi, ['Terisi lagi setiap tahun', 'Isi bak']), kata = kabar(isi);
    function segar(){
      const [n, masuk, w, ket] = S[j], sisa = Math.max(0, Math.min(100, 100 + (masuk - a.v) * b.v)), h = 92 * sisa / 100, habis = masuk < a.v ? 100 / (a.v - masuk) : Infinity; s.innerHTML = `<rect x="127" y="${r1(126 - h)}" width="106" height="${r1(h)}" fill="${w}"/>` + (masuk ? `<rect x="140" y="27" width="${2 + masuk * .8}" height="${r1(99 - h)}" fill="${w}" fill-opacity=".85"/>` : '') + (a.v && sisa > 0 ? `<rect x="${262 - a.v * .45}" y="127" width="${2 + a.v * .9}" height="26" fill="${w}" fill-opacity=".85"/>` : '') + gambar('bak', 80, 0, 200, 150) + teks(56, 32, `+${masuk}`, warna(H, 'font-size:17px')) + kecil(56, 50, 'per tahun') + teks(312, 116, `−${a.v}`, warna(BURUK, 'font-size:17px')) + kecil(312, 134, 'per tahun') + teks(180, Math.min(118, 126 - h / 2 + 6), r1(sisa) + '%', 'style="font-size:19px"') + kecil(180, 172, n.toLowerCase());
      angka(masuk ? masuk + ' satuan' : 'hampir nol', desimal(sisa, 0) + '%'); kata(sisa <= 0 ? `<b>Habis</b> dalam ${desimal(habis, 0)} tahun. ${ket}` : a.v <= masuk ? `Pemakaiannya masih terkejar oleh pengisiannya. ${ket}` : `Berkurang terus, dan habis dalam ${desimal(habis, 0)} tahun. ${ket}`, sisa <= 0 ? 'no' : a.v <= masuk ? 'ok' : ''); lapor(isi, {j, pakai: a.v, t: b.v, sisa});
    }
    pilih(0); segar();
  });
  misi('bak', {batubara: k => k.j === 2 && k.pakai > 0 && k.sisa === 0, kayu: k => k.j === 1 && k.pakai >= 2 && k.t === 50 && k.sisa === 100, rusak: k => k.j === 1 && k.sisa === 0});

  /* ---------- 2. kelapa jatuh: energi potensial menjadi kinetik ---------- */
  buat('kelapa', isi => {
    const G = 10, s = bidang(isi, 226, 'Kelapa jatuh dari pohon, batang energi, dan grafik energi kinetik terhadap ketinggian'), k = kendali(isi), m = geser(k, 'Massa kelapa', [1, 3, .5, 2], v => desimal(v) + ' kg', segar), h0 = geser(k, 'Tinggi mula-mula', [4, 12, 1, 10], v => v + ' m', segar), h = geser(k, 'Ketinggian sekarang', [0, 100, 5, 100], v => desimal(h0.v * v / 100, 1) + ' m', segar), angka = hasil(isi, ['Energi potensial', 'Energi kinetik', 'Kecepatan']);
    function segar(){
      if(!h) return; const H0 = h0.v, y = H0 * h.v / 100, E = m.v * G * H0, Ep = m.v * G * y, Ek = E - Ep, v = Math.sqrt(2 * G * (H0 - y)), Y = t => 194 - t * 13.4; h.r.dispatchEvent && (h.g.querySelector('output').textContent = desimal(y, 1) + ' m'); let o = gambar('pohon-kelapa', 0, 8, 150, 210) + `<path d="M118 ${Y(12.4)}V${Y(0)}" stroke="var(--ink)" stroke-width="1.6"/>`; for(let t = 0; t <= 12; t += 2) o += `<path d="M114 ${Y(t)}h8" stroke="var(--ink)" stroke-width="1.4"/>` + kecil(126, Y(t) + 4.5, t, 'start');
      o += `<path d="M96 ${r1(Y(H0))}V${r1(Y(y))}" stroke="${J}" stroke-width="2" stroke-dasharray="4 4"/>` + potong('buah', 48, 24, 0, 24, 24, 83, Y(y) - 24, 26, 26) + kecil(118, 14, 'meter');
      const X = t => 196 + t / 12 * 146, YE = e => 128 - e / 360 * 104; o += `<path d="M196 20V128H348" fill="none" stroke="var(--ink)" stroke-width="1.8"/><path d="M${X(0)} ${r1(YE(E))}L${r1(X(H0))} ${YE(0)}" stroke="${H}" stroke-width="3"/><path d="M${X(0)} ${YE(0)}L${r1(X(H0))} ${r1(YE(E))}" stroke="${D}" stroke-width="2" stroke-dasharray="6 5"/><circle cx="${r1(X(y))}" cy="${r1(YE(Ek))}" r="6.5" fill="${H}" stroke="var(--surface)" stroke-width="2"/><circle cx="${r1(X(y))}" cy="${r1(YE(Ep))}" r="5.5" fill="${D}" stroke="var(--surface)" stroke-width="2"/>` + kecil(348, 146, 'ketinggian (m)', 'end') + kecil(196, 14, 'energi (J)', 'middle') + kecil(190, YE(E) + 4.5, desimal(E, 0), 'end') + kecil(X(H0), 144, H0 < 10 ? H0 : '');
      o += batang(186, 172, 162, 22, [[Ep, D], [Ek, H]], E) + teks(186, 214, 'potensial', warna(D, 'font-size:13px;text-anchor:start')) + teks(348, 214, 'kinetik', warna(H, 'font-size:13px;text-anchor:end')); s.innerHTML = o; angka(desimal(Ep, 0) + ' J', desimal(Ek, 0) + ' J', desimal(v, 1) + ' m/s'); lapor(isi, {y, Ep, Ek, E, m: m.v, H0});
    }
    segar();
  });
  misi('kelapa', {tanah: k => k.y === 0, sama: k => k.y > 0 && Math.abs(k.Ep - k.Ek) < .5, besar: k => k.E >= 300 && k.Ek > .7 * k.E && k.y > 0});

  /* ---------- 3. bola di lintasan: energi tidak hilang ---------- */
  buat('lintasan', isi => {
    const s = bidang(isi, 228, 'Bola di lintasan berbentuk U, dengan batang energi potensial, kinetik, dan kalor'), [, atas] = Alat.lapis(s, gambar('lintasan', 0, 0, 360, 170)), k = kendali(isi), g = geser(k, 'Gesekan', [0, 3, 1, 0], v => ['tidak ada', 'kecil', 'sedang', 'besar'][v], () => ulang()), [bm] = tombol(isi, ['Lepaskan bola', () => jalan()], ['Ulang', () => ulang()]), angka = hasil(isi, ['Potensial', 'Kinetik', 'Kalor']), kata = kabar(isi); let x, v, Q, t, henti = null, E0, balik;
    const Z = q => .052 * q * q, dZ = q => .104 * q; const gbr = () => { const Ep = 10 * Z(x), Ek = .5 * v * v; return [Ep, Ek, Math.max(0, E0 - Ep - Ek)]; };
    function segar(){
      const [p, q, c] = gbr(), sl = Math.atan(dZ(x)), X = 180 + x * 10 - Math.sin(sl) * 11, Y = 85 + 62 - Z(x) * 10 - Math.cos(sl) * 11; atas.innerHTML = potong('buah', 48, 24, 1, 24, 24, X - 12, Y - 12, 24, 24, `transform="rotate(0)"`) + batang(20, 182, 320, 20, [[p, D], [q, H], [c, J]], E0) + teks(20, 220, 'potensial', warna(D, 'font-size:13px;text-anchor:start')) + teks(180, 220, 'kinetik', warna(H, 'font-size:13px')) + teks(340, 220, 'kalor', warna(J, 'font-size:13px;text-anchor:end')); const f = z => desimal(z / E0 * 100, 0) + '%'; angka(f(p), f(q), f(c));
      kata(c > .98 * E0 ? '<b>Bolanya berhenti.</b> Semua energinya sudah menjadi kalor di lintasan dan udara.' : t === 0 ? 'Bola di titik tertinggi. Semua energinya potensial.' : g.v ? 'Setiap kali lewat, sebagian energi berubah menjadi kalor.' : 'Tanpa gesekan, bola selalu kembali ke tinggi semula.', c > .98 * E0 ? 'ok' : '');
    }
    const kabari = () => { const [, , c] = gbr(); lapor(isi, {g: g.v, t, balik, habis: c > .98 * E0}); };
    const ulang = () => { if(henti) henti(); henti = null; x = -13.2; v = 0; Q = 0; t = 0; balik = 0; E0 = 10 * Z(x); bm.disabled = false; segar(); kabari(); };
    const jalan = () => { if(henti) return; bm.disabled = true; let lalu = 0, detik = 0, usai = false; const mu = [0, .035, .09, .2][g.v]; henti = Alat.gerakkan(30, w => {
      if(usai) return; const dt = .002; while(lalu < w){ lalu += dt; const m2 = 1 + dZ(x) ** 2, c = 1 / Math.sqrt(m2); let a = -10 * dZ(x) * c; if(g.v) a -= Math.sign(v) * mu * 10 * c; const v0 = v; if(g.v && Math.abs(v) < .02 && Math.abs(10 * dZ(x) * c) <= mu * 10 * c){ v = 0; x = Math.abs(x) < 2.6 ? x * .999 : x; } else { v += a * dt; x += v * c * dt; } if(!g.v){ const Ek = Math.max(0, E0 - 10 * Z(x)); v = Math.sign(v || 1) * Math.sqrt(2 * Ek) || v; if(Ek < .05 && Math.sign(x) === Math.sign(v)) v = -Math.sign(x) * .3; } if(v0 * v < 0) balik++; } t = w;
      const [p, , c] = gbr(); if(g.v && v === 0 && Math.abs(x) < 2.6){ x = 0; usai = true; } segar(); if(usai || Math.floor(w) > detik){ detik = Math.floor(w); kabari(); } }, () => { henti = null; kabari(); }); };
    ulang();
  });
  misi('lintasan', {bolakbalik: k => k.g === 0 && k.balik >= 2, berhenti: k => k.g > 0 && k.habis});

  /* ---------- 4. memanaskan air ---------- */
  buat('ketel', isi => {
    const C = 4200, s = bidang(isi, 168, 'Ketel listrik berisi air dan termometer'), k = kendali(isi), m = geser(k, 'Massa air', [.5, 2, .25, 1], v => desimal(v) + ' kg', segar), p = geser(k, 'Daya ketel', [350, 2100, 350, 700], v => tulis(v) + ' W', segar), t = geser(k, 'Waktu', [0, 12, 1, 0], v => v + ' menit', segar), angka = hasil(isi, ['Suhu air', 'Kalor yang diserap']), kata = kabar(isi);
    function segar(){
      const Q0 = p.v * t.v * 60, T = Math.min(100, 25 + Q0 / (m.v * C)), Q = m.v * C * (T - 25), h = 24 + 44 * (m.v - .5) / 1.5, y0 = 121, panas = (T - 25) / 75, X = q => q, didih = T >= 100; let o = `<path d="M${r1(66 - (h / 86) * -5 - 30)} ${y0}" />`; const L = q => 36 + 5 * q / 86, R = q => 108 - 4 * q / 86; o = `<path d="M${L(0)} ${y0}L${r1(L(h))} ${r1(y0 - h)}H${r1(R(h))}L${R(0)} ${y0}Z" fill="${AIR}" fill-opacity="${r1(.55 + .2 * panas)}"/>`; for(let i = 0; i < Math.round(panas * 16); i++) o += `<circle cx="${r1(42 + i * .618034 % 1 * 58)}" cy="${r1(y0 - 4 - i * .754878 % 1 * (h - 8))}" r="${r1(1.4 + i % 3 * .8)}" fill="#fff" fill-opacity=".85"/>`;
      o += gambar('ketel', 0, 4, 150, 150) + (didih ? [0, 1, 2].map(i => `<path d="M${20 - i * 4} ${22 - i * 2}q-6 -7 0 -13" stroke="${SAMAR}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`).join('') : ''); const YT = q => 142 - (q - 0) * 1.16; o += `<rect x="188" y="18" width="20" height="130" rx="10" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="2"/><circle cx="198" cy="148" r="13" fill="${BURUK}"/><rect x="193.5" y="${r1(YT(T))}" width="9" height="${r1(148 - YT(T))}" fill="${BURUK}"/>`; for(let q = 0; q <= 100; q += 25) o += `<path d="M210 ${YT(q)}h8" stroke="var(--ink)" stroke-width="1.5"/>` + kecil(222, YT(q) + 4.5, q + ' °C', 'start'); o += teks(312, 66, 'Q = m c ΔT', 'style="font-size:15px"') + teks(312, 90, `${desimal(m.v)} × 4.200 × ${desimal(T - 25, 1)}`, 'style="font-size:13px"') + teks(312, 110, `= ${desimal(Q / 1000, 1)} kJ`, warna(J)); s.innerHTML = o;
      angka(desimal(T, 1) + ' °C', desimal(Q / 1000, 1) + ' kJ'); kata(didih ? 'Airnya mendidih. Setelah ini energinya dipakai untuk menguapkan air, bukan menaikkan suhu.' : 'Dianggap tidak ada kalor yang lepas ke udara.', didih ? 'ok' : ''); lapor(isi, {T, m: m.v, p: p.v, t: t.v, Q});
    }
    segar();
  });
  misi('ketel', {didih: k => k.T >= 100, limapuluh: k => Math.abs(k.T - 50) < .01, cepat: k => k.m === 1 && k.T >= 85 && k.t <= 3});

  /* ---------- 5. listrik satu rumah ---------- */
  buat('rumah', isi => {
    const L = [['Lampu', 10, 6], ['Kipas', 45, 0], ['Televisi', 80, 0], ['Kulkas', 60, 24], ['Penanak nasi', 350, 0], ['Setrika', 350, 0], ['Pendingin udara', 700, 0], ['Mesin cuci', 300, 0]], jam = L.map(x => x[2]); let j = 0; const s = bidang(isi, 188, 'Delapan alat listrik. Ketuk satu alat untuk mengatur lama pemakaiannya.'), k = kendali(isi), g = geser(k, 'Lama pemakaian', [0, 24, 1, 6], v => v + ' jam', () => { jam[j] = g.v; segar(); }), angka = hasil(isi, ['Energi sehari', 'Biaya sebulan']), kata = kabar(isi);
    function segar(){
      const E = L.map((x, i) => x[1] * jam[i] / 1000), T = E.reduce((a, b) => a + b, 0), maks = Math.max(1, ...E); s.innerHTML = L.map((x, i) => { const X = i % 4 * 90, Y = i > 3 ? 94 : 0, h = 52 * E[i] / maks; return `<g data-alat-rumah="${i}" tabindex="0" role="button" aria-label="${x[0]}" style="cursor:pointer"><rect x="${X + 3}" y="${Y + 3}" width="84" height="86" rx="12" fill="${i === j ? D : 'var(--surface-2)'}" fill-opacity="${i === j ? .14 : 1}" stroke="${i === j ? D : 'var(--line-2)'}" stroke-width="${i === j ? 2.4 : 1.2}"/>` + potong('alat-rumah', 480, 60, i, 60, 60, X + 8, Y + 6, 54, 54, jam[i] ? '' : 'opacity=".45"') + `<rect x="${X + 68}" y="${r1(Y + 60 - h)}" width="12" height="${r1(h)}" rx="2" fill="${J}"/>` + teks(X + 45, Y + 76, x[1] + ' W', 'style="font-size:13px"') + '</g>'; }).join('');
      s.querySelectorAll('[data-alat-rumah]').forEach(q => { const f = () => { j = +q.dataset.alatRumah; g.v = jam[j]; segar(); }; q.onclick = f; q.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); f(); } }; });
      g.g.querySelector('span').textContent = L[j][0]; angka(desimal(T, 2) + ' kWh', 'Rp' + tulis(Math.round(T * 30 * 1500 / 100) * 100)); const b = E.indexOf(Math.max(...E)); kata(`${L[j][0]}: ${L[j][1]} W × ${jam[j]} jam = <b>${desimal(E[j], 2)} kWh</b>. Yang paling banyak memakai energi: ${L[b][0].toLowerCase()}.`); lapor(isi, {T: +T.toFixed(3), E, jam: [...jam]});
    }
    segar();
  });
  misi('rumah', {satu: k => k.E.some(e => Math.abs(e - 1.4) < .001), ac: k => k.jam[6] > 0 && k.E[6] > k.E.reduce((a, b) => a + b, 0) / 2, lima: k => k.T >= 4.9 && k.T <= 5.1});

  /* ---------- 6. panel yang mengikuti Matahari ---------- */
  buat('panel', isi => {
    const s = bidang(isi, 214, 'Panel surya dilihat dari samping, dan Matahari yang bergerak dari timur ke barat'), k = kendali(isi), j = geser(k, 'Jam', [6, 18, 1, 9], v => v + '.00', segar), m = geser(k, 'Kemiringan panel', [-80, 80, 5, 0], v => v === 0 ? 'mendatar' : `${Math.abs(v)}° ke ${v < 0 ? 'timur' : 'barat'}`, segar); let ikut = false; const [bi] = tombol(isi, ['Panel mengikuti Matahari', () => { ikut = !ikut; segar(); }]), angka = hasil(isi, ['Daya sekarang', 'Energi sehari']), kata = kabar(isi);
    const sudut = q => (q - 12) * 15, daya = (q, a) => { const z = sudut(q) * Math.PI / 180, tinggi = Math.cos(z); if(tinggi <= .02) return 0; return 1000 * Math.pow(.7, Math.pow(1 / Math.max(.05, tinggi), .678)) / .7 * Math.max(0, Math.cos(z - a * Math.PI / 180)) * .4; };
    function segar(){
      const z = sudut(j.v), a = ikut ? Math.max(-80, Math.min(80, z)) : m.v, P = daya(j.v, a), R = 138, cx = 180, cy = 176, rad = z * Math.PI / 180, sx = cx + R * Math.sin(rad), sy = cy - R * Math.cos(rad) * .98; let E = 0; for(let q = 6; q < 18; q += .1) E += daya(q, ikut ? Math.max(-80, Math.min(80, sudut(q))) : m.v) * .1; const n = a * Math.PI / 180; let o = `<path d="M${cx - R} ${cy}A${R} ${R} 0 0 1 ${cx + R} ${cy}" fill="none" stroke="var(--line-2)" stroke-width="1.6" stroke-dasharray="4 5"/>`;
      if(Math.abs(z) < 90) for(let i = -3; i <= 3; i++){ const t = i * 13, ux = Math.cos(n), uy = Math.sin(n), px = cx + t * ux, py = cy - 30 + t * uy, kena = Math.cos(rad - n) > 0; o += `<path d="M${r1(px + 78 * Math.sin(rad))} ${r1(py - 78 * Math.cos(rad))}L${r1(px)} ${r1(py)}" stroke="#f2b01e" stroke-width="2.6" stroke-opacity="${kena ? .85 : .25}"/>`; }
      o += `<circle cx="${r1(sx)}" cy="${r1(sy)}" r="15" fill="#f7b81e" stroke="#fff" stroke-width="2"/><rect x="174" y="146" width="12" height="38" rx="3" fill="#8f99a6"/><rect x="0" y="182" width="360" height="12" rx="6" fill="#7fb75a"/>` + `<g transform="rotate(${a} ${cx} ${cy - 30})">${gambar('panel-samping', 120, 136, 120, 20)}</g>` + `<path d="M${cx} ${cy - 30}L${r1(cx + 52 * Math.sin(n))} ${r1(cy - 30 - 52 * Math.cos(n))}" stroke="${D}" stroke-width="2.4" stroke-dasharray="5 4"/>` + kecil(24, 210, 'timur') + kecil(336, 210, 'barat') + (Math.abs(z) < 90 ? teks(180, 210, `sudut datang ${Math.abs(Math.round(z - a))}°`, 'style="font-size:14px"') : ''); s.innerHTML = o;
      bi.textContent = ikut ? 'Atur sendiri kemiringannya' : 'Panel mengikuti Matahari'; bi.setAttribute('aria-pressed', ikut); angka(tulis(P) + ' W', desimal(E / 1000, 2) + ' kWh'); kata(P < 1 ? 'Belum ada cahaya yang jatuh di panel.' : Math.abs(z - a) < 8 ? 'Cahaya jatuh tegak lurus. Dayanya paling besar untuk jam ini.' : 'Makin miring cahaya datangnya, makin sedikit yang ditangkap panel.', Math.abs(z - a) < 8 && P > 1 ? 'ok' : ''); lapor(isi, {j: j.v, a, P, E: E / 1000, d: Math.abs(z - a), ikut});
    }
    segar();
  });
  misi('panel', {pagi: k => k.j <= 9 && k.d < 8 && !k.ikut && k.P > 50, siang: k => k.j === 12 && k.P >= 395, ikut: k => k.ikut});

  /* ---------- 7. angin dan daya kincir ---------- */
  buat('angin', isi => {
    let putar = 0, henti = null; const s = bidang(isi, 232, 'Kincir angin yang berputar sesuai kecepatan angin, dan batang dayanya'), k = kendali(isi), v = geser(k, 'Kecepatan angin', [2, 12, 1, 4], q => q + ' m/s', segar), r = geser(k, 'Panjang bilah', [1, 5, 1, 2], q => q + ' m', segar), angka = hasil(isi, ['Daya listrik', 'Dibanding angin 4 m/s']), kata = kabar(isi); s.innerHTML = '<g></g><g></g>'; const [dasar, atas] = s.children;
    const daya = (q, R) => .5 * 1.2 * Math.PI * R * R * q ** 3 * .4;
    function rotor(){ const u = 34 + r.v * 11; dasar.innerHTML = gambar('menara', 66, 34, 58, 193.5) + `<g transform="rotate(${r1(putar)} 95 57)">${gambar('rotor', 95 - u * 1.02, 57 - u * 1.02, u * 2.04, u * 2.04)}</g>`; }
    function segar(){
      const P = daya(v.v, r.v), maks = daya(12, r.v), Y = p => 190 - 150 * p / maks; let o = `<path d="M206 34V190H354" fill="none" stroke="var(--ink)" stroke-width="1.8"/>`; for(let q = 2; q <= 12; q += 2) o += kecil(206 + (q - 1) * 12.8, 207, q); const T = []; for(let q = 1; q <= 12; q += .25) T.push(`${r1(206 + (q - 1) * 12.8)} ${r1(Y(daya(q, r.v)))}`); o += `<path d="M${T.join('L')}" fill="none" stroke="${H}" stroke-width="3"/><circle cx="${r1(206 + (v.v - 1) * 12.8)}" cy="${r1(Y(P))}" r="7" fill="${J}" stroke="var(--surface)" stroke-width="2.4"/>` + kecil(352, 224, 'kecepatan angin (m/s)', 'end') + kecil(210, 24, 'daya', 'start'); atas.innerHTML = o; rotor();
      angka(P < 1000 ? tulis(P) + ' W' : desimal(P / 1000, 1) + ' kW', desimal((v.v / 4) ** 3, 2) + ' kali'); kata(v.v === 8 ? 'Anginnya 2 kali lebih kencang, dayanya <b>8 kali</b> lebih besar.' : v.v === 12 ? 'Anginnya 3 kali lebih kencang, dayanya <b>27 kali</b> lebih besar.' : 'Geser anginnya menjadi dua kali lipat, lalu lihat dayanya.', v.v === 8 || v.v === 12 ? 'ok' : ''); lapor(isi, {v: v.v, r: r.v, P});
      if(!henti && !matchMedia('(prefers-reduced-motion: reduce)').matches){ let lalu = 0; henti = Alat.gerakkan(3600, t => { putar = (putar + (t - lalu) * v.v * 13) % 360; lalu = t; if(s.isConnected && s.getBoundingClientRect().bottom > 0 && s.getBoundingClientRect().top < innerHeight) dasar.lastElementChild && dasar.lastElementChild.setAttribute('transform', `rotate(${r1(putar)} 95 57)`); }); }
    }
    segar();
  });
  misi('angin', {delapan: k => k.v === 8, bilah: k => k.v === 4 && k.r === 4, sepuluh: k => k.P >= 10000});

  /* ---------- 8a. mikrohidro ---------- */
  buat('mikrohidro', isi => {
    const s = bidang(isi, 236, 'Bak penampung di lereng, pipa pesat, dan rumah turbin'), [, atas] = Alat.lapis(s, gambar('bukit', 0, 0, 360, 220)), k = kendali(isi), h = geser(k, 'Tinggi jatuh', [5, 50, 5, 20], v => v + ' m', segar), q = geser(k, 'Debit air', [10, 100, 10, 30], v => v + ' L/s', segar), angka = hasil(isi, ['Daya air', 'Daya listrik (70%)']), kata = kabar(isi);
    function segar(){
      const f = h.v / 50, x0 = 40 + (249 - 40) * (1 - f) * .93, y0 = 54 + (185 - 54) * (1 - f) * .93, P = 10 * q.v * h.v, L = P * .7, l = 3 + q.v * .06; atas.innerHTML = `<path d="M${r1(x0 + 24)} ${r1(y0 - 8)}L262 176L268 178" fill="none" stroke="#2f5f8a" stroke-width="${r1(l + 5)}" stroke-linejoin="round"/><path d="M${r1(x0 + 24)} ${r1(y0 - 8)}L262 176L268 178" fill="none" stroke="#7fd0f2" stroke-width="${r1(l)}" stroke-linejoin="round" stroke-dasharray="9 5"/>` + gambar('waduk', x0 - 30, y0 - 25, 60, 34) + `<path d="M${r1(x0 + 44)} ${r1(y0 - 12)}H336M336 ${r1(y0 - 12)}V176" stroke="${J}" stroke-width="2" stroke-dasharray="5 4" fill="none"/>` + teks(336, r1((y0 + 164) / 2 + 4), h.v + ' m', warna(J, 'text-anchor:middle')) + [['1', x0, y0 - 32], ['2', (x0 + 262) / 2 + 24, (y0 + 176) / 2 - 16], ['3', 269, 199], ['4', 293, 199]].map(([t, x, y]) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="9.5" fill="${D}" stroke="#fff" stroke-width="2"/><text x="${r1(x)}" y="${r1(y + 4.6)}" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">${t}</text>`).join('') + kecil(180, 233, '1 bak · 2 pipa pesat · 3 turbin · 4 generator');
      const f2 = w => w < 1000 ? tulis(w) + ' W' : desimal(w / 1000, 1) + ' kW'; angka(f2(P), f2(L)); kata(`Setiap detik ${q.v} kg air turun ${h.v} m. Cukup untuk kira-kira <b>${tulis(Math.floor(L / 450))} rumah</b> yang masing-masing memakai 450 W.`); lapor(isi, {h: h.v, q: q.v, P, L});
    }
    segar();
  });
  misi('mikrohidro', {tujuh: k => Math.abs(k.L - 7000) < 1, sepuluh: k => k.L > 13999, sedikit: k => k.q <= 20 && k.L >= 5000});

  /* ---------- 8b. pasang surut ---------- */
  buat('pasang', isi => {
    const s = bidang(isi, 196, 'Bendungan pasang surut. Laut di kiri, teluk di kanan, dan turbin di tengah'), k = kendali(isi), t = geser(k, 'Waktu', [0, 24, .5, 0], v => `${Math.floor(v)}.${v % 1 ? '30' : '00'}`, segar), angka = hasil(isi, ['Beda tinggi air', 'Turbin']), kata = kabar(isi);
    // teluk mengikuti laut dengan tertinggal: pintu ditutup supaya beda tingginya cukup
    const laut = q => 4 * Math.sin(2 * Math.PI * (q - 3) / 12.4), teluk = (() => { const T = [0]; let y = laut(0), arah = 0; for(let i = 1; i <= 2400; i++){ const b = laut(i / 100) - y; if(Math.abs(b) > 3.2) arah = Math.sign(b); if(arah && (b * arah < 1.0)) arah = 0; if(arah) y += arah * .0125; T.push(y); } T[0] = laut(0); return q => T[Math.round(q * 100)]; })();
    function segar(){
      const a = laut(t.v), b = teluk(t.v), d = a - b, kerja = Math.abs(d) >= 1.0 && Math.abs(teluk(Math.min(24, t.v + .05)) - teluk(Math.max(0, t.v - .05))) > .02, Y = q => 92 - q * 7.2; s.innerHTML = `<rect x="2" y="${r1(Y(a))}" width="150" height="${r1(154 - Y(a))}" fill="${AIR}" fill-opacity=".72"/><rect x="208" y="${r1(Y(b))}" width="150" height="${r1(154 - Y(b))}" fill="${AIR}" fill-opacity=".72"/><rect x="150" y="112" width="60" height="26" fill="${AIR}" fill-opacity=".72"/>` + gambar('bendungan', 0, 0, 360, 170) + `<path d="M20 ${r1(Y(a))}H150M210 ${r1(Y(b))}H340" stroke="#fff" stroke-width="2"/>` + (Math.abs(d) > .4 ? `<path d="M${d > 0 ? 204 : 156} ${r1(Y(Math.max(a, b)))}V${r1(Y(Math.min(a, b)))}" stroke="${J}" stroke-width="3"/>` : '') + (kerja ? (d > 0 ? Alat.panahTepi(140, 126, 222, 126, H, 6) : Alat.panahTepi(222, 126, 140, 126, H, 6)) : '') + kecil(76, 187, 'laut') + kecil(284, 187, 'teluk') + teks(180, 187, kerja ? 'berputar' : 'berhenti', warna(kerja ? H : SAMAR));
      angka(desimal(Math.abs(d), 1) + ' m', kerja ? 'berputar' : 'berhenti'); kata(kerja ? (d > 0 ? 'Laut lebih tinggi, air mengalir ke teluk.' : 'Teluk lebih tinggi, air mengalir ke laut.') : 'Beda tingginya belum cukup, pintunya ditutup dulu.', kerja ? 'ok' : ''); lapor(isi, {t: t.v, d, kerja});
    }
    segar();
  });
  misi('pasang', {masuk: k => k.kerja && k.d > 0, keluar: k => k.kerja && k.d < 0});

  /* ---------- 9a. sumur panas bumi ---------- */
  buat('panas-bumi', isi => {
    let j = 0; const pilih = segmen(isi, 'Tempat mengebor', ['Dekat gunung api', 'Tempat biasa'], i => { j = i; segar(); }), s = bidang(isi, 262, 'Penampang bawah tanah dengan sumur yang makin dalam'), [, atas] = (s.style.marginTop = '12px', Alat.lapis(s, gambar('bawah-tanah', 0, 0, 360, 260))), k = kendali(isi), d = geser(k, 'Kedalaman sumur', [0, 6, .5, 0], v => desimal(v, 1) + ' km', segar), angka = hasil(isi, ['Suhu di dasar sumur', 'Untuk listrik']), kata = kabar(isi);
    function segar(){
      const g = j ? 28 : 115, T = 27 + g * d.v, cukup = T >= 150, x = j ? 275 : 130, y = 74 + d.v * 28; atas.innerHTML = `<path d="M${x} 66V${y}" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M${x} 66V${y}" stroke="${cukup ? BURUK : '#5b6472'}" stroke-width="5" stroke-linecap="round"/><circle cx="${x}" cy="${y}" r="7" fill="${cukup ? BURUK : '#5b6472'}" stroke="#fff" stroke-width="2.4"/>` + [1, 2, 3, 4, 5, 6].map(q => `<path d="M344 ${74 + q * 28}h10" stroke="#fff" stroke-width="2"/><text x="340" y="${79 + q * 28}" font-size="13" font-weight="700" text-anchor="end" fill="#fff">${q} km</text>`).join('') + teks(x + (j ? -44 : 48), y + 5, desimal(T, 0) + ' °C', 'style="font-size:16px"') + (cukup ? [0, 1, 2].map(i => `<path d="M${x - 8 + i * 8} 46q-6 -7 0 -14t0 -14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M${x - 8 + i * 8} 46q-6 -7 0 -14t0 -14" stroke="${SAMAR}" stroke-width="2" fill="none" stroke-linecap="round"/>`).join('') : '');
      angka(desimal(T, 0) + ' °C', cukup ? 'cukup panas' : 'belum cukup'); kata(j ? `Suhunya naik ${g} °C setiap kilometer. ${cukup ? 'Cukup panas, tetapi sumurnya sangat dalam dan mahal.' : 'Itu laju yang umum di tempat yang jauh dari batas lempeng.'}` : `Magma membuat suhunya naik jauh lebih cepat, di sini ${g} °C setiap kilometer. ${cukup ? 'Uapnya cukup untuk memutar turbin.' : ''}`, cukup ? 'ok' : ''); lapor(isi, {j, d: d.v, T, cukup});
    }
    pilih(0); segar();
  });
  misi('panas-bumi', {dekat: k => k.j === 0 && k.cukup && k.d <= 1.5, jauh: k => k.j === 1 && k.cukup});

  /* ---------- 9b. biogas ---------- */
  buat('biogas', isi => {
    const s = bidang(isi, 178, 'Tangki pencerna biogas yang tersambung ke kompor'), k = kendali(isi), n = geser(k, 'Banyak sapi', [1, 20, 1, 3], v => v + ' ekor', segar), t = geser(k, 'Memasak setiap keluarga', [1, 4, .5, 2], v => desimal(v) + ' jam', segar), angka = hasil(isi, ['Kotoran sehari', 'Biogas sehari', 'Cukup untuk']);
    function segar(){
      const K = n.v * 20, B = K * .05, P = .25 * t.v, F = Math.floor(B / P + 1e-9), h = 16 + 34 * n.v / 20; let o = gambar('digester', 0, 0, 360, 170) + `<path d="M88.5 151V${r1(152 - h)}H193.5V151Z" fill="#6b5231"/><path d="M88.5 ${r1(152 - h)}H193.5" stroke="#9a7a4c" stroke-width="2.4"/>`; for(let i = 0, ada = 0; ada < 6 + n.v * 2 && i < 400; i++){ const x = 93 + i * .754878 % 1 * 96, y = 58 + i * .569840 % 1 * (88 - h); if(y < 105 && ((x - 141) / 47) ** 2 + ((y - 105) / 41) ** 2 > 1 || y > 146 - h) continue; ada++; o += `<circle cx="${r1(x)}" cy="${r1(y)}" r="2.8" fill="#f2b01e"/>`; }
      s.innerHTML = o + (F ? `<path d="M292 82q-6 -13 3 -24q0 9 6 12q2 -13 9 -18q-2 13 5 20q3 -5 2 -10q8 11 0 20Z" fill="#3f8fff" fill-opacity=".9"/><path d="M299 82q-3 -8 5 -14q5 7 4 14Z" fill="#cfeaff"/>` : '') + teks(142, 145, 'kotoran + air', 'stroke="none" style="fill:#fff;font-size:13px;stroke:none"') + kecil(70, 58, 'gas', 'end') + `<path d="M74 56L112 74" stroke="${SAMAR}" stroke-width="1.6"/>` + kecil(306, 126, 'kompor'); angka(tulis(K) + ' kg', desimal(B, 1) + ' m³', F + ' keluarga'); lapor(isi, {n: n.v, t: t.v, B, F});
    }
    segar();
  });
  misi('biogas', {sepuluh: k => k.F === 10, limabelas: k => k.t === 2 && k.F >= 15, satu: k => k.n === 1 && k.F >= 2});

  /* ---------- 10. panel, baterai, dan malam hari ---------- */
  buat('simpan', isi => {
    const BEBAN = [.15, .15, .15, .15, .2, .35, .4, .3, .2, .2, .2, .25, .25, .2, .2, .25, .35, .6, .8, .8, .7, .5, .3, .2], s = bidang(isi, 222, 'Grafik sehari: listrik dari panel, kebutuhan rumah, dan isi baterai'), k = kendali(isi), p = geser(k, 'Panel surya', [0, 8, 1, 2], v => v + ' lembar', segar), b = geser(k, 'Baterai', [0, 8, 1, 0], v => v + ' kWh', segar), angka = hasil(isi, ['Dihasilkan', 'Dibutuhkan', 'Jam tanpa listrik']), kata = kabar(isi);
    function segar(){
      const S = BEBAN.map((_, j) => j > 5 && j < 18 ? p.v * .32 * Math.max(0, Math.sin(Math.PI * (j + .5 - 6) / 12)) ** 1.3 : 0); let isiB = b.v / 2, padam = 0; const I = [], G = []; for(let ulang = 0; ulang < 3; ulang++){ padam = 0; I.length = G.length = 0; for(let j = 0; j < 24; j++){ const d = S[j] - BEBAN[j]; let gelap = false; if(d >= 0) isiB = Math.min(b.v, isiB + d * .9); else { if(isiB >= -d - 1e-9) isiB += d; else { isiB = 0; gelap = true; padam++; } } I.push(isiB); G.push(gelap); } }
      const X = j => 34 + j * 13.4, maks = 2.6, Y = v => 132 - Math.min(maks, v) / maks * 112; let o = ''; G.forEach((g, j) => { if(g) o += `<rect x="${r1(X(j))}" y="18" width="13.4" height="114" fill="${BURUK}" fill-opacity=".16"/>`; }); S.forEach((v, j) => { if(v > 0) o += `<rect x="${r1(X(j) + .7)}" y="${r1(Y(v))}" width="12" height="${r1(132 - Y(v))}" fill="#f2b01e" fill-opacity=".85"/>`; }); o += `<path d="M${BEBAN.map((v, j) => `${r1(X(j))} ${r1(Y(v))}H${r1(X(j + 1))}`).join('L')}" fill="none" stroke="${D}" stroke-width="3" stroke-linejoin="round"/><path d="M34 14V132H358" fill="none" stroke="var(--ink)" stroke-width="1.8"/>`;
      o += I.map((v, j) => b.v ? `<rect x="${r1(X(j) + .7)}" y="${r1(182 - 34 * v / 8)}" width="12" height="${r1(34 * v / 8)}" fill="${H}"/>` : '').join('') + `<path d="M34 182H358" stroke="var(--ink)" stroke-width="1.4"/>` + [0, 6, 12, 18, 24].map(j => kecil(X(j) + (j === 24 ? 3 : 0), 200, j + '.00', j === 24 ? 'end' : 'middle')).join('') + kecil(30, 22, 'kW', 'end') + teks(96, 14, 'panel', warna('#b47a00', 'font-size:13px')) + teks(172, 14, 'kebutuhan', warna(D, 'font-size:13px')) + (padam ? teks(276, 14, 'tanpa listrik', warna(BURUK, 'font-size:13px')) : '') + teks(40, 146, 'isi baterai', warna(H, 'font-size:13px;text-anchor:start')); s.innerHTML = o;
      const jml = a => a.reduce((x, y) => x + y, 0); angka(desimal(jml(S), 1) + ' kWh', desimal(jml(BEBAN), 1) + ' kWh', padam + ' jam'); kata(!padam ? '<b>Listriknya menyala sepanjang hari.</b> Siang hari baterai diisi, malam hari dipakai.' : jml(S) < jml(BEBAN) ? 'Listrik yang dihasilkan masih kurang dari kebutuhan sehari.' : b.v === 0 ? 'Listriknya cukup untuk sehari, tetapi datangnya siang. Tanpa baterai, malamnya gelap.' : 'Baterainya belum cukup besar untuk melewati malam.', !padam ? 'ok' : ''); lapor(isi, {p: p.v, b: b.v, padam, S: jml(S), B: jml(BEBAN)});
    }
    segar();
  });
  misi('simpan', {gelap: k => k.b === 0 && k.S >= k.B && k.padam > 0, terang: k => k.padam === 0, hemat: k => k.padam === 0 && k.p <= 5});
})();
