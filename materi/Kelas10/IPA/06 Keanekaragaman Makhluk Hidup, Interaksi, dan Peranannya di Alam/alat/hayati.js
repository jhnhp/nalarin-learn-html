/* Alat bab Keanekaragaman Makhluk Hidup. Bendanya render Blender, adegannya di contoh/blender/adegan_hayati.py dan fauna.py.
   kebun, zaman-es, fauna, habitat, kultur, dna, kingdom, gram, serasah, wereng, piramida, jaring. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${x}" y="${y}" width="${w}" height="${h}" ${lain}/>`;
  // satu kotak dari lembar gambar: kolom k, baris b, ukuran kotak u x v, seluruh lembar W x T
  const potong = (n, W, T, k, b, u, v, x, y, w, h, lain = '') => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" viewBox="${k * u} ${b * v} ${u} ${v}" ${lain}><image href="${GAMBAR}${n}.webp" width="${W}" height="${T}"/></svg>`;
  const LEMBAR = ['gajah', 'harimau', 'badak', 'komodo', 'anoa', 'maleo', 'walabi', 'cendrawasih', 'kasuari', 'orangutan', 'rangkong', 'monyet', 'kupu', 'paus', 'hiu', 'sapi', 'kuda_nil', 'ayam', 'bangau', 'ikan_kecil', 'ikan_besar', 'katak', 'udang', 'laba', 'wereng', 'lumba', 'badut', 'kakatua', 'bebek', 'pelatuk'];
  const hewan = (n, cx, cy, s = 1, lain = '') => { const i = LEMBAR.indexOf(n); return potong('fauna', 480, 300, i % 6, Math.floor(i / 6), 80, 60, cx - 40 * s, cy - 30 * s, 80 * s, 60 * s, lain); };

  /* ---------- 1. satu varietas atau banyak ---------- */
  buat('kebun', isi => {
    const s = bidang(isi, 236, 'Tiga puluh tanaman pisang. Tanaman yang mati berwarna cokelat.'), k = kendali(isi), g = geser(k, 'Banyak varietas', [1, 6, 1, 1], v => v, ulang), [bs] = tombol(isi, ['Datangkan penyakit', () => { sakit = Math.floor(Math.random() * g.v); bs.disabled = true; segar(); }], ['Tanam ulang', ulang]), angka = hasil(isi, ['Tanaman yang selamat', 'Bagian yang selamat']), kata = kabar(isi); let sakit = -1;
    function ulang(){ sakit = -1; bs.disabled = false; segar(); }
    function segar(){
      const v = g.v; let o = '<rect x="4" y="6" width="352" height="226" rx="14" fill="#a97c4f" fill-opacity=".34"/>', n = 0;
      for(let i = 0; i < 30; i++){ const b = Math.floor(i / 6), jenis = (i + b * (v === 4 ? 1 : 2)) % v, mati = jenis === sakit; n += !mati; o += potong('pisang', 350, 56, mati ? 6 : jenis, 0, 50, 56, 9 + i % 6 * 57, 8 + b * 42, 57, 58); }
      s.innerHTML = o; angka(`${n} dari 30`, desimal(n / 30 * 100, 0) + '%'); kata(sakit < 0 ? 'Penyakitnya belum datang.' : v === 1 ? 'Semua tanaman punya gen yang sama, jadi <b>semuanya</b> kena.' : `Penyakit ini hanya menyerang satu varietas. Sisanya bertahan.`, sakit < 0 ? '' : v === 1 ? 'no' : 'ok'); lapor(isi, {v, n, sakit: sakit >= 0});
    }
    segar();
  });
  misi('kebun', {habis: k => k.sakit && k.n === 0, separuh: k => k.sakit && k.v <= 3 && k.n >= 15, aman: k => k.sakit && k.n >= 24});

  /* ---------- 2a. permukaan laut di zaman es ---------- */
  buat('zaman-es', isi => {
    const s = bidang(isi, 176, 'Peta Indonesia. Saat permukaan laut turun, paparan yang dangkal menjadi daratan.'), k = kendali(isi), g = geser(k, 'Permukaan laut', [0, 120, 10, 0], v => v ? `${v} m lebih rendah` : 'seperti sekarang', segar); let garis = false; const [bg] = tombol(isi, ['Tampilkan garis Wallace', () => { garis = !garis; bg.textContent = garis ? 'Sembunyikan garis Wallace' : 'Tampilkan garis Wallace'; segar(); }]), kata = kabar(isi);
    s.innerHTML = `<defs><clipPath id="klip-peta"><rect x="0" y="0" width="360" height="160" rx="12"/></clipPath></defs><g clip-path="url(#klip-peta)">${gambar('peta', 0, 0, 360, 160)}${gambar('peta-zaman-es', 0, 0, 360, 160)}</g>`; const es = s.querySelectorAll('image')[1], atas = Alat.svg('g', {}, s);
    const label = (x, y, t) => teks(x, y, t, 'style="font-size:13px"');
    function segar(){
      const v = g.v, a = Math.max(0, Math.min(1, (v - 20) / 80)); es.setAttribute('opacity', a.toFixed(2));
      atas.innerHTML = hewan('gajah', 74, 62, .52) + hewan('harimau', 130, 40, .46) + hewan('anoa', 211, 74, .4) + hewan('komodo', 197, 142, .42) + hewan('walabi', 318, 96, .5) + hewan('cendrawasih', 296, 60, .46) + (garis ? `<path d="M163.5 160V131C164 124 171 121 175 115C181 105 184 98 185 88C186 78 187 72 191 62C196 50 205 42 215 38C227 34 238 33 252 34" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-opacity=".85"/><path d="M163.5 160V131C164 124 171 121 175 115C181 105 184 98 185 88C186 78 187 72 191 62C196 50 205 42 215 38C227 34 238 33 252 34" fill="none" stroke="#d3261c" stroke-width="3" stroke-linecap="round" stroke-dasharray="8 5"/>` : '') + label(84, 174, 'barat') + label(205, 174, 'tengah') + label(320, 174, 'timur');
      kata(v >= 90 ? '<b>Sumatra, Jawa, dan Kalimantan menyatu dengan Asia</b>, dan Papua dengan Australia. Laut di tengahnya tetap dalam.' : v >= 40 ? 'Laut yang dangkal mulai mengering.' : 'Warna biru muda adalah laut yang dangkal.', v >= 90 ? 'ok' : ''); lapor(isi, {v, garis});
    }
    segar();
  });
  misi('zaman-es', {surut: k => k.v >= 100, garis: k => k.garis && k.v >= 100});

  /* ---------- 2b. asal hewan ---------- */
  buat('fauna', isi => {
    const S = [['gajah', 'Gajah', 0], ['walabi', 'Walabi', 2], ['anoa', 'Anoa', 1], ['harimau', 'Harimau', 0], ['cendrawasih', 'Cendrawasih', 2], ['komodo', 'Komodo', 1], ['badak', 'Badak', 0], ['maleo', 'Maleo', 1], ['kasuari', 'Kasuari', 2]], W = ['Barat, asiatis', 'Tengah, peralihan', 'Timur, australis'], K = ['Mamalia besar, mirip hewan di Asia.', 'Hanya ada di Sulawesi atau Nusa Tenggara.', 'Hewan berkantung atau burung berbulu indah, mirip hewan di Australia.']; let no = 0; const benar = new Set();
    const s = bidang(isi, 150, 'Hewan yang harus ditempatkan ke wilayahnya'), P = tombol(isi, ...W.map((w, i) => [w, () => jawab(i)])), kata = kabar(isi), [lanjut] = tombol(isi, ['Hewan berikutnya', () => { do no = (no + 1) % 9; while(benar.has(no) && benar.size < 9); mulai(); }]);
    const lukis = () => { s.innerHTML = hewan(S[no][0], 110, 66, 1.95) + teks(110, 142, S[no][1], 'style="font-size:17px"') + S.map((x, i) => hewan(x[0], 246 + i % 3 * 42, 34 + Math.floor(i / 3) * 40, .5, benar.has(i) ? '' : 'opacity=".2"')).join(''); };
    const mulai = () => { lukis(); P.forEach(b => { b.disabled = false; }); Alat.tampil(lanjut.parentElement, false); kata('Dari wilayah mana hewan ini?'); };
    const jawab = i => { if(i === S[no][2]){ benar.add(no); lukis(); P.forEach(b => { b.disabled = true; }); kata(`<b>Benar.</b> ${K[i]}${benar.size === 9 ? ' Semua hewan sudah di tempatnya.' : ''}`, 'ok'); Alat.tampil(lanjut.parentElement, benar.size < 9); lapor(isi, {n: benar.size}); } else { P[i].disabled = true; kata('Belum tepat. Ingat hewan apa saja yang mirip dengannya.', 'no'); } };
    mulai(); lapor(isi, {n: 0});
  });
  misi('fauna', {tiga: k => k.n >= 3, semua: k => k.n === 9});

  /* ---------- 3. hutan yang berkurang dan terpotong ---------- */
  buat('habitat', isi => {
    const K = 12, B = 7, CARI = [['harimau', 'Harimau', 48], ['gajah', 'Gajah', 40], ['orangutan', 'Orang utan', 20], ['rangkong', 'Rangkong', 9], ['kupu', 'Kupu-kupu', 1]]; let potong4 = 0, koridor = false; const pilih = segmen(isi, 'Bentuk hutan', ['Satu blok', 'Terpotong jalan'], i => { potong4 = i; koridor = false; segar(); }), s = bidang(isi, 268, 'Hutan dilihat dari atas dan hewan yang masih bisa bertahan'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Hutan yang dibuka', [0, 80, 10, 0], v => v + '%', segar), [bk] = tombol(isi, ['Bangun koridor', () => { koridor = !koridor; segar(); }]), angka = hasil(isi, ['Hutan tersisa', 'Petak terbesar yang tersambung']), kata = kabar(isi);
    function segar(){
      const M = Array.from({length: B}, () => Array(K).fill(1)), buka = Math.round(K * B * g.v / 100); if(potong4){ for(let x = 0; x < K; x++) M[3][x] = 2; for(let y = 0; y < B; y++){ M[y][3] = 2; M[y][8] = 2; } if(koridor) [[1, 3], [5, 3], [1, 8], [5, 8], [3, 1], [3, 5], [3, 10]].forEach(([y, x]) => { M[y][x] = 3; }); }
      const urut = []; for(let y = 0; y < B; y++) for(let x = 0; x < K; x++) if(M[y][x] === 1) urut.push([y, x, (x + y * .35 + (x * 5 + y * 3) % 3 * .25)]); urut.sort((a, b) => b[2] - a[2]).slice(0, buka).forEach(([y, x]) => { M[y][x] = 0; });
      const lihat = M.map(r => r.map(() => 0)); let maks = 0, sisa = 0; const hutan = v => v === 1 || v === 3; for(let y = 0; y < B; y++) for(let x = 0; x < K; x++){ sisa += hutan(M[y][x]); if(!hutan(M[y][x]) || lihat[y][x]) continue; let n = 0; const Q = [[y, x]]; lihat[y][x] = 1; while(Q.length){ const [a, b] = Q.pop(); n++; [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([p, q]) => { const c = a + p, d = b + q; if(M[c] && hutan(M[c][d]) && !lihat[c][d]){ lihat[c][d] = 1; Q.push([c, d]); } }); } maks = Math.max(maks, n); }
      let o = '<rect x="6" y="4" width="348" height="204" rx="12" fill="#8fb866"/>'; for(let y = 0; y < B; y++) for(let x = 0; x < K; x++){ const v = M[y][x], X = 12 + x * 28, Y = 6 + y * 28; if(v === 2 || v === 3) o += `<rect x="${X}" y="${Y}" width="28.4" height="28.4" fill="#5a606c"/>`; if(v === 0) o += potong('petak-hutan', 112, 28, 3, 0, 28, 28, X, Y, 28, 28); } for(let y = 0; y < B; y++) for(let x = 0; x < K; x++) if(hutan(M[y][x])) o += potong('petak-hutan', 112, 28, (x * 2 + y) % 3, 0, 28, 28, 10 + x * 28, 4 + y * 28, 33, 33);
      const hidup = CARI.map(c => maks >= c[2]); o += CARI.map((c, i) => hewan(c[0], 40 + i * 70, 230, .72, hidup[i] ? '' : 'opacity=".16"') + teks(40 + i * 70, 263, c[1], warna(hidup[i] ? 'var(--ink)' : SAMAR, `font-size:13px;font-weight:${hidup[i] ? 700 : 500}`)) + (hidup[i] ? '' : `<path d="M${22 + i * 70} 214L${58 + i * 70} 244" stroke="${BURUK}" stroke-width="3" stroke-linecap="round"/>`)).join('');
      s.innerHTML = o; Alat.tampil(bk.parentElement, !!potong4); bk.textContent = koridor ? 'Hapus koridor' : 'Bangun koridor'; const p = Math.round(sisa / (K * B) * 100); angka(p + '%', maks + ' petak'); const hilang = CARI.filter((c, i) => !hidup[i]).map(c => c[1].toLowerCase()); kata(hilang.length ? `Hutannya masih ${p}%, tetapi <b>${hilang.join(', ')}</b> tidak bisa bertahan lama.` : 'Semua hewan masih punya ruang yang cukup.', hilang.length ? 'no' : 'ok'); lapor(isi, {p, potong: potong4, koridor, hidup});
    }
    pilih(0); segar();
  });
  misi('habitat', {luas: k => !k.potong && !k.hidup[0], potong: k => k.potong && !k.koridor && !k.hidup[0] && k.p >= 60, koridor: k => k.potong && k.koridor && k.hidup[0]});

  /* ---------- 4. memperbanyak dengan kultur jaringan ---------- */
  buat('kultur', isi => {
    const s = bidang(isi, 210, 'Botol berisi tunas hasil kultur jaringan'), k = kendali(isi), a = geser(k, 'Eksplan awal', [1, 6, 1, 1], v => v, segar), b = geser(k, 'Setiap tunas menjadi', [2, 5, 1, 2], v => v + ' tunas', segar), c = geser(k, 'Banyak siklus', [0, 4, 1, 0], v => v, segar), angka = hasil(isi, ['Hitungannya', 'Banyak tunas']);
    function segar(){
      const n = a.v * b.v ** c.v, u = n <= 6 ? 58 : n <= 24 ? 42 : n <= 60 ? 29 : n <= 150 ? 19.5 : 12.4, kol = Math.floor(350 / u), br = Math.floor(200 / (u * 1.2)), tampil = Math.min(n, kol * br); let o = ''; const pakaiKol = Math.min(kol, tampil), baris = Math.ceil(tampil / kol), y0 = Math.max(0, (204 - baris * u * 1.2) / 2);
      for(let i = 0; i < tampil; i++) o += gambar('botol', r1(180 - pakaiKol * u / 2 + i % kol * u), r1(y0 + Math.floor(i / kol) * u * 1.2), r1(u * .96), r1(u * 1.17)); s.innerHTML = o + (tampil < n ? teks(180, 204, `dan ${tulis(n - tampil)} botol lagi`) : '');
      angka(`${a.v} × ${b.v}${'⁰¹²³⁴'[c.v]}`, tulis(n)); lapor(isi, {n, a: a.v, b: b.v, c: c.v});
    }
    segar();
  });
  misi('kultur', {enampuluh: k => k.n === 64, seratus: k => k.c === 3 && k.n > 100, satu: k => k.a === 1 && k.n >= 500});

  /* ---------- 5a. membandingkan urutan DNA ---------- */
  buat('dna', isi => {
    const ACU = 'ATGCCGTTAGACCTGAAGTC', L = [['kuda_nil', 'Kuda nil', [6]], ['sapi', 'Sapi', [2, 6, 13]], ['ayam', 'Ayam', [0, 3, 6, 9, 13, 16, 18]], ['hiu', 'Hiu', [0, 1, 3, 5, 6, 9, 11, 13, 16, 18]]], GANTI = {A: 'G', G: 'A', C: 'T', T: 'C'}, CW = {A: '#2f9e68', T: '#d8432f', G: '#d98a00', C: '#2f62d9'}; let j = 0; const lihat = new Set(), pilih = segmen(isi, 'Bandingkan paus dengan', L.map(x => x[1]), i => { j = i; segar(); }), s = bidang(isi, 190, 'Urutan DNA paus dibandingkan dengan hewan yang dipilih, dua baris berisi sepuluh huruf'); s.style.marginTop = '12px'; const angka = hasil(isi, ['Huruf yang sama', 'Kesamaan']);
    function segar(){
      const [n, , beda] = L[j]; lihat.add(j); let o = hewan('paus', 38, 40, .84) + hewan(n, 38, 138, .84); for(let i = 0; i < 20; i++){ const x = 82 + i % 10 * 27.6, y = i < 10 ? 16 : 104, sama = !beda.includes(i), h = ACU[i], g = sama ? h : GANTI[h]; o += `<rect x="${x}" y="${y}" width="24" height="25" rx="6" fill="${CW[h]}"/><rect x="${x}" y="${y + 41}" width="24" height="25" rx="6" fill="${CW[g]}" ${sama ? '' : `stroke="var(--ink)" stroke-width="2.6"`}/>` + [[h, y + 18], [g, y + 59]].map(([t, yy]) => `<text x="${x + 12}" y="${yy}" font-size="15" font-weight="700" text-anchor="middle" fill="#fff">${t}</text>`).join('') + (sama ? `<path d="M${x + 12} ${y + 28}v10" stroke="${H}" stroke-width="2.6"/>` : teks(x + 12, y + 38, '×', warna(BURUK, 'font-size:16px'))); }
      s.innerHTML = o; const q = 20 - beda.length; angka(`${q} dari 20`, q * 5 + '%'); lapor(isi, {j, semua: lihat.size === 4});
    }
    pilih(1); j = 1; segar(); lihat.clear(); lihat.add(1);
  });
  misi('dna', {dekat: k => k.j === 0, jauh: k => k.j === 3, semua: k => k.semua});

  /* ---------- 5b. kunci untuk lima kingdom ---------- */
  buat('kingdom', isi => {
    const O = [['Ditemukan di yogurt', 0, 'Selnya tidak punya membran inti. Dinding selnya mengandung peptidoglikan.'], ['Ditemukan di air kolam', 1, 'Bersel satu, dengan inti yang bermembran. Belum punya jaringan.'], ['Ditemukan di kayu lapuk', 2, 'Tubuhnya dari benang hifa. Dinding selnya dari kitin, dan ia menyerap makanannya.'], ['Ditemukan di tebing basah', 3, 'Bersel banyak, punya kloroplas dan jaringan. Dinding selnya dari selulosa.'], ['Ditemukan di atas bunga', 4, 'Bersel banyak, makan makhluk lain, dan selnya tidak punya dinding sel.']], T = ['Monera', 'Protista', 'Fungi', 'Plantae', 'Animalia'], A = ['Selnya punya membran inti?', 'Punya jaringan atau hifa?', 'Dinding selnya dari kitin?', 'Punya kloroplas?'];
    // pertanyaan: [ya, tidak]; angka = pertanyaan berikutnya, huruf = kingdom
    const POHON = [[1, 'k0'], [2, 'k1'], ['k2', 3], ['k3', 'k4']]; let no = 0, langkah = 0; const beres = new Set(), s = bidang(isi, 128, 'Lima makhluk hidup yang harus dikenali kingdomnya'), soal = el('<div style="margin:12px 0 8px"></div>'); isi.appendChild(soal); const [ya, tidak] = tombol(isi, ['Ya', () => maju(0)], ['Tidak', () => maju(1)]), kata = kabar(isi), [lanjut] = tombol(isi, ['Makhluk berikutnya', () => { do no = (no + 1) % 5; while(beres.has(no) && beres.size < 5); mulai(); }]);
    const lukis = () => { s.innerHTML = O.map((x, i) => (i === no ? `<rect x="${i * 72 + 1}" y="1" width="70" height="104" rx="12" fill="${D}" fill-opacity=".12" stroke="${D}" stroke-width="2"/>` : '') + potong('lima-kingdom', 360, 84, i, 0, 72, 84, i * 72 + 3, 12, 66, 77, i === no || beres.has(i) ? '' : 'opacity=".3"') + (beres.has(i) ? teks(i * 72 + 36, 122, T[i], warna(H, 'font-size:14px')) : teks(i * 72 + 36, 122, '?', warna(SAMAR)))).join(''); };
    const tanya = () => { soal.innerHTML = `<p style="margin:0 0 8px"><b>${O[no][0]}.</b> ${O[no][2]}</p><p style="margin:0;font-weight:650;color:var(--c)">${A[langkah]}</p>`; };
    const mulai = () => { langkah = 0; lukis(); tanya(); ya.disabled = tidak.disabled = false; Alat.tampil(lanjut.parentElement, false); kata('Jawab dari ciri-cirinya.'); };
    const maju = i => { const k = O[no][1], ya_ = [k !== 0, k !== 1, k === 2, k === 3][langkah]; if(ya_ !== (i === 0)){ kata('Baca lagi cirinya, lalu coba sekali lagi.', 'no'); return; } const h = POHON[langkah][i]; if(typeof h === 'number'){ langkah = h; tanya(); kata('Betul. Lanjut ke pertanyaan berikutnya.'); return; } beres.add(no); lukis(); ya.disabled = tidak.disabled = true; kata(`<b>${T[+h[1]]}.</b>${beres.size === 5 ? ' Kelimanya sudah dikenali.' : ''}`, 'ok'); Alat.tampil(lanjut.parentElement, beres.size < 5); lapor(isi, {n: beres.size}); };
    mulai(); lapor(isi, {n: 0});
  });
  misi('kingdom', {dua: k => k.n >= 2, semua: k => k.n === 5});

  /* ---------- 6. pewarnaan Gram ---------- */
  buat('gram', isi => {
    const N = ['1. Kristal ungu', '2. Iodium', '3. Alkohol', '4. Safranin'], KATA = ['Belum diwarnai, bakterinya hampir tidak terlihat.', 'Kedua bakteri menyerap warna ungu.', 'Iodium mengikat warna ungu di dalam sel.', 'Alkohol melarutkan membran luar. Dinding yang tipis tidak bisa menahan warna ungunya.', 'Safranin mewarnai bakteri yang tadi menjadi bening. Sekarang keduanya mudah dibedakan.']; let l = 0; const s = bidang(isi, 236, 'Dua jenis bakteri di bawah mikroskop dan potongan dinding selnya'), B = tombol(isi, ...N.map((n, i) => [n, () => { if(i === l){ l++; segar(); } else kata(`Sekarang giliran <b>${N[l].slice(3).toLowerCase()}</b>.`, 'no'); }])), [bu] = tombol(isi, ['Ulang dari awal', () => { l = 0; segar(); }]), kata = kabar(isi);
    function segar(){
      const w = [[0, 0], [1, 1], [1, 1], [1, 0], [1, 2]][l], WA = ['#dfe7ec', '#6436b8', '#e2648f'], kotak = (x, i) => { const tipis = i === 1, c = WA[w[i]], n = tipis ? 2 : 7; let o = ''; if(tipis && l < 3) o += `<rect x="${x}" y="170" width="150" height="9" rx="4.5" fill="#e0a13a"/>`; for(let j = 0; j < n; j++) o += `<path d="M${x} ${tipis ? 188 + j * 5 : 173 + j * 5}h150" stroke="${c}" stroke-width="3.6" stroke-dasharray="11 3"/>`; return o + `<rect x="${x}" y="${tipis ? 201 : 210}" width="150" height="9" rx="4.5" fill="#e0a13a"/>`; };
      s.innerHTML = [0, 1].map(i => { const x = i ? 270 : 90; return `<circle cx="${x}" cy="76" r="72" fill="#fbfaf4" stroke="var(--line-2)" stroke-width="3"/><clipPath id="lup${i}"><circle cx="${x}" cy="76" r="70"/></clipPath><g clip-path="url(#lup${i})">${potong('gram', 240, 160, w[i], i, 80, 80, x - 70, 6, 140, 140)}</g>` + kotak(i ? 195 : 15, i); }).join('') + teks(90, 233, 'dinding tebal') + teks(270, 233, l < 3 ? 'dinding tipis, dua membran' : 'membran luarnya larut', 'style="font-size:13px"');
      B.forEach((b, i) => { b.disabled = i < l; }); kata(KATA[l] + (l === 4 ? ' <b>Ungu: Gram positif. Merah muda: Gram negatif.</b>' : ''), l === 4 ? 'ok' : ''); lapor(isi, {l});
    }
    segar();
  });
  misi('gram', {luntur: k => k.l === 3, selesai: k => k.l === 4});

  /* ---------- 7. serasah yang diuraikan ---------- */
  buat('serasah', isi => {
    let jamur = 0; const pilih = segmen(isi, 'Pengurai', ['Ada jamur dan mikroba', 'Tanahnya steril'], i => { jamur = i; segar(); }), s = bidang(isi, 176, 'Selembar daun di lantai hutan dan banyak zat hara yang kembali ke tanah'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Waktu', [0, 24, 2, 0], v => v + ' minggu', segar), angka = hasil(isi, ['Daun yang tersisa', 'Zat hara yang kembali']);
    function segar(){
      const sisa = Math.exp(-(jamur ? .008 : .13) * g.v) * 100, i = sisa > 88 ? 0 : sisa > 62 ? 1 : sisa > 38 ? 2 : sisa > 14 ? 3 : 4, h = 100 - sisa; s.innerHTML = `<rect x="4" y="100" width="352" height="72" rx="12" fill="#7a5533"/><rect x="4" y="96" width="352" height="16" rx="8" fill="#9a7746"/>` + potong('daun', 450, 70, i, 0, 90, 70, 28, 4, 142, 110) + Array.from({length: Math.round(h * .5)}, (_, j) => `<circle cx="${26 + j * 53 % 160}" cy="${122 + j * 29 % 42}" r="3" fill="#f4cf5a"/>`).join('') + `<path d="M262 106C262 ${r1(98 - h * .3)} 262 ${r1(92 - h * .42)} 262 ${r1(88 - h * .5)}" stroke="#4f9a43" stroke-width="${r1(3 + h * .035)}" fill="none" stroke-linecap="round"/>` + [0, 1, 2, 3].filter(j => h > j * 22 + 4).map(j => { const y = 92 - h * .5 * (.35 + .22 * j), t = j % 2 ? 1 : -1, r = 9 + h * .1; return `<ellipse cx="${r1(262 + t * r * .95)}" cy="${r1(y)}" rx="${r1(r)}" ry="${r1(r * .42)}" transform="rotate(${t * -24} ${r1(262 + t * r * .95)} ${r1(y)})" fill="${['#5fae46', '#4a9a3c', '#6fbe52', '#54a540'][j]}"/>`; }).join('') + teks(98, 166, 'zat hara', 'stroke="none" style="fill:#fff;font-size:13px;stroke:none"') + teks(262, 166, 'tunas pohon', 'style="fill:#fff;font-size:13px;stroke:none"');
      angka(desimal(sisa, 0) + '%', desimal(h, 0) + '%'); lapor(isi, {w: g.v, jamur, sisa});
    }
    pilih(0); segar();
  });
  misi('serasah', {habis: k => !k.jamur && k.sisa < 14, steril: k => k.jamur === 1 && k.w === 24, separuh: k => !k.jamur && k.sisa >= 40 && k.sisa <= 62});

  /* ---------- 8. wereng, laba-laba, dan insektisida ---------- */
  buat('wereng', isi => {
    let S = [], henti = null, W, L, hari, semprot; const s = bidang(isi, 220, 'Grafik jumlah wereng dan laba-laba setiap hari'), [bm, bs] = tombol(isi, ['Jalankan 60 hari', () => jalan()], ['Semprot insektisida', () => { semprot.push(hari); W *= .1; L *= .04; S.push([hari, W, L]); segar(); }], ['Ulang', () => ulang()]), angka = hasil(isi, ['Hari ke', 'Wereng', 'Laba-laba']), kata = kabar(isi);
    const X = h => 34 + h * 2.62, Y = v => 178 - Math.min(v, 420) * .37, selang = () => { const dt = .05; for(let i = 0; i < 20; i++){ const makan = .008 * W * L / (1 + .002 * W); W += (.28 * W * (1 - W / 460) - makan) * dt; L += (.16 * makan - .08 * L) * dt; } hari++; S.push([hari, W, L]); };
    function segar(){
      let o = ''; for(const v of [0, 100, 200, 300, 400]) o += `<path d="M34 ${Y(v)}H354" stroke="var(--line-2)"/>` + kecil(30, Y(v) + 4.5, v, 'end'); for(const h of [0, 20, 40, 60, 80, 100, 120]) o += kecil(X(h), 196, h); semprot.forEach(h => { o += `<path d="M${X(h)} 14V178" stroke="${BURUK}" stroke-width="2" stroke-dasharray="5 4"/>`; }); const garis = i => S.map(p => `${r1(X(p[0]))} ${r1(Y(p[i]))}`).join('L');
      s.innerHTML = o + `<path d="M34 178H356" stroke="var(--ink)" stroke-width="1.8"/><path d="M${garis(1)}" fill="none" stroke="${J}" stroke-width="3" stroke-linejoin="round"/><path d="M${garis(2)}" fill="none" stroke="${D}" stroke-width="3" stroke-linejoin="round"/>` + hewan('wereng', 58, 210, .42) + teks(92, 214, 'wereng', warna(J, 'font-size:13px;text-anchor:start')) + hewan('laba', 176, 210, .42) + teks(208, 214, 'laba-laba', warna(D, 'font-size:13px;text-anchor:start')) + kecil(354, 214, 'hari', 'end');
      angka(hari, tulis(W), tulis(L)); const a = semprot.length ? S.find(p => p[0] === semprot[0])[1] : 0, puncak = semprot.length ? Math.max(...S.filter(p => p[0] > semprot[semprot.length - 1]).map(p => p[1]), 0) : 0; kata(!hari ? 'Tekan Jalankan untuk melihat keadaan tanpa insektisida.' : !semprot.length ? 'Jumlah keduanya naik turun, tetapi werengnya tertahan oleh laba-laba.' : puncak > a * 1.5 ? `Setelah disemprot, wereng meledak sampai <b>${tulis(puncak)}</b>. Laba-labanya ikut mati, dan pulihnya lebih lambat.` : 'Wereng dan laba-laba sama-sama turun. Jalankan lagi untuk melihat lanjutannya.', puncak > a * 1.5 ? 'no' : ''); if(!henti) lapor(isi, {hari, n: semprot.length, puncak, a});
    }
    const ulang = () => { if(henti) henti(); henti = null; W = 90; L = 34; hari = 0; semprot = []; S = [[0, W, L]]; bm.disabled = bs.disabled = false; segar(); };
    const jalan = () => { if(henti || hari >= 120) return; bm.disabled = bs.disabled = true; const awal = hari, sampai = Math.min(120, hari + 60); let usai = false; const berhenti = Alat.gerakkan(3, t => { if(usai) return; while(hari < Math.min(sampai, awal + Math.round(t / 3 * (sampai - awal)))) selang(); if(hari >= sampai){ usai = true; henti = null; bm.disabled = hari >= 120; bs.disabled = false; } segar(); }); if(!usai) henti = berhenti; segar(); };
    ulang();
  });
  misi('wereng', {tanpa: k => k.hari >= 60 && k.n === 0, meledak: k => k.n >= 1 && k.puncak > k.a * 1.5});

  /* ---------- 9a. piramida energi ---------- */
  buat('piramida', isi => {
    const N = [['Tumbuhan air', 'ikan_kecil'], ['Udang', 'udang'], ['Ikan', 'ikan_besar'], ['Bangau', 'bangau']], s = bidang(isi, 226, 'Piramida energi empat tingkat trofik'), k = kendali(isi), a = geser(k, 'Energi tumbuhan air', [10000, 100000, 10000, 50000], v => tulis(v) + ' kJ', segar), b = geser(k, 'Energi yang berpindah', [5, 20, 5, 10], v => v + '%', segar), angka = hasil(isi, ['Sampai ke bangau', 'Hilang sebagai panas dan sisa']);
    function segar(){
      const E = [0, 1, 2, 3].map(i => a.v * (b.v / 100) ** i), L = [300, 204, 128, 66], W = ['#5da23f', J, D, '#8a5bd8']; s.innerHTML = E.map((e, i) => { const y = 176 - i * 54, x = 176 - L[i] / 2; return `<rect x="${x}" y="${y}" width="${L[i]}" height="46" rx="9" fill="${W[i]}" fill-opacity=".22" stroke="${W[i]}" stroke-width="2"/>` + (i ? hewan(N[i][1], i === 3 ? 176 : x + 34, y + 22, i === 3 ? .74 : .66) : [0, 1, 2, 3, 4].map(j => `<path d="M${46 + j * 13} ${y + 42}q${-7 + j % 3 * 6} -16 ${j % 2 ? 5 : -4} -34" stroke="#4f9a43" stroke-width="4" fill="none" stroke-linecap="round"/>`).join('')) + (i === 3 ? teks(284, y + 20, N[i][0], 'style="font-size:13px"') + teks(284, y + 38, desimal(e, 1) + ' kJ') : teks(i ? x + L[i] / 2 + 28 : 210, y + 20, N[i][0], 'style="font-size:13px"') + teks(i ? x + L[i] / 2 + 28 : 210, y + 38, desimal(e, 1) + ' kJ')); }).join('') + [0, 1, 2].map(i => Alat.panah(38 + i * 36, 190 - i * 54, 38 + i * 36 - 22, 190 - i * 54 - 16, BURUK, 3)).join('') + kecil(4, 160, 'panas', 'start');
      angka(desimal(E[3], 1) + ' kJ', desimal((1 - (b.v / 100) ** 3) * 100, 2) + '%'); lapor(isi, {e: +E[3].toFixed(2), a: a.v, b: b.v});
    }
    segar();
  });
  misi('piramida', {delapanpuluh: k => k.b === 10 && k.e === 80, delapan: k => k.b === 20 && k.e === 640, kecil: k => k.e < 5});

  /* ---------- 9b. jaring-jaring makanan ---------- */
  buat('jaring', isi => {
    const P = {tumbuhan: [180, 196, 'Tumbuhan air'], udang: [70, 142, 'Udang'], kecil: [214, 134, 'Ikan kecil'], besar: [100, 72, 'Ikan besar'], katak: [312, 104, 'Katak'], bangau: [214, 34, 'Bangau']}, G = {udang: 'udang', kecil: 'ikan_kecil', besar: 'ikan_besar', katak: 'katak', bangau: 'bangau'}, M = [['tumbuhan', 'udang'], ['tumbuhan', 'kecil'], ['udang', 'besar'], ['udang', 'katak'], ['kecil', 'besar'], ['kecil', 'bangau'], ['besar', 'bangau'], ['katak', 'bangau']]; let hilang = null; const s = bidang(isi, 222, 'Jaring-jaring makanan kolam. Ketuk satu makhluk untuk menghilangkannya.'), kata = kabar(isi), sudah = new Set();
    function segar(){
      const pemangsa = hilang ? M.filter(m => m[0] === hilang).map(m => m[1]) : [], mangsa = hilang ? M.filter(m => m[1] === hilang).map(m => m[0]) : [], satu = pemangsa.filter(p => M.filter(m => m[1] === p).length === 1);
      s.innerHTML = M.map(([a, b]) => { const [x0, y0] = P[a], [x1, y1] = P[b], d = Math.hypot(x1 - x0, y1 - y0), u = (x1 - x0) / d, v = (y1 - y0) / d, mati = a === hilang || b === hilang; return `<g opacity="${mati ? .18 : 1}">` + Alat.panah(x0 + u * 27, y0 + v * 24, x1 - u * 30, y1 - v * 27, mati ? SAMAR : 'var(--ink)', 2.6) + '</g>'; }).join('') + Object.entries(P).map(([k, [x, y, n]]) => { const w = k === hilang ? BURUK : pemangsa.includes(k) ? J : mangsa.includes(k) ? H : 'var(--line-2)'; return `<g data-hewan="${k}" tabindex="0" role="button" aria-label="${n}" style="cursor:pointer" opacity="${k === hilang ? .35 : 1}"><circle cx="${x}" cy="${y - 4}" r="25" fill="var(--surface)" stroke="${w}" stroke-width="${k === hilang || pemangsa.includes(k) || mangsa.includes(k) ? 3.4 : 1.6}"/>` + (G[k] ? hewan(G[k], x, y - 6, .58) : `<path d="M${x - 9} ${y + 14}q-6 -14 -1 -30M${x} ${y + 14}q5 -14 0 -34M${x + 9} ${y + 14}q6 -12 2 -26" stroke="#4f9a43" stroke-width="4" fill="none" stroke-linecap="round"/>`) + teks(x, y + (k === 'tumbuhan' ? 24 : 32), n, 'style="font-size:13px"') + '</g>'; }).join('');
      s.querySelectorAll('[data-hewan]').forEach(g => { const pilih = () => { hilang = hilang === g.dataset.hewan ? null : g.dataset.hewan; if(hilang) sudah.add(hilang); segar(); }; g.onclick = pilih; g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); pilih(); } }; });
      const nama = L => L.map(k => P[k][2].toLowerCase()).join(' dan '); kata(!hilang ? 'Ketuk satu makhluk untuk membayangkan ia hilang.' : `<b>${P[hilang][2]} hilang.</b> ${pemangsa.length ? `Yang memakannya, ${nama(pemangsa)}, berkurang makanannya.${satu.length ? ` ${P[satu[0]][2]} tidak punya makanan lain di kolam ini.` : ''} ` : ''}${mangsa.length ? `Yang biasa dimakannya, ${nama(mangsa)}, bisa bertambah.` : 'Seluruh jaring kehilangan sumber energinya.'}`); lapor(isi, {hilang, n: sudah.size});
    }
    segar();
  });
  misi('jaring', {udang: k => k.hilang === 'udang', puncak: k => k.hilang === 'bangau', dasar: k => k.hilang === 'tumbuhan'});
})();
