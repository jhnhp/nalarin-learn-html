/* Alat bab Virus dan Peranannya. Gambar sel, bakteriofag, dan cawan dirender dari contoh/blender/adegan_ipa10_virus.py.
   Pelajaran 1-4: saring, ciri, siklus. Pelajaran 5-8: gembok, sabun, hujan, jentik, cawan, antibodi, efikasi. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = TINTA, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="fill:${w};${a}">${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...nama) => { const d = el(`<div class="deret">${nama.map(t => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); return [...d.children]; };
  const garis = (d, w, t = 2, a = '') => `<path d="${d}" fill="none" style="stroke:${w}" stroke-width="${t}" stroke-linecap="round" ${a}/>`;
  const acak = n => { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); };

  /* ---------- 1. saringan: yang lebih besar dari lubangnya tertahan ---------- */
  buat('saring', isi => {
    const L = [5000, 2000, 500, 200, 50, 10], s = bidang(isi, 218, 'Cairan dituang ke saringan. Bakteri dan virus lolos atau tertahan menurut ukuran lubangnya.'), k = kendali(isi), g = geser(k, 'Lubang saringan', [0, 5, 1, 0], i => tulis(L[i]) + ' nm', segar), kata = kabar(isi);
    function segar(){
      const d = L[g.v], bak = d >= 2000, vir = d >= 200, lebar = [30, 20, 9, 6, 3.4, 1.8][g.v]; let o = `<rect x="40" y="8" width="280" height="86" rx="6" style="fill:var(--surface-2)" stroke="var(--line-2)"/><rect x="40" y="120" width="280" height="90" rx="6" style="fill:var(--surface-2)" stroke="var(--line-2)"/><rect x="34" y="96" width="292" height="22" rx="3" fill="#d8cdb8"/>`;
      for(let x = 48; x < 312; x += Math.max(lebar * 1.7, 7)) o += `<rect x="${r1(x)}" y="96" width="${lebar}" height="22" style="fill:var(--surface-2)"/>`;
      for(let i = 0; i < 5; i++){ const x = 74 + i * 52, y = bak ? 150 + 26 * (i % 2) : 82 - 34 * (i % 2); o += `<rect x="${x - 19}" y="${y - 9}" width="38" height="18" rx="9" fill="#6dbd90" stroke="#2f7a55" stroke-width="1.6" transform="rotate(${[8, -14, 4, -8, 12][i]} ${x} ${y})"/>`; }
      for(let i = 0; i < 12; i++){ const x = 56 + i * 22.5, y = vir ? 134 + 66 * acak(i + 3) : 88 - 60 * acak(i + 3) * .9; o += `<circle cx="${r1(x)}" cy="${r1(y)}" r="3.4" fill="#d9493a" stroke="#8f2a1f"/>`; }
      s.innerHTML = o + teks(48, 26, 'dituang', SAMAR, 'text-anchor:start;font-size:13px') + teks(48, 204, 'hasil saringan', SAMAR, 'text-anchor:start;font-size:13px');
      kata(bak ? 'Bakteri (hijau) dan virus (merah) sama-sama lolos. Saringannya terlalu kasar.' : vir ? 'Bakteri tertahan, tetapi virus lolos. Cairan ini masih bisa menulari daun sehat.' : 'Virus pun tertahan. Saringan sehalus ini belum ada pada zaman itu.', !bak && vir ? 'ok' : ''); lapor(isi, {bak, vir});
    }
    segar();
  });
  misi('saring', {lolos: k => !k.bak && k.vir, tahan: k => !k.vir});

  /* ---------- 3. ciri bakteri dan virus ---------- */
  buat('ciri', isi => {
    const S = [['Punya sitoplasma dan ribosom', 0, 'Ribosom adalah tempat membuat protein. Virus tidak punya, jadi meminjam milik sel.'], ['Punya asam nukleat (DNA atau RNA)', 1, 'Keduanya menyimpan informasi pembuatan dirinya.'], ['Terbungkus kapsid', 2, 'Kapsid adalah selubung protein virus.'], ['Mengolah makanan menjadi energi', 0, 'Virus tidak melakukan metabolisme sama sekali.'], ['Bisa memperbanyak diri', 1, 'Bakteri membelah sendiri. Virus hanya bisa di dalam sel inang.'], ['Bisa dikristalkan lalu tetap menulari', 2, 'Sel yang dikristalkan akan mati. Virus tidak.']];
    let n = 0, salah = 0, jadi = false; const nomor = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:0"></p>'), soal = el('<p style="font:800 21px/1.25 var(--display);text-align:center;margin:6px 0 2px;min-height:53px"></p>'); isi.append(nomor, soal); const B = deret(isi, 'Bakteri', 'Keduanya', 'Virus'), kata = kabar(isi), [lagi] = deret(isi, 'Berikutnya'); B[0].parentNode.style.justifyContent = 'center';
    B.forEach((b, i) => { b.onclick = () => { if(jadi) return; const [, kunci, sebab] = S[n]; if(i === kunci){ jadi = true; kata('Benar. ' + sebab, 'ok'); Alat.tampil(lagi.parentNode, true); lagi.textContent = n === S.length - 1 ? 'Ulangi dari awal' : 'Berikutnya'; }else{ salah++; kata('Belum tepat. Ingat, virus hanya berisi asam nukleat dan pembungkusnya.', 'no'); } lapor(isi, {habis: jadi && n === S.length - 1, salah}); }; });
    lagi.onclick = () => { if(n === S.length - 1){ n = 0; salah = 0; }else n++; jadi = false; segar(); };
    function segar(){ nomor.textContent = `Ciri ${n + 1} dari ${S.length}`; soal.textContent = S[n][0]; kata('Milik bakteri, virus, atau keduanya?'); Alat.tampil(lagi.parentNode, false); }
    segar();
  });
  misi('ciri', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 4. siklus litik dan lisogenik ---------- */
  const DNA_SEL = '#2f7a55', DNA_VIRUS = '#d9493a';
  const fag = (x, y, u, kosong, putar = 0) => `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${putar})">${gambar(kosong ? 'fag-kosong' : 'fag', -u / 2, -u, u, u)}</g>`;   // (x, y) ujung ekornya
  const lingkar = (x, y, rx, ry, profag) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="none" stroke="${DNA_SEL}" stroke-width="${rx > 24 ? 4 : 3}"/>` + (profag ? `<path d="M${r1(x + rx * .34)} ${r1(y - ry * .94)}A${rx} ${ry} 0 0 1 ${r1(x + rx * .985)} ${r1(y - ry * .17)}" fill="none" stroke="${DNA_VIRUS}" stroke-width="${rx > 24 ? 6 : 4}"/>` : '');
  const ulir = (x, y, w = 26) => `<path d="M${x - w / 2} ${y}q${w / 8} -9 ${w / 4} 0t${w / 4} 0t${w / 4} 0t${w / 4} 0" fill="none" stroke="${DNA_VIRUS}" stroke-width="3" stroke-linecap="round"/>`;
  buat('siklus', isi => {
    const LITIK = [['Pelekatan', 'Serabut ekornya menempel pada reseptor yang cocok di permukaan bakteri.'], ['Penetrasi', 'DNA virus (merah) masuk ke dalam sel. Kapsidnya tertinggal di luar.'], ['Sintesis', 'DNA bakteri dirusak. Sel dipaksa membuat salinan DNA dan bagian tubuh virus.'], ['Perakitan', 'Bagian-bagian itu dirakit menjadi virus baru.'], ['Lisis', 'Sel pecah. Virus baru keluar dan siap menulari sel lain.']], LISO = [LITIK[0], LITIK[1], ['Penggabungan', 'DNA virus menyisip ke DNA bakteri. Bentuk ini disebut <b>profag</b>. Selnya tetap hidup.']];
    let jalur = 0, t = 0, sel = 1, pemicu = false; const pilih = segmen(isi, 'Pilih siklus', ['Siklus litik', 'Siklus lisogenik'], i => { jalur = i; ulang(); }), s = bidang(isi, 232, 'Sel bakteri yang diserang bakteriofag, tahap demi tahap'); s.style.marginTop = '10px'; const [maju, picu, lagi] = deret(isi, 'Lanjut', 'Beri pemicu', 'Ulang'), kata = kabar(isi);
    const ulang = () => { t = 0; sel = 1; pemicu = false; segar(); }; lagi.onclick = ulang;
    maju.onclick = () => { if(jalur && !pemicu && t === 2){ if(sel < 8) sel *= 2; }else if(t < 4) t++; segar(); }; picu.onclick = () => { pemicu = true; sel = 1; t = 2; segar(); };
    function segar(){
      const laten = jalur && !pemicu && t >= 2, X = 60, Y = 88, sl = a => gambar('sel-bakteri', X, Y, 240, 120, a); let o = '', judul, uraian;
      if(laten && sel > 1){ const kol = sel === 2 ? 2 : sel === 4 ? 2 : 4, br = sel / kol, w = kol === 2 ? 160 : 84, h = w / 2, dx = kol === 2 ? 170 : 88, dy = Math.max(h + 12, 76); for(let i = 0; i < sel; i++){ const x = 180 + (i % kol - (kol - 1) / 2) * dx, y = 132 + (Math.floor(i / kol) - (br - 1) / 2) * dy; o += gambar('sel-bakteri', x - w / 2, y - h / 2, w, h) + lingkar(x, y, w * .2, h * .2, true); } judul = `${sel} sel, ${sel} profag`; uraian = sel === 8 ? 'Setiap sel anak mewarisi DNA virus, padahal belum ada satu sel pun yang pecah.' : 'Sel membelah, dan DNA virus ikut disalin ke setiap sel anak.'; }
      else{
        if(t < 4) o += sl(''); if(t === 0) o += lingkar(180, 152, 44, 22) + fag(180, 98, 78); if(t >= 1 && t < 4) o += fag(180, 98, 78, true);
        if(t === 1) o += lingkar(214, 160, 36, 18) + ulir(150, 132, 40) + garis('M180 100V122', DNA_VIRUS, 3);
        if(t === 2 && laten) o += lingkar(180, 152, 48, 24, true) + teks(262, 126, 'profag', DNA_VIRUS);
        if(t === 2 && !laten) for(let i = 0; i < 7; i++){ const x = 98 + i * 27, y = i % 2 ? 128 : 172; o += ulir(x, y, 24) + `<path d="M${x} ${y + (i % 2 ? 14 : -30)}l8 5v9l-8 5l-8 -5v-9Z" fill="#4a7fe0" stroke="#2b56b0"/><path d="M${x - 6} ${150}l${i % 2 ? 7 : 4} ${i % 3 - 1}" stroke="${DNA_SEL}" stroke-width="3" stroke-linecap="round"/>`; }
        if(t === 3) for(let i = 0; i < 10; i++) o += fag(92 + (i % 5) * 44, 146 + Math.floor(i / 5) * 48, 44);
        if(t === 4){ o += `<path d="M126 206H118Q64 206 64 148T118 92L128 104L112 122L132 138L110 154L130 172L114 188Z M236 92H242Q296 92 296 148T242 206L230 192L248 176L228 160L250 142L230 124L246 108Z" fill="#bfe6cf" fill-opacity=".8" stroke="${DNA_SEL}" stroke-width="4" stroke-linejoin="round"/>`; [[180, 118, 0], [152, 158, -24], [208, 156, 30], [180, 200, 8], [40, 110, -50], [322, 110, 48], [92, 74, -28], [268, 72, 30], [34, 214, -14], [328, 216, 16], [180, 66, 0]].forEach(([x, y, p]) => { o += fag(x, y, 46, false, p); }); }
        [judul, uraian] = (jalur && !pemicu ? LISO : LITIK)[Math.min(t, 4)]; judul = `${pemicu ? 'Beralih ke litik · ' : ''}${t + 1}. ${judul}`; if(pemicu && t === 2) uraian = 'Pemicu seperti sinar UV membuat profag lepas dari DNA bakteri, lalu tahap sintesis dimulai.';
      }
      s.innerHTML = teks(180, 16, judul, TINTA, 'font-size:16px;font-weight:800') + `<g transform="translate(0 6)">${o}</g>`; kata(uraian, t === 4 ? 'ok' : ''); maju.disabled = t === 4 || laten && sel === 8; maju.textContent = laten ? 'Sel membelah' : 'Lanjut'; Alat.tampil(picu, laten); lapor(isi, {jalur, t, sel, pemicu});
    }
    pilih(0); segar();
  });
  misi('siklus', {litik: k => k.jalur === 0 && k.t === 4, delapan: k => k.jalur === 1 && k.sel === 8, beralih: k => k.pemicu && k.t === 4});

  /* ---------- 5. protein permukaan dan reseptor: bentuk kunci dan gembok ---------- */
  buat('gembok', isi => {
    const KUNCI = [['HIV', 0, '#8a5ad0'], ['Koronavirus', 1, '#d9493a'], ['Bakteriofag T4', 2, '#4a7fe0'], ['Mosaik tembakau', 3, '#37a06b']], SEL = [['Sel T manusia', 0, 'CD4'], ['Sel paru manusia', 1, 'ACE2'], ['Bakteri <i>E. coli</i>', 2, 'reseptor bakteri']]; let v = 3, c = 0; const coba = new Set(), tolak = new Set();
    const pv = segmen(isi, 'Pilih virus', KUNCI.map(x => x[0]), i => { v = i; segar(); }), pc = segmen(isi, 'Pilih sel', SEL.map(x => x[0].replace(/<[^>]+>/g, '')), i => { c = i; segar(); }); isi.lastChild.style.marginTop = '10px'; const s = bidang(isi, 200, 'Virus dengan protein permukaan di atas, dan membran sel dengan reseptor di bawah'); s.style.marginTop = '10px'; const kata = kabar(isi);
    // bentuk ujung selebar 24: segitiga, setengah lingkaran, kotak, zigzag; digambar ke bawah dari (x, y)
    const ujung = [(x, y) => `M${x - 12} ${y}L${x} ${y + 20}L${x + 12} ${y}Z`, (x, y) => `M${x - 12} ${y}A12 14 0 0 0 ${x + 12} ${y}Z`, (x, y) => `M${x - 9} ${y}V${y + 16}H${x + 9}V${y}Z`, (x, y) => `M${x - 12} ${y}L${x - 9} ${y + 18}L${x} ${y + 5}L${x + 9} ${y + 18}L${x + 12} ${y}Z`];
    function segar(){
      const [nama, k, w] = KUNCI[v], [selnya, g, reseptor] = SEL[c], sel = selnya[0].toLowerCase() + selnya.slice(1), cocok = k === g, y = cocok ? 116 : 96, X = [96, 152, 208, 264]; if(cocok) coba.add(v); if(v === 3) tolak.add(c);
      let o = `<rect x="20" y="138" width="320" height="54" rx="10" fill="#f0b98a" fill-opacity=".55" stroke="#b8743c" stroke-width="2"/>` + X.map(x => `<path d="M${x - 18} 118H${x + 18}V146H${x - 18}Z" fill="#b8743c"/><path d="${ujung[g](x, 117)}" style="fill:var(--surface)"/>`).join('') + `<ellipse cx="180" cy="${y - 52}" rx="112" ry="38" fill="${w}" fill-opacity=".25" stroke="${w}" stroke-width="3"/>` + X.map(x => `<path d="M${x} ${y - 24}V${y}" stroke="${w}" stroke-width="7"/><path d="${ujung[k](x, y)}" fill="${w}"/>`).join('');
      s.innerHTML = o + teks(180, y - 47, nama, TINTA, 'font-size:16px') + teks(180, 180, `reseptor: ${reseptor}`, TINTA);
      kata(cocok ? `Cocok. ${nama} bisa menempel dan masuk ke ${sel}.` : v === 3 ? `Protein permukaannya tidak cocok dengan reseptor ${sel}, jadi virusnya tidak bisa masuk.` : `Tidak cocok. ${nama} tidak bisa menempel di ${sel}.`, cocok ? 'ok' : ''); lapor(isi, {coba: [...coba], tolak: [...tolak]});
    }
    pv(3); pc(0); segar();
  });
  misi('gembok', {pasang: k => k.coba.length === 3, tembakau: k => k.tolak.length === 3});

  /* ---------- 5b. sabun dan amplop lemak ---------- */
  buat('sabun', isi => {
    let ber = 0; const pilih = segmen(isi, 'Pilih virus', ['Beramplop', 'Tanpa amplop'], i => { ber = i; g.v = 0; segar(); }), s = bidang(isi, 226, 'Virus di kulit yang dikelilingi molekul sabun'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Molekul sabun', [0, 40, 1, 0], v => tulis(v), segar), kata = kabar(isi);
    const lemak = (x, y, a, w, ekor) => { const c = Math.cos(a), d = Math.sin(a); return `<path d="M${r1(x)} ${r1(y)}l${r1(-c * ekor - d * 2)} ${r1(-d * ekor + c * 2)}M${r1(x)} ${r1(y)}l${r1(-c * ekor + d * 2)} ${r1(-d * ekor - c * 2)}" stroke="${w}" stroke-width="1.6"/><circle cx="${r1(x)}" cy="${r1(y)}" r="4.2" fill="${w}"/>`; };
    function segar(){
      const n = g.v, pecah = !ber && n >= 26, lepas = n >= 14, cy = lepas ? 92 : 124, cx = 180; let o = `<path d="M0 196Q90 186 180 194T360 192V226H0Z" fill="#e2b08a" stroke="#b57f57" stroke-width="2"/>`;
      if(!ber) for(let i = 0; i < 40; i++){ const a = i / 40 * 2 * Math.PI, bolong = pecah && (i % 10 < 5), R = 62 + (pecah ? 12 * acak(i) + 8 : 0); if(!bolong) o += lemak(cx + R * Math.cos(a), cy + R * Math.sin(a), a, '#d98a2b', 11); if(i % 5 === 2 && !bolong) o += `<path d="M${r1(cx + (R + 4) * Math.cos(a))} ${r1(cy + (R + 4) * Math.sin(a))}L${r1(cx + (R + 15) * Math.cos(a))} ${r1(cy + (R + 15) * Math.sin(a))}" stroke="#c8372d" stroke-width="5" stroke-linecap="round"/>`; }
      else o += `<path d="${Array.from({length: 6}, (_, i) => { const a = i * Math.PI / 3 - Math.PI / 2; return (i ? 'L' : 'M') + r1(cx + 50 * Math.cos(a)) + ' ' + r1(cy + 50 * Math.sin(a)); }).join('')}Z" fill="#4a7fe0" fill-opacity=".3" stroke="#2b56b0" stroke-width="7" stroke-linejoin="round"/>`;
      o += pecah ? garis(`M${cx - 20} ${cy}q14 -26 30 0t34 6q20 26 44 10t38 22`, DNA_VIRUS, 4) : garis(`M${cx - 28} ${cy}q8 -20 16 0t16 0t16 0t12 0`, DNA_VIRUS, 4);
      for(let i = 0; i < n; i++){ const a = i * 2.39996, R = (ber ? 64 : pecah ? 74 : 78) + (i % 3) * 5 + (i > 26 ? 12 : 0), x = cx + R * Math.cos(a), y = cy + R * Math.sin(a); if(y < 184) o += lemak(x, y, ber ? a + Math.PI * (i % 2) : a, '#2f9f98', 13); }
      s.innerHTML = o + teks(180, 218, 'kulit', '#6b3f1f', 'stroke:none'); kata(n === 0 ? (ber ? 'Virus ini hanya punya kapsid protein.' : 'Amplopnya tersusun dari lemak (jingga), dengan protein duri merah.') : pecah ? 'Ekor sabun menyelip di antara lemak sampai amplopnya robek. Virusnya rusak.' : ber && lepas ? 'Kapsid proteinnya tidak pecah, tetapi virusnya terangkat dari kulit dan terbawa air.' : lepas ? 'Virus terangkat dari kulit. Tambah lagi sabunnya.' : 'Ekor sabun yang suka lemak mulai menyusup.', pecah || ber && lepas ? 'ok' : ''); lapor(isi, {ber, n, pecah, lepas});
    }
    pilih(0); segar();
  });
  misi('sabun', {robek: k => k.pecah, angkat: k => k.ber === 1 && k.lepas});

  /* ---------- 6. curah hujan dan kasus DBD (angka contoh); kasus tertinggal dua bulan ---------- */
  const BULAN = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'], HUJAN = [310, 340, 280, 190, 120, 80, 50, 40, 70, 130, 210, 290], KASUS = [64, 88, 92, 103, 85, 58, 37, 23, 16, 13, 20, 40];
  buat('hujan', isi => {
    const s = bidang(isi, 210, 'Batang curah hujan dan garis kasus demam berdarah selama dua belas bulan'), k = kendali(isi), g = geser(k, 'Geser kasus ke kiri', [0, 4, 1, 0], v => v ? v + ' bulan' : 'belum digeser', segar), angka = hasil(isi, ['Puncak hujan', 'Puncak kasus asli']), kata = kabar(isi);
    function segar(){
      const n = g.v, X = i => 34 + i * 27, Y = v => 176 - v * .42; let o = garis('M16 176H350', TINTA, 1.8); HUJAN.forEach((h, i) => { o += `<rect x="${X(i) - 10}" y="${r1(Y(h))}" width="20" height="${r1(176 - Y(h))}" rx="3" style="fill:var(--w-d)" fill-opacity=".45"/>` + teks(X(i), 194, BULAN[i], SAMAR, 'font-size:13px;font-weight:600'); });
      const P = KASUS.map((c, i) => [X(i - n), Y(c * 3.3)]).filter(p => p[0] > 20); o += garis(P.map((p, i) => (i ? 'L' : 'M') + r1(p[0]) + ' ' + r1(p[1])).join(''), J, 3.4) + P.map(p => `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="4.5" style="fill:${J}" stroke="var(--surface)" stroke-width="1.5"/>`).join(''); s.innerHTML = o + teks(350, 16, 'curah hujan', D, 'text-anchor:end') + teks(350, 34, 'kasus DBD', J, 'text-anchor:end');
      const beda = HUJAN.reduce((t, h, i) => i + n < 12 ? t + Math.abs(h - KASUS[i + n] * 3.3) : t, 0) / (12 - n); angka('Februari', 'April'); kata(n === 2 ? 'Bentuknya berimpit. Kasus mengikuti hujan kira-kira dua bulan kemudian.' : beda < 60 ? 'Sudah dekat, tetapi puncaknya belum bertemu.' : 'Puncaknya belum bertemu.', n === 2 ? 'ok' : ''); lapor(isi, {n});
    }
    segar();
  });
  misi('hujan', {cocok: k => k.n === 2});

  /* ---------- 6b. menguras bak: telur menjadi nyamuk dalam 8 hari (contoh, dalam rentang 7-10 hari) ---------- */
  buat('jentik', isi => {
    const s = bidang(isi, 158, 'Garis waktu 30 hari. Setiap kelompok telur menjadi nyamuk setelah 8 hari kalau baknya tidak dikuras.'), k = kendali(isi), g = geser(k, 'Bak dikuras setiap', [3, 30, 1, 20], v => v + ' hari', segar), angka = hasil(isi, ['Dikuras', 'Kelompok jadi nyamuk']), kata = kabar(isi);
    function segar(){
      const n = g.v, X = d => 18 + d * 10.8; let o = garis(`M${X(0)} 124H${X(30)}`, TINTA, 1.8), jadi = 0; for(let d = 0; d <= 30; d += 5) o += garis(`M${X(d)} 120v8`, TINTA, 1.4) + teks(X(d), 146, d, SAMAR, 'font-size:13px;font-weight:600');
      for(let t = 0, b = 0; t <= 20; t += 2, b++){ const kuras = (Math.floor(t / n) + 1) * n, mati = kuras < t + 8, akhir = mati ? kuras : t + 8, y = 18 + (b % 5) * 20; o += garis(`M${r1(X(t))} ${y}H${r1(X(akhir))}`, mati ? SAMAR : J, 5) + `<circle cx="${r1(X(t))}" cy="${y}" r="4" style="fill:${mati ? SAMAR : J}"/>`; if(mati) o += garis(`M${r1(X(akhir) - 4)} ${y - 5}l8 10m0 -10l-8 10`, H, 2.4); else{ jadi++; o += `<circle cx="${r1(X(akhir))}" cy="${y}" r="7.5" style="fill:${J}" stroke="var(--surface)" stroke-width="2"/>`; } }
      let kali = 0; for(let d = n; d <= 30; d += n){ kali++; o += garis(`M${r1(X(d))} 8V124`, H, 2, 'stroke-dasharray="4 4"'); } s.innerHTML = o; angka(kali + ' kali', jadi + ' dari 11'); kata(jadi === 0 ? 'Tidak ada yang sempat menjadi nyamuk, karena jaraknya lebih pendek dari 8 hari.' : 'Bulatan jingga adalah telur yang sempat menjadi nyamuk sebelum baknya dikuras.', jadi === 0 ? 'ok' : ''); lapor(isi, {n, jadi});
    }
    segar();
  });
  misi('jentik', {nol: k => k.jadi === 0, jarang: k => k.jadi === 0 && k.n >= 7});

  /* ---------- 7. bakteriofag di cawan penuh bakteri; plak melebar 1,1 satuan tiap jam ---------- */
  buat('cawan', isi => {
    const TITIK = [[-34, -22], [40, 18], [-18, 46], [34, -46], [-62, 24], [4, -2]]; let jam = 0, plak = []; const s = bidang(isi, 232, 'Cawan berisi lapisan bakteri. Di tempat bakteriofag diteteskan, bakterinya habis.'), [tetes, tunggu, ulang] = deret(isi, 'Teteskan fag', 'Tunggu 2 jam', 'Ulang'), angka = hasil(isi, ['Waktu', 'Bakteri tersisa']), kata = kabar(isi); let sisa = 1;
    tetes.onclick = () => { if(plak.length < 6){ plak.push([...TITIK[plak.length], 0]); segar(); } }; tunggu.onclick = () => { if(jam < 24){ jam += 2; plak.forEach(p => { p[2] = Math.min(44, p[2] + 6); }); segar(); } }; ulang.onclick = () => { jam = 0; plak = []; segar(); };
    function segar(){
      let habis = 0, semua = 0; for(let x = -92; x <= 92; x += 4) for(let y = -92; y <= 92; y += 4) if(x * x + y * y <= 92 * 92){ semua++; if(plak.some(p => (x - p[0]) ** 2 + (y - p[1]) ** 2 <= p[2] ** 2)) habis++; } sisa = 1 - habis / semua;
      s.innerHTML = `<defs><clipPath id="cw"><circle cx="180" cy="114" r="99"/></clipPath></defs>` + gambar('cawan', 72, 6, 216, 216) + `<g clip-path="url(#cw)">` + plak.map(p => `<circle cx="${180 + p[0]}" cy="${114 + p[1]}" r="${p[2]}" fill="#8a6f3a" fill-opacity=".62"/>`).join('') + '</g>' + plak.map(p => p[2] ? '' : `<circle cx="${180 + p[0]}" cy="${114 + p[1]}" r="6" fill="#4a7fe0" stroke="#fff" stroke-width="2"/>`).join('');
      angka(jam + ' jam', tulis(sisa * 100) + '%'); kata(!plak.length && jam ? 'Tanpa bakteriofag, lapisan bakterinya tetap utuh.' : !plak.length ? 'Lapisan krem adalah jutaan bakteri. Teteskan bakteriofag di atasnya.' : plak.every(p => !p[2]) ? 'Tetesan biru berisi bakteriofag. Tunggu beberapa jam.' : `Bercak gelap adalah tempat bakterinya pecah. Bagian ini disebut plak.`, sisa <= .5 ? 'ok' : ''); lapor(isi, {jam, n: plak.length, sisa});
    }
    segar();
  });
  misi('cawan', {kontrol: k => k.n === 0 && k.jam >= 6, separuh: k => k.sisa <= .5});

  /* ---------- 8. antibodi pada pertemuan pertama dan sesudah divaksin (kurva contoh) ---------- */
  buat('antibodi', isi => {
    let vak = 0; const pilih = segmen(isi, 'Pilih keadaan', ['Belum divaksin', 'Sudah divaksin'], i => { vak = i; segar(); }), s = bidang(isi, 212, 'Jumlah virus dan antibodi dari hari ke hari setelah virus masuk'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Hari setelah virus masuk', [0, 20, 1, 0], v => 'hari ke-' + v, segar), kata = kabar(isi);
    const anti = d => vak ? 96 / (1 + Math.exp(-(d - 3) * 1.5)) : 78 / (1 + Math.exp(-(d - 11) * .9)), virus = d => { let v = 4; for(let t = 0; t < d; t += .1){ const a = anti(t); v += v * (.62 * (1 - v / 100) - a * .022) * .1; } return Math.max(0, v); };
    function segar(){
      const X = d => 30 + d * 15.6, Y = v => 172 - v * 1.45, h = g.v, kurva = (f, w) => { let p = ''; for(let d = 0; d <= h + 1e-9; d += .25) p += (d ? 'L' : 'M') + r1(X(d)) + ' ' + r1(Y(f(d))); return garis(p, w, 3.6) + `<circle cx="${r1(X(h))}" cy="${r1(Y(f(h)))}" r="5" style="fill:${w}" stroke="var(--surface)" stroke-width="1.5"/>`; }; let o = garis('M30 172H348M30 172V14', TINTA, 1.8) + garis(`M30 ${Y(50)}H348`, SAMAR, 1.4, 'stroke-dasharray="4 5"') + teks(346, Y(50) - 6, 'cukup untuk melawan', SAMAR, 'text-anchor:end;font-size:13px;font-weight:600'); for(let d = 0; d <= 20; d += 5) o += teks(X(d), 190, d, SAMAR, 'font-size:13px;font-weight:600');
      s.innerHTML = o + kurva(virus, J) + kurva(anti, D) + teks(346, 208, 'hari', SAMAR, 'text-anchor:end;font-size:13px') + teks(40, 20, 'antibodi', D, 'text-anchor:start') + teks(110, 20, 'virus', J, 'text-anchor:start');
      const cukup = anti(h) >= 50, baru = cukup && anti(h - 1) < 50; kata(h === 0 ? 'Virus baru masuk. Geser harinya.' : cukup ? `Antibodinya sudah cukup${baru ? ', tepat mulai hari ini' : ''}. Jumlah virus ${virus(h) < 3 ? 'hampir habis' : 'menurun'}.` : vak ? 'Sel pengingat mengenali virusnya, jadi antibodi segera dibuat.' : 'Tubuh belum pernah bertemu virus ini. Antibodinya belum cukup.', cukup ? 'ok' : ''); lapor(isi, {vak, baru});
    }
    pilih(0); segar();
  });
  misi('antibodi', {lambat: k => !k.vak && k.baru, cepat: k => k.vak === 1 && k.baru});

  /* ---------- 8b. efikasi; tiap kelompok 500 orang ---------- */
  buat('efikasi', isi => {
    const s = bidang(isi, 150, 'Dua kelompok masing-masing 500 orang. Titik jingga adalah yang terinfeksi, satu titik mewakili 5 orang.'), k = kendali(isi), a = geser(k, 'Terinfeksi, kelompok vaksin', [0, 100, 5, 40], v => v + ' orang', segar), b = geser(k, 'Terinfeksi, kelompok plasebo', [5, 100, 5, 50], v => v + ' orang', segar), angka = hasil(isi, ['Persen vaksin', 'Persen plasebo', 'Efikasi']), kata = kabar(isi);
    function segar(){
      const titik = (x0, n) => Array.from({length: 100}, (_, i) => { const urut = (i * 37) % 100; return `<circle cx="${x0 + (i % 10) * 14.5}" cy="${34 + Math.floor(i / 10) * 11.6}" r="4.4" style="fill:${urut < n / 5 ? J : D}" fill-opacity="${urut < n / 5 ? 1 : .3}"/>`; }).join(''); s.innerHTML = teks(83, 18, 'Vaksin') + teks(277, 18, 'Plasebo') + titik(18, a.v) + titik(212, b.v);
      const p = a.v / 5, q = b.v / 5, e = (q - p) / q * 100; angka(tulis(p) + '%', tulis(q) + '%', tulis(e, Number.isInteger(+e.toFixed(6)) ? 0 : 1) + '%'); kata(e > 0 ? `(${tulis(q)}% − ${tulis(p)}%) : ${tulis(q)}% = ${tulis(e, Number.isInteger(+e.toFixed(6)) ? 0 : 1)}%. Sebesar itu kasusnya berkurang dibandingkan plasebo.` : e === 0 ? 'Kedua kelompok sama saja. Vaksinnya tidak melindungi.' : 'Kelompok vaksin malah lebih banyak terinfeksi.', e >= 50 ? 'ok' : ''); lapor(isi, {e: +e.toFixed(4)});
    }
    segar();
  });
  misi('efikasi', {sembilan: k => k.e === 90, nol: k => k.e === 0, tujuhlima: k => k.e === 75});
})();
