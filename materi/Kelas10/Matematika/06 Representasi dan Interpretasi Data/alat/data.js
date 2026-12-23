/* Alat bab Representasi dan Interpretasi Data. Bendanya render Blender, adegannya di contoh/blender/adegan_data.py.
   kelas, batang, ogive, jungkat, wakil, belah, antre, kotak, simpangan, pencar, korelasi, gaji. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`, kecil = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const rata = L => L.reduce((a, b) => a + b, 0) / L.length, urut = L => [...L].sort((a, b) => a - b);
  // kuartil ke-k data tunggal menurut cara di buku: n·k/4 bulat → tengah dua data, tidak bulat → dibulatkan ke atas
  const letakQ = (n, k) => { const t = n * k / 4; return Number.isInteger(t) ? [t, t + 1] : [Math.ceil(t)]; }, kuartil = (L, k) => rata(letakQ(L.length, k).map(i => L[i - 1]));

  // waktu tempuh 50 siswa ke sekolah (menit), angka contoh; dipakai di beberapa pelajaran
  const WAKTU = [4, 6, 7, 8, 9, 10, 11, 12, 12, 13, 14, 15, 15, 16, 17, 17, 18, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 24, 25, 25, 26, 26, 27, 27, 28, 29, 30, 31, 32, 32, 34, 35, 36, 37, 38, 40, 41, 43, 46, 48], FREK = [6, 14, 17, 9, 4];
  const kelompok = w => { const n = Math.ceil(50 / w); return Array.from({length: n}, (_, i) => ({a: i * w + 1, b: (i + 1) * w, f: WAKTU.filter(x => x > i * w && x <= (i + 1) * w).length})); };
  // banyak siswa yang waktunya kurang dari x, dengan anggapan data tersebar rata di dalam kelas selebar 10
  const kurangDari = x => FREK.reduce((s, f, i) => s + f * Math.max(0, Math.min(1, (x - .5 - 10 * i) / 10)), 0);
  const sumbu = (x0, x1, y) => `<path d="M${x0} ${y}H${x1}" stroke="var(--ink)" stroke-width="1.8"/>`;

  /* ---------- 1. lebar kelas ---------- */
  buat('kelas', isi => {
    const W = [2, 5, 10, 25], s = bidang(isi, 206, 'Batang frekuensi waktu tempuh 50 siswa. Banyak batangnya mengikuti lebar kelas.'), k = kendali(isi), g = geser(k, 'Lebar kelas', [0, 3, 1, 1], v => W[v] + ' menit', segar), angka = hasil(isi, ['Banyak kelas', 'Kelas terbanyak', 'Frekuensinya']), kata = kabar(isi);
    function segar(){
      const w = W[g.v], K = kelompok(w), m = Math.max(...K.map(q => q.f)), X = v => 20 + v * 6.5, U = 158 / m, puncak = K.find(q => q.f === m);
      s.innerHTML = K.map((q, i) => `<rect x="${r1(X(i * w) + .5)}" y="${r1(178 - q.f * U)}" width="${r1(w * 6.5 - 1)}" height="${r1(q.f * U)}" fill="${D}" fill-opacity="${q.f === m ? 1 : .55}"/>` + (w >= 5 && q.f ? teks(X((i + .5) * w), 172 - q.f * U + (q.f === m ? 20 : 0), q.f, q.f === m ? 'style="fill:#fff;stroke:none"' : '') : '')).join('') + sumbu(16, 350, 178) + [0, 10, 20, 30, 40, 50].map(v => kecil(X(v), 196, v)).join('');
      angka(K.length, `${puncak.a}–${puncak.b}`, m); kata([`${K.length} kelas terlalu rinci. Batangnya naik turun karena kebetulan.`, 'Bentuknya mulai terlihat, tetapi masih agak kasar.', 'Bentuknya jelas: kebanyakan siswa butuh 11 sampai 30 menit.', 'Terlalu lebar. Yang butuh 5 menit dan 25 menit masuk kelas yang sama.'][g.v], g.v === 2 ? 'ok' : ''); lapor(isi, {n: K.length});
    }
    segar();
  });
  misi('kelas', {rinci: k => k.n === 25, kasar: k => k.n === 2, pas: k => k.n === 5});

  /* ---------- 2. histogram yang frekuensinya bisa diubah ---------- */
  buat('batang', isi => {
    const F = [3, 8, 12, 5, 2], nama = ['1–10', '11–20', '21–30', '31–40', '41–50']; let i = 2, persen = false, garis = false; const s = bidang(isi, 214, 'Histogram dengan lima kelas yang tingginya bisa diubah'), pilih = segmen(isi, 'Pilih kelas', nama, n => { i = n; g.v = F[i]; segar(); }), k = kendali(isi), g = geser(k, 'Frekuensi kelas itu', [0, 16, 1, 12], v => v + ' siswa', () => { F[i] = g.v; segar(); }), [bP, bG] = tombol(isi, ['Tampilkan persen', b => { persen = !persen; b.textContent = persen ? 'Tampilkan frekuensi' : 'Tampilkan persen'; segar(); }], ['Tampilkan poligon', b => { garis = !garis; b.textContent = garis ? 'Sembunyikan poligon' : 'Tampilkan poligon'; segar(); }]), angka = hasil(isi, ['Jumlah data', 'Frekuensi relatif kelas ini']); isi.insertBefore(s, null); isi.prepend(s);
    function segar(){
      const n = F.reduce((a, b) => a + b, 0), X = j => 30 + 60 * j, Y = f => 180 - f * 9.6, T = [0, ...F, 0];
      s.innerHTML = sumbu(22, 338, 180) + F.map((f, j) => `<rect x="${X(j) + .7}" y="${Y(f)}" width="58.6" height="${r1(f * 9.6)}" fill="${j === i ? J : D}" fill-opacity="${j === i ? .9 : .6}"/>` + teks(X(j) + 30, Y(f) - 7, persen ? (n ? desimal(100 * f / n, 1) : 0) + '%' : f) + kecil(X(j) + 30, 200, nama[j])).join('') + (garis ? `<path d="M${T.map((f, j) => `${X(j) - 30} ${r1(Y(f))}`).join('L')}" fill="none" stroke="var(--ink)" stroke-width="2.4" stroke-linejoin="round"/>` + T.map((f, j) => bulat(X(j) - 30, Y(f), 'var(--ink)', 4.5)).join('') : '');
      angka(n + ' siswa', n ? desimal(100 * F[i] / n, 1) + '%' : '0%'); lapor(isi, {duapuluh: n > 0 && Math.abs(F[4] / n - .2) < 1e-9, turun: F.every((f, j) => f > 0 && (!j || f < F[j - 1])), garis});
    }
    pilih(2); segar();
  });
  misi('batang', {poligon: k => k.garis, duapuluh: k => k.duapuluh, ekor: k => k.turun});

  /* ---------- 3. ogive ---------- */
  buat('ogive', isi => {
    let lebih = false; const X = v => 40 + (v - .5) * 6, Y = f => 186 - f * 3.3, T = [0, 6, 20, 37, 46, 50], s = bidang(isi, 218, 'Ogive waktu tempuh 50 siswa. Garis tegaknya bisa digeser.'), k = kendali(isi), g = geser(k, 'Waktu tempuh', [.5, 50.5, .5, 10.5], v => desimal(v, 1) + ' menit', segar); tombol(isi, ['Lihat yang lebih dari', b => { lebih = !lebih; b.textContent = lebih ? 'Lihat yang kurang dari' : 'Lihat yang lebih dari'; segar(); }]); const angka = hasil(isi, ['Kurang dari itu', 'Lebih dari itu']);
    function segar(){
      const x = g.v, F = kurangDari(x), f = lebih ? 50 - F : F, w = lebih ? J : D; let o = '';
      for(let v = 0; v <= 50; v += 10) o += `<path d="M40 ${Y(v)}H346" stroke="var(--line-2)"/>` + kecil(34, Y(v) + 4.5, v, 'end'); o += T.map((_, i) => kecil(X(.5 + 10 * i), 204, desimal(.5 + 10 * i, 1))).join('') + sumbu(40, 348, 186);
      s.innerHTML = o + `<path d="M${T.map((v, i) => `${X(.5 + 10 * i)} ${r1(Y(lebih ? 50 - v : v))}`).join('L')}" fill="none" stroke="${w}" stroke-width="3.2" stroke-linejoin="round"/>` + T.map((v, i) => bulat(X(.5 + 10 * i), Y(lebih ? 50 - v : v), w, 4.5)).join('') + `<path d="M${r1(X(x))} 186V${r1(Y(f))}H40" fill="none" stroke="${H}" stroke-width="2.2" stroke-dasharray="5 4"/>` + bulat(X(x), Y(f), H, 7);
      const t = v => (Number.isInteger(+v.toFixed(6)) ? '' : '± ') + desimal(v, 0) + ' siswa'; angka(t(F), t(50 - F)); lapor(isi, {F});
    }
    segar();
  });
  misi('ogive', {separuh: k => Math.abs(k.F - 25) <= .5, sepuluh: k => Math.abs(k.F - 40) <= .5});

  /* ---------- 4. papan jungkat-jungkit; satu satuan = 23 ---------- */
  buat('jungkat', isi => {
    const V = [3, 4, 4, 6, 8], nama = ['Biru', 'Hijau', 'Jingga', 'Merah', 'Ungu'], X = v => 19 + v * 23; let i = 4; const s = bidang(isi, 196, 'Papan jungkat-jungkit dengan lima peti dan satu tumpuan'), k0 = kendali(isi), t = geser(k0, 'Letak tumpuan', [0, 14, .2, 8], v => desimal(v, 1), segar), pilih = segmen(isi, 'Pilih peti', nama, n => { i = n; g.v = V[i]; }), k = kendali(isi), g = geser(k, 'Letak peti itu', [0, 14, 1, 8], v => tulis(v), () => { V[i] = g.v; segar(); }), angka = hasil(isi, ['Rata-rata', 'Median', 'Papannya']); isi.querySelector('.segmen').parentNode.style.marginTop = '14px';
    function segar(){
      const m = rata(V), q = t.v, sudut = Math.max(-11, Math.min(11, (m - q) * 4)), datar = Math.abs(m - q) < .11, y = 128, tinggi = {}, L = urut(V), Q = L[2]; let peti = '', sudah = false;
      V.forEach((v, j) => { const n = tinggi[v] = (tinggi[v] || 0) + 1; peti += `<svg x="${X(v) - 11.5}" y="${y - 7 - 23 * n}" width="23" height="23" viewBox="${2 + 30 * j} 2 26 26"><image href="${GAMBAR}peti.webp" width="150" height="30"/></svg>`; });
      s.innerHTML = `<g transform="rotate(${r1(sudut)} ${r1(X(q))} ${y})"><image href="${GAMBAR}papan.webp" x="15" y="${y - 7}" width="330" height="14"/>${peti}<path d="M${X(Q)} ${y - 14 - 23 * tinggi[Q]}l-6 -10h12z" fill="${H}"/>${teks(X(Q), y - 29 - 23 * tinggi[Q], 'median', warna(H, 'font-size:13px'))}${[...Array(15).keys()].map(v => `<path d="M${X(v)} ${y + 2}v4" stroke="#5a3418" stroke-opacity=".6"/>`).join('')}</g><image href="${GAMBAR}tumpuan.webp" x="${r1(X(q) - 24)}" y="${y + 5}" width="48" height="40"/>` + [0, 2, 4, 6, 8, 10, 12, 14].map(v => kecil(X(v), 190, v)).join('');
      angka(desimal(m, 1), Q, datar ? 'datar' : m < q ? 'miring ke kiri' : 'miring ke kanan'); lapor(isi, {datar, m, beda: Math.abs(m - Q)});
    }
    pilih(4); segar();
  });
  misi('jungkat', {datar: k => k.datar, enam: k => Math.abs(k.m - 6) < 1e-9, beda: k => k.beda >= 2});

  /* ---------- 5. titik tengah sebagai wakil kelas ---------- */
  buat('wakil', isi => {
    let w = 10, pindah = 0, henti = () => {}; const X = v => 14 + v * 6.5, pilih = segmen(isi, 'Lebar kelas', ['Lebar 5', 'Lebar 10', 'Lebar 25'], n => { w = [5, 10, 25][n]; gambar(); }), s = bidang(isi, 176, '50 titik di garis bilangan. Setiap titik satu siswa.'); s.style.marginTop = '12px'; const [b] = tombol(isi, ['Pindahkan ke titik tengah', () => { const dari = pindah, ke = pindah > .5 ? 0 : 1; b.textContent = ke ? 'Kembalikan ke data asli' : 'Pindahkan ke titik tengah'; henti(); henti = Alat.gerakkan(.7, t => { const q = t / .7; pindah = dari + (ke - dari) * q * q * (3 - 2 * q); gambar(); }); }]), angka = hasil(isi, ['Rata-rata data asli', 'Rata-rata dari kelas', 'Selisihnya']);
    function gambar(){
      const K = kelompok(w), asli = rata(WAKTU), kel = K.reduce((a, q) => a + q.f * (q.a + q.b) / 2, 0) / 50, n = {}, c = {}; let o = '';
      K.forEach((q, i) => { o += `<rect x="${X(i * w + .5)}" y="16" width="${r1(w * 6.5)}" height="128" fill="${D}" fill-opacity="${i % 2 ? .05 : .11}"/>`; });
      WAKTU.forEach(v => { const a = Math.ceil(v / w) - 1, t = a * w + (w + 1) / 2, i = n[v] = (n[v] || 0) + 1, j = c[a] = (c[a] || 0) + 1, kol = w === 25 ? 5 : w === 10 ? 3 : 1, x1 = X(t) + ((j - 1) % kol - (kol - 1) / 2) * 9, y1 = 138 - Math.floor((j - 1) / kol) * (w === 5 ? 11 : 9.6), x0 = X(v), y0 = 138 - (i - 1) * 9.6; o += `<circle cx="${r1(x0 + (x1 - x0) * pindah)}" cy="${r1(y0 + (y1 - y0) * pindah)}" r="4.2" fill="${D}"/>`; });
      s.innerHTML = o + sumbu(8, 350, 146) + [0, 10, 20, 30, 40, 50].map(v => kecil(X(v), 164, v)).join('') + (pindah > .98 ? K.filter(q => q.f && w > 5).map(q => teks(X((q.a + q.b) / 2), 12, desimal((q.a + q.b) / 2, 1), warna(J, 'font-size:13px'))).join('') : '');
      angka(desimal(asli), pindah > .98 ? desimal(kel) : '?', pindah > .98 ? desimal(Math.abs(kel - asli)) : '?'); lapor(isi, {w, pindah: pindah > .98});
    }
    pilih(1); gambar();
  });
  misi('wakil', {pindah: k => k.pindah && k.w === 10, kasar: k => k.pindah && k.w === 25});

  /* ---------- 6. histogram yang dibelah ---------- */
  buat('belah', isi => {
    const X = v => 40 + (v - .5) * 5.8, Y = f => 168 - f * 8.4, s = bidang(isi, 200, 'Histogram waktu tempuh yang dipotong garis tegak'), k = kendali(isi), g = geser(k, 'Letak potongan', [.5, 50.5, .5, 30.5], v => desimal(v, 1) + ' menit', segar), angka = hasil(isi, ['Luas di kiri', 'Luas di kanan']), kata = kabar(isi);
    function segar(){
      const x = g.v, F = kurangDari(x), tengah = Math.abs(F - 25) <= .5; let o = '';
      FREK.forEach((f, i) => { const a = .5 + 10 * i, p = Math.max(0, Math.min(10, x - a)); o += `<rect x="${X(a)}" y="${Y(f)}" width="${r1(p * 5.8)}" height="${r1(f * 8.4)}" fill="${D}" fill-opacity=".85"/><rect x="${r1(X(a + p))}" y="${Y(f)}" width="${r1((10 - p) * 5.8)}" height="${r1(f * 8.4)}" fill="${J}" fill-opacity=".7"/><rect x="${X(a)}" y="${Y(f)}" width="58" height="${r1(f * 8.4)}" fill="none" stroke="var(--surface)" stroke-width="1.5"/>` + teks(X(a + 5), Y(f) - 6, f); });
      s.innerHTML = o + sumbu(34, 336, 168) + [0, 1, 2, 3, 4, 5].map(i => kecil(X(.5 + 10 * i), 186, desimal(.5 + 10 * i, 1))).join('') + `<path d="M${r1(X(x))} 8V176" stroke="var(--ink)" stroke-width="2.4"/>`;
      angka(desimal(2 * F, 0) + '%', desimal(100 - 2 * F, 0) + '%'); kata(tengah ? `Luasnya terbelah dua. Mediannya kira-kira <b>${desimal(x, 1)} menit</b>.` : F < 25 ? 'Bagian kiri masih kurang dari separuh.' : 'Bagian kiri sudah lebih dari separuh.', tengah ? 'ok' : ''); lapor(isi, {F});
    }
    segar();
  });
  misi('belah', {tengah: k => Math.abs(k.F - 25) <= .5, seperempat: k => Math.abs(k.F - 12.5) <= .5});

  /* ---------- 7. antrean yang dibagi empat ---------- */
  const ANTRE = [5, 7, 8, 8, 9, 10, 10, 11, 12, 13, 14, 27];   // lama antre 12 pelanggan (menit), angka contoh
  buat('antre', isi => {
    const s = bidang(isi, 158, 'Pelanggan berbaris menurut lama antrenya, dengan tiga batas kuartil'), k = kendali(isi), g = geser(k, 'Banyak pelanggan (n)', [7, 12, 1, 10], v => v + ' orang', segar), angka = hasil(isi, ['Kuartil bawah', 'Median', 'Kuartil atas']), kata = kabar(isi);
    function segar(){
      const n = g.v, L = ANTRE.slice(0, n), U = 28.4, X = i => 180 + (i - (n + 1) / 2) * U, Q = [1, 2, 3].map(q => letakQ(n, q)), W = [D, H, D]; let o = '';
      L.forEach((v, i) => { o += `<svg x="${r1(X(i + 1) - 18)}" y="38" width="36" height="64" viewBox="${36 * (i % 6)} 0 36 64"><image href="${GAMBAR}orang.webp" width="216" height="64"/></svg>` + teks(X(i + 1), 122, v); });
      Q.forEach((p, i) => { const x = p.length > 1 ? (X(p[0]) + X(p[1])) / 2 : X(p[0]); o += p.length > 1 ? `<path d="M${r1(x)} 30V130" stroke="${W[i]}" stroke-width="2.6" stroke-dasharray="6 4"/>` : `<rect x="${r1(x - 13)}" y="106" width="26" height="22" rx="7" fill="none" stroke="${W[i]}" stroke-width="2.6"/><path d="M${r1(x)} 36l-6 -9h12z" fill="${W[i]}"/>`; o += teks(x, 20, ['Q₁', 'Q₂', 'Q₃'][i], warna(W[i])); });
      s.innerHTML = o + kecil(180, 150, 'lama antre (menit), sudah diurutkan'); angka(...[1, 2, 3].map(q => desimal(kuartil(L, q), 1)));
      const t = n / 4; kata(`Kuartil bawah: ${n} : 4 = ${desimal(t)}. ${Number.isInteger(t) ? `Hasilnya bulat, jadi ambil tengah data ke-${t} dan ke-${t + 1}.` : `Tidak bulat, jadi dibulatkan ke atas: data ke-${Math.ceil(t)}.`}`); lapor(isi, {antara: Q.every(p => p.length > 1), tepat: Q.every(p => p.length === 1)});
    }
    segar();
  });
  misi('antre', {antara: k => k.antara, tepat: k => k.tepat});

  /* ---------- 8. box plot dan pencilan ---------- */
  buat('kotak', isi => {
    const X = v => 12 + v * 11, s = bidang(isi, 186, 'Dua belas data sebagai titik, dan box plot di bawahnya'), k = kendali(isi), g = geser(k, 'Pelanggan yang terlama', [14, 30, 1, 27], v => v + ' menit', segar), angka = hasil(isi, ['Q₁ sampai Q₃', 'Jangkauan antarkuartil', 'Batas atas']), kata = kabar(isi);
    function segar(){
      const L = [...ANTRE.slice(0, 11), g.v], [q1, q2, q3] = [1, 2, 3].map(q => kuartil(L, q)), I = q3 - q1, atas = q3 + 1.5 * I, luar = L[11] > atas, ujung = luar ? L[10] : L[11], n = {}, y = 122; let o = '';
      L.forEach(v => { n[v] = (n[v] || 0) + 1; o += bulat(X(v), 66 - (n[v] - 1) * 13, v > atas ? 'var(--bad)' : D, 5.5); });
      s.innerHTML = o + `<path d="M8 76H352" stroke="var(--line-2)"/><path d="M${r1(X(atas))} 28V152" stroke="var(--bad)" stroke-width="2" stroke-dasharray="5 4"/>` + teks(X(atas), 20, 'batas', warna('var(--bad)', 'font-size:13px')) + `<path d="M${X(5)} ${y}H${X(q1)}M${X(q3)} ${y}H${X(ujung)}M${X(5)} ${y - 9}v18M${X(ujung)} ${y - 9}v18" stroke="var(--ink)" stroke-width="2.2"/><rect x="${X(q1)}" y="${y - 19}" width="${r1((q3 - q1) * 11)}" height="38" rx="4" fill="${D}" fill-opacity=".25" stroke="${D}" stroke-width="2.4"/><path d="M${X(q2)} ${y - 19}v38" stroke="${H}" stroke-width="3.4"/>` + (luar ? bulat(X(L[11]), y, 'var(--bad)', 6.5) : '') + sumbu(8, 352, 160) + [0, 5, 10, 15, 20, 25, 30].map(v => kecil(X(v), 178, v)).join('');
      angka(`${desimal(q1, 1)} sampai ${desimal(q3, 1)}`, desimal(I, 1), desimal(atas)); kata(luar ? `${L[11]} menit melewati batas, jadi disebut <b>pencilan</b>. Garisnya berhenti di ${ujung}.` : `${L[11]} menit masih di dalam batas, jadi bukan pencilan.`, luar ? 'no' : 'ok'); lapor(isi, {x: L[11]});
    }
    segar();
  });
  misi('kotak', {belum: k => k.x === 19, sudah: k => k.x === 20});

  /* ---------- 9. persegi simpangan ---------- */
  buat('simpangan', isi => {
    const V = [5, 6, 6, 7], U = 26, X = v => 24 + v * U; let i = 0; const s = bidang(isi, 214, 'Empat data di garis bilangan. Dari rata-ratanya ditarik persegi ke setiap data.'), pilih = segmen(isi, 'Pilih data', ['Data 1', 'Data 2', 'Data 3', 'Data 4'], n => { i = n; g.v = V[i]; segar(); }), k = kendali(isi), g = geser(k, 'Nilai data itu', [0, 12, 1, 5], v => tulis(v), () => { V[i] = g.v; segar(); }), angka = hasil(isi, ['Rata-rata', 'Varian', 'Simpangan baku']);
    function segar(){
      const m = rata(V), v2 = rata(V.map(v => (v - m) ** 2)), sd = Math.sqrt(v2), n = {}, y = 176, Um = Math.min(U, 150 / Math.max(1, ...V.map(v => Math.abs(v - m)))); let o = '';
      V.forEach((v, j) => { const d = Math.abs(v - m) * U, t = Math.abs(v - m) * Um; if(d) o += `<rect x="${r1(v < m ? X(v) : X(m))}" y="${r1(y - t)}" width="${r1(d)}" height="${r1(t)}" fill="${j === i ? J : D}" fill-opacity=".16" stroke="${j === i ? J : D}" stroke-width="1.6"/>`; });
      V.forEach((v, j) => { n[v] = (n[v] || 0) + 1; o += bulat(X(v), y - (n[v] - 1) * 13, j === i ? J : D, 7); });
      s.innerHTML = o + `<path d="M${r1(X(m))} 12V${y + 6}" stroke="${H}" stroke-width="2.4" stroke-dasharray="6 4"/>` + sumbu(16, 344, y + 8) + [0, 2, 4, 6, 8, 10, 12].map(v => kecil(X(v), y + 27, v)).join('');
      angka(desimal(m), desimal(v2), desimal(sd)); lapor(isi, {m, sd});
    }
    pilih(0); segar();
  });
  misi('simpangan', {dua: k => Math.abs(k.sd - 2) < 1e-9, nol: k => k.sd === 0, lebar: k => k.m === 6 && k.sd > 4});

  /* ---------- 10. garis di antara titik-titik ---------- */
  const SUHU = [26, 27, 28, 29, 30, 31, 32, 33, 34], TEH = [22, 25, 30, 31, 38, 40, 47, 49, 55];   // angka contoh
  buat('pencar', isi => {
    const X = v => 44 + (v - 25) * 29, Y = f => 186 - (f - 10) * 2.8, s = bidang(isi, 220, 'Diagram pencar suhu dan banyak es teh yang terjual, dengan garis yang bisa diatur'), k = kendali(isi), m = geser(k, 'Kemiringan garis', [-2, 8, .5, 0], v => desimal(v, 1), segar), t = geser(k, 'Tinggi garis di 30 °C', [15, 60, 1, 45], v => v + ' gelas', segar), angka = hasil(isi, ['Jumlah jarak ke garis', 'Perkiraan di 35 °C']), kata = kabar(isi);
    function segar(){
      const f = x => t.v + m.v * (x - 30), e = SUHU.reduce((a, x, i) => a + Math.abs(TEH[i] - f(x)), 0), pas = e <= 12; let o = '';
      for(let v = 10; v <= 70; v += 10) o += `<path d="M44 ${Y(v)}H346" stroke="var(--line-2)"/>` + kecil(38, Y(v) + 4.5, v, 'end'); o += sumbu(44, 348, 186) + [26, 28, 30, 32, 34].map(v => kecil(X(v), 204, v)).join('') + kecil(52, 12, 'gelas', 'start') + kecil(346, 178, 'suhu (°C)', 'end');
      s.innerHTML = o + SUHU.map((x, i) => `<path d="M${X(x)} ${r1(Y(TEH[i]))}V${r1(Y(f(x)))}" stroke="${J}" stroke-width="2"/>`).join('') + `<svg x="44" y="6" width="302" height="180" viewBox="44 6 302 180"><path d="M${X(25)} ${r1(Y(f(25)))}L${X(35.4)} ${r1(Y(f(35.4)))}" stroke="${pas ? H : 'var(--ink)'}" stroke-width="3"/></svg>` + SUHU.map((x, i) => bulat(X(x), Y(TEH[i]), D, 6)).join('');
      angka(desimal(e, 1), desimal(f(35), 0) + ' gelas'); kata(pas ? 'Garis ini sudah mewakili titik-titiknya.' : 'Pendekkan garis jingganya. Titik di atas dan di bawah garis sebaiknya seimbang.', pas ? 'ok' : ''); lapor(isi, {e, p: f(35), pas});
    }
    segar();
  });
  misi('pencar', {pas: k => k.pas, ramal: k => k.pas && k.p >= 56 && k.p <= 60});

  buat('korelasi', isi => {
    // 40 titik tetap; hanya kuat dan arah hubungannya yang berubah
    let b = 7; const acak = () => { b = (b * 16807) % 2147483647; return b / 2147483647; }, normal = () => Math.sqrt(-2 * Math.log(acak())) * Math.cos(2 * Math.PI * acak()), P = Array.from({length: 40}, () => [normal(), normal()]), s = bidang(isi, 208, 'Empat puluh titik yang polanya berubah menurut kuat dan arah hubungannya'), k = kendali(isi), g = geser(k, 'Hubungan', [-1, 1, .1, .6], v => desimal(v, 1), segar), kata = kabar(isi);
    function segar(){
      const r = +g.v.toFixed(1), a = Math.abs(r); s.innerHTML = `<rect x="60" y="6" width="240" height="192" rx="8" fill="var(--surface-2)"/><path d="M72 186H292M72 186V14" stroke="var(--ink)" stroke-width="1.8"/>` + P.map(([x, e]) => { const y = r * x + Math.sqrt(1 - r * r) * e; return bulat(Math.max(78, Math.min(290, 182 + x * 42)), Math.max(14, Math.min(180, 98 - y * 34)), D, 5); }).join('');
      kata(!r ? '<b>Tidak ada korelasi.</b> Titiknya menyebar tanpa arah.' : `Korelasi <b>${r > 0 ? 'positif' : 'negatif'} ${a >= .8 ? 'kuat' : a >= .4 ? 'sedang' : 'lemah'}</b>: kalau x naik, y cenderung ${r > 0 ? 'naik' : 'turun'}.`); lapor(isi, {r});
    }
    segar();
  });
  misi('korelasi', {negatif: k => k.r <= -.8, nol: k => k.r === 0});

  /* ---------- 11. satu gaji yang sangat besar ---------- */
  buat('gaji', isi => {
    const G = [4, 4, 5, 5, 5, 6, 6, 7], X = v => 14 + v * 5.6, s = bidang(isi, 148, 'Gaji sembilan orang di garis bilangan, dengan tanda rata-rata dan median'), k = kendali(isi), g = geser(k, 'Gaji direktur', [7, 57, 1, 30], v => 'Rp' + v + ' juta', segar), angka = hasil(isi, ['Rata-rata', 'Median', 'Yang gajinya di atas rata-rata']);
    function segar(){
      const L = [...G, g.v], m = rata(L), q = urut(L)[4], n = {}; let o = '';
      L.forEach((v, i) => { n[v] = (n[v] || 0) + 1; o += bulat(X(v), 92 - (n[v] - 1) * 12, i === 8 ? J : D, 5.5); });
      s.innerHTML = o + sumbu(8, 350, 102) + [0, 10, 20, 30, 40, 50, 60].map(v => kecil(X(v), 120, v)).join('') + kecil(350, 138, 'gaji (juta rupiah)', 'end') + `<path d="M${r1(X(q))} 44V102" stroke="${H}" stroke-width="2.4"/><path d="M${r1(X(m))} 22V102" stroke="var(--bad)" stroke-width="2.4" stroke-dasharray="5 4"/>` + teks(X(q) - 4, 38, 'median', warna(H, 'font-size:13px;text-anchor:middle')) + teks(X(m) + 6, 18, 'rata-rata', warna('var(--bad)', 'font-size:13px;text-anchor:start'));
      angka('Rp' + desimal(m, 1) + ' juta', 'Rp' + q + ' juta', L.filter(v => v > m).length + ' dari 9 orang'); lapor(isi, {m, q});
    }
    segar();
  });
  misi('gaji', {enam: k => k.m === 6, dua: k => k.m === 2 * k.q});
})();
