/* Rotasi Bumi: Matahari diam di kanan, Bumi berputar. Tiga kota membawa jamnya masing-masing, dan tiga jendela kecil menunjukkan langitnya.
   Harinya 21 Maret, saat siang dan malam sama panjang; selisih kecil antara jam dan letak Matahari diabaikan. */
Sim(async S => {
  const {T, dunia, kamera, kontrol, kv} = S, {langit} = await import('./langit.js'), L = await langit(S), {RAD} = L;
  const KOTA = [['Jakarta', 'WIB', -6.2, 106.8, 0, '#ffab4a'], ['Makassar', 'WITA', -5.1, 119.4, 1, '#58d68d'], ['Jayapura', 'WIT', -2.5, 140.7, 2, '#c79bff']];
  const bumi = L.bumi(1); dunia.add(bumi, L.bintang());
  [105, 120, 135].forEach((b, i) => bumi.add(L.garisBujur(b, KOTA[i][5], .0045))); KOTA.forEach(k => bumi.add(L.paku(k[2], k[3], k[5])));
  const poros = new T.Mesh(new T.CylinderGeometry(.009, .009, 2.6, 12), new T.MeshBasicMaterial({color: 0xdfe6ff, toneMapped: false})); dunia.add(poros);
  // panah melingkar di atas kutub: arah putarnya
  const putaran = new T.Group(), kuning = new T.MeshBasicMaterial({color: 0xffffff, toneMapped: false}); putaran.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(Array.from({length: 40}, (_, i) => { const a = i / 39 * 4.6; return new T.Vector3(.2 * Math.cos(a), 0, -.2 * Math.sin(a)); })), 80, .010, 8), kuning)); { const u = new T.Mesh(new T.ConeGeometry(.036, .09, 16), kuning), a = 4.6; u.position.set(.2 * Math.cos(a + .12), 0, -.2 * Math.sin(a + .12)); u.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(-Math.sin(a + .12), 0, -Math.cos(a + .12))); putaran.add(u); } putaran.position.y = 1.2; dunia.add(putaran);
  dunia.add(L.panahCahaya([-.8, -.27, .27, .8].map(y => new T.Vector3(1.95, y, 0)), new T.Vector3(-1, 0, 0), .62, .016)); S.label('Cahaya Matahari', [1.95, -.98, 0]); S.label('Kutub utara', [0, 1.38, 0], {dx: 92, dy: 28});
  const v = new T.Vector3(), X = {jam: 8, balik: false, ikut: false, putar: false}, label = KOTA.map((k, i) => S.label(k[0], () => v.copy(L.titik(k[2], k[3], 1.1)).applyEuler(bumi.rotation), [{dx: -30, dy: 24}, {dy: -26}, {dx: 34, dy: 22}][i]));

  /* ---------- tiga jendela: langit di tiap kota, menghadap ke utara, jadi timur ada di kanan ---------- */
  const jendela = S.el('<div style="position:absolute;left:8px;right:8px;bottom:10px;display:flex;gap:8px;justify-content:center;z-index:3;pointer-events:none"></div>'); S.panggung.append(jendela); Object.assign(S.panggung.querySelector('.petunjuk3d').style, {bottom: 'auto', top: '12px'});
  const kaca = KOTA.map(k => { const e = S.el(`<div style="width:clamp(104px,17%,150px);border-radius:12px;overflow:hidden;border:2px solid ${k[5]};background:#0b1230;color:#fff;text-align:center;font-size:13px;line-height:1.3"><svg viewBox="0 0 100 56" style="display:block;width:100%"></svg><div style="padding:3px 2px 5px"><b style="font-weight:700">${k[0]}</b><br><span></span></div></div>`); jendela.append(e); return {svg: e.querySelector('svg'), jam: e.querySelector('span')}; });
  const campur = (a, b, t) => `rgb(${a.map((x, i) => Math.round(x + (b[i] - x) * Math.min(1, Math.max(0, t)))).join()})`, bintik = Array.from({length: 16}, () => `<circle cx="${(L.acak() * 100).toFixed(0)}" cy="${(L.acak() * 40).toFixed(0)}" r=".8" fill="#fff"/>`).join('');
  function langitKota(i, H, tinggi){   // H sudut kota dari arah Matahari; tinggi Matahari dalam derajat
    const siang = (tinggi + 4) / 14, malam = -tinggi / 9, x = 50 - 42 * Math.sin(H * RAD), y = 46 - 40 * Math.cos(H * RAD), senja = Math.max(0, 1 - Math.abs(tinggi) / 11);
    kaca[i].svg.innerHTML = `<defs><linearGradient id="lk${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${campur([12, 20, 58], [70, 150, 232], siang)}"/><stop offset="1" stop-color="${senja > .05 ? campur(tinggi > 0 ? [186, 220, 248] : [22, 32, 78], [255, 158, 84], senja) : campur([22, 32, 78], [186, 220, 248], siang)}"/></linearGradient></defs><rect width="100" height="56" fill="url(#lk${i})"/>${malam > 0 ? `<g opacity="${Math.min(1, malam).toFixed(2)}">${bintik}</g>` : ''}${tinggi > -7 ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="11" fill="#ffd34d" opacity=".25"/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6" fill="${tinggi < 12 ? '#ff9d3c' : '#fff2a8'}"/>` : ''}<path d="M0 46Q18 38 34 45T70 44T100 46V56H0Z" fill="${campur([10, 22, 24], [70, 132, 74], siang)}"/><text x="5" y="54" font-size="12" font-weight="700" fill="#fff">B</text><text x="95" y="54" font-size="12" font-weight="700" fill="#fff" text-anchor="end">T</text>`;
  }

  /* ---------- keadaan ---------- */
  const info = S.tambah('<section aria-live="polite"><h2>Sekarang</h2><div class="kabar" style="margin-top:8px;line-height:1.6"></div></section>', S.catatan).querySelector('.kabar'), pukul = j => { const m = Math.round(((j % 24) + 24) % 24 * 60) % 1440; return String(Math.floor(m / 60)).padStart(2, '0') + '.' + String(m % 60).padStart(2, '0'); };
  const sudut = () => X.balik ? -15 * (X.jam - 12) - 105 : 15 * (X.jam - 19), Y = new T.Vector3(0, 1, 0); let lama = null, tunda = 0;
  function segar(){
    const t = sudut(); if(X.ikut && lama !== null) kamera.position.applyAxisAngle(Y, (t - lama) * RAD); lama = t; bumi.rotation.y = t * RAD; putaran.rotation.y = t * RAD; putaran.scale.z = X.balik ? -1 : 1;
    const K = KOTA.map((k, i) => { const H = ((k[3] + t + 180) % 360 + 360) % 360 - 180, tinggi = Math.asin(Math.cos(k[2] * RAD) * Math.cos(H * RAD)) / RAD, jam = pukul(X.jam + k[4]); langitKota(i, H, tinggi); kaca[i].jam.textContent = `${jam} ${k[1]}`; const muka = v.copy(L.titik(k[2], k[3])).applyEuler(bumi.rotation).dot(kamera.position) > 1.02; label[i].tampil = muka; return {H, tinggi, jam}; });
    const [a, , c] = K, terang = q => q.tinggi > -.8; info.innerHTML = `${K.every(terang) ? 'Ketiga kota sedang siang.' : K.some(terang) ? KOTA.map((k, i) => `${k[0]} ${terang(K[i]) ? 'terang' : 'gelap'}`).join(', ') + '.' : 'Ketiga kota sedang malam.'} Setiap jam, Bumi berputar 15°.${X.balik ? '<br><b>Arah putarnya terbalik,</b> jadi Matahari terbit di barat.' : ''}`;
    kv.setAttribute('aria-label', `Bumi berputar. Pukul ${a.jam} di Jakarta. ${info.textContent}`);
    clearTimeout(tunda); if(!X.putar) tunda = setTimeout(() => { const pagi = q => (X.balik ? q.H > 0 : q.H < 0) && q.tinggi > -2 && q.tinggi < 9; if(!X.balik && pagi(c)) Lab.misi('terbit'); if(!X.balik && c.tinggi < -1.5 && a.tinggi > 1.5 && a.H > 0){ Lab.misi('beda'); Lab.buktikan('Bumi berputar ke timur, jadi Jayapura lebih dulu masuk ke sisi gelap. Jakarta menyusul sekitar dua jam kemudian.'); } if(X.balik && K.some(pagi)) Lab.misi('barat'); }, 450);
  }

  /* ---------- kendali ---------- */
  const gJam = S.geser({nama: 'Jam di Jakarta', min: 0, max: 24, step: .25, nilai: X.jam, tulis: n => pukul(n) + ' WIB', ubah: n => { X.jam = n; segar(); }}), jalan = dt => { X.jam = (X.jam + dt * 1.6) % 24; gJam.set(X.jam, true); segar(); };
  const henti = () => { if(!X.putar) return; X.putar = false; S.gerak.delete(jalan); bPutar.textContent = 'Putar terus'; segar(); }, bPutar = S.tombol('Putar terus', () => { if(X.putar) return henti(); X.putar = true; bPutar.textContent = 'Berhenti'; S.gerak.add(jalan); }); gJam.i.addEventListener('pointerdown', henti);
  const jarak = () => Math.max(1, 1.02 / kamera.aspect), tempat = () => { const j = jarak(); if(!X.ikut) return [[1.05 * j, .85 * j, 5.5 * j], [.28, -.16, 0]]; const p = L.titik(9, 121, 5.2 * j).applyAxisAngle(Y, sudut() * RAD); return [p.toArray(), [0, -.16, 0]]; };
  const sKamera = S.segmen({nama: 'Kamera', pilihan: [['diam', 'Diam di angkasa'], ['ikut', 'Di atas Indonesia']], nilai: 'diam', ubah: n => { X.ikut = n === 'ikut'; S.terbang(...tempat(), 1000); segar(); }});
  const cBalik = S.centang({nama: 'Andaikan Bumi berputar terbalik', nilai: false, ubah: b => { X.balik = b; segar(); }});
  Object.assign(kontrol, {minDistance: 2.2, maxDistance: 16}); kontrol.addEventListener('change', () => KOTA.forEach((k, i) => { label[i].tampil = v.copy(L.titik(k[2], k[3])).applyEuler(bumi.rotation).dot(kamera.position) > 1.02; }));
  let pertama = true; S.ubahUkuran.push(() => { if(pertama){ pertama = false; S.terbang(...tempat(), 0); } });
  S.ulang(() => { henti(); cBalik.set(false, true); X.balik = false; X.ikut = false; sKamera.set('diam', true); gJam.set(8); S.terbang(...tempat(), 800); }); S.keadaan = X; S.kendaliUji = {gJam, sKamera, cBalik}; S.terbang(...tempat(), 0); segar();
});
