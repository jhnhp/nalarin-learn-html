/* Alat bab Hukum Dasar Kimia. Neraca, stoples, dan isinya dirender dari contoh/blender/adegan_ipa10_reaksi.py.
   Pelajaran 1-4: gejala, setara, wadah, mr, mol. Pelajaran 5-8: tetap, berganda, gas, tanur. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), rapi = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = TINTA, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="fill:${w};${a}">${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...nama) => { const d = el(`<div class="deret">${nama.map(t => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); return [...d.children]; };
  const rumus = t => t.replace(/([A-Za-z)])(\d+)/g, '$1<sub>$2</sub>'), fpb = (a, b) => b ? fpb(b, a % b) : a;
  // rumus di dalam SVG: angkanya diturunkan
  const rumusSvg = t => t.replace(/\d+/g, n => `<tspan dy="4" font-size="11">${n}</tspan><tspan dy="-4">\u200b</tspan>`);

  /* ---------- 1. tanda reaksi ---------- */
  buat('gejala', isi => {
    const P = ['Gas', 'Endapan', 'Warna', 'Panas atau cahaya', 'Bukan reaksi'], S = [['Tablet vitamin berbusa di dalam air', 0, 'Busanya gas karbon dioksida yang baru terbentuk.'], ['Es batu mencair di meja', 4, 'Es dan air sama-sama air. Hanya wujudnya yang berubah.'], ['Paku mengilap menjadi cokelat setelah kehujanan', 2, 'Karat adalah zat baru dengan warna baru.'], ['Dua larutan bening dicampur, lalu muncul butiran kuning yang mengendap', 1, 'Butiran itu zat baru yang tidak larut.'], ['Gula diaduk sampai hilang di dalam teh', 4, 'Gulanya masih ada, hanya larut. Tehnya menjadi manis.'], ['Arang membara di tungku sate', 3, 'Arang bereaksi dengan oksigen sambil melepas panas dan cahaya.']];
    let n = 0, salah = 0, jadi = false; const nomor = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:0"></p>'), soal = el('<p style="font:800 20px/1.3 var(--display);text-align:center;margin:6px 0 2px;min-height:78px;display:grid;place-items:center"></p>'); isi.append(nomor, soal); const B = deret(isi, ...P), kata = kabar(isi), [lagi] = deret(isi, 'Berikutnya'); B[0].parentNode.style.justifyContent = 'center';
    B.forEach((b, i) => { b.onclick = () => { if(jadi) return; const [, kunci, sebab] = S[n]; if(i === kunci){ jadi = true; kata('Benar. ' + sebab, 'ok'); Alat.tampil(lagi.parentNode, true); lagi.textContent = n === S.length - 1 ? 'Ulangi dari awal' : 'Berikutnya'; }else{ salah++; kata(kunci === 4 ? 'Apakah terbentuk zat baru, atau hanya berubah bentuk?' : 'Belum tepat. Perhatikan apa yang baru muncul.', 'no'); } lapor(isi, {habis: jadi && n === S.length - 1, salah}); }; });
    lagi.onclick = () => { if(n === S.length - 1){ n = 0; salah = 0; }else n++; jadi = false; segar(); };
    function segar(){ nomor.textContent = `Peristiwa ${n + 1} dari ${S.length}`; soal.textContent = S[n][0]; kata('Tanda apa yang terlihat?'); Alat.tampil(lagi.parentNode, false); }
    segar();
  });
  misi('gejala', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 2. menyetarakan dengan model molekul ---------- */
  const WA = {H: ['#e9edf5', 5.5, '#8a93a8'], O: ['#d9302c', 8, '#8f1d1a'], C: ['#3a3f4a', 8.4, '#15181f'], Fe: ['#b8743c', 9.6, '#7a4a20'], N: ['#3a62d8', 8.2, '#24409a']};
  const BENTUK = {H2: [['H', -5, 0], ['H', 5, 0]], O2: [['O', -7, 0], ['O', 7, 0]], H2O: [['O', 0, -2], ['H', -8, 6], ['H', 8, 6]], CH4: [['H', -9, -6], ['H', 9, -6], ['C', 0, 0], ['H', -8, 8], ['H', 8, 8]], CO2: [['O', -12, 0], ['O', 12, 0], ['C', 0, 0]], Fe: [['Fe', 0, 0]], Fe2O3: [['O', -15, 4], ['O', 15, 4], ['Fe', -8, -4], ['Fe', 8, -4], ['O', 0, 5]]};
  const molekul = (j, x, y, s = 1) => `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})">${BENTUK[j].map(([a, u, v]) => `<circle cx="${u}" cy="${v}" r="${WA[a][1]}" fill="${WA[a][0]}" stroke="${WA[a][2]}" stroke-width="1.2"/>`).join('')}</g>`;
  const isiAtom = t => { const o = {}; t.replace(/([A-Z][a-z]?)(\d*)/g, (_, a, n) => { o[a] = (o[a] || 0) + (+n || 1); }); return o; };
  buat('setara', isi => {
    const R = [[['H2', 'O2'], ['H2O']], [['CH4', 'O2'], ['CO2', 'H2O']], [['Fe', 'O2'], ['Fe2O3']]]; let n = 0, G = []; const pilih = segmen(isi, 'Pilih reaksi', ['Air', 'Metana', 'Karat'], i => { n = i; susun(); }), judul = el('<div style="font:800 20px/1.4 var(--display);text-align:center;margin-top:12px"></div>'); isi.appendChild(judul); const s = bidang(isi, 176, 'Model molekul di kiri dan kanan tanda panah'); const tabel = el('<div class="angka"></div>'); isi.appendChild(tabel); const k = kendali(isi), kata = kabar(isi);
    function susun(){ k.innerHTML = ''; G = R[n].flat().map(z => geser(k, `Koefisien ${rumus(z)}`, [1, 6, 1, 1], v => tulis(v), segar)); segar(); }
    function segar(){
      const [kiri, kanan] = R[n], v = G.map(g => g.v), hitung = (z, c) => { const t = {}; z.forEach((m, i) => { const a = isiAtom(m); for(const x in a) t[x] = (t[x] || 0) + a[x] * c[i]; }); return t; }, A = hitung(kiri, v), B = hitung(kanan, v.slice(kiri.length)), unsur = Object.keys(A), pas = unsur.every(x => A[x] === B[x]), kecil = v.reduce(fpb) === 1;
      const tulisR = (z, c) => z.map((m, i) => `${c[i] > 1 ? `<span style="color:var(--w-j)">${c[i]}</span> ` : ''}${rumus(m)}`).join(' + '); judul.innerHTML = `${tulisR(kiri, v)} → ${tulisR(kanan, v.slice(kiri.length))}`;
      const taruh = (z, c, x0) => { const semua = z.flatMap((m, i) => Array(c[i]).fill(m)), kol = 3, br = Math.ceil(semua.length / kol), h = Math.min(38, 160 / br); return semua.map((m, i) => molekul(m, x0 + 27 + (i % kol) * 51, 88 + (Math.floor(i / kol) - (br - 1) / 2) * h, Math.min(.95, h / 30))).join(''); };
      s.innerHTML = `<rect x="2" y="2" width="156" height="172" rx="12" style="fill:var(--surface-2)"/><rect x="202" y="2" width="156" height="172" rx="12" style="fill:var(--surface-2)"/><path d="M166 88H190M183 81l8 7l-8 7" fill="none" style="stroke:var(--ink)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>` + taruh(kiri, v, 2) + taruh(kanan, v.slice(kiri.length), 202);
      tabel.innerHTML = unsur.map(x => `<div>Atom ${x}<b style="color:${A[x] === B[x] ? 'var(--ok)' : 'var(--bad)'}">${A[x]} : ${B[x]}</b></div>`).join(''); kata(pas ? (kecil ? 'Setara. Jumlah setiap atom di kiri dan kanan sama.' : 'Jumlahnya sudah sama, tetapi koefisiennya masih bisa dibagi. Pakai yang paling kecil.') : 'Belum setara. Samakan jumlah atom yang berwarna merah.', pas && kecil ? 'ok' : ''); lapor(isi, {n, pas: pas && kecil});
    }
    pilih(0); susun();
  });
  misi('setara', {air: k => k.n === 0 && k.pas, metana: k => k.n === 1 && k.pas, karat: k => k.n === 2 && k.pas});

  /* ---------- 3. menimbang reaksi di wadah terbuka dan tertutup (angka contoh) ---------- */
  buat('wadah', isi => {
    let n = 0, tutup = false, sudah = false, henti = () => {}; const aman = new Set(), pilih = segmen(isi, 'Pilih reaksi', ['Membakar sabut besi', 'Tablet berbusa'], i => { n = i; ulang(); }), s = bidang(isi, 236, 'Stoples kaca di atas neraca digital'), [, atas] = lapis(s, ''); s.style.marginTop = '10px'; const c = el('<label style="display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600;margin-top:10px;cursor:pointer"><input type="checkbox" style="width:20px;height:20px;accent-color:var(--t)"><span>Tutup rapat stoplesnya</span></label>'); isi.appendChild(c); const [mulai, lagi] = deret(isi, 'Mulai reaksi', 'Ulang'), angka = hasil(isi, ['Sebelum', 'Sesudah']), kata = kabar(isi), kotak = c.querySelector('input');
    const AWAL = [350, 500], BEDA = [1.4, -1.1], ulang = () => { henti(); sudah = false; segar(0); }; kotak.onchange = () => { tutup = kotak.checked; ulang(); }; lagi.onclick = ulang; mulai.onclick = () => { henti(); sudah = false; henti = Alat.gerakkan(1.6, t => segar(t / 1.6), () => { sudah = true; if(tutup) aman.add(n); segar(1); }); };
    function segar(q){
      const beda = tutup ? 0 : BEDA[n] * q, m = AWAL[n] + beda, sel = n ? 2 : q > 0 ? 1 : 0; let o = gambar('neraca-alat', 80, 172, 200, 60) + `<svg x="${n ? 128 : 124}" y="${n ? 108 : 104}" width="${n ? 104 : 112}" height="${n ? 62 : 67}" viewBox="${sel * 100} 0 100 60"${n && !q ? ' opacity=".55"' : ''}>${gambar('isi-toples', 0, 0, 300, 60)}</svg>` + gambar('toples', 110, 33, 140, 150);
      if(q > 0 && q < 1 || n && sudah && tutup) for(let i = 0; i < 9; i++){ const f = (i / 9 + q * 1.6) % 1, x = 180 + 34 * Math.sin(i * 2.4), masuk = n === 0, y = tutup ? 60 + 48 * ((i * 5 % 9) / 9) : masuk ? 4 + 100 * f : 106 - 104 * f; o += `<circle cx="${r1(x)}" cy="${r1(y)}" r="5" fill="${masuk ? '#d9302c' : '#7a8496'}" fill-opacity=".8" stroke="var(--surface)"/>`; }
      o += tutup ? `<rect x="117" y="26" width="126" height="16" rx="5" fill="#c8372d" stroke="#8f2a1f" stroke-width="1.5"/>` : ''; atas.innerHTML = o + `<text x="180" y="214" text-anchor="middle" font-size="17" font-weight="800" fill="#1d2a1d" font-family="var(--display)">${tulis(m, 1)} g</text>` + (q > 0 ? teks(306, 70, n ? 'gas CO<tspan dy="4" font-size="11">2</tspan>' : 'oksigen', n ? SAMAR : 'var(--bad)') : '');
      angka(tulis(AWAL[n], 1) + ' g', sudah ? tulis(m, 1) + ' g' : '–'); kata(!sudah ? (q ? 'Reaksinya berlangsung …' : n ? 'Tabletnya siap larut dan melepas gas.' : 'Sabut besinya siap dibakar.') : tutup ? 'Massanya tetap. Tidak ada yang bisa masuk atau keluar.' : n ? 'Massanya berkurang 1,1 g. Itu massa gas yang keluar dari stoples.' : 'Massanya bertambah 1,4 g. Itu massa oksigen dari udara yang bergabung dengan besi.', sudah ? 'ok' : ''); lapor(isi, {n, tutup, sudah, aman: aman.size});
    }
    pilih(0); segar(0);
  });
  misi('wadah', {naik: k => k.sudah && !k.tutup && k.n === 0, turun: k => k.sudah && !k.tutup && k.n === 1, tetap: k => k.aman === 2});

  /* ---------- 4. massa molekul relatif ---------- */
  const AR = {C: 12, H: 1, O: 16, N: 14}, KENAL = {'0,2,1,0': 'air', '1,0,2,0': 'karbon dioksida', '0,3,0,1': 'amonia', '1,4,0,0': 'metana', '1,0,1,0': 'karbon monoksida', '2,6,1,0': 'etanol (alkohol)', '0,2,2,0': 'hidrogen peroksida', '3,8,0,0': 'propana', '0,2,0,0': 'gas hidrogen', '0,0,2,0': 'gas oksigen', '0,0,0,2': 'gas nitrogen', '0,0,3,0': 'ozon'};
  buat('mr', isi => {
    const judul = el('<div style="text-align:center;font:800 34px var(--display);min-height:46px"></div>'), rinci = el('<div style="text-align:center;font-size:16px;margin:4px 0 2px;min-height:52px"></div>'); isi.append(judul, rinci); const k = kendali(isi), G = [['Karbon (C = 12)', 3, 0], ['Hidrogen (H = 1)', 8, 1], ['Oksigen (O = 16)', 3, 0], ['Nitrogen (N = 14)', 2, 0]].map(([t, m, v]) => geser(k, t, [0, m, 1, v], x => tulis(x), segar)), kata = kabar(isi);
    function segar(){ const v = G.map(g => g.v), L = ['C', 'H', 'O', 'N'], urut = v[3] && !v[0] ? [3, 1, 2, 0] : [0, 1, 3, 2], f = urut.filter(i => v[i]).map(i => L[i] + (v[i] > 1 ? v[i] : '')).join(''), M = v.reduce((t, x, i) => t + x * AR[L[i]], 0), nama = KENAL[v.join(',')]; judul.innerHTML = f ? rumus(f) : '–'; rinci.innerHTML = f ? urut.filter(i => v[i]).map(i => `${v[i]} × ${AR[L[i]]}`).join(' + ') + ` = <b>${M}</b>` : ''; kata(nama ? `Ini <b>${nama}</b>, massa molekul relatifnya ${M}.` : f ? `Jumlahnya ${M}. Belum membentuk zat yang dikenal alat ini.` : 'Tambahkan atomnya.', nama ? 'ok' : ''); lapor(isi, {f: v.join(',')}); }
    segar();
  });
  misi('mr', {air: k => k.f === '0,2,1,0', karbon: k => k.f === '1,0,2,0', amonia: k => k.f === '0,3,0,1'});
  buat('mol', isi => {
    const Z = [['Karbon', 'C', 12, '#33373f'], ['Air', 'H2O', 18, '#4aa8e0'], ['Garam dapur', 'NaCl', 58.5, '#e9edf5']]; let n = 0; const pilih = segmen(isi, 'Pilih zat', Z.map(z => z[0]), i => { n = i; segar(); }), s = bidang(isi, 176, 'Zat di atas neraca digital'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Banyaknya', [0, 4, .5, 1], v => rapi(v) + ' mol', segar), angka = hasil(isi, ['Massa 1 mol', 'Massa di neraca']), kata = kabar(isi);
    function segar(){ const [nama, f, M, w] = Z[n], m = g.v * M, h = Math.min(100, m * [1.7, 1.2, .42][n]); s.innerHTML = gambar('neraca-alat', 80, 112, 200, 60) + (h ? (n === 1 ? `<rect x="136" y="${r1(119 - h)}" width="88" height="${r1(h)}" rx="4" fill="${w}" fill-opacity=".7"/><path d="M134 14V119H226V14" fill="none" stroke="#8fb2cc" stroke-width="3"/>` : `<path d="M${r1(180 - 30 - h * .45)} 119Q${r1(180 - 16)} ${r1(119 - h * 1.05)} 180 ${r1(119 - h * 1.05)}T${r1(180 + 30 + h * .45)} 119Z" fill="${w}" stroke="#6c7687" stroke-width="1.6"/>`) : '') + `<text x="180" y="154" text-anchor="middle" font-size="17" font-weight="800" fill="#1d2a1d" font-family="var(--display)">${rapi(m, 2)} g</text>`; angka(rapi(M) + ' g', rapi(m) + ' g'); kata(g.v ? `${rapi(g.v)} mol × ${rapi(M)} g = <b>${rapi(m)} g</b>, berisi ${rapi(g.v * 6.02)} × 10²³ ${n ? (n === 1 ? 'molekul' : 'satuan NaCl') : 'atom'}.` : `Tambahkan ${nama.toLowerCase()} ke neraca.`); lapor(isi, {n, mol: g.v}); }
    pilih(0); segar();
  });
  misi('mol', {karbon: k => k.n === 0 && k.mol === .5, air: k => k.n === 1 && k.mol === 3, garam: k => k.n === 2 && k.mol === 2});

  /* ---------- 5. perbandingan tetap: besi dan belerang 7 : 4 ---------- */
  const balok = (x, y, w, h, warna, t, a = '') => h > .5 ? `<rect x="${r1(x)}" y="${r1(y - h)}" width="${w}" height="${r1(h)}" rx="4" fill="${warna}" ${a}/>` + (h > 17 ? `<text x="${x + w / 2}" y="${r1(y - h / 2 + 5)}" text-anchor="middle" font-size="14" font-weight="700" fill="${warna === '#f2cf2a' || warna === '#e9edf5' ? '#23262e' : '#fff'}">${t}</text>` : '') : '';
  buat('tetap', isi => {
    const s = bidang(isi, 212, 'Batang massa besi dan belerang sebelum reaksi, dan massa hasil beserta sisanya sesudah reaksi'), k = kendali(isi), a = geser(k, 'Besi', [0, 28, 1, 10], v => v + ' g', segar), b = geser(k, 'Belerang', [0, 16, 1, 10], v => v + ' g', segar), angka = hasil(isi, ['Besi(II) sulfida', 'Sisa']), kata = kabar(isi);
    function segar(){
      const x = Math.min(a.v / 7, b.v / 4), fe = x * 7, su = x * 4, sf = a.v - fe, ss = b.v - su, U = 3.6, y = 182; let o = `<path d="M10 ${y}H350" style="stroke:var(--ink)" stroke-width="1.8"/>` + balok(34, y, 46, a.v * U, '#7d8595', a.v) + balok(90, y, 46, b.v * U, '#f2cf2a', b.v) + balok(204, y, 58, su * U, '#c9a81f', rapi(su, 1)) + balok(204, y - su * U, 58, fe * U, '#5d6472', rapi(fe, 1)) + balok(284, y, 46, sf * U, '#7d8595', rapi(sf, 1), 'fill-opacity=".85" stroke="var(--w-j)" stroke-width="2.5" stroke-dasharray="5 3"') + balok(284, y, 46, ss * U, '#f2cf2a', rapi(ss, 1), 'stroke="var(--w-j)" stroke-width="2.5" stroke-dasharray="5 3"');
      s.innerHTML = o + `<path d="M150 116H186M178 108l9 8l-9 8" fill="none" style="stroke:var(--ink)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>` + teks(57, 202, 'Fe', SAMAR) + teks(113, 202, 'S', SAMAR) + teks(233, 202, 'FeS', TINTA) + teks(307, 202, 'sisa', J); angka(rapi(x * 11, 1) + ' g', sf > 1e-9 ? rapi(sf, 1) + ' g besi' : ss > 1e-9 ? rapi(ss, 1) + ' g belerang' : 'tidak ada');
      const pas = x > 0 && sf < 1e-9 && ss < 1e-9; kata(!x ? 'Tambahkan keduanya.' : pas ? `Habis semua. ${a.v} : ${b.v} = <b>7 : 4</b>.` : sf > 1e-9 ? 'Belerangnya habis lebih dulu, jadi ada besi yang tidak kebagian pasangan.' : 'Besinya habis lebih dulu, jadi ada belerang yang tersisa.', pas ? 'ok' : ''); lapor(isi, {pas, sf: +sf.toFixed(4), ss: +ss.toFixed(4), hasil: +(x * 11).toFixed(4)});
    }
    segar();
  });
  misi('tetap', {pas: k => k.pas, sisa: k => k.sf === 7, besar: k => k.hasil === 44});

  /* ---------- 6. perbandingan berganda: samakan dulu unsur yang satu ---------- */
  buat('berganda', isi => {
    const S = [{a: 'N', b: 'O', wa: '#3a62d8', I: ['Gas tertawa', 7, 4], II: ['Nitrogen monoksida', 3.5, 4]}, {a: 'C', b: 'O', wa: '#3a3f4a', I: ['Karbon monoksida', 6, 8], II: ['Karbon dioksida', 1.5, 4]}]; let n = 0; const pilih = segmen(isi, 'Pilih pasangan unsur', ['Nitrogen dan oksigen', 'Karbon dan oksigen'], i => { n = i; g.v = 1; segar(); }), s = bidang(isi, 216, 'Batang massa dua unsur pada dua senyawa'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Kalikan senyawa II', [1, 5, .5, 1], v => rapi(v) + ' kali', segar), angka = hasil(isi, ['Senyawa I', 'Senyawa II']), kata = kabar(isi);
    function segar(){
      const {a, b, wa, I, II} = S[n], f = g.v, p = II[1] * f, q = II[2] * f, U = n ? 9 : 14, batas = 158 / U, y = 178, sama = Math.abs(p - I[1]) < 1e-9; s.innerHTML = `<path d="M10 ${y}H350" style="stroke:var(--ink)" stroke-width="1.8"/><path d="M20 ${r1(y - I[1] * U)}H340" style="stroke:${sama ? 'var(--ok)' : SAMAR}" stroke-width="2" stroke-dasharray="5 5"/>` + balok(36, y, 50, I[1] * U, wa, rapi(I[1])) + balok(92, y, 50, I[2] * U, '#d9302c', rapi(I[2])) + balok(216, y, 50, Math.min(batas, p) * U, wa, rapi(p)) + balok(272, y, 50, Math.min(batas, q) * U, '#d9302c', rapi(q)) + [[61, a], [117, b], [241, a], [297, b]].map(([x, t]) => teks(x, 196, t, SAMAR)).join('') + teks(89, 213, 'Senyawa I') + teks(269, 213, 'Senyawa II');
      angka(I[0], II[0]); kata(sama ? `Massa ${a} sudah sama. Perbandingan ${b}-nya ${rapi(I[2])} : ${rapi(q)} = <b>1 : ${rapi(q / I[2])}</b>.` : `Samakan dulu massa ${a} dengan garis putus-putus.`, sama ? 'ok' : ''); lapor(isi, {n, sama});
    }
    pilih(0); segar();
  });
  misi('berganda', {nitrogen: k => k.n === 0 && k.sama, karbon: k => k.n === 1 && k.sama});

  /* ---------- 7. volume gas: 2 H2 + O2 menjadi 2 H2O (uap); satu kotak 10 mL ---------- */
  buat('gas', isi => {
    const s = bidang(isi, 214, 'Kotak gas sebelum dan sesudah reaksi. Setiap kotak 10 mililiter dan berisi jumlah molekul yang sama.'), k = kendali(isi), a = geser(k, 'Hidrogen', [0, 80, 10, 30], v => v + ' mL', segar), b = geser(k, 'Oksigen', [0, 60, 10, 30], v => v + ' mL', segar), angka = hasil(isi, ['Uap air', 'Sisa gas', 'Total sesudah']), kata = kabar(isi);
    function segar(){
      const x = Math.min(a.v / 2, b.v), uap = 2 * x, sh = a.v - 2 * x, so = b.v - x, kotak = (n, j, x0, y0, sisa) => Array.from({length: Math.round(n / 5)}, (_, i) => i % 2 ? '' : 0).length && Array.from({length: Math.ceil(n / 10 - 1e-9)}, (_, i) => { const px = x0 + (i % 4) * 37, py = y0 + Math.floor(i / 4) * 37, separuh = n / 10 - i < 1 - 1e-9; return `<rect x="${px}" y="${py}" width="${separuh ? 16 : 34}" height="34" rx="6" style="fill:var(--surface-2);stroke:${sisa ? J : 'var(--line-2)'}" stroke-width="${sisa ? 2 : 1.4}" ${sisa ? 'stroke-dasharray="4 3"' : ''}/>` + molekul(j, px + (separuh ? 8 : 17), py + 17, separuh ? .55 : .8); }).join('') || '';
      const gA = kotak(a.v, 'H2', 6, 24), gB = kotak(b.v, 'O2', 6, 122), hA = kotak(uap, 'H2O', 204, 24), hB = kotak(sh || so, sh ? 'H2' : 'O2', 204, 122, true);
      s.innerHTML = gA + gB + hA + hB + `<path d="M162 104H192M184 96l9 8l-9 8" fill="none" style="stroke:var(--ink)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>` + teks(6, 16, 'hidrogen', SAMAR, 'text-anchor:start') + teks(6, 114, 'oksigen', SAMAR, 'text-anchor:start') + teks(204, 16, 'uap air', D, 'text-anchor:start') + (sh || so ? teks(204, 114, 'sisa', J, 'text-anchor:start') : '');
      angka(uap + ' mL', sh ? sh + ' mL H₂' : so ? so + ' mL O₂' : 'tidak ada', uap + sh + so + ' mL'); const pas = x > 0 && !sh && !so; kata(!x ? 'Perlu kedua gasnya.' : pas ? `Habis semua. Volumenya ${a.v} : ${b.v} : ${uap} = <b>2 : 1 : 2</b>.` : `${sh ? 'Oksigen' : 'Hidrogen'} habis lebih dulu.`, pas ? 'ok' : ''); lapor(isi, {pas, so, uap, total: uap + sh + so});
    }
    segar();
  });
  misi('gas', {pas: k => k.pas, sisa: k => k.so === 20 && k.uap > 0, uap: k => k.uap === 60});

  /* ---------- 8. tanur besi: Fe2O3 + 3 CO menjadi 2 Fe + 3 CO2; 160 + 84 = 112 + 132 ---------- */
  buat('tanur', isi => {
    const s = bidang(isi, 208, 'Dua tumpukan massa yang sama tinggi: bahan di kiri, hasil di kanan'), k = kendali(isi), g = geser(k, 'Besi yang diinginkan', [14, 280, 14, 112], v => v + ' ton', segar), angka = hasil(isi, ['Bijih murni', 'Karbon monoksida', 'Karbon dioksida']), kata = kabar(isi);
    function segar(){
      const f = g.v / 112, bijih = 160 * f, co = 84 * f, co2 = 132 * f, U = .265, y = 182, h = v => v * U; s.innerHTML = `<path d="M30 ${y}H330" style="stroke:var(--ink)" stroke-width="1.8"/><path d="M50 ${r1(y - h(bijih + co))}H310" style="stroke:var(--w-s)" stroke-width="2" stroke-dasharray="5 5"/>` + balok(70, y, 84, h(bijih), '#a5543a', '') + balok(70, y - h(bijih), 84, h(co), '#5d6472', '') + balok(206, y, 84, h(g.v), '#8f98a8', '') + balok(206, y - h(g.v), 84, h(co2), '#3a3f4a', '') + teks(112, 201, 'bahan') + teks(248, 201, 'hasil');
      const label = (x, y0, v, t, sisi) => h(v) > 9 ? teks(x, y0 - h(v) / 2 + 5, rumusSvg(t), TINTA, `text-anchor:${sisi};font-size:14px`) : ''; s.innerHTML += label(62, y, bijih, 'Fe2O3', 'end') + label(62, y - h(bijih), co, 'CO', 'end') + label(298, y, g.v, 'Fe', 'start') + label(298, y - h(g.v), co2, 'CO2', 'start');
      angka(rapi(bijih) + ' ton', rapi(co) + ' ton', rapi(co2) + ' ton'); kata(`Bahan ${rapi(bijih)} + ${rapi(co)} = <b>${rapi(bijih + co)} ton</b>. Hasil ${g.v} + ${rapi(co2)} = <b>${rapi(g.v + co2)} ton</b>.`, 'ok'); lapor(isi, {fe: g.v, bijih: +bijih.toFixed(3), co2: +co2.toFixed(3)});
    }
    segar();
  });
  misi('tanur', {limaenam: k => k.fe === 56, bijih: k => k.bijih === 200, gas: k => k.co2 === 264});
})();
