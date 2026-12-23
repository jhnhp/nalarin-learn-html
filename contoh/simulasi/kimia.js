/* Bengkel sel Volta: dua logam, dua larutan 1 M, jembatan garam, dan voltmeter berlampu.
   Tegangannya selisih potensial reduksi standar. Kabel hitam selalu di kiri dan kabel merah di kanan,
   jadi angkanya negatif bila katodenya ada di kiri. */
Sim(async S => {
  const {T, dunia, kamera, kontrol} = S, {tulis} = Alat;
  const LOGAM = {
    Mg: {nama: 'Magnesium', E: -2.37, n: 2, w: 0xdde1e6, r: .42, larutan: 0xdcecf2, pekat: .20, ion: 0xe9f1f6, garam: 'MgSO₄'}, Zn: {nama: 'Seng', E: -.76, n: 2, w: 0x9fb0c6, r: .36, larutan: 0xdcecf2, pekat: .20, ion: 0xe9f1f6, garam: 'ZnSO₄'},
    Fe: {nama: 'Besi', E: -.44, n: 2, w: 0x767b83, r: .44, larutan: 0xa9d9a0, pekat: .36, ion: 0xb4e2a8, garam: 'FeSO₄'}, Ni: {nama: 'Nikel', E: -.25, n: 2, w: 0xc6bea8, r: .26, larutan: 0x27a862, pekat: .55, ion: 0x5fd693, garam: 'NiSO₄'},
    Pb: {nama: 'Timbal', E: -.13, n: 2, w: 0x656c7a, r: .5, larutan: 0xdcecf2, pekat: .20, ion: 0xe9f1f6, garam: 'Pb(NO₃)₂'}, Cu: {nama: 'Tembaga', E: .34, n: 2, w: 0xd2733c, r: .30, larutan: 0x1f86ea, pekat: .62, ion: 0x7cc0ff, garam: 'CuSO₄'},
    Ag: {nama: 'Perak', E: .80, n: 1, w: 0xf2f3f5, r: .2, larutan: 0xdcecf2, pekat: .20, ion: 0xe9f1f6, garam: 'AgNO₃'},
  };
  const muatan = k => LOGAM[k].n === 2 ? '²⁺' : '⁺', awal = {kiri: 'Fe', kanan: 'Cu', garam: true, jam: 0}, X = {...awal};
  const mat = o => new T.MeshStandardMaterial({roughness: .6, ...o});
  // derau halus tiga lapis untuk permukaan yang terkikis dan endapan logam
  const acak = (i, j) => { const s = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return s - Math.floor(s); }, satu = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = S.halus(x - i), v = S.halus(y - j); return (acak(i, j) * (1 - u) + acak(i + 1, j) * u) * (1 - v) + (acak(i, j + 1) * (1 - u) + acak(i + 1, j + 1) * u) * v; };
  const derau = (x, y) => .55 * satu(x * 11, y * 11) + .30 * satu(x * 24 + 7, y * 24) + .15 * satu(x * 46, y * 46 + 3);

  /* ---------- meja dan latar ---------- */
  dunia.background = new T.Color(0x2b2550); dunia.environmentIntensity = .62;
  const dindingT = S.kanvas(16, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#3b3378'); g.addColorStop(.62, '#5c50a6'); g.addColorStop(1, '#443a86'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  S.jala(new T.PlaneGeometry(26, 9), new T.MeshBasicMaterial({map: dindingT}), [0, 2.9, -3.4], {bayang: false, terima: false});
  const kayu = S.kayu('#a9774c', '#664128', 7); S.jala(S.kotak(9, .14, 4.6, .03), mat({map: kayu, roughness: .5}), [0, -.07, -.5]);
  S.cahaya([-3.4, 5.2, 4.2], 2.7, 3.2); const isi = new T.DirectionalLight(0xc9d8ff, .7); isi.position.set(4, 2.4, 3); dunia.add(isi, new T.AmbientLight(0xffffff, .22));

  /* ---------- dua setengah sel ---------- */
  const R = .42, TG = .92, AIR = .60, PX = .16, sisi = {};
  for(const [k, s] of [['kiri', -1], ['kanan', 1]]){
    const g = new T.Group(); g.position.x = s * .68; dunia.add(g);
    const lar = new T.MeshPhysicalMaterial({transparent: true, roughness: .04, depthWrite: false, clearcoat: 1, side: T.DoubleSide}), a = S.jala(S.bubut([[0, .022], [R - .05, .022], [R - .021, .05], [R - .02, AIR], [0, AIR]], 72), lar, null, {ke: g, bayang: false}); a.renderOrder = 2;
    const muka = S.jala(new T.CircleGeometry(R - .021, 72).rotateX(-Math.PI / 2), new T.MeshStandardMaterial({transparent: true, opacity: .35, roughness: .05, depthWrite: false}), [0, AIR + .001, 0], {ke: g, bayang: false}); muka.renderOrder = 3;
    const kc = S.jala(S.bubut([[0, 0], [R - .05, 0], [R, .05], [R, TG - .02], [R + .035, TG], [R + .03, TG + .012], [R - .016, TG - .01], [R - .018, .055], [R - .055, .02], [0, .02]], 80), S.kaca({opacity: .17}), null, {ke: g, bayang: false}); kc.renderOrder = 4;
    const tepi = S.jala(new T.TorusGeometry(R + .012, .012, 12, 80).rotateX(Math.PI / 2), S.kaca({opacity: .5}), [0, TG, 0], {ke: g, bayang: false}); tepi.renderOrder = 5;
    for(let i = 1; i < 4; i++){ const l = S.jala(new T.BoxGeometry(i === 2 ? .11 : .075, .006, .002), new T.MeshBasicMaterial({color: 0xffffff, transparent: true, opacity: .75}), [-s * .02, AIR * i / 4 + .06, R + .001], {ke: g, bayang: false}); l.renderOrder = 6; }
    const geo = new T.BoxGeometry(.34, 1.04, .05, 26, 70, 3), dasar = geo.attributes.position.array.slice(), logam = new T.MeshStandardMaterial({metalness: .92, roughness: .35, envMapIntensity: 1.35}), lempeng = S.jala(geo, logam, [s * PX, .60, 0], {ke: g});
    sisi[k] = {s, g, lar, muka, geo, dasar, logam, lempeng, bawah: AIR - .60};
  }
  function kikis(k, t){   // t negatif: menipis; positif: menebal. Hanya bagian yang tercelup yang berubah.
    const {geo, dasar, bawah} = sisi[k], p = geo.attributes.position;
    for(let i = 0; i < p.count; i++){
      const x = dasar[3 * i], y = dasar[3 * i + 1], z = dasar[3 * i + 2], c = Math.min(1, Math.max(0, (bawah - .01 - y) / .05)), d = derau(x + (k === 'kiri' ? 2 : 9), y + 3), q = Math.abs(t) * c, u = Math.abs(x) / .17, w = (y + .52) / 1.04;
      if(t < 0){ p.setXYZ(i, x * (1 - q * (.10 + .26 * d)), y + (w < .08 ? q * (.02 + .16 * d) : 0), z * (1 - q * (.45 + .5 * d))); } else p.setXYZ(i, x * (1 + q * (.02 + .22 * d)), y - (w < .08 ? q * .05 * d : 0), z * (1 + q * (.7 + 2.6 * d * (1 - .3 * u))));
    }
    p.needsUpdate = true; geo.computeVertexNormals();
  }

  /* ---------- jembatan garam, voltmeter, kabel ---------- */
  const jembatan = new T.Group(); dunia.add(jembatan); const J = new T.CatmullRomCurve3([[-.40, .20], [-.40, .5], [-.40, .82], [-.34, 1.02], [-.18, 1.13], [0, 1.155], [.18, 1.13], [.34, 1.02], [.40, .82], [.40, .5], [.40, .20]].map(([x, y]) => new T.Vector3(x, y, .06)), false, 'catmullrom', .5);
  S.jala(new T.TubeGeometry(J, 120, .043, 20), new T.MeshPhysicalMaterial({color: 0xf6edd2, roughness: .3, transparent: true, opacity: .9}), null, {ke: jembatan}); const jk = S.jala(new T.TubeGeometry(J, 120, .056, 20), S.kaca({opacity: .20}), null, {ke: jembatan, bayang: false}); jk.renderOrder = 4;
  [-.40, .40].forEach(x => S.jala(new T.SphereGeometry(.052, 20, 14), mat({color: 0xffffff, roughness: 1}), [x, .20, .06], {ke: jembatan}));
  const meter = new T.Group(); meter.position.set(0, 0, -.80); dunia.add(meter); const besi = mat({color: 0x9aa1ad, metalness: .85, roughness: .32, envMapIntensity: 1.4});
  S.jala(S.kotak(.92, .05, .46, .02), mat({color: 0x2b2f3a, roughness: .5}), [0, .025, 0], {ke: meter}); S.jala(new T.CylinderGeometry(.028, .028, 1.9, 24), besi, [0, .95, -.10], {ke: meter}); S.jala(S.kotak(.2, .12, .16, .02), besi, [0, 1.72, -.14], {ke: meter}); const badan = new T.Group(); badan.position.set(0, 1.74, .10); badan.rotation.x = -.04; meter.add(badan); S.jala(S.kotak(1.16, .86, .34, .07), mat({color: 0x23262f, roughness: .45}), null, {ke: badan});
  const VM = 3.5, sudut = v => Math.PI / 2 - Math.max(-VM, Math.min(VM, v)) / VM * 1.02;
  const muka = S.kanvas(1000, 660, () => {}), gambarMuka = v => muka.lukis((x, w, h) => { x.fillStyle = '#fbf6e6'; x.fillRect(0, 0, w, h); const cx = w / 2, cy = 430, r = 330; x.strokeStyle = x.fillStyle = '#23232b'; x.textAlign = 'center'; x.textBaseline = 'middle';
    for(let i = -35; i <= 35; i++){ const a = sudut(i / 10), b = i % 10 === 0, l = b ? 40 : i % 5 === 0 ? 27 : 16; x.lineWidth = b ? 7 : 3.5; x.beginPath(); x.moveTo(cx + r * Math.cos(a), cy - r * Math.sin(a)); x.lineTo(cx + (r + l) * Math.cos(a), cy - (r + l) * Math.sin(a)); x.stroke(); if(b){ x.font = '700 46px Inter, sans-serif'; x.fillText(String(i / 10).replace('-', '−'), cx + (r + 76) * Math.cos(a), cy - (r + 76) * Math.sin(a) + 6); } }
    x.fillStyle = '#16222c'; x.beginPath(); x.roundRect(cx - 190, 500, 380, 132, 22); x.fill(); x.fillStyle = '#7dffb0'; x.font = '700 92px Inter, sans-serif'; x.fillText(tulis(v, 2) + ' V', cx, 570); });
  S.jala(new T.PlaneGeometry(1.0, .66), new T.MeshStandardMaterial({map: muka, roughness: .7, envMapIntensity: .4}), [0, .035, .1705], {ke: badan, bayang: false});
  const jarum = new T.Group(); jarum.position.set(0, .035 + .33 - .43, .182); badan.add(jarum); S.jala(S.kotak(.33, .011, .004, .001, 1).translate(.165, 0, 0), new T.MeshBasicMaterial({color: 0xd8261c}), null, {ke: jarum, bayang: false}); S.jala(new T.CylinderGeometry(.026, .026, .016, 28).rotateX(Math.PI / 2), mat({color: 0x23232b}), null, {ke: jarum, bayang: false});
  const merah = mat({color: 0xe0322a, roughness: .35}), hitam = mat({color: 0x191a20, roughness: .4}); [[-.40, hitam], [.40, merah]].forEach(([x, m]) => S.jala(new T.CylinderGeometry(.04, .046, .07, 24).rotateX(Math.PI / 2), m, [x, -.36, .19], {ke: badan}));
  // lampu kecil di atas voltmeter: terang menurut tegangannya
  const lampu = new T.Group(); lampu.position.set(0, .43, -.02); badan.add(lampu); S.jala(new T.CylinderGeometry(.055, .07, .07, 24), mat({color: 0xd9c48a, metalness: .8, roughness: .3}), [0, .035, 0], {ke: lampu});
  const bohlam = new T.MeshPhysicalMaterial({color: 0xfff4d6, transparent: true, opacity: .55, roughness: .08, emissive: 0xffc65c, emissiveIntensity: 0}); S.jala(new T.SphereGeometry(.085, 32, 24).scale(1, 1.12, 1), bohlam, [0, .155, 0], {ke: lampu, bayang: false}); const sinar = new T.PointLight(0xffcf7a, 0, 4, 1.6); sinar.position.set(0, .2, .12); lampu.add(sinar);
  const pendar = new T.Sprite(new T.SpriteMaterial({map: S.kanvas(128, 128, (x, w) => { const g = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, 'rgba(255,214,120,1)'); g.addColorStop(.35, 'rgba(255,190,80,.42)'); g.addColorStop(1, 'rgba(255,170,60,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); }), blending: T.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0})); pendar.position.set(0, .155, .02); lampu.add(pendar);
  const kabel = (t, m) => { const c = new T.CatmullRomCurve3(t.map(p => new T.Vector3(...p)), false, 'centripetal'); S.jala(new T.TubeGeometry(c, 90, .017, 14), m); return c; }, ax = .68 + PX;
  const lewat = s => [[s * ax, 1.12, 0], [s * ax, 1.26, 0], [s * (ax - .05), 1.40, -.08], [s * .66, 1.38, -.28], [s * .50, 1.24, -.42], [s * .42, 1.25, -.47], [s * .40, 1.38, -.50]], kKiri = kabel(lewat(-1), hitam), kKanan = kabel(lewat(1), merah);
  [[-ax, hitam], [ax, merah]].forEach(([x, m]) => { S.jala(S.kotak(.12, .13, .085, .018), m, [x, 1.10, 0]); });
  // elektron berjalan dari anode, lewat voltmeter, ke katode
  const jalur = new T.CurvePath(); const lurus = (a, b) => new T.LineCurve3(new T.Vector3(...a), new T.Vector3(...b)); jalur.add(lurus([-ax, .42, .034], [-ax, 1.12, .034])); jalur.add(kKiri); jalur.add(lurus([-.40, 1.38, -.50], [.40, 1.38, -.50])); const balik = new T.CatmullRomCurve3(kKanan.points.slice().reverse(), false, 'centripetal'); jalur.add(balik); jalur.add(lurus([ax, 1.12, .034], [ax, .42, .034])); const pj = jalur.getCurveLengths(), tutup = [pj[1] / pj[4], pj[2] / pj[4]];   // bagian di dalam voltmeter tidak terlihat
  const NE = 26, ge = new T.SphereGeometry(.026, 18, 12), elek = new T.InstancedMesh(ge, new T.MeshBasicMaterial({color: 0xffe14a, toneMapped: false}), NE); elek.frustumCulled = false; dunia.add(elek); const M4 = new T.Matrix4(), v3 = new T.Vector3(); let fase = 0;

  /* ---------- kaca pembesar: permukaan lempeng sampai ke atomnya ---------- */
  const teksT = {}, bulatan = (teks, warna) => teksT[teks + warna] ||= S.kanvas(160, 160, (x, w) => { x.fillStyle = warna; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `800 ${[74, 74, 74, 66, 58][teks.length]}px Inter, sans-serif`; x.fillText(teks, w / 2, w / 2 + 4); });
  const gBola = new T.SphereGeometry(1, 36, 24), RA = .185, atas = new T.Scene(), kAtas = new T.OrthographicCamera(0, 1, 1, 0, -10, 10), lensa = {};
  for(const k of ['kiri', 'kanan']){
    const sc = new T.Scene(), c = new T.OrthographicCamera(-1, 1, 1, -1, .1, 10); c.position.z = 5; sc.environment = S.lingkungan; sc.environmentIntensity = .8; const l = new T.DirectionalLight(0xffffff, 2.2); l.position.set(-1.5, 2.5, 3); sc.add(l, new T.AmbientLight(0xffffff, .5));
    const mL = new T.MeshStandardMaterial({metalness: .35, roughness: .32}), kisi = new T.Group(); sc.add(kisi); const slot = [];
    const bola = (m, r) => { const g = new T.Group(), b = new T.Mesh(gBola, m); b.scale.setScalar(r); g.add(b); const t = new T.Sprite(new T.SpriteMaterial({transparent: true, depthTest: false})); t.scale.setScalar(r * 1.75); t.position.z = 1; g.add(t); g.userData = {b, t}; return g; };
    for(let j = -3; j <= 3; j++) for(let i = 0; i < 4; i++){ const b = bola(mL, RA); b.position.set(-1.06 + i * RA * 1.76, j * RA * 2.02 + (i % 2 ? RA : 0), 0); kisi.add(b); if(i === 3 && (j === 0 || j === -2)) slot.push(b); }
    const mI = new T.MeshStandardMaterial({metalness: .1, roughness: .3}), ion = slot.map(() => { const b = bola(mI, RA * .8); sc.add(b); return b; }), bebas = [[.62, .74], [.86, -.18], [.40, -.86], [.92, .42]].map(([x, y]) => { const b = bola(mI, RA * .8); b.position.set(x, y, 0); b.userData.asal = [x, y]; sc.add(b); return b; });
    const mE = new T.MeshBasicMaterial({color: 0xffe14a, toneMapped: false}), el = slot.map(() => [0, 1].map(() => { const g = new T.Group(), b = new T.Mesh(gBola, mE); b.scale.setScalar(.06); g.add(b); const t = new T.Sprite(new T.SpriteMaterial({map: bulatan('−', '#3a2a00'), depthTest: false, transparent: true})); t.scale.setScalar(.12); t.position.z = 1.2; g.add(t); sc.add(g); return g; }));
    const rt = new T.WebGLRenderTarget(420, 420, {samples: 4, type: T.HalfFloatType}), piring = new T.Mesh(new T.CircleGeometry(1, 96), new T.MeshBasicMaterial({map: rt.texture, depthTest: false})), bingkai = new T.Mesh(new T.RingGeometry(1, 1.055, 96), new T.MeshBasicMaterial({color: 0xffffff, depthTest: false, toneMapped: false})), garis = new T.Mesh(new T.PlaneGeometry(1, 1), new T.MeshBasicMaterial({color: 0xffffff, transparent: true, opacity: .8, depthTest: false, toneMapped: false})), titik = new T.Mesh(new T.RingGeometry(.72, 1, 32), garis.material);
    atas.add(garis, titik, piring, bingkai); const lbl = S.el('<div class="label3d" style="z-index:3"></div>'); S.panggung.append(lbl); lensa[k] = {sc, c, mL, mI, kisi, slot, ion, bebas, el, rt, piring, bingkai, garis, titik, lbl, latar: sc.background = new T.Color()};
  }
  function lukisLensa(t){
    const h = hitung();
    for(const k of ['kiri', 'kanan']){
      const L = lensa[k], per = L === lensa[h.anode] ? 'anode' : 'katode', jalan = h.jalan, n = LOGAM[X[k]].n;
      L.bebas.forEach((b, i) => { b.position.set(b.userData.asal[0] + .05 * Math.sin(t * .9 + i * 2), b.userData.asal[1] + .05 * Math.cos(t * .7 + i * 3), 0); });
      L.slot.forEach((a, i) => {
        const q = (t * (.16 + .05 * Math.min(2, Math.abs(h.E))) + i * .5) % 1, ion = L.ion[i], e = L.el[i], x = a.position.x, y = a.position.y; a.scale.setScalar(1); ion.visible = false; e.forEach(z => z.visible = false); if(!jalan) return;
        if(per === 'anode'){   // atom melepas elektron, larut sebagai ion, lalu atom di belakangnya jadi permukaan baru
          const lepas = .22, r = Math.max(0, (q - lepas) / (.86 - lepas)); if(q < lepas) a.position.z = 0; a.scale.setScalar(q < lepas ? 1 + .05 * Math.sin(q * 90) * (q / lepas) : q > .86 ? (q - .86) / .14 : .0001);
          if(q >= lepas && q < .86){ ion.visible = true; ion.position.set(x + r * 1.55, y + .16 * Math.sin(r * 3), .3); e.slice(0, n).forEach((z, j) => { const s = Math.max(0, Math.min(1, r * 1.5 - j * .10)); z.visible = s < 1; z.position.set(x - .10 - .13 * j + .05 * Math.sin(s * 14 + j), y + s * (1.25 - y), .5); }); }
        } else {   // ion mendekat, elektron turun lewat logam, lalu ion menjadi atom yang menempel
          const temu = .52, r = Math.min(1, q / temu); a.scale.setScalar(q < temu ? .0001 : q > .95 ? (1 - q) / .05 : 1);
          if(q < temu){ ion.visible = true; ion.position.set(x + (1 - S.halus(r)) * 1.55, y + .18 * Math.sin((1 - r) * 3), .3); e.slice(0, n).forEach((z, j) => { const s = S.halus(Math.max(0, Math.min(1, r * 1.12 - j * .10))); z.visible = true; z.position.set(x - .10 - .13 * j * (1 - s * .4) + .05 * Math.sin(s * 14 + j), 1.2 + (y - 1.2) * s, .5); }); }
        }
      });
    }
  }
  const layar = (p, w, h) => { v3.set(...p).project(kamera); return [(v3.x + 1) / 2 * w, (v3.y + 1) / 2 * h]; };
  S.sesudah.push((w, h) => {
    const r = Math.round(Math.max(50, Math.min(w * .125, h * .185, 122))), y = h - r - 18, mr = S.R; kAtas.right = w; kAtas.top = h; kAtas.updateProjectionMatrix();
    for(const [k, s] of [['kiri', -1], ['kanan', 1]]){ const L = lensa[k], x = s < 0 ? r + 18 : w - r - 18, [px, py] = layar([s * (.68 + PX) - s * .0, .30, .03], w, h); L.piring.position.set(x, y, 0); L.bingkai.position.set(x, y, 0); L.piring.scale.setScalar(r); L.bingkai.scale.setScalar(r); const dx = px - x, dy = py - y, d = Math.hypot(dx, dy), u = Math.max(0, d - r - 9); L.garis.position.set(x + dx / d * (r + u / 2), y + dy / d * (r + u / 2), 0); L.garis.scale.set(u, 2, 1); L.garis.rotation.z = Math.atan2(dy, dx); L.titik.position.set(px, py, 0); L.titik.scale.setScalar(9);
      L.lbl.style.transform = `translate(-50%,-50%) translate(${x}px,${h - y + r + 16}px)`; mr.setRenderTarget(L.rt); mr.clear(); mr.render(L.sc, L.c); }
    mr.setRenderTarget(null); mr.autoClear = false; mr.clearDepth(); mr.render(atas, kAtas); mr.autoClear = true;
  });

  /* ---------- hitungan dan tampilan ---------- */
  function hitung(){ const a = LOGAM[X.kiri], b = LOGAM[X.kanan], E = b.E - a.E, anode = E >= 0 ? 'kiri' : 'kanan', katode = anode === 'kiri' ? 'kanan' : 'kiri'; return {E, anode, katode, jalan: X.garam && Math.abs(E) > .001, baca: X.garam ? E : 0}; }
  const lK = S.label('', [-.68, .06, .44]), lN = S.label('', [.68, .06, .44]), lG = S.label('Jembatan garam', [0, 1.10, .06], {dy: 34});
  let jarumKini = 0; const angkat = {v: 0};
  function segar(){
    const h = hitung();
    for(const k of ['kiri', 'kanan']){
      const L = LOGAM[X[k]], D = sisi[k], peran = !h.jalan ? 0 : k === h.anode ? -1 : 1, t = X.jam / 20; D.logam.color.setHex(L.w); D.logam.roughness = L.r; kikis(k, peran * t);
      D.lar.color.setHex(L.larutan); D.lar.opacity = Math.max(.14, L.pekat * (peran > 0 ? 1 - .72 * t : peran < 0 ? Math.min(1.35, 1 + .3 * t) : 1)); D.muka.material.color.setHex(L.larutan);
      const Z = lensa[k]; Z.mL.color.setHex(L.w); Z.mI.color.setHex(L.ion); Z.latar.set(0x101a3c).lerp(new T.Color(L.larutan), L.pekat * .55); const gelap = X[k] === 'Pb' || X[k] === 'Fe';
      [...Z.kisi.children].forEach(b => b.userData.t.material.map = bulatan(X[k], gelap ? '#ffffff' : '#1c2030')); [...Z.ion, ...Z.bebas].forEach(b => b.userData.t.material.map = bulatan(X[k] + muatan(k === 'kiri' ? X.kiri : X.kanan), '#101428'));
      Z.lbl.textContent = `Atom ${L.nama.toLowerCase()}`;
    }
    const peran = k => h.jalan ? k === h.anode ? ' · anode (−)' : ' · katode (+)' : ''; lK.teks(LOGAM[X.kiri].nama + peran('kiri')); lN.teks(LOGAM[X.kanan].nama + peran('kanan')); lG.tampil = X.garam;
    gambarMuka(h.baca); const dari = jarumKini, ke = h.baca; S.tween(500, q => { jarumKini = dari + (ke - dari) * q; jarum.rotation.z = sudut(jarumKini); const g = Math.min(1.6, Math.abs(jarumKini)); bohlam.emissiveIntensity = .25 + g * .45; bohlam.opacity = g ? .62 + g * .22 : .4; sinar.intensity = g * 1.7; pendar.material.opacity = Math.min(1, g * .75); pendar.scale.setScalar(.42 + g * .34); });
    elek.visible = h.jalan; tulisReaksi(h);
    S.kv.setAttribute('aria-label', `Sel Volta ${LOGAM[X.kiri].nama} dan ${LOGAM[X.kanan].nama}. Voltmeter menunjukkan ${tulis(h.baca, 2)} volt. ${h.jalan ? LOGAM[X[h.anode]].nama + ' menipis, ' + LOGAM[X[h.katode]].nama + ' menebal.' : 'Tidak ada arus.'}`);
    if(X.garam && Math.abs(h.E) > 1) Lab.misi('volt'); if(h.jalan && X[h.anode] === 'Cu') Lab.misi('tembaga'); if(!X.garam) Lab.misi('garam');
    if(h.jalan && X.jam >= 12) Lab.buktikan(`${LOGAM[X[h.anode]].nama} melepas elektron lalu larut, jadi menipis. ${LOGAM[X[h.katode]].nama} menebal karena ion logamnya menempel.`);
  }
  const reaksi = S.tambah('<section aria-live="polite"><h2>Persamaannya</h2><div class="kabar" style="margin-top:8px;line-height:1.75"></div></section>', S.catatan), kali = n => n > 1 ? n : '', kurung = n => n < 0 ? `(${tulis(n, 2)})` : tulis(n, 2);
  function tulisReaksi(h){
    const b = reaksi.querySelector('.kabar'); if(!X.garam){ b.innerHTML = '<b>Arusnya berhenti.</b><br>Di gelas anode ion positif menumpuk, di gelas katode ion positif berkurang. Tanpa jembatan garam, muatannya tidak bisa diseimbangkan lagi.'; return; } if(!h.jalan){ b.innerHTML = '<b>Tidak ada tegangan.</b><br>Kedua lempeng sama kuat menarik elektron. Ganti salah satunya.'; return; }
    const a = X[h.anode], k = X[h.katode], A = LOGAM[a], K = LOGAM[k], l = A.n === K.n ? A.n : 2, ma = l / A.n, mk = l / K.n;
    b.innerHTML = `<b>${A.nama}, elektron dilepas</b><br>${a} → ${a}${muatan(a)} + ${kali(A.n)}e⁻<br><b>${K.nama}, elektron diterima</b><br>${k}${muatan(k)} + ${kali(K.n)}e⁻ → ${k}<br><b>Dijumlahkan</b><br>${kali(ma)}${a} + ${kali(mk)}${k}${muatan(k)} → ${kali(ma)}${a}${muatan(a)} + ${kali(mk)}${k}<br><b>Potensial sel</b><br>${tulis(K.E, 2)} − ${kurung(A.E)} = ${tulis(K.E - A.E, 2)} V${h.E < 0 ? '<br><span style="color:var(--muted)">Voltmeternya negatif karena kabel merah terpasang di anode.</span>' : ''}`;
  }

  /* ---------- kendali ---------- */
  const daftar = Object.entries(LOGAM).map(([k, l]) => [k, l.nama]), reset = () => { X.jam = 0; gJam.set(0, true); };
  const sKiri = S.segmen({nama: 'Lempeng kiri (kabel hitam)', pilihan: daftar, nilai: X.kiri, ubah: k => { X.kiri = k; reset(); segar(); }}), sKanan = S.segmen({nama: 'Lempeng kanan (kabel merah)', pilihan: daftar, nilai: X.kanan, ubah: k => { X.kanan = k; reset(); segar(); }});
  const cGaram = S.centang({nama: 'Jembatan garam terpasang', nilai: true, ubah: ya => { X.garam = ya; const a = angkat.v, b = ya ? 0 : 1; S.tween(700, q => { angkat.v = a + (b - a) * q; jembatan.position.y = angkat.v * 1.5; jembatan.visible = angkat.v < .98; }); segar(); }});
  const gJam = S.geser({nama: 'Lama dipakai', min: 0, max: 20, step: .5, nilai: 0, tulis: n => tulis(n, n % 1 ? 1 : 0) + ' jam', ubah: n => { X.jam = n; segar(); }});
  let henti = null; S.tombol('Percepat sampai 20 jam', () => { if(henti) henti(); henti = S.tween(3200, q => gJam.set(Math.round(q * 40) / 2)); });
  S.tambah('<p style="margin:0;font-size:14px;color:var(--muted)"><b style="color:color-mix(in srgb,var(--warn) 60%,var(--ink))">●</b> Bola kuning adalah elektron. Ukuran atom, ion, dan elektronnya tidak menurut perbandingan asli.</p>');

  /* ---------- gerak dan kamera ---------- */
  const gerakkan = (dt, t) => { const h = hitung(); if(h.jalan){ fase = (fase + dt * (.028 + .05 * Math.min(2.4, Math.abs(h.E))) * Math.sign(h.E) + 1) % 1; for(let i = 0; i < NE; i++){ const u = (fase + i / NE) % 1, dalam = u > tutup[0] && u < tutup[1]; jalur.getPointAt(u, v3); M4.makeScale(...(dalam ? [.001, .001, .001] : [1, 1, 1])); M4.setPosition(v3); elek.setMatrixAt(i, M4); } elek.instanceMatrix.needsUpdate = true; } lukisLensa(t / 1000); };
  if(S.tenang) S.sesudah.unshift(() => gerakkan(0, 2600)); else S.gerak.add(gerakkan);
  Object.assign(kontrol, {minDistance: 1.8, maxDistance: 9, maxPolarAngle: 1.54, minAzimuthAngle: -1.2, maxAzimuthAngle: 1.2}); const pandang = ms => { const j = Math.max(1, 1.12 / kamera.aspect); S.terbang([.26, 1.04 + .78 * j, 4.35 * j], [0, 1.04, -.1], ms); };
  S.ulang(() => { Object.assign(X, awal); sKiri.set(X.kiri, true); sKanan.set(X.kanan, true); gJam.set(0, true); if(!cGaram.nilai) cGaram.set(true); pandang(800); segar(); });
  S.keadaan = X; S.kendaliUji = {sKiri, sKanan, cGaram, gJam}; let pertama = true; S.ubahUkuran.push(() => { if(pertama){ pertama = false; pandang(0); } }); pandang(0); gerakkan(0, 900); segar();
});
