/* Pasangan elektron di sekitar atom tengah saling mendorong sampai semuanya paling lega.
   Setiap pasang dianggap titik di permukaan bola dengan tolakan 1/r². Pasangan bebas menolak 1,24 kali lebih kuat;
   angka itu dipilih supaya sudutnya cocok dengan amonia (107°) dan air (104,5°). */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, BOBOT = {X: 1, E: 1.24}, L = 2.15, V3 = (...a) => new T.Vector3(...a);
  dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#dfe9f7'); g.addColorStop(1, '#a9bfdc'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  dunia.add(new T.HemisphereLight(0xffffff, 0x9fb2d0, 1.1)); S.cahaya([5, 8, 6], 2.2, 5);
  const BENTUK = {
    '2,0': ['Linear', 'AX₂', 'Kedua pasangan berdiri di sisi yang berlawanan. Contohnya BeCl₂.'], '3,0': ['Segitiga datar', 'AX₃', 'Ketiganya terletak di satu bidang. Contohnya SO₃.'], '2,1': ['Bengkok', 'AX₂E', 'Pasangan bebasnya mendesak kedua ikatan. Di SO₂ sungguhan sudutnya 119°.'],
    '4,0': ['Tetrahedron', 'AX₄', 'Keempatnya memakai ruang, tidak lagi datar. Contohnya CCl₄.'], '3,1': ['Piramida segitiga', 'AX₃E', 'Pasangan bebas di puncaknya menekan ketiga ikatan. Contohnya PH₃ dan NH₃.'], '2,2': ['Bengkok', 'AX₂E₂', 'Dua pasangan bebas mendesak dari dua arah. Contohnya OF₂ dan H₂O.'],
  };

  /* ---------- benda ---------- */
  const bahan = (w, o = {}) => new T.MeshPhysicalMaterial({color: w, roughness: .28, clearcoat: .7, clearcoatRoughness: .2, ...o}), tengah = S.jala(new T.SphereGeometry(.56, 48, 32), bahan(0x0e8f8a));
  const balon = (a, r) => S.bubut([...Array(29)].map((_, i) => { const t = i / 28; return [Math.max(0, r * 2.15 * t ** .9 * Math.sqrt(Math.max(0, 1 - t ** 2.2))), a * t]; }), 48), gX = balon(1.75, .44), gE = balon(1.95, .66), atas = V3(0, 1, 0);
  const mX = new T.MeshPhysicalMaterial({color: 0xffa63d, transparent: true, opacity: .3, roughness: .2, clearcoat: 1, depthWrite: false}), mE = new T.MeshPhysicalMaterial({color: 0x3f63f2, transparent: true, opacity: .5, roughness: .16, clearcoat: 1, depthWrite: false}), mAtom = bahan(0xe9edf5), mBatang = bahan(0x8a93a8), mElektron = bahan(0x1d37c8);
  const buatPasang = j => { const g = new T.Group(), tanpa = {ke: g, bayang: false, terima: false}; g.userData.balon = S.jala(j === 'X' ? gX : gE, j === 'X' ? mX : mE, null, tanpa); if(j === 'X'){ S.jala(new T.CylinderGeometry(.11, .11, L - .5, 20), mBatang, [0, L / 2 + .1, 0], {ke: g}); S.jala(new T.SphereGeometry(.42, 40, 28), mAtom, [0, L, 0], {ke: g}); } else for(const x of [-.2, .2]) S.jala(new T.SphereGeometry(.105, 20, 14), mElektron, [x, 1.32, 0], tanpa); dunia.add(g); return g; };
  const busur = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({color: 0xd97800})); dunia.add(busur); const P = []; let sudut = 109.5;   // P: pasangan {j, v arah, g benda, k kecepatan}
  const tengahBusur = V3(), label = S.label('', () => tengahBusur);
  // sikap yang enak dilihat untuk tiap susunan: molekulnya diputar utuh ke sana, jadi sudut ikatannya tidak ikut berubah
  const KIRI = [-.91, -.33, -.24], KANAN = [.67, -.33, -.67], DEPAN = [.24, -.33, .91], PUNCAK = [0, 1, 0], SIKAP = {'2,0': [[[-1, 0, 0], [1, 0, 0]], []], '3,0': [[[-.87, -.5, 0], [.87, -.5, 0], PUNCAK], []], '2,1': [[[-.87, -.5, 0], [.87, -.5, 0]], [PUNCAK]], '4,0': [[KIRI, KANAN, DEPAN, PUNCAK], []], '3,1': [[KIRI, KANAN, DEPAN], [PUNCAK]], '2,2': [[[-.79, -.61, 0], [.79, -.61, 0]], [[0, .58, .82], [0, .58, -.82]]]};
  const UKUR = {'4,0': [0, 3], '3,1': [2, 1]};   // dua ikatan yang sudutnya diukur; selain itu dua yang pertama
  const kartu = S.tambah('<section aria-live="polite"><h2></h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div></section>'), hitung = j => P.filter(p => p.j === j).length, kunci = () => hitung('X') + ',' + hitung('E');
  const tulis = v => String(v).replace('.', ',') + '°';

  /* ---------- gambar ulang benda menurut arahnya ---------- */
  function pasang(){
    P.forEach(p => p.g.quaternion.setFromUnitVectors(atas, p.v)); const I = P.filter(p => p.j === 'X'), [a, b] = (UKUR[kunci()] || [0, 1]).map(i => I[i]), t = a.v.angleTo(b.v); sudut = Math.round(t * 360 / Math.PI) / 2;
    const bantu = Math.abs(Math.PI - t) < .02 ? V3(-a.v.y, a.v.x, .001).normalize() : null, titik = [...Array(25)].map((_, i) => { const u = i / 24; return (bantu ? a.v.clone().multiplyScalar(Math.cos(u * Math.PI)).addScaledVector(bantu, Math.sin(u * Math.PI)) : a.v.clone().multiplyScalar(Math.sin((1 - u) * t)).addScaledVector(b.v, Math.sin(u * t)).divideScalar(Math.sin(t))).multiplyScalar(1.18); });
    busur.geometry.dispose(); busur.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(titik), 30, .035, 8); tengahBusur.copy(titik[12]).multiplyScalar(1.34); label.teks(tulis(sudut));
  }
  function uraian(){
    const [nama, rumus, ket] = BENTUK[kunci()]; kartu.querySelector('h2').textContent = nama; kartu.querySelector('.kabar').innerHTML = `<b>${rumus}</b> · sudut ikatan ${tulis(sudut)}<br>${ket}`; kv.setAttribute('aria-label', `Molekul berbentuk ${nama.toLowerCase()}, sudut ikatan ${tulis(sudut)}`);
  }
  /* ---------- tolakan: gaya dihitung di setiap gambar sampai semuanya diam ---------- */
  function langkah(dt){
    const F = P.map((p, i) => { const f = V3(); P.forEach((q, j) => { if(i === j) return; const d = p.v.clone().sub(q.v), r = Math.max(.08, d.length()); f.addScaledVector(d, BOBOT[p.j] * BOBOT[q.j] / r ** 3); }); return f.addScaledVector(p.v, -f.dot(p.v)); }); let gerak = 0;
    P.forEach((p, i) => { p.k.addScaledVector(F[i], dt * 14).multiplyScalar(Math.exp(-dt * 5)); if(p.k.length() > 5) p.k.setLength(5); p.v.addScaledVector(p.k, dt).normalize(); p.k.addScaledVector(p.v, -p.k.dot(p.v)); gerak = Math.max(gerak, p.k.length(), F[i].length() * .6); });
    const [tx, te] = SIKAP[kunci()], ix = {X: 0, E: 0}, puntir = V3(); let cocok = 0; P.forEach(p => { const t = V3(...(p.j === 'X' ? tx : te)[ix[p.j]++]); puntir.add(p.v.clone().cross(t)); cocok += p.v.dot(t) / P.length; }); miring = puntir.length();
    if(miring > .002){ const q = new T.Quaternion().setFromAxisAngle(puntir.normalize(), Math.min(.1, (cocok < .6 ? Math.max(miring, 1.3) : miring) * dt * 1.8)); P.forEach(p => { p.v.applyQuaternion(q); p.k.applyQuaternion(q); }); } return gerak;
  }
  function dorong(){
    S.gerak.delete(putaran); if(S.tenang){ for(let i = 0; i < 4000 && langkah(.02) > .0008; i++); selesai(); return; } kini = performance.now(); usai = false; S.gerak.add(putaran); S.minta();
  }
  let kini = 0, miring = 0, usai = false; const putaran = (dt, t) => { const d = 2.4 * Math.min(.25, Math.max(dt, (t - kini) / 1000)), n = Math.ceil(d / .012); kini = t; let g = 9; for(let i = 0; i < n; i++) g = langkah(d / n); pasang(); if(g < .006 && !usai){ usai = true; selesai(); } if(usai && miring < .02) return false; if(!usai && g < .25) uraian(); };
  function selesai(){ for(let i = 0; i < 500; i++) langkah(.02); pasang(); uraian(); const x = hitung('X'), e = hitung('E'); if(x === 2 && !e) Lab.misi('lurus'); if(x === 4) Lab.misi('tetra'); if(x === 2 && e === 2) Lab.misi('sempit'); }

  /* ---------- kendali ---------- */
  let benih = 11; const acak = () => (benih = (benih * 16807) % 2147483647) / 2147483647 - .5;
  const tambah = (j, v) => P.push({j, v: V3(...v).normalize(), g: buatPasang(j), k: V3()}), buang = j => { const i = P.findLastIndex(p => p.j === j); dunia.remove(P[i].g); P.splice(i, 1); };
  function atur(x, e){
    while(hitung('X') > x && hitung('E') < e){ const p = P.findLast(q => q.j === 'X'); dunia.remove(p.g); p.j = 'E'; p.g = buatPasang('E'); } while(hitung('E') > e && hitung('X') < x){ const p = P.findLast(q => q.j === 'E'); dunia.remove(p.g); p.j = 'X'; p.g = buatPasang('X'); }
    for(const [j, n] of [['X', x], ['E', e]]){ while(hitung(j) > n) buang(j); while(hitung(j) < n){ const d = P[0].v; tambah(j, [d.x + acak(), d.y + acak() + .5, d.z + acak() + .4]); } }
    P.forEach(p => { p.g.userData.balon.visible = p.j === 'E' || balonIkatan.nilai; }); pasang(); uraian(); dorong();
  }
  const gX2 = S.geser({nama: 'Atom terikat', min: 2, max: 4, nilai: 3, tulis: v => v + ' atom', ubah: v => { if(v + gE2.nilai > 4) gE2.set(4 - v, true); atur(v, gE2.nilai); }}), gE2 = S.geser({nama: 'Pasangan bebas', min: 0, max: 2, nilai: 0, tulis: v => v + ' pasang', ubah: v => { if(v + gX2.nilai > 4) gX2.set(4 - v, true); atur(gX2.nilai, v); }});
  const balonIkatan = S.centang({nama: 'Tampilkan balon di setiap ikatan', nilai: true, ubah: () => atur(gX2.nilai, gE2.nilai)});
  S.tombol('Acak arahnya', () => { P.forEach(p => { p.v.set(acak(), acak(), acak()).normalize(); p.k.set(0, 0, 0); }); dorong(); });
  SIKAP['3,0'][0].forEach(v => tambah('X', v)); pasang();
  Object.assign(kontrol, {minDistance: 5, maxDistance: 22}); const pandang = ms => { const j = 9.6 * Math.max(1, 1.05 / kamera.aspect); if(ms) return S.terbang([0, j * .25, j * .97], [0, 0, 0], ms); kamera.position.set(0, j * .25, j * .97); kontrol.target.set(0, 0, 0); }; pandang(0); atur(3, 0);
  S.ulang(() => { gE2.set(0, true); gX2.set(3); pandang(700); });
});
