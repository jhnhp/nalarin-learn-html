/* Memutar separuh molekul di alat putar. Satu satuan = 1 Å (0,1 nm); panjang ikatan dan sudutnya mengikuti data etena dan butana.
   Poros alat = sumbu x, melalui ikatan C2–C3. Separuh kiri dijepit, separuh kanan ikut roda. q = 0 berarti kedua CH3 di sisi yang sama. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, V = (x, y, z) => new T.Vector3(x, y, z), ATAS = V(0, 1, 0), der = Math.PI / 180;
  const plastik = (w, o = {}) => new T.MeshPhysicalMaterial({color: w, roughness: .34, clearcoat: .7, clearcoatRoughness: .2, ...o}), logam = (w, r = .32) => new T.MeshStandardMaterial({color: w, metalness: .92, roughness: r});
  const M = {C: plastik(0x2f3440), H: plastik(0xf3f5fb), batang: plastik(0xb9c0cd, {roughness: .5}), baja: logam(0xc3c9d4), kuningan: logam(0xd8a441, .28)}, UNGU = 0x8a4df0;
  dunia.environmentIntensity = .62; dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#d5e4ea'); g.addColorStop(1, '#f7f1e6'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  const surya = S.cahaya([-4, 12, 7], 2.1, 9);

  /* ---------- meja dan alat putar ---------- */
  const serat = S.kayu('#d2a873', '#9a6b40', 7), kayu = new T.MeshStandardMaterial({map: serat, roughness: .55}), gelap = new T.MeshStandardMaterial({map: S.kayu('#8a5a36', '#4c2d18', 2), roughness: .5}), MEJA = -2.9;
  const meja = S.jala(new T.CylinderGeometry(7.4, 7.4, .3, 96), kayu, [0, MEJA - .15, 0], {bayang: false}); meja.rotation.y = .3;
  S.jala(S.kotak(7.6, .34, 2.5, .1), gelap, [0, MEJA + .17, 0]);
  const batang = (p, q, r, m, g = dunia, o = {}) => { const d = q.clone().sub(p), x = S.jala(new T.CylinderGeometry(o.r2 ?? r, r, d.length(), 28), m, null, {ke: g, ...o}); x.position.copy(p).add(q).multiplyScalar(.5); x.quaternion.setFromUnitVectors(ATAS, d.normalize()); return x; };
  for(const s of [-1, 1]){ S.jala(S.kotak(.62, 2.75, 1.05, .12), gelap, [s * 3.25, MEJA + 1.62, 0]); batang(V(s * 2.88, 0, 0), V(s * 3.62, 0, 0), .27, M.kuningan); }
  batang(V(-4.05, 0, 0), V(-3.6, 0, 0), .2, M.baja); S.jala(new T.TorusGeometry(.34, .06, 14, 40), M.kuningan, [-3.88, 0, 0]).rotation.y = Math.PI / 2;

  /* ---------- lampu UV di lengan lentur ---------- */
  const lampu = new T.Group(); dunia.add(lampu); const lengan = new T.CatmullRomCurve3([V(-2.4, MEJA + .3, -1.9), V(-2.5, 0, -2.3), V(-1.7, 2.7, -1.9), V(-.62, 3.35, -.75)]);
  S.jala(new T.TubeGeometry(lengan, 60, .07, 12), M.baja, null, {ke: lampu}); S.jala(new T.CylinderGeometry(.62, .7, .2, 40), gelap, [-2.4, MEJA + .1, -1.9], {ke: lampu});
  const kepala = new T.Group(); kepala.position.set(-.55, 3.3, -.68); kepala.quaternion.setFromUnitVectors(V(0, -1, 0), V(.55, -3.3, .68).normalize()); lampu.add(kepala);
  S.jala(S.bubut([[.12, .5], [.3, .46], [.36, .3], [.62, -.2], [.66, -.3], [.6, -.3], [.56, -.2], [.32, .24], [0, .26]], 48), new T.MeshStandardMaterial({color: 0x3c3f58, roughness: .4, metalness: .3, side: T.DoubleSide}), null, {ke: kepala});
  const bohlam = S.jala(new T.SphereGeometry(.26, 28, 20), new T.MeshStandardMaterial({color: 0xe9e4ff, emissive: 0x8a5cff, emissiveIntensity: 0, roughness: .3}), [0, -.02, 0], {ke: kepala, bayang: false});
  const berkas = new T.Mesh(new T.CylinderGeometry(.5, 1.45, 3.3, 48, 1, true).translate(0, -1.9, 0), new T.MeshBasicMaterial({map: S.kanvas(8, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(150,110,255,.62)'); g.addColorStop(1, 'rgba(150,110,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); }), transparent: true, side: T.DoubleSide, depthWrite: false, toneMapped: false})); berkas.renderOrder = 8; kepala.add(berkas);
  const sorot = new T.PointLight(0x9a6cff, 0, 9, 1.6); sorot.position.set(-.3, 2.3, -.35); dunia.add(sorot);

  /* ---------- molekul: dua separuh yang masing-masing punya poros di sumbu x ---------- */
  const isiKiri = new T.Group(), isiKanan = new T.Group(), roda = new T.Group(); dunia.add(isiKiri, isiKanan, roda);
  const bola = new T.SphereGeometry(1, 40, 28), atom = (g, p, j) => { const x = S.jala(bola, M[j], p.toArray(), {ke: g}); x.scale.setScalar(j === 'C' ? .36 : .235); return x; }, ikat = (g, p, q, r = .085) => batang(p, q, r, M.batang, g);
  // tiga arah dari atom p yang bersudut tetrahedral terhadap ikatan ke arah d; u menentukan putarannya
  const tiga = (d, u) => { const e = d.clone().normalize(), a = u.clone().addScaledVector(e, -u.dot(e)).normalize(), b = e.clone().cross(a); return [0, 120, 240].map(f => e.clone().multiplyScalar(Math.cos(70.5 * der)).addScaledVector(a, Math.sin(70.5 * der) * Math.cos(f * der)).addScaledVector(b, Math.sin(70.5 * der) * Math.sin(f * der))); };
  function separuh(g, s, rangkap){
    g.clear(); const x = s * (rangkap ? .67 : .77), c = V(x, 0, 0), sudut = (rangkap ? 124 : 112) * der, arahKe = (f, a = sudut) => V(-s * Math.cos(a), Math.sin(a) * Math.sin(f * der), Math.sin(a) * Math.cos(f * der));
    const m = c.clone().addScaledVector(arahKe(0), 1.52), H = rangkap ? [[180, 118]] : [[125, 109], [-125, 109]];
    ikat(g, c, m); atom(g, c, 'C'); atom(g, m, 'C'); H.forEach(([f, a]) => { const h = c.clone().addScaledVector(arahKe(f, a * der), 1.09); ikat(g, c, h, .07); atom(g, h, 'H'); });
    tiga(m.clone().sub(c), V(s, 0, 0)).forEach(d => { const h = m.clone().addScaledVector(d, 1.09); ikat(g, m, h, .07); atom(g, h, 'H'); });
    batang(V(s * 2.95, 0, 0), c, .055, M.baja, g); batang(V(s * 2.62, 0, 0), V(s * 2.8, 0, 0), .14, M.kuningan, g); g.metil = m;
  }
  const sigma = batang(V(-1, 0, 0), V(1, 0, 0), .1, M.batang);
  // orbital p tiap atom C: dua cuping di atas dan di bawah bidang molekul; awan gabungannya hanya ada kalau kedua cuping sejajar
  const cupingB = () => new T.MeshPhysicalMaterial({color: UNGU, transparent: true, opacity: .34, roughness: .25, depthWrite: false, emissive: UNGU, emissiveIntensity: .12}), bentukCuping = new T.SphereGeometry(1, 32, 24), cuping = [isiKiri, isiKanan].map((_, i) => { const g = new T.Group(), m = cupingB(); g.position.x = i ? .67 : -.67; [-1, 1].forEach(s => { const o = new T.Mesh(bentukCuping, m); o.scale.set(.3, .52, .3); o.position.y = s * .66; o.renderOrder = 5; g.add(o); }); dunia.add(g); return {g, m}; });
  const awanB = cupingB(), awan = new T.Group(); [-1, 1].forEach(s => { const o = new T.Mesh(bentukCuping, awanB); o.scale.set(1.12, .36, .4); o.position.y = s * .74; o.renderOrder = 6; awan.add(o); }); dunia.add(awan);

  /* ---------- roda pemutar di kanan ---------- */
  S.jala(new T.TorusGeometry(.92, .1, 18, 64), gelap, [4.1, 0, 0], {ke: roda}).rotation.y = Math.PI / 2; for(let i = 0; i < 6; i++){ const a = i * Math.PI / 3; batang(V(4.1, 0, 0), V(4.1, .88 * Math.sin(a), .88 * Math.cos(a)), .045, M.kuningan, roda); }
  batang(V(3.6, 0, 0), V(4.25, 0, 0), .17, M.kuningan, roda); batang(V(4.1, 0, .92), V(4.72, 0, .92), .1, M.C, roda); S.jala(new T.SphereGeometry(.15, 24, 18), M.C, [4.76, 0, .92], {ke: roda});

  /* ---------- keadaan ---------- */
  const X = {rangkap: true, uv: false, asal: 0, q: 0, v: 0, tarik: 0}, kartu = S.tambah('<section aria-live="polite"><h2></h2><div class="kabar" style="margin-top:8px"></div></section>'), nama = S.label('', V(0, MEJA + .2, 1.3)), pi = S.label('ikatan π', V(.1, 1.36, 0));
  // label CH3 di luar ketiga atom H-nya, menjauhi poros
  [isiKiri, isiKanan].forEach(g => S.label('CH₃', () => g.localToWorld(g.metil.clone().add(V(0, g.metil.y, g.metil.z).normalize().multiplyScalar(1.12))))); let tunda = 0, pesan = '';
  const terkunci = () => X.rangkap && !X.uv, sasaran = () => terkunci() ? X.asal + X.tarik : G.nilai;
  function letak(){
    isiKanan.rotation.x = roda.rotation.x = cuping[1].g.rotation.x = X.q * der; const rapat = X.rangkap && !X.uv ? Math.cos((X.q - X.asal) * der) ** 2 : 0, tegang = X.rangkap && !X.uv ? Math.min(1, Math.abs(X.q - X.asal) / 18) : 0;
    awan.rotation.x = (X.q - X.asal) * der / 2; awan.visible = X.rangkap && !X.uv; awanB.opacity = .46 * rapat; awanB.color.setHex(UNGU).lerp(new T.Color(0xf0603a), tegang * .8); awanB.emissive.copy(awanB.color); cuping.forEach(c => { c.g.visible = X.rangkap; c.m.opacity = X.uv ? .42 : .14; });
    bohlam.material.emissiveIntensity = X.uv ? 3 : 0; berkas.visible = X.uv; sorot.intensity = X.uv ? 26 : 0;
  }
  // pegas teredam: ikatan π menarik molekulnya kembali ke bentuk datar
  const bergerak = dt => { const s = sasaran(), k = terkunci() ? 190 : 70, c = terkunci() ? 9 : 15; for(let i = 0; i < 4; i++){ X.v += (k * (s - X.q) - c * X.v) * dt / 4; X.q += X.v * dt / 4; } const usai = Math.abs(s - X.q) < .15 && Math.abs(X.v) < 1; if(usai){ X.q = s; X.v = 0; } letak(); if(usai) return false; };
  const jalan = () => { if(S.tenang){ X.q = sasaran(); X.v = 0; letak(); } else S.gerak.add(bergerak); S.minta(); };
  function segar(){
    const cis = X.asal === 0, n = X.rangkap ? X.uv ? '2-butena, ikatan π putus' : (cis ? 'cis' : 'trans') + '-2-butena' : 'butana'; nama.teks(n); pi.tampil = X.rangkap && !X.uv;
    kartu.querySelector('h2').textContent = X.rangkap ? X.uv ? 'Ikatan π putus' : n : 'Butana';
    kartu.querySelector('.kabar').innerHTML = pesan || (X.rangkap ? X.uv ? 'Sekarang hanya ikatan σ yang tersisa, jadi separuh kanan bebas berputar. Matikan lampunya supaya ikatan π menyatu lagi.' : `Kedua CH<sub>3</sub> ada di sisi yang <b>${cis ? 'sama' : 'berseberangan'}</b>. Awan ungu di atas dan di bawah bidangnya adalah ikatan π.` : 'Hanya ada satu ikatan σ di tengahnya. Coba putar separuh kanannya.');
    kv.setAttribute('aria-label', `Model molekul di alat putar: ${n}. Separuh kanan diputar ${Math.round(G.nilai)} derajat.`); jalan();
  }
  const beri = k => { clearTimeout(tunda); tunda = setTimeout(() => Lab.misi(k), 600); };
  const J = S.segmen({nama: 'Molekul', pilihan: [['1', 'Butana'], ['2', '2-butena']], nilai: '2', ubah: v => { X.rangkap = v === '2'; X.asal = X.q = X.v = X.tarik = 0; pesan = ''; separuh(isiKiri, -1, X.rangkap); separuh(isiKanan, 1, X.rangkap); sigma.scale.y = X.rangkap ? .67 : .77; G.set(0, true); L.set('0', true); X.uv = false; segar(); }});
  const G = S.geser({nama: 'Putar separuh kanan', min: 0, max: 180, step: 5, nilai: 0, tulis: v => v + '°', ubah: v => {
    if(!X.rangkap){ pesan = v === 0 ? '' : `Berputar ${v}° dengan mudah, dan zatnya tetap <b>butana</b>.`; if(v === 180) beri('bebas'); }
    else if(!X.uv){ const d = v - X.asal; X.tarik = Math.sign(d) * 18 * (1 - Math.exp(-Math.abs(d) / 45)); pesan = Math.abs(d) < 20 ? '' : 'Ikatan π menahan. Begitu dilepas, molekulnya kembali ke bentuk semula.'; if(Math.abs(d) >= 60) beri('kunci'); }
    else pesan = ''; segar(); }});
  // jari dilepas: selama ikatan π utuh, roda dan penggesernya kembali
  G.i.addEventListener('change', () => { if(terkunci()){ X.tarik = 0; G.set(X.asal, true); jalan(); } });
  const L = S.segmen({nama: 'Lampu UV', pilihan: [['0', 'Mati'], ['1', 'Menyala']], nilai: '0', ubah: v => {
    const nyala = v === '1'; if(!X.rangkap){ X.uv = nyala; pesan = nyala ? 'Butana tidak punya ikatan π, jadi tidak ada yang diputus.' : ''; return segar(); }
    if(X.uv && !nyala){ const dulu = X.asal; X.asal = G.nilai < 90 ? 0 : 180; X.tarik = 0; G.set(X.asal, true); pesan = X.asal === dulu ? 'Ikatan π menyatu lagi. Bentuknya kembali seperti semula.' : `Ikatan π menyatu di posisi baru. Sekarang molekulnya <b>${X.asal ? 'trans' : 'cis'}-2-butena</b>.`; if(X.asal === 180 && dulu === 0) beri('ubah'); }
    else pesan = ''; X.uv = nyala; segar(); }});
  const pandang = () => { const j = 10.2 * Math.max(1, 1.74 / kamera.aspect); return [j * .16, j * .5, j * .85]; }; Object.assign(kontrol, {minDistance: 5, maxDistance: 40, maxPolarAngle: 1.72}); kamera.position.set(...pandang()); kontrol.target.set(.34, .15, 0); surya.target.position.set(0, -1, 0); J.set('2');
  S.ulang(() => { J.set('2'); S.terbang(pandang(), [.34, .15, 0], 600); });
});
