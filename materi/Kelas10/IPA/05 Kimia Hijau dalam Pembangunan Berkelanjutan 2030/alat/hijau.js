/* Alat bab Kimia Hijau. Bendanya render Blender, adegannya di contoh/blender/adegan_hijau.py.
   limbah, rumus, setara, detektif, atom, bukit, co2, pembakar, campuran. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h) => `<image href="${GAMBAR}${n}.webp" x="${x}" y="${y}" width="${w}" height="${h}"/>`;
  const sub = t => t.replace(/\d/g, d => '₀₁₂₃₄₅₆₇₈₉'[d]);
  // lembar molekul: 8 x 2 kotak berukuran 64 x 48, isinya jumlah atom tiap unsur
  const LEMBAR = ['H2', 'O2', 'O3', 'N2', 'CO2', 'CO', 'H2O', 'CH4', 'NH3', 'C3H8', 'CH3OH', 'C', 'CaCO3', 'CaO', 'H2O2', 'C2H5OH'];
  const ATOM = {H2: {H: 2}, O2: {O: 2}, O3: {O: 3}, N2: {N: 2}, CO2: {C: 1, O: 2}, CO: {C: 1, O: 1}, H2O: {H: 2, O: 1}, CH4: {C: 1, H: 4}, NH3: {N: 1, H: 3}, C3H8: {C: 3, H: 8}, CH3OH: {C: 1, H: 4, O: 1}, C: {C: 1}, CaCO3: {Ca: 1, C: 1, O: 3}, CaO: {Ca: 1, O: 1}, H2O2: {H: 2, O: 2}};
  const WARNA_ATOM = {H: '#c9cbc6', C: '#565d6d', O: '#dc3b2b', N: '#3c6be0', Ca: '#4fae66'};
  const molekul = (n, cx, cy, s = 1, lain = '') => { const i = LEMBAR.indexOf(n); return `<svg x="${r1(cx - 32 * s)}" y="${r1(cy - 24 * s)}" width="${r1(64 * s)}" height="${r1(48 * s)}" viewBox="${i % 8 * 64} ${i >> 3 ? 48 : 0} 64 48" ${lain}><image href="${GAMBAR}molekul.webp" width="512" height="96"/></svg>`; };
  // menata n molekul di dalam kotak; kembalikan teks SVG
  const tata = (daftar, x, y, w, h, kolom, s) => daftar.map((n, i) => { const br = Math.ceil(daftar.length / kolom), isiBaris = Math.floor(i / kolom) < br - 1 ? kolom : daftar.length - kolom * (br - 1); return molekul(n, x + w / 2 + w / kolom * (i % kolom - (isiBaris - 1) / 2), y + h / 2 + (Math.floor(i / kolom) - (br - 1) / 2) * Math.min(h / br, 50 * s), s); }).join('');

  /* ---------- 1. mengolah atau mencegah limbah ---------- */
  buat('limbah', isi => {
    const s = bidang(isi, 190, 'Pabrik, bak pengolah limbah, dan sungai. Satu titik mewakili satu ton limbah.'), [, atas] = Alat.lapis(s, gambar('alur-limbah', 0, 0, 360, 190)), k = kendali(isi), a = geser(k, 'Limbah yang terbentuk', [0, 60, 5, 40], v => v + ' ton', segar), b = geser(k, 'Yang tertahan di bak', [0, 95, 5, 50], v => v + '%', segar), angka = hasil(isi, ['Tertahan di bak', 'Lolos ke sungai']), kata = kabar(isi);
    function segar(){
      const f = a.v, L = f * (100 - b.v) / 100, T = f - L; let o = ''; for(let i = 0; i < Math.round(T); i++) o += `<circle cx="${r1(142 + i % 10 * 8.5)}" cy="${r1(140 - Math.floor(i / 10) * 8)}" r="3.6" fill="#7a5426" stroke="#fff" stroke-opacity=".55" stroke-width=".8"/>`;
      for(let i = 0; i < Math.round(L); i++) o += `<circle cx="${r1(275 + (i * 37 % 60) * 1.36 + (i % 3))}" cy="${r1(163 + (i * 7 % 4) * 3.4)}" r="2.6" fill="#6b4517" stroke="#fff" stroke-opacity=".6" stroke-width=".7"/>`;
      atas.innerHTML = o + teks(180, 74, 'bak pengolah') + teks(314, 146, 'sungai'); angka(desimal(T) + ' ton', desimal(L) + ' ton');
      kata(!f ? 'Tidak ada yang perlu diolah, disimpan, atau dibuang.' : T >= 20 ? `Sungainya lebih bersih, tetapi <b>${desimal(T)} ton</b> limbah di bak masih harus disimpan atau diangkut.` : L > 4 ? `Masih ada <b>${desimal(L)} ton</b> yang sampai ke sungai.` : 'Yang lolos sedikit, dan yang harus diurus juga sedikit.', !f ? 'ok' : ''); lapor(isi, {f, p: b.v, L});
    }
    segar();
  });
  misi('limbah', {olah: k => k.f === 40 && k.L <= 4, cegah: k => k.p === 0 && k.L > 0 && k.L <= 5, nol: k => k.f === 0});

  /* ---------- 2. membaca rumus: koefisien dan indeks ---------- */
  buat('rumus', isi => {
    const N = ['H2O', 'CO2', 'O3', 'CH4', 'NH3', 'N2']; let i = 0; const pilih = segmen(isi, 'Pilih molekul', N.map(sub), x => { i = x; segar(); }), s = bidang(isi, 170, 'Molekul yang dipilih, digambar sebanyak koefisiennya'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Koefisien (banyak molekul)', [1, 6, 1, 1], v => v, segar), angka = hasil(isi, ['Ditulis', 'Jenis molekul', 'Banyak atom']);
    function segar(){
      const n = g.v, m = N[i], A = Object.entries(ATOM[m]), kolom = n < 4 ? n : 3; s.innerHTML = tata(Array(n).fill(m), 4, 2, 352, 138, kolom, [0, 2.5, 2.3, 1.75, 1.4, 1.4, 1.4][n]) + A.map(([u, j], q) => { const x = 180 + (q - (A.length - 1) / 2) * 120; return `<circle cx="${x - 44}" cy="153" r="7" fill="${WARNA_ATOM[u]}" stroke="var(--line-2)"/>` + teks(x + 6, 158, `${u}: ${n} × ${j} = ${n * j}`, 'style="font-size:14px"'); }).join('');
      angka((n > 1 ? n : '') + sub(m), A.length === 1 ? 'unsur' : 'senyawa', tulis(A.reduce((x, [, j]) => x + j * n, 0))); lapor(isi, {m, n, H: (ATOM[m].H || 0) * n, unsur: A.length === 1});
    }
    pilih(0); segar();
  });
  misi('rumus', {ozon: k => k.unsur && ATOM[k.m].O === 3, hidrogen: k => k.H === 12, oksigen: k => k.m === 'CO2' && k.n === 4});

  /* ---------- 3. menyetarakan reaksi ---------- */
  buat('setara', isi => {
    const R = [['Amonia', ['N2', 'H2'], ['NH3'], 'amonia'], ['Propana', ['C3H8', 'O2'], ['CO2', 'H2O'], 'propana'], ['Metanol', ['CO2', 'H2'], ['CH3OH', 'H2O'], 'metanol'], ['Kurang oksigen', ['C3H8', 'O2'], ['CO', 'H2O'], 'kurang']]; let q = 0, G = [];
    const pilih = segmen(isi, 'Pilih reaksi', R.map(r => r[0]), x => { q = x; mulai(); }), s = bidang(isi, 226, 'Molekul pereaksi di kiri dan hasil reaksi di kanan, beserta jumlah atomnya'); s.style.marginTop = '12px'; const k = kendali(isi), kata = kabar(isi);
    function mulai(){ k.innerHTML = ''; G = [...R[q][1], ...R[q][2]].map(n => geser(k, sub(n), [1, 8, 1, 1], v => v, segar)); segar(); }
    function segar(){
      const [, kiri, kanan, kunci] = R[q], v = G.map(g => g.v), isiKiri = kiri.flatMap((n, i) => Array(v[i]).fill(n)), isiKanan = kanan.flatMap((n, i) => Array(v[kiri.length + i]).fill(n)), hitung = (N, geserN) => N.reduce((a, n, i) => { for(const u in ATOM[n]) a[u] = (a[u] || 0) + ATOM[n][u] * v[geserN + i]; return a; }, {}), A = hitung(kiri, 0), B = hitung(kanan, kiri.length), U = Object.keys(A);
      const tulisSisi = (N, j) => N.map((n, i) => (v[j + i] > 1 ? v[j + i] : '') + sub(n)).join(' + '), S = Math.max(isiKiri.length, isiKanan.length) > 8 ? .58 : .78, kol = S < .7 ? 4 : 3; let o = `<rect x="4" y="4" width="162" height="150" rx="12" fill="var(--surface-2)"/><rect x="194" y="4" width="162" height="150" rx="12" fill="var(--surface-2)"/>` + Alat.panah(169, 79, 192, 79, 'var(--ink)', 3) + tata(isiKiri, 6, 6, 158, 146, kol, S) + tata(isiKanan, 196, 6, 158, 146, kol, S) + teks(85, 174, tulisSisi(kiri, 0), 'style="font-size:15px"') + teks(275, 174, tulisSisi(kanan, kiri.length), 'style="font-size:15px"');
      U.forEach((u, i) => { const x = 180 + (i - (U.length - 1) / 2) * 112, sama = A[u] === B[u]; o += `<rect x="${x - 52}" y="188" width="104" height="32" rx="9" fill="${sama ? H : 'var(--surface-2)'}" fill-opacity="${sama ? .2 : 1}" stroke="${sama ? H : 'var(--line-2)'}" stroke-width="1.6"/><circle cx="${x - 38}" cy="204" r="6.5" fill="${WARNA_ATOM[u]}" stroke="var(--line-2)"/>` + teks(x + 10, 209, `${A[u]} ${sama ? '=' : '≠'} ${B[u]}`, 'stroke-width="0"'); });
      s.innerHTML = o; const beres = U.every(u => A[u] === B[u]), fpb = (a, b) => b ? fpb(b, a % b) : a, f = v.reduce(fpb); kata(beres ? f > 1 ? `Sudah setara, tetapi semua koefisiennya masih bisa dibagi ${f}.` : `<b>Setara.</b> ${tulisSisi(kiri, 0)} → ${tulisSisi(kanan, kiri.length)}` : 'Belum setara. Bandingkan jumlah atom di kiri dan di kanan.', beres && f === 1 ? 'ok' : ''); lapor(isi, {kunci, beres: beres && f === 1});
    }
    pilih(1); q = 1; mulai();
  });
  misi('setara', Object.fromEntries(['amonia', 'propana', 'metanol', 'kurang'].map(n => [n, k => k.kunci === n && k.beres])));

  /* ---------- 4. mencocokkan kasus dengan prinsipnya ---------- */
  const PRINSIP = ['Cegah limbah', 'Atom ekonomi', 'Sintesis yang aman', 'Produk yang aman', 'Pelarut yang aman', 'Hemat energi', 'Bahan terbarukan', 'Kurangi turunan', 'Pakai katalis', 'Mudah terurai', 'Pantau langsung', 'Cegah kecelakaan'];
  const KASUS = [
    [5, 'Cat kayu berpelarut tiner diganti dengan cat berpelarut air.', [5, 7, 10, 1]], [7, 'Pabrik tinta mengganti minyak bumi dengan minyak kedelai.', [2, 7, 5, 11]], [1, 'Percetakan mengatur ulang mesinnya, sehingga tidak ada lagi sisa tinta yang dibuang.', [10, 12, 1, 9]], [6, 'Reaksi yang dulu perlu 200 °C dirancang ulang supaya berjalan di suhu ruang.', [11, 3, 8, 6]],
    [9, 'Sedikit enzim dipakai berulang kali untuk mengubah pati menjadi gula.', [9, 4, 12, 7]], [10, 'Deterjen baru bisa diuraikan bakteri sungai dalam beberapa hari.', [6, 10, 2, 5]], [4, 'Obat nyamuk baru dirancang supaya tidak meracuni ikan dan manusia.', [8, 11, 4, 9]], [12, 'Bubuk yang mudah meledak diganti dengan butiran yang stabil.', [7, 2, 6, 12]],
    [2, 'Kimiawan memilih reaksi yang semua atom pereaksinya menjadi produk.', [2, 9, 11, 10]], [11, 'Sensor memeriksa tangki setiap detik, lalu menutup keran saat gas berbahaya mulai terbentuk.', [4, 11, 1, 8]], [8, 'Obat yang dulu dibuat lewat sembilan tahap kini cukup empat tahap.', [3, 5, 8, 6]], [3, 'Pabrik mencari urutan reaksi lain supaya tidak perlu memakai gas beracun.', [12, 6, 10, 3]]];
  const ikon = (n, x, y, w, lain = '') => `<svg x="${x}" y="${y}" width="${w}" height="${w}" viewBox="${(n - 1) % 6 * 60} ${n > 6 ? 60 : 0} 60 60" ${lain}><image href="${GAMBAR}ikon-prinsip.webp" width="360" height="120"/></svg>`;
  buat('detektif', isi => {
    let no = 0; const nyala = new Set(), s = bidang(isi, 128, 'Dua belas ikon prinsip kimia hijau. Ikon menyala setelah kasusnya terjawab.'), soal = el('<p style="font-weight:650;margin:14px 0 10px;min-height:3.2em"></p>'), P = el('<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"></div>'); isi.append(soal, P); const kata = kabar(isi), [lanjut] = tombol(isi, ['Kasus berikutnya', () => { no = (no + 1) % 12; tanya(); }]);
    const lukis = () => { s.innerHTML = PRINSIP.map((p, i) => { const x = i % 6 * 60, y = (i > 5 ? 64 : 0), ada = nyala.has(i + 1); return ikon(i + 1, x + 2, y, 56, ada ? '' : 'opacity=".22"') + teks(x + 12, y + 14, i + 1, warna(ada ? D : SAMAR, 'font-size:13px')); }).join(''); };
    const tanya = () => {
      const [benar, kasus, opsi] = KASUS[no]; soal.textContent = `Kasus ${no + 1}. ${kasus}`; P.innerHTML = ''; Alat.tampil(lanjut.parentElement, false); kata('Prinsip mana yang paling sesuai?');
      opsi.forEach(n => { const b = el(`<button type="button" class="btn sm" style="justify-content:flex-start;gap:6px;padding:5px 8px;white-space:normal;text-align:left;line-height:1.25"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true" style="flex:none">${ikon(n, 0, 0, 40)}</svg><span>${PRINSIP[n - 1]}</span></button>`); b.dataset.n = n; b.onclick = () => {
        if(n === benar){ nyala.add(n); lukis(); [...P.children].forEach(x => { x.disabled = true; }); b.style.borderColor = 'var(--ok)'; kata(`<b>Benar.</b> Prinsip ${n}: ${PRINSIP[n - 1].toLowerCase()}.${nyala.size === 12 ? ' Semua ikon sudah menyala.' : ''}`, 'ok'); Alat.tampil(lanjut.parentElement, true); lapor(isi, {n: nyala.size}); } else { b.disabled = true; kata(`Bukan ${PRINSIP[n - 1].toLowerCase()}. Perhatikan apa yang diubah di kasus ini.`, 'no'); } }; P.appendChild(b); });
    };
    lukis(); tanya(); lapor(isi, {n: 0});
  });
  misi('detektif', {empat: k => k.n >= 4, semua: k => k.n === 12});

  /* ---------- 5. atom ekonomi ---------- */
  buat('atom', isi => {
    const R = [['Kapur tohor', ['CaCO3'], ['CaO'], ['CO2'], 100, 56], ['Metanol', ['CO2', 'H2', 'H2', 'H2'], ['CH3OH'], ['H2O'], 50, 32], ['Amonia', ['N2', 'H2', 'H2', 'H2'], ['NH3', 'NH3'], [], 34, 34], ['Hidrogen', ['CH4', 'H2O', 'H2O'], ['H2', 'H2', 'H2', 'H2'], ['CO2'], 52, 8]]; let q = 0, pakai = false;
    const pilih = segmen(isi, 'Produk yang diinginkan', R.map(r => r[0]), x => { q = x; pakai = false; segar(); }), s = bidang(isi, 214, 'Pereaksi di kiri, produk dan hasil samping di kanan, lalu batang yang membandingkan massanya'); s.style.marginTop = '12px'; const [bt] = tombol(isi, ['Manfaatkan hasil sampingnya', () => { pakai = !pakai; segar(); }]), angka = hasil(isi, ['Massa pereaksi', 'Massa yang terpakai', 'Atom ekonomi']);
    function segar(){
      const [, P, Q, X, M, m] = R[q], guna = pakai ? M : m, ae = guna / M * 100, kotak = (x, y, w, h, c, o) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${c}" fill-opacity="${o}" stroke="${c}" stroke-width="1.8"/>`;
      s.innerHTML = `<rect x="6" y="22" width="142" height="122" rx="12" fill="var(--surface-2)"/>` + Alat.panah(153, 83, 180, 83, 'var(--ink)', 3) + kotak(186, 22, 168, X.length ? 58 : 122, D, .12) + (X.length ? kotak(186, 88, 168, 56, pakai ? H : SAMAR, .14) : '') + tata(P, 8, 24, 138, 118, P.length > 1 ? 2 : 1, P.length > 1 ? .82 : 1.35) + tata(Q, 190, 24, 160, X.length ? 54 : 118, Math.min(4, Q.length), Q.length > 2 ? .6 : 1) + (X.length ? tata(X, 190, 90, 160, 52, 1, .95) : '') + kecil(77, 15, 'pereaksi') + teks(270, 15, 'produk yang diinginkan', warna(D, 'font-size:13px')) + (X.length ? teks(270, 160, pakai ? 'ikut dimanfaatkan' : 'hasil samping', warna(pakai ? H : SAMAR, 'font-size:13px')) : '')
        + `<rect x="6" y="172" width="348" height="24" rx="7" fill="var(--muted)" fill-opacity=".28"/><rect x="6" y="172" width="${r1(348 * m / M)}" height="24" rx="7" fill="${D}"/>` + (pakai && X.length ? `<rect x="${r1(6 + 348 * m / M)}" y="172" width="${r1(348 * (M - m) / M)}" height="24" rx="7" fill="${H}"/>` : '') + kecil(6, 211, 'massa produk', 'start') + (X.length ? kecil(354, 211, 'massa hasil samping', 'end') : '');
      Alat.tampil(bt.parentElement, X.length > 0); bt.textContent = pakai ? 'Buang lagi hasil sampingnya' : 'Manfaatkan hasil sampingnya'; bt.setAttribute('aria-pressed', pakai); angka(tulis(M), tulis(guna), desimal(ae, 1) + '%'); lapor(isi, {q, ae, pakai});
    }
    pilih(0); segar();
  });
  misi('atom', {penuh: k => k.ae === 100 && !k.pakai, boros: k => k.q === 3 && !k.pakai, manfaat: k => k.q === 0 && k.pakai});

  /* ---------- 6. bukit energi dan katalis ---------- */
  buat('bukit', isi => {
    const E = [75, 56, 19], N = 24; let c = 0, t = 0, lewat = 0, henti = null, B = []; const pilih = segmen(isi, 'Katalis', ['Tanpa katalis', 'Ion iodida', 'Enzim katalase'], x => { c = x; ulang(); }), s = bidang(isi, 210, 'Bukit energi yang harus dilewati molekul hidrogen peroksida'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Suhu', [20, 80, 10, 20], v => v + ' °C', () => ulang()), [bm] = tombol(isi, ['Mulai', () => jalan()], ['Ulang', () => ulang()]), angka = hasil(isi, ['Tinggi bukit', 'Sudah terurai', 'Waktu']);
    const Y0 = 166, tinggi = v => v * 1.62, kurva = x => { const h = tinggi(E[c]), u = (x - 175) / 42; return x < 175 ? Y0 - h * Math.exp(-u * u) : Y0 + 22 - (h + 22) * Math.exp(-u * u); };
    function segar(){
      const T = []; for(let x = 6; x <= 354; x += 4) T.push(`${x} ${r1(kurva(x))}`); const h = Y0 - tinggi(E[c]);
      s.innerHTML = `<path d="M${T.join('L')}L354 200L6 200Z" fill="${D}" fill-opacity=".14"/><path d="M${T.join('L')}" fill="none" stroke="${D}" stroke-width="3" stroke-linejoin="round"/>` + (c ? `<path d="M${T.map(p => p.split(' ')[0]).filter((x, i) => +x > 90 && +x < 262 && i % 1 === 0).map(x => { const u = (x - 175) / 42; return `${x} ${r1(x < 175 ? Y0 - tinggi(75) * Math.exp(-u * u) : Y0 + 22 - (tinggi(75) + 22) * Math.exp(-u * u))}`; }).join('L')}" fill="none" stroke="var(--muted)" stroke-width="2" stroke-dasharray="6 5"/>` : '') + `<path d="M${175 + 52} ${h}V${Y0}M${175 + 46} ${h}h12" stroke="${J}" stroke-width="2.4"/>` + teks(278, Math.min(h + 22, 140), `${E[c]} kJ/mol`, warna(J)) + B.map(b => molekul(b.l ? 'H2O' : 'H2O2', b.x, b.y - 9, .42)).join('') + kecil(66, 194, 'H₂O₂') + kecil(300, 207, 'H₂O dan O₂');
      angka(E[c] + ' kJ/mol', `${lewat} dari ${N}`, desimal(t, 1) + ' detik');
    }
    const kabari = () => lapor(isi, {c, T: g.v, n: lewat, t});   // sekali sedetik, karena misi baru dinilai setelah alatnya tenang
    const ulang = () => { if(henti) henti(); henti = null; t = lewat = 0; B = Array.from({length: N}, (_, i) => ({x: 14 + (i % 6) * 18.5, y: Y0 - Math.floor(i / 6) * 15, a: i, l: false})); bm.disabled = false; segar(); kabari(); };
    const jalan = () => {
      if(henti) return; bm.disabled = true; let langkah = 0, detik = 0, usai = false; const rata = 14 + .12 * (g.v - 20);
      henti = Alat.gerakkan(20, w => {
        if(usai) return; t = w; while(langkah < w * 4 && lewat < N){ langkah++; B.forEach(b => { if(!b.l && -rata * Math.log(1 - Math.random()) > E[c]){ b.l = true; b.x = 246 + (lewat % 6) * 18.5; b.y = Y0 + 20 - Math.floor(lewat / 6) * 15; lewat++; } }); }
        B.forEach((b, i) => { if(!b.l) b.y = Y0 - Math.floor(b.a / 6) * 15 - 5 * Math.abs(Math.sin(w * 5 + i * 1.7)); }); usai = lewat === N; segar(); if(usai || Math.floor(w) > detik){ detik = Math.floor(w); kabari(); }
      }, () => { henti = null; });
    };
    pilih(0); ulang();
  });
  misi('bukit', {enzim: k => k.c === 2 && k.n === 24 && k.t <= 10, lambat: k => k.c === 0 && k.T === 20 && k.t >= 10, panas: k => k.c === 0 && k.n >= 12});

  /* ---------- 7. wujud karbon dioksida ---------- */
  buat('co2', isi => {
    const TEKAN = [1, 2, 5, 10, 20, 30, 40, 50, 60, 70, 80, 100, 150, 200, 250, 300], s = bidang(isi, 214, 'Bejana bertekanan berisi biji kopi, dan peta wujud karbon dioksida menurut suhu dan tekanan'), k = kendali(isi), a = geser(k, 'Suhu', [-100, 80, 5, 20], v => tulis(v) + ' °C', segar), b = geser(k, 'Tekanan', [0, 15, 1, 0], v => TEKAN[v] + ' bar', segar), angka = hasil(isi, ['Wujud CO₂', 'Kafein yang terlarut']); let pernah = false;
    const X = t => 156 + (t + 100) * 1.08, Y = p => 184 - 68 * Math.log10(p), uap = t => 5.185 * Math.exp(1997 * (1 / 216.58 - 1 / (t + 273.15))), padat = t => 5.185 * Math.exp(3130 * (1 / 216.58 - 1 / (t + 273.15))), leleh = p => -56.6 + .02 * (p - 5.2);
    const wujud = (t, p) => t > 31 && p > 73.8 ? 'superkritis' : t < leleh(p) && p > padat(Math.min(t, -56.6)) ? 'padat' : t <= 31 && p > uap(t) ? 'cair' : 'gas';
    const garis = (f, t0, t1) => { let d = ''; for(let t = t0; t <= t1 + .01; t += (t1 - t0) / 24) d += `${d ? 'L' : 'M'}${r1(X(t))} ${r1(Y(Math.max(1, Math.min(300, f(t)))))}`; return d; };
    function segar(){
      const T = a.v, p = TEKAN[b.v], w = wujud(T, p), c = {gas: ['#9cc9ee', .16], cair: ['#2f86d8', .55], padat: ['#dfe9f5', .95], superkritis: ['#2fa7a0', .42]}[w], n = w === 'superkritis' ? Math.round(6 + 14 * (p - 74) / 226) : w === 'cair' ? 2 : 0; if(w === 'superkritis') pernah = true; let o = `<rect x="33" y="44" width="64" height="98" rx="10" fill="var(--surface-2)"/>`;
      if(w === 'cair') o += `<rect x="33" y="74" width="64" height="68" rx="8" fill="${c[0]}" fill-opacity="${c[1]}"/>`; else if(w === 'padat') o += `<path d="M34 142V120L44 104L58 112L68 98L82 110L96 104V142Z" fill="${c[0]}" stroke="#9db4cc" stroke-width="1.5"/>`; else o += `<rect x="33" y="44" width="64" height="98" rx="10" fill="${c[0]}" fill-opacity="${c[1]}"/>`;
      if(w === 'gas') for(let i = 0; i < Math.min(30, 4 + p / 3); i++) o += `<circle cx="${38 + i * 23 % 55}" cy="${50 + i * 37 % 62}" r="2" fill="#5b93c4"/>`; for(let i = 0; i < n; i++) o += `<rect x="${37 + i * 29 % 54}" y="${(w === 'cair' ? 80 : 50) + i * 17 % (w === 'cair' ? 30 : 60)}" width="5" height="5" rx="1.2" fill="#fff" stroke="#8a5a2a" stroke-width="1.2"/>`;
      o += gambar('bejana', 10, 18, 110, 150) + teks(65, 186, w === 'superkritis' ? 'fluida superkritis' : w) + `<path d="M${X(-100)} ${Y(300)}V${Y(1)}H${X(80)}" fill="none" stroke="var(--ink)" stroke-width="1.8"/><rect x="${r1(X(31))}" y="${r1(Y(300))}" width="${r1(X(80) - X(31))}" height="${r1(Y(73.8) - Y(300))}" fill="${H}" fill-opacity=".18"/><path d="${garis(uap, -56.6, 31)}M${r1(X(leleh(300)))} ${r1(Y(300))}L${r1(X(-56.6))} ${r1(Y(5.185))}${garis(padat, -78.4, -56.6)}" fill="none" stroke="${D}" stroke-width="2.4"/><path d="M${r1(X(31))} ${r1(Y(300))}V${r1(Y(73.8))}H${r1(X(80))}" fill="none" stroke="${H}" stroke-width="2" stroke-dasharray="5 4"/>`
        + kecil(X(-79), Y(60), 'padat') + kecil(X(-14), Y(95), 'cair') + kecil(X(22), Y(6), 'gas') + teks(X(56), Y(140), 'super-', warna(H, 'font-size:13px')) + teks(X(56), Y(140) + 14, 'kritis', warna(H, 'font-size:13px')) + [[-100], [-50], [0], [31], [80]].map(([t]) => kecil(X(t), 200, tulis(t))).join('') + [1, 10, 100].map(v => kecil(150, Y(v) + 4, v, 'end')).join('') + kecil(X(80), 213, 'suhu (°C)', 'end') + kecil(158, 12, 'tekanan (bar)', 'start') + `<circle cx="${r1(X(T))}" cy="${r1(Y(p))}" r="7" fill="${J}" stroke="var(--surface)" stroke-width="2.5"/>`;
      s.innerHTML = o; angka(w === 'superkritis' ? 'superkritis' : w, n ? (w === 'cair' ? 'sedikit' : n > 14 ? 'banyak' : 'sedang') : 'tidak ada'); lapor(isi, {w, p, T, pernah});
    }
    segar();
  });
  misi('co2', {cair: k => k.w === 'cair', superkritis: k => k.w === 'superkritis' && k.p >= 200, lepas: k => k.pernah && k.w === 'gas'});

  /* ---------- 8. nyala dan udara ---------- */
  buat('pembakar', isi => {
    const U = [[0, 3, 5], [2, 4, 2], [4, 4, 0], [7, 1, 0], [8, 0, 0]], s = bidang(isi, 214, 'Pembakar Bunsen, nyalanya, dan hasil pembakaran delapan molekul metana'), k = kendali(isi), g = geser(k, 'Lubang udara', [0, 4, 1, 1], v => ['tertutup', 'sedikit terbuka', 'setengah terbuka', 'hampir terbuka penuh', 'terbuka penuh'][v], segar), angka = hasil(isi, ['CO₂', 'CO, beracun', 'Jelaga (karbon)']), kata = kabar(isi);
    function segar(){
      const i = g.v, [a, b, c] = U[i], L = [...Array(a).fill('CO2'), ...Array(b).fill('CO'), ...Array(c).fill('C')]; s.innerHTML = `<rect x="4" y="4" width="136" height="206" rx="14" fill="#141a28"/>` + `<svg x="44" y="10" width="56" height="112" viewBox="${i * 50} 0 50 110" preserveAspectRatio="xMidYMax meet"><image href="${GAMBAR}nyala.webp" width="250" height="110"/></svg>` + gambar('bunsen', 27, 109, 90, 100) + kecil(252, 18, 'hasil dari 8 molekul metana') + tata(L, 152, 26, 204, 160, 3, 1) + kecil(252, 206, 'uap air tidak digambar');
      angka(a, b, c); kata([`Udaranya sangat kurang. Karbonnya menjadi <b>jelaga</b> dan gas CO.`, 'Udaranya kurang. Masih ada jelaga dan gas CO.', 'Jelaganya hilang, tetapi separuh karbonnya masih menjadi <b>CO</b>. Gas ini tidak terlihat.', 'Hampir sempurna. Tersisa sedikit CO.', 'Udaranya cukup. Semua karbon menjadi CO₂.'][i], i === 4 ? 'ok' : i < 3 ? 'no' : ''); lapor(isi, {i});
    }
    segar();
  });
  misi('pembakar', {jelaga: k => k.i === 0, tersembunyi: k => k.i === 2 || k.i === 3, sempurna: k => k.i === 4});

  /* ---------- 9. campuran biodiesel ---------- */
  buat('campuran', isi => {
    const s = bidang(isi, 200, 'Tangki berisi biodiesel dan solar, serta karbon dioksida dari karbon fosil'), k = kendali(isi), a = geser(k, 'Kadar biodiesel', [0, 100, 5, 20], v => 'B' + v, segar), b = geser(k, 'Bahan bakar', [50, 500, 50, 100], v => v + ' L', segar), angka = hasil(isi, ['Biodiesel', 'Solar', 'CO₂ dari karbon fosil']);
    function segar(){
      const V = b.v, B = V * a.v / 100, S = V - B, c = S * 2.7, h = 116 * V / 500, hs = h * S / V, y0 = 146, maks = 1350, y = v => 160 - v / maks * 132;
      s.innerHTML = `<rect x="28" y="${r1(y0 - hs)}" width="86" height="${r1(hs)}" fill="#8a5a1c"/><rect x="28" y="${r1(y0 - h)}" width="86" height="${r1(h - hs)}" fill="#f0b92e"/>` + gambar('tangki', 16, 22, 110, 150) + (B ? `<path d="M128 ${r1(y0 - h + (h - hs) / 2)}h14" stroke="var(--ink)" stroke-width="1.6"/>` + teks(146, y0 - h + (h - hs) / 2 + 5, 'biodiesel', 'style="font-size:13px;text-anchor:start"') : '') + (S ? `<path d="M128 ${r1(y0 - hs / 2)}h14" stroke="var(--ink)" stroke-width="1.6"/>` + teks(146, Math.max(y0 - hs / 2 + 5, B ? y0 - h + (h - hs) / 2 + 21 : 0), 'solar', 'style="font-size:13px;text-anchor:start"') : '')
        + `<path d="M232 160H350" stroke="var(--ink)" stroke-width="1.8"/><rect x="262" y="${r1(y(V * 2.7))}" width="56" height="${r1(160 - y(V * 2.7))}" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="5 4"/><rect x="262" y="${r1(y(c))}" width="56" height="${r1(160 - y(c))}" rx="3" fill="${BURUK}" fill-opacity=".85"/>` + teks(290, Math.min(y(c) - 7, 154), tulis(c) + ' kg') + kecil(290, 178, 'CO₂ fosil') + kecil(290, 195, 'garis putus: kalau B0');
      angka(tulis(B) + ' L', tulis(S) + ' L', tulis(c) + ' kg'); lapor(isi, {p: a.v, V, B, c});
    }
    segar();
  });
  misi('campuran', {b40: k => k.p === 40 && k.V === 300, biodiesel: k => k.V === 150 && k.B === 90, karbon: k => k.V === 400 && Math.abs(k.c - 540) < .01});
})();
