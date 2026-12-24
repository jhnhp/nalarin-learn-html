/* Alat untuk pelajaran 1 sampai 9 Dinamika Gerak Partikel. Arti warnanya sama di seluruh bab:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_f11_dinamika_newton.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tengah = 'text-anchor="middle"', tebal = 'font-weight="700"';
  const satuan = (v, s, d = 0) => `${tulis(v, d)}\u00a0${s}`, bulat = v => Math.round(v * 1e6) / 1e6;
  const tanda = (x, y, w, t) => `<path d="M${x} ${y - 4.5}h16" stroke="${w}" stroke-width="5"/>${teks(x + 22, y, t)}`;   // keterangan warna
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka]
  function grafik(x, y, w, h, tx, ty, judul, bawah){
    const X = v => x + (v - tx[0]) / (tx[1] - tx[0]) * w, Y = v => y + h - (v - ty[0]) / (ty[1] - ty[0]) * h; let o = '';
    for(let v = ty[0]; v <= ty[1] + 1e-9; v += ty[2]) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)" stroke-width="${v ? 1 : 1.6}"/>` + teks(x - 7, Y(v) + 4.5, tulis(v, ty[2] % 1 ? 1 : 0), 'text-anchor="end"');
    for(let v = tx[0]; v <= tx[1] + 1e-9; v += tx[2]) o += teks(X(v), y + h + 17, tulis(v, tx[2] % 1 ? 1 : 0), tengah);
    return {X, Y, html: `<path d="M${x} ${y}V${y + h}" stroke="var(--muted)" stroke-width="1.6"/>${o}${teks(x - 20, y - 10, judul, tebal)}${teks(x + w, y + h + 33, bawah, 'text-anchor="end"')}`};
  }
  const jalur = (g, titik, warna, lebar = 3) => titik.length > 1 ? `<path d="M${titik.map(([a, b]) => g.X(a).toFixed(1) + ' ' + g.Y(b).toFixed(1)).join('L')}" fill="none" stroke="${warna}" stroke-width="${lebar}" stroke-linejoin="round" stroke-linecap="round"/>` : '';

  /* ---------- 1. ember di sumur: tarikan sama dengan berat bukan berarti diam ---------- */
  buat('timba', isi => {
    const M = 12, G = 10, W = M * G, TARIK = [108, 120, 132], DALAM = 12; let pilih = 1, y = 6, v = 0, t = 0, jejak = [[0, 0]], pernah = 0, henti = () => {}, jalan = false;
    const tandai = segmen(isi, 'Besar tarikan', TARIK.map(x => satuan(x, 'N')), i => { pilih = i; gambar(); });
    const s = bidang(isi, 290, 'Ember di dalam sumur dengan panah tarikan, berat, dan kecepatan, dan grafik kecepatannya terhadap waktu. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const g = grafik(206, 40, 142, 150, [0, 10, 5], [-4, 4, 2], 'kecepatan (m/s)', 'waktu (s)');
    const [dasar, atas] = lapis(s, `<path d="M34 0H150V290H34Z" fill="#2b3448"/><path d="M34 252H150V290H34Z" fill="#2f74b5"/><path d="M34 252H150" stroke="#9fd0f5" stroke-width="2"/>${[0, 1, 2, 3, 4].map(i => `<image href="${GAMBAR}dinding-sumur.webp" x="4" y="${i * 64 - 10}" width="30" height="64"/><image href="${GAMBAR}dinding-sumur.webp" x="150" y="${i * 64 - 10}" width="30" height="64"/>`).join('')}<path class="tali" stroke="#d9bd86" stroke-width="3"/><image class="ember" href="${GAMBAR}ember.webp" width="52" height="66"/>${g.html}`);
    const tali = dasar.querySelector('.tali'), ember = dasar.querySelector('.ember');
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan 1 detik</button><button type="button" class="btn sm">Ulangi</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Resultan gaya', 'Kecepatan']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const F = () => TARIK[pilih] - W, ujung = () => y <= 0 || y >= DALAM, penuh = () => t > 9.99;
    baris.children[0].onclick = () => {
      if(jalan || ujung() || penuh()) return; const a = F() / M, y0 = y, v0 = v, t0 = t; jalan = true;
      henti = gerakkan(1, w => { y = Math.max(0, Math.min(DALAM, y0 + v0 * w + a * w * w / 2)); v = bulat(v0 + a * w); t = bulat(t0 + w); jejak = [...jejak.filter(p => p[0] <= t0 + 1e-9), [t, v]]; gambar(); }, () => {
        jalan = false; if(v > 0) pernah = 1; gambar(); lapor(isi, {F: F(), v, pernah, ujung: ujung()}); });
    };
    baris.children[1].onclick = () => { henti(); jalan = false; y = 6; v = t = pernah = 0; jejak = [[0, 0]]; tandai(pilih = 1); gambar(); };
    function gambar(){
      const T = TARIK[pilih], dasarEmber = 250 - y * 13.2, py = dasarEmber - 24, k = .36, R = F();
      ember.setAttribute('x', 66); ember.setAttribute('y', (dasarEmber - 63.5).toFixed(1)); tali.setAttribute('d', `M92 0V${(dasarEmber - 58).toFixed(1)}`);
      let o = panahTepi(132, py - 3, 132, py - 3 - T * k, BIRU) + panahTepi(132, py + 3, 132, py + 3 + W * k, JINGGA);
      if(v) o += panahTepi(50, py, 50, py - v * 15, HIJAU);
      o += jalur(g, jejak, HIJAU) + `<circle cx="${g.X(t).toFixed(1)}" cy="${g.Y(v).toFixed(1)}" r="4.5" fill="${HIJAU}" stroke="var(--surface)" stroke-width="2"/>`;
      o += tanda(196, 244, BIRU, `tarikan ${satuan(T, 'N')}`) + tanda(196, 263, JINGGA, `berat ${satuan(W, 'N')}`) + tanda(196, 282, HIJAU, 'kecepatan');
      atas.innerHTML = o; const arah = q => q > 0 ? '\u00a0↑' : q < 0 ? '\u00a0↓' : '';
      isiAngka(satuan(Math.abs(R), 'N') + arah(R), satuan(Math.abs(v), 'm/s', v % 1 ? 1 : 0) + arah(v));
      kabar.innerHTML = ujung() ? `Ember sampai di ${y > 0 ? 'bibir' : 'dasar'} sumur. Tekan Ulangi.` : penuh() ? 'Grafiknya sudah penuh. Tekan Ulangi.' : R ? `Tarikan dan berat tidak sama, jadi <b>kecepatannya berubah</b>.` : v ? `Tarikan sama dengan berat, dan ember tetap bergerak. <b>Kecepatannya tidak berubah.</b>` : 'Tarikan sama dengan berat, dan ember diam. <b>Kecepatannya tetap nol.</b>';
    }
    tandai(1); gambar();
  });
  misi('timba', {naik: k => !k.F && k.v > 0, henti: k => !k.F && k.pernah && k.v === 0 && !k.ujung, turun: k => !k.F && k.v < 0});

  /* ---------- 2. gaya apa saja yang bekerja pada satu benda ---------- */
  buat('diagram', isi => {
    // kunci gaya: [nama di pilihan, lambang, warna]; tiap benda punya gaya yang benar, letak panahnya, dan alasan untuk pilihan yang salah
    const GAYA = {w: ['Berat', 'w', JINGGA], N: ['Gaya normal', 'N', BIRU], T: ['Tegangan tali', 'T', BIRU], f: ['Gaya gesek', 'f', JINGGA], F: ['Dorongan tangan', 'F', BIRU]};
    const BENDA = [
      {nama: 'Bola', kunci: 'bola', benar: 'w', pusat: [216, 84], r: 16, kata: 'Setelah lepas, <b>hanya berat</b> yang bekerja. Bola masih naik karena kelembamannya.', salah: {N: 'Tidak ada permukaan yang menyentuh bola.', T: 'Tidak ada tali yang terikat ke bola.', f: 'Bola tidak menyentuh permukaan apa pun, jadi tidak ada gesekan.', F: 'Tangan sudah tidak menyentuh bola. Yang membuatnya masih naik adalah kelembamannya.'}},
      {nama: 'Lampu', kunci: 'lampu', benar: 'wT', pusat: [180, 116], r: 30, kata: 'Kabel menarik ke atas <b>sebesar berat lampu</b>, jadi lampu tetap diam.', salah: {N: 'Lampu tidak menekan permukaan apa pun.', f: 'Tidak ada permukaan yang bergesekan dengan lampu.', F: 'Tidak ada tangan yang mendorong lampu.'}},
      {nama: 'Buku', kunci: 'buku', benar: 'wN', pusat: [180, 122], r: 14, kata: 'Meja mendorong ke atas <b>sebesar berat buku</b>, jadi buku tetap diam.', salah: {T: 'Tidak ada tali yang terikat ke buku.', f: 'Buku diam dan tidak ditarik ke samping, jadi tidak ada gesekan.', F: 'Tidak ada tangan yang mendorong buku.'}},
      {nama: 'Peti', kunci: 'peti', benar: 'wNTf', pusat: [120, 153], r: 36, kata: 'Ada <b>empat gaya</b>. Gaya normalnya lebih kecil daripada berat, karena tali ikut menarik ke atas.', salah: {F: 'Yang menarik peti adalah tali. Tangan hanya menyentuh tali.'}},
    ];
    // panah yang benar untuk tiap benda: [x1, y1, x2, y2, x label, y label]
    const PANAH = [
      {w: [216, 84, 216, 150, 232, 146]},
      {w: [180, 116, 180, 182, 196, 180], T: [180, 90, 180, 24, 196, 40]},
      {w: [180, 122, 180, 188, 196, 186], N: [180, 122, 180, 56, 196, 66]},
      {w: [120, 153, 120, 216, 136, 212], N: [120, 117, 120, 72, 98, 82], T: [155, 158, 207, 128, 196, 118], f: [85, 180, 40, 180, 44, 168]},
    ];
    let n = 0; const pilih = BENDA.map(() => new Set()); let salah = '';
    const tandai = segmen(isi, 'Benda', BENDA.map(x => x.nama), i => { n = i; salah = ''; gambar(); });
    const s = bidang(isi, 220, 'Gambar bendanya, dengan panah gaya yang kamu pilih.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, BENDA.map(b => `<image href="${GAMBAR}diagram-${b.kunci}.webp" width="360" height="220"/>`).join('')), foto = [...dasar.children];
    const baris = el(`<div class="deret">${Object.entries(GAYA).map(([k, x]) => `<label class="saklar"><input type="checkbox" value="${k}"> <span>${x[0]}</span></label>`).join('')}</div>`); isi.appendChild(baris);
    const kotak = [...baris.querySelectorAll('input')], kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    kotak.forEach(c => { c.onchange = () => { c.checked ? pilih[n].add(c.value) : pilih[n].delete(c.value); salah = c.checked && !BENDA[n].benar.includes(c.value) ? c.value : ''; gambar(); }; });
    function gambar(){
      const b = BENDA[n], P = PANAH[n], ada = pilih[n], keliru = [...ada].filter(k => !b.benar.includes(k)), kurang = [...b.benar].filter(k => !ada.has(k)).length; let o = '';
      foto.forEach((e, i) => { e.style.display = i === n ? '' : 'none'; }); kotak.forEach(c => { c.checked = ada.has(c.value); });
      for(const k of ada) if(P[k]){ const [a, c, d, e, x, y] = P[k]; o += panahTepi(a, c, d, e, GAYA[k][2]) + `<text x="${x}" y="${y}" font-size="16" font-weight="700" font-style="italic" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke">${GAYA[k][1]}</text>`; }
      atas.innerHTML = o; const lengkap = !keliru.length && !kurang, sebab = keliru.length ? b.salah[keliru.includes(salah) ? salah : keliru[0]] : '';
      kabar.innerHTML = sebab ? `<b>${GAYA[keliru.includes(salah) ? salah : keliru[0]][0]} tidak ada di sini.</b> ${sebab}` : lengkap ? b.kata : ada.size ? 'Sejauh ini tepat, tetapi <b>masih ada gaya yang kurang</b>.' : `Gaya apa saja yang bekerja pada ${b.nama.toLowerCase()}?`;
      lapor(isi, {benda: b.kunci, lengkap});
    }
    tandai(0); gambar();
  });
  misi('diagram', {bola: k => k.lengkap && k.benda === 'bola', lampu: k => k.lengkap && k.benda === 'lampu', peti: k => k.lengkap && k.benda === 'peti'});

  /* ---------- 3. koper ditarik mendatar atau miring di lantai licin ---------- */
  buat('koper', isi => {
    const M = 12, W = 120, ARAH = [['53° ke bawah', .6, -.8], ['37° ke bawah', .8, -.6], ['mendatar', 1, 0], ['37° ke atas', .8, .6], ['53° ke atas', .6, .8]], LANTAI = 214, K = .55;
    const s = bidang(isi, 256, 'Koper ditarik di lantai licin, dengan panah tarikan, berat, gaya normal, dan percepatannya. Angkanya ada di bawah gambar.');
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}lantai-bandara.webp" y="${LANTAI - 17}" width="360" height="34"/><image class="koper" href="${GAMBAR}koper.webp" y="${LANTAI - 123}" width="84" height="126"/>`), koper = dasar.querySelector('.koper');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const f = geser(kot, 'Tarikan', [0, 120, 3, 60], v => satuan(v, 'N'), ubah), r = geser(kot, 'Arah tarikan', [0, 4, 1, 2], v => ARAH[v][0], ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan 2 detik</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Percepatan', 'Gaya normal']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar); let t = 0, henti = () => {};
    const angka = v => tulis(v, bulat(v * 10) % 10 ? (bulat(v * 100) % 10 ? 2 : 1) : 0);
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(2, w => { t = w; gambar(); }); };
    function ubah(){ henti(); t = 0; gambar(); const [, c, d] = ARAH[r.v]; lapor(isi, {F: f.v, mendatar: r.v === 2, a: bulat(f.v * c / M), N: bulat(W - f.v * d)}); }
    function gambar(){
      const F = f.v, [, c, d] = ARAH[r.v], a = bulat(F * c / M), N = bulat(W - F * d), x = 78 + 11 * a * t * t / 2, hx = x + 28.5, hy = LANTAI - 112; let o = '';
      koper.setAttribute('x', (x - 42).toFixed(1));
      if(F && d) o += `<path d="M${hx} ${hy}h${F * c * K}M${hx + F * c * K} ${hy}v${-F * d * K}" stroke="${BIRU}" stroke-width="2.5" stroke-dasharray="5 4" fill="none"/>`;
      o += panahTepi(x - 18, LANTAI, x - 18, LANTAI - N * K, BIRU) + panahTepi(x + 8, LANTAI - 48, x + 8, LANTAI - 48 + W * K, JINGGA) + panahTepi(hx, hy, hx + F * c * K, hy - F * d * K, BIRU, 5.5);
      if(a) o += panahTepi(x - 28, 28, x - 20 + a * 10, 28, HIJAU) + teks(x - 28, 16, 'percepatan', tebal);
      const nama = (u, v, h, tt = '') => `<text x="${u}" y="${v}" font-size="15" font-weight="700" font-style="italic" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${tt}>${h}</text>`;
      o += nama(x - 34, LANTAI - N * K + 12, 'N', 'text-anchor="end"') + nama(x + 20, LANTAI + 32, 'w'); if(F) o += nama(hx + F * c * K + 6, Math.max(14, hy - F * d * K + (d < 0 ? 14 : 2)), 'F');
      atas.innerHTML = o; isiAngka(satuan(a, 'm/s²', a % 1 ? 2 : 0).replace(/,(\d)0/, ',$1'), satuan(N, 'N', N % 1 ? 1 : 0));
      const maju = angka(F * c), tegak = angka(Math.abs(F * d));
      kabar.innerHTML = !F ? 'Koper belum ditarik.' : d ? `Ke depan ${satuan(F, 'N')} × ${angka(c)} = <b>${maju} N</b>. ${d > 0 ? 'Ke atas' : 'Ke bawah'} ${satuan(F, 'N')} × ${angka(Math.abs(d))} = <b>${tegak} N</b>, jadi lantai menahan 120 ${d > 0 ? '−' : '+'} ${tegak} = ${angka(N)} N.` : `Seluruh tarikan mengarah ke depan: ${F} ÷ ${M} = <b>${tulis(a, a % 1 ? 2 : 0).replace(/,(\d)0$/, ',$1')} m/s²</b>.`;
    }
    gambar();
  });
  misi('koper', {tiga: k => k.mendatar && k.a === 3, ringan: k => k.N === 60, berat: k => k.N > 120});

  /* ---------- 4. sapi dan gerobak: dua benda, tiga cara memandang ---------- */
  buat('sapi', isi => {
    const MS = 400, MG = 200, LIHAT = ['Keduanya', 'Sapi', 'Gerobak'], TANAH = 152, k = .042, Z = 1.3; let n = 0, t = 0, henti = () => {};
    const tandai = segmen(isi, 'Benda yang dilihat', LIHAT, i => { n = i; gambar(); });
    const s = bidang(isi, 216, 'Sapi menarik gerobak, dengan panah gaya pada benda yang dipilih. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}jalan-tanah.webp" y="${TANAH - 17}" width="360" height="34"/><g class="jalan"><path d="M90 -23L114 -30" stroke="#d8bd8a" stroke-width="3"/><image class="gerobak" href="${GAMBAR}gerobak.webp" y="-65.5" width="96" height="70"/><image class="sapi" href="${GAMBAR}sapi.webp" x="103" y="-65.5" width="96" height="70"/></g>`), rombongan = dasar.querySelector('.jalan'), sapi = dasar.querySelector('.sapi'), kereta = dasar.querySelector('.gerobak');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const N = v => satuan(v, 'N'), p = geser(kot, 'Dorongan tanah pada sapi', [0, 1500, 100, 800], N, ubah), r = geser(kot, 'Hambatan pada gerobak', [100, 900, 100, 500], N, ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan 2 detik</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Percepatan', 'Tegangan tali']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    // kalau dorongannya belum melebihi hambatan, keduanya diam dan hambatannya hanya sebesar dorongannya
    const hitung = () => { const R = Math.min(r.v, p.v), a = (p.v - R) / (MS + MG); return {P: p.v, R, a, T: R + MG * a}; }, desimal = v => { const d = Math.abs(v * 10 - Math.round(v * 10)) < 1e-9 ? (Math.abs(v - Math.round(v)) < 1e-9 ? 0 : 1) : 2; return tulis(v, d); };
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(2, w => { t = w; gambar(); }); };
    function ubah(){ henti(); t = 0; gambar(); const h = hitung(); lapor(isi, {...h, cukup: p.v >= r.v}); }
    function gambar(){
      const {P, R, a, T} = hitung(), x = 14 + 8 * a * t * t / 2, kira = Math.abs(T - Math.round(T)) > 1e-9; let o = ''; rombongan.setAttribute('transform', `translate(${x.toFixed(1)} ${TANAH}) scale(${Z})`); const X = u => x + Z * u, Y = h => TANAH - Z * h, panjang = v => v ? Math.max(11, v * k) : 0; sapi.style.opacity = n === 2 ? .22 : 1; kereta.style.opacity = n === 1 ? .22 : 1;
      const label = (u, v, h, tt = '') => `<text x="${u}" y="${v}" font-size="13" font-weight="700" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${tt}>${h}</text>`;
      if(n !== 2) o += panahTepi(X(171), TANAH + 24, X(171) + panjang(P), TANAH + 24, BIRU) + label(Math.min(X(171), 256), TANAH + 48, P ? 'dorongan tanah' : '');
      if(n !== 1) o += panahTepi(X(33), TANAH + 24, X(33) - panjang(R), TANAH + 24, JINGGA) + label(X(33), TANAH + 48, R ? 'hambatan' : '', tengah);
      if(n === 1) o += panahTepi(X(114), Y(30), X(114) - panjang(T), Y(30), JINGGA) + label(X(112), Y(58), 'gerobak menarik sapi', 'text-anchor="end"');
      if(n === 2) o += panahTepi(X(90), Y(23), X(90) + panjang(T), Y(23), BIRU) + label(X(96), Y(58), 'sapi menarik gerobak', tengah);
      if(a) o += panahTepi(20, 30, 28 + a * 40, 30, HIJAU) + teks(20, 18, 'percepatan', tebal);
      atas.innerHTML = o; isiAngka(satuan(a, 'm/s²', 0).replace(/^\S+(?=\u00a0)/, desimal(a)), (kira ? '≈\u00a0' : '') + N(Math.round(T)));
      const F = [`${tulis(P)} − ${tulis(R)} = ${tulis(P - R)} N menggerakkan 600 kg.`, `Pada sapi: ${tulis(P)} − ${tulis(Math.round(T))} = ${tulis(Math.round(P - T))} N menggerakkan 400 kg.`, `Pada gerobak: ${tulis(Math.round(T))} − ${tulis(R)} = ${tulis(Math.round(T - R))} N menggerakkan 200 kg.`][n];
      kabar.innerHTML = !P ? 'Sapinya belum mendorong tanah.' : p.v < r.v ? '<b>Belum cukup kuat.</b> Hambatannya sama besar dengan dorongannya, jadi keduanya diam.' : a ? (n ? F : `Tarikan di tali ada di dalam rombongan, jadi tidak ikut dihitung. ${F}`) : '<b>Seimbang.</b> Kalau sudah bergerak, keduanya terus melaju dengan kecepatan tetap.';
    }
    tandai(0); gambar();
  });
  misi('sapi', {maju: k => Math.abs(k.a - 1) < 1e-9, tetap: k => k.cukup && !k.a && k.P > 0, tali: k => k.cukup && Math.abs(k.T - 500) < 1e-6 && k.P > 0});

  /* ---------- 5. lemari didorong sampai bergeser; lantainya yang digulung, bukan lemarinya ---------- */
  buat('lemari', isi => {
    const N = 400, LANTAI = [['Ubin', .4, .3, 'ubin'], ['Karpet', .6, .5, 'karpet'], ['Ubin basah', .2, .1, 'ubin-basah']], DASAR = 134, K = .24; let n = 0, gerak = false, v = 0, jauh = 0, henti = () => {}, puncak = 0;
    const tandai = segmen(isi, 'Lantai', LANTAI.map(x => x[0]), i => { n = i; mulai(); });
    const s = bidang(isi, 326, 'Orang mendorong lemari, dan grafik gaya gesek terhadap dorongannya. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const g = grafik(48, 206, 296, 84, [0, 300, 100], [0, 240, 80], 'gaya gesek (N)', 'dorongan (N)');
    const [dasar, atas] = lapis(s, `${LANTAI.map(x => `<g class="lantai">${[0, 360].map(q => `<image href="${GAMBAR}${x[3]}.webp" x="${q}" y="${DASAR - 17}" width="360.5" height="34"/>`).join('')}</g>`).join('')}<image href="${GAMBAR}dorong-lemari.webp" x="80" y="${DASAR - 104}" width="180" height="110"/>${g.html}`), lantai = [...dasar.querySelectorAll('.lantai')];
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const f = geser(kot, 'Dorongan', [0, 300, 10, 0], q => satuan(q, 'N'), ubah);
    const isiAngka = hasil(isi, ['Gaya gesek', 'Lemari']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function mulai(){ henti(); f.v = 0; gerak = false; v = jauh = puncak = 0; gambar(); lapor(isi, {}); }
    function ubah(){
      const [, ms, mk] = LANTAI[n], F = f.v, a = () => (F - mk * N) / 40; henti();
      if(!gerak && F > ms * N + 1e-9){ gerak = true; v = .3; }
      if(!gerak) puncak = F / (ms * N);
      if(gerak){
        let lalu = 0; henti = gerakkan(14, w => {
          const dt = w - lalu; lalu = w; v = Math.max(0, Math.min(2.4, v + a() * dt)); jauh += v * dt * 60;
          if(!v && a() < 0){ gerak = false; henti(); puncak = F / (ms * N); } gambar();
        });
      }
      gambar(); lapor(isi, {n, gerak, F, tetap: gerak && Math.abs(F - mk * N) < 1e-9, batas: !gerak && Math.abs(F - ms * N) < 1e-9});
    }
    function gambar(){
      const [, ms, mk] = LANTAI[n], F = f.v, S = ms * N, D = mk * N, G = gerak ? D : F; let o = '';
      lantai.forEach((e, i) => { e.style.display = i === n ? '' : 'none'; if(i === n) e.setAttribute('transform', `translate(${(-(jauh % 45)).toFixed(1)} 0)`); });
      if(F) o += panahTepi(181, DASAR - 62, 181 + F * K, DASAR - 62, BIRU, 6);
      if(G) o += panahTepi(238, DASAR + 26, 238 - G * K, DASAR + 26, JINGGA, 6) + teks(248, DASAR + 31, `gesekan ${satuan(G, 'N')}`, tebal);
      if(F) o += teks(266, DASAR - 57, `dorong ${satuan(F, 'N')}`, tebal);
      // garis yang sudah ditemukan: naik sampai puncaknya, lalu turun ke gesek kinetis
      const batas = gerak ? S : Math.min(1, puncak) * S; o += jalur(g, [[0, 0], [batas, batas]], JINGGA, 3.5);
      if(gerak) o += jalur(g, [[S, S], [S, D]], JINGGA, 2) + jalur(g, [[Math.min(F, S), D], [Math.max(F, S), D]], JINGGA, 3.5) + teks(g.X(S) - 8, g.Y(S) - 3, `puncak ${satuan(S, 'N')}`, tebal + ' text-anchor="end"');
      o += `<circle cx="${g.X(F).toFixed(1)}" cy="${g.Y(G).toFixed(1)}" r="6" fill="${JINGGA}" stroke="var(--surface)" stroke-width="2.5"/>`;
      atas.innerHTML = o; isiAngka(satuan(G, 'N'), gerak ? 'bergeser' : 'diam');
      kabar.innerHTML = !F && !gerak ? 'Belum didorong, jadi belum ada gesekan.' : gerak ? `Gesekannya turun menjadi <b>${satuan(D, 'N')}</b>, berapa pun doronganmu. ${F > D ? 'Lemari makin cepat.' : F === D ? '<b>Kecepatannya tetap.</b>' : 'Lemari melambat.'}` : F === S ? `<b>Tepat di batasnya.</b> ${satuan(S, 'N')} adalah gesek statis terbesar di sini.` : `Lemari diam. Gesekannya ikut naik: <b>${satuan(F, 'N')}</b>, sama dengan doronganmu.`;
    }
    tandai(0); gambar();
  });
  misi('lemari', {puncak: k => k.n === 0 && k.batas, tetap: k => k.tetap, karpet: k => k.n === 1 && k.gerak});

  /* ---------- 6. papan yang dimiringkan pelan-pelan ---------- */
  buat('papan', isi => {
    const JENIS = [['Kayu', .5, .3, 'kayu'], ['Karet', .8, .6, 'karet'], ['Es', .1, .05, 'es']], G = 10, PX = 34, PY = 226, PANJANG = 290, AWAL = 205, JAUH = 171; let n = 0, m = 2, henti = () => {}, turunnya = 0;
    const tandai = segmen(isi, 'Permukaan papan', JENIS.map(x => x[0]), i => { n = i; ubah(); }), tandai2 = segmen(isi, 'Massa kotak', ['2\u00a0kg', '8\u00a0kg'], i => { m = i ? 8 : 2; ubah(); }); isi.lastElementChild.style.marginTop = '8px';
    const s = bidang(isi, 246, 'Kotak di atas papan yang dimiringkan, dengan panah gaya sepanjang papan. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, `<path d="M8 ${PY + 9}H352" stroke="var(--line)" stroke-width="2"/><path class="tiang" stroke="var(--muted)" stroke-width="5" stroke-linecap="round"/><g class="miring">${JENIS.map(x => `<image class="p" href="${GAMBAR}papan-${x[3]}.webp" x="0" y="-1.5" width="300" height="14"/>`).join('')}<image class="kotak" href="${GAMBAR}peti.webp"/></g>`), miring = dasar.querySelector('.miring'), papan = [...dasar.querySelectorAll('.p')], kotak = dasar.querySelector('.kotak'), tiang = dasar.querySelector('.tiang');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const q = geser(kot, 'Kemiringan', [0, 50, 1, 10], v => v + '°', ubah);
    const isiAngka = hasil(isi, ['Tarikan turun', 'Batas gesekan']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const hitung = () => { const r = q.v * Math.PI / 180, turun = m * G * Math.sin(r), batas = JENIS[n][1] * m * G * Math.cos(r), lepas = turun > batas, a = lepas ? G * (Math.sin(r) - JENIS[n][2] * Math.cos(r)) : 0; return {turun, batas, lepas, a}; };
    function ubah(){
      henti(); turunnya = 0; const h = hitung(); gambar(); lapor(isi, {n, m, q: q.v, ...h});
      if(h.lepas) henti = gerakkan(Math.min(6, Math.sqrt(2 * JAUH / 40 / h.a)) + .6, w => { turunnya = Math.min(JAUH, h.a * w * w / 2 * 40); gambar(); }, () => { turunnya = 0; gambar(); });   // setelah sampai di bawah, kotaknya kembali ke atas
    }
    function gambar(){
      const {turun, batas, lepas, a} = hitung(), r = q.v * Math.PI / 180, c = Math.cos(r), d = Math.sin(r), u = m === 2 ? 34 : 52, x = AWAL - turunnya; let o = '';
      miring.setAttribute('transform', `translate(${PX} ${PY}) rotate(${-q.v})`); papan.forEach((e, i) => { e.style.display = i === n ? '' : 'none'; });
      for(const [k, v] of [['x', x - u / 2 * 1.087], ['y', -u * 1.065], ['width', u * 1.087], ['height', u * 1.087]]) kotak.setAttribute(k, v.toFixed(1));
      const ux = PX + (PANJANG - 6) * c, uy = PY - (PANJANG - 6) * d + 8 * c; tiang.setAttribute('d', q.v > 3 ? `M${ux.toFixed(1)} ${(uy + 4).toFixed(1)}V${PY + 9}` : '');
      const T = (p, h) => [PX + p * c - h * d, PY - p * d - h * c], k = m === 2 ? 3.4 : .95, f = lepas ? JENIS[n][2] * m * G * c : turun, sepanjang = (p, h, L, w) => { const [x1, y1] = T(p, h), [x2, y2] = T(p + L, h); return panahTepi(x1, y1, x2, y2, w, 5.5); };
      if(turun && turunnya < 60) o += sepanjang(x - u / 2 - 2, u * .62, -turun * k, BIRU) + sepanjang(x + u / 2 + 2, 8, f * k, JINGGA);
      o += `<path d="M${PX + 46} ${PY}A46 46 0 0 0 ${(PX + 46 * c).toFixed(1)} ${(PY - 46 * d).toFixed(1)}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + (q.v > 5 ? teks(PX + 54, PY - Math.min(22, q.v * .42) + 3, q.v + '°', tebal) : '');
      o += tanda(12, 20, BIRU, 'tarikan turun') + tanda(12, 40, JINGGA, 'gesekan');
      atas.innerHTML = o; isiAngka(satuan(turun, 'N', 1), satuan(batas, 'N', 1));
      kabar.innerHTML = !q.v ? 'Papannya masih mendatar.' : lepas ? `<b>Meluncur!</b> Tarikan turunnya melebihi batas gesekan. Percepatannya <b>${satuan(a, 'm/s²', 1)}</b>.` : batas - turun < .035 * m * G ? '<b>Hampir meluncur.</b> Tarikan turunnya mendekati batas gesekan.' : 'Masih diam. Gesekannya sama besar dengan tarikan turunnya.';
    }
    tandai(0); tandai2(0); gambar();
  });
  misi('papan', {batas: k => k.n === 0 && k.m === 2 && k.q === 26, massa: k => k.n === 0 && k.m === 8 && k.q === 26, licin: k => k.a > 6});
})();
