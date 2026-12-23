/* Menjelajah sel hewan: model buatan Blender, organel bisa diketuk, dan perjalanan insulin lima langkah. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, [{GLTFLoader}, {DRACOLoader}] = await Promise.all([import('three/addons/loaders/GLTFLoader.js'), import('three/addons/loaders/DRACOLoader.js')]);
  const ORGANEL = {
    inti: {nama: 'Inti sel', cari: /^(selubung_inti|nukleoplasma|nukleolus|pori_inti|kromatin)/, di: [-.34, .80, -.28], jarak: 2.6, tugas: 'Menyimpan DNA, resep semua protein.', rusak: 'Sel tidak bisa membuat protein baru atau membelah.'},
    ribosom: {nama: 'Ribosom', cari: /^ribosom_bebas/, di: [-.05, .02, 1.02], jarak: 1.9, tugas: 'Merangkai protein dari resep. Butir biru kecil ini tersebar di sitoplasma dan menempel di retikulum endoplasma kasar.', rusak: 'Tidak ada enzim baru, sel berhenti bekerja.'},
    rekasar: {nama: 'Retikulum endoplasma kasar', pendek: 'RE kasar', cari: /^(retikulum_kasar|ribosom_menempel)/, di: [-1.14, .34, -1.02], jarak: 2.5, tugas: 'Membuat protein yang akan dikirim ke luar sel. Permukaannya kasar karena penuh ribosom.', rusak: 'Protein salah bentuk dan menumpuk.'},
    rehalus: {nama: 'Retikulum endoplasma halus', pendek: 'RE halus', cari: /^retikulum_halus/, di: [-1.12, .14, .62], jarak: 2.3, tugas: 'Membuat lemak dan menetralkan racun.', rusak: 'Racun dan obat lebih lama tinggal di sel hati.'},
    golgi: {nama: 'Badan Golgi', cari: /^(golgi|ujung_golgi)/, di: [1.10, .30, -.65], jarak: 2.1, tugas: 'Mengemas protein dan menentukan tujuannya.', rusak: 'Protein salah alamat.'},
    vesikel: {nama: 'Vesikel', cari: /^vesikel/, di: [1.70, .10, -.40], jarak: 1.9, tugas: 'Gelembung kecil pembawa barang dari satu bagian sel ke bagian lain.', rusak: 'Protein yang sudah jadi tidak pernah sampai.'},
    mito: {nama: 'Mitokondria', cari: /^(mitokondria|tepi_mitokondria|matriks|krista)/, di: [.59, .10, .67], jarak: 1.9, tugas: 'Mengubah gula menjadi energi. Lipatan di dalamnya memperluas tempat kerja.', rusak: 'Otot dan otak lebih dulu terganggu karena paling butuh energi.'},
    lisosom: {nama: 'Lisosom', cari: /^lisosom/, di: [1.28, .22, .86], jarak: 1.8, tugas: 'Mencerna bahan yang tidak dipakai lagi.', rusak: 'Bahan itu menumpuk, seperti pada penyakit Pompe.'},
    sentriol: {nama: 'Sentriol', cari: /^sentriol/, di: [.52, .26, .05], jarak: 1.5, tugas: 'Membantu menarik kromosom saat sel membelah.', rusak: 'Pembagian kromosom terganggu.'},
    rangka: {nama: 'Rangka sel', cari: /^mikrotubulus/, di: [-.42, .10, .62], jarak: 2.2, tugas: 'Benang halus yang menjaga bentuk sel dan menjadi rel bagi vesikel.', rusak: 'Bentuk sel berubah dan pengiriman barang macet.'},
    membran: {nama: 'Membran sel', cari: /^membran/, di: [.35, .06, 1.96], jarak: 3.4, tugas: 'Mengatur apa yang boleh masuk dan keluar.', rusak: 'Isi sel bocor, lalu sel mati.'},
    sito: {nama: 'Sitoplasma', cari: /^sitoplasma/, di: [.10, -.02, 1.66], jarak: 3.0, tugas: 'Cairan kental tempat semua organel berada dan banyak reaksi berlangsung.', rusak: 'Kalau terlalu encer atau terlalu kental, reaksinya melambat.'},
  };

  /* ---------- panggung dan cahaya ---------- */
  S.R.toneMappingExposure = 1.08; dunia.environmentIntensity = .50; dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#152150'); g.addColorStop(.55, '#0d1638'); g.addColorStop(1, '#0a1029'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  S.cahaya([-3.6, 5.2, 2.4], 2.5, 2.8, 0xfff0dc); const isi = new T.DirectionalLight(0xbfd2ff, .45), tepi = new T.DirectionalLight(0xffc9ee, 1.1); isi.position.set(4, 3, 3); tepi.position.set(2, 3, -5); dunia.add(isi, tepi); kamera.fov = 30;

  /* ---------- model ---------- */
  const draco = new DRACOLoader(); draco.setDecoderPath('https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/libs/draco/gltf/'); const gltf = await new GLTFLoader().setDRACOLoader(draco).parseAsync(Uint8Array.from(atob(MODEL_SEL), c => c.charCodeAt(0)).buffer, ''); draco.dispose();
  const sel = gltf.scene, jala = [], malam = new T.Color(0x101a40); dunia.add(sel);
  sel.traverse(o => { if(!o.isMesh) return; const nama = o.name || o.parent.name, k = Object.keys(ORGANEL).find(k => ORGANEL[k].cari.test(nama) || ORGANEL[k].cari.test(o.parent.name)); o.material = o.material.clone(); o.userData.k = k; o.userData.asal = o.material.color.clone(); o.userData.f = 1; o.castShadow = !/^(ribosom|mikrotubulus)/.test(nama); o.receiveShadow = true; jala.push(o); });
  let redup = null;
  function sorot(k){   // organel lain digelapkan supaya yang dibahas menonjol
    redup = k; const awal = jala.map(o => o.userData.f), akhir = jala.map(o => !k || (Array.isArray(k) ? k : [k]).includes(o.userData.k) ? 1 : ['sito', 'membran'].includes(o.userData.k) ? .42 : .24);
    S.tween(450, q => jala.forEach((o, i) => { const f = o.userData.f = awal[i] + (akhir[i] - awal[i]) * q; o.material.color.copy(malam).lerp(o.userData.asal, f); }));
  }

  /* ---------- nama organel ---------- */
  const lebar = S.panggung.clientWidth >= 640, label = {}; for(const [k, o] of Object.entries(ORGANEL)) label[k] = S.label(o.pendek || o.nama, o.di, {tekan: () => pilih(k), dy: -16, tampil: lebar});
  const tampilNama = () => { for(const k in label) label[k].tampil = cNama.nilai && langkah < 0; S.minta(); };

  /* ---------- memilih organel ---------- */
  const kartu = S.tambah('<section aria-live="polite"><h2>Organel</h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div></section>'), isiKartu = kartu.querySelector('.kabar');
  const dekati = (di, jarak, ms = 1000) => { const j = jarak * Math.max(1, 1.05 / kamera.aspect); S.terbang([di[0] * .92 + .10 * j, di[1] + .66 * j, di[2] + .74 * j], di, ms); };
  const utuh = (ms = 1000) => { const j = Math.max(1, 1.16 / kamera.aspect); S.terbang([.28 * j, -.30 + 5.0 * j, .05 + 5.45 * j], [0, -.30, .05], ms); };
  function pilih(k, diam){
    if(langkah >= 0) akhiri(true); const o = ORGANEL[k]; sorot(k); isiKartu.innerHTML = `<b>${o.nama}</b><br>${o.tugas}<br><span style="color:var(--muted)">Kalau rusak:</span> ${o.rusak}`; if(!diam) dekati(o.di, o.jarak);
    [...daftar.children].forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k)); if(k === 'inti') Lab.misi('inti'); if(k === 'mito') Lab.misi('energi'); S.minta();
  }
  const pilihan = S.tambah('<details><summary style="font-weight:600;cursor:pointer;font-size:15px">Pilih dari daftar</summary><div class="segmen" role="group" aria-label="Daftar organel" style="margin-top:9px"></div></details>'), daftar = pilihan.querySelector('.segmen');
  Object.entries(ORGANEL).forEach(([k, o]) => { const b = S.el('<button type="button" aria-pressed="false"></button>'); b.dataset.k = k; b.textContent = o.nama; b.onclick = () => pilih(k); daftar.append(b); });
  const petunjuk = () => { isiKartu.textContent = 'Ketuk salah satu organel di model untuk melihat tugasnya.'; [...daftar.children].forEach(b => b.setAttribute('aria-pressed', false)); }; petunjuk();
  const semua = () => { if(langkah >= 0) akhiri(true); sorot(null); petunjuk(); utuh(); }; S.tombol('Lihat seluruh sel', semua);
  const cNama = S.centang({nama: 'Tampilkan nama organel', nilai: lebar, ubah: () => tampilNama()});
  const sinar = new T.Raycaster(), kena = e => { const r = kv.getBoundingClientRect(); sinar.setFromCamera(new T.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), kamera); return sinar.intersectObjects(jala, false)[0]?.object.userData.k; }; let turun = null;
  kv.addEventListener('pointerdown', e => { turun = [e.clientX, e.clientY]; }); kv.addEventListener('pointerup', e => { if(!turun || Math.hypot(e.clientX - turun[0], e.clientY - turun[1]) > 6) return; turun = null; if(langkah >= 0) return; const k = kena(e); if(k) pilih(k); });
  let sibuk = 0; kv.addEventListener('pointermove', e => { if(e.buttons || langkah >= 0 || performance.now() - sibuk < 60) return; sibuk = performance.now(); const k = kena(e); kv.style.cursor = k && !['sito', 'membran'].includes(k) ? 'pointer' : ''; });

  /* ---------- perjalanan insulin ---------- */
  const terang = (w, k = .9) => new T.MeshStandardMaterial({color: w, emissive: w, emissiveIntensity: k, roughness: .35}), kurir = new T.Group(); kurir.visible = false; dunia.add(kurir);
  const resep = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(Array.from({length: 13}, (_, i) => new T.Vector3((i - 6) * .026, .022 * Math.sin(i * 1.35), .022 * Math.cos(i * 1.35)))), 90, .0085, 10), terang(0xffd84a)); resep.castShadow = true;
  const manik = new T.SphereGeometry(.0215, 20, 14), rantai = new T.Group(), jadi = new T.Group(); for(let i = 0; i < 11; i++){ const b = new T.Mesh(manik, terang(i % 3 ? 0xff7eb6 : 0xffb3d3, .55)); b.position.set(.052 * Math.cos(i * .98), .03 * Math.sin(i * 1.7), .052 * Math.sin(i * .98)); rantai.add(b); }
  for(let i = 0; i < 7; i++){ const b = new T.Mesh(manik, terang(0xffe36a, .8)), a = i / 6 * 2 * Math.PI; b.position.set(...(i < 6 ? [.045 * Math.cos(a), .018 * (i % 2 ? 1 : -1), .045 * Math.sin(a)] : [0, 0, 0])); b.userData.asal = b.position.clone(); jadi.add(b); }
  const kulit = new T.Mesh(new T.SphereGeometry(.105, 48, 32), new T.MeshPhysicalMaterial({color: 0xffb648, transparent: true, opacity: .34, roughness: .08, clearcoat: 1, emissive: 0xff9a1f, emissiveIntensity: .35, depthWrite: false})), suluh = new T.PointLight(0xffd68a, 1.1, 1.3, 1.4); suluh.position.y = .25; kurir.add(resep, rantai, jadi, kulit, suluh);
  const wujud = (...w) => { [resep, rantai, jadi, kulit].forEach(x => { x.visible = w.includes(x); }); jadi.children.forEach(b => b.position.copy(b.userData.asal)); kulit.scale.setScalar(1); kulit.material.opacity = .34; };
  const P = {dna: [-.30, .42, -.20], pori: [-.80, .52, -.72], re: [-1.08, .44, -1.02], golgi: [.86, .40, -.58], jadi: [1.50, .36, -.80], membran: [1.76, .22, -.92], luar: [2.12, .30, -1.10]}, busur = (...t) => new T.CatmullRomCurve3(t.map(p => new T.Vector3(...p)), false, 'centripetal');
  const LANGKAH = [
    {judul: 'Resepnya disalin di inti sel', teks: 'DNA menyimpan resep insulin. Resep itu disalin menjadi mRNA, lalu salinannya keluar lewat pori inti.', organ: ['inti'], awal: () => wujud(resep), jalur: busur(P.dna, [-.52, .66, -.44], P.pori), pandang: [-.55, .35, -.48], jarak: 2.1},
    {judul: 'Dirangkai di retikulum endoplasma kasar', teks: 'Ribosom yang menempel di sana membaca salinan resep, lalu merangkai bakal insulin.', organ: ['rekasar'], awal: () => wujud(resep), tengah: () => wujud(rantai), jalur: busur(P.pori, [-.95, .50, -.88], P.re), pandang: [-.98, .30, -.92], jarak: 1.9},
    {judul: 'Naik gelembung kecil', teks: 'Bakal insulin dibungkus vesikel, lalu dibawa ke badan Golgi di seberang inti.', organ: ['vesikel', 'golgi', 'rekasar'], awal: () => wujud(rantai, kulit), jalur: busur(P.re, [-.55, .72, -1.42], [.20, .74, -1.12], P.golgi), pandang: [-.10, .25, -.85], jarak: 3.3},
    {judul: 'Dikemas di badan Golgi', teks: 'Badan Golgi memasukkannya ke vesikel baru. Di dalam vesikel itu bakal insulin dipotong menjadi insulin yang siap bekerja.', organ: ['golgi'], awal: () => wujud(rantai), tengah: () => wujud(jadi, kulit), jalur: busur(P.golgi, [1.18, .54, -.68], P.jadi), pandang: [1.15, .25, -.66], jarak: 1.9},
    {judul: 'Keluar dari sel', teks: 'Saat gula darah naik, vesikel menempel ke membran lalu membuka. Insulin keluar dan masuk ke aliran darah.', organ: ['membran'], awal: () => wujud(jadi, kulit), jalur: busur(P.jadi, [1.64, .32, -.86], P.membran), pandang: [1.72, .15, -.90], jarak: 2.3, akhir: () => { const a = kurir.position.clone(), b = new T.Vector3(...P.luar); henti = S.tween(1700, q => { kulit.material.opacity = .34 * (1 - Math.min(1, q * 2)); kulit.scale.setScalar(1 + q * .5); kurir.position.lerpVectors(a, b, q); jadi.children.forEach((c, i) => c.position.copy(c.userData.asal).multiplyScalar(1 + q * 3.4).add(new T.Vector3(.05 * q * (i % 3), .06 * q * Math.sin(i * 2), .07 * q * ((i % 2) - .5)))); }, () => { henti = null; Lab.misi('kirim'); }); }},
  ];
  let langkah = -1, henti = null; const kisah = S.tambah('<section aria-live="polite"><h2>Perjalanan insulin</h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div><div style="display:flex;gap:8px;margin-top:10px"></div></section>'), isiKisah = kisah.querySelector('.kabar'), tombol = kisah.lastElementChild;
  const bBalik = S.tombol('Kembali', () => ke(langkah - 1), tombol), bLanjut = S.tombol('Mulai', () => langkah === LANGKAH.length - 1 ? akhiri() : ke(langkah + 1), tombol, 'btn primary sm');
  function awalKisah(){ isiKisah.textContent = 'Insulin dibuat di sel pankreas. Ikuti satu molekulnya melewati empat organel sampai keluar dari sel.'; bLanjut.textContent = 'Mulai perjalanan'; bBalik.hidden = true; }
  function ke(i){
    if(henti){ henti(); henti = null; } if(i < 0){ akhiri(); return; } langkah = i; const l = LANGKAH[i]; tampilNama(); petunjuk(); sorot(l.organ); kurir.visible = true; l.awal(); isiKisah.innerHTML = `<span style="color:var(--muted)">Langkah ${i + 1} dari ${LANGKAH.length}</span><br><b>${l.judul}</b><br>${l.teks}`; bBalik.hidden = false; bLanjut.textContent = i === LANGKAH.length - 1 ? 'Selesai' : 'Lanjut';
    dekati(l.pandang, l.jarak, 1100); let sudah = false; henti = S.tween(2600, q => { l.jalur.getPointAt(q, kurir.position); kurir.rotation.y = q * 5; if(l.tengah && q > .62 && !sudah){ sudah = true; l.tengah(); } }, () => { henti = null; if(l.akhir) l.akhir(); }); if(i === 1) Lab.buktikan('Ribosom di retikulum endoplasma kasar yang merangkainya. Inti sel hanya menyimpan resepnya.');
    kv.setAttribute('aria-label', `Model sel hewan. ${l.judul}. ${l.teks}`);
  }
  function akhiri(diam){ if(henti){ henti(); henti = null; } langkah = -1; kurir.visible = false; awalKisah(); tampilNama(); if(!diam){ sorot(null); utuh(); } }
  awalKisah(); kv.setAttribute('aria-label', 'Model sel hewan yang dibelah. Pilih organel dari daftar di panel.');

  Object.assign(kontrol, {minDistance: 1.1, maxDistance: 16, maxPolarAngle: 1.5}); S.ulang(() => { akhiri(true); semua(); }); S.keadaan = {get langkah(){ return langkah; }, get sorot(){ return redup; }}; S.kendaliUji = {pilih, ke, akhiri, semua, cNama};
  let pertama = true; S.ubahUkuran.push(() => { if(pertama){ pertama = false; utuh(0); } }); utuh(0);
});
