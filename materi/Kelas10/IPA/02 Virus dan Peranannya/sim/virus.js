/* Empat virus yang bisa dibongkar: bakteriofag, mosaik tembakau, adenovirus, dan influenza.
   Bentuk dan susunannya mengikuti yang asli, warnanya ilustrasi, dan ukurannya tidak sebanding satu sama lain. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, V = (x, y, z) => new T.Vector3(x, y, z);
  S.R.toneMappingExposure = 1.05; dunia.environmentIntensity = .55; dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#1b2a5c'); g.addColorStop(.6, '#101a40'); g.addColorStop(1, '#0b1230'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  S.cahaya([-3.5, 5, 4], 2.6, 4, 0xfff0dc); const isi = new T.DirectionalLight(0xbfd2ff, .6), tepi = new T.DirectionalLight(0xffc9ee, 1); isi.position.set(4, 2, 3); tepi.position.set(1, 3, -5); dunia.add(isi, tepi); kamera.fov = 32;
  const mat = (w, o = {}) => new T.MeshStandardMaterial({color: w, roughness: .42, ...o}), ASAM = mat(0xffd84a, {emissive: 0xffb300, emissiveIntensity: .45, roughness: .35});

  /* ---------- perkakas: tiap bagian punya letak asal dan arah lepasnya ---------- */
  const kelompok = () => { const g = new T.Group(), bagian = []; dunia.add(g); return {g, bagian, tambah(o, arah = [0, 0, 0], di = [0, 0, 0]){ o.position.set(...di); g.add(o); bagian.push({o, asal: V(...di), arah: V(...arah)}); return o; }, atur(q){ bagian.forEach(b => b.o.position.copy(b.asal).addScaledVector(b.arah, q)); }}; };
  const jala = (geo, m) => { const x = new T.Mesh(geo, m); x.castShadow = x.receiveShadow = true; return x; };
  const tali = (titik, r, m, seg = 240) => jala(new T.TubeGeometry(new T.CatmullRomCurve3(titik), seg, r, 10), m);
  // 20 sisi segitiga yang ditebalkan sedikit; panjang meregangkan kepala bakteriofag
  const sisi20 = (r, panjang, m, jarak) => { const p = new T.IcosahedronGeometry(r, 0).attributes.position, h = []; for(let i = 0; i < p.count; i += 3){ const t = [0, 1, 2].map(k => V(p.getX(i + k), p.getY(i + k) * panjang, p.getZ(i + k))), c = t[0].clone().add(t[1]).add(t[2]).divideScalar(3), n = t[1].clone().sub(t[0]).cross(t[2].clone().sub(t[0])).normalize(), luar = t.map(v => v.clone().sub(c).multiplyScalar(.965)), dalam = luar.map(v => v.clone().multiplyScalar(.93).addScaledVector(n, -.07 * r));
    const v = [], F = (a, b, d) => v.push(...a.toArray(), ...b.toArray(), ...d.toArray()); F(...luar); F(dalam[0], dalam[2], dalam[1]); for(let k = 0; k < 3; k++){ const l = (k + 1) % 3; F(luar[k], dalam[k], luar[l]); F(luar[l], dalam[k], dalam[l]); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); h.push({o: jala(g, m), c, n, t, arah: n.clone().multiplyScalar(jarak)}); } return h; };
  const gulung = (n, r, y0, panjang, putar) => Array.from({length: n}, (_, i) => { const q = i / (n - 1), a = q * putar, s = Math.sin(Math.PI * (.08 + .84 * q)) * (.55 + .45 * Math.cos(q * 23)); return V(r * s * Math.cos(a), y0 + (q - .5) * panjang + .05 * Math.sin(a * 2.3), r * s * Math.sin(a)); });

  /* ---------- bakteriofag ---------- */
  const fag = kelompok(), biru = mat(0x4a7fe0), abu = mat(0x9fb2d6), kaki = mat(0x7084b4);
  sisi20(.62, 1.26, biru, .55).forEach(f => fag.tambah(f.o, f.arah.toArray(), [f.c.x, f.c.y + 1.02, f.c.z])); fag.tambah(tali(gulung(90, .42, 1.02, 1.0, 46), .028, ASAM, 700));
  fag.tambah(jala(new T.CylinderGeometry(.25, .25, .07, 32), abu), [0, -.22, 0], [0, .2, 0]); fag.tambah(jala(new T.CylinderGeometry(.075, .075, 1.12, 24), mat(0xd8e0f2)), [0, -.42, 0], [0, -.42, 0]);
  const pembungkus = new T.Group(); for(let i = 0; i < 12; i++){ const c = jala(new T.TorusGeometry(.125, .055, 12, 32).rotateX(Math.PI / 2), abu); c.position.y = i * .088; pembungkus.add(c); } fag.tambah(pembungkus, [1.05, -.42, 0], [0, -.92, 0]);
  fag.tambah(jala(new T.CylinderGeometry(.27, .27, .09, 6), kaki), [0, -.72, 0], [0, -1.03, 0]);
  for(let i = 0; i < 6; i++){ const a = i * Math.PI / 3 + .3, c = Math.cos(a), s = Math.sin(a), g = new T.Group(); g.add(tali([V(.2 * c, -1.0, .2 * s), V(.52 * c, -.62, .52 * s), V(.8 * c, -.36, .8 * s)], .026, kaki, 30), tali([V(.8 * c, -.36, .8 * s), V(.98 * c, -.76, .98 * s), V(1.12 * c, -1.2, 1.12 * s)], .026, kaki, 30)); const b = jala(new T.SphereGeometry(.045, 16, 12), kaki); b.position.set(.8 * c, -.36, .8 * s); g.add(b); fag.tambah(g, [.42 * c, -.5, .42 * s]); }

  /* ---------- mosaik tembakau: butir protein mengikuti RNA yang melingkar ---------- */
  const tmv = kelompok(), N = 420, PUTAR = 16.34, butir = new T.InstancedMesh(new T.SphereGeometry(.105, 14, 10), mat(0x37a06b), N), semu = new T.Object3D(), tinggi = i => (i / N - .5) * 3.0; butir.castShadow = true; tmv.g.add(butir);
  tmv.g.add(tali(Array.from({length: 330}, (_, k) => { const i = k * N / 330, a = 2 * Math.PI * i / PUTAR; return V(.2 * Math.cos(a), tinggi(i), .2 * Math.sin(a)); }), .032, ASAM, 1400));
  tmv.atur = q => { for(let i = 0; i < N; i++){ const a = 2 * Math.PI * i / PUTAR, b = Math.max(0, Math.min(1, q * 1.7 - (1 - i / N) * .9)), r = .31 + b * (.55 + .35 * ((i * 7) % 5) / 5); semu.position.set(r * Math.cos(a), tinggi(i) + b * .25, r * Math.sin(a)); semu.rotation.y = -a; semu.scale.set(1.35, .72, .9); semu.updateMatrix(); butir.setMatrixAt(i, semu.matrix); } butir.instanceMatrix.needsUpdate = true; butir.computeBoundingSphere(); };

  /* ---------- adenovirus ---------- */
  const adeno = kelompok(), jingga = mat(0xe07a2f), bijiA = new T.SphereGeometry(.1, 16, 12);
  sisi20(1.02, 1, mat(0xa8521a), .62).forEach(f => { const n = 5; for(let a = 0; a <= n; a++) for(let b = 0; b <= n - a; b++){ const p = V(0, 0, 0).addScaledVector(f.t[0], a / n).addScaledVector(f.t[1], b / n).addScaledVector(f.t[2], (n - a - b) / n).sub(f.c).multiplyScalar(.93).addScaledVector(f.n, .03), k = jala(bijiA, jingga); k.position.copy(p); f.o.add(k); } adeno.tambah(f.o, f.arah.toArray(), f.c.toArray()); });
  { const p = new T.IcosahedronGeometry(1.06, 0).attributes.position, ada = new Set(); for(let i = 0; i < p.count; i++){ const v = V(p.getX(i), p.getY(i), p.getZ(i)), k = v.toArray().map(x => x.toFixed(2)).join(); if(ada.has(k)) continue; ada.add(k); const g = new T.Group(), u = v.clone().normalize(), b = jala(new T.CylinderGeometry(.022, .022, .42, 10), mat(0xf2b06a)); b.position.y = .21; const e = jala(new T.SphereGeometry(.06, 16, 12), mat(0xf2b06a)); e.position.y = .44; g.add(b, e); g.quaternion.setFromUnitVectors(V(0, 1, 0), u); adeno.tambah(g, u.clone().multiplyScalar(.95).toArray(), v.toArray()); } }
  adeno.tambah(tali(gulung(90, .62, 0, 1.15, 40), .034, ASAM, 700));

  /* ---------- influenza: amplop berduri, dan delapan potong RNA di dalamnya ---------- */
  const flu = kelompok(), selaput = mat(0xf0a49a, {side: T.DoubleSide, roughness: .55}), duriA = mat(0xc8372d), duriB = mat(0xf0a02e);
  for(const s of [1, -1]){ const h = new T.Group(); h.add(jala(new T.SphereGeometry(1.05, 64, 32, 0, 2 * Math.PI, s > 0 ? 0 : Math.PI / 2, Math.PI / 2), selaput), jala(new T.SphereGeometry(.97, 64, 32, 0, 2 * Math.PI, s > 0 ? 0 : Math.PI / 2, Math.PI / 2), mat(0xc9685e, {side: T.DoubleSide})));
    for(let i = 0; i < 190; i++){ const y = 1 - 2 * (i + .5) / 190; if(y * s <= .03) continue; const r = Math.sqrt(1 - y * y), a = i * 2.39996, u = V(r * Math.cos(a), y, r * Math.sin(a)), g = new T.Group(), m = i % 5 ? duriA : duriB, t = jala(new T.CylinderGeometry(.032, .024, .2, 8), m), k = jala(new T.SphereGeometry(i % 5 ? .05 : .062, 12, 8), m); t.position.y = .1; k.position.y = .2; g.add(t, k); g.position.copy(u).multiplyScalar(1.04); g.quaternion.setFromUnitVectors(V(0, 1, 0), u); h.add(g); } flu.tambah(h, [0, .85 * s, 0]); }
  for(let i = 0; i < 8; i++){ const a = i ? (i - 1) * 2 * Math.PI / 7 : 0, R = i ? .48 : 0, p = 1.0 - .055 * i; flu.tambah(tali(Array.from({length: 50}, (_, k) => { const q = k / 49, b = q * 30; return V(.075 * Math.cos(b), (q - .5) * p, .075 * Math.sin(b)); }), .027, ASAM, 260), [.25 * Math.cos(a) * (i ? 1 : 0), 0, .25 * Math.sin(a) * (i ? 1 : 0)], [R * Math.cos(a), 0, R * Math.sin(a)]); }

  /* ---------- keterangan ---------- */
  const DATA = {
    fag: {k: fag, nama: 'Bakteriofag T4', bentuk: 'Kompleks: kepala bersisi banyak, ditambah ekor', asam: 'DNA', luar: 'Kapsid, tanpa amplop', ukuran: 'Kepalanya kira-kira 86 × 120 nm', inang: 'Bakteri', jarak: 6.9, tengah: .1, label: [['Kapsid', q => [.72 + .5 * q, 1.35 + .3 * q, .1]], ['DNA', q => [-.1, 1.05, .35], .35], ['Ekor', q => [.3 + 1.05 * q, -.3 - .42 * q, 0]], ['Serabut ekor', q => [-1.15 - .4 * q, -.7 - .5 * q, 0]]]},
    tmv: {k: tmv, nama: 'Virus mosaik tembakau', bentuk: 'Heliks: batang seperti pegas yang rapat', asam: 'RNA', luar: 'Kapsid, tanpa amplop', ukuran: 'Panjangnya kira-kira 300 nm, lebarnya 18 nm', inang: 'Tembakau dan beberapa tanaman lain', jarak: 7.0, tengah: 0, label: [['Kapsid', q => [.55, -1.0, 0]], ['RNA', q => [.35, 1.35, 0], .35]]},
    adeno: {k: adeno, nama: 'Adenovirus', bentuk: 'Polihedral: 20 sisi segitiga', asam: 'DNA', luar: 'Kapsid, tanpa amplop', ukuran: 'Kira-kira 90 nm', inang: 'Manusia dan hewan lain', jarak: 7.4, tengah: 0, label: [['Kapsid', q => [.95 + .6 * q, .35 + .2 * q, .3]], ['DNA', q => [0, 0, .6], .35], ['Serabut', q => [0, 1.6 + .9 * q, 0]]]},
    flu: {k: flu, nama: 'Virus influenza', bentuk: 'Bulat, dibungkus amplop berduri', asam: 'RNA, delapan potong', luar: 'Kapsid, lalu amplop lemak', ukuran: 'Kira-kira 100 nm', inang: 'Manusia, burung, babi, dan hewan lain', jarak: 8.0, tengah: 0, label: [['Amplop', q => [1.05, .35 + .85 * q, .3]], ['Protein duri', q => [-.95, .75 + .85 * q, .3]], ['RNA', q => [.35, 0, .6], .35]]},
  };
  const X = {v: 'fag', q: 0}; for(const v in DATA) DATA[v].L = DATA[v].label.map(([t, f, mulai = 0]) => Object.assign(S.label(t, () => V(...f(X.q)), {tampil: false}), {mulai}));
  const kartu = S.tambah('<section aria-live="polite"><h2></h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div></section>');
  const pandang = (ms = 900) => { const d = DATA[X.v], j = d.jarak * Math.max(1, 1.12 / kamera.aspect); S.terbang([j * .42, d.tengah + j * .26, j * .87], [0, d.tengah, 0], ms); };
  let tunda = 0;
  function segar(){
    for(const v in DATA){ const d = DATA[v], ini = v === X.v; d.k.g.visible = ini; d.L.forEach(l => { l.tampil = ini && X.q >= l.mulai; }); } const d = DATA[X.v]; d.k.atur(X.q); kartu.querySelector('h2').textContent = d.nama;
    kartu.querySelector('.kabar').innerHTML = `<b>Bentuk:</b> ${d.bentuk}<br><b>Isi:</b> ${d.asam}<br><b>Pelindung:</b> ${d.luar}<br><b>Ukuran:</b> ${d.ukuran}<br><b>Inang:</b> ${d.inang}`; kv.setAttribute('aria-label', `${d.nama}, ${X.q > .05 ? `dibongkar ${Math.round(X.q * 100)} persen` : 'utuh'}`);
    clearTimeout(tunda); tunda = setTimeout(() => { if(X.q >= .8) Lab.misi({fag: 'dna', tmv: 'batang', flu: 'amplop'}[X.v] || 'lain'); }, 450);
  }
  const jenis = S.segmen({nama: 'Pilih virus', pilihan: [['fag', 'Bakteriofag'], ['tmv', 'Mosaik tembakau'], ['adeno', 'Adenovirus'], ['flu', 'Influenza']], nilai: 'fag', ubah: v => { X.v = v; X.q = 0; bongkar.set(0, true); segar(); pandang(); }});
  const bongkar = S.geser({nama: 'Bongkar', min: 0, max: 100, step: 1, nilai: 0, tulis: v => v ? v + '%' : 'utuh', ubah: v => { X.q = v / 100; segar(); }});
  Object.assign(kontrol, {minDistance: 2.6, maxDistance: 13}); const j = DATA.fag.jarak * Math.max(1, 1.12 / kamera.aspect); kamera.position.set(j * .42, .1 + j * .26, j * .87); kontrol.target.set(0, .1, 0); segar(); S.ubahUkuran.push(() => {});
  S.ulang(() => { jenis.set('fag'); });
});
