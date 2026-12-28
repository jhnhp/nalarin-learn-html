/* Alat untuk pelajaran 1 sampai 9 Dinamika Gerak Partikel. Arti warnanya sama di seluruh bab:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_f11_dinamika_newton.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tengah = 'text-anchor="middle"', tebal = 'font-weight="700"';
  const satuan = (v, s, d = 0) => `${tulis(v, d)}\u00a0${s}`, bulat = v => Math.round(v * 1e6) / 1e6;
  const rapat = t => t.replace(/ /g, '\u00a0');   // hitungan pendek yang tidak boleh terpotong di ujung baris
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
    const baris = el(`<div class="deret" style="display:grid;grid-template-columns:repeat(2,max-content);gap:6px 22px">${Object.entries(GAYA).map(([k, x]) => `<label class="saklar"${k === 'F' ? ' style="grid-column:1/-1"' : ''}><input type="checkbox" value="${k}"> <span>${x[0]}</span></label>`).join('')}</div>`); isi.appendChild(baris);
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
      o += nama(x - 34, Math.min(LANTAI - 20, LANTAI - N * K + 12), 'N', 'text-anchor="end"') + nama(x + 20, LANTAI + 32, 'w'); if(F) o += nama(hx + F * c * K + 6, Math.max(14, hy - F * d * K + (d < 0 ? 14 : 2)), 'F');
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
      if(n === 1) o += panahTepi(X(114), Y(30), X(114) - panjang(T), Y(30), JINGGA) + label(X(112), Y(58), T ? 'gerobak menarik sapi' : '', 'text-anchor="end"');
      if(n === 2) o += panahTepi(X(90), Y(23), X(90) + panjang(T), Y(23), BIRU) + label(X(96), Y(58), T ? 'sapi menarik gerobak' : '', tengah);
      if(a) o += panahTepi(20, 30, 28 + a * 40, 30, HIJAU) + teks(20, 18, 'percepatan', tebal);
      atas.innerHTML = o; isiAngka(satuan(a, 'm/s²', 0).replace(/^\S+(?=\u00a0)/, desimal(a)), (kira ? '≈\u00a0' : '') + N(Math.round(T)));
      const kurang = (u, v) => rapat(`${tulis(u)} − ${tulis(v)} = ${tulis(u - v)} N`), T0 = Math.round(T), F = [`${kurang(P, R)} menggerakkan 600\u00a0kg.`, `Pada sapi: ${kurang(P, T0)} menggerakkan 400\u00a0kg.`, `Pada gerobak: ${kurang(T0, R)} menggerakkan 200\u00a0kg.`][n];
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
      if(gerak) o += jalur(g, [[S, S], [S, D]], JINGGA, 2) + jalur(g, [[Math.min(F, S), D], [Math.max(F, S), D]], JINGGA, 3.5) + (S < 120 ? teks(g.X(S) + 8, g.Y(S) + 1, `puncak ${satuan(S, 'N')}`, tebal) : teks(g.X(S) - 8, g.Y(S) - 3, `puncak ${satuan(S, 'N')}`, tebal + ' text-anchor="end"'));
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
      if(q.v > 5){   // busur sudut di antara lantai dan sisi bawah papan, digeser ke kanan sampai angkanya muat
        const sx = PX + (12.5 * c - 9) / d * c + 12.5 * d, R = Math.max(40, 17 * c / d), tengahnya = r / 2;
        o += `<path d="M${(sx + R).toFixed(1)} ${PY + 9}A${R.toFixed(1)} ${R.toFixed(1)} 0 0 0 ${(sx + R * c).toFixed(1)} ${(PY + 9 - R * d).toFixed(1)}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + teks((sx + (R + 6) * Math.cos(tengahnya)).toFixed(1), (PY + 13.5 - (R + 6) * Math.sin(tengahnya)).toFixed(1), q.v + '°', tebal);
      }
      o += tanda(12, 20, BIRU, 'tarikan turun') + tanda(12, 40, JINGGA, 'gesekan');
      atas.innerHTML = o; isiAngka(satuan(turun, 'N', 1), satuan(batas, 'N', 1));
      kabar.innerHTML = !q.v ? 'Papannya masih mendatar.' : lepas ? `<b>Meluncur!</b> Tarikan turunnya melebihi batas gesekan. Percepatannya <b>${satuan(a, 'm/s²', 1)}</b>.` : batas - turun < .035 * m * G ? '<b>Hampir meluncur.</b> Tarikan turunnya mendekati batas gesekan.' : 'Masih diam. Gesekannya sama besar dengan tarikan turunnya.';
    }
    tandai(0); tandai2(0); gambar();
  });
  misi('papan', {batas: k => k.n === 0 && k.m === 2 && k.q === 26, massa: k => k.n === 0 && k.m === 8 && k.q === 26, licin: k => k.a > 6});

  /* ---------- 7. timbangan di dalam lift; kabinnya tetap di tempat, gedungnya yang digulung ---------- */
  buat('lift', isi => {
    const W = 700, M = 70, A = 2, PX = 42, LT = 4, KX = 32, KY = 58, TENGAH = KX + 56, ARAH = ['Naik', 'Turun']; let naik = 1, henti = () => {};
    const tandai = segmen(isi, 'Arah lift', ARAH, i => { naik = i ? -1 : 1; henti(); t.v = 0; gambar(); lapor(isi, {}); });
    const s = bidang(isi, 262, 'Orang berdiri di timbangan di dalam lift, dan grafik angka timbangannya terhadap waktu. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const g = grafik(206, 40, 142, 118, [0, 10, 5], [400, 1000, 200], 'timbangan (N)', 'waktu (s)');
    const [dasar, atas] = lapis(s, `<path d="M26 0H150V262H26Z" fill="var(--line)" opacity=".55"/><g class="gedung"></g><path d="M${TENGAH} 0V${KY + 4}" stroke="var(--muted)" stroke-width="3"/><image href="${GAMBAR}kabin.webp" x="${KX}" y="${KY}" width="112" height="140"/>${g.html}<path d="M206 ${g.Y(W)}h142" stroke="${JINGGA}" stroke-width="2" stroke-dasharray="5 4"/>`), gedung = dasar.querySelector('.gedung');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const t = geser(kot, 'Waktu', [0, 10, .5, 0], v => satuan(v, 's', v % 1 ? 1 : 0), () => { henti(); gambar(); const q = hitung(); lapor(isi, {naik: naik > 0, bergerak: q.v > 0, N: q.N}); });
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan lift</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Timbangan', 'Percepatan']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar); let kini = 0;
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(10, w => { t.v = Math.round(w * 2) / 2; kini = w; gambar(w); }, () => { t.v = 10; gambar(); }); };
    // diam 2 s, dipercepat 2 s, kecepatan tetap 2 s, diperlambat 2 s, lalu berhenti
    function hitung(w = t.v){
      const fase = w < 2 || w >= 8 ? 0 : w < 4 ? 1 : w < 6 ? 2 : 3, a = fase === 1 ? A : fase === 3 ? -A : 0, u = Math.max(0, w - 2);
      const v = w < 2 ? 0 : w < 4 ? A * u : w < 6 ? 2 * A : w < 8 ? 2 * A - A * (w - 6) : 0, y = w < 2 ? 0 : w < 4 ? A * u * u / 2 : w < 6 ? 4 + 4 * (w - 4) : w < 8 ? 12 + 4 * (w - 6) - (w - 6) ** 2 : 16;
      return {fase, v, y, a: a * naik, N: M * (10 + a * naik)};
    }
    function gambar(w = t.v){
      const {fase, v, y, a, N} = hitung(w), k = .085, kaki = KY + 126, awal = naik > 0 ? 2 : 6, geserY = naik * y * PX; let o = '', d = '';
      for(let i = -1; i < 9; i++){ const yy = KY + 137 - (i - awal) * LT * PX + geserY; if(yy > -30 && yy < 300) d += `<path d="M26 ${yy.toFixed(1)}h124" stroke="var(--muted)" stroke-width="5"/>` + (i > 0 && (yy > 22 && yy < KY + 4 || yy > KY + 158 && yy < 268) ? teks(146, yy - 8, 'lt.\u00a0' + i, 'text-anchor="end" opacity=".85"') : ''); }
      gedung.innerHTML = d;
      o += panahTepi(TENGAH - 24, kaki, TENGAH - 24, kaki - N * k, BIRU) + panahTepi(TENGAH + 26, KY + 62, TENGAH + 26, KY + 62 + W * k, JINGGA); if(v) o += panahTepi(13, 128, 13, 128 - naik * v * 13, HIJAU);
      const titik = [[0, W]]; for(const [awalFase, f] of [[2, naik], [4, 0], [6, -naik], [8, 0]]) if(w >= awalFase){ const n = M * (10 + A * f), n0 = titik[titik.length - 1][1]; titik.push([awalFase, n0], [awalFase, n]); } titik.push([w, N]);
      o += jalur(g, titik, BIRU, 3.5) + `<circle cx="${g.X(w).toFixed(1)}" cy="${g.Y(N).toFixed(1)}" r="5.5" fill="${BIRU}" stroke="var(--surface)" stroke-width="2.5"/>`;
      o += tanda(188, 218, BIRU, 'gaya normal') + tanda(188, 237, JINGGA, `berat ${satuan(W, 'N')}`) + tanda(188, 256, HIJAU, 'kecepatan');
      atas.innerHTML = o; isiAngka(satuan(N, 'N'), satuan(Math.abs(a), 'm/s²') + (a ? a > 0 ? '\u00a0↑' : '\u00a0↓' : ''));
      const ke = naik > 0 ? 'naik' : 'turun', kata = fase === 1 ? `Lift ${ke} dan <b>makin cepat</b>. Timbangannya ${naik > 0 ? 'lebih' : 'kurang'} dari berat.` : fase === 2 ? `Lift ${ke} dengan <b>kecepatan tetap</b>. Timbangannya sama seperti saat diam.` : fase === 3 ? `Lift masih ${ke}, tetapi <b>melambat</b>. Timbangannya ${naik > 0 ? 'kurang' : 'lebih'} dari berat.` : w < 2 ? 'Lift belum bergerak. Timbangannya sama dengan berat.' : 'Lift sudah berhenti di lantai tujuan.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); gambar();
  });
  misi('lift', {berat: k => k.naik === false && k.N > 700, ringan: k => k.naik && k.N < 700, sama: k => k.bergerak && k.N === 700});

  /* ---------- 8. dua benda pada satu tali: digantung keduanya, atau satu di meja ---------- */
  buat('katrol', isi => {
    const G = 10, PM = 60, JAUH = 52; let cara = 0, jauh = 0, lepas = false, henti = () => {};
    const tandai = segmen(isi, 'Susunan', ['Dua beban', 'Kereta di meja'], i => { cara = i; mulai(); });
    const s = bidang(isi, 276, 'Dua benda yang dihubungkan tali lewat katrol, dengan panah tegangan tali dan berat. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const beban = '<g class="b"><image href="' + GAMBAR + 'beban.webp"/><text text-anchor="middle" font-size="14" font-weight="700" fill="#fff"></text></g>';
    const [dasar, atas] = lapis(s, `<path class="penyangga"/><path class="tali" fill="none" stroke="#b98d4a" stroke-width="3"/><image class="roda" href="${GAMBAR}katrol.webp"/><g class="kereta"><image href="${GAMBAR}kereta-meja.webp" width="96" height="52.8"/><text x="46" y="24.500" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">A</text></g>${beban}${beban}`);
    const [penyangga, tali, roda, kereta] = ['.penyangga', '.tali', '.roda', '.kereta'].map(x => dasar.querySelector(x)), B = [...dasar.querySelectorAll('.b')];
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const kg = v => satuan(v, 'kg'), p = geser(kot, 'Massa A', [1, 10, 1, 4], kg, mulai), q = geser(kot, 'Massa B', [1, 10, 1, 6], kg, mulai);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Lepaskan</button></div>'); isi.appendChild(baris); const tombol = baris.firstChild;
    const isiAngka = hasil(isi, ['Percepatan', 'Tegangan tali']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    // a positif: B turun dan A naik (atau kereta A bergerak ke kanan)
    const hitung = () => { const a = p.v, b = q.v, F = cara ? b * G : (b - a) * G, c = F / (a + b); return {a, b, c, T: cara ? a * c : a * (G + c)}; };
    function mulai(){ henti(); jauh = 0; lepas = false; tombol.textContent = 'Lepaskan'; gambar(); }
    tombol.onclick = () => {
      if(lepas) return mulai(); const {a, b, c, T} = hitung(); lepas = true; tombol.textContent = 'Ulangi';
      if(c) henti = gerakkan(Math.sqrt(2 * JAUH / PM / Math.abs(c)), w => { jauh = Math.sign(c) * Math.min(JAUH, Math.abs(c) * w * w / 2 * PM); gambar(); }); gambar();
      lapor(isi, {cara, a, b, c: bulat(c), T: bulat(T)});
    };
    const taruh = (e, x, y, m, nama) => { const h = 30 * Math.cbrt(m) + 6, l = h; const im = e.firstChild; for(const [k, v] of [['x', x - l / 2], ['y', y], ['width', l], ['height', h]]) im.setAttribute(k, v.toFixed(1)); e.lastChild.setAttribute('x', x.toFixed(1)); e.lastChild.setAttribute('y', (y + h * .66).toFixed(1)); e.lastChild.textContent = nama; return h; };
    function gambar(){
      const {a, b, c, T} = hitung(), k = .52; let o = ''; kereta.style.display = cara ? '' : 'none'; B[0].style.display = cara ? 'none' : '';
      const letakRoda = (x, y, u) => { for(const [n, v] of [['x', x - u / 2], ['y', y - u / 2], ['width', u], ['height', u]]) roda.setAttribute(n, v); };
      if(cara){
        const Y = 118, R = 16, X = 238, kx = 26 + jauh, ty = Y - 19, by = 146 + jauh; letakRoda(X, Y - 3, 40);
        penyangga.setAttribute('d', `M0 ${Y}H212V${Y + 16}H0ZM24 ${Y + 16}V262H38V${Y + 16}ZM174 ${Y + 16}V262H188V${Y + 16}ZM208 ${Y + 2}L${X} ${Y - 7}V${Y + 1}L208 ${Y + 14}Z`); penyangga.setAttribute('fill', '#a9764a');
        kereta.setAttribute('transform', `translate(${kx.toFixed(1)} ${Y - 49.2})`); tali.setAttribute('d', `M${(kx + 92).toFixed(1)} ${ty}H${X}A${R} ${R} 0 0 1 ${X + R} ${ty + R}V${by + 4}`);
        const h = taruh(B[1], X + R, by, b, `B`), my = by + h * .3; o += panahTepi(kx + 94, ty, kx + 94 + T * k, ty, BIRU, 5) + panahTepi(X + R, by + 2, X + R, by + 2 - T * k, BIRU, 5) + panahTepi(X + R + h / 2 + 8, my, X + R + h / 2 + 8, my + b * G * k, JINGGA, 5);
        o += tanda(12, 20, BIRU, `tegangan ${satuan(T, 'N', T % 1 ? 1 : 0)}`) + tanda(12, 39, JINGGA, `berat B ${satuan(b * G, 'N')}`); if(c && lepas) o += panahTepi(kx + 28, 62, kx + 28 + c * 7, 62, HIJAU) + teks(kx + 36 + c * 7, 66, 'percepatan', tebal);
      } else {
        const X = 104, Y = 44, R = 28.8, ya = 134 - jauh, yb = 134 + jauh; letakRoda(X, Y, 72); penyangga.setAttribute('d', `M${X - 60} 0H${X + 60}V7H${X - 60}ZM${X - 4} 5H${X + 4}V${Y}H${X - 4}Z`); penyangga.setAttribute('fill', 'var(--muted)');
        tali.setAttribute('d', `M${X - R} ${(ya + 4).toFixed(1)}V${Y}A${R} ${R} 0 0 1 ${X + R} ${Y}V${(yb + 4).toFixed(1)}`); const ha = taruh(B[0], X - R, ya, a, 'A'), hb = taruh(B[1], X + R, yb, b, 'B');
        for(const [x, y, h, m, sisi] of [[X - R, ya, ha, a, -1], [X + R, yb, hb, b, 1]]) o += panahTepi(x, y + 2, x, y + 2 - T * k, BIRU, 5) + panahTepi(x + sisi * (h / 2 + 7), y + h * .4, x + sisi * (h / 2 + 7), y + h * .4 + m * G * k, JINGGA, 5);
        o += tanda(214, 116, BIRU, `tegangan ${satuan(T, 'N', T % 1 ? 1 : 0)}`) + tanda(214, 136, JINGGA, `berat A ${satuan(a * G, 'N')}`) + tanda(214, 156, JINGGA, `berat B ${satuan(b * G, 'N')}`);
      }
      atas.innerHTML = o; isiAngka(satuan(Math.abs(c), 'm/s²', bulat(c) % 1 ? 1 : 0), satuan(T, 'N', bulat(T) % 1 ? 1 : 0));
      kabar.innerHTML = !lepas ? 'Kedua benda masih ditahan. Atur massanya, lalu lepaskan.' : cara ? `Yang menarik hanya berat B, tetapi yang dipercepat <b>A dan B</b>: ${rapat(`${b * G} ÷ (${a} + ${b}) ${bulat(c * 10) % 1 ? '≈' : '='} ${satuan(c, 'm/s²', bulat(c) % 1 ? 1 : 0)}`)}.` : c ? `${c > 0 ? 'B' : 'A'} lebih berat, jadi turun. Tegangan talinya <b>di antara</b> kedua berat: ${rapat(`${Math.min(a, b) * G} &lt; ${tulis(T, bulat(T) % 1 ? 1 : 0)} &lt; ${Math.max(a, b) * G}`)}.` : 'Massanya sama, jadi keduanya <b>tetap diam</b>.';
    }
    tandai(0); gambar();
  });
  misi('katrol', {pelan: k => k.cara === 0 && Math.abs(k.c) === 2.5, kuat: k => k.cara === 0 && k.T > 90, meja: k => k.cara === 1 && k.c === 4});

  /* ---------- 9. penerjun: hambatan udara naik sampai sebesar berat ---------- */
  buat('terjun', isi => {
    const W = 800, M = 80, SIKAP = [['Telungkup', 55], ['Merapat', 90], ['Parasut', 6]], CEPAT = 3; let n = 0, t = 0, v = 0, lnk = Math.log(1 / 55 ** 2), jauh = 0, jejak = [[0, 0]], henti = () => {}, jalan = false, dulu = '';
    const tandai = segmen(isi, 'Sikap penerjun', SIKAP.map(x => x[0]), i => { n = i; if(!jalan && !t) lnk = Math.log(1 / SIKAP[i][1] ** 2); gambar(); });
    const s = bidang(isi, 280, 'Penerjun yang jatuh dengan panah berat dan hambatan udara, dan grafik kecepatannya terhadap waktu. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const g = grafik(206, 40, 142, 140, [0, 60, 20], [0, 90, 30], 'kecepatan (m/s)', 'waktu (s)');
    const [dasar, atas] = lapis(s, `<path d="M0 0H158V280H0Z" fill="#cfe6fa"/><g class="awan" fill="#fff"></g><image class="p" href="${GAMBAR}penerjun.webp" x="46" y="128" width="66" height="33"/><image class="p" href="${GAMBAR}penerjun-rapat.webp" x="60" y="110" width="38" height="69"/><image class="p" href="${GAMBAR}parasut.webp" x="17" y="22" width="124" height="139.500"/>${g.html}`), orang = [...dasar.querySelectorAll('.p')], awan = dasar.querySelector('.awan');
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Lompat</button></div>'); isi.appendChild(baris); const tombol = baris.firstChild;
    const isiAngka = hasil(isi, ['Kecepatan', 'Hambatan udara']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const D = () => W * Math.exp(lnk) * v * v;
    tombol.onclick = () => {
      if(jalan || t){ henti(); jalan = false; t = v = jauh = 0; jejak = [[0, 0]]; tandai(n = 0); lnk = Math.log(1 / 55 ** 2); tombol.textContent = 'Lompat'; gambar(); return; }
      jalan = true; tombol.textContent = 'Ulangi'; let lalu = 0;
      henti = gerakkan(60 / CEPAT, w => {
        for(let sisa = (w - lalu) * CEPAT; sisa > 1e-9; sisa -= .02){ // sikap berubah pelan-pelan; parasut mengembang sekitar 4 detik
          const dt = Math.min(.02, sisa), tuju = Math.log(1 / SIKAP[n][1] ** 2); lnk += Math.sign(tuju - lnk) * Math.min(Math.abs(tuju - lnk), dt); v += (10 - D() / M) * dt; jauh += v * dt; t += dt; }
        lalu = w; if(t - jejak[jejak.length - 1][0] > .4) jejak.push([t, v]); gambar();
        const kini = [n, Math.abs(v - 55) < 1, v >= 80, v < 6.5].join(); if(kini !== dulu){ dulu = kini; lapor(isi, {n, v, t}); }   // hanya saat keadaannya berubah, karena misi menunggu alatnya tenang
      }, () => { jalan = false; t = 60; gambar(); });
    };
    function gambar(){
      const h = D(), k = .07; let o = '', d = ''; orang.forEach((e, i) => { e.style.display = i === n ? '' : 'none'; });
      for(let i = 0; i < 4; i++){ const y = 320 - (jauh * 1.6 + i * 90) % 360, x = [24, 134, 22, 128][i]; d += `<g transform="translate(${x} ${y.toFixed(1)})"><ellipse rx="24" ry="9"/><ellipse cx="-9" cy="-6" rx="11" ry="8"/><ellipse cx="7" cy="-8" rx="13" ry="10"/></g>`; } awan.innerHTML = d;
      const y1 = n === 1 ? 108 : 132, y2 = n === 1 ? 182 : 162; if(h > 8) o += panahTepi(79, y1, 79, y1 - Math.min(116, h * k), BIRU); o += panahTepi(79, y2, 79, y2 + W * k, JINGGA);
      o += jalur(g, [...jejak, [Math.min(60, t), v]], HIJAU, 3.5) + `<circle cx="${g.X(Math.min(60, t)).toFixed(1)}" cy="${g.Y(v).toFixed(1)}" r="5" fill="${HIJAU}" stroke="var(--surface)" stroke-width="2.5"/>`;
      o += tanda(188, 240, BIRU, 'hambatan udara') + tanda(188, 260, JINGGA, `berat ${satuan(W, 'N')}`);
      atas.innerHTML = o; isiAngka(satuan(v, 'm/s'), satuan(Math.round(h / 10) * 10, 'N'));
      const kata = !t ? 'Penerjun belum melompat.' : h < .97 * W ? 'Berat masih lebih besar daripada hambatan. <b>Kecepatannya bertambah.</b>' : h < 1.03 * W ? 'Hambatan sudah sebesar berat. <b>Kecepatannya tetap.</b>' : 'Hambatan lebih besar daripada berat. <b>Kecepatannya berkurang</b>, tetapi penerjun tetap turun.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); gambar();
  });
  misi('terjun', {tetap: k => k.n === 0 && k.t > 10 && Math.abs(k.v - 55) < 1, kejar: k => k.v >= 80, buka: k => k.n === 2 && k.t > 5 && k.v < 6.5});
})();
