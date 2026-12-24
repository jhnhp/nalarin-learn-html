/* Tabung Torricelli, sama dengan contoh/simulasi/fisika.js yang sudah disetujui. Satuannya meter, jadi ukuran di layar sama dengan perbandingan aslinya.
   Tekanan udara menurut ketinggian: rumus atmosfer standar; uap di ruang kosong tabung diabaikan. */
Sim(async S => {
  const {T, dunia, kamera, kontrol} = S, {tulis} = Alat, G = 9.8, P0 = 101325, tekanan = h => P0 * Math.pow(1 - 2.25577e-5 * h, 5.25588);
  const CAIR = {
    raksa: {nama: 'Raksa', kecil: 'raksa', rho: 13600, bahan: {color: 0xb4b9c2, metalness: 1, roughness: .13, envMapIntensity: 2.4}},
    gliserin: {nama: 'Gliserin', kecil: 'gliserin', rho: 1260, bahan: {color: 0xe9d9a6, roughness: .06, transparent: true, opacity: .82}},
    laut: {nama: 'Air laut', kecil: 'air laut', rho: 1025, bahan: {color: 0x2f9fb5, roughness: .05, transparent: true, opacity: .84}},
    air: {nama: 'Air', kecil: 'air', rho: 1000, bahan: {color: 0x3f9df0, roughness: .05, transparent: true, opacity: .84}},
    minyak: {nama: 'Minyak goreng', kecil: 'minyak', rho: 920, bahan: {color: 0xf0ae22, roughness: .06, transparent: true, opacity: .86}},
  };
  const awal = {cair: 'raksa', miring: 0, tinggi: 0, gemuk: false}, X = {...awal, sisa: 0}, ukur = new Set();
  const bahan = o => new T.MeshStandardMaterial({roughness: .8, ...o});

  /* ---------- pemandangan ---------- */
  const langit = S.kanvas(4, 256, () => {}), kubah = S.jala(new T.SphereGeometry(500, 32, 24), new T.MeshBasicMaterial({map: langit, side: T.BackSide, fog: false, toneMapped: false}), null, {bayang: false, terima: false});
  dunia.fog = new T.Fog(0xcfe6f5, 70, 620); dunia.environmentIntensity = .42;
  const rumput = S.kanvas(512, 512, (x, w, h) => { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); let n = 3; const a = () => (n = (n * 16807) % 2147483647) / 2147483647; for(let i = 0; i < 9000; i++){ x.fillStyle = a() < .5 ? 'rgba(0,0,0,.10)' : 'rgba(255,255,255,.35)'; x.fillRect(a() * w, a() * h, 1 + a() * 2, 2 + a() * 5); } }); rumput.wrapS = rumput.wrapT = T.RepeatWrapping; rumput.repeat.set(46, 46);
  const tanah = S.jala(new T.CircleGeometry(170, 64), bahan({map: rumput, color: 0x86a35c, roughness: 1}), null, {bayang: false}); tanah.rotation.x = -Math.PI / 2;
  const ubin = S.kanvas(1024, 1024, (x, w, h) => { let n = 9; const a = () => (n = (n * 16807) % 2147483647) / 2147483647; x.fillStyle = '#9d9282'; x.fillRect(0, 0, w, h); const k = 8, s = w / k; for(let j = 0; j < k; j++) for(let i = 0; i < k; i++){ const g = 200 + a() * 32; x.fillStyle = `rgb(${g},${g - 9},${g - 24})`; x.fillRect(i * s + 3, j * s + 3, s - 6, s - 6); } });
  S.jala(S.kotak(26, .2, 13, .04), bahan({map: ubin, roughness: .92}), [6.5, -.06, -1.4], {bayang: false}); ubin.wrapS = ubin.wrapT = T.RepeatWrapping; ubin.repeat.set(5, 2.5);
  let acakN = 5; const acak = (a = 0, b = 1) => a + (b - a) * ((acakN = (acakN * 16807) % 2147483647) / 2147483647);
  const gunung = new T.Group(), awan = new T.Group(); dunia.add(gunung, awan);
  for(let i = 0; i < 26; i++){
    const u = i / 26 * 6.283 + acak(-.08, .08), j = acak(230, 360), t = acak(26, 74), g = new T.ConeGeometry(t * acak(1.5, 2.1), t, 30, 9), p = g.attributes.position, f = acak(0, 9);
    for(let k = 0; k < p.count; k++){ const y = p.getY(k), a = Math.atan2(p.getZ(k), p.getX(k)), q = 1 + .13 * Math.sin(a * 5 + f) + .08 * Math.sin(a * 11 + f * 2 + y * .2), z = .5 + y / t; p.setX(k, p.getX(k) * q * (1 - .16 * Math.sin(z * 3.1))); p.setZ(k, p.getZ(k) * q); if(y > t * .49) p.setY(k, y - t * .05 * acak()); }
    g.computeVertexNormals(); S.jala(g, bahan({color: new T.Color().setHSL(.46 + acak(-.03, .05), .20, .31 + acak(-.05, .05)), roughness: 1, flatShading: true}), [Math.cos(u) * j, t / 2 - 6, Math.sin(u) * j], {ke: gunung, bayang: false, terima: false});
  }
  const kapas = new T.MeshStandardMaterial({color: 0xffffff, roughness: 1, emissive: 0xdfeaf5, emissiveIntensity: .55, fog: false}), gb = new T.IcosahedronGeometry(1, 3);
  for(let i = 0; i < 17; i++){ const u = -2.7 + i / 17 * 6.283, j = acak(85, 175), g = new T.Group(); for(let k = 0; k < 6; k++){ const m = S.jala(gb, kapas, [(k - 2.5) * 3.4 + acak(-1, 1), acak(-.6, 1.6) - Math.abs(k - 2.5) * .5, acak(-1.4, 1.4)], {ke: g, bayang: false, terima: false}), r = 3.8 - Math.abs(k - 2.5) * .8; m.scale.set(r * 1.2, r * .72, r); } g.position.set(Math.cos(u) * j, 26 + acak(-7, 16), Math.sin(u) * j); g.rotation.y = -u + 1.57; awan.add(g); }
  // gedung tiga lantai, pohon, dan orang sebagai pembanding ukuran
  const dinding = bahan({color: 0xf1dfc2}), kaca2 = new T.MeshStandardMaterial({color: 0x6f9fb8, roughness: .12, metalness: .3}), putih = bahan({color: 0xffffff, roughness: .6}), gx = 10.4, gz = -9.4;
  S.jala(S.kotak(10, 10.5, 6, .05), dinding, [gx, 5.25, gz]); S.jala(S.kotak(10.5, .35, 6.5, .06), bahan({color: 0xc0603d}), [gx, 10.65, gz]);
  for(let l = 0; l < 3; l++){ if(l) S.jala(S.kotak(10.12, .16, 6.12, .03), putih, [gx, l * 3.5, gz]); for(let k = 0; k < 4; k++){ if(!l && k === 1) continue; const x = gx - 3.6 + k * 2.4, y = l * 3.5 + 1.9; S.jala(S.kotak(1.5, 1.75, .16, .03), putih, [x, y, gz + 3]); S.jala(S.kotak(1.26, 1.5, .1, .02), kaca2, [x, y, gz + 3.06]); S.jala(S.kotak(.06, 1.5, .14, .01), putih, [x, y, gz + 3.07]); } }
  S.jala(S.kotak(1.35, 2.5, .2, .03), putih, [gx - 1.2, 1.25, gz + 3]); S.jala(S.kotak(1.1, 2.3, .12, .02), bahan({color: 0x7a4b2c}), [gx - 1.2, 1.15, gz + 3.08]);
  const batang = bahan({color: 0x7a5638}), daun = [0x5d9a48, 0x6faa50].map(c => bahan({color: c, roughness: 1}));
  const pohon = (x, z, s) => { S.jala(new T.CylinderGeometry(.13 * s, .2 * s, 2.2 * s, 12), batang, [x, 1.1 * s, z]); [[0, 3.2, 0, 1.45], [.8, 2.7, .3, .95], [-.85, 2.75, -.2, 1], [.1, 4.1, -.2, .95], [-.2, 2.8, .8, .8]].forEach(([a, b, c, r], i) => { const m = S.jala(gb, daun[i % 2], [x + a * s, b * s, z + c * s]); m.scale.setScalar(r * s); }); };
  pohon(-8.6, -9, 1.15); pohon(-12.8, -6.4, 1.4); pohon(17.6, -6.6, 1.3); pohon(-11.5, -17, 1.6);
  const orang = new T.Group(), kulit = bahan({color: 0xb98158}), baju = bahan({color: 0x2f6fd0}), celana = bahan({color: 0x35405a});
  [-.1, .1].forEach(x => { S.jala(new T.CapsuleGeometry(.075, .62, 6, 14), celana, [x, .42, 0], {ke: orang}); S.jala(S.kotak(.13, .09, .27, .04), bahan({color: 0x2a2a2f}), [x, .05, .04], {ke: orang}); }); S.jala(new T.CapsuleGeometry(.17, .36, 8, 18), baju, [0, 1.06, 0], {ke: orang});
  [[-1, .22], [1, 2.35]].forEach(([s, u]) => { const l = S.jala(new T.CapsuleGeometry(.05, .5, 6, 12), kulit, [s * .24, 1.27, 0], {ke: orang}); l.geometry.translate(0, -.27, 0); l.rotation.z = s * u; }); S.jala(new T.SphereGeometry(.125, 24, 18), kulit, [0, 1.52, 0], {ke: orang}); const rb = S.jala(new T.SphereGeometry(.135, 24, 14, 0, 6.3, 0, 1.5), bahan({color: 0x2b211c}), [0, 1.545, -.012], {ke: orang}); rb.rotation.x = -.25; orang.position.set(2.55, .04, -3.0); orang.rotation.y = .35; dunia.add(orang);
  // meja
  const kayu = S.kayu(), mj = bahan({map: kayu, roughness: .5}), kk = bahan({color: 0x6b4327, roughness: .6}), MY = .76;
  S.jala(S.kotak(1.75, .055, .86, .012), mj, [.12, MY - .0275, 0]); S.jala(S.kotak(1.56, .09, .70, .01), kk, [.12, MY - .09, 0]); [-1, 1].forEach(a => [-1, 1].forEach(b => S.jala(S.kotak(.075, MY - .05, .075, .012), kk, [.12 + a * .76, (MY - .05) / 2 + .04, b * .34])));
  [[-.60, .03, -.18, .2, 0x7b3b2e], [-.585, .075, -.17, -.12, 0x2e5b73]].forEach(([x, y, z, r, c], i) => { const g = new T.Group(); S.jala(S.kotak(.25 - i * .03, .042, .18 - i * .02, .004), bahan({color: c, roughness: .55}), null, {ke: g}); S.jala(S.kotak(.247 - i * .03, .032, .172 - i * .02, .002), bahan({color: 0xefe4c8}), [.004, 0, .005], {ke: g}); g.position.set(x, MY + y - .008, z); g.rotation.y = r; dunia.add(g); });

  /* ---------- tabung dan wadahnya ---------- */
  const tabung = [];
  function buatAlat({L, r, tebal, dalam, y, x, z, wadah, mistar}){
    const g = new T.Group(), poros = new T.Group(), kaca = S.kaca(), cair = new T.MeshPhysicalMaterial(), n = 56; g.position.set(x, y, z); g.add(poros); dunia.add(g);
    const lengkung = (q, a, b) => Array.from({length: 11}, (_, i) => { const u = (a + (b - a) * i / 10); return [Math.max(q * Math.cos(u), 0), L + q * Math.sin(u)]; });
    const t = S.jala(S.bubut([[r + tebal, -dalam], ...lengkung(r + tebal, 0, Math.PI / 2), ...lengkung(r, Math.PI / 2, 0), [r, -dalam], [r + tebal, -dalam]], 64), kaca, null, {ke: poros, bayang: false, terima: false}); t.renderOrder = 3;
    const tepi = S.jala(S.bubut([[r + tebal, -dalam], ...lengkung(r + tebal, 0, Math.PI / 2)], 64), new T.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {w: {value: new T.Color(0xeaf6ff)}}, vertexShader: 'varying vec3 n,v;void main(){vec4 p=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}', fragmentShader: 'uniform vec3 w;varying vec3 n,v;void main(){float f=pow(1.-abs(dot(normalize(n),normalize(v))),2.6);gl_FragColor=vec4(w,f*.75);}'}), null, {ke: poros, bayang: false, terima: false}); tepi.renderOrder = 4;
    // kolom cairan: tepi atasnya dihitung ulang supaya permukaannya selalu datar walau tabungnya miring
    const kol = new T.BufferGeometry(), pos = new Float32Array((n * 3 + 2) * 3), idx = []; kol.setAttribute('position', new T.BufferAttribute(pos, 3));
    for(let i = 0; i < n; i++){ const j = (i + 1) % n; idx.push(i, n + i, j, j, n + i, n + j, 2 * n + i, 3 * n, 2 * n + j, j, i, 3 * n + 1); idx.splice(-6, 3, 2 * n + i, 3 * n, 2 * n + j); } kol.setIndex(idx);
    const kolom = S.jala(kol, cair, null, {ke: poros}), topi = S.jala(new T.SphereGeometry(r * .985, 32, 12, 0, 6.2832, 0, Math.PI / 2), cair, [0, L, 0], {ke: poros}); kolom.frustumCulled = false;
    const isi = wadah(g, cair);
    const garis = S.jala(S.kotak(1, r * .16, r * .16, 0, 1), new T.MeshBasicMaterial({color: 0xff9d1f, toneMapped: false}), null, {ke: g, bayang: false, terima: false});
    const panah = new T.Group(), mp = new T.MeshBasicMaterial({color: 0x54b9ff, toneMapped: false, transparent: true, opacity: .95}); g.add(panah);
    for(let i = 0; i < 8; i++){ const u = (i + .5) / 8 * 6.283, a = new T.Group(), s = isi.rp; S.jala(new T.CylinderGeometry(s * .035, s * .035, 1, 12).translate(0, .5, 0), mp, null, {ke: a, bayang: false, terima: false}); const kr = S.jala(new T.ConeGeometry(s * .095, s * .24, 18).rotateX(Math.PI).translate(0, s * .12, 0), mp, null, {ke: a, bayang: false, terima: false}); a.position.set(Math.cos(u) * s, 0, Math.sin(u) * s); a.userData = {s, kr}; panah.add(a); }
    mistar(g);
    const A = {g, poros, kaca, cair, L, r, dalam, panah, garis, isi,
      atur(h, miring, gemuk){
        const k = gemuk ? 1.75 : 1, rr = r * .985 * k, sn = Math.sin(miring), cs = Math.cos(miring), penuh = h / cs >= L - 1e-6, naik = X.cair === 'raksa' ? rr * .3 : -rr * .12; poros.rotation.z = -miring; [t, tepi].forEach(m => m.scale.set(k, 1, k)); topi.scale.set(k, 1, k); topi.visible = penuh;
        for(let i = 0; i < n; i++){ const u = i / n * 6.2832, x = rr * Math.cos(u), z = rr * Math.sin(u), y = penuh ? L : Math.min(L, (h + x * sn) / cs); [[i, -dalam], [n + i, y], [2 * n + i, y]].forEach(([q, yy]) => pos.set([x, yy, z], q * 3)); }
        pos.set([0, penuh ? L : Math.min(L, h / cs + naik), 0], 9 * n); pos.set([0, -dalam, 0], 9 * n + 3); kol.attributes.position.needsUpdate = true; kol.computeVertexNormals(); A.penuh = penuh; A.pjg = Math.min(L, h / cs); A.puncak = [A.pjg * sn, A.pjg * cs];
        const x0 = isi.xm, x1 = A.puncak[0]; garis.position.set((x0 + x1) / 2, A.puncak[1], rr + r * .3); garis.scale.x = Math.max(.001, x1 - x0);
      }};
    tabung.push(A); return A;
  }
  const mistarKayu = (g, {x, z, w, tinggi, satu, besar, px, teks}) => { const k = S.kanvas(px[0], px[1], (c, W, H) => { c.fillStyle = '#ecc98d'; c.fillRect(0, 0, W, H); for(let i = 0; i < 60; i++){ c.fillStyle = `rgba(150,96,44,${.03 + .05 * ((i * 37) % 10) / 10})`; c.fillRect((i * 53) % W, 0, 2, H); } c.fillStyle = c.strokeStyle = '#33210f'; c.textAlign = 'left'; c.textBaseline = 'middle'; const n = Math.round(tinggi / satu);
      for(let i = 0; i <= n; i++){ const y = H - i * satu / tinggi * H, b = i % besar === 0, t = i % (besar / 2) === 0; c.lineWidth = b ? 5 : 3; c.beginPath(); c.moveTo(W, y); c.lineTo(W - W * (b ? .42 : t ? .3 : .18), y); c.stroke(); if(b && i && i < n){ c.font = `700 ${W * .30}px Inter, sans-serif`; c.fillText(teks(i), W * .08, y + (i === n ? 12 : 0)); } } });
    const m = bahan({color: 0xd9b272}); S.jala(new T.BoxGeometry(w, tinggi, w * .22), [m, m, m, m, bahan({map: k, roughness: .6}), m], [x, tinggi / 2, z], {ke: g}); };
  const kecil = buatAlat({L: 1, r: .0205, tebal: .0055, dalam: .034, x: 0, y: MY + .062, z: 0,
    wadah(g, cair){ const m = S.jala(S.bubut([[0, -.062], [.07, -.062], [.078, -.056], [.125, -.022], [.138, .018], [.134, .022], [.129, .018], [.117, -.018], [.072, -.05], [0, -.052]], 72), S.kaca({opacity: .22}), null, {ke: g, bayang: false}); m.renderOrder = 2; S.jala(S.bubut([[0, -.050], [.071, -.049], [.1165, -.0175], [.1235, -.001], [.120, .001], [0, .001]], 72), cair, null, {ke: g}); return {rp: .074, xm: -.115}; },
    mistar: g => { mistarKayu(g, {x: -.145, z: -.012, w: .058, tinggi: 1.1, satu: .01, besar: 10, px: [128, 2420], teks: i => i}); S.jala(S.kotak(.14, .03, .09, .006), kk, [-.145, -.047, -.012], {ke: g}); S.jala(S.kotak(.05, .06, .012, .003), kk, [-.145, -.03, -.012], {ke: g}); }});
  const besar = buatAlat({L: 13, r: .115, tebal: .03, dalam: .42, x: 4.35, y: .66, z: -3.4,
    wadah(g, cair){ S.jala(S.bubut([[0, -.62], [.78, -.62], [.84, -.58], [.9, .14], [.93, .17], [.9, .2], [.84, .17], [.79, -.52], [0, -.54]], 80), bahan({color: 0x8a5a36, roughness: .7}), null, {ke: g}); [-.42, .02].forEach(y => S.jala(new T.TorusGeometry(.885 + (y + .42) * .06, .022, 12, 80).rotateX(Math.PI / 2), new T.MeshStandardMaterial({color: 0x53565e, metalness: .9, roughness: .4}), [0, y, 0], {ke: g})); S.jala(new T.CylinderGeometry(.845, .845, .02, 72), cair, [0, -.009, 0], {ke: g}); return {rp: .5, xm: -1.05}; },
    mistar: g => mistarKayu(g, {x: -1.32, z: -.05, w: .52, tinggi: 13.5, satu: .1, besar: 10, px: [160, 4096], teks: i => i / 10})});
  const kini = () => X.cair === 'raksa' ? kecil : besar;

  /* ---------- cahaya dan kamera ---------- */
  const surya = S.cahaya([-5, 9, 7], 2.9, 3); dunia.add(new T.HemisphereLight(0xdff0ff, 0x9a8f72, .85)); S.R.toneMappingExposure = 1.02;
  const jauh = () => Math.max(1, 1.18 / kamera.aspect), tempat = {kecil: () => ({pos: [.42, MY + .74, 2.22 * jauh()], sasar: [.13, MY + .52, 0], dekat: .7, maks: 6}), besar: () => ({pos: [.6, 8.2, 22.5 * jauh()], sasar: [5.3, 6.55, -3.4], dekat: 5, maks: 60})};
  let stasiun = ''; kontrol.maxPolarAngle = 1.62;
  function pindah(ms = 1500){ const s = X.cair === 'raksa' ? 'kecil' : 'besar'; if(s === stasiun && ms) return; const K = tempat[s](), l = s === 'kecil' ? 1.9 : 17; kecil.g.visible = s === 'kecil'; orang.visible = s === 'besar'; besar.g.visible = s === 'besar'; kontrol.minDistance = K.dekat; kontrol.maxDistance = K.maks;
    const c = surya.shadow.camera; Object.assign(c, {left: -l, right: l, top: l, bottom: -l}); c.updateProjectionMatrix(); const t = s === 'kecil' ? [0, .95, 0] : [6, 4, -5]; surya.target.position.set(...t); surya.position.set(t[0] - 5, t[1] + (s === 'kecil' ? 9 : 26), t[2] + (s === 'kecil' ? 6 : 20)); surya.shadow.normalBias = s === 'kecil' ? .004 : .05; S.terbang(K.pos, K.sasar, stasiun ? ms : 0); stasiun = s; }

  /* ---------- label ---------- */
  const v = new T.Vector3(), dari = (A, x, y, z = 0) => v.set(A.g.position.x + x, A.g.position.y + y, A.g.position.z + z);
  const lt = S.label('', () => { const A = kini(); return dari(A, A.isi.xm - (A === kecil ? .062 : .56), A.puncak[1]); }, {dx: -38}); lt.el.style.background = '#ad5800';
  const lh = S.label('Ruang kosong', () => { const A = kini(), q = (A.pjg + A.L) / 2, s = X.miring * Math.PI / 180; return dari(A, q * Math.sin(s), q * Math.cos(s)); }, {dx: 72});
  const lu = S.label('', () => { const A = kini(); return dari(A, A.isi.rp * 1.2, A.isi.rp * .9); }, {dx: 92, dy: -4});

  /* ---------- kendali ---------- */
  const pilihCair = S.segmen({nama: 'Cairan di dalam tabung', pilihan: Object.entries(CAIR).map(([k, c]) => [k, c.nama]), nilai: 'raksa', ubah: k => { X.cair = k; pindah(); jatuh(); segar(); if(k === 'air') Lab.misi('cair'); }});
  const gMiring = S.geser({nama: 'Kemiringan tabung', min: 0, max: 60, nilai: 0, tulis: n => n + '°', ubah: n => { X.miring = n; segar(); const A = kini(); if(A.penuh) Lab.misi('miring'); if(n >= 30 && X.cair === 'raksa') Lab.buktikan('Tabungnya miring, tetapi tinggi tegak raksanya tidak berubah.'); }});
  const TEMPAT = [[0, 'Pantai'], [2000, 'Dieng'], [3676, 'Semeru'], [4884, 'Puncak Jaya']];
  const gTinggi = S.geser({nama: 'Ketinggian tempat', min: 0, max: 5000, step: 2, nilai: 0, tulis: n => tulis(n) + ' m', ubah: n => { X.tinggi = n; sTempat.set(n, true); segar(); if(Math.abs(n - 3676) <= 40 && X.cair === 'raksa') Lab.misi('gunung'); }});
  const sTempat = S.segmen({nama: 'Langsung ke', pilihan: TEMPAT, nilai: 0, ubah: n => { const a = X.tinggi; S.tween(900, q => gTinggi.set(Math.round((a + (n - a) * q) / 2) * 2)); }});
  const sGemuk = S.segmen({nama: 'Tabung', pilihan: [['k', 'Kurus'], ['g', 'Gemuk']], nilai: 'k', ubah: n => { X.gemuk = n === 'g'; segar(); }});
  const cPanah = S.centang({nama: 'Tunjukkan dorongan udara', nilai: true, ubah: () => segar()});
  const kotakAngka = S.tambah('<div class="angka" style="margin:0"><div>Tinggi tegak cairan<b></b></div><div>Panjang di dalam tabung<b></b></div></div>'), [aT, aP] = kotakAngka.querySelectorAll('b');
  S.tombol('Isi penuh, lalu balik lagi', () => jatuh());
  const tabel = S.tambah('<section aria-live="polite"><h2></h2><table class="tabel" style="margin-top:6px"><thead><tr><th>Cairan</th><th>Massa jenis</th><th>Tinggi</th><th>Hasil kali</th></tr></thead><tbody></tbody></table><p class="kabar"></p></section>', S.catatan);
  const pjg = m => m < 2 ? tulis(m * 100, 1) + ' cm' : tulis(m, 2) + ' m';

  let berhenti = null;
  // tabung penuh dibalik: cairannya turun, berayun sebentar, lalu berhenti
  function jatuh(){ if(berhenti) berhenti(); if(S.tenang){ X.sisa = 0; return segar(); } let t = 0; const f = dt => { t += dt; X.sisa = t > 2.4 ? 0 : Math.exp(-2.6 * t) * Math.cos(7 * t) * (t < 1.9 ? 1 : (2.4 - t) / .5); bentuk(); if(!X.sisa){ segar(); return false; } }; S.gerak.add(f); berhenti = () => S.gerak.delete(f); S.minta(); }
  function bentuk(){ const A = kini(), h = tekanan(X.tinggi) / (CAIR[X.cair].rho * G); A.atur(Math.max(.01, Math.min(A.L, h + (A.L - h) * X.sisa)), X.miring * Math.PI / 180, X.gemuk); lt.teks(pjg(A.penuh ? A.puncak[1] : A.puncak[1])); lh.tampil = !A.penuh && A.L - A.pjg > A.L * .07; return h; }
  const HIJAU = new T.Color(0x8fb95c), KERING = new T.Color(0xa7a164), BATU = new T.Color(0x9a9389), ES = new T.Color(0xdfe6ea), w1 = new T.Color();
  function segar(){
    const c = CAIR[X.cair], A = kini(), h = bentuk(), p = tekanan(X.tinggi), q = X.tinggi / 5000;
    Object.assign(A.cair, {metalness: 0, transparent: false, opacity: 1, envMapIntensity: 1.1, clearcoat: c.bahan.metalness ? 0 : 1}, c.bahan, {color: A.cair.color.setHex(c.bahan.color)}); A.cair.needsUpdate = true;
    A.panah.visible = cPanah.nilai; A.panah.children.forEach(a => { a.userData.pj = a.userData.s * 1.15 * p / P0; }); lu.tampil = cPanah.nilai; lu.teks('Udara menekan ' + c.kecil);
    // makin tinggi tempatnya: langit makin biru tua, awan dan gunung lain tertinggal di bawah
    const a = w1.set(0x8ecbf5).lerp(new T.Color(0x2f6fc4), q).getStyle(), b = new T.Color(0xe4f3fb).lerp(new T.Color(0xa9cdee), q); langit.lukis((x, W, H) => { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, new T.Color(0x3f93e0).lerp(new T.Color(0x123a86), q).getStyle()); g.addColorStop(.34, a); g.addColorStop(.52, b.getStyle()); g.addColorStop(1, b.getStyle()); x.fillStyle = g; x.fillRect(0, 0, W, H); }); dunia.fog.color.copy(b);
    gunung.position.y = -q * 58; awan.position.y = -q * 74; tanah.material.color.copy(q < .4 ? HIJAU.clone().lerp(KERING, q / .4) : q < .75 ? KERING.clone().lerp(BATU, (q - .4) / .35) : BATU.clone().lerp(ES, Math.min(1, (q - .75) / .25)));
    aT.textContent = pjg(A.puncak[1]); aP.textContent = pjg(A.pjg);
    ukur.add(X.cair); tabel.querySelector('h2').textContent = X.tinggi ? `Catatan ukurmu di ketinggian ${tulis(X.tinggi)} m` : 'Catatan ukurmu di tepi pantai';
    tabel.querySelector('tbody').innerHTML = Object.entries(CAIR).filter(([k]) => ukur.has(k)).map(([k, d]) => { const t = p / (d.rho * G), t2 = +t.toFixed(t < 1 ? 3 : 2); return `<tr${k === X.cair ? ' style="font-weight:700"' : ''}><td>${d.nama}</td><td>${tulis(d.rho)}</td><td>${tulis(t2, t < 1 ? 3 : 2)} m</td><td>${tulis(d.rho * t2)}</td></tr>`; }).join('');
    tabel.querySelector('.kabar').textContent = ukur.size < 3 ? `Coba cairan lain. ${ukur.size === 1 ? 'Perhatikan kolom terakhir.' : 'Satu lagi, lalu bandingkan kolom terakhir.'}` : `Cairannya berbeda, hasil kalinya selalu sekitar ${tulis(Math.round(p / G / 10) * 10)} kg/m². Dikalikan g = 9,8 m/s², itulah tekanan udara di sini: sekitar ${tulis(Math.round(p / 100) * 100)} Pa.`;
    S.kv.setAttribute('aria-label', `Tabung berisi ${c.kecil}, dimiringkan ${X.miring} derajat, di ketinggian ${tulis(X.tinggi)} meter. Tinggi tegak cairan ${pjg(A.puncak[1])}.`);
  }
  const bergoyang = (dt, t) => { const A = kini(); if(!A.panah.visible) return; A.panah.children.forEach((a, i) => { const s = a.userData.s, d = S.tenang ? 0 : .06 * s * (1 + Math.sin(t / 260 + i)); a.position.y = s * .05 + d; a.children[0].scale.y = (a.userData.pj || s) - s * .2; a.children[0].position.y = s * .2; }); };
  if(S.tenang) S.sesudah.push(() => bergoyang(0, 0)); else S.gerak.add(bergoyang);
  S.ulang(() => { Object.assign(X, awal); ukur.clear(); pilihCair.set('raksa', true); gMiring.set(0, true); gTinggi.set(0, true); sTempat.set(0, true); sGemuk.set('k', true); cPanah.set(true, true); stasiun = 'x'; pindah(900); jatuh(); segar(); });
  S.keadaan = X; S.kendaliUji = {pilihCair, gMiring, gTinggi, sGemuk, cPanah};
  let siapUkur = false; S.ubahUkuran.push(() => { if(!siapUkur){ siapUkur = true; stasiun = ''; pindah(0); } }); pindah(0); bergoyang(0, 0); segar();
});
