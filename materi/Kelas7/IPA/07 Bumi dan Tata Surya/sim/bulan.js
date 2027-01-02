/* Fase Bulan: Bumi dan Bulan dilihat dari luar angkasa, ditambah teropong yang selalu melihat Bulan dari Bumi.
   Matahari di sumbu x positif; Bulan berputar berlawanan arah jarum jam bila dilihat dari atas kutub utara. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, {langit} = await import('./langit.js'), L = await langit(S, {pakaiBulan: true}), {tulis} = Alat, D = 3.3, SIKLUS = 29.5, RB = .5, v = new T.Vector3();
  const gelap = new T.Color(0x01030a);

  /* ---------- Bulan, Bumi, dan Matahari ---------- */
  const bulan = L.bulan(RB, {rinci: 128}); bulan.layers.enable(1); dunia.add(bulan);   // lapisan 1: yang terlihat di teropong
  const paku = L.paku(0, 0, '#ff5a3c', 1.5); paku.position.multiplyScalar(RB); paku.visible = false; bulan.add(paku);   // tanda di tengah sisi dekat
  const cincin = new T.Sprite(new T.SpriteMaterial({map: S.kanvas(256, 256, (x, w) => { x.strokeStyle = '#ffd77a'; x.lineWidth = 6; x.beginPath(); x.arc(w / 2, w / 2, w / 2 - 5, 0, 7); x.stroke(); }), transparent: true, depthWrite: false})); cincin.scale.setScalar(1.3); dunia.add(cincin);   // tanda bahwa Bulan bisa diseret
  const bumi = L.bumi(1); bumi.rotation.y = 2.5; dunia.add(bumi, L.bintang(1600)); const matahari = L.matahari(2.3); matahari.position.set(9.6, 0, 0); dunia.add(matahari);
  dunia.add(L.jalur(Array.from({length: 120}, (_, i) => new T.Vector3(D * Math.cos(i * Math.PI / 60), 0, D * Math.sin(i * Math.PI / 60))), 0x7f93ea, .014, {tutup: true, pekat: .75}), L.panahCahaya([-2.6, -1.3, 0, 1.3, 2.6].map(z => new T.Vector3(4.95, 0, z)), new T.Vector3(-1, 0, 0), .95, .024));
  const pandangan = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3()]), new T.LineBasicMaterial({color: 0xffd77a, transparent: true, opacity: .8})); dunia.add(pandangan);
  S.label('Bumi', [0, -1.02, 0], {dy: 16}); S.label('Bulan', () => v.copy(bulan.position).setY(-.52), {dy: 16}); S.label('Cahaya Matahari', [4.95, 0, 2.6], {dy: 22});

  /* ---------- teropong: Bulan dilihat dari Bumi ---------- */
  const mata = new T.PerspectiveCamera(20.5, 1, .1, 20); mata.layers.set(1); const rt = new T.WebGLRenderTarget(640, 640, {samples: 4, type: T.HalfFloatType}), atas = new T.Scene(), ko = new T.OrthographicCamera(0, 1, 1, 0, -10, 10), bahan = o => new T.MeshBasicMaterial({depthTest: false, ...o}), piring = new T.Mesh(new T.CircleGeometry(1, 96), bahan({map: rt.texture})), tepi = new T.Mesh(new T.RingGeometry(1, 1.035, 96), bahan({color: 0xffffff, toneMapped: false})); atas.add(piring, tepi);
  const judul = S.el('<div class="label3d" style="z-index:3">Dilihat dari Bumi</div>'); S.panggung.append(judul);
  S.sesudah.push((w, h) => { const r = Math.round(Math.max(60, Math.min(w * .18, h * .17, 132))), R = S.R, x = r + 18, y = h - r - 18, bg = dunia.background; ko.right = w; ko.top = h; ko.updateProjectionMatrix(); [piring, tepi].forEach(m => { m.position.set(x, y, 0); m.scale.setScalar(r); }); judul.style.transform = `translate(-50%,-50%) translate(${Math.max(x, judul.offsetWidth / 2 + 6)}px,${h - y + r + 18}px)`;
    mata.lookAt(bulan.position); mata.updateMatrixWorld(); dunia.background = gelap; R.setRenderTarget(rt); R.render(dunia, mata); R.setRenderTarget(null); dunia.background = bg; R.autoClear = false; R.clearDepth(); R.render(atas, ko); R.autoClear = true; });

  /* ---------- keadaan ---------- */
  const X = {hari: 11, putar: false, diam: false}; let tunda = 0;
  const nama = d => d < 9 || d > 351 ? 'Bulan baru' : d < 81 ? 'Sabit muda' : d < 99 ? 'Separuh awal' : d < 171 ? 'Cembung awal' : d < 189 ? 'Purnama' : d < 261 ? 'Cembung akhir' : d < 279 ? 'Separuh akhir' : 'Sabit tua';
  const info = S.tambah('<section aria-live="polite"><h2>Dari Bumi sekarang</h2><div class="kabar" style="margin-top:8px;line-height:1.7"></div></section>', S.catatan).querySelector('.kabar'), pukul = j => String(Math.round((j + 24) % 24) % 24).padStart(2, '0') + '.00';
  function segar(){
    const d = X.hari / SIKLUS * 360, a = d * L.RAD, n = nama(d); bulan.position.set(D * Math.cos(a), 0, -D * Math.sin(a)); bulan.rotation.y = X.diam ? Math.PI : a + Math.PI; cincin.position.copy(bulan.position); const u = bulan.position.clone().normalize(); pandangan.geometry.setFromPoints([u.clone().multiplyScalar(1.05), u.multiplyScalar(D - RB - .02)]); pandangan.geometry.computeBoundingSphere();
    const terang = Math.round((1 - Math.cos(a)) * 50), terbit = 6 + 24 * X.hari / SIKLUS, geserMuka = Math.abs(((d + 180) % 360) - 180); info.innerHTML = `<b>${n}</b><br>${terang}% dari sisi yang menghadap kita tampak terang.<br>${X.diam ? geserMuka > 100 ? '<b>Sisi jauh Bulan</b> ikut terlihat, karena Bulan tidak berputar.' : 'Bulan tidak berputar, jadi mukanya bergeser sedikit demi sedikit.' : `Di Indonesia terbit sekitar pukul ${pukul(terbit)} dan terbenam sekitar pukul ${pukul(terbit + 12)}${n === 'Bulan baru' ? ', bersama Matahari' : ''}.`}`;
    kv.setAttribute('aria-label', `Bumi, Bulan, dan cahaya Matahari. Hari ke-${Math.round(X.hari)}, ${n}, ${terang} persen tampak terang.`); segFase.set({'Bulan baru': 0, 'Separuh awal': 1, Purnama: 2, 'Separuh akhir': 3}[n] ?? -1, true);
    clearTimeout(tunda); if(!X.putar) tunda = setTimeout(() => { if(n === 'Sabit muda'){ Lab.misi('sabit'); Lab.buktikan('Separuh Bulan tetap terang. Dari Bumi, sisi terang itu terlihat dari samping sehingga hanya pinggirnya yang tampak. Bayangan Bumi tidak ikut campur.'); } if(n === 'Purnama') Lab.misi('purnama'); if(n === 'Bulan baru') Lab.misi('gelap'); if(X.diam && geserMuka > 135) Lab.misi('jauh'); }, 500);
  }

  /* ---------- kendali ---------- */
  const gHari = S.geser({nama: 'Hari sejak Bulan baru', min: 0, max: SIKLUS, step: .1, nilai: X.hari, tulis: n => tulis(n, 0) + ' hari', ubah: n => { X.hari = n; segar(); }}); let henti = null;
  const jeda = () => { if(henti){ henti(); henti = null; } if(X.putar){ X.putar = false; S.gerak.delete(jalan); bPutar.textContent = 'Putar terus'; } }; gHari.i.addEventListener('pointerdown', jeda);
  const segFase = S.segmen({nama: 'Langsung ke', pilihan: [[0, 'Bulan baru'], [1, 'Separuh awal'], [2, 'Purnama'], [3, 'Separuh akhir']], nilai: -1, ubah: k => { jeda(); const a = X.hari % SIKLUS, b = SIKLUS * k / 4, j = (b - a + SIKLUS) % SIKLUS || 0; X.putar = true; henti = S.tween(300 + j * 90, q => { X.hari = (a + j * q) % SIKLUS; gHari.set(X.hari, true); segar(); }, () => { X.putar = false; henti = null; gHari.set(b); }); }});
  const jalan = dt => { X.hari = (X.hari + dt * 2.4) % SIKLUS; gHari.set(X.hari, true); segar(); }, bPutar = S.tombol('Putar terus', () => { if(X.putar && !henti){ jeda(); segar(); return; } jeda(); X.putar = true; bPutar.textContent = 'Berhenti'; S.gerak.add(jalan); });
  const cDiam = S.centang({nama: 'Andaikan Bulan tidak berputar', nilai: false, ubah: b => { X.diam = b; paku.visible = true; segar(); }});
  const dekat = () => { const j = Math.max(1, 1.10 / kamera.aspect); return {serong: [[-1.9 * j, .9 + 7.4 * j, 11.9 * j], [.75, .85, 0]], atas: [[.2, 16.2 * j, -1.18], [.2, 0, -1.2]]}; }; let dariAtas = false;
  const bAtas = S.tombol('Lihat dari atas', () => { dariAtas = !dariAtas; bAtas.textContent = dariAtas ? 'Lihat dari samping' : 'Lihat dari atas'; S.terbang(...dekat()[dariAtas ? 'atas' : 'serong'], 1000); });
  S.tambah('<p style="margin:0;font-size:14px;color:var(--muted)">Ukuran dan jaraknya tidak menurut perbandingan asli. Kalau sesuai aslinya, Bulan berada 30 kali garis tengah Bumi dari sini. Peta permukaannya dari NASA.</p>');

  /* ---------- menyeret Bulan di jalurnya ---------- */
  const sinar = new T.Raycaster(), bidang = new T.Plane(new T.Vector3(0, 1, 0), 0), layar = e => { const r = kv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2, r]; }, dekatBulan = e => { const [x, y, r] = layar(e); v.copy(bulan.position).project(kamera); return Math.hypot((x - v.x) * r.width / 2, (y - v.y) * r.height / 2) < 42; }; let seret = false;
  kv.addEventListener('pointerdown', e => { if(!dekatBulan(e)) return; seret = true; kontrol.enabled = false; jeda(); kv.setPointerCapture(e.pointerId); }, true);
  kv.addEventListener('pointermove', e => { if(!seret){ kv.style.cursor = dekatBulan(e) ? 'pointer' : ''; return; } const [x, y] = layar(e), q = new T.Vector3(); sinar.setFromCamera(new T.Vector2(x, y), kamera); if(sinar.ray.intersectPlane(bidang, q)){ let a = Math.atan2(-q.z, q.x); if(a < 0) a += 2 * Math.PI; gHari.set(a / 2 / Math.PI * SIKLUS); } });
  ['pointerup', 'pointercancel'].forEach(n => kv.addEventListener(n, () => { if(seret){ seret = false; kontrol.enabled = true; } }));

  Object.assign(kontrol, {minDistance: 6, maxDistance: 34, minPolarAngle: .02, maxPolarAngle: 1.5}); const tata = ms => { dariAtas = false; bAtas.textContent = 'Lihat dari atas'; S.terbang(...dekat().serong, ms); };
  S.ulang(() => { jeda(); X.diam = false; cDiam.set(false, true); paku.visible = false; gHari.set(11); tata(800); }); S.keadaan = X; S.kendaliUji = {gHari, segFase, bPutar, bAtas, cDiam}; let pertama = true; S.ubahUkuran.push(() => { if(pertama){ pertama = false; tata(0); } }); tata(0); segar();
});
