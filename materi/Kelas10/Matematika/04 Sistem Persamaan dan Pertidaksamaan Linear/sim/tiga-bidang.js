/* Tiga bidang datar di dalam kubus kaca, masing-masing satu persamaan linear dengan x, y, dan z.
   Bidang biru x + y + z = 3 dan bidang hijau x − y + z = 1 tetap. Bidang jingga bisa diganti arahnya dan digeser. Kubusnya dari −4 sampai 4. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, B = 4, ke = ([x, y, z]) => new T.Vector3(x, z, -y);   // sumbu z matematika mengarah ke atas
  dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#eaf0fb'); g.addColorStop(1, '#c9d6ea'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  dunia.add(new T.AmbientLight(0xffffff, 1.1)); S.cahaya([6, 12, 8], 1.4, 12);

  /* ---------- kubus dan sumbu ---------- */
  dunia.add(new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(2 * B, 2 * B, 2 * B)), new T.LineBasicMaterial({color: 0x7f8fb0})));
  const batang = (a, b, r, m) => { const d = b.clone().sub(a), o = new T.Mesh(new T.CylinderGeometry(r, r, d.length(), 20), m); o.position.copy(a).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); return o; };
  const mSumbu = new T.MeshStandardMaterial({color: 0x3a4766, roughness: .6}); for(const [t, u] of [['x', [1, 0, 0]], ['y', [0, 1, 0]], ['z', [0, 0, 1]]]){ dunia.add(batang(ke(u.map(v => -v * B)), ke(u.map(v => v * (B + .7))), .025, mSumbu)); const k = new T.Mesh(new T.ConeGeometry(.1, .3, 20), mSumbu); k.position.copy(ke(u.map(v => v * (B + .8)))); k.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), ke(u)); dunia.add(k); S.label(t, ke(u.map(v => v * (B + 1.25)))); }

  /* ---------- bidang: persegi besar yang dipotong keenam sisi kubus ---------- */
  const titik = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], silang = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], tambah = (a, b, k = 1) => a.map((v, i) => v + k * b[i]);
  const potongan = (n, c) => {
    const L = titik(n, n), o = n.map(v => v * c / L), u = silang(n, Math.abs(n[0]) > .5 ? [0, 1, 0] : [1, 0, 0]), v = silang(n, u), a = 20 / Math.hypot(...u), b = 20 / Math.hypot(...v); let P = [[1, 1], [-1, 1], [-1, -1], [1, -1]].map(([p, q]) => tambah(tambah(o, u, p * a), v, q * b));
    for(let s = 0; s < 3; s++) for(const t of [1, -1]){ const f = p => t * p[s] - B, H = []; P.forEach((p, i) => { const q = P[(i + 1) % P.length], x = f(p), y = f(q); if(x <= 1e-9) H.push(p); if((x < 0) !== (y < 0) && Math.abs(x - y) > 1e-9) H.push(tambah(p, tambah(q, p, -1), x / (x - y))); }); P = H; }
    return P;
  };
  const bidang = (warna, tepi) => {
    const g = new T.BufferGeometry(), m = new T.Mesh(g, new T.MeshStandardMaterial({color: warna, transparent: true, opacity: .5, side: T.DoubleSide, roughness: .45, depthWrite: false})), l = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({color: tepi})); dunia.add(m, l);
    return (n, c) => { const P = potongan(n, c).map(ke), v = []; for(let i = 1; i < P.length - 1; i++) v.push(...P[0].toArray(), ...P[i].toArray(), ...P[i + 1].toArray()); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); l.geometry.setFromPoints(P); m.visible = l.visible = P.length > 2; };
  };
  const biru = bidang(0x2f62f0, 0x1b3fae), hijau = bidang(0x17a07f, 0x0b6a54), jingga = bidang(0xf09a1f, 0xa8640a); const N1 = [1, 1, 1], N2 = [1, -1, 1]; biru(N1, 3); hijau(N2, 1);
  // garis temu biru dan hijau: y = 1 dan x + z = 2
  const garis = batang(ke([-2, 1, 4]), ke([4, 1, -2]), .05, new T.MeshStandardMaterial({color: 0x23304f, roughness: .4})); dunia.add(garis);
  const tebal = batang(ke([-2, 1, 4]), ke([4, 1, -2]), .1, new T.MeshStandardMaterial({color: 0xd9302c, roughness: .35})); dunia.add(tebal); const bola = new T.Mesh(new T.SphereGeometry(.2, 32, 24), new T.MeshStandardMaterial({color: 0xd9302c, roughness: .25})); dunia.add(bola); const L = S.label('', [0, 0, 0], {dy: -26});

  /* ---------- keadaan ---------- */
  const ARAH = {miring: {n: [1, 1, -1], t: 'x + y − z'}, garis: {n: [1, 0, 1], t: 'x + z'}, sejajar: {n: [1, 1, 1], t: 'x + y + z'}}, X = {k: 'miring', d: -2}, fmt = v => String(v).replace('.', ',').replace('-', '−');
  const kartu = S.tambah('<section aria-live="polite"><h2></h2><div class="kabar" style="margin-top:8px;line-height:1.7"></div></section>'); let tunda = 0;
  function segar(){
    const {n, t} = ARAH[X.k], d = X.d; jingga(n, d); let judul, uraian, hasil;
    if(X.k === 'miring'){ const z = (3 - d) / 2, x = 2 - z; hasil = 'titik'; bola.position.copy(ke([x, 1, z])); judul = 'Satu titik temu'; uraian = `Ketiganya bertemu di (${fmt(x)}, 1, ${fmt(z)}). Itulah satu-satunya penyelesaian.`; L.di.copy(bola.position); L.teks(`(${fmt(x)}, 1, ${fmt(z)})`); }
    else if(X.k === 'garis'){ hasil = d === 2 ? 'garis' : 'kosong'; judul = d === 2 ? 'Satu garis temu' : 'Tidak ada titik temu'; uraian = d === 2 ? 'Bidang jingga memuat garis temu dua bidang lain. Semua titik di garis merah adalah penyelesaian.' : 'Setiap dua bidang bertemu di satu garis, tetapi ketiga garisnya sejajar.'; }
    else{ hasil = d === 3 ? 'garis' : 'kosong'; judul = d === 3 ? 'Satu garis temu' : 'Tidak ada titik temu'; uraian = d === 3 ? 'Bidang jingga berimpit dengan bidang biru, jadi yang tersisa hanya dua bidang.' : 'Bidang jingga sejajar dengan bidang biru, jadi keduanya tidak pernah bertemu.'; }
    bola.visible = L.tampil = hasil === 'titik'; tebal.visible = hasil === 'garis';
    kartu.querySelector('h2').textContent = judul; kartu.querySelector('.kabar').innerHTML = `Biru: x + y + z = 3<br>Hijau: x − y + z = 1<br><b>Jingga: ${t} = ${fmt(d)}</b><br>${uraian}`; kv.setAttribute('aria-label', `Tiga bidang di dalam kubus. ${judul}. ${uraian}`);
    clearTimeout(tunda); tunda = setTimeout(() => { if(X.k === 'miring' && d === 1) Lab.misi('titik'); if(hasil === 'garis') Lab.misi('garis'); if(hasil === 'kosong') Lab.misi('kosong'); }, 450); S.minta();
  }
  const arah = S.segmen({nama: 'Arah bidang jingga', pilihan: [['miring', 'Melintang'], ['garis', 'Searah garis temu'], ['sejajar', 'Sejajar bidang biru']], nilai: 'miring', ubah: k => { X.k = k; segar(); }}), geser = S.geser({nama: 'Geser bidang jingga', min: -4, max: 6, step: .5, nilai: -2, tulis: v => fmt(v), ubah: v => { X.d = v; segar(); }});
  const pandang = () => { const j = 19 * Math.max(1, 1.2 / kamera.aspect); return [j * .88, j * .38, j * -.3]; }; Object.assign(kontrol, {minDistance: 8, maxDistance: 45}); kamera.position.set(...pandang()); kontrol.target.set(0, 0, 0); segar();
  S.ulang(() => { arah.set('miring'); geser.set(-2); S.terbang(pandang(), [0, 0, 0], 600); });
});
