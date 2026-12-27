/* Alat bab Sistem Pernapasan dan Ekskresi, pelajaran 6 sampai 10: sisa, ginjal, urine, keringat, dialisis.
   Bendanya render Blender, adegannya di contoh/blender/adegan_napas8.py. Cairan, butiran, panah, angka, dan tabelnya digambar kode. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', TOSKA = 'var(--w-s)', UNGU = 'var(--w-r)', MERAH = 'var(--bad)';
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  const n1 = v => v.toFixed(1), jepit = (a, x, b) => Math.max(a, Math.min(b, x)), mulus = t => { t = jepit(0, t, 1); return t * t * (3 - 2 * t); }, antara = (a, x, b) => jepit(0, (x - a) / (b - a), 1);
  const acak = benih => () => { benih = (benih * 16807) % 2147483647; return benih / 2147483647; };
  // tulisan di atas gambar, bertepi supaya terbaca; a dipakai untuk mengganti perataan atau ukurannya
  const label = (x, y, t, a = '', w = 'var(--ink)', tepi = 'var(--surface)') => `<text x="${n1(x)}" y="${n1(y)}" ${a} font-size="15" font-weight="700" fill="${w}" stroke="${tepi}" stroke-width="4" stroke-linejoin="round" paint-order="stroke">${t}</text>`;
  const penunjuk = (x1, y1, x2, y2, w = 'var(--ink)', tepi = 'var(--surface)') => `<path d="M${n1(x1)} ${n1(y1)}L${n1(x2)} ${n1(y2)}" stroke="${tepi}" stroke-width="3.6" stroke-linecap="round"/><path d="M${n1(x1)} ${n1(y1)}L${n1(x2)} ${n1(y2)}" stroke="${w}" stroke-width="1.4"/><circle cx="${n1(x2)}" cy="${n1(y2)}" r="2.6" fill="${w}" stroke="${tepi}" stroke-width="1.2"/>`;
  // titik di sepanjang garis berbelok: lintas('33,101 40,83 …')(u) dengan u = 0 sampai 1 menghasilkan [x, y]
  const lintas = t => { const P = t.trim().split(/\s+/).map(p => p.split(',').map(Number)), L = [0]; for(let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
    const f = u => { const s = jepit(0, u, 1) * L.at(-1); let i = 1; while(i < P.length - 1 && L[i] < s) i++; const q = (s - L[i - 1]) / (L[i] - L[i - 1]), [a, b] = P[i - 1], [c, d] = P[i]; return [a + (c - a) * q, b + (d - b) * q]; }; f.panjang = L.at(-1); return f; };
  // gerak yang terus berjalan sampai dihentikan; fn(selang, detik)
  const putaran = fn => { let nomor = 0, lalu; const detak = kini => { const d = jepit(0, (kini - lalu) / 1000, .05); lalu = kini; nomor = requestAnimationFrame(detak); fn(d, kini / 1000); };
    return {mulai(){ if(!nomor){ lalu = performance.now(); nomor = requestAnimationFrame(detak); } }, henti(){ cancelAnimationFrame(nomor); nomor = 0; }, get jalan(){ return nomor > 0; }}; };
  // tombol di dalam gambar: satu pendengar untuk seluruh bidang, dan fokus papan ketik dikembalikan sesudah digambar ulang
  const tekanan = (s, fn) => { s.addEventListener('click', e => { const g = e.target.closest('[data-t]'); if(g) fn(g.dataset.t); });
    s.addEventListener('keydown', e => { if(e.key !== 'Enter' && e.key !== ' ') return; const g = e.target.closest('[data-t]'); if(g){ e.preventDefault(); fn(g.dataset.t); } }); };
  const jagaFokus = (s, gambar) => { const f = document.activeElement, k = f && f.closest && f.closest('[data-t]'); const t = k && s.contains(k) ? k.dataset.t : null; gambar(); if(t){ const b = s.querySelector(`[data-t="${t}"]`); if(b) b.focus({preventScroll: true}); } };

  /* ---------- 6. sisa: zat sisa dan pintu keluarnya ---------- */
  buat('sisa', isi => {
    /* Angka contoh untuk satu hari (dari OpenStax A&P 25.6 dan perkiraan harian remaja): urea 25 g lewat urine;
       air 1.500 mL lewat urine, 500 mL lewat keringat, 400 mL lewat napas, dan 100 mL lewat feses, jadi 2.500 mL seluruhnya. */
    const ORGAN = [['ginjal'], ['paru-', 'paru'], ['kulit'], ['hati'], ['usus', 'besar']], PINTU = ['ginjal', 'paru-paru', 'kulit', 'hati', 'usus besar'];
    const ZAT = [
      {n: 'urea', ok: [0, 2], pesan: {0: 'Ginjal menyaring <b>urea</b> dari darah, lalu membuangnya bersama urine, sekitar <b>25 gram sehari</b>. Urea itu sisa pemecahan protein.', 2: 'Sedikit urea juga ikut keluar bersama keringat. Jadi urea punya <b>dua pintu</b>: ginjal dan kulit.'},
        salah: {1: 'Urea larut dalam air dan bukan gas, jadi ia tidak bisa menguap di alveolus.', 3: 'Hati memang <b>membuat</b> urea dari sisa protein, tetapi tidak membuangnya keluar tubuh. Urea dikirim lewat darah ke ginjal dulu.'}, umum: 'Urea larut dalam air, jadi ia keluar bersama cairan tubuh.'},
      {n: 'karbon dioksida', ok: [1], pesan: {1: 'Karbon dioksida sisa pembakaran di dalam sel. Ia larut di darah, lalu dilepas di alveolus dan ikut keluar pada setiap embusan napas, sekitar <b>21.600 kali sehari</b>.'},
        salah: {0: 'Karbon dioksida tidak perlu menunggu ginjal. Ia berupa gas, jadi jalan keluarnya lewat napas.'}, umum: 'Karbon dioksida berupa gas, jadi pintu keluarnya yang berhubungan dengan udara.'},
      {n: 'uap air', ok: [1], air: {1: 400}, pesan: {1: 'Udara yang kamu embuskan selalu lembap: sekitar <b>400 mL air sehari</b> ikut keluar sebagai uap. Coba embuskan napas ke kaca jendela.'}, umum: 'Uap air ikut keluar bersama udara yang kamu embuskan.'},
      {n: 'garam berlebih', ok: [0, 2], pesan: {0: 'Ginjal membuang kelebihan garam bersama urine, sebanyak yang memang berlebih hari itu.', 2: 'Garam juga ikut keringat. Itu sebabnya keringat terasa asin di bibir.'}, umum: 'Garam larut dalam air, jadi ia ikut cairan yang keluar.'},
      {n: 'air berlebih', ok: [0, 2], air: {0: 1500, 2: 500}, pesan: {0: 'Kelebihan air dibuang sebagai urine, sekitar <b>1.500 mL sehari</b>.', 2: 'Kulit mengeluarkan sekitar <b>500 mL</b> air sehari sebagai keringat. Tugas utamanya mendinginkan tubuh, dan airnya ikut terbawa.'},
        salah: {1: 'Air memang ikut keluar lewat napas, tetapi sebagai uap. Coba kartu uap air.'}, umum: 'Air yang berlebih dibuang lewat pintu yang mengeluarkan cairan.'},
      {n: 'zat warna empedu', ok: [3], pesan: {3: 'Hati merombak sel darah merah yang sudah tua, lalu membuang zat warnanya ke dalam cairan empedu. Zat itu turun ke usus dan memberi warna pada feses.'},
        salah: {0: 'Zat warna empedu dibuang hati bersama cairan empedu, bukan disaring ginjal.'}, umum: 'Zat warna empedu berasal dari sel darah merah tua, dan yang merombaknya satu organ besar di bawah diafragma.'},
      {n: 'serat makanan', ok: [4], bukan: true, air: {4: 100}, pesan: {4: '<b>Serat tidak pernah masuk ke dalam selmu</b>, jadi ia bukan sisa metabolisme. Mengeluarkannya disebut <b>defekasi</b>, bukan ekskresi. Bersamanya ikut sekitar <b>100 mL air</b> sehari.'},
        umum: 'Serat tidak pernah diserap ke darah, jadi ia tidak melewati ginjal, kulit, atau paru-paru. Ia hanya lewat di saluran pencernaan.'},
    ];
    const BX = 73, IKON = 56, ATAS = 18, KOTAK = 100, BARIS = 130, TINGGI = 32, SELANG = 36, AIR = 2500;
    const s = bidang(isi, BARIS + ZAT.length * SELANG + 4, 'Lima pintu keluar tubuh di atas: ginjal, paru-paru, kulit, hati, dan usus besar. Di bawahnya tujuh kartu zat yang harus dipasangkan.');
    const angka = hasil(isi, ['Zat sisa yang cocok', 'Air keluar yang ditemukan']), tombol = deret(isi, ['Ulangi'], () => ulangi()), kata = kabar(isi), taruh = ZAT.map(() => []);
    let pilih = -1, terbang = null, henti = () => {};
    const ikon = (k, x, y, w) => `<svg x="${n1(x)}" y="${n1(y)}" width="${n1(w)}" height="${n1(w)}" viewBox="${150 * k} 0 150 150"><image href="${GAMBAR}organ-ikon.webp" width="750" height="150"/></svg>`;
    const pusatOrgan = i => [jepit(80, BX * i + BX / 2, 280), ATAS + 32], pusatZat = i => [92, BARIS + SELANG * i + TINGGI / 2];
    const cocok = () => ZAT.filter((z, i) => !z.bukan && taruh[i].length).length, airnya = () => ZAT.reduce((j, z, i) => j + taruh[i].reduce((a, k) => a + ((z.air || {})[k] || 0), 0), 0);

    const lukis = () => jagaFokus(s, () => {
      const organ = ORGAN.map((nama, i) => { const x = BX * i + 1, isiP = taruh.some((d, j) => d.includes(i));
        return `<g data-t="o${i}" role="button" tabindex="0" aria-label="Taruh di ${PINTU[i]}" style="cursor:pointer"><rect x="${x}" y="${ATAS}" width="${BX - 5}" height="${KOTAK}" rx="12" fill="${pilih < 0 ? 'var(--surface-2)' : 'var(--surface)'}" stroke="${pilih < 0 ? 'var(--line-2)' : 'var(--ink)'}" stroke-width="${pilih < 0 ? 1.2 : 2.2}"${pilih < 0 ? '' : ' stroke-dasharray="7 4"'}/>` +
          ikon(i, x + (BX - 5 - IKON) / 2, ATAS + 4, IKON) + nama.map((b, j) => `<text x="${n1(x + (BX - 5) / 2)}" y="${ATAS + (nama.length > 1 ? 78 : 86) + 17 * j}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)">${b}</text>`).join('') +
          (isiP ? `<circle cx="${n1(x + BX - 12)}" cy="${ATAS + 9}" r="7.5" fill="${TOSKA}"/><path d="M${n1(x + BX - 15.6)} ${ATAS + 9}l2.6 2.8 4.6 -5" fill="none" stroke="var(--surface)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>` : '') + '</g>'; }).join('');
      const kartu = ZAT.map((z, i) => { const y = BARIS + SELANG * i, aktif = pilih === i, sudah = taruh[i].length;
        return `<g data-t="z${i}" role="button" tabindex="0" aria-label="Pilih ${z.n}" style="cursor:pointer"><rect x="2" y="${y}" width="356" height="${TINGGI}" rx="10" fill="${aktif ? 'var(--surface)' : 'var(--surface-2)'}" stroke="${aktif ? 'var(--ink)' : 'var(--line-2)'}" stroke-width="${aktif ? 2.4 : 1.2}"/>` +
          `<text x="14" y="${y + 21}" font-size="15" font-weight="${aktif ? 800 : 700}" fill="var(--ink)">${z.n}</text>` +
          taruh[i].map((k, j) => ikon(k, 268 + 29 * j, y + 3, 26)).join('') + '</g>'; }).join('');
      const layang = terbang ? (([x, y]) => `<g transform="translate(${n1(x)} ${n1(y)}) scale(${n1(1 - .45 * terbang.u)})" opacity="${(1 - terbang.u * terbang.u).toFixed(2)}"><rect x="-76" y="-14" width="152" height="28" rx="10" fill="var(--surface)" stroke="var(--ink)" stroke-width="1.6"/><text x="0" y="5.4" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)">${ZAT[terbang.z].n}</text></g>`)(terbang.titik(mulus(terbang.u))) : '';
      s.innerHTML = `<text x="2" y="12" font-size="15" font-weight="600" fill="var(--muted)">Pintu keluar</text><text x="358" y="12" font-size="15" font-weight="600" text-anchor="end" fill="var(--muted)">${pilih < 0 ? 'pilih zatnya dulu' : 'ketuk salah satu'}</text>${organ}${kartu}${layang}`;
      angka(cocok() + ' dari 6', tulis(airnya()) + ' dari ' + tulis(AIR) + ' mL');
    });

    const lapormisi = () => lapor(isi, {cocok: cocok() === 6, dua: taruh.some(d => d.length > 1), bukan: taruh[6].length > 0});
    const pilihZat = i => { pilih = pilih === i ? -1 : i; kata(pilih < 0 ? AWAL : `Kartu <b>${ZAT[i].n}</b> siap. Sekarang ketuk pintu keluarnya di baris atas.`); lukis(); };
    const taruhkan = k => { if(pilih < 0){ kata('Ketuk dulu salah satu kartu zat di bawah, baru pilih pintunya.'); return; } const z = ZAT[pilih], i = pilih;
      if(taruh[i].includes(k)){ kata(`<b>${z.n}</b> sudah kamu taruh di ${PINTU[k]}. Coba pintu yang lain atau kartu yang lain.`); return; }
      if(!z.ok.includes(k)){ kata((z.salah || {})[k] || z.umum, 'no'); return; }
      taruh[i].push(k); const kedua = taruh[i].length === 2, selesai = cocok() === 6; pilih = -1;
      henti(); terbang = {z: i, u: 0, titik: (([ax, ay], [bx, by]) => u => [ax + (bx - ax) * u, ay + (by - ay) * u])(pusatZat(i), pusatOrgan(k))};
      henti = gerakkan(.45, t => { terbang.u = t / .45; lukis(); }, () => { terbang = null; lukis(); });
      kata(z.pesan[k] + (z.bukan ? '' : kedua ? ' Zat yang sama bisa keluar lewat lebih dari satu pintu.' : selesai ? ' Keenam zat sisa sudah ketemu pintunya.' : ''), z.bukan ? '' : 'ok'); lapormisi(); };
    const ulangi = () => { henti(); terbang = null; pilih = -1; taruh.forEach(d => d.splice(0)); kata(AWAL); lukis(); lapormisi(); };
    const AWAL = 'Ketuk satu kartu zat, lalu ketuk pintu keluarnya. Pembuluh biru di gambar ginjal itu vena; warnanya hanya penanda, darahmu tidak pernah biru.';
    tekanan(s, t => (t[0] === 'z' ? pilihZat : taruhkan)(+t.slice(1))); ulangi();
  });
  misi('sisa', {cocok: k => k.cocok, dua: k => k.dua, bukan: k => k.bukan});

  /* ---------- 7. ginjal: perbesaran bertingkat sampai satu nefron ---------- */
  buat('ginjal', isi => {
    /* Lembar ginjal-tingkat.webp: 4 sikap @ 250 x 250 satuan, ditampilkan selebar 360 (K = 1,44) di bawah pita ukuran setinggi YO.
       Bidang yang terlihat: 40 cm, 14 cm, 12 cm, dan 8 mm, jadi perbesarannya 1x, 2,9x, 3,3x, dan 50x dibandingkan tingkat 1.
       Ukuran yang dipakai: ginjal panjang 11 cm, berat 125-175 g, sekitar 1 juta nefron tiap ginjal, darah yang lewat 1,1 L per menit. */
    const K = 1.44, YO = 28, X = b => b * K, Y = b => YO + b * K, KOTAK = 250;
    const BIDANG = [40, 14, 12, .8], BAR = [[5, 'cm', 5], [2, 'cm', 2], [2, 'cm', 2], [1, 'mm', .1]];
    const P = (teks, bx, by, lx, ly, kanan) => ({teks, t: [[bx, by]], lx, ly, kanan}), P2 = (a, b) => ({...a, t: [...a.t, ...b.t]});
    const TINGKAT = [
      {nama: 'seluruh perut', kata: 'Dua ginjal menempel di dinding belakang rongga perut, di kiri dan kanan tulang belakang. <b>Ginjal kanan sedikit lebih rendah</b> karena ada hati tepat di atasnya. Dari tiap ginjal, satu ureter turun ke kandung kemih.',
       bagian: [{n: 'Ginjal', label: [P('ginjal kanan', 82, 82, 6, 92), P('ginjal kiri', 168, 67, 354, 64, true)], kata: 'Letaknya di punggung bawah, sedikit di atas pinggang. Kiri di sini berarti <b>kiri pemilik tubuh</b>, jadi di gambar yang menghadapmu ginjal kiri ada di sebelah kananmu.'},
         {n: 'Ureter', label: [P2(P('ureter', 100, 128, 6, 232), P('', 150, 128, 0, 0))], kata: 'Dua saluran sepanjang sekitar 30 cm. Dindingnya berotot dan memeras urine turun ke kandung kemih, jadi tidak hanya mengandalkan gravitasi.'},
         {n: 'Kandung kemih', label: [P('kandung kemih', 125, 204, 354, 330, true)], kata: 'Kantong penampung yang muat 500 sampai 600 mL. Rasa ingin buang air kecil mulai terasa pada sekitar 150 mL. Dari sini urine keluar lewat <b>uretra</b>, dan uretra hanya satu.'}]},
      {nama: 'satu ginjal', kata: 'Satu ginjal panjangnya sekitar <b>11 cm</b>, kira-kira sebesar kepalan tanganmu. Darah masuk lewat arteri ginjal dan keluar lewat vena ginjal.',
       bagian: [{n: 'Ginjal', label: [P('ginjal, panjang 11 cm', 108, 60, 6, 60)], kata: 'Beratnya 125 sampai 175 gram. Bentuknya seperti kacang, dan lekukannya menghadap ke tulang belakang.'},
         {n: 'Arteri ginjal', label: [P('arteri ginjal', 190, 102, 354, 130, true)], kata: 'Darah kotor masuk lewat sini. Sepasang ginjal hanya sekitar setengah persen berat tubuhmu, tetapi menerima sekitar <b>seperempat darah</b> yang dipompa jantung, kira-kira 1,1 liter tiap menit.'},
         {n: 'Vena ginjal', label: [P('vena ginjal', 190, 123, 354, 196, true)], kata: 'Darah yang sudah bersih keluar lewat vena ginjal. <b>Vena digambar biru supaya mudah dibedakan dari arteri</b>; darah di dalamnya tetap merah.'},
         {n: 'Ureter', label: [P('ureter', 166, 238, 354, 338, true)], kata: 'Urine yang sudah jadi meninggalkan ginjal lewat satu pintu yang sama dengan pembuluh darahnya, lalu turun lewat ureter.'}]},
      {nama: 'ginjal dibelah', kata: 'Ginjal yang dibelah punya dua lapisan: <b>korteks</b> di luar dan <b>medula</b> di dalam. Urine menetes dari ujung piramida ke rongga di tengah, lalu turun lewat ureter.',
       bagian: [{n: 'Korteks', label: [P('korteks', 63, 125, 6, 232)], kata: 'Lapisan luar yang warnanya lebih terang. Semua glomerulus ada di sini, jadi penyaringan darah dimulai di lapisan ini.'},
         {n: 'Medula', label: [P('medula (piramida)', 88, 110, 6, 70)], kata: 'Lapisan dalam yang bergaris-garis dan berbentuk piramida. Lengkung Henle dan saluran pengumpul ada di sini. Ujung piramidanya disebut <b>papila</b>.'},
         {n: 'Pelvis', label: [P('pelvis', 148, 136, 354, 140, true)], kata: 'Rongga penampung di tengah ginjal. Urine menetes dari papila ke kaliks, berkumpul di pelvis, lalu turun ke ureter.'},
         {n: 'Ureter', label: [P('ureter', 173, 210, 354, 326, true)], kata: 'Dari pelvis, urine turun lewat ureter ke kandung kemih. Sampai di sini isinya tidak berubah lagi.'}]},
      {nama: 'satu nefron', kata: 'Perbesaran 50 kali: satu <b>nefron</b>, saringan terkecil ginjal. Tiap ginjal punya sekitar <b>satu juta nefron</b> seperti ini, dan semuanya bekerja bersamaan.',
       bagian: [{n: 'Glomerulus', label: [P('glomerulus', 102, 53, 6, 46)], kata: 'Gumpalan kapiler sebesar titik. Tekanan darah di dalamnya mendorong air dan zat kecil menembus dindingnya. Sel darah dan protein terlalu besar untuk lewat.'},
         {n: 'Kapsul Bowman', label: [P('kapsul Bowman', 83, 68, 6, 118)], kata: 'Mangkuk yang menadah cairan hasil saringan glomerulus. Cairan itu belum urine, namanya urine primer.'},
         {n: 'Lengkung Henle', label: [P('lengkung Henle', 104, 228, 6, 336)], kata: 'Bagian yang turun ke medula lalu naik lagi. Di sinilah sebagian besar air ditarik kembali ke darah, jadi cairannya menyusut banyak.'},
         {n: 'Saluran pengumpul', label: [P('saluran pengumpul', 227, 170, 354, 292, true)], kata: 'Pipa lurus tempat tetesan dari banyak nefron berkumpul, lalu turun menembus medula ke papila.'}]},
    ];
    // perjalanan setetes: tingkat, jalur dalam satuan kotak, warna, nama bagian, dan kalimatnya
    const JALAN = [
      [3, '117,0 119,9 128,29 129,42 119,48', MERAH, 'arteriol masuk', 'Setetes darah masuk ke nefron lewat arteriol.'],
      [3, '119,48 112,50 102,53 90,55 80,55', MERAH, 'glomerulus dan kapsul Bowman', 'Tekanan darah mendorong air dan zat kecil menembus dinding glomerulus, lalu kapsul Bowman menadahnya. Sel darah dan protein tertinggal di pembuluh, jadi <b>tetesnya sekarang cairan bening</b>, bukan darah.'],
      [3, '80,55 73,56 59,50 47,36 30,29 16,40 21,56 40,62 51,76 39,89 19,88 10,103 24,115 46,108 64,99 80,105 86,120', TOSKA, 'tubulus kontortus proksimal', 'Di pipa berkelok ini sebagian besar air, seluruh glukosa, dan garam diserap kembali ke darah.'],
      [3, '86,120 86,140 86,163 86,188 87,213 92,230 104,236 116,230 121,213 121,184 122,155', TOSKA, 'lengkung Henle', 'Tetesnya turun ke medula lalu naik lagi. Air terus ditarik kembali, jadi cairannya makin sedikit dan makin pekat.'],
      [3, '122,155 123,134 128,115 137,94 142,72 141,52 148,32 163,22 181,27 184,44 169,52 161,66 172,79 190,75 205,64 217,66 226,75', TOSKA, 'tubulus kontortus distal', 'Di sini tubuh menambahkan zat sisa yang masih tertinggal di darah, dan mengatur air serta garam menurut kebutuhan hari itu.'],
      [3, '226,75 227,122 227,197 227,250', TOSKA, 'saluran pengumpul', 'Tetes dari banyak nefron berkumpul di satu pipa lurus, lalu turun menembus medula.'],
      [2, '142,132 153,137 165,150 171,173 173,209 173,250', TOSKA, 'papila, pelvis, lalu ureter', 'Dari ujung piramida tetesnya jatuh ke pelvis, lalu turun lewat ureter ke kandung kemih. Sekarang ia sudah <b>urine sejati</b>.'],
    ].map(([t, j, w, n, k]) => ({t, j: lintas(j), w, n, k, lama: jepit(.75, lintas(j).panjang / 150, 1.8)}));

    const s = bidang(isi, YO + KOTAK * K, 'Ginjal diperbesar bertingkat: sepasang ginjal di perut, satu ginjal utuh, ginjal yang dibelah, lalu satu nefron.');
    s.innerHTML = `<g data-g="pita"></g><g data-g="gambar">${[0, 1].map(i => `<svg data-g="sikap${i}" x="0" y="${YO}" width="360" height="${KOTAK * K}" viewBox="0 0 ${KOTAK} ${KOTAK}" opacity="${i ? 0 : 1}"><image href="${GAMBAR}ginjal-tingkat.webp" width="${4 * KOTAK}" height="${KOTAK}"/></svg>`).join('')}</g><g data-g="atas"></g>`;
    const [pita, atas] = ['pita', 'atas'].map(n => s.querySelector(`[data-g="${n}"]`)), sikap = [0, 1].map(i => s.querySelector(`[data-g="sikap${i}"]`));
    const gT = geser((k => (isi.appendChild(k), k))(el('<div class="geser"></div>')), 'Perbesaran', [1, 4, 1, 1], v => TINGKAT[v - 1].nama + ', ' + (BIDANG[v - 1] < 1 ? '8 mm' : BIDANG[v - 1] + ' cm'), () => pindah(gT.v - 1));
    const pilihan = segmen(isi, 'Bagian ginjal', ['', '', '', ''], i => tunjuk(i)), tombolP = isi.querySelectorAll('.segmen button');
    const tombol = deret(isi, ['Ikuti setetes', 'Ulangi'], i => [ikuti, ulangi][i]()), kata = kabar(isi);
    let tingkat = 0, bagian = -1, jalan = null, lihat = {}, jejak = {}, henti = () => {}, lapisAtas = 0;

    const pasangSikap = (k, campur = 1) => { sikap[lapisAtas].setAttribute('viewBox', `${KOTAK * k} 0 ${KOTAK} ${KOTAK}`); sikap[lapisAtas].setAttribute('opacity', campur.toFixed(2)); };
    const pitaUkur = () => { const [n, satuan, cm] = BAR[tingkat], L = X(cm * KOTAK / BIDANG[tingkat]), kali = BIDANG[0] / BIDANG[tingkat];
      pita.innerHTML = `<text x="2" y="19" font-size="15" font-weight="700" fill="var(--ink)">perbesaran ${kali < 1.5 ? '1' : kali >= 10 ? tulis(kali) : tulis(kali, 1)}×</text><text x="${n1(352 - L - 8)}" y="19" font-size="15" font-weight="600" text-anchor="end" fill="var(--muted)">${n} ${satuan}</text>` +
        `<path d="M${n1(352 - L)} 9v11m0 -5.5H352m0 -5.5v11" stroke="var(--muted)" stroke-width="1.8" fill="none"/>`; };
    const tanda = (t, kuat = 1) => t.map(([bx, by]) => `<circle cx="${n1(X(bx))}" cy="${n1(Y(by))}" r="${n1(13 * kuat)}" fill="none" stroke="var(--ink)" stroke-width="2.2" opacity="${(.9 * kuat).toFixed(2)}"/>`).join('');
    const lukis = () => { const B = bagian >= 0 ? TINGKAT[tingkat].bagian[bagian] : null;
      atas.innerHTML = (B ? B.label.map(l => l.t.map(([bx, by]) => penunjuk(l.kanan ? l.lx - 4 : l.lx + 4, l.ly - 5, X(bx), Y(by))).join('') + (l.teks ? label(l.lx, l.ly, l.teks, l.kanan ? 'text-anchor="end"' : '') : '')).join('') + tanda(B.t || B.label.flatMap(l => l.t), 1) : '') +
        (jalan ? (([x, y]) => `<circle cx="${n1(X(x))}" cy="${n1(Y(y))}" r="9.5" fill="${jalan.w}" opacity=".3"/><circle cx="${n1(X(x))}" cy="${n1(Y(y))}" r="5.2" fill="${jalan.w}" stroke="var(--surface)" stroke-width="1.6"/>`)(jalan.titik) + label(180, YO + 22, jalan.n, 'text-anchor="middle"', 'var(--ink)') : ''); };
    const catat = k => { if(!jejak[k]){ jejak[k] = true; lapor(isi, {...jejak}); } };
    const tandaiTombol = () => { const B = TINGKAT[tingkat].bagian; tombolP.forEach((b, i) => { b.style.display = i < B.length ? '' : 'none'; b.textContent = i < B.length ? B[i].n : ''; b.disabled = !!jalan; }); pilihan(bagian); tombol.forEach(b => { b.disabled = !!jalan; }); gT.r.disabled = !!jalan; };

    const tunjuk = i => { bagian = i; const B = TINGKAT[tingkat].bagian[i]; (lihat[tingkat] = lihat[tingkat] || {})[B.n] = true;
      if(tingkat === 2 && lihat[2].Korteks && lihat[2].Medula) catat('irisan'); if(tingkat === 3 && lihat[3].Glomerulus) catat('nefron');
      kata(`<b>${B.label[0].teks || B.n}</b>: ${B.kata}`); tandaiTombol(); lukis(); };
    const pindah = (k, diam) => { if(k === tingkat) return; henti(); tingkat = k; bagian = -1; lapisAtas = 1 - lapisAtas; pasangSikap(k, 0); pitaUkur(); tandaiTombol(); lukis(); if(!diam) kata(TINGKAT[k].kata);
      henti = gerakkan(.45, t => { const u = mulus(t / .45); sikap[lapisAtas].setAttribute('opacity', u.toFixed(2)); sikap[1 - lapisAtas].setAttribute('opacity', (1 - u).toFixed(2)); }, () => { sikap[1 - lapisAtas].setAttribute('opacity', 0); }); gT.v = k + 1; };

    const ikuti = () => { henti(); bagian = -1; if(tingkat !== 3) pindah(3, true); let i = 0, t = 0;
      kata('Ikuti tetesnya. Mula-mula ia masih darah.'); jalan = {...JALAN[0], titik: JALAN[0].j(0)}; tandaiTombol();
      const maju = () => { if(!jalan) return; const L = JALAN[i]; jalan = {...L, titik: L.j(0)}; kata(L.k); tandaiTombol();
        henti = gerakkan(L.lama, x => { const u = x / L.lama; jalan.titik = L.j(u); if(i === 1 && u > .6) jalan.w = TOSKA; lukis(); }, () => { i++;
          if(i >= JALAN.length){ jalan = null; tandaiTombol(); lukis(); kata('Setetes tadi masuk sebagai <b>darah</b>, disaring di glomerulus, lalu berjalan lewat tubulus dan lengkung Henle sambil kehilangan hampir seluruh airnya. Dari papila ia jatuh ke pelvis dan turun lewat ureter ke kandung kemih.', 'ok'); catat('jalan'); return; }
          const ganti = JALAN[i].t !== tingkat; if(ganti) pindah(JALAN[i].t, true); setTimeout(maju, ganti ? 460 : 0); }); };
      maju(); };
    const ulangi = () => { henti(); jalan = null; bagian = -1; lihat = {}; if(tingkat !== 0) pindah(0, true); pasangSikap(0); pitaUkur(); tandaiTombol(); kata(AWAL); lukis(); };
    const AWAL = 'Geser perbesarannya satu per satu, dan ketuk nama bagian untuk melihat letaknya. Pembuluh biru di gambar itu vena, dan birunya hanya penanda.';
    pasangSikap(0); pitaUkur(); tandaiTombol(); kata(AWAL); lukis();
  });
  misi('ginjal', {irisan: k => k.irisan, nefron: k => k.nefron, jalan: k => k.jalan});

  /* ---------- 8. urine: tiga tahap di nefron dan keseimbangan air sehari ---------- */
  buat('urine', isi => {
    /* Angka tetap tiga tahap (OpenStax A&P 25.5 dan 25.6, untuk satu hari): filtrasi 180 L cairan, 180 g glukosa, 53 g urea;
       reabsorpsi mengembalikan hampir seluruh air, semua glukosa, dan 28 g urea; augmentasi menambahkan zat sisa lain, jadi urine berisi 25 g urea dan tanpa glukosa.
       Keseimbangan air (angka contoh untuk remaja, per hari): masuk = minum + makanan 800 + metabolisme 250.
       Keluar selain urine = napas 400 + keringat (250 sejuk, 500 biasa, 1.000 panas) + feses 100; main bola 1 jam menambah keringat 800 dan napas 150.
       Urine = masuk - keluar selain urine, paling sedikit 500 mL karena urea tetap harus dibuang. */
    const MAKAN = 800, METAB = 250, NAPAS = 400, FESES = 100, KERINGAT = [250, 500, 1000], BOLA_K = 800, BOLA_N = 150, MIN = 500;
    const CUACA = ['Sejuk', 'Biasa', 'Panas'], SARING = 180, UREA_S = 53, UREA_K = 28, UREA_U = 25, GLU = 180;
    const hitung = (minum, cu, bola) => { const masuk = minum + MAKAN + METAB, keringat = KERINGAT[cu] + (bola ? BOLA_K : 0), napas = NAPAS + (bola ? BOLA_N : 0), lain = keringat + napas + FESES;
      const sisa = masuk - lain; return {masuk, keringat, napas, lain, urine: Math.max(MIN, sisa), kurang: Math.max(0, MIN - sisa), perlu: lain + MIN - MAKAN - METAB}; };
    const warnaUrine = u => { const p = jepit(0, (1800 - u) / 1300, 1); return `hsl(${n1(52 - 22 * p)} ${n1(58 + 32 * p)}% ${n1(84 - 44 * p)}%)`; };
    const sebut = u => u > 1600 ? 'banyak dan hampir bening' : u > 900 ? 'sedang, kuning muda' : 'sedikit dan kuning tua';

    /* ----- jalur cairan di dalam nefron, satuan gambar nefron-besar.webp (360 x 300) ----- */
    const BAGIAN = ['126,86 110,80 94,70', '94,70 78,63 63,46 43,38 26,51 32,71 55,78 68,94 53,110 29,109 19,127 36,141 62,133 84,122 103,129 110,147 110,172',
      '110,172 110,200 110,230 111,260 117,280 131,288 146,280 152,260 152,225 152,190 155,164', '155,164 161,141 171,116 177,90 177,66 185,42 203,30 224,36 228,56 210,66 200,83 214,98 236,93 254,80 270,84 284,95', '284,95 292,132 294,190 294,250 294,300'];
    const JALUR = lintas(BAGIAN.join(' ').split(/\s+/).filter((p, i, a) => !i || p !== a[i - 1]).join(' '));
    const UB = (() => { let a = 0; const u = [0]; BAGIAN.forEach(b => { a += lintas(b).panjang; u.push(a); }); return u.map(v => v / a); })();
    const ARTERIOL = lintas('147,0 150,14 160,38 162,53 150,61'), ARAH = u => { const [x1, y1] = JALUR(Math.max(0, u - .004)), [x2, y2] = JALUR(Math.min(1, u + .004)), L = Math.hypot(x2 - x1, y2 - y1) || 1; return [(y2 - y1) / L, -(x2 - x1) / L]; };
    const r0 = acak(23), BUTIR = [
      ...Array.from({length: 11}, (_, i) => ({j: 'air', d: .012 * i, pergi: i < 9 ? UB[1] + .04 + (UB[3] - UB[1] - .08) * (i / 9) : null, sisi: i % 2 ? 1 : -1})),
      ...Array.from({length: 3}, (_, i) => ({j: 'glu', d: .02 + .035 * i, pergi: UB[1] + .06 + .1 * i, sisi: i % 2 ? -1 : 1})),
      ...Array.from({length: 2}, (_, i) => ({j: 'urea', d: .03 + .05 * i, pergi: null, sisi: 1})),
      ...Array.from({length: 3}, (_, i) => ({j: 'urea', d: 0, mulai: UB[3] + .04 + .05 * i, tambah: true, sisi: i % 2 ? 1 : -1})),
    ].map(b => ({...b, g: r0() * 6.28}));

    const TINGGI = 400, KACA = i => `translate(${16 + 112 * i} 215) scale(.78)`;
    const s = bidang(isi, TINGGI, 'Satu nefron besar: cairan disaring di glomerulus, lalu berjalan lewat tubulus. Di bawahnya tabel jumlah air, glukosa, dan urea setiap hari.');
    s.innerHTML = '<g data-g="bawah"></g><g data-g="dasar"></g><g data-g="atas"></g>';
    const [gBawah, gDasar, gAtas] = ['bawah', 'dasar', 'atas'].map(n => s.querySelector(`[data-g="${n}"]`));
    const tandaiMode = segmen(isi, 'Tampilan', ['Tiga tahap', 'Air sehari'], i => gantiMode(i));
    const kotakCuaca = el('<div></div>'); isi.appendChild(kotakCuaca);
    const tandaiCuaca = segmen(kotakCuaca, 'Cuaca hari ini', CUACA, i => { cu = i; segarAir(); }), wadah = el('<div class="geser"></div>'); isi.appendChild(wadah);
    const gT = geser(wadah, 'Air minum hari ini', [500, 3500, 100, 1600], v => tulis(v) + ' mL', () => segarAir());
    const kotakBola = el('<div class="deret"><label class="saklar" style="min-height:40px"><input type="checkbox"> <span>Main bola 1 jam</span></label></div>'); isi.appendChild(kotakBola);
    const cBola = kotakBola.querySelector('input'); cBola.onchange = () => segarAir();
    const tombol = deret(isi, ['Jalankan tiga tahap', 'Matikan penyerapan glukosa', 'Ulangi'], i => [jalankan, saklarGlu, ulangi][i]()), kata = kabar(isi);
    let mode = -1, cu = 1, glu = true, maju = 0, tahap = 0, jejak = {}, henti = () => {}, jalan = false;

    /* ----- tampilan 1: tiga tahap di nefron ----- */
    const garis = str => 'M' + str.trim().split(/\s+/).map(p => p.replace(',', ' ')).join('L');
    const WILAYAH = [['l', 130, 67, 46], ['j', 27, 53, garis(BAGIAN[1] + ' ' + BAGIAN[2])], ['j', 165, 29, garis(BAGIAN[3] + ' ' + BAGIAN[4])]], KAPSUL = [[106, 80], [99, 68], [104, 56], [116, 86], [121, 51]];
    const butirGambar = (x, y, j, o = 1) => `<circle cx="${n1(x)}" cy="${n1(y)}" r="${j === 'air' ? 4.2 : 4.8}" fill="${j === 'air' ? TOSKA : j === 'glu' ? JINGGA : UNGU}" stroke="var(--surface)" stroke-width="1.2" opacity="${o.toFixed(2)}"/>`;
    const tahapDari = u => u < UB[1] ? 1 : u < UB[3] ? 2 : 3;
    const nefron = () => { const T = jalan || maju > 0 ? tahapDari(maju) : 0, kini = [];
      BUTIR.forEach(b => { const u = maju - b.d; if(u <= 0 || u < (b.mulai || 0)) return; const [dx, dy] = ARAH(b.pergi != null ? b.pergi : b.mulai != null ? b.mulai : u), g = 1.4 * Math.sin(60 * maju + b.g);
        if(b.pergi != null && u > b.pergi){ const q = (u - b.pergi) * 16; if(q > 1.6) return; const [x, y] = JALUR(b.pergi); kini.push(butirGambar(x + dx * 15 * q * b.sisi + g, y + dy * 15 * q * b.sisi, b.j, Math.max(0, 1 - q / 1.6))); return; }
        if(b.tambah){ const q = jepit(0, (u - b.mulai) * 14, 1), [x, y] = JALUR(b.mulai); kini.push(butirGambar(x + dx * 15 * (1 - q) * b.sisi, y + dy * 15 * (1 - q) * b.sisi, b.j, q)); return; }
        const [x, y] = JALUR(Math.min(u, 1)); kini.push(butirGambar(x + g, y + g, b.j)); });
      const saring = maju > 0 && maju < UB[1] ? KAPSUL.map(([x, y], i) => butirGambar(x, y, 'air', jepit(0, 1.4 * maju / UB[1] - .16 * i, 1))).join('') : '';
      const darah = maju < UB[1] + .02 ? Array.from({length: 5}, (_, i) => { const q = (maju * 2.2 + i / 5) % 1, [x, y] = ARTERIOL(q); return `<circle cx="${n1(x)}" cy="${n1(y)}" r="4" fill="${MERAH}" opacity="${Math.min(1, 7 * (1 - q)).toFixed(2)}"/>`; }).join('') : '';
      const W = WILAYAH[Math.max(0, T - 1)], nama = ['', 'Filtrasi', 'Reabsorpsi', 'Augmentasi'][T], [bx, by] = W[0] === 'l' ? [W[1] - W[3] + 5, W[2] - W[3] + 5] : [W[1], W[2]];
      const bingkai = W[0] === 'l' ? `<circle cx="${W[1]}" cy="${W[2]}" r="${W[3]}" fill="none" stroke="var(--ink)" stroke-width="2.4" stroke-dasharray="8 6" opacity=".8"/>`
        : `<path d="${W[3]}" fill="none" stroke="var(--ink)" stroke-width="36" stroke-linecap="round" stroke-linejoin="round" opacity=".17"/><path d="${W[3]}" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="7 6" opacity=".5"/>`;
      const sorot = T ? bingkai + `<circle cx="${bx}" cy="${by}" r="13" fill="var(--ink)"/><text x="${bx}" y="${by + 5.6}" font-size="16" font-weight="800" text-anchor="middle" fill="var(--surface)">${T}</text>` + label(bx + 17, by + 6, nama) : '';
      const panah = T === 2 ? [[62, 120], [38, 136], [128, 266]].map(([x, y]) => panahTepi(x, y, x - 26, y + 13, TOSKA, 4.2)).join('') : T === 3 ? [[213, 40], [248, 70]].map(([x, y]) => panahTepi(x + 28, y - 17, x, y, UNGU, 4.2)).join('') : '';
      return saring + `<path d="M0 155H360" stroke="var(--line-2)" stroke-width="1.4" stroke-dasharray="6 5"/>` + label(356, 150, 'korteks', 'text-anchor="end"', 'var(--muted)') + label(356, 172, 'medula', 'text-anchor="end"', 'var(--muted)') + darah + panah + kini.join('') + sorot; };
    const tabel = () => { const a = hitung(gT.v, cu, cBola.checked), kembali = SARING - a.urine / 1000, T = jalan ? tahapDari(maju) : tahap;
      const KOLOM = [168, 262, 354], ISI = [['air', SARING + ' L', tulis(kembali, 1) + ' L', tulis(a.urine / 1000, 2) + ' L'], ['glukosa', GLU + ' g', glu ? GLU + ' g' : '0 g', glu ? '0 g' : GLU + ' g'], ['urea', UREA_S + ' g', UREA_K + ' g', UREA_U + ' g']];
      return `<g font-size="15" font-weight="600" fill="var(--muted)"><text x="6" y="322">sehari</text>${['1 disaring', '2 kembali', '3 keluar'].map((t, i) => `<text x="${KOLOM[i]}" y="322" text-anchor="end">${t}</text>`).join('')}</g>` +
        ISI.map((baris, j) => `<rect x="2" y="${330 + 23 * j}" width="356" height="21" rx="6" fill="${j % 2 ? 'var(--surface-2)' : 'none'}"/><text x="6" y="${346 + 23 * j}" font-size="15" font-weight="700" fill="var(--ink)">${baris[0]}</text>` +
          baris.slice(1).map((v, i) => `<text x="${KOLOM[i]}" y="${346 + 23 * j}" font-size="15" font-weight="${i === 2 ? 800 : 600}" text-anchor="end" fill="${T > i ? 'var(--ink)' : 'var(--muted)'}">${T > i ? v : '?'}</text>`).join('')).join(''); };

    /* ----- tampilan 2: air masuk dan air keluar sehari ----- */
    const SKALA = .0315, DASAR = 180;
    const batang = (x, nama, bagian, jumlah) => { let y = DASAR; const r = bagian.map(([, v, w]) => { const h = v * SKALA; y -= h; return `<rect x="${x}" y="${n1(y)}" width="76" height="${n1(h)}" fill="${w}" stroke="var(--surface)" stroke-width="1"/>`; }).join('');
      return r + label(x + 38, y - 8, tulis(jumlah) + ' mL', 'text-anchor="middle"') + `<text x="${x + 38}" y="${DASAR + 19}" font-size="15" font-weight="600" text-anchor="middle" fill="var(--muted)">${nama}</text>`; };
    const daftar = (x, y, judul, baris) => `<text x="${x}" y="${y}" font-size="15" font-weight="700" fill="var(--ink)">${judul}</text>` +
      baris.map(([n, v, w], i) => `<rect x="${x}" y="${y + 9 + 21 * i}" width="11" height="11" rx="3" fill="${w}"/><text x="${x + 17}" y="${y + 19 + 21 * i}" font-size="15" font-weight="600" fill="var(--muted)">${n}</text><text x="${x + 146}" y="${y + 19 + 21 * i}" font-size="15" font-weight="700" text-anchor="end" fill="var(--ink)">${tulis(v)}</text>`).join('');
    const isiGelas = () => CUACA.map((n, i) => { const b = hitung(gT.v, i, cBola.checked), t = jepit(16, b.urine * .035, 102), w = warnaUrine(b.urine);
      return `<g transform="${KACA(i)}"><path d="M17 126V${n1(126 - t)}h66V126z" fill="${w}"/><ellipse cx="50" cy="${n1(126 - t)}" rx="33" ry="4.6" fill="${w}"/><ellipse cx="50" cy="${n1(126 - t)}" rx="33" ry="4.6" fill="#fff" opacity=".25"/></g>`; }).join('');
    const airBawah = () => { const a = hitung(gT.v, cu, cBola.checked), masuk = [['minum', gT.v, TOSKA], ['makanan', MAKAN, BIRU], ['metabolisme', METAB, 'var(--muted)']];
      const keluar = [['urine', a.urine, TOSKA], ['keringat', a.keringat, JINGGA], ['napas', a.napas, BIRU], ['feses', FESES, 'var(--muted)']];
      return batang(16, 'masuk', masuk, a.masuk) + batang(102, 'keluar', keluar, a.urine + a.lain) + daftar(202, 26, 'Air masuk (mL)', masuk) + daftar(202, 110, 'Air keluar (mL)', keluar) + isiGelas(); };
    const airAtas = () => CUACA.map((n, i) => { const b = hitung(gT.v, i, cBola.checked);
      return label(55 + 112 * i, 352, n, 'text-anchor="middle"', i === cu ? 'var(--ink)' : 'var(--muted)') + label(55 + 112 * i, 372, tulis(b.urine) + ' mL', 'text-anchor="middle"', b.kurang ? MERAH : 'var(--ink)'); }).join('') +
      `<rect x="${12 + 112 * cu}" y="213" width="84" height="124" rx="12" fill="none" stroke="var(--ink)" stroke-width="2.2"/>` + label(180, 392, 'warna urine pada cuaca yang berbeda', 'text-anchor="middle"', 'var(--muted)');

    const lukis = () => { if(mode){ gBawah.innerHTML = airBawah(); gAtas.innerHTML = airAtas(); } else { gBawah.innerHTML = ''; gAtas.innerHTML = nefron() + tabel(); } };
    const catat = k => { if(!jejak[k]){ jejak[k] = true; lapor(isi, {...jejak}); } };
    const segarAir = () => { tandaiCuaca(cu); const a = hitung(gT.v, cu, cBola.checked);
      if(a.kurang) kata(`Air yang keluar selain urine <b>${tulis(a.lain)} mL</b>, lebih banyak daripada yang masuk. Ginjal menahan air sebisanya, jadi urinenya mentok di <b>500 mL</b> dan warnanya tua. Tubuhmu masih kekurangan <b>${tulis(a.kurang)} mL</b>: hari ini kamu perlu minum sedikitnya <b>${tulis(a.perlu)} mL</b>.`, 'no');
      else { kata(`Air masuk <b>${tulis(a.masuk)} mL</b>, dan yang keluar selain urine ${tulis(a.lain)} mL. Sisanya menjadi urine: <b>${tulis(a.urine)} mL</b>, ${sebut(a.urine)}.` + (cu === 2 && cBola.checked ? ` Dengan cuaca panas dan main bola satu jam, kamu harus minum sedikitnya <b>${tulis(a.perlu)} mL</b> supaya tidak kekurangan air.` : ''), cu === 2 && cBola.checked ? 'ok' : '');
        if(cu === 2 && cBola.checked) catat('hemat'); }
      if(mode) lukis(); };
    const gantiMode = i => { if(i === mode) return; henti(); jalan = false; mode = i; tandaiMode(i);
      s.setAttribute('aria-label', i ? 'Dua batang air masuk dan air keluar sehari, lalu tiga gelas urine untuk cuaca sejuk, biasa, dan panas.' : 'Satu nefron besar: cairan disaring di glomerulus, lalu berjalan lewat tubulus. Di bawahnya tabel jumlah air, glukosa, dan urea setiap hari.');
      gDasar.innerHTML = i ? CUACA.map((n, k) => `<g transform="${KACA(k)}"><svg width="100" height="150" viewBox="${100 * k} 0 100 150"><image href="${GAMBAR}gelas-urine.webp" width="300" height="150"/></svg></g>`).join('') : `<image href="${GAMBAR}nefron-besar.webp" width="360" height="300"/>`;
      [kotakCuaca, wadah, kotakBola].forEach(e => { e.style.display = i ? '' : 'none'; }); tombol[0].style.display = tombol[1].style.display = i ? 'none' : '';
      if(i) segarAir(); else { maju = 0; tahap = 0; kata(AWAL); } lukis(); };

    const JEDA = [[0, 'Tekanan darah di glomerulus mendorong air dan zat kecil menembus dinding kapiler. Sel darah dan protein terlalu besar, jadi tertinggal. Sehari <b>180 liter</b> cairan tersaring.'],
      [UB[1], 'Cairannya masuk ke tubulus. Di sepanjang pipa berkelok dan lengkung Henle, air, glukosa, dan garam ditarik kembali ke darah. Glukosa dan garam ditarik dengan <b>bantuan energi sel</b>, dan airnya mengikuti sendiri.'],
      [UB[3], 'Di tubulus distal dan saluran pengumpul, tubuh menambahkan zat sisa yang masih tertinggal di darah. Inilah <b>augmentasi</b>, dan hasilnya urine sejati.']];
    const majuDari = t => t < 1.8 ? UB[1] * jepit(0, (t - .25) / 1.55, 1) : t < 5.6 ? UB[1] + (UB[3] - UB[1]) * (t - 1.8) / 3.8 : UB[3] + (1 - UB[3]) * jepit(0, (t - 5.6) / 2.4, 1);
    const jalankan = () => { henti(); maju = 0; tahap = 0; jalan = true; tombol.forEach(b => { b.disabled = true; }); let ke = 0;
      henti = gerakkan(8.4, t => { maju = majuDari(t); while(ke < 3 && maju >= JEDA[ke][0]){ kata(`<b>${ke + 1}. ${['Filtrasi', 'Reabsorpsi', 'Augmentasi'][ke]}.</b> ${JEDA[ke][1]}`); tahap = ke + 1; ke++; } lukis(); },
        () => { jalan = false; tahap = 3; tombol.forEach(b => { b.disabled = false; }); const a = hitung(gT.v, cu, cBola.checked);
          kata(glu ? `Dari <b>180 liter</b> yang disaring, hampir semuanya kembali ke darah. Yang keluar hari ini <b>${tulis(a.urine)} mL</b> urine, berisi 25 gram urea dan <b>tanpa glukosa sama sekali</b>.`
            : 'Penyerapan glukosanya dimatikan, jadi <b>180 gram gula</b> ikut keluar bersama urine. Gula itu menarik air, jadi urinenya bertambah banyak dan orangnya cepat haus. Pada keadaan biasa, seluruh glukosa diserap kembali di tubulus proksimal.', 'ok');
          catat(glu ? 'tiga' : 'glukosa'); lukis(); }); };
    const saklarGlu = () => { glu = !glu; tombol[1].textContent = glu ? 'Matikan penyerapan glukosa' : 'Nyalakan penyerapan glukosa';
      kata(glu ? 'Penyerapan glukosa menyala lagi. Jalankan tiga tahapnya sekali lagi.' : 'Penyerapan glukosanya dimatikan. Sekarang jalankan tiga tahapnya, lalu lihat baris glukosa di tabel.'); if(!jalan){ maju = 0; tahap = 0; lukis(); } };
    const ulangi = () => { henti(); jalan = false; maju = 0; tahap = 0; glu = true; cu = 1; gT.v = 1600; cBola.checked = false; tombol[1].textContent = 'Matikan penyerapan glukosa'; tombol.forEach(b => { b.disabled = false; });
      tandaiCuaca(cu); if(mode) segarAir(); else kata(AWAL); lukis(); };
    const AWAL = 'Jalankan tiga tahapnya, lalu lihat tabel di bawah terisi satu kolom demi satu kolom. Titik toska air, jingga glukosa, dan ungu urea serta zat sisa lain.';
    gantiMode(0);
  });
  misi('urine', {tiga: k => k.tiga, hemat: k => k.hemat, glukosa: k => k.glukosa});
})();
