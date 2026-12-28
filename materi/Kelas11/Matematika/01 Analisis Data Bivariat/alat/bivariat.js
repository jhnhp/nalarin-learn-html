/* Alat bab Analisis Data Bivariat, satu atau dua per pelajaran:
   jenis, telur, pasang, silang, kelompok, titik, bangau, kuadran, tebakr, garis, kuartet, jelas, jangkauan, pencilan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, seret} = Alat;
  const D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', B = 'var(--bad)', TINTA = 'var(--ink)', SAMAR = 'var(--muted)', GARIS = 'var(--line-2)';
  const r1 = v => +v.toFixed(1), jepit = (v, a, b) => Math.max(a, Math.min(b, v));
  const desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, gaya = '', jangkar = 'middle') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="${jangkar}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="fill:${TINTA};${gaya}">${t}</text>`;
  const kecil = (x, y, t, jangkar = 'middle', w = SAMAR) => teks(x, y, t, `fill:${w};font-size:13px;font-weight:600`, jangkar);
  const bulat = (x, y, w = D, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const ruas = (x1, y1, x2, y2, w = TINTA, t = 1.8, lain = '') => `<path d="M${r1(x1)} ${r1(y1)}L${r1(x2)} ${r1(y2)}" stroke="${w}" stroke-width="${t}" ${lain}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const jumlah = L => L.reduce((a, b) => a + b, 0), rata = L => jumlah(L) / L.length;

  /* ---------- hitungan ---------- */
  // P: [[x, y], …]. Memakai pembagi n, seperti di pelajaran.
  const ringkas = P => {
    const X = P.map(p => p[0]), Y = P.map(p => p[1]), mx = rata(X), my = rata(Y), cov = rata(P.map(([x, y]) => (x - mx) * (y - my))), vx = rata(X.map(x => (x - mx) ** 2)), vy = rata(Y.map(y => (y - my) ** 2));
    return {mx, my, cov, vx, vy, r: vx && vy ? cov / Math.sqrt(vx * vy) : 0, b: vx ? cov / vx : 0, a: vx ? my - cov / vx * mx : my};
  };
  // bagian variasi y yang mengikuti parabola terbaik (0 sampai 1)
  const mutuParabola = P => {
    const M = [0, 1, 2].map(i => [0, 1, 2].map(j => jumlah(P.map(([x]) => x ** (i + j)))).concat(jumlah(P.map(([x, y]) => y * x ** i))));
    for(let i = 0; i < 3; i++) for(let k = 0; k < 3; k++) if(k !== i){ const f = M[k][i] / M[i][i]; for(let j = i; j < 4; j++) M[k][j] -= f * M[i][j]; }
    const c = M.map((b, i) => b[3] / b[i]), my = rata(P.map(p => p[1])), t = jumlah(P.map(([, y]) => (y - my) ** 2));
    return t ? 1 - jumlah(P.map(([x, y]) => (y - c[0] - c[1] * x - c[2] * x * x) ** 2)) / t : 0;
  };
  // batasnya dari Tabel 1.4 buku siswa: sampai 0,3 lemah, sampai 0,7 sedang, lebih dari 0,7 kuat
  const sebutan = r => { const a = +Math.abs(r).toFixed(3); return a < .1 ? 'hampir tidak ada korelasi' : `${r > 0 ? 'positif' : 'negatif'} ${a > .7 ? 'kuat' : a > .3 ? 'sedang' : 'lemah'}`; };

  /* ---------- diagram pencar ---------- */
  // sumbu dari (x0, y0) sampai (x1, y1) di kotak gambar; X dan Y mengubah nilai menjadi letak
  const kotak = ({x: [x0, x1, sx], y: [y0, y1, sy], kiri = 44, kanan = 348, atas = 16, bawah = 190, nx = '', ny = '', kali = 1}) => {
    const X = v => kiri + (v - x0) / (x1 - x0) * (kanan - kiri), Y = v => bawah - (v - y0) / (y1 - y0) * (bawah - atas); let o = '';
    for(let v = y0; v <= y1 + 1e-9; v += sy) o += ruas(kiri, Y(v), kanan, Y(v), GARIS, 1) + kecil(kiri - 6, Y(v) + 4.5, desimal(v * kali), 'end');
    for(let v = Math.ceil(x0 / sx) * sx; v <= x1 + 1e-9; v += sx) o += kecil(X(v), bawah + 17, desimal(v));
    return {X, Y, dasar: o + ruas(kiri, bawah, kanan, bawah) + ruas(kiri, bawah, kiri, atas) + (ny ? kecil(kiri + 6, atas - 3, ny, 'start') : '') + (nx ? kecil(kanan, bawah + 34, nx, 'end') : ''),
      potong: isi => `<svg x="${kiri}" y="${atas}" width="${kanan - kiri}" height="${bawah - atas}" viewBox="${kiri} ${atas} ${kanan - kiri} ${bawah - atas}">${isi}</svg>`,
      garis: (a, b, w = TINTA, t = 3, lain = '') => ruas(X(x0), Y(a + b * x0), X(x1), Y(a + b * x1), w, t, lain)};
  };
  // titik yang bisa diseret naik turun, juga dengan panah di papan ketik
  const pegangan = (s, K, P, i, [min, maks, langkah], ubah, w = J) => {
    const g = Alat.svg('g', {tabindex: 0, role: 'slider', 'aria-label': `Titik ke-${i + 1}`, 'aria-valuemin': min, 'aria-valuemax': maks}, s); g.innerHTML = `<circle r="17" fill="${w}" fill-opacity=".16"/><circle r="7.5" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
    const letak = () => { g.setAttribute('transform', `translate(${r1(K.X(P[i][0]))} ${r1(K.Y(P[i][1]))})`); g.setAttribute('aria-valuenow', P[i][1]); }, isi = v => { P[i][1] = +(Math.round(jepit(v, min, maks) / langkah) * langkah).toFixed(3); letak(); ubah(); };
    const y0 = K.Y(0), y1 = K.Y(1); seret(s, g, (_, y) => isi((y - y0) / (y1 - y0)));
    g.addEventListener('keydown', e => { const a = {ArrowUp: 1, ArrowRight: 1, ArrowDown: -1, ArrowLeft: -1}[e.key]; if(a){ e.preventDefault(); isi(P[i][1] + a * langkah); } }); letak(); return letak;
  };

  /* ---------- 1. label atau angka (contoh) ---------- */
  buat('jenis', isi => {
    // [nama, nilainya, rata-ratanya kalau berupa angka, 1 kalau numerikal, arti rata-ratanya]
    const KARTU = [
      ['Berat tas', ['4,2 kg', '5,1 kg', '3,6 kg'], '4,3 kg', 1, 'Rata-ratanya 4,3 kg. Itu berat tas yang masuk akal.'],
      ['Warna tas', ['hitam', 'biru', 'hijau'], '', 0, 'Warna tidak bisa dijumlahkan.'],
      ['Nomor punggung', ['7', '10', '23'], '13,3', 0, 'Rata-ratanya 13,3. Tidak ada pemain bernomor itu.'],
      ['Umur', ['15 tahun', '16 tahun', '17 tahun'], '16 tahun', 1, 'Rata-ratanya 16 tahun. Itu umur yang masuk akal.'],
      ['Nomor bus', ['3', '12', '40'], '18,3', 0, 'Rata-ratanya 18,3. Tidak ada bus yang bernomor itu.'],
      ['Banyak buku di tas', ['3', '5', '4'], '4 buku', 1, 'Rata-ratanya 4 buku untuk setiap tas.'],
      ['Ukuran baju', ['S', 'M', 'L'], '', 0, 'S, M, dan L punya urutan, tetapi tidak bisa dijumlahkan.'],
      ['Jarak ke sekolah', ['1,2 km', '0,8 km', '3,4 km'], '1,8 km', 1, 'Rata-ratanya 1,8 km. Itu jarak yang masuk akal.']];
    let n = 0, hitung = false, coba = false, pesan = ['Pilih kotaknya. Kalau ragu, rata-ratakan dulu nilainya.', '']; const masuk = [[], []];
    const s = bidang(isi, 244, 'Satu kartu data dan dua kotak, label dan angka'), pilih = j => { if(n === 8) return; const K = KARTU[n]; if(K[3] !== j){ pesan = [`Belum tepat. ${K[4]}`, 'no']; hitung = true; } else { masuk[j].push(K[0]); pesan = [`Benar. ${K[4]}`, 'ok']; hitung = false; n++; } segar(); };
    const B = tombol(isi, ['Rata-ratakan', () => { hitung = true; coba ||= n === 2; pesan = [KARTU[n][4], '']; segar(); }], ['Label', () => pilih(0)], ['Angka', () => pilih(1)]), kata = kabar(isi);
    function segar(){
      const K = KARTU[n]; let o = `<rect x="20" y="6" width="320" height="100" rx="14" fill="var(--surface-2)" stroke="${GARIS}" stroke-width="1.6"/>`;
      if(!K) o += teks(180, 52, 'Semua kartu sudah masuk kotaknya') + kecil(180, 76, 'Rata-rata di kotak Label tidak ada artinya'); else o += kecil(34, 27, `Kartu ${n + 1} dari 8`, 'start') + teks(180, 48, K[0], 'font-size:17px') + K[1].map((v, i) => `<rect x="${34 + 98 * i}" y="58" width="92" height="26" rx="13" fill="var(--surface)" stroke="${GARIS}" stroke-width="1.4"/>` + teks(80 + 98 * i, 76, v, 'stroke:none')).join('') + (hitung ? kecil(180, 100, K[2] ? `rata-rata: ${K[2]}` : 'tidak bisa dijumlahkan', 'middle', TINTA) : '');
      o += [['Label', J], ['Angka', D]].map(([t, w], j) => `<rect x="${20 + 164 * j}" y="118" width="156" height="118" rx="12" fill="${w}" fill-opacity=".12" stroke="${w}" stroke-width="1.6"/>` + teks(32 + 164 * j, 138, t, '', 'start') + masuk[j].map((m, i) => kecil(32 + 164 * j, 160 + 21 * i, m, 'start', TINTA)).join('')).join('');
      s.innerHTML = o; B.forEach(b => { b.disabled = n === 8; }); kata(...pesan); lapor(isi, {n, coba});
    }
    segar();
  });
  misi('jenis', {coba: k => k.coba, semua: k => k.n === 8});

  /* ---------- 2. angka menjadi kelompok ----------
     Berat dua belas telur contoh (gram). Batas resminya SNI 3926:2023: kecil < 50, sedang 50 sampai 60, besar > 60. */
  buat('telur', isi => {
    const BERAT = [46, 48, 49, 52, 54, 55, 57, 59, 61, 63, 64, 67], NAMA = ['kecil', 'sedang', 'besar'], WARNA = [J, D, H], X = g => 24 + (g - 44) / 26 * 312; let hapus = false, coba = false;
    const butir = (x, y, r, w) => `<ellipse cx="${r1(x)}" cy="${r1(y)}" rx="${r1(r * .8)}" ry="${r}" fill="${w}" fill-opacity=".35" stroke="${w}" stroke-width="1.8"/>`;
    const s = bidang(isi, 250, 'Dua belas telur di garis berat dan tiga kelompok ukurannya'), k = kendali(isi), a = geser(k, 'Sedang mulai dari', [45, 60, 1, 47], v => v + ' gram', segar), b = geser(k, 'Sedang sampai', [50, 69, 1, 68], v => v + ' gram', segar);
    const [simpan, ulang] = tombol(isi, ['Simpan kelompoknya saja', () => { if(hapus) coba = true; hapus = true; segar(); }], ['Timbang ulang', () => { hapus = coba = false; segar(); }]), kata = kabar(isi);
    function segar(){
      const jenis = g => g < a.v ? 0 : g > b.v ? 2 : 1, L = NAMA.map((_, j) => BERAT.filter(g => jenis(g) === j)), resmi = a.v === 50 && b.v === 60, sama = L.every(q => q.length === 4);
      let o = ruas(16, 92, 344, 92, SAMAR, 1.6) + [45, 50, 55, 60, 65].map(g => ruas(X(g), 88, X(g), 96, SAMAR, 1.6) + kecil(X(g), 112, hapus ? '?' : g)).join('') + kecil(344, 128, 'gram', 'end');
      if(!hapus) o += [[a.v, -.5], [b.v, .5]].map(([v, d]) => ruas(X(v + d), 10, X(v + d), 92, TINTA, 1.6, 'stroke-dasharray="5 4"')).join('') + BERAT.map((g, i) => butir(X(g), i % 2 ? 68 : 36, 10 + (g - 46) / 7, WARNA[jenis(g)])).join(''); else o += teks(180, 56, 'Beratnya tidak dicatat', `fill:${SAMAR}`);
      o += NAMA.map((t, j) => { const x = 16 + 111 * j; return `<rect x="${x}" y="138" width="106" height="104" rx="12" fill="${WARNA[j]}" fill-opacity=".1" stroke="${WARNA[j]}" stroke-width="1.6"/>` + teks(x + 53, 158, `${t}: ${L[j].length}`) + L[j].map((_, i) => butir(x + 13 + 16 * (i % 6), 182 + 26 * Math.floor(i / 6), 9, WARNA[j])).join(''); }).join('');
      s.innerHTML = o; a.r.disabled = b.r.disabled = hapus; simpan.textContent = hapus ? 'Kembalikan beratnya' : 'Simpan kelompoknya saja'; ulang.disabled = !hapus;
      kata(coba ? `<b>Tidak bisa.</b> Yang tersimpan hanya "sedang". Beratnya bisa berapa saja dari ${a.v} sampai ${b.v} gram.` : hapus ? 'Sekarang yang tercatat hanya banyak telur di setiap kelompok. Coba kembalikan beratnya.' : a.v > b.v ? 'Batas bawahnya melewati batas atas. Geser lagi.' : resmi ? 'Ini batas <b>standar nasional</b>: sedang 50 sampai 60 gram.' : sama ? 'Ketiga kelompok berisi empat telur.' : 'Geser batasnya. Telur yang sama bisa pindah kelompok.', coba ? 'no' : !hapus && (resmi || sama) ? 'ok' : ''); lapor(isi, {resmi: resmi && !hapus, sama: sama && !hapus, coba});
    }
    segar();
  });
  misi('telur', {resmi: k => k.resmi, rata: k => k.sama, kembali: k => k.coba});

  /* ---------- 3. dua catatan dari sepuluh siswa (contoh) ---------- */
  const SISWA = {Tinggi: [150, 153, 156, 158, 160, 163, 165, 168, 171, 174], Telapak: [22.5, 23, 23, 24, 24, 24.5, 25, 25, 26, 26.5], Angkutan: 'jalan sepeda jalan motor sepeda motor jalan motor sepeda motor'.split(' '), Sepatu: 'hitam putih hitam hitam putih hitam putih putih hitam hitam'.split(' ')};
  const RUANG = {Tinggi: [145, 180, 5, 'tinggi (cm)'], Telapak: [21, 28, 1, 'telapak (cm)']}, SATUAN = {Tinggi: ' cm', Telapak: ' cm', Angkutan: '', Sepatu: ''};
  buat('pasang', isi => {
    const N = Object.keys(SISWA), L = [0, 0], tanda = ['Catatan pertama', 'Catatan kedua'].map((t, j) => { isi.appendChild(el(`<p class="muted" style="margin:${j ? 12 : 0}px 0 6px;font-weight:600">${t}</p>`)); return segmen(isi, t, N, n => { L[j] = n; segar(); }); }), s = bidang(isi, 232, 'Gambar yang cocok untuk dua catatan yang dipilih'), kata = kabar(isi); s.style.marginTop = '12px';
    const angka = n => !!RUANG[n];
    function segar(){
      const [a, b] = L.map(i => N[i]);
      if(a === b){ s.innerHTML = teks(180, 100, 'Pilih dua catatan yang berbeda') + kecil(180, 124, 'supaya setiap siswa punya sepasang data'); kata(`Satu catatan saja disebut data <b>univariat</b>. Contohnya ${a.toLowerCase()} siswa pertama: ${typeof SISWA[a][0] === 'number' ? desimal(SISWA[a][0]) : SISWA[a][0]}${SATUAN[a]}.`); return lapor(isi, {jenis: ''}); }
      let jenis;
      if(angka(a) && angka(b)){
        const [p, q] = [RUANG[a], RUANG[b]], K = kotak({x: [p[0], p[1], a === 'Tinggi' ? 10 : 2], y: [q[0], q[1], b === 'Tinggi' ? 10 : 2], nx: p[3], ny: q[3]}); jenis = 'angka';
        s.innerHTML = K.dasar + SISWA[a].map((v, i) => bulat(K.X(v), K.Y(SISWA[b][i]))).join(''); kata('<b>Angka dan angka.</b> Setiap siswa menjadi satu titik. Gambar ini disebut diagram pencar.', 'ok');
      } else if(!angka(a) && !angka(b)){
        const A = [...new Set(SISWA[a])], C = [...new Set(SISWA[b])], w = 236 / C.length, h = 150 / A.length; jenis = 'label';
        s.innerHTML = C.map((c, j) => teks(106 + w * (j + .5), 34, c)).join('') + A.map((x, i) => teks(94, 50 + h * (i + .5) + 5, x, '', 'end') + C.map((c, j) => { const n = SISWA[a].filter((v, k) => v === x && SISWA[b][k] === c).length; return `<rect x="${r1(106 + w * j + 2)}" y="${r1(50 + h * i + 2)}" width="${r1(w - 4)}" height="${r1(h - 4)}" rx="8" fill="${D}" fill-opacity="${.08 + .16 * n}"/>` + teks(106 + w * (j + .5), 50 + h * (i + .5) + 6, n, 'font-size:18px'); }).join('')).join('');
        kata('<b>Label dan label.</b> Siswanya dihitung per pasangan, jadi bentuknya tabel silang.', 'ok');
      } else {
        const [n, l] = angka(a) ? [a, b] : [b, a], C = [...new Set(SISWA[l])], [x0, x1, , t] = RUANG[n], X = v => 80 + (v - x0) / (x1 - x0) * 268, h = 150 / C.length; jenis = 'campur';
        s.innerHTML = C.map((c, j) => teks(70, 30 + h * (j + .5) + 5, c, '', 'end') + ruas(80, 30 + h * (j + .5), 348, 30 + h * (j + .5), GARIS, 1) + SISWA[n].map((v, k) => SISWA[l][k] === c ? bulat(X(v), 30 + h * (j + .5)) : '').join('')).join('') + ruas(80, 190, 348, 190) + (n === 'Tinggi' ? [150, 160, 170, 180] : [22, 24, 26, 28]).map(v => kecil(X(v), 207, v)).join('') + kecil(348, 225, t, 'end');
        kata('<b>Label dan angka.</b> Angkanya dibandingkan per kelompok. Kalau datanya banyak, pakai box plot berdampingan.', 'ok');
      }
      lapor(isi, {jenis});
    }
    tanda.forEach(t => t(0)); segar();
  });
  misi('pasang', {angka: k => k.jenis === 'angka', label: k => k.jenis === 'label', campur: k => k.jenis === 'campur'});

  /* ---------- 4. memilah pembeli ke tabel silang (contoh) ---------- */
  buat('silang', isi => {
    const BARIS = ['Bawa botol', 'Tidak bawa'], KOLOM = ['Air', 'Teh', 'Jus'], ANTRE = [[0, 2], [1, 0], [0, 1], [0, 2], [1, 0], [1, 2], [0, 0], [0, 2], [1, 1], [0, 1], [1, 0], [0, 2]], T = [[0, 0, 0], [0, 0, 0]]; let n = 0, salah = false, pilih = null;
    const s = bidang(isi, 236, 'Tabel silang dua baris dan tiga kolom. Ketuk sel yang cocok untuk setiap pembeli.'), kata = kabar(isi), X = j => 104 + 62 * j, Y = i => 96 + 48 * i;
    const ketuk = (i, j) => { if(n < 12){ const [a, b] = ANTRE[n]; salah = a !== i || b !== j; if(!salah){ T[i][j]++; n++; } } else pilih = [i, j]; segar(); s.querySelector(`[data-sel="${i}${j}"]`).focus(); };
    function segar(){
      const usai = n === 12, L = usai ? null : ANTRE[n]; let o = usai ? teks(180, 34, 'Semua pembeli sudah masuk tabel') + kecil(180, 54, 'Ketuk sebuah sel untuk membaca bagiannya') : `<rect x="40" y="6" width="280" height="50" rx="12" fill="${J}" fill-opacity=".14" stroke="${J}" stroke-width="1.6"/>` + kecil(180, 25, `Pembeli ke-${n + 1} dari 12`) + teks(180, 46, `${BARIS[L[0]]}, membeli ${KOLOM[L[1]].toLowerCase()}`);
      o += KOLOM.map((k, j) => teks(X(j) + 29, 86, k)).join('') + kecil(X(3) + 28, 86, 'Jumlah') + BARIS.map((b, i) => teks(96, Y(i) + 27, b, 'font-size:13px', 'end') + KOLOM.map((k, j) => { const aktif = pilih && pilih[0] === i && pilih[1] === j; return `<g data-sel="${i}${j}" tabindex="0" role="button" aria-label="${b}, ${k}: ${T[i][j]}" style="cursor:pointer"><rect x="${X(j) + 2}" y="${Y(i) + 2}" width="58" height="44" rx="9" fill="${aktif ? J : D}" fill-opacity="${aktif ? .3 : .1}" stroke="${aktif ? J : D}" stroke-width="${aktif ? 2.4 : 1.2}"/>${teks(X(j) + 31, Y(i) + 31, T[i][j], 'font-size:19px')}</g>`; }).join('') + kecil(X(3) + 28, Y(i) + 30, jumlah(T[i]))).join('');
      o += kecil(96, 214, 'Jumlah', 'end') + KOLOM.map((k, j) => kecil(X(j) + 31, 214, T[0][j] + T[1][j])).join('') + kecil(X(3) + 28, 214, n); s.innerHTML = o;
      s.querySelectorAll('[data-sel]').forEach(g => { const [i, j] = g.dataset.sel; g.onclick = () => ketuk(+i, +j); g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); ketuk(+i, +j); } }; });
      const v = pilih && T[pilih[0]][pilih[1]];
      if(salah) kata('Belum cocok. Barisnya menunjukkan botol, kolomnya menunjukkan minuman.', 'no'); else if(!usai) kata(n ? 'Cocok. Lanjut ke pembeli berikutnya.' : 'Baca kartunya, lalu ketuk selnya.');
      else kata(pilih ? `Baris ${pilih[0] + 1}, kolom ${pilih[1] + 1} berisi ${v}. Bagiannya ${v} dari 12, yaitu <b>${desimal(100 * v / 12, 1)}%</b> dari semua pembeli.` : 'Sekarang cari sel yang berisi seperempat dari semua pembeli.', pilih && v === 3 ? 'ok' : '');
      lapor(isi, {n, v});
    }
    segar();
  });
  misi('silang', {urut: k => k.n === 12, seperempat: k => k.n === 12 && k.v === 3});

  /* ---------- 5. dua kelompok yang tidak sama besar (contoh) ---------- */
  buat('kelompok', isi => {
    const s = bidang(isi, 196, 'Dua batang 100 persen: bagian anak dan bagian dewasa yang memilih rasa cokelat'), k = kendali(isi), a = geser(k, 'Anak yang memilih cokelat', [0, 80, 2, 40], v => v + ' dari 80', segar), b = geser(k, 'Dewasa yang memilih cokelat', [0, 40, 1, 10], v => v + ' dari 40', segar), angka = hasil(isi, ['Persen anak', 'Persen dewasa', 'Selisihnya']), kata = kabar(isi);
    function segar(){
      const pa = a.v / 80, pb = b.v / 40, beda = Math.abs(pa - pb) * 100, W = 340;
      s.innerHTML = [['80 anak', a.v, 80, pa], ['40 dewasa', b.v, 40, pb]].map(([t, v, n, p], i) => { const y = 30 + 82 * i, w = W * p; return teks(10, y - 9, t, '', 'start') + `<rect x="10" y="${y}" width="${W}" height="42" rx="6" fill="${J}" fill-opacity=".4"/><rect x="10" y="${y}" width="${r1(w)}" height="42" rx="6" fill="${D}"/>` + (w > 60 ? teks(10 + w / 2, y + 27, desimal(100 * p, 1) + '%', 'fill:#fff;stroke:none') : '') + (W - w > 60 ? teks(10 + (W + w) / 2, y + 27, desimal(100 - 100 * p, 1) + '%', 'stroke:none') : ''); }).join('') + `<rect x="60" y="172" width="13" height="13" rx="3" fill="${D}"/>` + kecil(79, 184, 'cokelat', 'start') + `<rect x="190" y="172" width="13" height="13" rx="3" fill="${J}" fill-opacity=".4"/>` + kecil(209, 184, 'vanila', 'start');
      angka(desimal(100 * pa, 1) + '%', desimal(100 * pb, 1) + '%', desimal(beda, 1) + ' poin');
      const tipu = a.v > b.v && pa < pb; kata(beda < 1e-9 ? 'Persentasenya sama, jadi <b>tidak ada asosiasi</b> antara umur dan rasa.' : tipu ? `Anak yang memilih cokelat lebih banyak (${a.v} orang), tetapi <b>bagiannya lebih kecil</b>.` : beda < 10 ? 'Persentasenya hampir sama. Asosiasinya lemah.' : 'Persentasenya berbeda, jadi <b>ada asosiasi</b> antara umur dan rasa.', beda < 1e-9 || tipu ? 'ok' : ''); lapor(isi, {beda, tipu, pa});
    }
    segar();
  });
  misi('kelompok', {sama: k => k.beda < 1e-9 && k.pa > 0 && k.pa < 1, tipu: k => k.tipu});

  /* ---------- 6. tujuh titik yang bisa disusun ---------- */
  buat('titik', isi => {
    const P = [5, 8, 3, 6, 2, 7, 4].map((y, i) => [i + 1, y]), s = bidang(isi, 214, 'Tujuh titik yang bisa digeser naik turun'), K = kotak({x: [0, 8, 1], y: [0, 10, 2], nx: '', ny: 'y'}), [, atas] = lapis(s, K.dasar), L = P.map((_, i) => pegangan(s, K, P, i, [0, 10, .5], segar)), kata = kabar(isi);
    tombol(isi, ['Acak lagi', () => { P.forEach((p, i) => { p[1] = [5, 8, 3, 6, 2, 7, 4][i]; }); L.forEach(f => f()); segar(); }]);
    function segar(){
      const R = ringkas(P), q = mutuParabola(P), lengkung = Math.abs(R.r) < .5 && q >= .85 && R.vy > .5, kuat = Math.abs(R.r) >= .9, datar = R.vy < .05; atas.innerHTML = kuat ? K.potong(K.garis(R.a, R.b, H, 3, 'stroke-dasharray="7 5"')) : '';
      kata(datar ? 'Semua titik sama tinggi. Nilai y tidak berubah saat x berubah.' : lengkung ? '<b>Polanya melengkung.</b> Hubungannya ada, tetapi bukan garis lurus.' : kuat ? `Arahnya <b>${R.r > 0 ? 'positif' : 'negatif'}</b>, bentuknya linear, dan hubungannya <b>kuat</b>.` : `Arahnya ${sebutan(R.r)}.`.replace('Arahnya hampir', 'Hampir'), kuat || lengkung ? 'ok' : ''); lapor(isi, {r: R.r, lengkung});
    }
    segar();
  });
  misi('titik', {naik: k => k.r >= .9, turun: k => k.r <= -.9, lengkung: k => k.lengkung});

  /* ---------- 8. persegi panjang bertanda dari titik rata-rata (contoh) ---------- */
  buat('kuadran', isi => {
    const P = [2, 4, 3, 6, 5].map((y, i) => [i + 1, y]), s = bidang(isi, 232, 'Lima titik dan persegi panjang dari titik rata-rata ke setiap titik'), sumbu = mm => kotak({x: [0, 6, 1], y: [0, 8, 2], nx: 'jarak dari lampu (dm)', ny: `tinggi (${mm ? 'mm' : 'cm'})`, kali: mm ? 10 : 1}), K = sumbu(false), [dasar, atas] = lapis(s, K.dasar); let mm = false; P.forEach((_, i) => pegangan(s, K, P, i, [0, 8, 1], segar, TINTA));
    tombol(isi, ['Ubah tinggi ke mm', b => { mm = !mm; dasar.innerHTML = sumbu(mm).dasar; b.textContent = mm ? 'Kembali ke cm' : 'Ubah tinggi ke mm'; segar(); }]); const angka = hasil(isi, ['Jumlah luas biru', 'Jumlah luas jingga', 'Kovarians']), kata = kabar(isi);
    function segar(){
      const R = ringkas(P), k = mm ? 10 : 1, L = P.map(([x, y]) => (x - R.mx) * (y - R.my)), plus = jumlah(L.filter(v => v > 0)), minus = jumlah(L.filter(v => v < 0)), c = +R.cov.toFixed(6);
      atas.innerHTML = P.map(([x, y], i) => { return L[i] ? `<rect x="${r1(K.X(Math.min(x, R.mx)))}" y="${r1(K.Y(Math.max(y, R.my)))}" width="${r1(Math.abs(K.X(x) - K.X(R.mx)))}" height="${r1(Math.abs(K.Y(y) - K.Y(R.my)))}" fill="${L[i] > 0 ? D : J}" fill-opacity=".2" stroke="${L[i] > 0 ? D : J}" stroke-width="1.6"/>` : ''; }).join('') + ruas(K.X(R.mx), 16, K.X(R.mx), 190, H, 1.8, 'stroke-dasharray="5 4"') + ruas(44, K.Y(R.my), 348, K.Y(R.my), H, 1.8, 'stroke-dasharray="5 4"');
      angka(desimal(plus * k, 1), desimal(-minus * k, 1), desimal(c * k));
      kata(mm ? c ? 'Gambarnya sama, tetapi kovariansnya sepuluh kali lipat. Besarnya bergantung pada satuannya.' : 'Sepuluh kali nol tetap nol. Geser satu titik, lalu ganti satuannya lagi.' : c > 0 ? 'Biru lebih luas, jadi kovariansnya <b>positif</b>.' : c < 0 ? 'Jingga lebih luas, jadi kovariansnya <b>negatif</b>.' : 'Biru dan jingga sama luas, jadi kovariansnya <b>nol</b>.', mm || c <= 0 ? 'ok' : ''); lapor(isi, {c, mm, vy: R.vy});
    }
    segar();
  });
  misi('kuadran', {negatif: k => k.c < 0, nol: k => k.c === 0 && k.vy > 0, satuan: k => k.mm && k.c !== 0});

  /* ---------- 9. menebak r ---------- */
  buat('tebakr', isi => {
    const SOAL = [.8, -.5, .2, -.9, .6, 0, .95, -.2, .4, -.75], s = bidang(isi, 214, 'Tiga puluh titik yang korelasinya ditebak'); let n = 0, buka = false, dekat = 0, P;
    const k = kendali(isi), g = geser(k, 'Tebakanmu', [-1, 1, .05, 0], v => 'r = ' + desimal(v), () => {}), [cek, baru] = tombol(isi, ['Periksa', () => { if(buka) return; buka = true; if(Math.abs(g.v - SOAL[n]) <= .2001) dekat++; segar(); }], ['Titik berikutnya', () => { n = (n + 1) % SOAL.length; buka = false; susun(); segar(); }]), kata = kabar(isi);
    // titik acak yang korelasinya dibuat tepat sama dengan soalnya
    function susun(){
      let b = 97 + 31 * n; const acak = () => { b = (b * 16807) % 2147483647; return b / 2147483647; }, baku = L => { const m = rata(L), d = Math.sqrt(rata(L.map(v => (v - m) ** 2))); return L.map(v => (v - m) / d); }; for(let i = 0; i < 9; i++) acak();
      const u = baku(Array.from({length: 30}, () => acak() + acak() + acak())), w0 = baku(Array.from({length: 30}, () => acak() + acak() + acak())), c = rata(u.map((v, i) => v * w0[i])), w = baku(w0.map((v, i) => v - c * u[i])), r = SOAL[n]; P = u.map((v, i) => [v, r * v + Math.sqrt(1 - r * r) * w[i]]);
    }
    function segar(){
      s.innerHTML = `<rect x="40" y="6" width="280" height="202" rx="8" fill="var(--surface-2)"/>` + ruas(52, 196, 308, 196) + ruas(52, 196, 52, 16) + P.map(([x, y]) => bulat(180 + 46 * x, 106 - 33 * y, D, 5)).join(''); cek.disabled = buka;
      const r = SOAL[n], ya = Math.abs(g.v - r) <= .2001; kata(!buka ? 'Lihat arahnya dulu, lalu kerapatannya. Geser tebakanmu dan tekan Periksa.' : `${ya ? '<b>Dekat sekali.</b>' : 'Masih jauh.'} Yang benar <b>r = ${desimal(r)}</b>, ${sebutan(r)}. Tebakan yang dekat: ${dekat}.`, buka ? ya ? 'ok' : 'no' : ''); lapor(isi, {dekat});
    }
    susun(); segar();
  });
  misi('tebakr', {satu: k => k.dekat >= 1, tiga: k => k.dekat >= 3});

  /* ---------- 7. bangau dan bayi di 17 negara Eropa ----------
     Data sungguhan: jurnal Teaching Statistics 22(2), Juni 2000, halaman 36–38, Tabel 1.
     [luas (km²), pasang bangau, kelahiran per tahun (ribu)] */
  const NEGARA = [[28750, 100, 83], [83860, 300, 87], [30520, 1, 118], [111000, 5000, 117], [43100, 9, 59], [544000, 140, 774], [357000, 3300, 901], [132000, 2500, 106], [41900, 4, 188], [93000, 5000, 124], [301280, 5, 551], [312680, 30000, 610], [92390, 1500, 120], [237500, 5000, 367], [504750, 8000, 439], [41290, 150, 82], [779450, 25000, 1576]];
  buat('bangau', isi => {
    const M = [
      {n: 'Bangau dan bayi', P: NEGARA.map(([, s, b]) => [s / 1000, b]), x: [0, 32, 8], y: [0, 1600, 400], nx: 'pasang bangau (ribu)', ny: 'bayi per tahun (ribu)', k: 'Negara yang bangaunya banyak cenderung punya banyak kelahiran. Lalu apa sebabnya?'},
      {n: 'Luas dan bangau', P: NEGARA.map(([l, s]) => [l / 1000, s / 1000]), x: [0, 800, 200], y: [0, 32, 8], nx: 'luas (ribu km²)', ny: 'pasang bangau (ribu)', k: 'Negara yang luas punya lebih banyak tempat untuk bangau.'},
      {n: 'Luas dan bayi', P: NEGARA.map(([l, , b]) => [l / 1000, b]), x: [0, 800, 200], y: [0, 1600, 400], nx: 'luas (ribu km²)', ny: 'bayi per tahun (ribu)', k: 'Negara yang luas juga punya lebih banyak penduduk, jadi lebih banyak kelahiran.'},
      {n: 'Per 1.000 km²', P: NEGARA.map(([l, s, b]) => [s / l * 1000, b / l * 1000]), x: [0, 100, 25], y: [0, 5, 1], nx: 'pasang bangau per 1.000 km²', ny: 'bayi (ribu) per 1.000 km²', k: 'Setelah luasnya disamakan, korelasi positifnya hilang.'}];
    const lihat = new Set(), pilih = segmen(isi, 'Pasangan data', M.map(m => m.n), segar), s = bidang(isi, 232, 'Diagram pencar 17 negara Eropa'), angka = hasil(isi, ['Korelasi (r)', 'Artinya']), kata = kabar(isi); s.style.marginTop = '12px';
    function segar(i){ const m = M[i], K = kotak({...m, kiri: 50}), r = ringkas(m.P).r; lihat.add(i); s.innerHTML = K.dasar + m.P.map(([x, y]) => bulat(K.X(x), K.Y(y), i === 3 ? H : D)).join(''); angka(desimal(r), sebutan(r)); kata(m.k, i === 3 ? 'ok' : ''); lapor(isi, {i, luas: lihat.has(1) && lihat.has(2)}); }
    pilih(0); segar(0);
  });
  misi('bangau', {luas: k => k.luas, adil: k => k.i === 3});

  /* ---------- 10 dan 12. latihan basket: jam per minggu dan lemparan masuk dari 10 (contoh) ----------
     garis best-fit ŷ = 1,4 + 1,2x; jumlah kuadrat jaraknya 3,6; dari rata-ratanya 18 */
  const BASKET = [[1, 2], [2, 5], [3, 4], [4, 7], [5, 7]], RUANGB = {x: [0, 6, 1], y: [0, 10, 2], nx: 'latihan per minggu (jam)', ny: 'lemparan masuk'};
  const persegi = (K, [x, y], f) => { const t = Math.abs(K.Y(y) - K.Y(f)), X = K.X(x); return `<rect x="${r1(X)}" y="${r1(Math.min(K.Y(y), K.Y(f)))}" width="${r1(t)}" height="${r1(t)}" fill="${J}" fill-opacity=".25" stroke="${J}" stroke-width="1.6"/>`; };
  buat('garis', isi => {
    const K = kotak(RUANGB), s = bidang(isi, 232, 'Lima titik dan sebuah garis yang bisa diatur, dengan persegi dari jarak setiap titik ke garisnya'), k = kendali(isi), m = geser(k, 'Kemiringan garis', [-1, 3, .1, -.5], v => desimal(v, 1), segar), t = geser(k, 'Tinggi garis di x = 3', [1, 9, .2, 7], v => desimal(v, 1), segar), angka = hasil(isi, ['Jumlah jarak tegak', 'Jumlah luas persegi']), kata = kabar(isi);
    function segar(){
      const f = x => t.v + m.v * (x - 3), E = BASKET.map(([x, y]) => y - f(x)), e = +jumlah(E).toFixed(6), q = +jumlah(E.map(v => v * v)).toFixed(6), pas = q <= 3.75;
      s.innerHTML = K.dasar + K.potong(BASKET.map(p => persegi(K, p, f(p[0]))).join('') + K.garis(t.v - 3 * m.v, m.v, pas ? H : TINTA)) + BASKET.map(([x, y]) => bulat(K.X(x), K.Y(y))).join('') + `<circle cx="${K.X(3)}" cy="${K.Y(5)}" r="6" fill="var(--surface)" stroke="${H}" stroke-width="3"/>`;
      angka(desimal(e, 1), desimal(q)); kata(pas ? 'Ini garis <b>best-fit</b>. Persegi jingganya tidak bisa lebih kecil lagi.' : e === 0 ? 'Jumlah jaraknya nol, karena yang di atas dan di bawah garis saling menghapus. Perseginya belum tentu paling kecil.' : 'Kecilkan jumlah luas persegi jingga. Lingkaran hijau adalah titik rata-rata.', pas ? 'ok' : ''); lapor(isi, {e, q});
    }
    segar();
  });
  misi('garis', {nol: k => k.e === 0 && k.q > 10, kecil: k => k.q <= 3.75});

  buat('jelas', isi => {
    const K = kotak({...RUANGB, atas: 58, bawah: 220}), s = bidang(isi, 262, 'Lima titik, garis yang diputar dari mendatar, dan batang persen yang sudah dijelaskan'), k = kendali(isi), m = geser(k, 'Kemiringan garis', [0, 2, .05, 0], v => desimal(v), segar), angka = hasil(isi, ['Kuadrat yang tersisa', 'Sudah dijelaskan']), kata = kabar(isi);
    function segar(){
      const q = +jumlah(BASKET.map(([x, y]) => (y - 5 - m.v * (x - 3)) ** 2)).toFixed(6), p = 1 - q / 18, pas = q < 3.601, w = 304 * jepit(p, 0, 1);
      s.innerHTML = K.dasar + K.potong(BASKET.map(b => persegi(K, b, 5 + m.v * (b[0] - 3))).join('') + ruas(44, K.Y(5), 348, K.Y(5), SAMAR, 2, 'stroke-dasharray="5 4"') + K.garis(5 - 3 * m.v, m.v, pas ? H : TINTA)) + BASKET.map(([x, y]) => bulat(K.X(x), K.Y(y))).join('') + `<rect x="44" y="8" width="304" height="26" rx="6" fill="${J}" fill-opacity=".4"/><rect x="44" y="8" width="${r1(w)}" height="26" rx="6" fill="${H}"/>` + (w > 50 ? teks(44 + w / 2, 26, desimal(100 * p, 0) + '%', 'fill:#fff;stroke:none') : '') + (304 - w > 110 ? teks(44 + (304 + w) / 2, 26, `tersisa ${desimal(100 - 100 * p, 0)}%`, 'stroke:none') : '');
      angka(desimal(q) + ' dari 18', desimal(100 * p, 0) + '%'); kata(!m.v ? 'Garis mendatar ini hanya menebak rata-rata, 5 lemparan, untuk semua orang.' : pas ? 'Tidak bisa lebih kecil lagi. Garis best-fit menjelaskan <b>80%</b> variasinya, jadi r²&nbsp;=&nbsp;0,8.' : m.v < 1.2 ? 'Perseginya mengecil. Teruskan.' : 'Terlalu curam. Perseginya membesar lagi.', pas ? 'ok' : ''); lapor(isi, {q});
    }
    segar();
  });
  misi('jelas', {separuh: k => k.q >= 8.5 && k.q <= 9.5, habis: k => k.q < 3.601});

  /* ---------- 11. empat kelompok data Anscombe: jurnal The American Statistician 27(1), 1973 ---------- */
  const AX = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], ANSCOMBE = [[AX, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]], [AX, [9.14, 8.14, 8.74, 8.77, 9.26, 8.1, 6.13, 3.1, 9.13, 7.26, 4.74]], [AX, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]], [[8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.5, 5.56, 7.91, 6.89]]].map(([x, y]) => x.map((v, i) => [v, y[i]]));
  buat('kuartet', isi => {
    let i = 0, sisa = false; const pilih = segmen(isi, 'Kelompok data', ['Data 1', 'Data 2', 'Data 3', 'Data 4'], n => { i = n; segar(); }), s = bidang(isi, 232, 'Diagram pencar atau plot residual satu dari empat kelompok data'); s.style.marginTop = '12px'; tombol(isi, ['Lihat plot residual', b => { sisa = !sisa; b.textContent = sisa ? 'Lihat diagram pencar' : 'Lihat plot residual'; segar(); }]); const angka = hasil(isi, ['Garis best-fit', 'Korelasi (r)']), kata = kabar(isi);
    function segar(){
      const P = ANSCOMBE[i], R = ringkas(P), K = kotak(sisa ? {x: [2, 20, 4], y: [-4, 4, 2], nx: 'x', ny: 'residual'} : {x: [2, 20, 4], y: [0, 14, 2], nx: 'x', ny: 'y'}), e = ([x, y]) => y - R.a - R.b * x;
      s.innerHTML = K.dasar + (sisa ? ruas(44, K.Y(0), 348, K.Y(0), H, 2.6) + P.map(p => ruas(K.X(p[0]), K.Y(0), K.X(p[0]), K.Y(e(p)), J, 2) + bulat(K.X(p[0]), K.Y(e(p)))).join('') : K.potong(K.garis(R.a, R.b, H)) + P.map(p => ruas(K.X(p[0]), K.Y(p[1]), K.X(p[0]), K.Y(R.a + R.b * p[0]), J, 2) + bulat(K.X(p[0]), K.Y(p[1]))).join(''));
      angka(`ŷ = ${desimal(R.a, 1)} + ${desimal(R.b, 1)}x`, desimal(R.r)); kata(sisa ? ['Residualnya naik turun tanpa pola. Garis lurus cocok.', 'Residualnya melengkung. Garis lurus <b>tidak cocok</b> untuk data ini.', 'Satu residual jauh lebih besar. Ada satu pencilan yang menarik garisnya.', 'Satu titik sendirian di kanan. Kemiringan garisnya ditentukan titik itu saja.'][i] : 'Persamaan dan r-nya sama di keempat data. Bandingkan gambarnya.', sisa ? i ? 'no' : 'ok' : ''); lapor(isi, {i, sisa});
    }
    pilih(0); segar();
  });
  misi('kuartet', {acak: k => k.sisa && k.i === 0, lengkung: k => k.sisa && k.i === 1, sendiri: k => k.sisa && k.i === 3});

  /* ---------- 13. tinggi seorang anak umur 6 sampai 12 tahun (contoh); garis best-fit ŷ = 80 + 6x ---------- */
  const TINGGI = [117, 121, 128, 134, 139, 147, 152].map((y, i) => [i + 6, y]);
  buat('jangkauan', isi => {
    const K = kotak({x: [0, 40, 10], y: [0, 350, 50], nx: 'umur (tahun)', ny: 'tinggi (cm)'}), s = bidang(isi, 232, 'Tinggi anak umur 6 sampai 12 tahun dan garis yang diteruskan sampai umur 40'), k = kendali(isi), g = geser(k, 'Umur', [2, 40, .5, 15], v => desimal(v, 1) + ' tahun', segar), angka = hasil(isi, ['Ramalan tinggi', 'Jenis ramalan']), kata = kabar(isi);
    function segar(){
      const x = g.v, y = 80 + 6 * x, dalam = x >= 6 && x <= 12, w = dalam ? H : B;
      s.innerHTML = K.dasar + `<rect x="${K.X(6)}" y="16" width="${r1(K.X(12) - K.X(6))}" height="174" fill="${H}" fill-opacity=".14"/>` + ruas(44, K.Y(272), 348, K.Y(272), SAMAR, 1.6, 'stroke-dasharray="4 4"') + kecil(50, K.Y(272) - 6, 'manusia tertinggi: 272 cm', 'start') + K.potong(ruas(K.X(6), K.Y(116), K.X(12), K.Y(152), TINTA, 3) + ruas(K.X(0), K.Y(80), K.X(6), K.Y(116), TINTA, 2, 'stroke-dasharray="6 5"') + ruas(K.X(12), K.Y(152), K.X(40), K.Y(320), TINTA, 2, 'stroke-dasharray="6 5"')) + TINGGI.map(p => bulat(K.X(p[0]), K.Y(p[1]), D, 4.5)).join('') + ruas(K.X(x), 190, K.X(x), K.Y(y), w, 2) + bulat(K.X(x), K.Y(y), w, 7);
      angka(desimal(y, 0) + ' cm', dalam ? 'interpolasi' : 'ekstrapolasi'); kata(dalam ? 'Umurnya di dalam jangkauan data, jadi ramalannya masuk akal.' : y > 272 ? 'Ramalannya melewati <b>manusia tertinggi yang pernah tercatat</b>.' : 'Umurnya di luar jangkauan data. Belum tentu pertumbuhannya masih sama.', dalam ? 'ok' : 'no'); lapor(isi, {x});
    }
    segar();
  });
  misi('jangkauan', {dalam: k => k.x === 8.5, rekor: k => k.x === 32.5});

  buat('pencilan', isi => {
    const TETAP = [[1, 4], [1.5, 2], [2, 5], [2.5, 3], [3, 1.5], [3.5, 4.5], [4, 2.5], [4.5, 4]], K = kotak({x: [0, 12, 2], y: [0, 12, 2], nx: 'luas toko (puluh m²)', ny: 'pembeli per jam (puluh)'}), s = bidang(isi, 232, 'Delapan warung tanpa arah, satu titik P yang bisa digeser, dan garis best-fit'), k = kendali(isi), x = geser(k, 'Letak mendatar P', [0, 12, .5, 3], v => desimal(v, 1), segar), y = geser(k, 'Letak tegak P', [.5, 12, .5, 3], v => desimal(v, 1), segar), angka = hasil(isi, ['r tanpa P', 'r dengan P']), kata = kabar(isi), r0 = ringkas(TETAP).r;
    function segar(){
      const P = [...TETAP, [x.v, y.v]], R = ringkas(P), a = Math.abs(R.r); s.innerHTML = K.dasar + K.potong(K.garis(R.a, R.b, a >= .7 ? B : H)) + TETAP.map(p => bulat(K.X(p[0]), K.Y(p[1]))).join('') + bulat(K.X(x.v), K.Y(y.v), J, 11) + teks(K.X(x.v), K.Y(y.v) + 5, 'P', 'fill:var(--surface);stroke:none');
      angka(desimal(r0), desimal(R.r)); kata(a >= .7 ? `Korelasinya terlihat ${sebutan(R.r)}, padahal hanya <b>satu titik</b> yang membuatnya.` : x.v > 7 ? a > .3 ? `Garisnya ikut berputar. Korelasinya terlihat <b>${sebutan(R.r)}</b> hanya karena P.` : 'P jauh ke samping. Sekarang geser naik atau turun, lalu lihat garisnya berputar.' : 'P masih dekat dengan titik lain, jadi garisnya hampir tidak berubah.', a >= .7 ? 'no' : ''); lapor(isi, {r: R.r});
    }
    segar();
  });
  misi('pencilan', {semu: k => k.r >= .7, balik: k => k.r <= -.5});
})();
