/* Alat bab Data dan Diagram: memilah data, turus, kecambah, juring, memilih diagram, dan awal sumbu. Semua angkanya data contoh. */
(() => {
  const {el, svg, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, sikap, pilihSikap, goyang} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_data.py
  const D = 'var(--w-d)', J = 'var(--w-j)', S = 'var(--w-s)', R = 'var(--w-r)', H = 'var(--w-h)';
  const kata = (x, y, t, k = {}) => `<text x="${x}" y="${y}" font-size="${k.u || 13}" font-weight="${k.b || 600}" fill="${k.w || 'var(--ink)'}" text-anchor="${k.a || 'middle'}">${t}</text>`, garis = (x1, y1, x2, y2, w = 'var(--ink)', t = 2) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="${w}" stroke-width="${t}" stroke-linecap="round"/>`;
  const batang = (x, y, l, t, w) => `<rect x="${x}" y="${y - t}" width="${l}" height="${Math.max(t, 0)}" rx="2" fill="${w}"/>`;
  // juring dari pecahan a sampai b, mulai dari atas searah jarum jam
  const juring = (cx, cy, r, a, b, w) => { if(b - a <= 0) return ''; if(b - a > .9999) return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${w}"/>`; const p = q => `${(cx + r * Math.sin(q * 2 * Math.PI)).toFixed(1)} ${(cy - r * Math.cos(q * 2 * Math.PI)).toFixed(1)}`; return `<path d="M${cx} ${cy}L${p(a)}A${r} ${r} 0 ${b - a > .5 ? 1 : 0} 1 ${p(b)}Z" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`; };

  /* ---------- 1. memilah data ---------- */
  buat('pilah', isi => {
    const DATA = [['Banyak kursi di kelas', 1, 'Kursi dicacah satu per satu.'], ['Tinggi badan', 2, 'Tinggi diukur dan bisa pecahan.'], ['Jenis buah kesukaan', 0, 'Isinya nama kelompok.'], ['Nomor punggung pemain', 0, 'Angkanya hanya tanda pengenal.'], ['Lama tidur semalam', 2, 'Waktu diukur dan bisa pecahan.'], ['Banyak pesan masuk hari ini', 1, 'Pesan dicacah satu per satu.'], ['Ukuran baju (S, M, L)', 0, 'Isinya kelompok yang berurutan.'], ['Volume air di botol', 2, 'Volume diukur dan bisa pecahan.']];
    let k = 0, salah = 0; const kartu = el('<div class="angka" style="margin-bottom:12px"><div aria-live="polite" style="flex:1 1 100%;grid-column:1/-1"><span></span><b></b><span></span></div></div>'), [nomor, judul, alasan] = kartu.firstElementChild.children; isi.appendChild(kartu);
    const tandai = segmen(isi, 'Jenis data', ['Kategorik', 'Numerik diskret', 'Numerik kontinu'], i => { tandai(-1); if(k >= DATA.length) return; if(i !== DATA[k][1]){ salah++; goyang(kartu); alasan.textContent = 'Belum tepat. Bisakah dijumlahkan? Dicacah atau diukur?'; } else { alasan.textContent = `Tepat. ${DATA[k][0]}: ${DATA[k][2].toLowerCase()}`; k++; } gambar(); });
    const isiAngka = hasil(isi, ['Sudah dipilah', 'Pilihan meleset']), ulang = el('<div class="deret"><button type="button" class="btn">Ulangi</button></div>'); isi.appendChild(ulang); ulang.firstElementChild.onclick = () => { k = salah = 0; alasan.textContent = ''; gambar(); };
    function gambar(){ const habis = k >= DATA.length; nomor.textContent = habis ? 'Selesai' : `Data ${k + 1} dari ${DATA.length}`; judul.textContent = habis ? 'Semua data sudah dipilah' : DATA[k][0]; isiAngka(`${k} dari ${DATA.length}`, salah); lapor(isi, {habis, salah}); }
    gambar();
  });
  misi('pilah', {semua: k => k.habis, sempurna: k => k.habis && k.salah === 0});

  /* ---------- 2. turus ---------- */
  buat('turus', isi => {
    const NAMA = ['Mobil', 'Bus', 'Truk', 'Sepeda'], URUT = [0, 3, 0, 1, 0, 3, 2, 0, 3, 0, 3, 1, 0, 2, 3, 0, 3, 0]; let k = 0, f = [0, 0, 0, 0];
    const s = bidang(isi, 236, 'Kendaraan yang sedang lewat dan tabel turusnya. Frekuensi setiap jenis tertulis di tabel.'), [dasar, atas] = lapis(s, `<path d="M0 62H360" stroke="var(--muted)" stroke-width="3"/>${sikap(GAMBAR + 'kendaraan.webp', 90, 50, 4, 'x="135" y="17"')}`), lewat = dasar.querySelector('.sikap'); let henti = () => {};
    const coret = (x, y, n) => { let o = ''; for(let i = 0; i < n; i++){ const u = x + Math.floor(i / 5) * 46; o += i % 5 === 4 ? garis(u - 4, y + 3, u + 28, y - 17, J, 2.6) : garis(u + i % 5 * 8, y - 18, u + i % 5 * 8, y + 4, D, 2.6); } return o; };
    const tandai = segmen(isi, 'Kendaraan yang lewat', NAMA, i => { tandai(-1); if(k >= URUT.length) return; if(i !== URUT[k]) return goyang(s); f[i]++; k++; gambar(); }), isiAngka = hasil(isi, ['Sudah lewat', 'Jumlah frekuensi']), ulang = el('<div class="deret"><button type="button" class="btn">Ulangi</button></div>');
    isi.appendChild(ulang); ulang.firstElementChild.onclick = () => { k = 0; f = [0, 0, 0, 0]; gambar(); };
    function gambar(){
      henti(); const habis = k >= URUT.length; lewat.style.display = habis ? 'none' : ''; if(!habis){ pilihSikap(lewat, URUT[k]); henti = Alat.gerakkan(.35, t => lewat.setAttribute('x', (-90 + 225 * Math.min(1, t / .35)).toFixed(1))); }
      atas.innerHTML = (habis ? kata(180, 44, 'Semua kendaraan sudah lewat', {u: 15}) : '') + NAMA.map((n, i) => { const y = 98 + i * 38; return kata(14, y, n, {a: 'start', u: 14}) + coret(94, y, f[i]) + kata(346, y, f[i], {a: 'end', u: 16, b: 800}) + garis(10, y + 13, 350, y + 13, 'var(--line)', 1); }).join('');
      isiAngka(`${k} dari ${URUT.length}`, f.reduce((a, b) => a + b)); lapor(isi, {habis, f});
    }
    gambar();
  });
  misi('turus', {lima: k => Math.max(...k.f) >= 5, selesai: k => k.habis});

  /* ---------- 3. kecambah ---------- */
  buat('kecambah', isi => {
    const T = [0, 0, 1, 3, 7, 12, 15, 17, 18], s = bidang(isi, 210, 'Kecambah di pot dan diagram garis tingginya. Tinggi dan pertambahannya tertulis di bawah gambar.');   // sama dengan TINGGI di adegan Blender-nya
    const X = h => 140 + h * 25, Y = t => 176 - t * 8, [dasar, atas] = lapis(s, sikap(GAMBAR + 'kecambah.webp', 90, 110, 9, 'x="8" y="86"') + [0, 5, 10, 15, 20].map(t => garis(X(0), Y(t), 346, Y(t), 'var(--line)', 1) + kata(X(0) - 8, Y(t) + 4, t, {a: 'end', w: 'var(--muted)'})).join('') + T.map((_, h) => kata(X(h), 194, h, {w: 'var(--muted)'})).join('') + kata(240, 208, 'hari ke-', {w: 'var(--muted)'}) + kata(X(0) + 6, 11, 'tinggi (cm)', {a: 'start', w: 'var(--muted)'})), pot = dasar.querySelector('.sikap'); pot.setAttribute('width', 108); pot.setAttribute('height', 132); pot.setAttribute('y', 68);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Hari', [0, 8, 1, 2], v => 'ke-' + v, gambar), isiAngka = hasil(isi, ['Tinggi', 'Bertambah sejak kemarin']);
    function gambar(){
      const h = g.v; pilihSikap(pot, h); atas.innerHTML = T.slice(0, h).map((t, i) => garis(X(i), Y(t), X(i + 1), Y(T[i + 1]), i === h - 1 ? J : D, 3)).join('') + T.slice(0, h + 1).map((t, i) => `<circle cx="${X(i)}" cy="${Y(t)}" r="4.5" fill="${i === h ? J : D}"/>`).join('');
      isiAngka(T[h] + ' cm', h ? T[h] - T[h - 1] + ' cm' : '–'); lapor(isi, {h});
    }
    gambar();
  });
  misi('kecambah', {tercepat: k => k.h === 5, akhir: k => k.h === 8});

  /* ---------- 4. juring ---------- */
  buat('juring', isi => {
    const N = 20, s = bidang(isi, 206, 'Diagram lingkaran tiga juring: jalan kaki, sepeda, dan diantar. Persen dan derajatnya tertulis di samping lingkaran.'), kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const a = geser(kot, 'Jalan kaki', [0, 15, 1, 8], v => v + ' siswa', () => { if(a.v + b.v > N) b.v = N - a.v; gambar(); }), b = geser(kot, 'Sepeda', [0, 15, 1, 5], v => v + ' siswa', () => { if(a.v + b.v > N) a.v = N - b.v; gambar(); }), isiAngka = hasil(isi, ['Jumlah siswa', 'Jumlah sudut']);
    function gambar(){
      const f = [a.v, b.v, N - a.v - b.v], w = [D, J, S]; let q = 0; s.innerHTML = f.map((n, i) => { const o = juring(104, 103, 94, q / N, (q + n) / N, w[i]); q += n; return o; }).join('') + ['Jalan kaki', 'Sepeda', 'Diantar'].map((n, i) => `<rect x="218" y="${22 + i * 62}" width="14" height="14" rx="3" fill="${w[i]}"/>` + kata(240, 34 + i * 62, n, {a: 'start', u: 14, b: 700}) + kata(240, 53 + i * 62, `${f[i]} siswa, ${f[i] * 5}%`, {a: 'start', w: 'var(--muted)'}) + kata(240, 70 + i * 62, `${f[i] * 18}°`, {a: 'start', u: 14, b: 700})).join('');
      isiAngka(f[0] + f[1] + f[2], f.reduce((x, y) => x + y) * 18 + '°'); lapor(isi, {f});
    }
    gambar();
  });
  misi('juring', {seperempat: k => k.f[0] === 5, setengah: k => k.f[2] === 10, limabelas: k => k.f[1] === 3});

  /* ---------- 5. memilih diagram ---------- */
  buat('pilih-diagram', isi => {
    const HARI = ['Sen', 'Sel', 'Rab', 'Kam', 'Jum'], N = [6, 9, 5, 8, 12], W = [D, J, S, R, H], JUMLAH = 40, TANYA = ['Hari apa es paling laku?', 'Kapan penjualannya turun dari hari sebelumnya?', 'Berapa bagian penjualan Jumat dari seluruh minggu?'], TEPAT = [0, 1, 2];
    const JAWAB = ['Batang Jumat langsung terlihat paling tinggi.', 'Satu-satunya garis yang turun ada di antara Selasa dan Rabu.', 'Juring Jumat 12 dari 40 gelas, yaitu 30%.']; let t = 0, d = -1;
    const pilihT = segmen(isi, 'Pertanyaan', ['Pertanyaan 1', 'Pertanyaan 2', 'Pertanyaan 3'], i => { t = i; d = -1; tandai(-1); gambar(); }), tanya = el('<p style="margin:10px 0"><b></b></p>'); isi.appendChild(tanya);
    const s = bidang(isi, 200, 'Penjualan es lima hari: Senin 6, Selasa 9, Rabu 5, Kamis 8, Jumat 12 gelas, digambar dengan diagram yang dipilih.'), tandai = segmen(isi, 'Diagram', ['Batang', 'Garis', 'Lingkaran', 'Titik'], i => { d = i; gambar(); }), kabar = el('<p class="muted" aria-live="polite" style="margin:10px 0 0"></p>'); isi.appendChild(kabar);
    const X = i => 70 + i * 60, Y = n => 166 - n * 12, sumbu = () => garis(40, 166, 345, 166) + HARI.map((h, i) => kata(X(i), 184, h, {w: 'var(--muted)'})).join('');
    function gambar(){
      tanya.firstElementChild.textContent = TANYA[t]; let q = 0;
      s.innerHTML = d < 0 ? kata(180, 100, 'Pilih satu diagram di bawah', {u: 15, w: 'var(--muted)'}) : d === 0 ? sumbu() + N.map((n, i) => batang(X(i) - 19, 166, 38, n * 12, D) + kata(X(i), Y(n) - 6, n)).join('') : d === 1 ? sumbu() + N.slice(1).map((n, i) => garis(X(i), Y(N[i]), X(i + 1), Y(n), D, 3)).join('') + N.map((n, i) => `<circle cx="${X(i)}" cy="${Y(n)}" r="5" fill="${D}"/>` + kata(X(i), Y(n) - 11, n)).join('')
        : d === 2 ? N.map((n, i) => { const o = juring(110, 100, 90, q / JUMLAH, (q + n) / JUMLAH, W[i]); q += n; return o; }).join('') + HARI.map((h, i) => `<rect x="232" y="${22 + i * 34}" width="14" height="14" rx="3" fill="${W[i]}"/>` + kata(254, 34 + i * 34, `${h} ${tulis(N[i] / JUMLAH * 100, N[i] % 2 ? 1 : 0)}%`, {a: 'start'})).join('') : garis(30, 150, 345, 150) + [...Array(9).keys()].map(i => kata(50 + i * 34, 170, i + 4, {w: 'var(--muted)'})).join('') + N.map(n => `<circle cx="${50 + (n - 4) * 34}" cy="136" r="8" fill="${D}"/>`).join('') + kata(180, 192, 'gelas per hari', {w: 'var(--muted)'});
      const tepat = d === TEPAT[t]; kabar.textContent = d < 0 ? '' : tepat ? 'Tepat. ' + JAWAB[t] : d === 3 ? 'Nama harinya hilang, jadi pertanyaannya tidak terjawab.' : 'Bisa dicari, tetapi ada diagram yang menjawabnya lebih cepat.'; lapor(isi, {t, tepat});
    }
    pilihT(0); gambar();
  });
  misi('pilih-diagram', {banding: k => k.t === 0 && k.tepat, ubah: k => k.t === 1 && k.tepat, bagian: k => k.t === 2 && k.tepat});

  /* ---------- 6. awal sumbu ---------- */
  buat('sumbu', isi => {
    const A = 62, B = 68, s = bidang(isi, 214, 'Diagram batang penjualan Toko A 62 roti dan Toko B 68 roti. Perbandingan tinggi batangnya tertulis di bawah gambar.'), kot = el('<div class="geser"></div>'); isi.appendChild(kot); let digeser = false;
    const g = geser(kot, 'Sumbu mulai dari', [0, 60, 2, 0], v => v, () => { digeser = true; gambar(); }), isiAngka = hasil(isi, ['Batang B tampak', 'Sebenarnya']);
    function gambar(){
      const m = g.v, t = v => (v - m) / (70 - m) * 160, o = [0, 1, 2, 3, 4].map(i => { const v = m + (70 - m) * i / 4; return garis(56, 184 - i * 40, 340, 184 - i * 40, 'var(--line)', 1) + kata(48, 188 - i * 40, tulis(v, v % 1 ? 1 : 0), {a: 'end', w: 'var(--muted)'}); }).join('');
      s.innerHTML = o + batang(100, 184, 70, t(A), D) + batang(226, 184, 70, t(B), J) + kata(135, 184 - t(A) - 6, A, {u: 15, b: 800}) + kata(261, 184 - t(B) - 6, B, {u: 15, b: 800}) + garis(56, 184, 340, 184) + kata(135, 204, 'Toko A') + kata(261, 204, 'Toko B');
      const p = (B - m) / (A - m); isiAngka(tulis(p, Math.abs(p - Math.round(p)) < 1e-9 ? 0 : 2) + ' kali', '1,10 kali'); lapor(isi, {m, digeser});
    }
    gambar();
  });
  misi('sumbu', {dua: k => k.m === 56, empat: k => k.m === 60, jujur: k => k.digeser && k.m === 0});
})();
