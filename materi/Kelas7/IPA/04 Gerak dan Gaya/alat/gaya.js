/* Alat untuk pelajaran 5, 6, 8, 9, dan 10 Gerak dan Gaya. Arti warnanya sama di semua gambar bab ini:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panah, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_gerak.py dan adegan_gaya.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tengah = 'text-anchor="middle"';
  const lantai = (nama, y) => `<image href="${GAMBAR}lintasan-${nama}.webp" y="${y - 17}" width="360" height="34"/>`;   // bendanya berdiri di ketinggian y

  /* ---------- 5. tarik tambang ---------- */
  buat('tambang', isi => {
    const s = bidang(isi, 208, 'Dua tim tarik tambang dengan panah gaya ke kiri, ke kanan, dan resultannya. Angkanya ada di bawah gambar.');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const N = v => tulis(v) + ' N', a = geser(kot, 'Tim kiri menarik', [0, 800, 50, 500], N, gambar), b = geser(kot, 'Tim kanan menarik', [0, 800, 50, 300], N, gambar);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const [dasar, atas] = lapis(s, `${lantai('rumput', 120)}<image href="${GAMBAR}tarik-tambang.webp" y="42" width="360" height="84"/>`), regu = dasar.lastElementChild;
    function gambar(){
      const F = a.v, G = b.v, R = G - F, geserTali = R / 800 * 26, k = 118 / 800, m = 180 + geserTali; let o = '<path d="M180 114v14" stroke="#fff" stroke-width="3"/>'; regu.setAttribute('transform', `translate(${geserTali.toFixed(1)} 0)`);
      o += panah(m - 4, 40, m - 4 - F * k, 40, BIRU) + panah(m + 4, 40, m + 4 + G * k, 40, JINGGA);
      o += teks(8, 20, `ke kiri ${N(F)}`, 'font-weight="700"') + teks(352, 20, `ke kanan ${N(G)}`, 'font-weight="700" text-anchor="end"');
      o += R ? panah(180, 162, 180 + R * k, 162, UNGU, 6) : `<circle cx="180" cy="162" r="5" fill="${UNGU}"/>`;
      o += teks(180, 194, `resultan ${N(Math.abs(R))}${R ? R < 0 ? ' ke kiri' : ' ke kanan' : ''}`, tengah + ' font-weight="700"');
      atas.innerHTML = o;
      kabar.innerHTML = R ? `Arahnya berlawanan, jadi dikurangkan: ${tulis(Math.max(F, G))} − ${tulis(Math.min(F, G))} = <b>${N(Math.abs(R))} ke ${R < 0 ? 'kiri' : 'kanan'}</b>.` : F ? '<b>Seimbang.</b> Kedua tarikan tetap ada, tetapi resultannya nol. Tali yang tadinya diam tetap diam.' : 'Belum ada yang menarik.';
      lapor(isi, {F, G, R});
    }
    gambar();
  });
  misi('tambang', {kanan: k => k.R === 150, imbang: k => !k.R && k.F >= 400, balik: k => k.F === 650 && k.R === -200});

  /* ---------- 6. massa dan berat di tiga tempat ---------- */
  buat('timbang', isi => {
    const TEMPAT = [['Bumi', 10, 'bumi'], ['Mars', 3.7, 'mars'], ['Bulan', 1.6, 'bulan']]; let n = 0;
    const tandai = segmen(isi, 'Tempat menimbang', TEMPAT.map(x => x[0]), i => { n = i; gambar(); });
    const s = bidang(isi, 236, 'Tas digantung di neraca pegas, dan tas yang sama di neraca lengan. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const gambarTas = `<image class="tas" href="${GAMBAR}tas.webp"/>`, [dasar, atas] = lapis(s, TEMPAT.map(x => `<image class="tanah" href="${GAMBAR}tanah-${x[2]}.webp" y="192" width="360" height="44"/>`).join('') + `<svg x="24" y="10" width="80" height="16" viewBox="40 14 80 16"><image href="${GAMBAR}lintasan-lantai.webp" width="360" height="34"/></svg><image class="pegas" href="${GAMBAR}pegas.webp" x="52" y="24" width="24" preserveAspectRatio="none"/>${gambarTas}<image href="${GAMBAR}neraca-lengan.webp" x="180" y="76" width="180" height="120"/>${gambarTas}<image class="anak" href="${GAMBAR}anak-timbangan.webp"/>`);
    const tanah = [...dasar.querySelectorAll('.tanah')], tas = [...dasar.querySelectorAll('.tas')], pegas = dasar.querySelector('.pegas'), anak = dasar.querySelector('.anak'), pasang = (e, x, y, w, h) => { e.setAttribute('x', x - w / 2); e.setAttribute('y', y); e.setAttribute('width', w); e.setAttribute('height', h); };
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Massa tas', [1, 40, 1, 6], v => v + ' kg', gambar);
    const isiAngka = hasil(isi, ['Massa', 'Berat']);
    function gambar(){
      const [, gr] = TEMPAT[n], m = g.v, w = m * gr, turun = 16 + w * .19, T = (13 + m * .22) * 2 * 50 / 34, y = 36 + turun, p = 18 + m * .32; let o = '<path d="M180 12V186" stroke="var(--line)" stroke-width="1.5"/>';
      tanah.forEach((e, i) => { e.style.display = i === n ? '' : 'none'; });
      // neraca pegas: makin berat, makin panjang pegasnya
      pegas.setAttribute('height', turun + 2); pasang(tas[0], 64, y - T * .05, T, T); o += `<path d="M64 ${24 + turun}V${y}" stroke="#7d8595" stroke-width="2.5"/>` + panahTepi(64, y + T * .55, 64, y + T * .55 + 14 + w * .11, BIRU, 4.5);
      o += teks(88, 46, 'neraca pegas') + teks(88, 64, tulis(w, w % 1 ? 1 : 0) + ' N', 'font-weight="700"');
      // neraca lengan membandingkan massa, jadi selalu seimbang di mana pun
      pasang(tas[1], 212, 138 - T * .62 * .945, T * .62, T * .62); pasang(anak, 328, 138 - p * 32 / 28.4 * 34 / 32, p * 32 / 28.4, p * 36 / 28.4);
      o += teks(270, 46, 'neraca lengan', tengah) + teks(270, 64, m + ' kg', tengah + ' font-weight="700"');
      atas.innerHTML = o; isiAngka(m + ' kg', tulis(w, w % 1 ? 1 : 0) + ' N'); lapor(isi, {n, m});
    }
    tandai(0); gambar();
  });
  misi('timbang', {bulan: k => k.n === 2 && k.m === 20, mars: k => k.n === 1 && k.m === 30, sama: k => k.n === 0 && k.m === 4});

  /* ---------- 8. bola digelindingkan di empat permukaan; perlambatannya angka contoh ---------- */
  buat('gelinding', isi => {
    const JALUR = [['Rumput', 1, 'rumput'], ['Lantai', .3, 'lantai'], ['Es', .1, 'es'], ['Tanpa gesekan', 0, 'licin']], V0 = 3, LAMA = 40, jauh = [0, 0, 0, 0], sudah = [0, 0, 0, 0]; let aktif = -1, henti = () => {}, kini = {v: V0, t: 0};
    isi.appendChild(el('<p style="margin:0 0 10px;font-size:15px">Semua bola dilepas dengan kecepatan 3&nbsp;m/s. Pilih permukaannya.</p>'));
    const tandai = segmen(isi, 'Permukaan', JALUR.map(x => x[0]), i => { henti(); aktif = i; jauh[i] = sudah[i] = 0; henti = gerakkan(i === 3 ? 8 : Math.max(1.2, V0 / JALUR[i][1] / 5), (w) => { const a = JALUR[i][1], lama = a ? V0 / a : LAMA, t = lama * w / (i === 3 ? 8 : Math.max(1.2, lama / 5)); kini = {v: V0 - a * t, t}; jauh[i] = V0 * t - a * t * t / 2; gambar(); }, () => { sudah[i] = 1; gambar(); lapor(isi, {i}); }); });
    const s = bidang(isi, 276, 'Empat jalur sepanjang 50 meter dengan bola yang menggelinding. Jaraknya tertulis di tiap jalur.'); s.style.marginTop = '12px';
    // lintasan dan bola dari Blender dipasang sekali; yang diganti hanya letak dan sikap bolanya. Bola digambar lebih besar daripada skala jaraknya
    const X = m => 42 + m * 292 / 50, Y = i => 48 + i * 64, LANGKAH = 24, [dasar, atas] = lapis(s, JALUR.map(([, , nama], i) => `${lantai(nama, Y(i))}<g><ellipse cx="4" cy="1" rx="14" ry="3.5" fill="#0a0f2c" opacity=".35"/>${sikap(GAMBAR + 'bola-menggelinding.webp', 40, 38, LANGKAH, 'x="-20" y="-32.2"')}</g>`).join('')), bola = [...dasar.querySelectorAll('g')];
    const isiAngka = hasil(isi, ['Waktu', 'Kecepatan', 'Jarak']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function gambar(){
      let o = '';
      JALUR.forEach(([nama, a], i) => {
        const y = Y(i), d = jauh[i], x = X(d), luar = d > 50, putar = Math.round((x - X(0)) / 14 / (2 * Math.PI) * LANGKAH) % LANGKAH;
        bola[i].setAttribute('transform', `translate(${x} ${y})`); bola[i].style.display = luar ? 'none' : ''; pilihSikap(bola[i].querySelector('.sikap'), putar);
        o += teks(8, y - 32, nama, i === aktif ? 'font-weight="700"' : '');
        if(d || i === aktif) o += teks(352, y - 32, (luar ? 'keluar layar, ' : '') + tulis(d, d % 1 ? 1 : 0) + ' m', 'text-anchor="end" font-weight="700"');
        if(luar) o += panahTepi(312, y - 13, 350, y - 13, HIJAU, 4);
        else if(i === aktif && !sudah[i]) o += panahTepi(x + 17, y - 13, x + 17 + kini.v * 13, y - 13, HIJAU, 4) + (a ? panahTepi(x - 17, y - 2, x - 17 - 12 - a * 14, y - 2, JINGGA, 4) : '');
      });
      for(let m = 0; m <= 50; m += 10) o += `<text x="${X(m)}" y="270" font-size="13" fill="var(--muted)" text-anchor="middle">${m}${m === 50 ? ' m' : ''}</text>`;
      atas.innerHTML = o; if(aktif < 0){ isiAngka('0 s', '3 m/s', '0 m'); kabar.textContent = 'Permukaan mana yang membuat bola paling cepat berhenti?'; return; }
      isiAngka(tulis(kini.t, 0) + ' s', tulis(Math.max(0, kini.v), 1) + ' m/s', tulis(jauh[aktif], 1) + ' m');
      kabar.innerHTML = !sudah[aktif] ? 'Panah hijau kecepatan, panah jingga gaya gesek.' : aktif === 3 ? '<b>Setelah 40 detik kecepatannya masih 3 m/s.</b> Tidak ada gaya yang mengubahnya, jadi bola terus bergerak lurus.' : `<b>Berhenti setelah ${tulis(kini.t, 0)} s.</b> Gaya gesek mengurangi kecepatannya sampai nol.`;
    }
    gambar();
  });
  misi('gelinding', {rumput: k => k.i === 0, jauh: k => k.i === 2, terus: k => k.i === 3});

  /* ---------- 9. gaya, massa, dan percepatan ---------- */
  buat('gerobak', isi => {
    const s = bidang(isi, 200, 'Gerobak ditarik ke kanan dengan panah tarikan, gesekan, dan resultan, beserta posisinya setiap setengah detik. Angkanya ada di bawah gambar.'), LANTAI = 128;
    // satu kotak muatan = 1 kg; roda berjari-jari 7 satuan berputar sesuai jarak tempuhnya
    const [dasar, atas] = lapis(s, `${lantai('lantai', LANTAI)}<g>${sikap(GAMBAR + 'gerobak.webp', 64, 56, 13, 'x="-32" y="-52.8"')}${[-15, 15].map(x => `<image class="roda" href="${GAMBAR}roda-gerobak.webp" x="${x - 8}" y="-15" width="16" height="16"/>`).join('')}</g>`), kereta = dasar.lastElementChild, roda = [...dasar.querySelectorAll('.roda')];
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const N = v => v + ' N';
    const f = geser(kot, 'Tarikan', [0, 60, 2, 12], N, ubah), k = geser(kot, 'Gesekan', [0, 20, 2, 0], N, ubah), m = geser(kot, 'Massa gerobak', [1, 12, 1, 6], v => v + ' kg', ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan 2 detik</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Resultan gaya', 'Percepatan']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar); let t = 0, henti = () => {};
    const R = () => Math.max(0, f.v - k.v), a = () => R() / m.v;
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(2, w => { t = w; gambar(); }); };
    function ubah(){ henti(); t = 0; gambar(); lapor(isi, {F: f.v, k: k.v, m: m.v, a: a()}); }
    function gambar(){
      const X = q => 82 + Math.min(290, a() * q * q / 2 * 12), x = X(t), y = LANTAI, gesek = Math.min(k.v, f.v), L = v => v * 2.4, ta = y - 14; let o = '';
      kereta.setAttribute('transform', `translate(${x} ${y})`); pilihSikap(kereta.querySelector('.sikap'), m.v); roda.forEach((e, i) => e.setAttribute('transform', `rotate(${((x - X(0)) / 7 * 180 / Math.PI).toFixed(1)} ${i ? 15 : -15} -7)`));
      for(let q = 0; q <= t + 1e-9; q += .5) o += `<circle cx="${X(q)}" cy="${y + 24}" r="4" fill="${HIJAU}"/>`;
      o += teks(x, y - 18 - 10.6 * Math.ceil(m.v / 4), m.v + ' kg', tengah + ' font-weight="700"') + panahTepi(x + 31, ta, x + 31 + L(f.v), ta, BIRU) + panahTepi(x - 30, ta, x - 30 - L(gesek), ta, JINGGA) + panahTepi(x, 58, x + L(R()), 58, UNGU, 6);
      o += teks(12, 18, `tarikan ${f.v} N`, 'font-weight="700"') + teks(180, 18, `gesekan ${gesek} N`, tengah + ' font-weight="700"') + teks(348, 18, `resultan ${R()} N`, 'text-anchor="end" font-weight="700"') + `<path d="M12 25h40" stroke="${BIRU}" stroke-width="4"/><path d="M160 25h40" stroke="${JINGGA}" stroke-width="4"/><path d="M308 25h40" stroke="${UNGU}" stroke-width="4"/>`;
      if(a()) o += panah(12, 174, 12 + Math.min(300, a() * 14), 174, HIJAU, 5) + teks(12, 196, `percepatan ${tulis(a(), a() % 1 ? 1 : 0)} m/s²`);
      atas.innerHTML = o; isiAngka(R() + ' N', tulis(a(), a() % 1 ? 1 : 0) + ' m/s²');
      kabar.innerHTML = !f.v ? 'Gerobak belum ditarik.' : R() ? `${R()} N dibagi ${m.v} kg.` : 'Tarikannya belum melebihi gesekan, jadi gerobak yang diam tetap diam.';
    }
    gambar();
  });
  misi('gerobak', {empat: k => k.k === 0 && k.m === 9 && Math.abs(k.a - 4) < 1e-9, gesek: k => k.k === 10 && Math.abs(k.a - 2) < 1e-9, diam: k => k.F >= 10 && !k.a});

  /* ---------- 10. dua orang di papan luncur saling mendorong ---------- */
  buat('papan-luncur', isi => {
    const s = bidang(isi, 190, 'Dua orang di papan luncur saling mendorong. Gaya dan percepatannya tertulis di gambar.'), LAMA = .5, TANAH = 148;
    const [dasar, atas] = lapis(s, `${lantai('lantai', TANAH)}<image class="dinding" href="${GAMBAR}dinding.webp" x="176" y="${TANAH - 115}" width="32" height="120"/>${`<g>${sikap(GAMBAR + 'papan-luncur.webp', 60, 72, 4, 'x="-30" y="-69"')}</g>`.repeat(2)}`), tembok = dasar.querySelector('.dinding'), [kiri, kanan] = dasar.querySelectorAll('g');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const kg = v => v + ' kg';
    const a = geser(kot, 'Orang kiri', [30, 90, 5, 50], kg, ubah), b = geser(kot, 'Orang kanan', [30, 90, 5, 75], kg, ubah), f = geser(kot, 'Dorongan', [60, 300, 30, 150], v => v + ' N', ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Dorong!</button><label class="saklar"><input type="checkbox"> <span>Ganti orang kanan dengan dinding</span></label></div>'); isi.appendChild(baris);
    const c = baris.querySelector('input'), isiAngka = hasil(isi, ['Percepatan kiri', 'Percepatan kanan']); let t = -1, henti = () => {};
    c.onchange = () => { b.g.style.opacity = c.checked ? .45 : 1; b.r.disabled = c.checked; ubah(); };
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(2.5, w => { t = w; gambar(); }, () => lapor(isi, {a: a.v, b: b.v, dinding: c.checked})); };
    function ubah(){ henti(); t = -1; gambar(); lapor(isi, {}); }
    function gambar(){
      const A = f.v / a.v, B = c.checked ? 0 : f.v / b.v, geserX = q => { const w = Math.max(0, t), p = Math.min(w, LAMA); return (q * p * p / 2 + q * LAMA * Math.max(0, w - LAMA)) * 30; }, besar = m => .85 + m / 300, x1 = 180 - 22 * besar(a.v) - geserX(A), x2 = 180 + 22 * besar(b.v) + geserX(B), tekan = t < LAMA; let o = '';
      [[kiri, x1, a.v, 0], [kanan, x2, b.v, 2]].forEach(([e, x, m, k]) => { e.setAttribute('transform', `translate(${x} ${TANAH}) scale(${besar(m)})`); pilihSikap(e.firstElementChild, k + (tekan ? 0 : 1)); });
      tembok.style.display = c.checked ? '' : 'none'; kanan.style.display = c.checked ? 'none' : ''; const xb = c.checked ? 206 : x2 + 14;
      if(tekan){ const L = 24 + f.v * .3; o += panahTepi(x1 - 14, 100, x1 - 14 - L, 100, JINGGA) + panahTepi(xb, 100, xb + L, 100, BIRU); }
      else o += panahTepi(x1 - 22, 100, x1 - 22 - A * 12, 100, HIJAU) + (B ? panahTepi(x2 + 22, 100, x2 + 22 + B * 12, 100, HIJAU) : '');
      o += teks(12, 20, tekan ? `gaya ${f.v} N ke kiri` : `melaju ${tulis(A * LAMA, 1)} m/s`, 'font-weight="700"') + teks(348, 20, tekan ? `gaya ${f.v} N ke kanan` : c.checked ? 'dinding diam' : `melaju ${tulis(B * LAMA, 1)} m/s`, 'text-anchor="end" font-weight="700"') + teks(12, 180, a.v + ' kg') + teks(348, 180, c.checked ? 'dinding, menempel di Bumi' : b.v + ' kg', 'text-anchor="end"');
      atas.innerHTML = o; isiAngka(tulis(A, 1) + ' m/s²', c.checked ? 'hampir 0' : tulis(B, 1) + ' m/s²');
    }
    gambar();
  });
  misi('papan-luncur', {sama: k => !k.dinding && k.a && k.a === k.b, dua: k => !k.dinding && k.a && k.a * 2 === k.b, dinding: k => !!k.dinding});
})();
