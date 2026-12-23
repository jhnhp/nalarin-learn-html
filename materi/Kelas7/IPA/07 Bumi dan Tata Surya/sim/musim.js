/* Musim: Bumi mengelilingi Matahari sambil porosnya tetap menunjuk ke arah yang sama. Letak dan lama siang dihitung dari tanggalnya;
   pembiasan udara diabaikan, jadi siang di hari ekuinoks tepat 12 jam. Ukuran dan jaraknya tidak menurut perbandingan asli. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, {langit} = await import('./langit.js'), L = await langit(S), {RAD} = L, {tulis} = Alat, Y = new T.Vector3(0, 1, 0), R = 7, r = .95;
  const KOTA = [['Sapporo', 43.1, 141.4, '#ff9f7a'], ['Jakarta', -6.2, 106.8, '#58d68d'], ['Queenstown', -45, 168.7, '#8fb4ff']], BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
  const X = {hari: 100, miring: 23.4, dekat: false, putar: false};

  /* ---------- letak Matahari menurut tanggal, tahun 2027 ---------- */
  function hitung(n){   // n = 0 untuk 1 Januari
    const d = 9862 + n, g = (357.528 + .9856003 * d) * RAD, bujur = (280.46 + .9856474 * d + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) % 360, jarak = 1.00014 - .01671 * Math.cos(g) - .00014 * Math.cos(2 * g), deklinasi = Math.asin(Math.sin(X.miring * RAD) * Math.sin(bujur * RAD)) / RAD;
    return {bujur, deklinasi, jarak: jarak * 149.5979}; }
  const siang = (l, d) => { const c = -Math.tan(l * RAD) * Math.tan(d * RAD); return c >= 1 ? 0 : c <= -1 ? 24 : Math.acos(c) / RAD * 2 / 15; }, tanggal = n => { const t = new Date(Date.UTC(2027, 0, 1 + n)); return `${t.getUTCDate()} ${BULAN[t.getUTCMonth()]}`; };

  /* ---------- Matahari, orbit, dan Bumi ---------- */
  dunia.add(L.matahari(1.15), L.bintang(1700, 180)); const di = b => new T.Vector3(R * Math.cos(b * RAD), 0, -R * Math.sin(b * RAD));   // b: bujur Bumi dilihat dari Matahari
  const orbit = new T.Group(), bulanan = []; dunia.add(orbit); orbit.add(L.jalur(Array.from({length: 180}, (_, i) => di(i * 2)), 0x6f86d6, .022, {tutup: true, pekat: .75}));
  for(let b = 0; b < 12; b++){ const q = new T.Mesh(new T.SphereGeometry(.075, 16, 12), new T.MeshBasicMaterial({color: 0xb9c6ff, toneMapped: false})), n = Math.round((Date.UTC(2027, b, 1) - Date.UTC(2027, 0, 1)) / 864e5); q.position.copy(di(hitung(n).bujur + 180)); orbit.add(q); if(b % 3 === 2){ const p = di(hitung(n + 20).bujur + 180).multiplyScalar(1.2); bulanan.push(S.label(BULAN[b], p, {dy: 0})); } }
  const poros = new T.Group(), bumi = L.bumi(r); poros.add(bumi); dunia.add(poros); { const m = new T.MeshBasicMaterial({color: 0xffffff, toneMapped: false}), b = new T.Mesh(new T.CylinderGeometry(.016, .016, r * 2.9, 12), m), u = new T.Mesh(new T.ConeGeometry(.06, .17, 18), m); u.position.y = r * 1.45 + .06; poros.add(b, u); }
  // lingkaran lintang tiap kota: bagian siangnya terang, bagian malamnya redup
  const gelang = (l, warna, tebal) => { const m = L.garisLintang(l, warna, tebal, r * 1.012); m.material = new T.ShaderMaterial({uniforms: {surya: L.surya, w: {value: new T.Color(warna)}}, vertexShader: 'varying vec3 a; void main(){ a = mat3(modelMatrix) * normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'uniform vec3 surya, w; varying vec3 a; void main(){ gl_FragColor = vec4(w * mix(.28, 1.15, smoothstep(-.012, .012, dot(normalize(a), surya))), 1.);\n#include <colorspace_fragment>\n}'}); return m; };
  KOTA.forEach(k => { bumi.add(gelang(k[1], k[3], .012)); const p = L.paku(k[1], k[2], k[3], 1.1); p.position.multiplyScalar(r); bumi.add(p); });
  const panah = L.panahCahaya([-.75, -.25, .25, .75].map(y => new T.Vector3(1.9, y, 0)), new T.Vector3(-1, 0, 0), .6, .016), sinar = new T.Group(); sinar.add(panah); dunia.add(sinar);
  const v = new T.Vector3(), label = KOTA.map((k, i) => S.label(k[0], () => bumi.localToWorld(v.copy(L.titik(k[1], k[2], r * 1.12))), {dy: [-22, 22, 22][i], dx: [0, -28, 34][i], tampil: false})), lU = S.label('Kutub utara', () => poros.localToWorld(v.set(0, r * 1.27, 0)), {dx: 58, tampil: false}), lM = S.label('Matahari', [0, -1.15, 0], {dy: 14}), lB = S.label('Bumi', () => v.copy(poros.position).setY(-r), {dy: 14});

  /* ---------- tiga jendela: tinggi Matahari tengah hari, keadaan tanahnya, dan lama siangnya ---------- */
  const jendela = S.el('<div style="position:absolute;left:8px;right:8px;bottom:10px;display:flex;gap:8px;justify-content:center;z-index:3;pointer-events:none"></div>'); S.panggung.append(jendela); Object.assign(S.panggung.querySelector('.petunjuk3d').style, {bottom: 'auto', top: '12px'});
  const kaca = KOTA.map(k => { const e = S.el(`<div style="width:clamp(110px,18%,158px);border-radius:12px;overflow:hidden;border:2px solid ${k[3]};background:#0b1230;color:#fff;text-align:center;font-size:13px;line-height:1.3"><svg viewBox="0 0 100 62" style="display:block;width:100%"></svg><div style="padding:3px 2px 5px"><b style="font-weight:700">${k[0]}</b><br><span></span></div></div>`); jendela.append(e); return {svg: e.querySelector('svg'), kata: e.querySelector('span')}; });
  const MUSIM = ['musim dingin', 'musim semi', 'musim panas', 'musim gugur', 'daerah tropis'], LEMBAR = new URL('../gambar/pohon-musim.webp', location.href).href, campur = (a, b, t) => `rgb(${a.map((x, i) => Math.round(x + (b[i] - x) * t)).join()})`;
  function pemandangan(i, lama, tinggi){   // musim menurut bulannya, seperti yang dipakai di Jepang dan Selandia Baru
    const bulan = Math.min(11, Math.floor(X.hari / 30.42)), musim = i === 1 ? 4 : X.miring < 12 ? 1 : (Math.floor((bulan + 1) % 12 / 3) + (i === 2 ? 2 : 0)) % 4, cerah = Math.min(1, Math.max(0, (tinggi - 18) / 45)), y = 42 - 36 * Math.sin(tinggi * RAD), l = lama / 24 * 92;
    kaca[i].svg.innerHTML = `<defs><linearGradient id="lm${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${campur([128, 156, 192], [58, 144, 234], cerah)}"/><stop offset=".7" stop-color="${campur([222, 229, 240], [200, 230, 251], cerah)}"/></linearGradient></defs><rect width="100" height="62" fill="url(#lm${i})"/><path d="M${50 - l / 2} 42Q50 ${(42 - 72 * Math.sin(tinggi * RAD)).toFixed(1)} ${50 + l / 2} 42" fill="none" stroke="#fff" stroke-width="1.4" stroke-dasharray="3 3"/><circle cx="50" cy="${y.toFixed(1)}" r="9.5" fill="#ffd34d" opacity=".35"/><circle cx="50" cy="${y.toFixed(1)}" r="5.4" fill="#fff2a8" stroke="#ffcf4a"/><svg width="100" height="62" viewBox="${musim * 100} 0 100 62"><image href="${LEMBAR}" width="500" height="62"/></svg>`;
    kaca[i].kata.innerHTML = `${i === 1 || X.miring >= 12 ? MUSIM[musim] : 'tanpa musim'}<br>siang ${tulis(lama, 1)} jam`;
  }

  /* ---------- keadaan ---------- */
  const info = S.tambah('<section aria-live="polite"><h2>Sekarang</h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div></section>', S.catatan).querySelector('.kabar'); let lama = null, tunda = 0; const lewat = new Set();
  function segar(){
    const h = hitung(X.hari), b = h.bujur + 180, P = di(b); if(X.dekat && lama !== null){ kamera.position.applyAxisAngle(Y, (b - lama) * RAD); kontrol.target.applyAxisAngle(Y, (b - lama) * RAD); } lama = b;
    poros.position.copy(P); poros.quaternion.setFromUnitVectors(Y, new T.Vector3(0, Math.cos(X.miring * RAD), -Math.sin(X.miring * RAD))); bumi.rotation.y = (b - 90 - 142) * RAD; L.surya.value.copy(P).multiplyScalar(-1).normalize(); sinar.position.copy(P); sinar.rotation.y = (b + 180) * RAD; sinar.visible = X.dekat; label.forEach(l => { l.tampil = X.dekat; }); lU.tampil = X.dekat; orbit.visible = lM.tampil = lB.tampil = !X.dekat; bulanan.forEach(l => { l.tampil = !X.dekat; });
    const K = KOTA.map(k => siang(k[1], h.deklinasi)); KOTA.forEach((k, i) => pemandangan(i, K[i], 90 - Math.abs(k[1] - h.deklinasi)));
    const d = Math.abs(h.deklinasi), condong = d < 1.2 ? 'Kedua belahan Bumi disinari sama banyak.' : h.deklinasi > 0 ? 'Belahan utara condong ke Matahari.' : 'Belahan selatan condong ke Matahari.';
    info.innerHTML = `<b>${tanggal(X.hari)}</b><br>${X.miring ? condong : 'Poros tegak: setiap hari sama saja.'}<br>Matahari tegak lurus di atas ${d < .6 ? 'khatulistiwa' : `lintang ${tulis(d, 1)}° ${h.deklinasi > 0 ? 'utara' : 'selatan'}`}.<br>Jarak ke Matahari ${tulis(h.jarak, 0)} juta km.`; kv.setAttribute('aria-label', `Bumi mengelilingi Matahari. ${info.textContent}`);
    if(!X.miring) lewat.add(Math.floor(X.hari / 30.5)); else lewat.clear();
    clearTimeout(tunda); if(!X.putar) tunda = setTimeout(() => { if(X.miring && K[2] < 8.75){ Lab.misi('pendek'); Lab.buktikan('Juni sampai Agustus belahan selatan membelakangi Matahari. Siangnya pendek dan Mataharinya rendah, padahal waktu itu Bumi justru paling jauh dari Matahari.'); } if(X.miring && K.every(x => Math.abs(x - 12) < .22)) Lab.misi('sama'); if(!X.miring && lewat.size >= 6) Lab.misi('tegak'); }, 450);
  }

  /* ---------- kendali ---------- */
  const gHari = S.geser({nama: 'Tanggal', min: 0, max: 364, step: 1, nilai: X.hari, tulis: tanggal, ubah: n => { X.hari = n; segar(); }}), jalan = dt => { X.hari = (X.hari + dt * 34) % 365; gHari.set(Math.floor(X.hari), true); segar(); };
  const henti = () => { if(!X.putar) return; X.putar = false; S.gerak.delete(jalan); bPutar.textContent = 'Jalankan setahun'; X.hari = Math.floor(X.hari); segar(); }, bPutar = S.tombol('Jalankan setahun', () => { if(X.putar) return henti(); X.putar = true; bPutar.textContent = 'Berhenti'; S.gerak.add(jalan); }); gHari.i.addEventListener('pointerdown', henti);
  const tempat = () => { if(!X.dekat){ const d = Math.max(20.5, 18.2 / (.63 * kamera.aspect)); return [[d * .866, d * .50, 0], [0, -d * .088, 0]]; } const P = poros.position, s = P.clone().multiplyScalar(-1).normalize(), c = Y.clone().cross(s), d = 5.2 * Math.max(1.13, 1.12 / kamera.aspect), g = s.clone().multiplyScalar(.42); return [P.clone().addScaledVector(c, d).add(g).setY(.55).toArray(), P.clone().add(g).setY(-.46).toArray()]; };
  const sKamera = S.segmen({nama: 'Kamera', pilihan: [['jauh', 'Seluruh orbit'], ['dekat', 'Dekat Bumi']], nilai: 'jauh', ubah: n => { henti(); X.dekat = n === 'dekat'; kontrol.minDistance = X.dekat ? 2.4 : 9; segar(); S.terbang(...tempat(), 1100); }});
  const sMiring = S.segmen({nama: 'Poros Bumi', pilihan: [['23.4', 'Miring 23,4°'], ['0', 'Tegak 0°']], nilai: '23.4', ubah: n => { const a = X.miring, b = +n; S.tween(600, q => { X.miring = a + (b - a) * q; segar(); }, () => { X.miring = b; segar(); }); }});
  Object.assign(kontrol, {minDistance: 9, maxDistance: 60}); let pertama = true; S.ubahUkuran.push(() => { if(pertama){ pertama = false; S.terbang(...tempat(), 0); } });
  S.ulang(() => { henti(); X.dekat = false; X.miring = 23.4; sKamera.set('jauh', true); sMiring.set('23.4', true); kontrol.minDistance = 9; gHari.set(100); S.terbang(...tempat(), 800); }); S.keadaan = X; S.kendaliUji = {gHari, sKamera, sMiring}; segar(); S.terbang(...tempat(), 0);
});
