/* Awan elektron hidrogen untuk lima jenis orbital. Tiap titik satu kemungkinan letak elektron, diundi dari peluang |psi|² yang sebenarnya.
   Satuan panjangnya jari-jari Bohr (52,9 pm). Bola pengukur dipakai untuk mencari batas orbital, yaitu bola yang memuat 90% titik.
   Dua warna pada orbital p dan d hanya membedakan tanda gelombangnya. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, N = 24000, PM = 52.9;
  dunia.background = S.kanvas(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#141d44'); g.addColorStop(1, '#070b1e'); x.fillStyle = g; x.fillRect(0, 0, w, h); }); dunia.add(new T.AmbientLight(0xffffff, 1));
  let benih = 11; const acak = () => { benih = (benih * 16807) % 2147483647; return benih / 2147483647; };

  /* ---------- peluang tiap orbital hidrogen: radial(r) sudah dikali r². Sumbu kimia (x, y, z) = (z, x, y) di layar ---------- */
  const JENIS = {
    s1: {nama: '1s', max: 8, radial: r => r * r * Math.exp(-2 * r), kosong: 0, uraian: 'Bulat, dan paling rapat ke inti.'},
    s2: {nama: '2s', max: 17, radial: r => r * r * (2 - r) ** 2 * Math.exp(-r), kosong: 1, uraian: 'Bulat juga, tetapi lebih besar daripada 1s.'},
    s3: {nama: '3s', max: 30, radial: r => r * r * (27 - 18 * r + 2 * r * r) ** 2 * Math.exp(-2 * r / 3), kosong: 2, uraian: 'Bulat juga, dan paling besar di antara ketiga orbital s.'},
    p2: {nama: '2p', max: 17, radial: r => r ** 4 * Math.exp(-r), kosong: 0, uraian: 'Dua balon di sisi yang berlawanan. Ada tiga arah.'},
    d3: {nama: '3d', max: 30, radial: r => r ** 6 * Math.exp(-2 * r / 3), kosong: 0, uraian: 'Ada lima bentuk. Empat di antaranya berdaun empat.'},
  };
  // gelombang arah tiap orbital, dinormalkan supaya terbesarnya 1
  const ARAH = {
    s1: [['', () => 1]], s2: [['', () => 1]], s3: [['', () => 1]],
    p2: [['px', (x, y, z) => x], ['py', (x, y, z) => y], ['pz', (x, y, z) => z]],
    d3: [['dxy', (x, y) => 2 * x * y], ['dxz', (x, y, z) => 2 * x * z], ['dyz', (x, y, z) => 2 * y * z], ['dx²−y²', (x, y) => x * x - y * y], ['dz²', (x, y, z) => (3 * z * z - 1) / 2]],
  };
  const simpan = {}, radial = o => { if(o.kum) return; let p = 0, j = 0; o.kum = [0]; for(let r = 0; r <= o.max; r += .01){ const v = o.radial(r); p = Math.max(p, v); j += v; o.kum.push(j); } o.puncak = p; o.kum = o.kum.map(v => v / j); o.sembilan = o.kum.findIndex(v => v >= .9) * .01; };
  const dalam = (o, r) => o.kum[Math.min(o.kum.length - 1, Math.round(r / .01))];
  function titik(k, a){   // undian tolak-terima untuk jarak, lalu untuk arah
    const kunci = k + a; if(simpan[kunci]) return simpan[kunci]; const o = JENIS[k], f = ARAH[k][a][1], p = new Float32Array(N * 3), w = new Int8Array(N); radial(o);
    for(let i = 0; i < N; i++){ let r, x, y, z, g; do r = acak() * o.max; while(acak() * o.puncak > o.radial(r)); do{ z = 2 * acak() - 1; const t = 2 * Math.PI * acak(), q = Math.sqrt(1 - z * z); x = q * Math.cos(t); y = q * Math.sin(t); g = f(x, y, z); }while(acak() > g * g); p.set([r * y, r * z, r * x], 3 * i); w[i] = g < 0 ? -1 : 1; }
    return simpan[kunci] = {p, w};
  }

  /* ---------- benda ---------- */
  const bulat = S.kanvas(64, 64, x => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.5, 'rgba(255,255,255,.75)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); });
  const geo = new T.BufferGeometry(), awan = new T.Points(geo, new T.PointsMaterial({size: .2, map: bulat, vertexColors: true, transparent: true, opacity: .74, depthWrite: false, blending: T.AdditiveBlending})); awan.frustumCulled = false; dunia.add(awan);
  const inti = new T.Mesh(new T.SphereGeometry(.2, 32, 24), new T.MeshBasicMaterial({color: 0xff6a4a})); dunia.add(inti);
  const ukur = new T.Group(), kulit = new T.Mesh(new T.SphereGeometry(1, 48, 32), new T.MeshBasicMaterial({color: 0xffc46b, transparent: true, opacity: .10, depthWrite: false, side: T.DoubleSide}));
  const lingkar = new T.BufferGeometry().setFromPoints(Array.from({length: 97}, (_, i) => new T.Vector3(Math.cos(i / 48 * Math.PI), 0, Math.sin(i / 48 * Math.PI)))), garisBola = new T.LineBasicMaterial({color: 0xffc46b, transparent: true, opacity: .8}); ukur.add(kulit);
  [[0, 0, 0], [Math.PI / 2, 0, 0], [0, 0, Math.PI / 2]].forEach(r => { const l = new T.Line(lingkar, garisBola); l.rotation.set(...r); ukur.add(l); }); dunia.add(ukur);
  const sumbu = new T.Group(); [[0, 0, 1], [1, 0, 0], [0, 1, 0]].forEach((a, i) => sumbu.add(new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(...a).multiplyScalar(-1), new T.Vector3(...a)]), new T.LineBasicMaterial({color: [0xff8a7a, 0x7ae0a0, 0x8ab4ff][i], transparent: true, opacity: .45})))); dunia.add(sumbu);
  const nama = ['x', 'y', 'z'].map((t, i) => S.label(t, [[0, 0, 1], [1, 0, 0], [0, 1, 0]][i]));

  /* ---------- kartu: keterangan dan grafik peluang terhadap jarak ---------- */
  const X = {k: 's1', a: 0, belah: false, bola: 12}, lihat = new Set(), kartu = S.tambah('<section aria-live="polite"><h2></h2><svg viewBox="0 0 320 118" role="img" style="width:100%;margin-top:6px" aria-label="Grafik peluang menemukan elektron terhadap jarak dari inti"></svg><div class="kabar" style="margin-top:6px;line-height:1.6"></div></section>'); let tunda = 0;
  function segar(){
    const o = JENIS[X.k], A = ARAH[X.k]; if(X.a >= A.length) X.a = 0; const {p, w} = titik(X.k, X.a), r = o.max * X.bola / 100, isi = dalam(o, r), pos = [], c = [], iris = X.belah && X.k[0] === 's';   // orbital s diiris: tiap titik diputar ke satu bidang, jaraknya dari inti tetap
    for(let i = 0; i < N; i++){ const x = p[3 * i], y = p[3 * i + 1], z = p[3 * i + 2]; if(X.belah && !iris && z > 0) continue; const R = Math.hypot(x, y, z), di = R <= r || !X.bola; if(iris) pos.push(R * Math.cos(i * 2.39996), R * Math.sin(i * 2.39996), 0); else pos.push(x, y, z); c.push(...(w[i] > 0 ? [.25, .62, 1] : [1, .55, .2]).map(v => v * (di ? 1 : .6))); }
    geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setAttribute('color', new T.Float32BufferAttribute(c, 3)); awan.material.size = o.max / (iris ? 66 : 52); inti.scale.setScalar(o.max / 14); ukur.scale.setScalar(Math.max(.01, r)); ukur.visible = X.bola > 0; kulit.visible = !X.belah;
    const u = o.max * .6; sumbu.scale.setScalar(u); [[0, 0, u * 1.06], [u * 1.06, 0, 0], [0, u * 1.06, 0]].forEach((q, i) => nama[i].di.set(...q));
    const px = v => 14 + v / o.max * 292, py = v => 92 - v / o.puncak * 78; let d = `M${px(0)} 92`, e = d; for(let v = 0; v <= o.max; v += o.max / 150){ const t = `L${px(v).toFixed(1)} ${py(o.radial(v)).toFixed(1)}`; d += t; if(v <= r) e += t; } e += `L${px(r).toFixed(1)} ${py(o.radial(r)).toFixed(1)}V92Z`;
    kartu.querySelector('h2').textContent = 'Orbital ' + o.nama + (A[X.a][0] ? ', arah ' + A[X.a][0].slice(1) : '');
    kartu.querySelector('svg').innerHTML = `<path d="${e}" style="fill:var(--w-j)" opacity=".35"/><path d="${d}" fill="none" style="stroke:var(--w-d)" stroke-width="2.6"/><path d="M14 92H306" style="stroke:var(--line-2)" stroke-width="1.6"/><path d="M${px(r).toFixed(1)} 14V92" style="stroke:var(--w-j)" stroke-width="2" stroke-dasharray="4 4"/><g font-size="13" font-weight="600" style="fill:var(--muted)"><text x="14" y="110">inti</text><text x="306" y="110" text-anchor="end">jarak dari inti</text></g>`;
    const persen = Math.round(isi * 100); kartu.querySelector('.kabar').innerHTML = `${iris ? (o.kosong ? `Cincin gelap di irisannya adalah lapisan kosong. Ada <b>${o.kosong}</b>.` : 'Irisannya tidak punya lapisan kosong.') : o.uraian}<br>Di dalam bola berjari-jari <b>${Math.round(r * PM).toLocaleString('id-ID')}\u00a0pm</b> ada <b>${persen}%</b> titik.${Math.abs(isi - .9) < .012 ? ' Inilah batas orbitalnya.' : ''}`; kv.setAttribute('aria-label', `Awan elektron orbital ${o.nama}`);
    clearTimeout(tunda); tunda = setTimeout(() => { if(X.k === 's1' && Math.abs(isi - .9) < .012) Lab.misi('batas'); if(X.k === 's3' && X.belah) Lab.misi('kosong'); if(X.k === 'd3') lihat.add(X.a); if(lihat.size === 5) Lab.misi('lima'); }, 450);
  }
  const jarak = () => JENIS[X.k].max * 2.05 * Math.max(1, 1.1 / kamera.aspect), pandang = ms => { const j = jarak(); S.terbang(X.belah ? [j * .16, j * .2, j * .966] : [j * .62, j * .42, j * .66], [0, 0, 0], ms); };
  const pilih = S.segmen({nama: 'Pilih orbital', pilihan: Object.entries(JENIS).map(([k, o]) => [k, o.nama]), nilai: 's1', ubah: k => { X.k = k; X.a = 0; setel(); segar(); pandang(700); }});
  const arah = S.geser({nama: 'Arah (m)', min: 0, max: 2, step: 1, nilai: 0, tulis: v => ARAH[X.k][Math.min(v, ARAH[X.k].length - 1)][0] || 'hanya satu', ubah: v => { X.a = v; segar(); }});
  const bola = S.geser({nama: 'Bola pengukur', min: 0, max: 100, step: 1, nilai: 12, tulis: v => Math.round(JENIS[X.k].max * v / 100 * PM).toLocaleString('id-ID') + ' pm', ubah: v => { X.bola = v; segar(); }}), belah = S.centang({nama: 'Belah awannya', nilai: false, ubah: v => { X.belah = v; segar(); pandang(700); }});   // saat dibelah, kamera menghadap irisannya
  // orbital s hanya punya satu arah, jadi penggesernya disembunyikan
  function setel(){ const n = ARAH[X.k].length, i = arah.i || arah.el.querySelector('input'); i.max = n - 1; arah.set(0, true); arah.el.style.display = n > 1 ? '' : 'none'; }
  Object.assign(kontrol, {minDistance: 5, maxDistance: 110}); setel(); { const j = jarak(); kamera.position.set(j * .62, j * .42, j * .66); kontrol.target.set(0, 0, 0); } segar();
  S.ulang(() => { belah.set(false); bola.set(12); pilih.set('s1'); });
});
