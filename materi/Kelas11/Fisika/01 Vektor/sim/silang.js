/* Perkalian silang di atas meja kaca berpetak. Satu petak = 1 satuan; panah hasil kalinya digambar 0,42 kali supaya muat.
   A selalu searah sumbu x, B diputar di bidang meja, dan tangan kanan di belakang ikut membalik kalau arah hasilnya berubah. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, {tulis} = Alat, V = (x, y, z) => new T.Vector3(x, y, z), ke = (x, y, z = 0) => V(x, z, -y), ATAS = V(0, 1, 0), der = Math.PI / 180;   // sumbu z pelajaran mengarah ke atas
  const bahan = (w, o = {}) => new T.MeshStandardMaterial({color: w, roughness: .78, ...o}), W = {a: 0x2f62f0, b: 0xf09a1f, r: 0x7a3ff2, tinta: 0x27324f}, KECIL = .42;
  dunia.environmentIntensity = .55; dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#dfe8f6'); g.addColorStop(1, '#f6f1e8'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  S.cahaya([-5, 14, 8], 2.1, 11).target.position.set(1.5, 0, 0);

  /* ---------- meja kaca: x dari -4 sampai 7, y dari -4 sampai 4 ---------- */
  const P = 11, L = 8, tengah = 1.5, serat = S.kayu('#c08a55', '#7a4f2c', 2), kayu = bahan(0xffffff, {map: serat, roughness: .55}), LANTAI = -4.7;
  const petak = S.kanvas(1408, 1024, (c, w, h) => { const u = w / P; c.clearRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.42)'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(70,96,150,.5)'; c.lineWidth = 3; for(let i = 0; i <= P; i++){ c.beginPath(); c.moveTo(i * u, 0); c.lineTo(i * u, h); c.stroke(); } for(let j = 0; j <= L; j++){ c.beginPath(); c.moveTo(0, j * u); c.lineTo(w, j * u); c.stroke(); }
    c.strokeStyle = '#4a5878'; c.lineWidth = 7; c.beginPath(); c.moveTo(0, 4 * u); c.lineTo(w, 4 * u); c.moveTo(4 * u, 0); c.lineTo(4 * u, h); c.stroke(); });
  const kaca = S.jala(S.kotak(P, .12, L, .04), S.kaca({color: 0xbfd6f2, opacity: .3}), [tengah, -.07, 0], {bayang: false, terima: false}); kaca.renderOrder = 1; const alas = S.jala(new T.PlaneGeometry(P, L), new T.MeshBasicMaterial({map: petak, transparent: true, depthWrite: false, side: T.DoubleSide}), [tengah, .002, 0], {bayang: false, terima: false}); alas.rotation.x = -Math.PI / 2; alas.renderOrder = 2;
  for(const s of [-1, 1]){ S.jala(S.kotak(P + .5, .34, .28, .06), kayu, [tengah, -.1, s * (L / 2 + .12)]); S.jala(S.kotak(.28, .34, L + .5, .06), kayu, [tengah + s * (P / 2 + .12), -.1, 0]); for(const t of [-1, 1]) S.jala(new T.CylinderGeometry(.17, .11, -LANTAI, 20), kayu, [tengah + s * (P / 2 - .05), LANTAI / 2, t * (L / 2 - .05)]); }
  const lantai = S.jala(new T.CircleGeometry(26, 64), bahan(0xe9dfcd, {roughness: 1}), [tengah, LANTAI, 0], {bayang: false}); lantai.rotation.x = -Math.PI / 2;

  /* ---------- panah lurus: tetap terlihat samar walaupun tertutup ---------- */
  const panah = (w, r) => { const g = new T.Group(), p = r * 6.2, B = new T.CylinderGeometry(r, r, 1, 20).translate(0, .5, 0), K = new T.ConeGeometry(r * 2.7, p, 28).translate(0, -p / 2, 0), D = [bahan(w, {roughness: .4, emissive: w, emissiveIntensity: .18}), new T.MeshBasicMaterial({color: w, transparent: true, opacity: .3, depthTest: false, depthWrite: false})].map((m, i) => [B, K].map(q => { const o = new T.Mesh(q, m); o.renderOrder = i * 6; o.castShadow = !i; g.add(o); return o; })); dunia.add(g);
    return (a, b) => { const d = b.clone().sub(a), n = d.length(); g.visible = n > .04; if(!g.visible) return; g.position.copy(a); g.quaternion.setFromUnitVectors(ATAS, d.normalize()); const k = Math.min(p, n * .6); D.forEach(([bt, kp]) => { bt.scale.y = Math.max(.001, n - k * .9); kp.position.y = n; kp.scale.setScalar(k / p); }); }; };
  const batang = (p, q, r, m, g = dunia, o = {}) => { const d = q.clone().sub(p), x = S.jala(new T.CylinderGeometry(o.r2 ?? r, r, d.length(), 28), m, null, {ke: g, ...o}); x.position.copy(p).add(q).multiplyScalar(.5); x.quaternion.setFromUnitVectors(ATAS, d.normalize()); return x; };
  const pa = panah(W.a, .1), pb = panah(W.b, .1), pr = panah(W.r, .12);

  /* ---------- panah melengkung: berawal dengan warna vektor pertama, berakhir dengan warna vektor kedua. Sudut f dihitung dari arah penonton ---------- */
  const lengkung = (R, tinggi, r, g) => { const m = [bahan(0xffffff, {roughness: .45}), bahan(0xffffff, {roughness: .45})], isi = new T.Group(); g.add(isi); const di = f => V(R * Math.sin(f * der), tinggi, R * Math.cos(f * der));
    return (f0, f1, c0, c1) => { isi.children.slice().forEach(x => { isi.remove(x); x.geometry.dispose(); }); if(f0 === f1) return; m[0].color.setHex(c0); m[1].color.setHex(c1); const s = Math.sign(f1 - f0), pk = r * 5.5, akhir = f1 - s * Math.min(Math.abs(f1 - f0) * .6, pk / R / der * .8), mid = (f0 + akhir) / 2;
      [[f0, mid], [mid, akhir]].forEach(([a, b], i) => { const n = 24, garis = new T.CatmullRomCurve3(Array.from({length: n + 1}, (_, j) => di(a + (b - a) * j / n))); S.jala(new T.TubeGeometry(garis, 40, r, 12), m[i], null, {ke: isi, terima: false}); });
      const p = di(akhir), q = di(f1), d = q.clone().sub(p), k = S.jala(new T.ConeGeometry(r * 2.8, Math.max(d.length(), .01), 24), m[1], null, {ke: isi, terima: false}); k.position.copy(p).add(q).multiplyScalar(.5); k.quaternion.setFromUnitVectors(ATAS, d.normalize()); }; };
  const putaran = lengkung(1.0, .1, .045, dunia);

  /* ---------- tangan kanan: menggenggam panah ungu, jempolnya ke atas, dan keempat jarinya berputar berlawanan jarum jam dilihat dari atas ---------- */
  const tangan = new T.Group(), genggam = new T.Group(); tangan.position.set(-3.05, 2.75, -2.7); tangan.scale.setScalar(.92); tangan.add(genggam); dunia.add(tangan); const sarung = bahan(0xfff1dc, {roughness: .62}), lipatan = bahan(0xf0d9b8, {roughness: .7}), lengan = bahan(0x17a07f, {roughness: .8}), diG = {ke: genggam};
  const kapsul = (p, q, r, m) => { const d = q.clone().sub(p), x = S.jala(new T.CapsuleGeometry(r, d.length(), 10, 22), m, null, diG); x.position.copy(p).add(q).multiplyScalar(.5); x.quaternion.setFromUnitVectors(ATAS, d.normalize()); return x; }, keliling = (f, R, y) => V(R * Math.sin(f * der), y, R * Math.cos(f * der));
  S.jala(S.kotak(1.5, 1.66, .52, .24, 8), sarung, [.04, -.02, -.82], diG); [[.6, .195, 1, 48], [.2, .2, 1.05, 50], [-.2, .19, 1.02, 48], [-.59, .165, .92, 34]].forEach(([y, r, s, ujung]) => { const t = [keliling(231, .95, y), keliling(287, .84 * s, y * .99), keliling(350, .66 * s, y * .97), keliling(360 + ujung, .5 * s, y * .95)]; for(let i = 0; i < 3; i++) kapsul(t[i], t[i + 1], r - i * .008, sarung); });
  const pangkal = S.jala(new T.SphereGeometry(.4, 28, 20), sarung, [.5, .32, -.62], diG); pangkal.scale.set(.95, 1.15, .8); kapsul(V(.56, .55, -.55), V(.44, 1.14, -.3), .235, sarung); kapsul(V(.44, 1.14, -.3), V(.3, 1.74, -.12), .205, sarung); kapsul(V(.62, -.1, -.82), V(1.15, -.14, -.84), .43, sarung);
  batang(V(1.0, -.13, -.84), V(1.22, -.15, -.84), .52, lipatan, genggam); batang(V(1.18, -.15, -.84), V(1.9, -.2, -.85), .56, lengan, genggam, {r2: .62});
  const ungu = bahan(W.r, {roughness: .4, emissive: W.r, emissiveIntensity: .18}); batang(V(0, -1.75, 0), V(0, 2.1, 0), .075, ungu, genggam); S.jala(new T.ConeGeometry(.22, .56, 28), ungu, [0, 2.3, 0], diG); const jari = lengkung(1.12, -1.22, .06, genggam);

  /* ---------- jajargenjang dan tanda siku ---------- */
  const luas = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({color: W.r, transparent: true, opacity: .26, side: T.DoubleSide, depthWrite: false})); luas.renderOrder = 3; dunia.add(luas); const tepi = new T.LineSegments(new T.BufferGeometry(), new T.LineDashedMaterial({color: 0x4b2a9c, dashSize: .2, gapSize: .13})); dunia.add(tepi); const siku = new T.Group(); dunia.add(siku); const tinta = bahan(W.tinta);

  /* ---------- keadaan ---------- */
  const X = {q: 60, a: 2, b: 3, urut: 'AB'}, sekarang = {t: 0, balik: 0}, tuju = {t: 0, balik: 0}, La = S.label('A', () => ke(X.a + .42, 0)), Lb = S.label('B', () => ke((X.b + .42) * Math.cos(X.q * der), (X.b + .42) * Math.sin(X.q * der))), Lr = S.label('', () => V(0, sekarang.t * KECIL + (tuju.t < 0 ? -.45 : .45), 0)); [[La, W.a], [Lb, W.b], [Lr, W.r]].forEach(([l, w]) => { l.el.style.borderLeft = `5px solid #${w.toString(16).padStart(6, '0')}`; });
  const letak = () => { pr(V(0, 0, 0), V(0, sekarang.t * KECIL, 0)); genggam.rotation.z = sekarang.balik * Math.PI; };
  const bergerak = dt => { const k = 1 - Math.exp(-dt * 7); sekarang.t += (tuju.t - sekarang.t) * k; sekarang.balik += (tuju.balik - sekarang.balik) * k; const usai = Math.abs(tuju.t - sekarang.t) < .01 && Math.abs(tuju.balik - sekarang.balik) < .004; if(usai) Object.assign(sekarang, tuju); letak(); if(usai) return false; };
  const kartu = S.tambah('<section aria-live="polite"><h2></h2><div class="kabar" style="margin-top:8px;line-height:1.7"></div></section>'); let tunda = 0;
  function segar(langsung){
    const {q, a, b, urut} = X, selisih = q > 180 ? q - 360 : q, apit = Math.abs(selisih), nilai = +(a * b * Math.sin(apit * der)).toFixed(6), nol = nilai < 1e-6, ab = urut === 'AB', arah = Math.sign(selisih) * (ab ? 1 : -1), hasil = nol ? 0 : nilai * arah, A = ke(a, 0, .05), B = ke(b * Math.cos(q * der), b * Math.sin(q * der), .05), bulat = Math.abs(nilai - +nilai.toFixed(1)) < 1e-6, n = tulis(+nilai.toFixed(1), Number.isInteger(+nilai.toFixed(1)) ? 0 : 1), nama = ab ? 'A × B' : 'B × A';
    pa(V(0, .05, 0), A); pb(V(0, .05, 0), B); luas.visible = tepi.visible = siku.visible = !nol; tangan.visible = !nol; const O = V(0, .03, 0), C = A.clone().add(B).setY(.03), a0 = A.clone().setY(.03), b0 = B.clone().setY(.03); luas.geometry.setFromPoints([O, a0, C, O, C, b0]); tepi.geometry.setFromPoints([a0, C, b0, C]); tepi.computeLineDistances();
    // lengkung di meja dimulai dari vektor pertama dan memakai sudut yang lebih kecil
    putaran(90 + (ab ? 0 : selisih), nol ? 90 + (ab ? 0 : selisih) : 90 + (ab ? selisih : 0), ab ? W.a : W.b, ab ? W.b : W.a); jari(262, 262 + 200, ab ? W.a : W.b, ab ? W.b : W.a);
    siku.children.slice().forEach(x => { siku.remove(x); x.geometry.dispose(); }); if(!nol) for(const u of [A, B]){ const d = u.clone().setY(0).normalize().multiplyScalar(.34), t = V(0, .34 * arah, 0), k = d.clone().add(t); batang(d, k, .018, tinta, siku, {bayang: false}); batang(t, k, .018, tinta, siku, {bayang: false}); }
    tuju.t = hasil; tuju.balik = nol ? sekarang.balik : arah < 0 ? 1 : 0; Lr.teks(nol ? `${nama} = 0` : `${nama} = ${n}`);
    kartu.querySelector('h2').textContent = `Besar ${nama} ${bulat ? '=' : '≈'} ${n}`; const putar = arah > 0 ? 'berlawanan jarum jam' : 'searah jarum jam';
    const uraian = nol ? 'Keduanya sejajar. Tidak ada jajargenjang, jadi hasil kalinya nol dan tidak punya arah.' : `Luas jajargenjangnya juga ${n} petak. Dari ${ab ? 'A ke B' : 'B ke A'} putarannya ${putar}, jadi panahnya <b>${arah > 0 ? 'ke atas' : 'ke bawah'}</b>.`;
    kartu.querySelector('.kabar').innerHTML = `${ab ? a : b} × ${ab ? b : a} × sin ${apit}° ${bulat ? '=' : '≈'} ${n}<br>${uraian}`; kv.setAttribute('aria-label', `Vektor A sepanjang ${a} dan B sepanjang ${b} dengan sudut apit ${apit} derajat. ${nama} besarnya ${n}. ${uraian.replace(/<[^>]+>/g, '')}`);
    S.gerak.delete(bergerak); if(langsung || S.tenang){ Object.assign(sekarang, tuju); letak(); } else S.gerak.add(bergerak);
    clearTimeout(tunda); tunda = setTimeout(() => { if(nol) Lab.misi('nol'); if(nilai === 9) Lab.misi('besar'); if(!ab && !nol) Lab.misi('balik'); }, 500); S.minta();
  }
  const G = [['q', 'Sudut dari A ke B', 0, 360, 15, v => v + '°'], ['a', 'Panjang A', 1, 3, 1, v => v], ['b', 'Panjang B', 1, 3, 1, v => v]].map(([k, nama, min, max, step, t]) => S.geser({nama, min, max, step, nilai: X[k], tulis: t, ubah: v => { X[k] = v; segar(); }})), U = S.segmen({nama: 'Urutan', pilihan: [['AB', 'A × B'], ['BA', 'B × A']], nilai: 'AB', ubah: v => { X.urut = v; segar(); }});
  const pandang = () => { const j = 15.8 * Math.max(1, 1.24 / kamera.aspect); return [1.3 + j * .24, .1 + j * .47, j * .85]; }; Object.assign(kontrol, {minDistance: 6, maxDistance: 46, maxPolarAngle: 2.2}); kamera.position.set(...pandang()); kontrol.target.set(1.3, .1, 0); segar(true);
  S.ulang(() => { [60, 2, 3].forEach((v, i) => G[i].set(v)); U.set('AB'); S.terbang(pandang(), [1.3, .1, 0], 600); });
});
