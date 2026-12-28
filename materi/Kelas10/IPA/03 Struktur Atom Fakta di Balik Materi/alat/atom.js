/* Alat bab Struktur Atom. Tabung dan nyala dirender dari contoh/blender/adegan_ipa10_atom.py.
   Pelajaran 1-4: katode, hambur, rakit, ubah, rerata. Pelajaran 5-6: nyala, loncat, kulit. Pelajaran 8-11: ramal, tabel, tren, tarik. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = TINTA, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="fill:${w};${a}">${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...nama) => { const d = el(`<div class="deret">${nama.map(t => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); return [...d.children]; };
  const garis = (d, w, t = 2, a = '') => `<path d="${d}" fill="none" style="stroke:${w}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
  const SIMBOL = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split(' ');
  const NAMA = 'Hidrogen,Helium,Litium,Berilium,Boron,Karbon,Nitrogen,Oksigen,Fluorin,Neon,Natrium,Magnesium,Aluminium,Silikon,Fosfor,Belerang,Klorin,Argon,Kalium,Kalsium,Skandium,Titanium,Vanadium,Kromium,Mangan,Besi,Kobalt,Nikel,Tembaga,Seng,Galium,Germanium,Arsen,Selenium,Bromin,Kripton,Rubidium,Stronsium,Itrium,Zirkonium,Niobium,Molibdenum,Teknesium,Rutenium,Rodium,Paladium,Perak,Kadmium,Indium,Timah,Antimon,Telurium,Iodin,Xenon,Sesium,Barium,Lantanum,Serium,Praseodimium,Neodimium,Prometium,Samarium,Europium,Gadolinium,Terbium,Disprosium,Holmium,Erbium,Tulium,Iterbium,Lutesium,Hafnium,Tantalum,Wolfram,Renium,Osmium,Iridium,Platina,Emas,Raksa,Talium,Timbal,Bismut,Polonium,Astatin,Radon,Fransium,Radium,Aktinium,Torium,Protaktinium,Uranium,Neptunium,Plutonium,Amerisium,Kurium,Berkelium,Kalifornium,Einsteinium,Fermium,Mendelevium,Nobelium,Lawrensium,Ruterfordium,Dubnium,Seaborgium,Bohrium,Hasium,Meitnerium,Darmstadtium,Roentgenium,Kopernisium,Nihonium,Flerovium,Moskovium,Livermorium,Tenesin,Oganeson'.split(',');
  const ROMAWI = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  // konfigurasi per kulit menurut aturan buku (golongan utama): kulit terakhir paling banyak 8, sisanya memakai jumlah kulit sebelumnya
  const susun = z => { const k = []; let sisa = z; for(let n = 1; sisa > 0; n++){ const muat = 2 * n * n; let isi = Math.min(sisa, muat); if(isi === sisa && isi > 8) isi = [32, 18, 8].find(v => v < sisa || v === sisa && v === 8); k.push(isi); sisa -= isi; } return k; };
  // atom Bohr dari depan: inti berisi angka, kulit, dan elektronnya
  const atom = (cx, cy, kulit, isiInti, {r0 = 34, jarak = 17, warnaAkhir = J, rInti = 22} = {}) => kulit.map((n, i) => { const r = r0 + i * jarak, akhir = i === kulit.length - 1; return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" style="stroke:var(--line-2)" stroke-width="1.6"/>` + Array.from({length: n}, (_, j) => { const a = 2 * Math.PI * j / n - Math.PI / 2 + i * .35; return `<circle cx="${r1(cx + r * Math.cos(a))}" cy="${r1(cy + r * Math.sin(a))}" r="${n > 12 ? 3.6 : 4.8}" style="fill:${akhir ? warnaAkhir : D}" stroke="var(--surface)" stroke-width="1"/>`; }).join(''); }).join('') + `<circle cx="${cx}" cy="${cy}" r="${rInti}" fill="#d9493a"/>` + isiInti.map((t, i) => `<text x="${cx}" y="${cy + 5 + (i - (isiInti.length - 1) / 2) * 14}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">${t}</text>`).join('');

  /* ---------- 1. sinar katode di antara dua pelat; gambar tabung 1 satuan Blender = 10 satuan SVG ---------- */
  buat('katode', isi => {
    const s = bidang(isi, 150, 'Tabung sinar katode dari samping. Sinar melewati dua pelat bermuatan lalu mengenai layar.'), [, atas] = lapis(s, gambar('tabung-katode', 0, 5, 360, 140)), k = kendali(isi), g = geser(k, 'Tegangan pelat', [-10, 10, 1, 0], v => v ? `pelat ${v > 0 ? 'atas' : 'bawah'} positif, ${tulis(Math.abs(v) * 20)} V` : 'tidak bermuatan', segar), kata = kabar(isi);
    function segar(){
      const v = g.v, y0 = 75, a = v * .0005, xa = 144, xb = 204, xc = 319; let d = `M56 ${y0}H${xa}`; for(let x = xa; x <= xb; x += 6) d += `L${x} ${r1(y0 - a * (x - xa) ** 2 / 2)}`; const yb = y0 - a * 60 * 60 / 2, m = a * 60, yc = yb - m * (xc - xb); d += `L${xc} ${r1(yc)}`;
      atas.innerHTML = garis(d, '#35c46a', 3.4) + `<circle cx="${xc}" cy="${r1(yc)}" r="6" fill="#8dffb0" stroke="#1f8a48" stroke-width="2"/>` + teks(174, 38, v ? (v > 0 ? '+ + +' : '− − −') : '0', v > 0 ? 'var(--bad)' : v < 0 ? D : SAMAR) + teks(174, 122, v ? (v > 0 ? '− − −' : '+ + +') : '0', v > 0 ? D : v < 0 ? 'var(--bad)' : SAMAR) + teks(34, 122, 'katode', SAMAR, 'font-size:13px') + teks(318, 146, 'layar', SAMAR, 'font-size:13px');
      kata(v ? `Sinarnya berbelok ke ${v > 0 ? 'atas' : 'bawah'}, mendekati pelat positif.` : 'Pelatnya tidak bermuatan, jadi sinarnya lurus.', v ? 'ok' : ''); lapor(isi, {v});
    }
    segar();
  });
  misi('katode', {atas: k => k.v >= 5, bawah: k => k.v <= -5});

  /* ---------- 2. satu partikel alfa ditembakkan ke satu atom. Hamburan Coulomb: tan(sudut/2) = d/(2b) ---------- */
  buat('hambur', isi => {
    const SKALA = 34; let model = 0; const pilih = segmen(isi, 'Pilih model atom', ['Model inti', 'Roti kismis'], i => { model = i; segar(); }), s = bidang(isi, 222, 'Lintasan partikel alfa yang lewat di dekat inti atom emas'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Geser bidikan', [-100, 100, 1, 70], v => v ? `${tulis(Math.abs(v))} dari tengah` : 'tepat ke tengah', segar), angka = hasil(isi, ['Berbelok']), kata = kabar(isi);
    function segar(){
      const b = g.v, cx = 200, cy = 111; let P = [], sudut;
      if(model){ const c = Math.sign(b) * Math.min(1, Math.abs(b) / 70) * .02; for(let x = 0; x <= 360; x += 12) P.push([x, cy - b - Math.max(0, x - cx) * c]); sudut = Math.abs(c) * 57.3; }
      else{   // gaya tolak sebanding 1/r²; energi awal v = 1, jarak terdekat saat tepat ke tengah = SKALA
        let x = -cx, y = b || 1e-4, vx = 1, vy = 0; for(let n = 0; n < 9000; n++){ const r = Math.hypot(x, y), dt = Math.min(1, r * r / 900), f = SKALA / 2 / (r * r * r); vx += f * x * dt; vy += f * y * dt; x += vx * dt; y += vy * dt; if(n % 5 === 0 || r < 60) P.push([cx + x, cy - y]); if(x > 165 || x < -205 || Math.abs(y) > 125) break; } sudut = Math.abs(Math.atan2(vy, vx)) * 180 / Math.PI; }
      const inti = model ? `<circle cx="${cx}" cy="${cy}" r="88" fill="#e8b27a" fill-opacity=".45" stroke="#c98a4a" stroke-width="2"/>` + Array.from({length: 14}, (_, i) => `<circle cx="${r1(cx + 22 * Math.sqrt(i + 1) * Math.cos(i * 2.4))}" cy="${r1(cy + 22 * Math.sqrt(i + 1) * Math.sin(i * 2.4))}" r="4.5" style="fill:var(--w-d)"/>`).join('') : `<circle cx="${cx}" cy="${cy}" r="88" fill="none" style="stroke:var(--line-2)" stroke-width="2" stroke-dasharray="5 5"/><circle cx="${cx}" cy="${cy}" r="5" fill="#d9493a"/>`;
      const u = P[P.length - 1], t = P[Math.max(0, P.length - 6)], arah = Math.atan2(u[1] - t[1], u[0] - t[0]) * 180 / Math.PI, ujung = [Math.min(352, Math.max(8, u[0])), Math.min(214, Math.max(8, u[1]))];
      s.innerHTML = `<rect width="360" height="222" rx="12" style="fill:var(--surface-2)"/>` + inti + garis(P.map((p, i) => (i ? 'L' : 'M') + r1(p[0]) + ' ' + r1(p[1])).join(''), J, 3.4) + `<path d="M8 0L-7 7V-7Z" transform="translate(${r1(ujung[0])} ${r1(ujung[1])}) rotate(${r1(arah)})" style="fill:${J}"/>` + teks(12, 208, 'partikel alfa datang dari kiri', SAMAR, 'text-anchor:start;font-size:13px');
      angka(tulis(sudut) + '°'); kata(model ? 'Muatan positifnya tersebar, jadi dorongannya selalu lemah. Tidak ada yang bisa berbalik.' : sudut > 150 ? 'Partikelnya berbalik! Muatan positif dan massanya harus terkumpul di satu titik kecil.' : sudut > 30 ? 'Lewat dekat inti, jadi berbelok tajam.' : sudut > 8 ? 'Agak jauh dari inti, jadi berbelok sedikit.' : 'Lewat jauh dari inti, jadi hampir lurus.', !model && sudut > 150 ? 'ok' : ''); lapor(isi, {model, b, sudut});
    }
    pilih(0); segar();
  });
  misi('hambur', {tajam: k => !k.model && k.sudut >= 60 && k.sudut < 150, balik: k => !k.model && k.sudut >= 150, roti: k => k.model === 1 && k.b === 0});

  /* ---------- 3. merakit atom dari proton, neutron, dan elektron ---------- */
  const rakit = (isi, awal, maks, cerita) => {
    const s = bidang(isi, 196, 'Atom dengan inti di tengah dan elektron di kulitnya'), k = kendali(isi), G = [['Proton', awal[0], 1, maks[0]], ['Neutron', awal[1], 0, maks[1]], ['Elektron', awal[2], 0, maks[2]]].map(([t, v, a, b]) => geser(k, t, [a, b, 1, v], n => tulis(n), segar)), kata = kabar(isi);
    function segar(){
      const [p, n, e] = G.map(x => x.v), m = p - e, A = p + n, tanda = m ? (Math.abs(m) > 1 ? Math.abs(m) : '') + (m > 0 ? '+' : '−') : '', sim = SIMBOL[p - 1];
      s.innerHTML = atom(112, 98, susun(e), [`${p} p`, `${n} n`], {jarak: 21}) + `<g style="fill:var(--ink)" font-family="var(--display)" font-weight="800"><text x="284" y="112" text-anchor="middle" font-size="58">${sim}</text><text x="${sim.length > 1 ? 242 : 256}" y="78" text-anchor="end" font-size="20">${A}</text><text x="${sim.length > 1 ? 242 : 256}" y="122" text-anchor="end" font-size="20">${p}</text><text x="${sim.length > 1 ? 326 : 312}" y="78" font-size="20">${tanda}</text></g>` + teks(284, 150, NAMA[p - 1], SAMAR); cerita(kata, {p, n, e, m, A, sim, nama: NAMA[p - 1]}); lapor(isi, {p, n, e, m, A});
    }
    segar(); return G;
  };
  buat('rakit', isi => rakit(isi, [1, 0, 1], [10, 12, 10], (kata, {p, n, e, m, A, nama}) => kata(m ? `Proton ${p}, elektron ${e}. Muatannya belum seimbang.` : `${nama} netral. Nomor massa ${p} + ${n} = <b>${A}</b>, jadi kira-kira ${A} kali massa atom hidrogen.`, m ? '' : 'ok')));
  misi('rakit', {helium: k => k.p === 2 && k.n === 2 && k.e === 2, karbon: k => k.p === 6 && k.A === 13 && k.e === 6, beda: k => k.p === 8 && k.A === 18 && k.e === 8});
  buat('ubah', isi => { rakit(isi, [11, 12, 11], [20, 24, 20], (kata, {p, n, e, m, nama}) => kata(p !== 11 ? `Protonnya bukan 11 lagi. Unsurnya sudah berganti menjadi <b>${nama}</b>.` : m ? `Tetap natrium, tetapi bermuatan. Ini <b>ion ${m > 0 ? 'positif (kation)' : 'negatif (anion)'}</b>.` : n !== 12 ? 'Tetap natrium dan netral, tetapi massanya berbeda. Ini <b>isotop</b> yang lain.' : 'Natrium netral. Ubah salah satunya.', m || n !== 12 || p !== 11 ? 'ok' : '')); });
  misi('ubah', {kation: k => k.p === 11 && k.e === 10, isotop: k => k.p === 11 && k.e === 11 && k.n !== 12, anion: k => k.p === 9 && k.e === 10});

  /* ---------- 4b. massa atom rata-rata boron ---------- */
  buat('rerata', isi => {
    const s = bidang(isi, 142, 'Seratus atom boron, sebagian boron-10 dan sebagian boron-11'), k = kendali(isi), g = geser(k, 'Boron-11', [0, 100, 5, 50], v => v + '%', segar), angka = hasil(isi, ['Boron-10', 'Massa rata-rata']), kata = kabar(isi);
    function segar(){
      const q = g.v, m = (10 * (100 - q) + 11 * q) / 100; s.innerHTML = Array.from({length: 100}, (_, i) => { const berat = (i * 37) % 100 < q; return `<circle cx="${22 + (i % 20) * 16.6}" cy="${26 + Math.floor(i / 20) * 24}" r="${berat ? 7.6 : 6.2}" style="fill:${berat ? J : D}"/>`; }).join(''); angka(100 - q + '%', tulis(m, 2) + ' sma'); kata(`${tulis((100 - q) / 100, 2)} × 10 + ${tulis(q / 100, 2)} × 11 = <b>${tulis(m, 2)}</b>`, q === 80 ? 'ok' : ''); lapor(isi, {q});
    }
    segar();
  });
  misi('rerata', {boron: k => k.q === 80, tengah: k => k.q === 100});

  /* ---------- 5. uji nyala; lembar nyala 5 sel, tiap sel 100 × 200 satuan ---------- */
  buat('nyala', isi => {
    const S = [['Litium', 'merah'], ['Natrium', 'kuning'], ['Kalium', 'ungu muda'], ['Kalsium', 'merah jingga'], ['Tembaga', 'hijau kebiruan']], SOAL = [1, 4, 2]; let n = null, babak = 0, jadi = false; const lihat = new Set(), pilih = segmen(isi, 'Pilih garam logam', S.map(x => x[0]), i => { n = i; lihat.add(i); segar(); }), s = bidang(isi, 172, 'Kawat berisi garam logam di atas pembakar. Warna nyalanya khas untuk tiap logam.'); s.style.marginTop = '10px'; const kata = kabar(isi);
    function segar(){ const i = n ?? 1; s.innerHTML = `<rect x="96" width="168" height="172" rx="14" fill="#141a30"/><svg x="139" y="4" width="82" height="164" viewBox="${i * 100} 0 100 200"${n === null ? ' opacity=".18"' : ''}>${gambar('nyala', 0, 0, 500, 200)}</svg>`; kata(n === null ? 'Pilih garam yang akan dibakar.' : `${S[n][0]}: nyalanya <b>${S[n][1]}</b>.`, n === null ? '' : 'ok'); lapor(isi, {lihat: lihat.size}); }
    segar();
  });
  misi('nyala', {semua: k => k.lihat === 5});

  /* ---------- 5b. loncatan elektron hidrogen (deret Balmer); 1/panjang gelombang = R(1/4 − 1/n²) ---------- */
  buat('loncat', isi => {
    const WARNA = {3: ['merah', 656, '#ff3b30'], 4: ['biru kehijauan', 486, '#25c7e8'], 5: ['biru ungu', 434, '#5a5cff'], 6: ['ungu', 410, '#9a4dff']}, cx = 112, cy = 108, R = n => [0, 22, 40, 56, 71, 85, 98][n]; let n = 2, terakhir = null, henti = () => {}; const temu = new Set(), s = bidang(isi, 268, 'Atom hidrogen model Bohr dengan enam kulit, dan garis spektrum yang sudah muncul'), k = kendali(isi), g = geser(k, 'Naikkan elektron ke kulit', [3, 6, 1, 3], v => 'ke-' + v, () => { henti(); n = g.v; terakhir = null; segar(); }), [turun] = deret(isi, 'Jatuhkan ke kulit 2'), kata = kabar(isi);
    const gambarAtom = (r, foton) => { let o = ''; for(let i = 1; i <= 6; i++) o += `<circle cx="${cx}" cy="${cy}" r="${R(i)}" fill="none" style="stroke:${i === 2 ? D : 'var(--line-2)'}" stroke-width="${i === 2 ? 2.4 : 1.5}"/>`; o += `<circle cx="${cx}" cy="${cy}" r="8" fill="#d9493a"/><circle cx="${r1(cx + r * Math.cos(-.6))}" cy="${r1(cy + r * Math.sin(-.6))}" r="7" style="fill:var(--w-d)" stroke="var(--surface)" stroke-width="2"/>`; if(foton){ const [w, q] = foton, x0 = 168 + q * 120; let d = `M${r1(x0)} 60`; for(let i = 1; i <= 40; i++) d += `L${r1(x0 + i * 1.5)} ${r1(60 + 8 * Math.sin(i * .8))}`; o += garis(d, w, 3.4); }
      o += `<rect x="16" y="222" width="328" height="28" rx="6" fill="#0b0f1f"/>`; for(const m of temu){ const [, l, w] = WARNA[m], x = 26 + (l - 390) / 290 * 308; o += `<path d="M${r1(x)} 224v24" stroke="${w}" stroke-width="4"/>`; } s.innerHTML = o + teks(16, 216, 'spektrum yang terkumpul', SAMAR, 'text-anchor:start;font-size:13px') + teks(16, 265, 'ungu', SAMAR, 'text-anchor:start;font-size:13px') + teks(344, 265, 'merah', SAMAR, 'text-anchor:end;font-size:13px') + teks(cx + R(2) - 4, cy + 30, '2', D, 'font-size:13px') + (n > 2 ? teks(cx, cy - R(n) + 5, n, SAMAR, 'font-size:13px') : ''); };
    turun.onclick = () => { if(n === 2){ n = g.v; } const a = n, [nama, l, w] = WARNA[a]; henti(); henti = Alat.gerakkan(1.1, t => gambarAtom(t < .45 ? R(a) + (R(2) - R(a)) * t / .45 : R(2), t < .45 ? null : [w, (t - .45) / .65]), () => { n = 2; terakhir = a; temu.add(a); segar(); }); };
    function segar(){ gambarAtom(R(n)); kata(terakhir ? `Cahaya <b>${WARNA[terakhir][0]}</b> keluar, ${WARNA[terakhir][1]} nm. Makin jauh jatuhnya, makin besar energinya.` : `Elektron menyerap energi dan naik ke kulit ${n}. Jatuhkan untuk melihat cahayanya.`, terakhir ? 'ok' : ''); lapor(isi, {temu: [...temu]}); }
    n = 3; segar();
  });
  misi('loncat', {merah: k => k.temu.includes(3), empat: k => k.temu.length === 4});

  /* ---------- 6. mengisi kulit; hanya unsur golongan utama, sesuai aturan buku ---------- */
  const UTAMA = [...Array(20).keys()].map(i => i + 1).concat([31, 32, 33, 34, 35, 36, 37, 38, 49, 50, 51, 52, 53, 54, 55, 56]);
  buat('kulit', isi => {
    const s = bidang(isi, 236, 'Atom model Bohr dengan kulit-kulit elektronnya. Elektron valensi berwarna jingga.'), k = kendali(isi), g = geser(k, 'Nomor atom', [0, UTAMA.length - 1, 1, 5], i => `${UTAMA[i]} (${NAMA[UTAMA[i] - 1]})`, segar), angka = hasil(isi, ['Konfigurasi', 'Elektron valensi']), kata = kabar(isi);
    function segar(){
      const z = UTAMA[g.v], c = susun(z), v = c[c.length - 1], jarak = c.length > 4 ? 15 : 19; s.innerHTML = atom(180, 118, c, [SIMBOL[z - 1], z], {r0: 32, jarak}); angka(c.join('.'), tulis(v));
      kata(`${c.length} kulit, jadi periode ${c.length}. ${z === 2 ? 'Helium penuh dengan 2 elektron, golongan VIIIA.' : `Elektron valensi ${v}, jadi golongan ${ROMAWI[v]}A${z === 1 ? ' (walaupun hidrogen bukan logam)' : ''}.`}`); lapor(isi, {z, v, n: c.length});
    }
    segar();
  });
  misi('kulit', {empat: k => k.n === 4 && k.v === 1, tujuh: k => k.v === 7, penuh: k => k.v === 8 && k.n >= 3});

  /* ---------- 8. meramal unsur yang belum ditemukan dari tetangganya ---------- */
  buat('ramal', isi => {
    const T = [['Al', 27, 2.7], ['Si', 28, 2.33], ['P', 31, 1.8], ['Ga', 70, 5.9], null, ['As', 75, 5.7], ['In', 115, 7.3], ['Sn', 119, 7.3], ['Sb', 122, 6.7]]; let buka = false; const s = bidang(isi, 226, 'Sembilan kotak unsur. Kotak tengahnya kosong dan sifatnya harus diramal dari tetangganya.'), k = kendali(isi), a = geser(k, 'Ramalan massa atom', [30, 120, 1, 40], v => tulis(v), ubah), b = geser(k, 'Ramalan massa jenis', [1, 9, .1, 2], v => tulis(v, 1) + ' g/cm³', ubah), [cek] = deret(isi, 'Bandingkan'), kata = kabar(isi);
    function ubah(){ buka = false; segar(); } cek.onclick = () => { buka = true; segar(); };
    function segar(){
      const tepat = Math.abs(a.v - 72.6) <= 4, rapat = Math.abs(b.v - 5.3) <= .7; s.innerHTML = T.map((t, i) => { const x = 21 + (i % 3) * 108, y = 4 + Math.floor(i / 3) * 74, [n, m, d] = t || ['?', a.v, b.v]; return `<rect x="${x}" y="${y}" width="102" height="68" rx="10" style="fill:var(--surface-2);stroke:${t ? 'var(--line-2)' : J}" stroke-width="${t ? 1.5 : 3}" ${t ? '' : 'stroke-dasharray="6 4"'}/>` + teks(x + 51, y + 25, n, t ? TINTA : J, 'font-size:20px;font-weight:800;stroke:none') + teks(x + 51, y + 43, tulis(m), SAMAR, 'font-size:13px;stroke:none') + teks(x + 51, y + 60, tulis(d, 1) + ' g/cm³', SAMAR, 'font-size:13px;stroke:none'); }).join('');
      kata(!buka ? 'Lihat angka di atas, bawah, kiri, dan kanannya. Lalu isi ramalanmu.' : `Germanium: massa atom <b>72,6</b> dan massa jenis <b>5,3 g/cm³</b>. ${tepat && rapat ? 'Ramalanmu dekat sekali.' : tepat ? 'Massa atomnya sudah dekat, massa jenisnya belum.' : 'Massa atomnya harus di antara Ga dan As, juga di antara Si dan Sn.'}`, buka ? (tepat && rapat ? 'ok' : 'no') : ''); lapor(isi, {massa: buka && tepat, jenis: buka && rapat});
    }
    segar();
  });
  misi('ramal', {massa: k => k.massa, jenis: k => k.jenis});

  /* ---------- 9. tabel periodik yang bisa diketuk. Kotaknya 18,4 satuan; tulisannya hanya di kartu ---------- */
  const letak = z => { const G = [2, 10, 18, 36, 54, 86, 118], p = G.findIndex(a => z <= a) + 1, awal = p > 1 ? G[p - 2] : 0, i = z - awal; if(p === 1) return [1, z === 1 ? 1 : 18]; if(p < 4) return [p, i <= 2 ? i : i + 10]; if(p < 6) return [p, i]; if(i <= 2) return [p, i]; if(i <= 17) return [p, 0, i - 2]; return [p, i - 14]; };   // [periode, kolom, urutan di deret f]
  const SEMI = [5, 14, 32, 33, 51, 52, 84], NONLOGAM = [1, 6, 7, 8, 9, 15, 16, 17, 34, 35, 53, 85, 117], golongan = z => { const [, c, f] = letak(z); return f ? (z < 89 ? 'lantanida' : 'aktinida') : c <= 2 ? ROMAWI[c] + 'A' : c >= 13 ? ROMAWI[c - 10] + 'A' : [, , , 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'VIII', 'VIII', 'I', 'II'][c] + 'B'; }, sifat = z => SEMI.includes(z) ? 'semilogam' : letak(z)[1] === 18 ? 'gas mulia' : NONLOGAM.includes(z) ? 'nonlogam' : 'logam', LTJ = z => z === 21 || z === 39 || z >= 57 && z <= 71;
  const WS = {logam: '#5b8ae6', semilogam: '#37a06b', nonlogam: '#f0a02e', 'gas mulia': '#a77be0'};
  buat('tabel', isi => {
    const U = 18.6, kotak = z => { const [p, c, f] = letak(z); return f ? [14 + (f + 1) * U, 4 + (p + 1.5) * U] : [14 + (c - 1) * U, 4 + (p - 1) * U]; }; let z = 6, sorot = 0; const pilih = segmen(isi, 'Sorot', ['Jenis', 'Golongan', 'Periode', 'Tanah jarang'], i => { sorot = i; segar(); }), s = bidang(isi, 204, 'Tabel periodik unsur. Ketuk satu kotak, atau pakai penggeser nomor atom.'); s.style.marginTop = '10px'; s.style.touchAction = 'pan-y'; s.style.cursor = 'pointer'; const kartu = el('<div class="angka"></div>'); isi.appendChild(kartu); const k = kendali(isi), g = geser(k, 'Nomor atom', [1, 118, 1, 6], v => tulis(v), () => { z = g.v; segar(); });
    const ketuk = e => { const p = s.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; const q = p.matrixTransform(s.getScreenCTM().inverse()); for(let i = 1; i <= 118; i++){ const [x, y] = kotak(i); if(q.x >= x && q.x < x + U && q.y >= y && q.y < y + U){ z = i; g.v = i; segar(); return; } } }; s.addEventListener('click', ketuk);
    function segar(){
      const [p, c, f] = letak(z), sama = i => { const [a, b, d] = letak(i); return sorot === 1 ? (f ? !!d && golongan(i) === golongan(z) : b === c && !d) : sorot === 2 ? a === p : sorot === 3 ? LTJ(i) : true; }; let o = ''; for(let i = 1; i <= 118; i++){ const [x, y] = kotak(i); o += `<rect x="${r1(x + .7)}" y="${r1(y + .7)}" width="${U - 1.4}" height="${U - 1.4}" rx="3" fill="${WS[sifat(i)]}" fill-opacity="${sama(i) ? 1 : .22}"/>`; } const [x, y] = kotak(z); s.innerHTML = o + `<rect x="${r1(x - 1)}" y="${r1(y - 1)}" width="${U + 2}" height="${U + 2}" rx="5" fill="none" style="stroke:var(--ink)" stroke-width="3"/>` + (f ? '' : teks(x + U / 2 + (c > 15 ? -14 : c < 3 ? 16 : 0), y > 100 ? y - 6 : y + U + 14, SIMBOL[z - 1]));
      const gol = golongan(z); kartu.innerHTML = `<div>${NAMA[z - 1]}<b>${SIMBOL[z - 1]}</b></div><div>Periode<b>${p}</b></div><div>Golongan<b>${gol}</b></div><div>Jenis<b style="font-size:16px">${sifat(z)}${LTJ(z) ? ', tanah jarang' : ''}</b></div>`; lapor(isi, {z});
    }
    pilih(0); segar();
  });
  misi('tabel', {alkali: k => k.z === 19, semi: k => k.z === 14 || k.z === 32, jarang: k => k.z === 21 || k.z === 39});

  /* ---------- 10. jari-jari (pm) dan energi ionisasi pertama (kJ/mol) dalam satu golongan atau periode ---------- */
  const DERET = [['Golongan IA', ['Li', 128, 520], ['Na', 166, 496], ['K', 203, 419], ['Rb', 220, 403], ['Cs', 244, 376]], ['Golongan VIIA', ['F', 57, 1681], ['Cl', 102, 1251], ['Br', 120, 1140], ['I', 139, 1008]], ['Periode 2', ['Li', 128, 520], ['Be', 96, 899], ['B', 84, 801], ['C', 76, 1086], ['N', 71, 1402], ['O', 66, 1314], ['F', 57, 1681]]];
  buat('tren', isi => {
    let n = 0; const pilih = segmen(isi, 'Pilih deret', DERET.map(x => x[0]), i => { n = i; g.r.max = DERET[n].length - 2; g.v = 0; segar(); }), s = bidang(isi, 236, 'Bola sebesar jari-jari atomnya, dan batang setinggi energi ionisasinya'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Pilih atom', [0, 4, 1, 0], v => DERET[n][v + 1] ? DERET[n][v + 1][0] : '', segar), angka = hasil(isi, ['Jari-jari', 'Energi ionisasi']), kata = kabar(isi), dilihat = new Set();
    function segar(){
      const L = DERET[n].slice(1), w = 336 / L.length, i = g.v, u = Math.min(.135, w / 2 / 250), X = j => 12 + w * (j + .5); const TE = 90 / Math.max(...L.map(x => x[2])); let o = garis('M8 92H352M8 212H352', 'var(--line-2)', 1.6); L.forEach(([t, r, e], j) => { const ini = j === i; o += `<circle cx="${r1(X(j))}" cy="${r1(92 - r * u - 1)}" r="${r1(r * u)}" style="fill:${D}" fill-opacity="${ini ? 1 : .45}"/><rect x="${r1(X(j) - Math.min(13, w * .32))}" y="${r1(212 - e * TE)}" width="${r1(Math.min(26, w * .64))}" height="${r1(e * TE)}" rx="3" style="fill:${J}" fill-opacity="${ini ? 1 : .45}"/>` + teks(X(j), 230, t, ini ? TINTA : SAMAR); }); s.innerHTML = o + teks(10, 16, 'jari-jari atom', D, 'text-anchor:start;font-size:13px') + teks(10, 112, 'energi ionisasi', J, 'text-anchor:start;font-size:13px'); const [t, r, e] = L[i]; angka(r + ' pm', tulis(e) + ' kJ/mol'); dilihat.add(n + t);
      kata(n < 2 ? (i === 0 ? 'Atom paling atas: kulitnya paling sedikit. Geser ke bawah.' : `${t} punya lebih banyak kulit. Elektron luarnya lebih jauh dari inti, jadi lebih mudah dilepas.`) : i === 0 ? 'Atom paling kiri. Geser ke kanan.' : `Kulitnya sama, tetapi protonnya bertambah. Tarikannya lebih kuat, jadi atomnya mengecil.`); lapor(isi, {n, t, d: [...dilihat]});
    }
    pilih(0); segar();
  });
  misi('tren', {lemah: k => k.t === 'Cs', kuat: k => k.n === 1 && k.t === 'F', periode: k => k.n === 2 && k.t === 'F'});

  /* ---------- 11. dua atom berebut pasangan elektron; skala Pauling ---------- */
  const EN = [['K', .82], ['Li', .98], ['H', 2.2], ['C', 2.55], ['N', 3.04], ['O', 3.44], ['F', 3.98]];
  buat('tarik', isi => {
    const s = bidang(isi, 150, 'Dua atom dan sepasang elektron yang bergeser ke arah atom yang tarikannya lebih kuat'), k = kendali(isi), a = geser(k, 'Atom kiri', [0, 6, 1, 2], i => `${EN[i][0]} (${tulis(EN[i][1], 2)})`, segar), b = geser(k, 'Atom kanan', [0, 6, 1, 3], i => `${EN[i][0]} (${tulis(EN[i][1], 2)})`, segar), angka = hasil(isi, ['Selisih keelektronegatifan']), kata = kabar(isi);
    function segar(){
      const [p, x] = EN[a.v], [q, y] = EN[b.v], d = +(y - x).toFixed(2), pusat = 180 + d / 3.2 * 72, bulat = (cx, t, w) => `<circle cx="${cx}" cy="72" r="44" fill="${w}" fill-opacity=".85"/><text x="${cx}" y="83" text-anchor="middle" font-size="32" font-weight="800" fill="#fff" font-family="var(--display)">${t}</text>`;
      s.innerHTML = garis('M100 72H260', 'var(--line-2)', 6) + bulat(62, p, '#4a7fe0') + bulat(298, q, '#e07a2f') + garis('M180 44V100', SAMAR, 1.6, 'stroke-dasharray="4 4"') + [-10, 10].map(i => `<circle cx="${r1(pusat + i)}" cy="72" r="8" style="fill:var(--ink)" stroke="var(--surface)" stroke-width="2"/>`).join('') + teks(180, 134, 'pasangan elektron', SAMAR, 'font-size:13px') + (Math.abs(d) >= .4 ? teks(62, 20, d > 0 ? 'δ+' : 'δ−') + teks(298, 20, d > 0 ? 'δ−' : 'δ+') : ''); angka(tulis(Math.abs(d), 2));
      kata(d === 0 ? 'Sama kuat. Pasangan elektronnya tepat di tengah.' : `${d > 0 ? q : p} menarik lebih kuat. ${Math.abs(d) >= 2 ? 'Elektronnya hampir berpindah seluruhnya.' : 'Pasangan elektronnya bergeser ke arahnya.'}`, d === 0 || Math.abs(d) >= 2 ? 'ok' : ''); lapor(isi, {d});
    }
    segar();
  });
  misi('tarik', {imbang: k => k.d === 0, kiri: k => k.d < 0, jauh: k => Math.abs(k.d) >= 3});
})();
