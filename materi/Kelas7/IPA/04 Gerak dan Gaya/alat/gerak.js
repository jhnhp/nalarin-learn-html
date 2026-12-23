/* Alat untuk pelajaran 1–3 Gerak dan Gaya: jejak langkah, spidometer, dan meniru grafik jarak terhadap waktu. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_gerak.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--muted)" ${a}>${t}</text>`;

  /* ---------- 1. jarak dan perpindahan: berjalan di peta berpetak, satu petak 10 m ---------- */
  buat('jejak', isi => {
    const P = 36, X0 = 18, Y0 = 14, KOLOM = 9, BARIS = 6, x = i => X0 + i * P, y = j => Y0 + (BARIS - j) * P;
    const s = bidang(isi, 246, 'Peta berpetak dengan jejak langkah dan panah perpindahan. Angkanya ada di bawah peta.');
    const [, atas] = lapis(s, `<image href="${GAMBAR}peta-kota.webp" width="360" height="246"/>`); let jalur;
    const tombol = el('<div class="deret" style="justify-content:center"></div>'); isi.appendChild(tombol);
    const LANGKAH = [['← Barat', -1, 0], ['↑ Utara', 0, 1], ['↓ Selatan', 0, -1], ['Timur →', 1, 0]];
    LANGKAH.forEach(([n, dx, dy]) => { const b = el(`<button type="button" class="btn sm">${n}</button>`); b.onclick = () => maju(dx, dy); tombol.appendChild(b); });
    const ulang = el('<button type="button" class="btn sm">Ulang</button>'); ulang.onclick = () => { jalur = [[4, 2]]; gambar(); }; tombol.appendChild(ulang);
    const isiAngka = hasil(isi, ['Jarak', 'Perpindahan']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function maju(dx, dy){
      const [a, b] = jalur[jalur.length - 1], i = a + dx, j = b + dy;
      if(i < 0 || i > KOLOM || j < 0 || j > BARIS) return Alat.goyang(s);
      jalur.push([i, j]); gambar();
    }
    function gambar(){
      const [a, b] = jalur[0], [i, j] = jalur[jalur.length - 1], jarak = 10 * (jalur.length - 1), pindah = 10 * Math.hypot(i - a, j - b);
      const garis = `<path d="M${jalur.map(q => x(q[0]) + ' ' + y(q[1])).join('L')}" fill="none" stroke-linejoin="round" stroke-linecap="round"`; let o = `${garis} stroke="#fff" stroke-width="8"/>${garis} stroke="${BIRU}" stroke-width="4"/>`;
      if(pindah) o += panahTepi(x(a), y(b), x(i), y(j), JINGGA, 4.5);
      o += `<circle cx="${x(a)}" cy="${y(b)}" r="7" fill="#fff" stroke="#0a0f2c" stroke-width="2.5"/>`;
      if(!pindah) o += `<circle cx="${x(i)}" cy="${y(j)}" r="4" fill="#0a0f2c"/>`;
      atas.innerHTML = o;
      const arah = [j > b ? 'utara' : j < b ? 'selatan' : '', i > a ? 'timur' : i < a ? 'barat' : ''].filter(Boolean).join(' dan ');
      isiAngka(jarak + ' m', tulis(pindah, pindah % 1 ? 1 : 0) + ' m');
      kabar.innerHTML = !jarak ? 'Titik putih adalah tempatmu mulai. Melangkahlah ke mana saja.' : pindah ? `Kamu sekarang di sebelah ${arah} titik awal.` : '<b>Kamu kembali ke titik awal.</b> Jaraknya terus bertambah, tetapi perpindahannya nol.';
      lapor(isi, {jarak, pindah});
    }
    ulang.onclick();
  });
  misi('jejak', {
    lurus: k => k.jarak >= 30 && Math.abs(k.jarak - k.pindah) < 1e-6,
    lima: k => k.jarak === 70 && Math.abs(k.pindah - 50) < 1e-6,
    pulang: k => k.jarak >= 80 && k.pindah === 0,
  });

  /* ---------- 2. m/s dan km/jam ---------- */
  buat('spidometer', isi => {
    const s = bidang(isi, 282, 'Spidometer dalam km/jam dan jalan yang memperlihatkan jarak tempuh dalam satu detik. Angkanya ada di bawah gambar.');
    const CX = 180, CY = 150, R = 112, MAKS = 120, sudut = k => Math.PI * (1 - k / MAKS), di = (k, r) => [CX + r * Math.cos(sudut(k)), CY - r * Math.sin(sudut(k))].map(v => v.toFixed(1));
    // jalan digambar 8,57 satuan per meter, dan mobilnya 38 satuan (sekitar 4,4 m), jadi panjangnya sebanding dengan jaraknya
    const X = m => 24 + m * 300 / 35, JALAN = 246, mobil = `<image href="${GAMBAR}mobil.webp" x="-22" y="-22.4" width="44" height="26"/>`;
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}spidometer.webp" width="360" height="210"/><image href="${GAMBAR}lintasan-jalan.webp" y="${JALAN - 17}" width="360" height="34"/><g opacity=".4" transform="translate(${X(0)} ${JALAN})">${mobil}</g><g class="mobil">${mobil}</g>`), maju = dasar.querySelector('.mobil');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const g = geser(kot, 'Kelajuan', [0, 33, 1, 4], v => v + ' m/s', gambar);
    const isiAngka = hasil(isi, ['Dalam 1 detik', 'Dalam 1 jam']);
    function gambar(){
      const v = g.v, k = v * 3.6; let o = `<path d="M${di(0, R)}A${R} ${R} 0 0 1 ${di(MAKS, R)}" fill="none" stroke="#3a425c" stroke-width="10"/>`;
      if(v) o += `<path d="M${di(0, R)}A${R} ${R} 0 0 1 ${di(k, R)}" fill="none" stroke="${HIJAU}" stroke-width="10"/>`;
      for(let q = 0; q <= MAKS; q += 10){ const besar = q % 20 === 0; o += `<path d="M${di(q, R - 8)}L${di(q, R - (besar ? 20 : 14))}" stroke="#fff" stroke-width="${besar ? 2.4 : 1.4}"/>`; if(besar){ const [a, b] = di(q, R - 34); o += teks(a, +b + 4.5, q, 'text-anchor="middle" style="fill:#fff"'); } }
      o += `<path d="M${CX} ${CY}L${di(k, R - 24)}" stroke="#ff6b4a" stroke-width="4" stroke-linecap="round"/><circle cx="${CX}" cy="${CY}" r="8" fill="#d6dae4"/>`;
      o += `<text x="${CX}" y="${CY + 34}" text-anchor="middle" font-size="20" font-weight="800" fill="#fff">${tulis(k, 1)} km/jam</text>`;
      for(let m = 0; m <= 35; m += 5) o += `<path d="M${X(m)} ${JALAN + 13}v6" stroke="var(--ink)" stroke-width="2"/>` + teks(X(m), JALAN + 32, m, 'text-anchor="middle"');
      maju.setAttribute('transform', `translate(${X(v)} ${JALAN})`); if(v > 6) o += panahTepi(X(0) + 22, JALAN - 9, X(v) - 22, JALAN - 9, HIJAU, 4); o += teks(348, 216, 'meter, setelah 1 detik', 'text-anchor="end"');
      atas.innerHTML = o; isiAngka(v + ' m', tulis(k, 1) + ' km'); lapor(isi, {v});
    }
    gambar();
  });
  misi('spidometer', {kampung: k => k.v === 8, kota: k => k.v === 13, tukar: k => k.v === 15});

  /* ---------- 3. meniru grafik jarak terhadap waktu ---------- */
  buat('tiru-grafik', isi => {
    const SOAL = [[3, 0, 3], [1, 2, 5], [5, 1, 0]], NAMA = ['satu', 'dua', 'tiga']; let n = 0, w = 12, henti = () => {};
    const tandai = segmen(isi, 'Pilih grafik', ['Grafik 1', 'Grafik 2', 'Grafik 3'], i => { n = i; diam(); });
    isi.appendChild(el(`<div class="kunci"><span><i style="--w:var(--muted)"></i>yang ditiru</span><span><i style="--w:${BIRU}"></i>gerakmu</span></div>`));
    const s = bidang(isi, 312, 'Jalan lurus dengan orang berjalan, dan grafik jarak terhadap waktu yang harus ditiru.');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const g = ['Detik 0–4', 'Detik 4–8', 'Detik 8–12'].map((t, i) => geser(kot, t, [0, 5, 1, [2, 2, 2][i]], v => v ? v + ' m/s' : 'berhenti', diam));
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan</button></div>'), tombol = baris.firstChild; isi.appendChild(baris);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const TANAH = 43, orang = 20 / 32, [dasar, atas] = lapis(s, `<image href="${GAMBAR}lintasan-jalan.webp" y="${TANAH - 17}" width="360" height="34"/>${sikap(GAMBAR + 'pejalan.webp', 32, 64, 8)}`), pejalan = dasar.querySelector('.sikap'), X = t => 40 + t / 12 * 300, Y = m => 272 - m / 40 * 186, letak = (v, t) => v.reduce((a, q, i) => a + q * Math.max(0, Math.min(4, t - 4 * i)), 0), jalan = m => 24 + m / 60 * 312;
    const cocok = () => g.every((q, i) => q.v === SOAL[n][i]);
    function diam(){ henti(); w = 12; gambar(); lapor(isi, {}); }
    tombol.onclick = () => { henti(); henti = gerakkan(4, t => { w = t * 3; gambar(); }, () => lapor(isi, {n, cocok: cocok()})); };
    function gambar(){
      const v = g.map(q => q.v), m = letak(v, w); let o = '';
      for(let k = 0; k <= Math.floor(w); k++) o += `<circle cx="${jalan(letak(v, k)).toFixed(1)}" cy="${TANAH + 7}" r="3.4" fill="${BIRU}" stroke="#fff" stroke-width="1.2"/>`;
      // satu ayunan kaki penuh (8 sikap) kira-kira 1,5 m
      pilihSikap(pejalan, Math.floor(m / 1.5 * 8) % 8); for(const [k, q] of [['x', jalan(m) - 16 * orang], ['y', TANAH - 61 * orang], ['width', 32 * orang], ['height', 64 * orang]]) pejalan.setAttribute(k, q);
      for(let k = 0; k <= 40; k += 10) o += `<path d="M40 ${Y(k)}H340" stroke="var(--line${k ? '' : '-2'})"/>` + teks(33, Y(k) + 4.5, k, 'text-anchor="end"');
      for(let k = 0; k <= 12; k += 4) o += `<path d="M${X(k)} ${Y(0)}V${Y(40)}" stroke="var(--line)"/>` + teks(X(k), Y(0) + 17, k, 'text-anchor="middle"');
      o += teks(4, 76, 'jarak (m)') + teks(340, Y(0) + 35, 'waktu (s)', 'text-anchor="end"');
      const garis = (d, sampai) => 'M' + [0, 4, 8, 12].filter(t => t < sampai).concat(sampai).map(t => `${X(t).toFixed(1)} ${Y(letak(d, t)).toFixed(1)}`).join('L');
      o += `<clipPath id="tiru-batas"><path d="M36 ${Y(41)}H346V276H36Z"/></clipPath><path d="${garis(SOAL[n], 12)}" fill="none" stroke="var(--muted)" stroke-width="8" stroke-opacity=".35" stroke-linejoin="round"/><g clip-path="url(#tiru-batas)"><path d="${garis(v, w)}" fill="none" stroke="${BIRU}" stroke-width="3" stroke-linejoin="round"/></g>`;
      atas.innerHTML = o; const pas = cocok(); kabar.className = 'kabar' + (pas && w === 12 ? ' ok' : '');
      kabar.innerHTML = w < 12 ? `Detik ke-${tulis(w, 1)}: sudah ${tulis(m, 0)} m.` : pas ? '<b>Garisnya berimpit.</b> Tekan Jalankan dan perhatikan jarak antartitik jejaknya.' : `Setelah 12 detik jaraknya ${m} m. Yang ditiru ${letak(SOAL[n], 12)} m.`;
    }
    tandai(0); gambar();
  });
  misi('tiru-grafik', Object.fromEntries(['satu', 'dua', 'tiga'].map((k, i) => [k, q => q.cocok && q.n === i])));
})();
