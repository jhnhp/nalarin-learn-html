/* Alat bab Persamaan dan Pertidaksamaan Linear: pilah, neraca, bungkus, baki, tinggi, garis, cermin, celengan, perahu.
   Bendanya render Blender, adegannya di contoh/blender/adegan_kelas8.py. Angka, tanda, dan garisnya digambar kode. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  const halus = u => u * u * (3 - 2 * u), angka = n => tulis(n, Number.isInteger(n) ? 0 : Number.isInteger(+(n * 10).toFixed(6)) ? 1 : 2);
  const utuh = t => String(t).replace(/ /g, '&nbsp;');   // rumus pendek tidak terpotong di ujung baris
  const TANDA = ['&lt;', '≤', '&gt;', '≥'], UJI = [(x, b) => x < b, (x, b) => x <= b, (x, b) => x > b, (x, b) => x >= b];

  /* ---------- 1. benar, salah, atau tergantung isinya ---------- */
  buat('pilah', isi => {
    const SOAL = [['7 + 5 = 12', 0, 'Setelah dihitung, hasilnya memang 12.'], ['x + 4 = 9', 2, '', x => `${x} + 4 = 9`, x => x + 4 === 9], ['Semua bilangan prima ganjil', 1, 'Bilangan 2 juga prima, padahal genap.'], ['Bilangan n lebih dari 10', 2, '', n => `Bilangan ${n} lebih dari 10`, n => n > 10], ['3 × 6 = 20', 1, 'Hasilnya 18, bukan 20.'], ['Setiap segitiga punya tiga sisi', 0, 'Berlaku untuk semua segitiga.']];
    let i = 0, pilih = -1; const sudah = new Set(), papan = el('<div class="kabar" style="margin-top:0;text-align:center;padding:22px 12px"></div>'); isi.appendChild(papan);
    const ruang = el('<div style="margin-top:14px"></div>'); isi.appendChild(ruang); const tandai = segmen(ruang, 'Nilai kalimat ini', ['Benar', 'Salah', 'Tergantung'], j => { pilih = j; segar(); });
    const k = kendali(isi), g = geser(k, 'Ganti hurufnya dengan', [0, 15, 1, 0], v => v, () => segar()), kata = kabar(isi), [lagi] = deret(isi, ['Kalimat berikutnya'], () => { i = (i + 1) % SOAL.length; pilih = -1; g.v = 0; tandai(-1); segar(); });
    const segar = () => { const [t, j, alasan, isian, uji] = SOAL[i], tepat = pilih === j, buka = tepat && j === 2, v = g.v, ya = buka && uji(v); if(tepat) sudah.add(i); k.style.display = buka ? '' : 'none'; lagi.disabled = !tepat;
      papan.innerHTML = `<span class="muted" style="font-size:14px">Kalimat ${i + 1} dari ${SOAL.length}</span><br><b style="font-size:22px">${buka ? isian(v) : t}</b>`;
      kata(pilih < 0 ? 'Bisakah kamu memastikan benar atau salahnya?' : buka ? `Setelah hurufnya diganti ${v}, kalimatnya menjadi <b>${ya ? 'benar' : 'salah'}</b>. Coba bilangan lain.` : tepat ? `<b>Tepat.</b> ${alasan}` : j === 2 ? 'Nilai hurufnya belum diketahui. Apakah kalimatnya sudah bisa dipastikan?' : pilih === 2 ? 'Tidak ada yang belum diketahui di kalimat ini. Nilainya bisa dipastikan.' : 'Periksa lagi. Coba hitung atau cari satu contoh yang membantahnya.', pilih < 0 ? '' : buka ? (ya ? 'ok' : '') : tepat ? 'ok' : 'no'); lapor(isi, {semua: sudah.size === SOAL.length, isi: i === 1 && ya}); };
    tandai(-1); segar();
  });
  misi('pilah', {isi: k => k.isi, semua: k => k.semua});

  /* ---------- 2. timbangan: kantong seberat x bola ---------- */
  buat('neraca', isi => {
    const SOAL = [[2, 3, 0, 11, 4], [3, 2, 1, 12, 5], [1, 8, 3, 2, 3]], suku = (k, b) => [k ? (k === 1 ? '' : k) + 'x' : '', b || !k ? b : ''].filter(t => t !== '').join(' + '); let n = 0, x, a, sisi = 0, miring, sudut = 0, henti = () => {}, pesan = '';
    const tSoal = segmen(isi, 'Pilih timbangan', ['Timbangan 1', '2', '3'], i => mulai(i)), s = bidang(isi, 250, 'Timbangan dengan kantong biru dan bola jingga di kedua piringnya'); s.style.marginTop = '10px';
    const ruang = el('<div style="margin-top:12px"></div>'); isi.appendChild(ruang); const tSisi = segmen(ruang, 'Kerjakan di piring mana', ['Kedua piring', 'Kiri saja', 'Kanan saja'], i => { sisi = i; });
    const berat = () => a[0] * x + a[1] - a[2] * x - a[3], [ambil, tambah, kantong, bagi, ulang] = deret(isi, ['Ambil 1 bola', 'Tambah 1 bola', 'Ambil 1 kantong', 'Bagi dua', 'Ulangi'], i => kerja(i)), kata = kabar(isi);
    const tumpuk = (cx, cy, k, b) => { let o = ''; for(let i = 0; i < k; i++) o += potong('neraca', 360, 240, 295, 96.4, 30, 36, cx - 15 + (i - (k - 1) / 2) * 31, cy - 40, 30); for(let r = Math.ceil(b / 6) - 1; r >= 0; r--){ const m = Math.min(6, b - 6 * r); for(let i = 0; i < m; i++) o += potong('neraca', 360, 240, 301, 170, 18, 17.4, cx - 9 + (i - (m - 1) / 2) * 16.6, cy - 9 - r * 9.5, 18); } return o; };
    const gambar = () => { const r = sudut * Math.PI / 180, X = 110 * Math.cos(r), Y = 110 * Math.sin(r), d = berat(), ruas = [[180 - X, 40 - Y, a[0], a[1]], [180 + X, 40 + Y, a[2], a[3]]];
      s.innerHTML = potong('neraca', 360, 240, 18, 52, 84, 178.4, 138, 36, 84) + `<g transform="rotate(${sudut.toFixed(2)} 180 40)">${potong('neraca', 360, 240, 65, 17, 230, 18, 65, 30.9, 230)}</g>` + ruas.map(([u, v, k, b]) => potong('neraca', 360, 240, 139, 94.6, 122, 118, u - 61, v - 3.9, 122) + tumpuk(u, v + 107, k, b)).join('') + teks(70, 240, suku(a[0], a[1]), 'style="font-size:19px"') + teks(180, 240, d ? (d > 0 ? '&gt;' : '&lt;') : '=', `style="font-size:22px;font-weight:800;fill:${d ? 'var(--w-j)' : 'var(--w-s)'}"`) + teks(290, 240, suku(a[2], a[3]), 'style="font-size:19px"'); };
    const segar = (langsung) => { henti(); const d = berat(), tuju = Math.max(-9, Math.min(9, -d * 1.7)), dari = sudut; if(d) miring = true; if(langsung || dari === tuju){ sudut = tuju; gambar(); } else henti = gerakkan(.5, w => { sudut = dari + (tuju - dari) * halus(w / .5); gambar(); });
      const satu = !d && ((a[0] === 1 && !a[1] && !a[2]) || (a[2] === 1 && !a[3] && !a[0])), [k, b, l, c] = SOAL[n], ruas = (k, b) => { const h = suku(k, b).replace('x', k > 1 ? ' × ' + x : x); return utuh(/[+×]/.test(h) ? `${h} = ${k * x + b}` : h); };
      kata(satu ? `<b>${utuh(`x = ${x}`)}.</b> Satu kantong seberat ${x} bola. Periksa timbangan awalnya: kiri ${ruas(k, b)}, kanan ${ruas(l, c)}. Cocok.` : d ? `${d > 0 ? 'Kiri' : 'Kanan'} lebih berat. ${pesan || 'Kerjakan hal yang sama di piring satunya.'}` : pesan || 'Seimbang. Semua bola sama berat, dan semua kantong sama berat.', satu ? 'ok' : d ? 'no' : ''); pesan = ''; lapor(isi, {satu, imbang: miring && !d}); };
    const kerja = i => { if(i === 4) return mulai(n); const kena = sisi === 0 ? [0, 2] : [sisi === 1 ? 0 : 2], nama = sisi === 0 ? 'kedua piring' : sisi === 1 ? 'piring kiri' : 'piring kanan';
      if(i === 0){ if(kena.some(j => !a[j + 1])) pesan = `Tidak ada bola yang bisa diambil dari ${nama}.`; else { kena.forEach(j => a[j + 1]--); if(!berat()) pesan = `Satu bola diambil dari ${nama}. Masih seimbang.`; } }
      if(i === 1){ if(kena.some(j => a[j + 1] >= 12)) pesan = 'Piringnya sudah penuh.'; else { kena.forEach(j => a[j + 1]++); if(!berat()) pesan = `Satu bola ditambahkan ke ${nama}. Masih seimbang.`; } }
      if(i === 2){ if(kena.some(j => !a[j])) pesan = `Tidak ada kantong yang bisa diambil dari ${nama}.`; else { kena.forEach(j => a[j]--); if(!berat()) pesan = `Satu kantong diambil dari ${nama}. Masih seimbang.`; } }
      if(i === 3){ if(sisi) pesan = 'Pilih "Kedua piring" dulu, lalu bagi dua.'; else if(a.some(v => v % 2)) pesan = 'Belum bisa dibagi dua sama banyak. Ada isi piring yang jumlahnya ganjil.'; else { a = a.map(v => v / 2); pesan = 'Isi kedua piring dibagi dua. Masih seimbang.'; } }
      segar(); };
    const mulai = i => { n = i; [a, x] = [SOAL[i].slice(0, 4), SOAL[i][4]]; miring = false; sisi = 0; tSoal(i); tSisi(0); segar(true); }; mulai(0);
  });
  misi('neraca', {imbang: k => k.imbang, satu: k => k.satu});

  /* ---------- 3. membuka persamaan dari bungkus terluar ---------- */
  buat('bungkus', isi => {
    const SOAL = [
      {x: 5, dalam: ['3x', '× 3', 15], luar: ['3x + 4', '+ 4', 19], tombol: ['Tambah 4', 'Kurangi 4', 'Kali 3', 'Bagi 3'], buka: [1, 3], kurang: 'Boleh, tetapi angka 4 ikut dibagi 3 dan muncul pecahan. Lebih mudah buka kotak terluar dulu, yaitu + 4.', cek: '3 × 5 + 4 = 19'},
      {x: 6, dalam: ['5x', '× 5', 30], luar: ['5x − 6', '− 6', 24], tombol: ['Tambah 6', 'Kurangi 6', 'Kali 5', 'Bagi 5'], buka: [0, 3], kurang: 'Boleh, tetapi angka 6 ikut dibagi 5 dan muncul pecahan. Lebih mudah buka kotak terluar dulu, yaitu − 6.', cek: '5 × 6 − 6 = 24'},
      {x: 14, dalam: ['x/2', ': 2', 7], luar: ['x/2 + 3', '+ 3', 10], tombol: ['Tambah 3', 'Kurangi 3', 'Kali 2', 'Bagi 2'], buka: [1, 2], kurang: 'Boleh, tetapi angka 3 juga harus dikali 2 menjadi 6. Lebih mudah buka kotak terluar dulu, yaitu + 3.', cek: '14 : 2 + 3 = 10'}];
    let n = 0, tahap = 0, buka = 1, henti = () => {}, salah = ''; const selesai = new Set(), tandai = segmen(isi, 'Pilih persamaan', ['Kado 1', '2', '3'], i => mulai(i)), s = bidang(isi, 196, 'Persamaan digambarkan sebagai kotak di dalam kotak. Di kanan ada papan berisi nilainya.'); s.style.marginTop = '12px';
    const tombol = deret(isi, SOAL[0].tombol, i => kerja(i)); tombol[0].parentElement.style.cssText = 'display:grid;grid-template-columns:1fr 1fr'; const kata = kabar(isi), label = (x, y, t) => `<rect x="${x}" y="${y}" width="${22 + 8 * t.length}" height="26" rx="13" fill="var(--surface)" stroke="var(--ink)" stroke-width="1.6"/>` + teks(x + 11 + 4 * t.length, y + 18, t, 'style="font-weight:800"');
    const gambar = () => { const o = SOAL[n], L = 1 - buka, kotak = (j, isian) => { const lepas = tahap === j + 1; return tahap > j + 1 || (lepas && buka >= 1) ? '' : `<g opacity="${lepas ? L.toFixed(2) : 1}" transform="translate(${lepas ? (-46 * buka).toFixed(1) : 0} ${lepas ? (-10 * buka).toFixed(1) : 0})">${isian}</g>`; }, nilai = [o.luar[2], o.dalam[2], o.x][tahap], ruas = [o.luar[0], o.dalam[0], 'x'][tahap];
      s.innerHTML = kotak(0, potong('bungkus', 360, 320, 9, 13, 172, 147, 15, 9, 172) + label(8, 4, o.luar[1])) + kotak(1, potong('bungkus', 360, 320, 219, 41, 122, 104, 40, 45, 122) + label(32, 50, o.dalam[1])) + potong('bungkus', 360, 320, 36, 231, 68, 67, 67, 75, 68) + teks(101, 124, 'x', 'style="font-size:26px;font-weight:800;fill:#2a1a08"') + teks(212, 104, '=', 'style="font-size:28px;font-weight:800"') + potong('bungkus', 360, 320, 162, 223, 96, 72, 240, 59, 96) + teks(288, 105, nilai, 'style="font-size:28px;font-weight:800;fill:#2a1a08"') + teks(180, 186, `${ruas} = ${nilai}`, 'style="font-size:20px;font-weight:800"'); };
    const segar = () => { gambar(); const o = SOAL[n]; tombol.forEach((b, i) => { b.textContent = o.tombol[i]; b.disabled = tahap === 2; }); const t = o.tombol, [p, q] = o.buka;
      kata(salah || (tahap === 0 ? 'Kotak mana yang terluar? Buka dengan lawan hitungannya, di kedua ruas.' : tahap === 1 ? `${t[p]} di kedua ruas: ${utuh(`${o.dalam[0]} = ${o.dalam[2]}`)}. Sekarang buka kotak ${o.dalam[1]}.` : `${t[q]} di kedua ruas: <b>${utuh(`x = ${o.x}`)}</b>. Periksa: ${utuh(o.cek)}.`), salah ? 'no' : tahap === 2 ? 'ok' : ''); salah = ''; lapor(isi, {satu: tahap === 2, semua: selesai.size === SOAL.length}); };
    const kerja = i => { const o = SOAL[n]; henti(); buka = 1; if(i === o.buka[tahap]){ tahap++; if(tahap === 2) selesai.add(n); buka = 0; segar(); henti = gerakkan(.6, w => { buka = halus(w / .6); gambar(); }); return; }
      salah = tahap === 0 ? (i === o.buka[1] ? o.kurang : `Kotaknya malah bertambah. Pakai lawan dari ${o.luar[1]}.`) : `Belum tepat. Kotak yang tersisa adalah ${o.dalam[1]}, jadi pakai lawannya.`; segar(); };
    const mulai = i => { henti(); n = i; tahap = 0; buka = 1; tandai(i); segar(); }; mulai(0);
  });
  misi('bungkus', {satu: k => k.satu, semua: k => k.semua});

  /* ---------- 4. baki yang isinya sama: a(x + 2) = ax + 2a ---------- */
  buat('baki', isi => {
    let cara = 0, geserKe = 0, henti = () => {}, pernah = false; const tandai = segmen(isi, 'Cara menghitung', ['Per baki', 'Dikumpulkan'], i => { cara = i; if(i) pernah = true; const dari = geserKe; henti(); segar(true); henti = gerakkan(.7, w => { geserKe = dari + (i - dari) * halus(w / .7); gambar(); }); }), s = bidang(isi, 178, 'Beberapa baki. Setiap baki berisi satu kotak bekal dan dua apel.'); s.style.marginTop = '10px';
    const k = kendali(isi), gn = geser(k, 'Banyak baki', [2, 4, 1, 2], v => v, () => segar()), gx = geser(k, 'Isi tiap kotak (x)', [0, 10, 1, 3], v => v + ' apel', () => segar()), kata = kabar(isi);
    const kotak = (x, y) => potong('baki', 360, 90, 161, 24, 38, 33.4, x - 19, y - 27.3, 38) + teks(x, y + 3, 'x', 'style="font-size:16px;font-weight:800;fill:#fff"'), apel = (x, y) => potong('baki', 360, 90, 279.4, 32, 21, 22, x - 10.6, y - 19.3, 21);
    const gambar = () => { const n = gn.v, x = gx.v, t = geserKe, z = Math.min(1.5, 4.02 / n), cx = i => 180 + (i - (n - 1) / 2) * 87, Y = 62, X = u => 180 + (u - 180) * z, yL = 62 + 40 * z, kiri = 180 - (65 * n + 30) / 2, xK = kiri + 20.5 * n, xA = kiri + 41 * n + 30 + 12 * n, antara = (p, q) => p + (q - p) * t; let baki = '', benda = [];
      for(let i = 0; i < n; i++){ if(t < 1) baki += potong('baki', 360, 90, 18, 36.7, 84, 28.6, cx(i) - 42, Y - 14.6, 84, `opacity="${(1 - t).toFixed(2)}"`); benda.push([antara(cx(i) - 19, xK + (i - (n - 1) / 2) * 41), antara(Y, Y + 2), kotak]); for(const j of [0, 1]) benda.push([antara(cx(i) + 13 + 13 * j, xA + (i - (n - 1) / 2) * 24), antara(Y - 4 + 9 * j, Y - 8 + 17 * j), apel]); }
      benda.sort((p, q) => p[1] - q[1]); s.innerHTML = `<g transform="translate(180 62) scale(${z.toFixed(3)}) translate(-180 -62)">${baki}${benda.map(([u, v, f]) => f(u, v)).join('')}</g>` + (t < .5 ? Array.from({length: n}, (_, i) => teks(X(cx(i)).toFixed(1), yL, 'x + 2', 'style="fill:var(--muted)"')).join('') + teks(180, 162, `${n}(x + 2)`, 'style="font-size:22px;font-weight:800"') : teks(X(xK).toFixed(1), yL, `${n} kotak`, 'style="fill:var(--muted)"') + teks(X(xA).toFixed(1), yL, `${2 * n} apel lepas`, 'style="fill:var(--muted)"') + teks(180, 162, `${n}x + ${2 * n}`, 'style="font-size:22px;font-weight:800"')); };
    const segar = diam => { if(!diam) gambar(); const n = gn.v, x = gx.v, j = n * (x + 2); kata(cara ? `${utuh(`${n} × ${x} = ${n * x}`)} apel di dalam kotak, ditambah ${utuh(`${n} × 2 = ${2 * n}`)} apel lepas. Seluruhnya <b>${utuh(`${j} apel`)}</b>.` : `Tiap baki berisi ${utuh(`${x} + 2 = ${x + 2}`)} apel. Seluruhnya ${utuh(`${n} × ${x + 2} =`)}&nbsp;<b>${utuh(`${j} apel`)}</b>.`); lapor(isi, {kumpul: pernah && cara === 1, pas: n === 3 && x === 5}); };
    tandai(0); segar();
  });
  misi('baki', {kumpul: k => k.kumpul, pas: k => k.pas});

  /* ---------- 5. aturan tinggi badan: batasnya ikut atau tidak? ---------- */
  buat('tinggi', isi => {
    const NAMA = ['Kurang dari', 'Paling banyak', 'Lebih dari', 'Paling sedikit']; let a = 3; const s = bidang(isi, 284, 'Seorang anak berdiri di dekat papan pengukur tinggi. Batas aturannya 120 cm.'), k = kendali(isi), g = geser(k, 'Tinggi anak', [100, 140, 1, 112], v => v + ' cm', () => segar()), ruang = el('<div style="margin-top:14px"></div>'); isi.appendChild(ruang);
    const tandai = segmen(ruang, 'Aturan, batasnya 120 cm', [3, 2, 1, 0].map(i => NAMA[i]), i => { a = 3 - i; segar(); }), kata = kabar(isi), U = 1.74, Y0 = 270, Y = v => Y0 - v * U, L = 24.8 * 150 * U / 200.8;
    const segar = () => { const t = g.v, ya = UJI[a](t, 120), h = t * U, atas = a > 1, w = h * 16 / 58.4, ikut = a % 2, X = 146 + L; let o = `<rect x="0" y="${Y0 - 1}" width="360" height="14" rx="4" fill="var(--w-s)" fill-opacity=".22"/>` + potong('papan-ukur', 30, 210, 2.6, 4.6, 24.8, 200.8, 146, Y(150), L);
      for(let v = 100; v <= 140; v += 10) o += `<path d="M${(X - 15).toFixed(1)} ${Y(v)}h13" stroke="#4a2f10" stroke-width="2"/>` + teks((X + 5).toFixed(1), Y(v) + 5, v, `style="text-anchor:start;font-size:14px;${v === 120 ? 'font-weight:800' : 'fill:var(--muted)'}"`);
      // daerah yang diizinkan, digambar seperti garis bilangan tegak
      const u = atas ? Y(150) + 4 : Y(92); o += `<path d="M228 ${Y(120)}V${u}" stroke="var(--w-s)" stroke-width="7" stroke-linecap="round"/><path d="M228 ${u + (atas ? -9 : 9)}l-9 ${atas ? 14 : -14}h18z" fill="var(--w-s)"/><circle cx="228" cy="${Y(120)}" r="8" fill="${ikut ? 'var(--w-s)' : 'var(--surface)'}" stroke="var(--w-s)" stroke-width="3.4"/>` + teks(300, Y(120) - 24, `${NAMA[a].toLowerCase()} 120`, 'style="font-size:14px;fill:var(--muted)"') + teks(300, Y(120) + 3, `t ${TANDA[a]} 120`, 'style="font-size:22px;font-weight:800;fill:var(--w-s)"') + teks(300, Y(120) + 26, ikut ? '120 ikut' : '120 tidak ikut', 'style="font-size:14px;fill:var(--muted)"');
      o += potong('anak', 30, 60, 7.4, .6, 16, 58.4, 86 - w / 2, Y0 - h, w) + `<path d="M56 ${Y(t)}H146" stroke="${ya ? 'var(--ok)' : 'var(--bad)'}" stroke-width="2.4" stroke-dasharray="6 5"/>` + teks(30, Y(t) + 6, t, `style="font-size:18px;font-weight:800;fill:${ya ? 'var(--ok)' : 'var(--bad)'}"`);
      s.innerHTML = o; kata(`${t} ${TANDA[a]} 120 <b>${ya ? 'benar' : 'salah'}</b>. Anak ini ${ya ? 'memenuhi' : 'tidak memenuhi'} aturan.${t === 120 ? (ya ? ' Tingginya tepat di batas, dan batasnya ikut.' : ' Tingginya tepat di batas, tetapi batasnya tidak ikut.') : ''}`, ya ? 'ok' : 'no'); lapor(isi, {ikut: t === 120 && ya, tolak: t === 120 && !ya}); };
    tandai(0); segar();
  });
  misi('tinggi', {ikut: k => k.ikut, tolak: k => k.tolak});

  /* ---------- 6. himpunan penyelesaian di garis bilangan ---------- */
  buat('garis', isi => {
    let t = 2, d = 0; const X = v => 180 + v * 25, s = bidang(isi, 92, 'Garis bilangan dari -6 sampai 6 dengan himpunan penyelesaian'), r1 = el('<div style="margin-top:10px"></div>'); isi.appendChild(r1);
    const tT = segmen(r1, 'Tanda', TANDA.map(x => 'x ' + x), i => { t = i; segar(); }), r2 = el('<div style="margin-top:8px"></div>'); isi.appendChild(r2); const tD = segmen(r2, 'x anggota himpunan', ['Real', 'Bulat', 'Asli'], i => { d = i; segar(); }), k = kendali(isi), gb = geser(k, 'Batas', [-5, 5, 1, -1], v => tulis(v), () => segar()), gu = geser(k, 'Uji bilangan', [-6, 6, .5, 3], v => tulis(v, Number.isInteger(v) ? 0 : 1), () => segar()), kata = kabar(isi);
    const segar = () => { const b = gb.v, u = gu.v, kanan = t > 1, ikut = t % 2, Y = 52, ujung = kanan ? 346 : 14; let o = '';
      if(!d) o += `<path d="M${X(b)} ${Y}H${ujung + (kanan ? -8 : 8)}" stroke="var(--w-d)" stroke-width="9" stroke-opacity=".5" stroke-linecap="round"/>`; o += `<path d="M10 ${Y}H350M18 ${Y - 6}l-9 6 9 6M342 ${Y - 6}l9 6-9 6" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`;
      for(let v = -6; v <= 6; v++) o += `<path d="M${X(v)} ${Y - 6}v12" stroke="var(--ink)" stroke-width="1.6"/>` + teks(X(v), Y + 27, tulis(v), 'style="font-size:14px;font-weight:600"');
      const masuk = v => UJI[t](v, b) && (!d || (Number.isInteger(v) && (d < 2 || v > 0))), D = []; if(d) for(let v = -6; v <= 6; v++) if(masuk(v)){ D.push(v); o += `<circle cx="${X(v)}" cy="${Y}" r="7.5" fill="var(--w-d)"/>`; }
      if(!d) o += `<circle cx="${X(b)}" cy="${Y}" r="8" fill="${ikut ? 'var(--w-d)' : 'var(--surface)'}" stroke="var(--w-d)" stroke-width="3.4"/>`; const ya = masuk(u); o += `<path d="M${X(u)} ${Y - 14}l-8 -13h16z" fill="${ya ? 'var(--ok)' : 'var(--bad)'}"/>` + teks(X(u), 18, tulis(u, Number.isInteger(u) ? 0 : 1), `style="font-weight:800;fill:${ya ? 'var(--ok)' : 'var(--bad)'}"`); s.innerHTML = o;
      const lanjutKanan = kanan, lanjutKiri = !kanan && d === 1, hp = !d ? `{x | x ${TANDA[t]} ${tulis(b)}, x bilangan real}` : `{${[...(lanjutKiri ? ['…'] : []), ...D.map(v => tulis(v)), ...(lanjutKanan ? ['…'] : [])].join(', ')}}`, bukan = d && !Number.isInteger(u) ? 'bukan bilangan bulat' : d === 2 && u <= 0 ? 'bukan bilangan asli' : '', a = tulis(u, Number.isInteger(u) ? 0 : 1);
      kata(`Himpunan penyelesaiannya <b>${hp === '{}' ? 'kosong, { }' : hp}</b>. ${bukan ? `${a} ${bukan}, jadi tidak ikut.` : `${a} ${TANDA[t]} ${tulis(b)} ${UJI[t](u, b) ? 'benar' : 'salah'}, jadi ${a} ${ya ? 'ikut' : 'tidak ikut'}.`}`); lapor(isi, {tiga: d === 2 && D.join() === '1,2,3' && !kanan, kiri: !d && t === 1 && b === -3}); };
    tT(2); tD(0); segar();
  });
  misi('garis', {kiri: k => k.kiri, tiga: k => k.tiga});

  /* ---------- 7. dikali bilangan negatif, letaknya bertukar ---------- */
  buat('cermin', isi => {
    const X = v => 180 + 11 * v, s = bidang(isi, 196, 'Dua bilangan di garis atas dihubungkan ke hasil kalinya di garis bawah'), k = kendali(isi), ga = geser(k, 'Titik jingga', [-5, 5, 1, 2], v => tulis(v), () => segar()), gb = geser(k, 'Titik biru', [-5, 5, 1, 5], v => tulis(v), () => segar()), gk = geser(k, 'Kalikan dengan', [-3, 3, 1, 2], v => tulis(v), () => segar()), kata = kabar(isi);
    const sumbu = y => `<path d="M8 ${y}H352" stroke="var(--ink)" stroke-width="2" stroke-linecap="round"/>` + [-15, -10, -5, 0, 5, 10, 15].map(v => `<path d="M${X(v)} ${y - 5}v10" stroke="var(--ink)" stroke-width="1.6"/>`).join('');
    const segar = () => { const a = ga.v, b = gb.v, m = gk.v, c = a * m, e = b * m, sama = a === b, bd = (p, q) => p < q ? '&lt;' : p > q ? '&gt;' : '=', f = v => v < 0 ? `(${tulis(v)})` : tulis(v), titik = (v, y, w, atas, geserX = 0) => `<circle cx="${X(v)}" cy="${y}" r="8" fill="${w}" stroke="var(--surface)" stroke-width="2"/>` + teks(X(v) + geserX, atas ? y - 16 : y + 26, tulis(v), `style="font-size:17px;font-weight:800;fill:${w}"`), dekat = (p, q) => Math.abs(p - q) === 1 ? 7 * Math.sign(p - q) : 0;
      s.innerHTML = sumbu(48) + sumbu(146) + `<path d="M${X(a)} 48L${X(c)} 146" stroke="var(--w-j)" stroke-width="3"/><path d="M${X(b)} 48L${X(e)} 146" stroke="var(--w-d)" stroke-width="3"/>` + [-15, -10, -5, 0, 5, 10, 15].map(v => teks(X(v), 101, tulis(v), 'style="font-size:13px;fill:var(--muted);font-weight:600;paint-order:stroke;stroke:var(--surface);stroke-width:5px;stroke-linejoin:round"')).join('') + (sama ? titik(a, 48, 'var(--w-d)', 1) + titik(c, 146, 'var(--w-d)', 0) : titik(a, 48, 'var(--w-j)', 1, dekat(a, b)) + titik(b, 48, 'var(--w-d)', 1, dekat(b, a)) + (m ? titik(c, 146, 'var(--w-j)', 0, dekat(c, e)) + titik(e, 146, 'var(--w-d)', 0, dekat(e, c)) : titik(0, 146, 'var(--w-d)', 0)));
      kata(sama ? 'Kedua titiknya sama. Pilih dua bilangan yang berbeda.' : `Awalnya ${utuh(`${tulis(a)} ${bd(a, b)} ${tulis(b)}`)}. Dikali ${f(m)} menjadi ${utuh(`${tulis(c)} ${bd(c, e)} ${tulis(e)}`)}. <b>${m < 0 ? 'Tandanya berbalik.' : m ? 'Tandanya tetap.' : 'Keduanya menjadi 0, jadi perbandingannya hilang.'}</b>`, !sama && m < 0 ? 'ok' : ''); lapor(isi, {balik: !sama && m < 0, nol: !sama && !m, negatif: !sama && a < 0 && b < 0 && m < 0}); };
    segar();
  });
  misi('cermin', {balik: k => k.balik, negatif: k => k.negatif, nol: k => k.nol});

  /* ---------- 8. tabungan yang bertambah tetap ---------- */
  buat('celengan', isi => {
    const T = 200, R = 5, Y0 = 166, P = 3.881 * .8, s = bidang(isi, 208, 'Tumpukan koin tiap minggu, dengan garis target 200 ribu rupiah'), k = kendali(isi), ga = geser(k, 'Uang awal', [0, 100, 10, 20], v => v + ' ribu', () => segar()), gw = geser(k, 'Tabungan tiap minggu', [5, 25, 5, 10], v => v + ' ribu', () => segar()), kata = kabar(isi);
    // tumpukan n koin: badannya dipotong dari bawah lembar (lembarnya 40 koin), lalu permukaan atasnya dipasang
    const badan = (x, dasar, n) => { const w = 24 * .8, h = n * 3.881; return potong('koin', 26, 174, 1, 164.6 - h, 24, h + 3, x - w / 2, dasar - 2.4 - h * .8, w); };
    const tumpuk = (x, n) => !n ? '' : badan(x, Y0, Math.min(n, 40)) + (n > 40 ? badan(x, Y0 - 40 * P, n - 40) : '') + potong('koin', 26, 174, 1, 6.4, 24, 6, x - 9.6, Y0 - 4.8 - n * P, 19.2);
    const segar = () => { const a = ga.v, w = gw.v, isiM = []; for(let m = 0; m <= 12; m++){ isiM.push(a + w * m); if(a + w * m >= T) break; } const m = (T - a) / w, akhir = isiM.length - 1, u = isiM[akhir], tepat = u === T, X = i => 46 + i * 25, y = Y0 - 2.4 - T / R * P;
      s.innerHTML = `<path d="M30 ${Y0}H356" stroke="var(--line-2)" stroke-width="3" stroke-linecap="round"/><path d="M30 ${y}H356" stroke="var(--w-j)" stroke-width="2.4" stroke-dasharray="7 5"/>` + teks(30, y - 9, 'target 200 ribu', 'style="text-anchor:start;fill:var(--w-j)"') + isiM.map((v, i) => tumpuk(X(i), v / R) + teks(X(i), Y0 + 18, i, `style="font-size:14px;${tepat && i === akhir ? 'font-weight:800' : 'fill:var(--muted);font-weight:600'}"`)).join('') + teks(X(6), Y0 + 37, 'minggu ke-', 'style="font-size:14px;fill:var(--muted);font-weight:600"');
      const langkah = `<b>${utuh(`${a ? a + ' + ' : ''}${w}m = 200`)}</b>${a ? `, lalu ${utuh(`${w}m = ${T - a}`)}` : ''}, jadi ${utuh(`m ${Number.isInteger(+(m * 100).toFixed(6)) ? '=' : '≈'} ${angka(+m.toFixed(2))}`)}. `;
      kata(langkah + (tepat ? `<b>Tepat 200 ribu di minggu ke-${akhir}.</b>` : u > T ? `Minggu ke-${akhir - 1} baru ${isiM[akhir - 1]} ribu, minggu ke-${akhir} sudah ${u} ribu. Tidak pernah tepat 200 ribu.` : `Sampai minggu ke-12 isinya baru ${u} ribu.`), tepat ? 'ok' : ''); lapor(isi, {kasus: a === 50 && w === 15, lain: tepat && !(a === 50 && w === 15)}); };
    segar();
  });
  misi('celengan', {kasus: k => k.kasus, lain: k => k.lain});

  /* ---------- 9. berapa kali perahu harus jalan? ---------- */
  buat('perahu', isi => {
    const s = bidang(isi, 232, 'Perahu yang menyeberangkan anak-anak, satu gambar untuk setiap kali jalan'), k = kendali(isi), ga = geser(k, 'Banyak anak', [1, 36, 1, 23], v => v, () => segar()), gm = geser(k, 'Muatan sekali jalan', [3, 8, 1, 4], v => v + ' anak', () => segar()), kata = kabar(isi);
    const segar = () => { const n = ga.v, m = gm.v, q = Math.ceil(n / m), sisa = n - (q - 1) * m, kolom = q <= 2 ? 1 : q <= 6 ? 2 : 3, W = [0, 226, 156, 108][kolom], z = W / 116, baris = Math.ceil(q / kolom), tinggi = W * .43 + 9, atas = (232 - baris * tinggi) / 2, jarak = Math.min(W * .8 / m, 24 * z), lebar = Math.min(13 * z, jarak * 1.04); let o = '';
      for(let i = 0; i < q; i++){ const r = Math.floor(i / kolom), cx = 180 + (i % kolom - (kolom - 1) / 2) * (W + 8), y = atas + r * tinggi, isiP = i === q - 1 ? sisa : m; o += `<rect x="${(cx - W / 2 - 3).toFixed(1)}" y="${(y + W * .33).toFixed(1)}" width="${W + 6}" height="${(W * .1).toFixed(1)}" rx="5" fill="var(--w-d)" fill-opacity=".22"/>`;
        for(let j = 0; j < m; j++) o += potong('anak', 30, 60, 8, .6, 14.6, 31, cx - lebar / 2 + (j - (m - 1) / 2) * jarak, y + (13 * z - lebar) * 31 / 14.6, lebar, j < isiP ? '' : 'opacity=".2"'); o += potong('perahu', 120, 30, 2, 1, 116, 26.8, cx - W / 2, y + W * .15, W) + teks(cx, y + W * .15 + 17.5 * z, i + 1, `style="fill:#fff;font-weight:800;font-size:${[0, 22, 17, 15][kolom]}px"`); }
      s.innerHTML = o; const h = n / m, penuh = sisa === m;
      kata(`${n} : ${m} ${Number.isInteger(h) ? '=' : Number.isInteger(+(h * 100).toFixed(6)) ? '=' : '≈'} ${angka(+h.toFixed(2))}. ` + (penuh ? `Semua perahu penuh, jadi <b>${q} kali</b> jalan.` : q === 1 ? '<b>Sekali</b> jalan sudah cukup, dan masih ada tempat kosong.' : `${q - 1} kali jalan baru membawa ${(q - 1) * m} anak. Perlu <b>${q} kali</b>, dan perjalanan terakhir berisi ${sisa} anak.`), penuh ? 'ok' : ''); lapor(isi, {penuh: penuh && q >= 3, sendiri: sisa === 1 && q >= 2}); };
    segar();
  });
  misi('perahu', {penuh: k => k.penuh, sendiri: k => k.sendiri});
})();
