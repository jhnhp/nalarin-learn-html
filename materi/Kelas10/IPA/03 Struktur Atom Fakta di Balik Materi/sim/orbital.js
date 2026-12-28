/* Awan elektron hidrogen. Tiap titik satu kemungkinan letak elektron, diundi dari peluang |psi|² yang sebenarnya.
   Satuan panjangnya jari-jari Bohr (0,053 nm). Awan 1s, 2s, 2p, dan 3d memakai satuan yang sama; yang berubah hanya jarak kameranya. Dua warna pada 2p dan 3d hanya membedakan balonnya. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, N = 26000;
  dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#141d44'); g.addColorStop(1, '#070b1e'); x.fillStyle = g; x.fillRect(0, 0, w, h); }); dunia.add(new T.AmbientLight(0xffffff, 1));
  let benih = 7; const acak = () => { benih = (benih * 16807) % 2147483647; return benih / 2147483647; };

  /* ---------- peluang tiap orbital: radial(r) sudah dikali r², sudut(x, y, z) untuk arah satuan ---------- */
  const ORB = {
    s1: {nama: '1s', kulit: 1, max: 9, radial: r => r * r * Math.exp(-2 * r), sudut: () => 1, puncak: 1, uraian: 'Bulat. Elektronnya paling sering berada di sekitar inti.'},
    s2: {nama: '2s', kulit: 2, max: 19, radial: r => r * r * (2 - r) ** 2 * Math.exp(-r), sudut: () => 1, puncak: 1, uraian: 'Bulat juga, tetapi lebih besar. Ada kulit kosong di dalamnya, tempat elektron tidak pernah ditemukan.'},
    px: {nama: '2p, arah x', kulit: 2, max: 18, radial: r => r ** 4 * Math.exp(-r), sudut: (x, y, z) => z * z, puncak: 1, uraian: 'Dua balon di sisi yang berlawanan. Di bidang tengahnya elektron tidak pernah ditemukan.'},
    py: {nama: '2p, arah y', kulit: 2, max: 18, radial: r => r ** 4 * Math.exp(-r), sudut: (x, y, z) => x * x, puncak: 1, uraian: 'Bentuknya sama dengan 2p yang lain, hanya arahnya berbeda.'},
    pz: {nama: '2p, arah z', kulit: 2, max: 18, radial: r => r ** 4 * Math.exp(-r), sudut: (x, y, z) => y * y, puncak: 1, uraian: 'Bentuknya sama dengan 2p yang lain, hanya arahnya berbeda.'},
    d: {nama: '3d', kulit: 3, max: 32, radial: r => r ** 6 * Math.exp(-2 * r / 3), sudut: (x, y, z) => 4 * x * x * z * z, puncak: 1, uraian: 'Empat balon yang saling menyilang. Ada lima orbital 3d, dan ini salah satunya.'},
  };
  const titik = o => {   // undian tolak-terima untuk jarak, lalu untuk arah
    if(o.pos) return o.pos; let puncak = 0; for(let r = 0; r <= o.max; r += .02) puncak = Math.max(puncak, o.radial(r)); const p = new Float32Array(N * 3);
    for(let i = 0; i < N; i++){ let r, x, y, z; do r = acak() * o.max; while(acak() * puncak > o.radial(r)); do{ y = 2 * acak() - 1; const a = 2 * Math.PI * acak(), q = Math.sqrt(1 - y * y); x = q * Math.cos(a); z = q * Math.sin(a); }while(acak() > o.sudut(x, y, z)); p.set([r * x, r * y, r * z], 3 * i); }
    return o.pos = p;
  };

  /* ---------- benda ---------- */
  const bulat = S.kanvas(64, 64, x => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.5, 'rgba(255,255,255,.75)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); });
  const geo = new T.BufferGeometry(), awan = new T.Points(geo, new T.PointsMaterial({size: .22, map: bulat, vertexColors: true, transparent: true, opacity: .62, depthWrite: false, blending: T.AdditiveBlending})); awan.frustumCulled = false; dunia.add(awan);
  const inti = new T.Mesh(new T.SphereGeometry(.22, 32, 24), new T.MeshBasicMaterial({color: 0xff6a4a})); dunia.add(inti);
  const sumbu = new T.Group(); for(const [a, w] of [[[0, 0, 1], 0xff8a7a], [[1, 0, 0], 0x7ae0a0], [[0, 1, 0], 0x8ab4ff]]) sumbu.add(new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(...a).multiplyScalar(-15), new T.Vector3(...a).multiplyScalar(15)]), new T.LineBasicMaterial({color: w, transparent: true, opacity: .45}))); dunia.add(sumbu);
  ['x', 'y', 'z'].forEach((t, i) => S.label(t, [[0, 0, 15.5], [15.5, 0, 0], [0, 15.5, 0]][i])); S.label('inti', [0, 0, 0], {dy: 18});

  const JARAK = {s1: 17, s2: 34, px: 34, py: 34, pz: 34, d: 50};   // jarak kamera; garis sumbunya tetap sepanjang 15 satuan sebagai pembanding
  const X = {k: 's1', belah: false, banyak: 60}, lihat = new Set(), kartu = S.tambah('<section aria-live="polite"><h2></h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div></section>'); let tunda = 0;
  function segar(){
    const o = ORB[X.k], p = titik(o), n = Math.round(N * (X.banyak / 100) ** 2), pos = [], w = [], c = new T.Color(); for(let i = 0; i < n; i++){ const x = p[3 * i], y = p[3 * i + 1], z = p[3 * i + 2]; if(X.belah && z > 0) continue; pos.push(x, y, z); const balon = {px: z, py: x, pz: y, d: x * z}[X.k]; c.setHSL(balon === undefined ? .58 : balon > 0 ? .5 : .07, .9, .54); w.push(c.r, c.g, c.b); }
    geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setAttribute('color', new T.Float32BufferAttribute(w, 3)); awan.material.size = {s1: .12, d: .42}[X.k] || .3;
    kartu.querySelector('h2').textContent = 'Orbital ' + o.nama; kartu.querySelector('.kabar').innerHTML = `${o.uraian}<br><b>Kulit ke-${o.kulit}</b> · ${n.toLocaleString('id-ID')} titik${X.belah ? ', separuh depannya disembunyikan' : ''}`; kv.setAttribute('aria-label', `Awan elektron orbital ${o.nama}, ${n} titik`);
    clearTimeout(tunda); tunda = setTimeout(() => { if(X.k[0] === 'p') lihat.add(X.k); if(lihat.size === 3) Lab.misi('tiga'); if(X.k === 's2' && X.belah) Lab.misi('kosong'); if(X.banyak >= 95) Lab.misi('penuh'); }, 450);
  }
  const pilih = S.segmen({nama: 'Pilih orbital', pilihan: Object.entries(ORB).map(([k, o]) => [k, o.nama.replace(', arah', '')]), nilai: 's1', ubah: k => { X.k = k; segar(); pandang(700); }}), banyak = S.geser({nama: 'Banyak pengamatan', min: 5, max: 100, step: 1, nilai: 60, tulis: v => Math.round(N * (v / 100) ** 2).toLocaleString('id-ID') + ' titik', ubah: v => { X.banyak = v; segar(); }}), belah = S.centang({nama: 'Belah awannya', nilai: false, ubah: v => { X.belah = v; segar(); }});
  const pandang = ms => { const j = JARAK[X.k] * Math.max(1, 1.1 / kamera.aspect); S.terbang([j * .62, j * .4, j * .67], [0, 0, 0], ms); }; Object.assign(kontrol, {minDistance: 6, maxDistance: 90}); { const j = JARAK.s1 * Math.max(1, 1.1 / kamera.aspect); kamera.position.set(j * .62, j * .4, j * .67); kontrol.target.set(0, 0, 0); } segar();
  S.ulang(() => { belah.set(false); banyak.set(60); pilih.set('s1'); });
});
