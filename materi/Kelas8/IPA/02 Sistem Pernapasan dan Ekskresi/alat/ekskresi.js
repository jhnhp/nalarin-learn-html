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
  // memanggil fn(true) saat alatnya terlihat di layar dan fn(false) saat tidak, supaya gerak yang terus berjalan bisa berhenti
  const awasi = (s, fn) => new IntersectionObserver(e => fn(e.at(-1).isIntersecting)).observe(s);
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
    const BX = 72.6, IKON = 56, ATAS = 18, KOTAK = 100, BARIS = 130, TINGGI = 32, SELANG = 36, AIR = 2500;
    const s = bidang(isi, BARIS + ZAT.length * SELANG + 4, 'Lima pintu keluar tubuh di atas: ginjal, paru-paru, kulit, hati, dan usus besar. Di bawahnya tujuh kartu zat yang harus dipasangkan.');
    const angka = hasil(isi, ['Zat sisa yang cocok', 'Air keluar yang ditemukan']), tombol = deret(isi, ['Ulangi'], () => ulangi()), kata = kabar(isi), taruh = ZAT.map(() => []);
    let pilih = -1, terbang = null, henti = () => {};
    const ikon = (k, x, y, w) => `<svg x="${n1(x)}" y="${n1(y)}" width="${n1(w)}" height="${n1(w)}" viewBox="${150 * k} 0 150 150"><image href="${GAMBAR}organ-ikon.webp" width="750" height="150"/></svg>`;
    const pusatOrgan = i => [jepit(80, BX * i + BX / 2, 280), ATAS + 32], pusatZat = i => [92, BARIS + SELANG * i + TINGGI / 2];
    const cocok = () => ZAT.filter((z, i) => !z.bukan && taruh[i].length).length, airnya = () => ZAT.reduce((j, z, i) => j + taruh[i].reduce((a, k) => a + ((z.air || {})[k] || 0), 0), 0);

    const lukis = () => jagaFokus(s, () => {
      const organ = ORGAN.map((nama, i) => { const x = BX * i + 1, isiP = taruh.some((d, j) => d.includes(i));
        return `<g data-t="o${i}" role="button" tabindex="0" aria-label="Taruh di ${PINTU[i]}" style="cursor:pointer"><rect x="${n1(x)}" y="${ATAS}" width="${n1(BX - 5)}" height="${KOTAK}" rx="12" fill="${pilih < 0 ? 'var(--surface-2)' : 'var(--surface)'}" stroke="${pilih < 0 ? 'var(--line-2)' : 'var(--ink)'}" stroke-width="${pilih < 0 ? 1.2 : 2.2}"${pilih < 0 ? '' : ' stroke-dasharray="7 4"'}/>` +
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
    const kotakCuaca = el('<div style="margin-top:10px"></div>'); isi.appendChild(kotakCuaca); kotakCuaca.previousElementSibling.style.marginTop = '8px';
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
    const gantiMode = i => { if(i === mode) return; henti(); jalan = false; tombol.forEach(b => { b.disabled = false; }); mode = i; tandaiMode(i);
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

  /* ---------- 9. keringat: yang menguap dan yang menetes ---------- */
  buat('keringat', isi => {
    /* Angka contoh untuk remaja 50 kg. Udara 30 °C dan kulit 34 °C; tekanan uap air jenuhnya 4,24 dan 5,32 kPa.
       Panas yang sanggup dibawa uap: E = 144 x (5,32 - kelembapan x 4,24) x (1 + 0,7 x kipas) watt, dibulatkan ke puluhan. Angka 144 = 16,5 x 5,8 W/m2K x 1,5 m2 (hubungan Lewis);
       5,8 W/m2K setara udara yang bergerak 0,5 m/detik karena badannya bergerak, dan kipas tingkat 3 setara 3,6 m/detik.
       Panas yang harus dibawa keringat: duduk 30 W, berlari 400 W. Panas tubuh yang lain pergi langsung ke udara. Menguapkan 1 gram keringat memerlukan 2.426 J (PMC6397408),
       jadi keringat yang keluar = panas itu / 2.426 J, dan yang tidak sempat menguap menetes. Suhu badan naik (400 - E) x 600 detik / (50 kg x 3.474 J/kg °C) setiap 10 menit (PMC5079215). */
    const PERLU = [30, 400], UAPAIR = `color-mix(in srgb, ${TOSKA} 74%, var(--ink))`, KATA_A = ['mati', 'pelan', 'sedang', 'kencang'], gram = w => Math.round(w * 600 / 2426) / 10;
    const hitung = (rh, kipas, lari) => { const mampu = 10 * Math.round(14.4 * (5.32 - rh / 100 * 4.24) * (1 + .7 * kipas)), perlu = PERLU[+lari], uap = Math.min(perlu, mampu);
      return {mampu, perlu, uap, sisa: perlu - uap, keluar: gram(perlu), menguap: gram(uap), menetes: gram(perlu) - gram(uap), basah: perlu / mampu, naik: (perlu - uap) * 600 / (50 * 3474)}; };

    /* Bidang: adegan kulit y 0-228 (gambar 360 x 250, dasar lemaknya dipotong), lalu tabel. Permukaan kulit y 98 (belakang) sampai 119 (depan), pori (118; 118) dan (286; 118). */
    const TA = 228, KULIT = 98, PORI = [118, 286], SALURAN = PORI.map(x => lintas('121,174 122,166 121,158 121,150 119,145 117,139 119,134 117,130 119,126 117,122 118,118'.replace(/(\d+),/g, (_, a) => +a + x - 118 + ',')));
    const s = bidang(isi, 340, 'Potongan kulit dengan dua kelenjar keringat. Di atasnya udara berisi titik-titik uap air. Di bawahnya tabel keringat yang menguap dan yang menetes.');
    s.innerHTML = `<defs><clipPath id="keringat-bingkai"><rect width="360" height="${TA}" rx="14"/></clipPath><clipPath id="keringat-kulit"><rect x="24" y="119" width="312" height="${TA - 119}"/></clipPath>` +
      `<linearGradient id="keringat-kabut" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="${TOSKA}"/><stop offset=".35" stop-color="${TOSKA}" stop-opacity=".5"/><stop offset="1" stop-color="${TOSKA}" stop-opacity="0"/></linearGradient><linearGradient id="keringat-gerah" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff2a10"/><stop offset=".45" stop-color="#ff3b1f" stop-opacity=".75"/><stop offset="1" stop-color="#ff3b1f" stop-opacity="0"/></linearGradient>` +
      `<linearGradient id="keringat-sisi"><stop offset=".02" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset=".98" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="keringat-tepi"><rect width="360" height="${TA}" fill="url(#keringat-sisi)"/></mask>` +
      `<pattern id="keringat-kurang" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="${MERAH}" opacity=".2"/><path d="M0 0V6" stroke="${MERAH}" stroke-width="3"/></pattern></defs>` +
      `<g clip-path="url(#keringat-bingkai)"><rect width="360" height="${TA}" fill="var(--surface-2)"/><rect width="360" height="${TA}" data-g="lembap" fill="${TOSKA}" opacity="0"/><g mask="url(#keringat-tepi)"><rect data-g="kabut" width="360" fill="url(#keringat-kabut)" opacity="0"/></g><g data-g="udara"></g><image href="${GAMBAR}kulit-potong.webp" width="360" height="250"/>` +
      `<g clip-path="url(#keringat-kulit)"><rect data-g="gerah" x="24" y="119" width="312" height="84" fill="url(#keringat-gerah)" opacity="0"/><g data-g="dalam"></g></g><g data-g="air"></g><g data-g="uap"></g><g data-g="label"></g></g><g data-g="tabel"></g>`;
    const [lembap, kabut, gUdara, gerah, gDalam, gAir, gUap, gLabel, gTabel] = ['lembap', 'kabut', 'udara', 'gerah', 'dalam', 'air', 'uap', 'label', 'tabel'].map(n => s.querySelector(`[data-g="${n}"]`));
    const tandai = segmen(isi, 'Kegiatan', ['Duduk', 'Berlari'], i => { lari = !!i; if(lari) sudah = true; segar(); }), ulang = el('<button type="button" class="btn sm">Ulangi</button>'); isi.querySelector('.segmen').parentElement.appendChild(ulang); ulang.onclick = () => ulangi();
    const wadah = el('<div class="geser"></div>'); isi.appendChild(wadah);
    const gL = geser(wadah, 'Kelembapan', [40, 95, 5, 60], v => v + '%, ' + (v < 55 ? 'kering' : v < 75 ? 'sedang' : v < 90 ? 'lembap' : 'sangat lembap'), () => segar());
    const gA = geser(wadah, 'Kipas angin', [0, 3, 1, 0], v => KATA_A[v], () => segar()), kata = kabar(isi);
    let lari = false, sudah = false, jejak = {}, t = 0; const v = {rh: 60, a: 0, basah: .1, banjir: 0, panas: 0, genang: 0}, antre = {uap: 0, panas: 0, tetes: [.5, 0]}; let UAP = [], PANAS = [], TETES = [];

    /* ----- udara: banyaknya titik mengikuti tekanan uap air pada tiap ketinggian. Di atas kulit basah ada lapisan lembap setebal 30 satuan, dan kipas menipiskannya ----- */
    const r0 = acak(41), TITIK = Array.from({length: 96}, (_, i) => ({x: 372 * r0() - 6, f: (i * .618034 + .13) % 1, p: r0() * 6.28, z: 40}));
    const tetes = (x, y, r, o = .9) => `<path d="M${n1(x - r)} ${n1(y)}C${n1(x - .94 * r)} ${n1(y - .53 * r)} ${n1(x - .5 * r)} ${n1(y - .78 * r)} ${n1(x)} ${n1(y - .78 * r)}S${n1(x + .94 * r)} ${n1(y - .53 * r)} ${n1(x + r)} ${n1(y)}C${n1(x + .61 * r)} ${n1(y + .22 * r)} ${n1(x - .61 * r)} ${n1(y + .22 * r)} ${n1(x - r)} ${n1(y)}Z" fill="#8fdde0" fill-opacity="${o.toFixed(2)}" stroke="#2f9ea3" stroke-width="${n1(Math.min(1.5, .5 + r * .07))}"/>` +
      `<path d="M${n1(x - .6 * r)} ${n1(y - .33 * r)}q${n1(.22 * r)} ${n1(-.24 * r)} ${n1(.5 * r)} ${n1(-.25 * r)}" fill="none" stroke="#fff" stroke-width="${n1(Math.min(2, .5 + r * .1))}" stroke-linecap="round"/>`;
    // butir keringat di permukaan kulit: [x, y, mulai tampak pada kebasahan sekian, jari-jari terbesar]
    const BUTIR = [[62, 108, .5, 6], [196, 105, .55, 5.5], [312, 107, .6, 6], [150, 113, .66, 8], [250, 112, .7, 7.5], [84, 114, .76, 7], [40, 114, .82, 6.5], [176, 110, .86, 6], [328, 114, .9, 6]];
    const jatuh = (x, y, r) => `<path d="M${n1(x)} ${n1(y - 1.75 * r)}C${n1(x + .45 * r)} ${n1(y - .8 * r)} ${n1(x + r)} ${n1(y - .45 * r)} ${n1(x + r)} ${n1(y + .05 * r)}A${n1(r)} ${n1(r)} 0 1 1 ${n1(x - r)} ${n1(y + .05 * r)}C${n1(x - r)} ${n1(y - .45 * r)} ${n1(x - .45 * r)} ${n1(y - .8 * r)} ${n1(x)} ${n1(y - 1.75 * r)}Z" fill="#8fdde0" stroke="#2f9ea3" stroke-width="1"/><path d="M${n1(x - .5 * r)} ${n1(y - .1 * r)}v${n1(.3 * r)}" stroke="#fff" stroke-width="1.3" stroke-linecap="round"/>`;
    const kejar = (a, b, h, lama) => a + (b - a) * (1 - Math.exp(-h / lama));

    const langkah = h => { const k = hitung(gL.v, gA.v, lari); t += h; v.rh = kejar(v.rh, gL.v, h, .25); v.a = kejar(v.a, gA.v, h, .3); v.basah = kejar(v.basah, Math.min(1.1, k.basah), h, .6); v.banjir = kejar(v.banjir, k.menetes > .05 ? 1 : 0, h, .55); v.panas = kejar(v.panas, k.sisa / 210, h, .9);
      TITIK.forEach(d => { d.x += (5 * Math.sin(.8 * t + d.p) + 42 * v.a * (.3 + .7 * Math.min(1, d.z / 28))) * h; if(d.x > 368) d.x -= 376; if(d.x < -8) d.x += 376; });
      if(!sudah) return;
      // tiap 75 joule panas digambar satu titik jingga: naik dari pembuluh darah, lalu pergi bersama uap kalau ada air yang menguap
      antre.panas += h * k.perlu / 75; for(; antre.panas > 1; antre.panas--) PANAS.push({x: 34 + 292 * r0(), u: 0, p: r0() * 6.28});
      antre.uap += h * k.uap / 75; for(; antre.uap > 1; antre.uap--){ const i = Math.floor(r0() * 12), B = BUTIR.filter(b => v.basah > b[2] + .05), q = i < 5 || !B.length ? [PORI[i % 2] + 8 * (r0() - .5), 112] : v.banjir > .5 ? [34 + 292 * r0(), 108] : B[i % B.length]; UAP.push({x: q[0], y: q[1] - 6, u: 0, p: r0() * 6.28, g: 40 + 26 * r0()}); }
      [PANAS, UAP].forEach((D, j) => D.forEach(b => { b.u += h / (j ? 1.55 : 1.7); if(j) b.x += (34 * v.a * Math.min(1, 2 * b.u) + 6 * Math.cos(3 * t + b.p)) * h; })); PANAS = PANAS.filter(b => b.u < 1); UAP = UAP.filter(b => b.u < 1);
      if(k.menetes > .05) antre.tetes.forEach((q, i) => { antre.tetes[i] += h / jepit(.6, 2 / k.menetes ** .75, 2.8); if(antre.tetes[i] > 1){ antre.tetes[i]--; TETES.push({i, u: 0}); } });
      TETES.forEach(b => { b.u += h; }); TETES = TETES.filter(b => b.u < 1.35); v.genang = kejar(v.genang, k.menetes > .05 ? 1 : 0, h, k.menetes > .05 ? 3 : 1.2); };

    const lukis = () => { const ca = v.rh / 100 * 4.24, tebal = 30 / (1 + .7 * v.a), lebih = (5.32 - ca) * Math.min(1, v.basah), isiUap = z => ca * z + lebih * tebal * (1 - Math.exp(-z / tebal)), penuh = isiUap(94), banyak = Math.min(96, penuh * .16);
      lembap.setAttribute('opacity', (.03 + .42 * jepit(0, v.rh / 100 - .38, .6)).toFixed(3)); const tinggi = Math.min(90, 2.3 * tebal); kabut.setAttribute('y', n1(KULIT + 2 - tinggi)); kabut.setAttribute('height', n1(tinggi)); kabut.setAttribute('opacity', jepit(0, .2 * lebih, .62).toFixed(3));
      let d = ''; TITIK.forEach((b, i) => { if(i >= banyak) return; let a = 0, c = 94; for(let j = 0; j < 9; j++){ const m = (a + c) / 2; if(isiUap(m) < b.f * penuh) a = m; else c = m; } b.z += (a - b.z) * .12; d += `M${n1(b.x)} ${n1(KULIT - 1 - b.z + 2.4 * Math.sin(1.3 * t + b.p))}h.01`; });
      const angin = Array.from({length: Math.round(3 * v.a)}, (_, i) => { const x = (i * 131 + t * (120 + 38 * v.a) * (1 + .12 * (i % 3))) % 470 - 90, y = 32 + (i * 37) % 60; return `<path d="M${n1(x)} ${y}q14 -5 28 0t28 0" fill="none" stroke="var(--muted)" stroke-width="1.8" stroke-linecap="round" opacity=".5"/>`; }).join('');
      gUdara.innerHTML = `<path d="${d}" stroke="${UAPAIR}" stroke-width="4" stroke-linecap="round" opacity=".85"/>${angin}`;
      gerah.setAttribute('opacity', (v.panas * (.5 + .1 * Math.sin(3 * t))).toFixed(3));
      gDalam.innerHTML = PANAS.map(b => { const o = Math.sin(Math.PI * Math.min(1, b.u * 1.02)); return `<g transform="translate(${n1(b.x + 3 * Math.sin(4 * t + b.p))} ${n1(184 - 62 * b.u)})" opacity="${o.toFixed(2)}"><circle r="6.6" fill="#ffb02e" opacity=".35"/><circle r="3.4" fill="#ffb02e" stroke="#fff" stroke-width=".8"/></g>`; }).join('');
      const alir = Math.sqrt(hitung(gL.v, gA.v, lari).keluar) * .28, naikAir = sudah ? SALURAN.map((f, j) => [0, 1, 2].map(i => { const [x, y] = f((t * alir + i / 3 + j * .17) % 1); return `<circle cx="${n1(x)}" cy="${n1(y)}" r="1.9" fill="#f2ffff" opacity="${lari ? .95 : .45}"/>`; }).join('')).join('') : '';
      const besar = 18 * Math.sqrt(jepit(0, (v.basah - .12) / .9, 1)), alun = i => .35 * Math.sin(2.2 * t + i), b = v.banjir;
      let film = ''; if(b > .02){ film = `M27 101H333Q341 102 340.5 112L338 121`; for(let x = 336, i = 0; x > 24; x -= 26, i++) film += `Q${x - 13} ${n1(121 + 4.6 * b + 1.6 * Math.sin(1.6 * t + i * 1.9))} ${x - 26} 121`; film = `<path d="${film}L19.5 112Q19 102 27 101Z" fill="#8fdde0" fill-opacity="${(.62 * b).toFixed(2)}" stroke="#2f9ea3" stroke-width="1.1" stroke-opacity="${b.toFixed(2)}"/><path d="M42 105.5H98M140 104.5H176M232 106H300" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity="${(.8 * b).toFixed(2)}"/>`; }
      gAir.innerHTML = naikAir + film + `<g opacity="${(1 - .6 * b).toFixed(2)}">` + BUTIR.map(([x, y, m, r], i) => { const q = jepit(0, (v.basah - m) / .2, 1); return q > .04 ? tetes(x, y, r * Math.sqrt(q) + alun(i) * .5) : ''; }).join('') + '</g>' + (besar > 2 ? PORI.map((x, i) => tetes(x, 117.5, besar + alun(3 * i), .9 - .25 * b)).join('') : '') +
        (v.genang > .03 ? [12, 348].map(x => `<ellipse cx="${x}" cy="${TA - 3}" rx="${n1(11 * v.genang)}" ry="${n1(3 * v.genang)}" fill="#8fdde0" stroke="#2f9ea3" stroke-width="1"/>`).join('') : '') +
        TETES.map(({i, u}) => { const x = i ? 347 : 13; if(u < .4) return jatuh(x - (i ? 1 : -1) * 5 * (1 - u / .4), 116 + 3 * u / .4, 1.6 + 9 * u); const q = u - .4, y = 119 + 250 * q * q; if(y < TA - 7) return jatuh(x, y, 5.2); const w = q - .636; return `<g stroke="#2f9ea3" stroke-width="1.6" stroke-linecap="round" opacity="${jepit(0, 1 - w * 3.2, 1).toFixed(2)}"><path d="M${n1(x - 4 - 16 * w)} ${TA - 9 - 12 * w}l-2.4 -3.6M${n1(x + 4 + 16 * w)} ${TA - 9 - 12 * w}l2.4 -3.6"/></g>`; }).join('');
      gUap.innerHTML = UAP.map(b => { const y = b.y - b.g * (1 - (1 - b.u) ** 1.7), o = 1 - b.u; return `<g transform="translate(${n1(b.x)} ${n1(y)})"><circle r="${n1(8 + 3 * b.u)}" fill="${JINGGA}" opacity="${(.32 * o).toFixed(2)}"/><circle r="5.4" fill="${JINGGA}" opacity="${(.85 * o).toFixed(2)}"/><circle r="2.6" fill="${UAPAIR}" stroke="var(--surface)" stroke-width=".7" opacity="${Math.min(1, 3 * o).toFixed(2)}"/></g>`; }).join(''); };

    const lajur = (x, y, w, isi_, warna, kurang = 0) => `<rect x="${x}" y="${y}" width="${w}" height="15" rx="4" fill="var(--surface-2)"/>${isi_ > .4 ? `<rect x="${x}" y="${y}" width="${n1(isi_)}" height="15" rx="${n1(Math.min(4, isi_ / 2))}" fill="${warna}"/>` : ''}${kurang > .4 ? `<rect x="${n1(x + isi_ + 1.5)}" y="${y}" width="${n1(kurang - 1.5)}" height="15" rx="4" fill="url(#keringat-kurang)"/>` : ''}`;
    const tabel = () => { const k = hitung(gL.v, gA.v, lari), Y = TA + 38, teks = (x, y, t, a = '', w = 'var(--ink)') => `<text x="${x}" y="${y}" ${a} font-size="15" font-weight="700" fill="${w}">${t}</text>`, kanan = 'text-anchor="end"', redup = 'font-weight="600"';
      const isiBaris = [['menguap', k.menguap, k.uap, k.sisa], ['menetes', k.menetes, 0, 0]].map(([n, g, w, kurang], i) => { const y = Y + 25 * i; return teks(4, y, n) + lajur(78, y - 12, 70, sudah ? 7 * g : 0, TOSKA) + lajur(208, y - 12, 92, sudah ? w * .23 : 0, JINGGA, sudah ? kurang * .23 : 0) + teks(194, y, sudah ? tulis(g, g > .05 ? 1 : 0) + ' g' : '?', kanan) + teks(357, y, sudah ? w + ' W' : '?', kanan); }).join('');
      const naik = sudah && k.sisa, W = naik ? MERAH : 'var(--ink)', yS = Y + 58;
      gTabel.innerHTML = teks(78, TA + 19, 'keringat/menit', redup, 'var(--muted)') + teks(208, TA + 19, 'panas terbawa', redup, 'var(--muted)') + isiBaris +
        `<path d="M7 ${yS - 13}a3.4 3.4 0 0 1 6.8 0v8.4a5.6 5.6 0 1 1 -6.8 0z" fill="var(--surface)" stroke="${W}" stroke-width="1.8"/><path d="M10.4 ${yS}v${naik ? -12 : -6}" stroke="${W}" stroke-width="3.2" stroke-linecap="round"/><circle cx="10.4" cy="${yS}" r="3" fill="${W}"/>` +
        teks(24, yS + 2, naik ? `suhu badan naik ${tulis(k.naik, 1)} °C tiap 10 menit` : 'suhu badan tetap', '', W); };
    const tulisan = () => { gLabel.innerHTML = label(10, 20, 'udara 30 °C') + `<circle cx="226" cy="14.6" r="7.4" fill="${JINGGA}" opacity=".35"/><circle cx="226" cy="14.6" r="5" fill="${JINGGA}"/>` + label(236, 20, 'panas') + `<circle cx="294" cy="14.6" r="3" fill="${UAPAIR}"/>` + label(301, 20, 'uap air') + label(118, 217, 'kelenjar keringat', 'text-anchor="middle"', '#0a0f2c', '#fff'); };

    // kelembapan terendah yang membuat keringatnya menetes pada kipas ini
    const batas = () => lari && hitung(gL.v, gA.v, true).menetes > .05 && hitung(gL.v - 5, gA.v, true).menetes < .05;
    const pesan = () => { const k = hitung(gL.v, gA.v, lari), diam = hitung(gL.v, 0, lari), g = x => tulis(x, 1) + ' gram';
      if(!sudah) return kata('Kamu sedang duduk di udara 30 °C. Tekan <b>Berlari</b>, lalu lihat ke mana keringatmu pergi dan berapa panas yang dibawanya.');
      if(!lari) return kata('Saat duduk, sebagian besar panas tubuhmu pergi langsung ke udara. Keringatmu hanya perlu membawa <b>30 W</b>, jadi keluarnya sedikit dan sudah menguap sebelum sempat terlihat.');
      if(k.menetes < .05) return kata(!gA.v ? k.mampu > 400 ? `Udaranya lebih kering, jadi uap keringatmu sanggup membawa sampai <b>${k.mampu} W</b>. Itu lebih dari cukup untuk panas larimu, 400 W. Keringatmu habis menguap dan kulitmu lebih cepat kering.`
        : `Keringatmu keluar <b>${g(k.keluar)}</b> tiap menit, kira-kira dua sendok teh, dan semuanya sempat menguap. Tiap gramnya mengambil sekitar 2.400 joule panas dari kulitmu, jadi <b>400 W</b> (400 joule tiap detik) terbuang semua.`
        : diam.sisa ? `Kipasnya menyapu udara lembap yang menempel di atas kulitmu, jadi keringatmu menguap lebih cepat. <b>Tidak ada lagi yang menetes</b>, dan 400 W terbuang semua. Tanpa kipas, uapnya hanya sanggup membawa ${diam.uap} W.`
        : 'Di udara ini keringatmu sudah habis menguap walaupun tanpa kipas. Dengan kipas, kulitmu lebih cepat kering, tetapi panas yang terbuang tetap <b>400 W</b>.', 'ok');
      kata(gA.v ? `Kipasnya sudah membantu: yang menguap naik dari ${tulis(diam.menguap, 1)} menjadi <b>${g(k.menguap)}</b> tiap menit. Masih ada ${g(k.menetes)} yang menetes, jadi <b>${k.sisa} W</b> belum terbuang.`
        : batas() ? `<b>Keringatmu mulai menetes.</b> Makin banyak uap air di udara, makin lambat keringatmu menguap. Dari ${g(k.keluar)} tiap menit, yang sempat menguap ${g(k.menguap)}. Sisanya menetes <b>tanpa membawa panas</b>, jadi ${k.sisa} W tertinggal di badanmu.`
        : `Keringatmu tetap ${g(k.keluar)} tiap menit, tetapi yang sempat menguap hanya <b>${g(k.menguap)}</b>, karena udaranya sudah banyak berisi uap air. Sisanya menetes <b>tanpa membawa panas</b>, dan ${k.sisa} W tertinggal di badanmu.`, 'no'); };
    const segar = () => { const k = hitung(gL.v, gA.v, lari); tandai(+lari); tabel(); pesan(); if(tenang){ for(let i = 0; i < 50; i++) langkah(.05); lukis(); }
      if(batas()) jejak.menetes = true; if(lari && gL.v >= 90 && !gA.v) jejak.lembap = true; if(jejak.lembap && lari && gL.v >= 90 && k.menetes < .05) jejak.kipas = true; lapor(isi, {...jejak}); };
    const ulangi = () => { lari = sudah = false; jejak = {}; gL.v = 60; gA.v = 0; UAP = []; PANAS = []; TETES = []; Object.assign(v, {basah: .1, banjir: 0, panas: 0, genang: 0}); segar(); lukis(); };
    const tenang = matchMedia('(prefers-reduced-motion: reduce)').matches, gelung = putaran(h => { langkah(h); lukis(); });
    tulisan(); for(let i = 0; i < 40; i++) lukis(); segar(); if(!tenang) awasi(s, ya => { if(ya) gelung.mulai(); else gelung.henti(); });
  });
  misi('keringat', {menetes: k => k.menetes, lembap: k => k.lembap, kipas: k => k.kipas});

  /* ---------- 10. dialisis: urea menembus dinding serat ---------- */
  buat('dialisis', isi => {
    /* Dua ruang yang dipisahkan selaput: cairan tubuh 40 L dan cairan pembilas 0,2 L di dalam tabung (angka contoh). Urea pindah = 16 L/jam x (kadar darah - kadar pembilas), dan pembilas baru mengalir 48 L/jam (800 mL/menit).
       Selama mengalir, kadar pembilas seperempat kadar darah dan darahnya turun menurut C = C0 e^(-0,3 t): 150 menjadi 111, 82, 61, lalu 45 mg/dL sesudah 4 jam (turun 70%). Itu cocok dengan ukuran cuci darah yang cukup menurut NIDDK:
       K x t / V = 12 x 4 / 40 = 1,2 dan urea turun sedikitnya 65%. Kalau alirannya dihentikan, kadar kedua sisi sama dalam beberapa menit, C = (40 darah + 0,2 pembilas) / 40,2, lalu tidak berubah lagi.
       Batas normal 10-40 mg/dL dari urea nitrogen 5-20 mg/dL (NBK305) dikalikan 2,14. */
    const MULA = 150, JAM = 6, NORMAL = [10, 40], VD = 40, VP = .2, nilai = (q, u) => q.alir ? q.d0 * Math.exp(-.3 * u) : u ? (VD * q.d0 + VP * q.p0) / (VD + VP) : q.d0;

    /* Bidang: tabung y 0-92; serat yang diperbesar digeser D satuan ke atas: dinding atas y 133-143, rongga darah 143-207, dinding bawah 207-217, cairan pembilas 102-133 dan 217-250; lalu keterangan dan grafik. */
    const D = -6, LUBANG = [14.5, 25.5, 38, 50, 62, 73.5, 85.5, 97.5, 108, 121, 132, 145, 155.5, 167.5, 180, 191.5, 204, 215.5, 226.5, 239, 250.5, 262.5, 274, 286, 297, 310, 322, 333, 345];
    const RUANG = [[148, 202], [106.5, 127], [223, 245.5]], MULUT = [null, [145.5, 129], [204.5, 221]], KADAR0 = 30, GY = c => 400 - .56 * c, GX = j => 40 + 32 * j;
    const s = bidang(isi, 422, 'Tabung saringan cuci darah dan satu seratnya yang diperbesar. Darah mengalir di dalam serat, cairan pembilas di luarnya. Di bawahnya grafik kadar urea di darah setiap jam.');
    s.innerHTML = `<defs><clipPath id="serat-dalam"><rect x="9" y="100" width="342" height="152"/></clipPath></defs><svg width="360" height="92" viewBox="0 0 360 92"><path d="M0 59H46M314 59H360" stroke="#c0202c" stroke-width="10.5" opacity=".9"/><path data-g="selang" d="M104 0V19M256 0V19" stroke="${TOSKA}" stroke-width="9.5" opacity=".42"/><image href="${GAMBAR}mesin-cuci-darah.webp" width="360" height="250"/><rect x="111" y="36" width="138" height="46" fill="#b3121f" opacity=".3" style="mix-blend-mode:multiply"/></svg><g data-g="tabung"></g>` +
      `<path d="M170.5 65L9 102M189.5 65L351 102" stroke="var(--surface)" stroke-width="3.6"/><path d="M170.5 65L9 102M189.5 65L351 102" stroke="var(--muted)" stroke-width="1.4"/><path d="M9 102H351V134H9ZM9 216H351V250H9Z" fill="${TOSKA}" opacity=".17"/><path data-g="penuh" d="M9 102H351V134H9ZM9 216H351V250H9Z" fill="${UNGU}" opacity="0"/>` +
      `<g data-g="arus"></g><svg y="${130 + D}" width="360" height="96" viewBox="0 130 360 96"><image href="${GAMBAR}mesin-cuci-darah.webp" width="360" height="250"/></svg><g clip-path="url(#serat-dalam)"><g data-g="sel"></g><g data-g="urea"></g></g><g data-g="tulisan"></g><g data-g="grafik"></g>`;
    const [gTabung, penuh, gArus, gSel, gUrea, gTulisan, gGrafik] = ['tabung', 'penuh', 'arus', 'sel', 'urea', 'tulisan', 'grafik'].map(n => s.querySelector(`[data-g="${n}"]`));
    const tombol = deret(isi, ['Cuci 1 jam', 'Ulangi', 'Hentikan cairan pembilas'], i => [cuci, ulangi, keran][i]()), kata = kabar(isi);
    let r, t, jarak, jarakP, vd, vp, alir, darah, pembilas, riwayat, berjalan, UREA, antre, jejak = {}, terlihat = false;

    /* ----- titik urea: 1 titik kira-kira 5 mg/dL. b.s = 0 di dalam serat, 1 di cairan atas, 2 di cairan bawah; b.q terisi selama titiknya menembus dinding ----- */
    const baru = (x, w = 0) => ({x, w, s: 0, f: r(), p: r() * 6.28, q: null, y: 0, diam: true});
    const tinggi = b => RUANG[b.s][0] + (RUANG[b.s][1] - RUANG[b.s][0]) * b.f;
    const gerak = h => { t += h; vd = vd + ((berjalan ? 1 : 0) - vd) * (1 - Math.exp(-h / .22)); vp = vp + ((berjalan && alir ? 1 : 0) - vp) * (1 - Math.exp(-h / .3)); jarak += 85 * vd * h; jarakP += 110 * vp * h;
      const banyak = KADAR0 * darah / MULA; antre += h * 85 * vd * banyak / 342; for(; antre > 1; antre--) UREA.push(baru(8 - 6 * r()));
      const ada = [0, 0, 0]; UREA.forEach(b => { ada[b.q ? b.q.ke : b.s]++; }); const kurang = (KADAR0 * pembilas / MULA - ada[1] - ada[2]) / 6;
      UREA.forEach(b => { if(b.diam){ b.y = tinggi(b); b.diam = false; }
        if(b.q){ const q = b.q; q.u += h / .72; if(q.u >= 1){ b.s = q.ke; b.f = r(); b.x = q.xh; b.y = q.yb; b.q = null; } else if(q.u < .55){ const w = mulus(q.u / .55); b.x = q.x + (q.xh - q.x) * w; b.y = q.y + (q.ya - q.y) * w; } else { b.x = q.xh; b.y = q.ya + (q.yb - q.ya) * (q.u - .55) / .45; } return; }
        b.x += ((b.s ? -110 * vp : 85 * vd) + 12 * Math.sin(2.3 * t + b.p)) * h; b.y = jepit(RUANG[b.s][0], b.y + ((tinggi(b) - b.y) / .9 + 15 * Math.sin(1.9 * t + 1.7 * b.p) + 10 * Math.cos(3.1 * t + b.p)) * h, RUANG[b.s][1]);
        if(!alir && b.s) b.x = jepit(13, b.x, 347);
        if(berjalan && vd > .5 && b.x > 14 && b.x < 345 && r() < .6 * h * jepit(.12, 1 + (b.s ? -kurang : kurang), 2.8)){ const ke = b.s ? 0 : Math.abs(ada[1] - ada[2]) > 2 ? (ada[1] < ada[2] ? 1 : 2) : b.y < 175 ? 1 : 2, m = MULUT[ke || b.s], tuju = b.x + (b.s ? -110 * vp : 85 * vd) * .3, xh = LUBANG.reduce((a, l) => Math.abs(l - tuju) < Math.abs(a - tuju) ? l : a, 999); b.q = {u: 0, x: b.x, y: b.y, xh, ke, ya: m[ke ? 0 : 1], yb: m[ke ? 1 : 0]}; } });
      UREA = UREA.filter(b => b.s ? b.x > 5 : b.x < 356); };

    const SEL = [[12, 160], [52, 187], [93, 171], [131, 195], [172, 157], [209, 182], [251, 166], [290, 193], [334, 176]], PROTEIN = [[30, 178], [73, 156], [112, 191], [190, 199], [230, 154], [270, 183], [312, 160], [352, 199]], keliling = (x, d, n) => ((x + d) % n + n) % n;
    const panahKecil = (x, y, a, w) => `<path d="M-3.4 -3.8L1.6 0L-3.4 3.8" transform="translate(${n1(x)} ${n1(y)}) rotate(${a})" fill="none" stroke="${w}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>`;
    const lukis = () => { const bersih = [0, 1, 2];
      gTabung.innerHTML = `<g>${bersih.map(i => panahKecil(4 + keliling(13 * i + 4, .45 * jarak, 39), 59, 0, '#fff') + panahKecil(318 + keliling(13 * i + 4, .45 * jarak, 39), 59, 0, '#fff')).join('')}</g>` +
        (alir ? [0, 1].map(i => panahKecil(104, 25 - keliling(12 * i + 3, .35 * jarakP, 24), -90, TOSKA) + panahKecil(256, 1 + keliling(12 * i + 3, .35 * jarakP, 24), 90, TOSKA)).join('') : [104, 256].map(x => `<rect x="${x - 9}" y="8" width="18" height="6.5" rx="3" fill="${MERAH}" stroke="var(--surface)" stroke-width="1.6"/>`).join(''));
      gArus.innerHTML = vp > .05 ? [[108, 0], [118, 77], [128, 31], [225, 52], [236, 5], [246, 88]].map(([y, a], i) => [0, 171].map(b => { const x = 351 - keliling(a + b, jarakP, 342); return `<path d="M${n1(Math.max(9, x - 26))} ${y}H${n1(Math.max(9, x))}" stroke="${TOSKA}" stroke-width="1.8" stroke-linecap="round" opacity="${(.5 * vp).toFixed(2)}"/>`; }).join('')).join('') : '';
      gSel.innerHTML = SEL.map(([x, y], i) => { const a = keliling(x, jarak, 370) - 5, b = y + 2 * Math.sin(1.3 * t + i); return `<circle cx="${n1(a)}" cy="${n1(b)}" r="9.5" fill="#d8352f" stroke="#971a1f" stroke-width="1.4"/><circle cx="${n1(a)}" cy="${n1(b)}" r="4.2" fill="#b3221f"/>`; }).join('') +
        PROTEIN.map(([x, y], i) => `<circle cx="${n1(keliling(x, jarak, 370) - 5)}" cy="${n1(y + 2.4 * Math.sin(1.6 * t + 2 * i))}" r="5.4" fill="#8f98ad" stroke="#5a6283" stroke-width="1.3"/>`).join('');
      gUrea.innerHTML = UREA.map(b => `<circle cx="${n1(b.x)}" cy="${n1(b.y)}" r="3" fill="${UNGU}" stroke="var(--surface)" stroke-width=".9"/>`).join('');
      penuh.setAttribute('opacity', riwayat.length || berjalan ? (.2 * pembilas / MULA).toFixed(3) : 0); grafik(); };

    /* ----- grafik kadar di darah per jam, lalu dua kolom: kadar di darah dan di cairan pembilas saat ini ----- */
    const tek = (x, y, t, a = '', w = 'var(--ink)') => `<text x="${n1(x)}" y="${n1(y)}" ${a} font-size="15" font-weight="700" fill="${w}">${t}</text>`, tengah = 'text-anchor="middle"', redup = 'text-anchor="middle" font-weight="600"';
    const kolom = (x, c, tepi, nama, tahu) => `<path d="M${x - 17} ${GY(MULA) - 3}V${GY(0) - 4}q0 5 5 5h24q5 0 5 -5V${GY(MULA) - 3}" fill="var(--surface)" stroke="${tepi}" stroke-width="2" stroke-linecap="round"/>` + (c > 3 && tahu ? `<rect x="${x - 15.6}" y="${n1(GY(c))}" width="31.2" height="${n1(.56 * c - 1.4)}" rx="3.6" fill="${UNGU}" opacity=".88"/>` : '') +
      (tahu ? label(x, Math.min(GY(c) - 7, 385), Math.round(c), tengah) : label(x, 364, '?', tengah)) + tek(x, 416, nama, redup, 'var(--muted)');
    const grafik = () => { let d = `M${GX(0)} ${n1(GY(MULA))}`; riwayat.forEach((q, i) => { for(let u = .1; u <= q.u + .001; u += .1) d += `L${n1(GX(i + u))} ${n1(GY(nilai(q, u)))}`; });
      const T = [[0, MULA], ...riwayat.filter(q => q.u >= 1).map((q, i) => [i + 1, nilai(q, 1)])], akhir = riwayat.length ? riwayat.length - 1 + riwayat.at(-1).u : 0, tahu = riwayat.length > 0, beda = darah - pembilas;
      gGrafik.innerHTML = tek(2, 288, 'kadar urea (mg/dL)', 'font-weight="600"', 'var(--muted)') + `<rect x="${GX(0)}" y="${n1(GY(NORMAL[1]))}" width="${354 - GX(0)}" height="${n1(.56 * (NORMAL[1] - NORMAL[0]))}" fill="var(--ok)" opacity=".2"/><path d="M${GX(0)} ${GY(0)}H${GX(JAM) + 8}M${GX(0)} ${GY(0)}V${n1(GY(MULA) - 4)}" stroke="var(--line-2)" stroke-width="1.6" fill="none"/>` +
        tek(GX(0) + 6, 391, 'normal 10–40', '', 'color-mix(in srgb, var(--ok) 70%, var(--ink))') + Array.from({length: JAM + 1}, (_, j) => tek(GX(j), 416, j, redup, 'var(--muted)')).join('') + tek(2, 416, 'jam', 'font-weight="600"', 'var(--muted)') +
        `<path d="${d}" fill="none" stroke="${UNGU}" stroke-width="3" stroke-linejoin="round"/>` + (berjalan ? `<circle cx="${n1(GX(akhir))}" cy="${n1(GY(darah))}" r="4.4" fill="${UNGU}"/>` : '') +
        T.map(([j, c]) => `<circle cx="${GX(j)}" cy="${n1(GY(c))}" r="4.6" fill="${UNGU}" stroke="var(--surface)" stroke-width="1.6"/>` + label(GX(j), GY(c) - 9, Math.round(c), tengah)).join('') +
        kolom(275, darah, '#c0202c', 'darah', true) + kolom(331, tahu ? pembilas : 0, TOSKA, 'cairan', tahu) + (!tahu ? '' : Math.abs(beda) < 2 ? label(303, 377, '=', tengah) : panahTepi(294.5, 372, 311.5, 372, UNGU, jepit(2, beda / 24, 4.8))); };
    const tulisan = () => { gTulisan.innerHTML = ['darah', 'masuk'].map((w, i) => label(3, 17 + 17 * i, w)).join('') + ['darah', 'keluar'].map((w, i) => label(357, 17 + 17 * i, w, 'text-anchor="end"')).join('') + label(180, 19, alir ? 'cairan pembilas' : 'cairan berhenti', tengah, alir ? `color-mix(in srgb, ${TOSKA} 84%, var(--ink))` : MERAH) +
      `<circle cx="38" cy="263" r="3.4" fill="${UNGU}"/>` + tek(46, 268, 'urea') + `<circle cx="101" cy="263" r="5.4" fill="#8f98ad" stroke="#5a6283" stroke-width="1.3"/>` + tek(111, 268, 'protein') + `<circle cx="190" cy="263" r="7.6" fill="#d8352f" stroke="#971a1f" stroke-width="1.3"/><circle cx="190" cy="263" r="3.4" fill="#b3221f"/>` + tek(202, 268, 'sel darah merah'); };

    const catat = k => { if(!jejak[k]){ jejak[k] = true; lapor(isi, {...jejak}); } }, segar = () => { const habis = riwayat.length >= JAM; tombol[0].textContent = riwayat.length ? 'Cuci 1 jam lagi' : 'Cuci 1 jam'; tombol[2].textContent = alir ? 'Hentikan cairan pembilas' : 'Alirkan cairan pembilas'; tombol.forEach((b, i) => { b.disabled = berjalan || (!i && habis); b.style.opacity = b.disabled ? .45 : ''; }); tulisan(); lukis(); };
    const gelung = putaran(h => { gerak(h); if(berjalan) maju(h); lukis(); }), hidup = () => { if(terlihat || berjalan) gelung.mulai(); else gelung.henti(); }, tenang = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const maju = h => { const q = riwayat.at(-1); q.u = Math.min(1, q.u + h / (q.alir ? 3.8 : 4.6)); darah = nilai(q, q.u); const tuju = q.alir ? .25 * darah : darah; pembilas = q.u >= 1 ? tuju : pembilas + (tuju - pembilas) * (1 - Math.exp(-h / .8)); if(q.u >= 1) usai(q); };
    const cuci = () => { if(berjalan || riwayat.length >= JAM) return; berjalan = true; riwayat.push({d0: darah, p0: pembilas, alir, u: 0}); segar();
      kata(alir ? 'Satu jam dipercepat menjadi beberapa detik. Ikuti titik ungunya, lalu lihat ke mana cairan pembilas membawanya.' : 'Darahnya tetap mengalir, tetapi cairan di luar serat diam. Lihat titik ungu yang menumpuk di sana.');
      if(tenang) while(berjalan){ gerak(.05); maju(.05); } else hidup(); };
    const usai = q => { berjalan = false; const n = riwayat.length, a = Math.round(q.d0), b = Math.round(darah), T = riwayat.map(x => Math.round(x.d0) - Math.round(nilai(x, 1))), lancar = riwayat.every(x => x.alir), tutup = n >= JAM ? ' Grafiknya habis di jam ke-6, jadi tekan <b>Ulangi</b> untuk mencoba cara lain.' : '';
      if(!q.alir) kata(`Mesinnya menyala satu jam, tetapi urea di darah ${a === b ? 'tetap' : `hanya berubah dari ${a} menjadi`} <b>${b} mg/dL</b>. Cairan yang tidak diganti cepat penuh urea. Begitu kadarnya sama di kedua sisi, urea yang keluar <b>sama banyak</b> dengan yang kembali.` + tutup, 'no');
      else if(n === 1) kata(`Urea turun <b>${T[0]} mg/dL</b> dalam satu jam, dari ${a} menjadi ${b}. Tidak ada yang menyedotnya. Urea pindah sendiri lewat lubang dinding, karena kadarnya di cairan pembilas jauh lebih rendah. Tetapi ${b} masih hampir <b>tiga kali</b> batas normal.`);
      else if(n === 3 && lancar) kata(`Jam ke-3 urea turun <b>${T[2]} mg/dL</b>. Sekarang lihat isi seratnya: sel darah merah dan protein masih di sana, karena terlalu besar untuk lubang dindingnya. Saringan di ginjalmu, glomerulus, juga menahan keduanya.`);
      else if(n === 4 && lancar) kata(`Sesudah 4 jam ureanya tinggal <b>${b} mg/dL</b>, turun <b>70%</b> dan mendekati batas normal. Turunnya tiap jam makin sedikit, ${T.slice(0, 3).join(', ')}, lalu ${T[3]}, karena beda kadarnya makin kecil. Satu kali cuci darah memang sekitar 4 jam.`, 'ok');
      else if(riwayat[n - 2].alir) kata(`Jam ke-${n} urea hanya turun <b>${T[n - 1]} mg/dL</b>, padahal jam sebelumnya ${T[n - 2]}. Mesinnya sama, tetapi beda kadar di kedua sisi makin kecil, jadi ureanya makin lambat pindah.` + tutup);
      else kata(`Cairan pembilasnya mengalir lagi, dan urea di darah turun <b>${T[n - 1]} mg/dL</b> menjadi ${b}. Cairan baru membawa pergi urea yang sudah menembus dinding, jadi beda kadarnya terjaga.` + tutup);
      if(q.alir){ catat('sebentar'); if(riwayat.filter(x => x.alir).length >= 4) catat('empat'); } else catat('jenuh'); segar(); hidup(); };
    const keran = () => { alir = !alir; kata(alir ? 'Cairan pembilas baru siap mengalir lagi. Cuci satu jam lagi, lalu lihat garisnya.' : 'Cairan pembilasnya sekarang terkurung di luar serat dan tidak diganti. Tebak dulu apa yang terjadi pada garisnya, lalu cuci satu jam.'); segar(); };
    const ulangi = () => { r = acak(77); t = 0; jarak = jarakP = 0; vd = vp = 0; alir = true; darah = MULA; pembilas = 0; riwayat = []; berjalan = false; antre = 0; jejak = {}; UREA = Array.from({length: KADAR0}, (_, i) => baru(16 + 328 * ((i * .618034 + .21) % 1))); gerak(.01); kata(AWAL); segar(); };
    const AWAL = 'Ginjal orang ini sudah berhenti menyaring, jadi ureanya menumpuk sampai <b>150 mg/dL</b>. Nyalakan mesinnya satu jam, lalu ikuti titik ungu di dalam serat yang diperbesar.';
    ulangi(); if(!tenang) awasi(s, ya => { terlihat = ya; hidup(); });
  });
  misi('dialisis', {sebentar: k => k.sebentar, empat: k => k.empat, jenuh: k => k.jenuh});
})();
