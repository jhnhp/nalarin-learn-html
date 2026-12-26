/* Alat bab Struktur Atom dan Sistem Periodik Unsur. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_atom.py.
   Warna: elektron biru, proton merah, neutron abu-abu, elektron valensi jingga, energi ungu. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), jepit = (v, a, b) => Math.max(a, Math.min(b, v)), DIAM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // angka dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×+−:<>≈·→]) /g, '\u00a0$1\u00a0').replace(/(\d) (?=(?:pm|nm|kJ|J|Hz|kV|V|A|kali|elektron|proton|neutron|orbital|juta|ribu|C\/kg|tahun)(?![\p{L}\d]))/gu, '$1\u00a0');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn, aria]) => { const b = el(`<button type="button" class="btn sm"${aria ? ` aria-label="${aria}"` : ''}>${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  // pilihan yang banyak: tombolnya dirapatkan supaya sebaris di HP
  const pilihan = (isi, label, nama, pilih) => { const t = segmen(isi, label, nama, pilih); isi.lastChild.querySelectorAll('button').forEach(b => { b.style.padding = `8px ${nama.length > 3 ? 6 : 9}px`; }); return t; };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  const garis = (d, w, t = 2, a = '') => `<path d="${d}" fill="none" style="stroke:${w}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;

  /* ---------- 1. percobaan Thomson: medan listrik menarik ke atas, medan magnet mendorong ke bawah.
     Laju elektronnya berbeda di tiap tabung, jadi arus yang meluruskannya juga berbeda. ---------- */
  const TABUNG = [['Aluminium', 20, 'Al'], ['Besi', 50 / 3, 'Fe'], ['Platina', 25, 'Pt']];   // volt yang diimbangi tiap 1 A
  buat('sinar', isi => {
    let n = 0; const temu = new Set(), pilih = segmen(isi, 'Logam katode', TABUNG.map(x => x[0]), i => { n = i; segar(); }), s = bidang(isi, 192, 'Tabung sinar katode dari samping. Sinar melewati dua pelat dan kumparan, lalu mengenai layar di kanan.'); s.style.marginTop = '10px';
    const [, atas] = lapis(s, gambar('tabung-sinar', 0, 4, 360, 160)), k = kendali(isi), V = geser(k, 'Tegangan pelat', [0, 150, 50, 0], v => v ? v + ' V' : 'tidak ada', segar), I = geser(k, 'Arus kumparan', [0, 9, .5, 0], v => v ? tulis(v, 1) + ' A' : 'tidak ada', segar), kata = kabar(isi);
    function segar(){
      const lawan = I.v * TABUNG[n][1], beda = V.v - lawan, lurus = Math.abs(beda) < .5, y0 = 84, xa = 135, xb = 205, xc = 321, a = beda * .25 / (35 * 70 + 70 * (xc - xb)), y = x => x < xa ? 0 : x < xb ? a * (x - xa) ** 2 / 2 : a * 2450 + a * 70 * (x - xb);
      let d = `M50 ${y0}`; for(let x = xa; x < xb; x += 7) d += `L${x} ${r1(y0 - y(x))}`; d += `L${xb} ${r1(y0 - y(xb))}L${xc} ${r1(y0 - y(xc))}`;
      if(lurus && V.v) temu.add(n);
      const medan = V.v ? [146, 160, 190, 204].map(x => teks(x, 58, '+', warna(BURUK)) + teks(x, 121, '−', warna(D))).join('') : '', kumparan = I.v ? `<circle cx="175" cy="84" r="40" fill="none" style="stroke:${J}" stroke-width="${r1(5 + I.v / 2)}" opacity="${r1(.3 + I.v / 18)}"/>` : '';
      atas.innerHTML = kumparan + garis(d, '#0f7a3f', 6.4, 'opacity=".28"') + garis(d, '#35c46a', 3.2) + `<circle cx="${xc}" cy="${r1(y0 - y(xc))}" r="6" fill="#8dffb0" stroke="#1f8a48" stroke-width="2"/>` + medan + kecil(42, 134, 'katode') + kecil(348, 166, 'layar', 'end')
        + TABUNG.map((t, i) => { const x = 62 + i * 92, ada = temu.has(i); return `<circle cx="${x}" cy="181" r="4.5" ${warna(ada ? H : 'var(--line-2)')}/>` + kecil(x + 9, 186, t[2] + ' ' + (ada ? '1,76' : '?'), 'start', ada ? TINTA : SAMAR); }).join('');
      kata(temu.size === 3 && lurus ? 'Ketiga logam memberi angka yang sama: <b>1,76 × 10¹¹ C/kg</b>. Butirannya selalu sama.' : lurus && V.v ? 'Lurus lagi. Tarikan listrik dan dorongan magnetnya imbang, jadi muatan per massanya bisa dihitung: <b>1,76 × 10¹¹ C/kg</b>.' : !V.v && !I.v ? 'Belum ada medan, jadi sinarnya lurus. Nyalakan tegangan pelatnya.' : V.v && !I.v ? 'Sinarnya tertarik ke pelat positif. Sekarang luruskan lagi dengan magnet.' : beda > 0 ? 'Tarikan listriknya masih menang. Tambah arus kumparannya.' : V.v ? 'Dorongan magnetnya terlalu kuat. Kurangi arusnya.' : 'Magnet dari kumparan juga membelokkan sinarnya, ke arah sebaliknya.', lurus && V.v ? 'ok' : '');
      lapor(isi, {n, V: V.v, I: I.v, beda, lurus: lurus && V.v > 0, temu: temu.size});
    }
    pilih(0); segar();
  });
  misi('sinar', {tertarik: k => k.V > 0 && k.I === 0, lurus: k => k.lurus, tiga: k => k.temu === 3});

  /* ---------- 2. percobaan Geiger dan Marsden. Jumlahnya dari rumus hamburan Rutherford untuk alfa 5,5 MeV dan
     1,2 × 10²² atom per m² (setebal dua lembar emas tipis), dengan banyak atom yang sama di keempat logam. ---------- */
  const LOGAM = [['Aluminium', 'Al', 13, '#aab6c4'], ['Tembaga', 'Cu', 29, '#d98a5a'], ['Perak', 'Ag', 47, '#c3ccd8'], ['Emas', 'Au', 79, '#f0c23f']];
  const cacah = m => { if(m > 60){ const z = Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random()); return Math.max(0, Math.round(m + z * Math.sqrt(m))); } let n = 0, q = Math.random(); while(q > Math.exp(-m)){ n++; q *= Math.random(); } return n; };
  buat('tembak', isi => {
    let n = 3, juta = 0, jml = [0, 0, 0], titik = [], jejak = [], henti = null, akhir = null; const data = LOGAM.map(() => [0, 0]), CX = 176, CY = 90, R = 76;
    const pilih = pilihan(isi, 'Logam', LOGAM.map(x => x[0]), i => { tuntas(); n = i; kosong(); segar(); }), s = bidang(isi, 280, 'Partikel alfa ditembakkan dari kiri ke lembaran logam. Layar melingkar di sekelilingnya mencatat arah setiap partikel.'); s.style.marginTop = '10px';
    const [dasar, atas] = lapis(s, ''), kata = (tombol(isi, ['Tembakkan 10 juta', mulai], ['↺', () => { tuntas(); kosong(); data.forEach(x => x.fill(0)); segar(); }, 'Ulangi dari awal']), kabar(isi));
    const kosong = () => { juta = 0; jml = [0, 0, 0]; titik = []; }, tuntas = () => { if(henti){ henti(); henti = null; akhir(); } }, sudut = (a, r = R) => [CX + r * Math.cos(a), CY + r * Math.sin(a)], acak = (a, b) => a + (b - a) * Math.random();
    const pada = (P, u) => { const L = P.slice(1).map((q, i) => Math.hypot(q[0] - P[i][0], q[1] - P[i][1])); let d = u * L.reduce((a, b) => a + b); for(let i = 0; i < L.length; i++){ if(d <= L[i]) return [0, 1].map(k => P[i][k] + (P[i + 1][k] - P[i][k]) * d / L[i]); d -= L[i]; } return P[P.length - 1]; };
    function mulai(){
      tuntas(); const z = (LOGAM[n][2] / 79) ** 2, balik = cacah(162 * z), belok = cacah(21000 * z), baru = [];
      for(let i = 0; i < 26; i++){ const y = acak(CY - 34, CY + 34), a = Math.asin((y - CY) / R) + acak(-.09, .09); baru.push([[[46, y * .25 + CY * .75], [CX, y], sudut(a)], a, 0]); }
      const tepi = (banyak, a, b, jenis) => { for(let i = 0; i < banyak; i++){ const t = (Math.random() < .5 ? 1 : -1) * acak(a, b), x = CX + 22 * (Math.floor(Math.random() * 3) - 1), y = CY + 22 * Math.round(acak(-1.4, 1.4)); baru.push([[[46, CY], [x, y], sudut(t)], t, jenis]); } };
      tepi(Math.max(1, Math.round(belok / 1800)), .5, 1.45, 1); tepi(balik ? Math.max(1, Math.round(balik / 18)) : 0, 1.75, 2.75, 2); baru.forEach(x => { x.mulai = acak(0, 1.5); });
      akhir = () => { juta += 10; data[n][0] += balik; data[n][1]++; jml = [jml[0] + 1e7 - belok - balik, jml[1] + belok, jml[2] + balik]; titik = [...titik, ...baru.map(x => [x[1], x[2]])].slice(-150); jejak = []; henti = null; segar(); };
      henti = gerakkan(2.3, t => { jejak = baru.filter(x => t > x.mulai && t < x.mulai + .75).map(x => { const u = (t - x.mulai) / .75; return [pada(x[0], u), pada(x[0], Math.max(0, u - .16)), x[2]]; }); gambarkan(); }, () => { if(henti || DIAM) akhir(); });
    }
    function latar(){
      const [a, b] = [sudut(Math.PI - .3), sudut(Math.PI + .3)], W = LOGAM[n], atom = []; for(let i = -1; i < 2; i++) for(let j = -2; j < 3; j++) atom.push(`<circle cx="${CX + 22 * i}" cy="${CY + 22 * j}" r="10.6" fill="${W[3]}" fill-opacity=".38" stroke="${W[3]}" stroke-width="1.2"/><circle cx="${CX + 22 * i}" cy="${CY + 22 * j}" r="1.9" fill="#d9493a"/>`);
      dasar.innerHTML = garis(`M${r1(a[0])} ${r1(a[1])}A${R} ${R} 0 1 0 ${r1(b[0])} ${r1(b[1])}`, 'var(--line-2)', 9) + atom.join('') + `<rect x="8" y="${CY - 17}" width="38" height="34" rx="6" fill="#7f8897"/><rect x="40" y="${CY - 4}" width="8" height="8" rx="2" fill="#2b313c"/>` + kecil(32, CY + 33, 'sumber') + kecil(32, CY + 48, 'alfa');
    }
    function gambarkan(){
      const maks = 165, dicoba = data.filter(x => x[1]).length;
      atas.innerHTML = titik.map(([a, j]) => { const [x, y] = sudut(a); return `<circle cx="${r1(x)}" cy="${r1(y)}" r="2.6" ${warna(j === 2 ? BURUK : j ? J : H)}/>`; }).join('') + jejak.map(([p, q, j]) => garis(`M${r1(q[0])} ${r1(q[1])}L${r1(p[0])} ${r1(p[1])}`, BURUK, j ? 2.6 : 1.8, 'opacity=".8"') + `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="${j ? 3.4 : 2.6}" ${warna(BURUK)}/>`).join('')
        + [[308, 82, 'hampir lurus', 0], [312, 18, 'berbelok', 1], [44, 18, 'berbalik', 2]].map(([x, y, t, j]) => kecil(x, y, t) + teks(x, y + 18, juta ? tulis(jml[j]) : '?', warna(juta ? [H, J, BURUK][j] : SAMAR))).join('')
        + kecil(180, 192, 'yang berbalik dari setiap 10 juta') + `<path d="M20 261H340" style="stroke:var(--line-2)" stroke-width="1.5"/>` + LOGAM.map((L, i) => { const x = 60 + 80 * i, v = data[i][1] ? data[i][0] / data[i][1] : 0, h = v / maks * 42; return `<rect x="${x - 17}" y="${r1(261 - h)}" width="34" height="${r1(h)}" ${warna(BURUK, `opacity:${i === n ? 1 : .55}`)}/>` + teks(x, 256 - h, data[i][1] ? tulis(v) : '?', warna(data[i][1] ? TINTA : SAMAR)) + kecil(x, 276, `${L[1]}, inti ${L[2]}+`, 'middle', i === n ? TINTA : SAMAR); }).join('');
      return dicoba;
    }
    function segar(){
      latar(); const dicoba = gambarkan();
      kata(!juta ? (data.some(x => x[1]) ? `Sekarang ${LOGAM[n][0].toLowerCase()}. Tembakkan, lalu bandingkan batangnya.` : 'Satu titik merah mewakili sekitar 18 partikel yang berbalik.') : dicoba === 4 ? 'Makin besar muatan intinya, makin banyak yang berbalik. Inti itulah yang menolak partikel alfa.' : `Dari ${juta} juta partikel, <b>${tulis(jml[2])}</b> berbalik arah. ${n === 3 ? 'Sisanya menembus emas.' : 'Bandingkan dengan logam lain.'}`, dicoba === 4 ? 'ok' : '');
      lapor(isi, {n, juta, balik: jml[2], dicoba});
    }
    pilih(3); segar();
  });
  misi('tembak', {lurus: k => k.n === 3 && k.juta > 0, balik: k => k.balik >= 300, logam: k => k.dicoba === 4});

  /* ---------- 3. mengenali sinar misterius dari berilium dengan tiga pengujian ---------- */
  buat('selidik', isi => {
    const SINAR = [['Elektron', '#2f62d9'], ['Proton', '#d9493a'], ['Sinar misterius', '#7d8798']], JAWAB = [['ke pelat +', 'tertahan', 'tertahan'], ['ke pelat −', 'tertahan', 'tertahan'], ['lurus', 'tembus', 'proton keluar']];
    let n = 0, u = 0, henti = null; const sudah = new Set(), tandaiS = pilihan(isi, 'Sinar yang diuji', ['Elektron', 'Proton', 'Misterius'], i => { n = i; jalan(); }), tandaiU = pilihan(isi, 'Benda uji', ['Pelat', 'Timbal', 'Parafin'], i => { u = i; jalan(); }), s = (isi.lastChild.style.marginTop = '8px', bidang(isi, 256, 'Sinar dari kiri melewati benda uji di tengah, lalu menuju detektor di kanan. Hasilnya dicatat di tabel.')); s.style.marginTop = '10px';
    const [dasar, atas] = lapis(s, ''), kata = kabar(isi), Y = 70, X0 = 62, X1 = 306;
    // lintasan tiap sinar: daftar titik, dan apa yang keluar dari parafin
    const jalur = () => { if(u === 0){ const a = [-.0062, .0022, 0][n], P = [[X0, Y]]; for(let x = 142; x <= X1; x += 6) P.push([x, x < 218 ? Y + a * (x - 142) ** 2 : Y + a * 76 ** 2 + a * 152 * (x - 218)]); return P.filter(p => p[1] > 14 && p[1] < 128); } return n < 2 ? [[X0, Y], [156, Y]] : u === 1 ? [[X0, Y], [X1, Y]] : [[X0, Y], [180, Y]]; };
    function latar(){
      const [, w] = SINAR[n], benda = u === 0 ? `<rect x="142" y="14" width="76" height="9" rx="3" fill="#d9493a"/><rect x="142" y="118" width="76" height="9" rx="3" fill="#2f62d9"/>` + [160, 180, 200].map(x => teks(x, 38, '+', warna(BURUK)) + teks(x, 113, '−', warna(D))).join('') : u === 1 ? `<rect x="158" y="22" width="44" height="96" rx="5" fill="#7f8897"/><path d="M158 34H202M158 106H202" stroke="#626b7a" stroke-width="1.5"/>` : `<rect x="158" y="22" width="44" height="96" rx="9" fill="#f1e3c2" stroke="#d6c08e" stroke-width="1.5"/>` + [38, 56, 84, 102].map((y, i) => `<circle cx="${170 + (i % 2) * 20}" cy="${y}" r="4" fill="#d9493a" fill-opacity=".45"/>`).join('');
      dasar.innerHTML = `<rect x="10" y="${Y - 21}" width="48" height="42" rx="7" fill="#3c4656"/><rect x="50" y="${Y - 7}" width="11" height="14" rx="3" fill="${w}"/>` + kecil(34, Y + 38, 'sumber') + `<rect x="${X1}" y="18" width="16" height="104" rx="5" fill="#2b3545"/>` + kecil(330, 138, 'detektor', 'middle') + benda + (u ? kecil(180, 138, u === 1 ? 'timbal tebal' : 'lilin parafin') : kecil(180, 142, 'pelat bermuatan'));
    }
    function gambarkan(t, tuntas){
      const P = jalur(), w = SINAR[n][1], L = P.length - 1, d = p => p.map((q, i) => (i ? 'L' : 'M') + r1(q[0]) + ' ' + r1(q[1])).join(''), butir = (x, y, c, r = 4.2) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${c}" stroke="var(--surface)" stroke-width="1"/>`, titik = [];
      const kumulatif = [0]; for(let i = 1; i <= L; i++) kumulatif.push(kumulatif[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const total = kumulatif[L], di = v => { let i = 1; while(i < L && kumulatif[i] < v) i++; const f = Math.min(1, (v - kumulatif[i - 1]) / (kumulatif[i] - kumulatif[i - 1])); return [0, 1].map(k => P[i - 1][k] + (P[i][k] - P[i - 1][k]) * f); };
      for(let k = 0; k < 6; k++){ const v = (t - k * .28) * 260; if(v > 0 && v < total) titik.push(butir(...di(v), w)); if(n === 2 && u === 2 && v > total){ const e = v - total, a = [-.24, .16, -.05, .28, -.14, .06][k], x = 186 + e * Math.cos(a), y = Y + [-14, 12, 0, 20, -24, 8][k] * Math.min(1, e / 30) + e * Math.sin(a) * .6; if(x < X1) titik.push(butir(x, y, '#d9493a', 5)); } }
      const tembus = u === 0 || n === 2, kena = tuntas && tembus ? (u === 2 ? [Y - 24, Y + 6, Y + 26] : [P[L][1]]).map(y => P[L][0] > 290 || u === 2 ? `<circle cx="${X1 + 8}" cy="${r1(y)}" r="5" fill="#8dffb0" stroke="#1f8a48" stroke-width="2"/>` : '').join('') : '';
      atas.innerHTML = garis(d(P), w, 2, 'opacity=".45" stroke-dasharray="5 5"') + (n === 2 && u === 2 && tuntas ? [[-24, -.1], [6, .02], [26, .08]].map(([y]) => garis(`M202 ${Y + y * .7}L${X1} ${Y + y}`, '#d9493a', 2, 'opacity=".6"')).join('') : '') + titik.join('') + kena + (tuntas && !tembus ? teks(140, Y - 12, 'berhenti', warna(TINTA, 'font-size:13px')) : '') + tabel();
    }
    const tabel = () => { const K = [138, 224, 310]; return `<rect x="4" y="150" width="352" height="104" rx="10" style="fill:var(--surface-2)"/>` + ['pelat', 'timbal', 'parafin'].map((t, i) => kecil(K[i], 168, t)).join('') + SINAR.map((x, i) => { const y = 191 + i * 24; return `<path d="M12 ${y - 16}H348" style="stroke:var(--line-2)"/>` + kecil(12, y, i === 2 ? 'misterius' : x[0].toLowerCase(), 'start', TINTA) + K.map((k, j) => kecil(k, y, sudah.has(i * 3 + j) ? JAWAB[i][j] : '?', 'middle', sudah.has(i * 3 + j) ? (i === 2 ? H : TINTA) : SAMAR)).join(''); }).join(''); };
    function jalan(){ if(henti) henti(); latar(); kata('Lihat apa yang terjadi di benda uji.'); henti = gerakkan(2.5, t => gambarkan(t, false), () => { sudah.add(n * 3 + u); gambarkan(9, true); simpul(); }); }
    function simpul(){
      const pelat = [0, 3, 6].every(i => sudah.has(i)), semua = [6, 7, 8].every(i => sudah.has(i));
      kata(semua ? 'Netral, menembus timbal, dan sanggup melempar proton dari lilin. Butirannya pasti kira-kira <b>seberat proton</b>.' : n === 2 ? ['Tidak tertarik ke pelat mana pun. Sinar ini <b>netral</b>.', 'Timbal setebal ini tidak menahannya. Sinar ini menembus jauh.', 'Dari lilin keluar proton yang terlempar kencang. Ada yang menabraknya.'][u] : u === 0 ? `${SINAR[n][0]} tertarik ke pelat ${n ? 'negatif, jadi muatannya positif' : 'positif, jadi muatannya negatif'}.` : `${SINAR[n][0]} berhenti di dalam ${u === 1 ? 'timbal' : 'parafin'}.`, n === 2 ? 'ok' : '');
      lapor(isi, {pelat, timbal: sudah.has(7), parafin: sudah.has(8)});
    }
    tandaiS(0); tandaiU(0); jalan();
  });
  misi('selidik', {pelat: k => k.pelat, timbal: k => k.timbal, parafin: k => k.parafin});

  /* ---------- 4. peta nuklida: baris proton, kolom neutron ---------- */
  buat('nuklida', isi => {
    const SIM = ['', 'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O'], ADA = {1: [0, 1, -2], 2: [1, 2], 3: [3, 4], 4: [-3, 5], 5: [5, 6], 6: [-5, 6, 7, -8], 7: [-6, 7, 8], 8: [-7, 8, 9, 10]}, X = nn => 42 + nn * 29, Y = z => 26 + (8 - z) * 26, pangkat = v => String(v).replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
    let A = null, C = null; const temu = new Set(), s = bidang(isi, 262, 'Peta nuklida. Jumlah proton makin besar ke atas, jumlah neutron makin besar ke kanan.'); s.style.touchAction = 'manipulation';
    const kata = kabar(isi), [ulang] = tombol(isi, ['Pilih pasangan lain', () => { A = C = null; segar(); }]);
    const kait = () => { if(!A || !C) return null; const [z1, n1] = A, [z2, n2] = C; return z1 === z2 ? 'isotop' : z1 + n1 === z2 + n2 ? 'isobar' : n1 === n2 ? 'isoton' : 'tidak'; };
    s.addEventListener('click', ev => { const g = ev.target.closest('[data-z]'); if(!g) return; const p = [+g.dataset.z, +g.dataset.n]; if(!A || C) { A = p; C = null; } else if(p[0] !== A[0] || p[1] !== A[1]) C = p; segar(); });
    s.addEventListener('keydown', ev => { if(ev.key === 'Enter' || ev.key === ' '){ ev.preventDefault(); ev.target.dispatchEvent(new MouseEvent('click', {bubbles: true})); } });
    function segar(){
      const r = kait(); if(r && r !== 'tidak') temu.add(r);
      const jalur = !r || r === 'tidak' ? '' : r === 'isotop' ? `<rect x="${X(-.42)}" y="${Y(A[0]) + 1}" width="${29 * 11}" height="24" rx="7" ${warna(J, 'opacity:.22')}/>` : r === 'isoton' ? `<rect x="${X(A[1]) - 13}" y="${Y(8) - 1}" width="27" height="${26 * 8 + 2}" rx="7" ${warna(H, 'opacity:.22')}/>` : (() => { const m = A[0] + A[1], z1 = Math.min(8, m), z2 = Math.max(1, m - 10); return garis(`M${X(m - z1)} ${Y(z1) + 13}L${X(m - z2)} ${Y(z2) + 13}`, U, 22, 'opacity=".22"'); })();
      let t = jalur; for(let z = 1; z < 9; z++){ t += teks(18, Y(z) + 18, z + '', warna(BURUK, 'font-size:13px')); for(const v of ADA[z]){ const nn = Math.abs(v), goyah = v < 0, a = A && A[0] === z && A[1] === nn, c = C && C[0] === z && C[1] === nn; t += `<g data-z="${z}" data-n="${nn}" tabindex="0" role="button" aria-label="${SIM[z]}-${z + nn}${goyah ? ', radioaktif' : ''}" style="cursor:pointer"><rect x="${X(nn) - 13}" y="${Y(z) + 1}" width="27" height="24" rx="5" style="fill:${a || c ? 'var(--w-d)' : goyah ? 'var(--surface)' : 'var(--surface-2)'};stroke:${a || c ? 'var(--w-d)' : goyah ? BURUK : 'var(--line-2)'}" stroke-width="1.5" ${goyah && !a && !c ? 'stroke-dasharray="3 3"' : ''}/><text x="${X(nn) + .5}" y="${Y(z) + 18}" text-anchor="middle" font-size="13" font-weight="700" style="fill:${a || c ? 'var(--surface)' : TINTA}">${pangkat(z + nn)}${SIM[z]}</text></g>`; } }
      for(let v = 0; v <= 10; v++) t += kecil(X(v), 252, v + '', 'middle', SAMAR);
      s.innerHTML = t + kecil(4, 16, 'proton', 'start', BURUK) + kecil(356, 236, 'neutron →', 'end') + kecil(356, 16, 'garis putus = radioaktif', 'end');
      const nama = p => `<b>${SIM[p[0]]}-${p[0] + p[1]}</b>`, rinci = p => `${p[0]} proton, ${p[1]} neutron`;
      kata(!A ? 'Ketuk dua kotak untuk membandingkannya.' : !C ? `${nama(A)}: ${rinci(A)}. Ketuk satu lagi.` : r === 'tidak' ? `${nama(A)} dan ${nama(C)} tidak punya jumlah yang sama. Coba yang sebaris, sekolom, atau semiring.` : `${nama(A)} dan ${nama(C)} adalah <b>${r}</b>: ${r === 'isotop' ? `sama-sama ${A[0]} proton, jadi unsurnya sama` : r === 'isobar' ? `nomor massanya sama, ${A[0] + A[1]}` : `sama-sama ${A[1]} neutron`}.`, r && r !== 'tidak' ? 'ok' : '');
      ulang.disabled = !A; lapor(isi, {r});
    }
    segar();
  });
  misi('nuklida', {isotop: k => k.r === 'isotop', isobar: k => k.r === 'isobar', isoton: k => k.r === 'isoton'});
})();
