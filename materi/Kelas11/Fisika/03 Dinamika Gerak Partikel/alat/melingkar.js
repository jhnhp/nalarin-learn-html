/* Alat untuk pelajaran 10 sampai 13 Dinamika Gerak Partikel. Arti warnanya sama di seluruh bab:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_f11_dinamika_melingkar.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tengah = 'text-anchor="middle"', tebal = 'font-weight="700"';
  const satuan = (v, s, d = 0) => `${tulis(v, d)}\u00a0${s}`, bulat = v => Math.round(v * 1e6) / 1e6;
  const rapat = t => t.replace(/ /g, '\u00a0');   // hitungan pendek yang tidak boleh terpotong di ujung baris
  const tanda = (x, y, w, t) => `<path d="M${x} ${y - 4.5}h16" stroke="${w}" stroke-width="5"/>${teks(x + 22, y, t)}`;   // keterangan warna
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka]
  function grafik(x, y, w, h, tx, ty, judul, bawah){
    const X = v => x + (v - tx[0]) / (tx[1] - tx[0]) * w, Y = v => y + h - (v - ty[0]) / (ty[1] - ty[0]) * h; let o = '';
    for(let v = ty[0]; v <= ty[1] + 1e-9; v += ty[2]) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)" stroke-width="${v ? 1 : 1.6}"/>` + teks(x - 7, Y(v) + 4.5, tulis(v, ty[2] % 1 ? 1 : 0), 'text-anchor="end"');
    for(let v = tx[0]; v <= tx[1] + 1e-9; v += tx[2]) o += teks(X(v), y + h + 17, tulis(v, tx[2] % 1 ? 1 : 0), tengah);
    return {X, Y, html: `<path d="M${x} ${y}V${y + h}" stroke="var(--muted)" stroke-width="1.6"/>${o}${teks(x - 20, y - 10, judul, tebal)}${teks(x + w, y + h + 33, bawah, 'text-anchor="end"')}`};
  }
  const jalur = (g, titik, warna, lebar = 3) => titik.length > 1 ? `<path d="M${titik.map(([a, b]) => g.X(a).toFixed(1) + ' ' + g.Y(b).toFixed(1)).join('L')}" fill="none" stroke="${warna}" stroke-width="${lebar}" stroke-linejoin="round" stroke-linecap="round"/>` : '';

  /* ---------- 10. lontar martil dilihat dari atas: lepas di mana supaya masuk sektor? ---------- */
  buat('lontar', isi => {
    const M = 4, CX = 112, CY = 125, PM = 25, JARING = 92, LAMBAT = 1 / 3; let q = 0, x = 0, y = 0, fase = 'siap', jalur_ = '', hasilnya = '', henti = () => {};
    const s = bidang(isi, 250, 'Lapangan lontar martil dilihat dari atas, dengan atlet, kawat, dan bolanya. Hasil lemparannya ditulis di bawah gambar.');
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}lapangan-lontar.webp" width="360" height="250"/><g class="atlet"><image href="${GAMBAR}pelontar-atas.webp" x="-23" y="-23" width="46" height="46"/></g>`), atlet = dasar.querySelector('.atlet');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const v = geser(kot, 'Kecepatan bola', [10, 30, 5, 10], u => satuan(u, 'm/s'), ubah), r = geser(kot, 'Jarak bola ke pusat', [1, 2, .5, 2], u => satuan(u, 'm', u % 1 ? 1 : 0), ubah), p = geser(kot, 'Titik lepas', [0, 350, 10, 0], u => u + '°', ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Putar dan lepas</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Gaya tarik kawat', 'Percepatan ke pusat']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const F = () => M * v.v ** 2 / r.v, letak = a => [CX + r.v * PM * Math.cos(a), CY - r.v * PM * Math.sin(a)], rad = Math.PI / 180;
    function ubah(){ henti(); fase = 'siap'; jalur_ = hasilnya = ''; q = p.v * rad; [x, y] = letak(q); gambar(); lapor(isi, {v: v.v, r: r.v, F: F()}); }
    baris.firstChild.onclick = () => {
      henti(); const akhir = p.v * rad, w = v.v / r.v * LAMBAT, T = 2 * Math.PI / w, [x0, y0] = letak(akhir), ux = -Math.sin(akhir), uy = -Math.cos(akhir), cepat = v.v * PM * LAMBAT; fase = 'putar'; jalur_ = hasilnya = '';
      // jarak sampai menembus lingkaran jaring, lalu sampai ke tepi kanan lapangan
      const kena = Math.sqrt(JARING ** 2 - (r.v * PM) ** 2), jx = x0 + ux * kena, jy = y0 + uy * kena, sudut = Math.atan2(CY - jy, jx - CX) / rad, lolos = Math.abs(sudut) < 52, jauh = lolos ? (ux > .05 ? Math.min((366 - x0) / ux, uy ? Math.max((-8 - y0) / uy, (258 - y0) / uy) : 1e9) : kena) : kena, yTepi = y0 + uy * jauh;
      hasilnya = !lolos ? 'jaring' : x0 + ux * jauh > 355 && Math.abs(yTepi - CY) < 78 ? 'masuk' : 'luar';
      henti = gerakkan(T + jauh / cepat, t => {
        if(t < T){ q = akhir - 2 * Math.PI + w * t; [x, y] = letak(q); } else { fase = 'lepas'; q = akhir; const d = Math.min(jauh, cepat * (t - T)); x = x0 + ux * d; y = y0 + uy * d; jalur_ = `<path d="M${x0.toFixed(1)} ${y0.toFixed(1)}L${x.toFixed(1)} ${y.toFixed(1)}" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/>`; } gambar();
      }, () => { fase = 'usai'; x = x0 + ux * jauh; y = y0 + uy * jauh; gambar(); lapor(isi, {v: v.v, r: r.v, F: F(), masuk: hasilnya === 'masuk'}); });
    };
    function gambar(){
      const lepas = fase === 'lepas' || fase === 'usai', c = Math.cos(q), d = Math.sin(q), [lx, ly] = letak(p.v * rad); let o = '';
      atlet.setAttribute('transform', `translate(${CX} ${CY}) rotate(${(-q / rad).toFixed(1)})`);
      o += `<circle cx="${CX}" cy="${CY}" r="${r.v * PM}" fill="none" stroke="#1b2233" stroke-width="1.6" stroke-dasharray="4 4" opacity=".6"/><circle cx="${lx.toFixed(1)}" cy="${ly.toFixed(1)}" r="9" fill="none" stroke="#7c3aed" stroke-width="3"/>` + jalur_;
      if(!lepas) o += `<path d="M${(CX + 17 * c).toFixed(1)} ${(CY - 17 * d).toFixed(1)}L${x.toFixed(1)} ${y.toFixed(1)}" stroke="#1b2233" stroke-width="2"/>`;
      if(fase === 'putar') o += panahTepi(x, y, x - 34 * c * Math.min(1, r.v), y + 34 * d * Math.min(1, r.v), BIRU, 5);
      if(fase === 'putar' || fase === 'lepas'){ const a = fase === 'putar' ? q : p.v * rad; o += panahTepi(x, y, x - 40 * Math.sin(a), y - 40 * Math.cos(a), HIJAU, 5); }
      o += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="7" fill="#2b3448" stroke="#fff" stroke-width="2"/>`;
      atas.innerHTML = o; isiAngka(satuan(F(), 'N'), satuan(v.v ** 2 / r.v, 'm/s²'));
      const lurus = 'Setelah lepas, bola bergerak <b>lurus menyinggung lingkaran</b>', kata = fase === 'usai' ? hasilnya === 'masuk' ? `<b>Masuk sektor!</b> ${lurus}.` : hasilnya === 'jaring' ? `Kena jaring. ${lurus}, bukan searah kawatnya.` : `Keluar dari sektor. ${lurus}.` : fase === 'siap' ? 'Lingkaran ungu adalah titik lepasnya. Pilih tempatnya, lalu putar.' : fase === 'putar' ? 'Kawat menarik bola ke arah pusat, jadi arah geraknya terus berbelok.' : 'Kawatnya lepas. Tidak ada lagi gaya ke pusat.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    ubah();
  });
  misi('lontar', {sektor: k => k.masuk, empat: k => k.r === 2 && k.v === 20, kuat: k => k.F > 3000});

  /* ---------- 11. mobil di tikungan: gesekan dan kemiringan jalan ---------- */
  buat('tikungan', isi => {
    const R = 50, G = 10, M = 1000, OX = 180, OY = 214, PM = 3, CEPAT = 4, JALAN = [['Kering', .8], ['Basah', .45], ['Es', .05]]; let n = 0, mobil = null, jejak = [], akhir = '', henti = () => {};
    const tandai = segmen(isi, 'Keadaan jalan', JALAN.map(x => x[0]), i => { n = i; ubah(); });
    const s = bidang(isi, 314, 'Mobil di tikungan dilihat dari atas, dan potongan jalannya dilihat dari belakang mobil dengan panah gaya. Hasilnya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}tikungan-atas.webp" width="360" height="176"/><g class="potong"><path d="M-100 0H64V15H-100Z" fill="#5f6673"/><path d="M-100 13H64V25H-100Z" fill="#b08a5e"/><image href="${GAMBAR}mobil-belakang.webp" x="-34" y="-62.300" width="68" height="68"/></g>`), potong = dasar.querySelector('.potong');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const v = geser(kot, 'Kecepatan', [3, 30, 1, 12], u => satuan(u, 'm/s'), ubah), q = geser(kot, 'Kemiringan jalan', [0, 30, 2, 0], u => u + '°', ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Lewati tikungan</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Gaya ke pusat yang perlu', 'Paling besar yang ada']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function hitung(){
      const a = q.v * Math.PI / 180, t = Math.tan(a), m = JALAN[n][1], perlu = v.v ** 2 / R, maks = G * (t + m) / (1 - m * t), min = t > m ? G * (t - m) / (1 + m * t) : 0;
      const pakai = Math.max(min, Math.min(maks, perlu)), f = pakai * Math.cos(a) - G * Math.sin(a), N = G * Math.cos(a) + pakai * Math.sin(a);   // gesekan f positif: turun sepanjang jalan, ke arah pusat
      return {a, perlu, maks, min, f, N, pakai, hasil: perlu > maks + 1e-9 ? 'luar' : perlu < min - 1e-9 ? 'dalam' : 'aman'};
    }
    function ubah(){ henti(); mobil = null; jejak = []; akhir = ''; gambar(); }
    baris.firstChild.onclick = () => {
      henti(); const h = hitung(), rad = Math.PI / 180, awal = 163 * rad, mulai = 128 * rad; let x = OX + R * PM * Math.cos(awal), y = OY - R * PM * Math.sin(awal), arah = awal - Math.PI / 2, lalu = 0, selip = 0, keluar = false; akhir = ''; jejak = [[x, y]];
      const lama = h.hasil === 'aman' ? 146 * rad * R / v.v / CEPAT : 146 * rad * R / v.v / CEPAT * 1.05;
      henti = gerakkan(lama, w => {
        for(let sisa = (w - lalu) * CEPAT; sisa > 1e-9; sisa -= .01){
          const dt = Math.min(.01, sisa), sudut = Math.atan2(OY - y, x - OX), licin = sudut < mulai && h.hasil !== 'aman'; if(keluar) break;
          if(h.hasil === 'dalam' && licin){ selip += 9 * dt; const rr = Math.hypot(x - OX, OY - y) - selip * dt * PM, b = sudut - v.v / R * dt; x = OX + rr * Math.cos(b); y = OY - rr * Math.sin(b); arah = b - Math.PI / 2; }
          else { const belok = licin ? h.maks / v.v : v.v / R; arah -= belok * dt; x += Math.cos(arah) * v.v * PM * dt; y -= Math.sin(arah) * v.v * PM * dt; }
          const jr = Math.hypot(x - OX, OY - y); if(licin && (jr > 196 || jr < 108)) keluar = true;
        }
        lalu = w; jejak.push([x, y]); mobil = [x, y, arah]; gambar();
      }, () => { akhir = h.hasil; gambar(); lapor(isi, {n, v: v.v, q: q.v, aman: akhir === 'aman'}); });
    };
    function gambar(){
      const h = hitung(), PX = 122, PY = 262, k = 4.1, c = Math.cos(h.a), d = Math.sin(h.a); let o = ''; potong.setAttribute('transform', `translate(${PX} ${PY}) rotate(${q.v})`);
      o += '<svg width="360" height="176">'; if(jejak.length > 1) o += `<path d="M${jejak.map(j => j[0].toFixed(1) + ' ' + j[1].toFixed(1)).join('L')}" fill="none" stroke="#ffd34d" stroke-width="3" stroke-linejoin="round"/>`;
      const [x, y, arah] = mobil || [OX + R * PM * Math.cos(163 * Math.PI / 180), OY - R * PM * Math.sin(163 * Math.PI / 180), 73 * Math.PI / 180];
      o += `<image href="${GAMBAR}mobil-atas.webp" x="-17" y="-9.300" width="34" height="18.600" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(-arah * 180 / Math.PI).toFixed(1)})"/></svg>`;
      const mx = PX + 26 * d, my = PY - 26 * c;   // pusat mobil di potongan jalan
      o += panahTepi(mx, my, mx, my + G * k, JINGGA, 5) + panahTepi(mx, my, mx + h.N * d * k, my - h.N * c * k, BIRU, 5); if(Math.abs(h.f) > .3) { const a = h.f > 0 ? 28 : -28, p = a + Math.sign(h.f) * Math.max(10, Math.abs(h.f) * k); o += panahTepi(PX + a * c + 5 * d, PY + a * d - 5 * c, PX + p * c + 5 * d, PY + p * d - 5 * c, BIRU, 5); }
      o += tanda(238, 206, BIRU, 'N dan gesekan') + tanda(238, 226, JINGGA, 'berat'); o += panahTepi(238, 246, 238 + Math.max(16, h.pakai * k), 246, UNGU, 5) + teks(238, 268, 'gaya ke pusat', tebal);
      atas.innerHTML = o; isiAngka(satuan(M * h.perlu, 'N'), satuan(Math.round(M * h.maks / 10) * 10, 'N'));
      const gesek = satuan(Math.round(Math.abs(h.f) * M / 10) * 10, 'N'), kata = akhir === 'aman' ? q.v ? '<b>Selamat.</b> ' + (Math.abs(h.f) < .3 ? 'Kemiringannya pas: gaya normal sendiri sudah membelokkan mobil, hampir tanpa gesekan.' : h.f > 0 ? `Gaya normal ikut mendorong mobil ke arah pusat, jadi gesekannya cukup ${gesek}.` : `Gesekannya ${gesek}, tetapi ke arah luar: menahan mobil supaya tidak merosot.`) : `<b>Selamat.</b> Yang membelokkan mobil hanya gesekan ban: ${satuan(M * h.perlu, 'N')}.` : akhir === 'luar' ? `<b>Tergelincir ke luar.</b> Gaya ke pusat yang ada kurang ${satuan(Math.round(M * (h.perlu - h.maks) / 10) * 10, 'N')}.` : akhir === 'dalam' ? '<b>Merosot ke dalam.</b> Jalannya terlalu miring untuk kecepatan sepelan ini.' : mobil ? 'Mobil sedang melewati tikungan.' : 'Atur kecepatan dan kemiringannya, lalu lewati tikungan.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); gambar();
  });
  misi('tikungan', {kering: k => k.aman && k.n === 0 && !k.q && k.v === 20, basah: k => k.aman && k.n === 1 && !k.q && k.v === 15, es: k => k.aman && k.n === 2 && k.v >= 15});

  // langit malam: bintangnya tersebar acak tetapi selalu di tempat yang sama
  const acak = i => { const q = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return q - Math.floor(q); }, bintang = (n, h) => Array.from({length: n}, (_, i) => `<circle cx="${(acak(3 * i) * 360).toFixed(1)}" cy="${(acak(3 * i + 1) * h).toFixed(1)}" r="${i % 3 ? .9 : 1.5}" fill="#fff" opacity="${(.4 + acak(3 * i + 2) * .5).toFixed(2)}"/>`).join('');

  /* ---------- 12. planet buatan: massa, jari-jari, dan ketinggian menentukan g ---------- */
  buat('planet', isi => {
    const PX = 180, AY = 70, S = 33, MA = 80;
    const s = bidang(isi, 268, 'Astronaut di atas planet, dengan panah berat dan garis jarak ke pusat planet. Angkanya ada di bawah gambar.');
    const [dasar, atas] = lapis(s, `<path d="M0 0H360V268H0Z" fill="#10172e"/>${bintang(46, 250)}<image class="planet" href="${GAMBAR}planet.webp"/><image href="${GAMBAR}astronaut.webp" x="${PX - 12.5}" y="${AY - 38.7}" width="25" height="40"/>`), planet = dasar.querySelector('.planet');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const kali = u => tulis(u, u % 1 ? 1 : 0) + '\u00a0×\u00a0Bumi';
    const m = geser(kot, 'Massa planet', [1, 10, 1, 1], kali, gambar), r = geser(kot, 'Jari-jari planet', [1, 3, .5, 1], kali, gambar), h = geser(kot, 'Ketinggian', [0, 3, .5, 0], u => tulis(u, u % 1 ? 1 : 0) + '\u00a0×\u00a0jari-jari Bumi', gambar);
    const isiAngka = hasil(isi, ['g di tempat itu', 'Berat astronaut 80\u00a0kg']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function gambar(){
      const d = r.v + h.v, g = 10 * m.v / d / d, u = r.v * S * 1.04, PY = AY + d * S; let o = '';
      for(const [k, v] of [['x', PX - u], ['y', PY - u], ['width', 2 * u], ['height', 2 * u]]) planet.setAttribute(k, v.toFixed(1)); 
      o += `<path d="M${PX} ${PY}H${PX - 38}V${AY}M${PX - 44} ${AY}h12" stroke="#fff" stroke-width="2" fill="none"/><circle cx="${PX}" cy="${PY}" r="3.5" fill="#fff"/><text x="${PX - 50}" y="${AY + 4}" font-size="13" font-weight="700" fill="#fff" stroke="#10172e" stroke-width="4" paint-order="stroke" text-anchor="end">jarak ke pusat ${tulis(d, d % 1 ? 1 : 0)}</text>`;
      o += panahTepi(PX + 26, AY - 24, PX + 26, AY - 24 + Math.max(15, g * 2.15), JINGGA) + `<text x="${PX + 40}" y="${AY - 14}" font-size="13" font-weight="700" fill="#fff" stroke="#10172e" stroke-width="4" paint-order="stroke">berat</text>`;
      atas.innerHTML = o; const angka = v => tulis(v, bulat(v) % 1 ? 1 : 0); isiAngka(`${angka(g)}\u00a0m/s²`, satuan(Math.round(MA * g), 'N'));
      kabar.innerHTML = `Massa ${m.v} kali, jarak ke pusat ${tulis(d, d % 1 ? 1 : 0)} kali: <b>${rapat(`10 × ${m.v} ÷ ${tulis(d, d % 1 ? 1 : 0)}² ${bulat(g * 10) % 1 ? '≈' : '='} ${angka(g)}`)}</b>.`; lapor(isi, {m: m.v, r: r.v, h: h.v, g: bulat(g)});
    }
    gambar();
  });
  misi('planet', {seperempat: k => k.m === 1 && k.r === 1 && k.h === 1, sama: k => k.r > 1 && !k.h && k.g === 10, berat: k => k.g === 25});

  /* ---------- 13. meriam Newton: makin cepat, orbitnya makin lebar, lalu lepas ---------- */
  buat('meriam', isi => {
    const GM = 398600, RB = 6371, R0 = RB + 300, S = 50 / RB, CX = 172, CY = 112, BUNDAR = 1.12; let X, Y, VX, VY, w, jejak, titik, hasilnya, jalan = false, henti = () => {};
    const s = bidang(isi, 292, 'Bumi dengan meriam di puncak gunung, dan lintasan satelit yang ditembakkan mendatar. Hasilnya ditulis di bawah gambar.');
    const [, atas] = lapis(s, `<path d="M0 0H360V292H0Z" fill="#10172e"/>${bintang(60, 288)}<image href="${GAMBAR}bumi-kecil.webp" x="${CX - 52}" y="${CY - 52}" width="104" height="104"/><path d="M${CX - 6} ${CY - 49}L${CX - 1} ${CY - 53}L${CX + 4} ${CY - 49}Z" fill="#8a6a4c"/>`);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const v = geser(kot, 'Kecepatan awal', [5, 12, .1, 6], u => satuan(u, 'km/s', 1), awal);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Tembakkan</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Kecepatan (km/s)', 'Ketinggian (km)']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function awal(){ henti(); jalan = false; X = 0; Y = R0; VX = v.v; VY = 0; w = 0; jejak = [[0, R0]]; titik = []; hasilnya = ''; gambar(); }
    baris.firstChild.onclick = () => {
      awal(); jalan = true; const E = v.v ** 2 / 2 - GM / R0, a = E < 0 ? -GM / 2 / E : 0, periode = a ? 2 * Math.PI * Math.sqrt(a ** 3 / GM) : 24000, laju = Math.max(1084, periode / 11), ra = a ? 2 * a - R0 : 0; let lalu = 0, sudut = 0, sejak = 0;
      henti = gerakkan(periode / laju + .05, t => {
        for(let sisa = (t - lalu) * laju; sisa > 1e-6 && !hasilnya; sisa -= 5){   // langkah 5 detik, cara kecepatan Verlet
          const dt = Math.min(5, sisa), r1 = Math.hypot(X, Y) ** 3, ax = -GM * X / r1, ay = -GM * Y / r1, x0 = X, y0 = Y; X += VX * dt + ax * dt * dt / 2; Y += VY * dt + ay * dt * dt / 2; const r2 = Math.hypot(X, Y) ** 3; VX += (ax - GM * X / r2) * dt / 2; VY += (ay - GM * Y / r2) * dt / 2;
          sudut += Math.atan2(x0 * Y - y0 * X, x0 * X + y0 * Y); sejak += dt; if(sejak >= 400){ sejak -= 400; titik.push([X, Y]); }
          if(Math.hypot(X, Y) < RB) hasilnya = 'jatuh'; else if(sudut < -2 * Math.PI + .004) hasilnya = ra / R0 < BUNDAR ? 'lingkar' : 'lonjong';
        }
        lalu = t; jejak.push([X, Y]); gambar();
      }, () => { jalan = false; if(!hasilnya) hasilnya = a && ra < 400000 ? (ra / R0 < BUNDAR ? 'lingkar' : 'lonjong') : 'lepas'; gambar(ra); lapor(isi, {hasil: hasilnya, v: v.v}); });
    };
    function gambar(ra = 0){
      const x = q => (CX + q * S).toFixed(1), y = q => (CY - q * S).toFixed(1), cepat = Math.hypot(VX, VY), sx = CX + X * S, sy = CY - Y * S; let o = '';
      if(jejak.length > 1) o += `<path d="M${jejak.map(j => x(j[0]) + ' ' + y(j[1])).join('L')}" fill="none" stroke="#8fb4ff" stroke-width="2.2" stroke-linejoin="round"/>`; o += titik.map(j => `<circle cx="${x(j[0])}" cy="${y(j[1])}" r="2.6" fill="#ffd34d"/>`).join('');
      if(hasilnya !== 'jatuh') { const ux = VX / cepat, uy = -VY / cepat, L = 26 + cepat * 3.4; o += panahTepi(sx + ux * 25, sy + uy * 25, sx + ux * L, sy + uy * L, HIJAU, 4.5) + `<image href="${GAMBAR}satelit-kecil.webp" x="-23" y="-10.9" width="46" height="21.8" transform="translate(${sx.toFixed(1)} ${sy.toFixed(1)}) rotate(${(Math.atan2(uy, ux) * 180 / Math.PI).toFixed(1)})"/>`; } else o += `<circle cx="${sx.toFixed(1)}" cy="${sy.toFixed(1)}" r="6" fill="#ff8a3d" stroke="#fff" stroke-width="1.5"/>`;
      atas.innerHTML = o; isiAngka(tulis(cepat, 1), tulis(Math.max(0, Math.round((Math.hypot(X, Y) - RB) / 10) * 10), 0));
      const kata = jalan ? 'Titik kuning menandai selang waktu yang sama.' : hasilnya === 'jatuh' ? 'Terlalu pelan. Satelitnya <b>jatuh ke Bumi</b>.' : hasilnya === 'lingkar' ? '<b>Orbitnya hampir lingkaran.</b> Satelit terus jatuh, tetapi permukaan Bumi ikut melengkung menjauh.' : hasilnya === 'lonjong' ? `<b>Orbitnya elips.</b> Di dekat Bumi ${satuan(v.v, 'km/s', 1)}, di titik terjauh hanya ${satuan(v.v * R0 / ra, 'km/s', 1)}.` : hasilnya === 'lepas' ? 'Terlalu cepat untuk ditahan gravitasi. <b>Satelitnya lepas dari Bumi.</b>' : 'Satelit ditembakkan mendatar dari ketinggian 300 km.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    awal();
  });
  misi('meriam', {lingkar: k => k.hasil === 'lingkar', lonjong: k => k.hasil === 'lonjong', lepas: k => k.hasil === 'lepas'});
})();
