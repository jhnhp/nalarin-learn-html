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

  /* ---------- 5. tingkat energi hidrogen: E = -21,8/n² (× 10⁻¹⁹ J), panjang gelombang = 1.989/ΔE nm ---------- */
  // warna kira-kira cahaya tampak; null berarti tidak terlihat mata
  const cahaya = l => { const R = [[380, 130, 60, 190], [430, 96, 70, 255], [450, 60, 100, 255], [486, 0, 200, 225], [510, 20, 210, 90], [560, 170, 215, 0], [582, 255, 212, 0], [600, 255, 150, 0], [640, 255, 55, 35], [710, 205, 20, 20]]; if(l < 380 || l > 750) return null; let i = 0; while(i < R.length - 2 && l > R[i + 1][0]) i++; const a = R[i], b = R[i + 1], t = jepit((l - a[0]) / (b[0] - a[0]), 0, 1); return `rgb(${[1, 2, 3].map(k => Math.round(a[k] + (b[k] - a[k]) * t))})`; };
  buat('tangga', isi => {
    const Y = [0, 190, 148, 116, 88, 62, 38], NAMA_W = {3: 'merah', 4: 'biru kehijauan', 5: 'biru', 6: 'ungu'}, X = l => l - 370; let n = 1, y = Y[1], henti = null, foton = null, dari = 0; const muncul = new Map();
    const s = bidang(isi, 264, 'Enam tingkat energi atom hidrogen, dari n = 1 di bawah sampai n = 6 di atas. Ketuk sebuah tingkat untuk memindahkan elektronnya.'), kata = kabar(isi); s.style.touchAction = 'manipulation';
    const beda = (a, b) => 21.8 * Math.abs(1 / a ** 2 - 1 / b ** 2);
    s.addEventListener('click', ev => { const g = ev.target.closest('[data-n]'); if(g) pindah(+g.dataset.n); });
    s.addEventListener('keydown', ev => { if((ev.key === 'Enter' || ev.key === ' ') && ev.target.dataset.n){ ev.preventDefault(); pindah(+ev.target.dataset.n); } });
    function pindah(m){
      if(henti){ henti(); henti = null; } if(m === n){ kata('Elektronnya sudah di situ. Ketuk tingkat yang lain.'); return; }
      const a = n, E = beda(a, m), l = 1989 / E, turun = m < a, w = cahaya(l); n = m; dari = a; if(turun && m === 2) muncul.set(a, l);
      henti = gerakkan(1.2, t => { const u = jepit(turun ? t / .4 : (t - .7) / .4, 0, 1); y = Y[a] + (Y[m] - Y[a]) * u * u * (3 - 2 * u); foton = {l, w, turun, m: turun ? jepit((t - .25) / .9, 0, 1) : jepit(t / .8, 0, 1), y: (Y[a] + Y[m]) / 2, E, sebut: w ? (turun && m === 2 ? NAMA_W[a] : 'cahaya tampak') : l < 380 ? 'ultraungu' : 'inframerah'}; gambarkan(); }, () => { henti = null; y = Y[n]; gambarkan(); });
      kata(turun ? `Jatuh dari n = ${a} ke n = ${m}. Selisih energinya keluar sebagai ${w ? `cahaya <b>${NAMA_W[a]}</b>` : `<b>${l < 380 ? 'sinar ultraungu' : 'sinar inframerah'}</b>, yang tidak terlihat mata`}.` : `Naik dari n = ${a} ke n = ${m}. Untuk naik, elektron harus <b>menyerap</b> energi.${m > 2 ? ' Sekarang jatuhkan.' : ''}`, turun ? 'ok' : '');
      lapor(isi, {dari: a, ke: m, garis: muncul.size});
    }
    function gambarkan(){
      let t = ''; for(let i = 1; i <= 6; i++){ const atas = i < 6 ? (Y[i] + Y[i + 1]) / 2 : Y[6] - 14, bawah = i > 1 ? (Y[i] + Y[i - 1]) / 2 : Y[1] + 16; t += `<g data-n="${i}" tabindex="0" role="button" aria-label="Pindahkan elektron ke n = ${i}" style="cursor:pointer"><rect x="4" y="${atas}" width="196" height="${bawah - atas}" fill="transparent"/><path d="M58 ${Y[i]}H196" style="stroke:${i === n ? U : 'var(--line-2)'}" stroke-width="${i === n ? 4 : 3}" stroke-linecap="round"/></g>` + `<g style="pointer-events:none">${teks(30, Y[i] + 5, 'n = ' + i, i === n ? '' : warna(SAMAR))}</g>`; }
      if(foton){ const f = foton, p = jepit(f.l / 30, 7, 26), x1 = 214, x2 = 214 + 134 * f.m, w = f.w || SAMAR; let d = ''; for(let x = x1; x <= x2; x += 1.5) d += (d ? 'L' : 'M') + x + ' ' + r1(f.y + 9 * Math.sin((x - x1) / p * 2 * Math.PI)); if(f.m > .02) t += garis(d, w, 3, f.w ? '' : 'stroke-dasharray="4 5"'); if(f.m > .95){ t += teks(281, f.y - 18, f.sebut + (f.w ? `, ${Math.round(f.l)} nm` : ''), warna(TINTA, 'font-size:13px')) + kecil(281, f.y + 27, `${tulis(f.E, 2)} × 10⁻¹⁹ J`); } }
      t += `<circle cx="127" cy="${r1(y)}" r="8.5" fill="#2f62d9" stroke="var(--surface)" stroke-width="2" style="pointer-events:none"/><text x="127" y="${r1(y + 4.5)}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" style="pointer-events:none">−</text>`;
      t += `<rect x="20" y="222" width="320" height="22" rx="4" fill="#0b0d14"/>` + [...muncul].map(([, l]) => `<rect x="${r1(X(l) - 1.6)}" y="222" width="3.2" height="22" fill="${cahaya(l)}"/>`).join('') + [400, 500, 600, 700].map(l => kecil(X(l), 260, l + (l === 700 ? ' nm' : ''), l === 700 ? 'end' : 'middle')).join('');
      s.innerHTML = t;
    }
    kata('Elektron hidrogen ada di tingkat terendah. Ketuk tingkat yang lebih tinggi.'); gambarkan(); lapor(isi, {dari, ke: 1, garis: 0});
  });
  misi('tangga', {merah: k => k.dari === 3 && k.ke === 2, empat: k => k.garis === 4, uv: k => k.dari > 1 && k.ke === 1});

  /* sidik jari spektrum: garis terkuat tiap unsur (nm) */
  buat('sidik', isi => {
    const G = {Hidrogen: [656.3, 486.1, 434, 410.2], Helium: [667.8, 587.6, 501.6, 447.1], Natrium: [589, 589.6], Neon: [585.2, 603, 614.3, 626.6, 633.4, 640.2, 650.7, 659.9, 692.9], Raksa: [404.7, 435.8, 546.1, 577, 579.1]}, NM = Object.keys(G), SAMPEL = [['Gerhana', ['Hidrogen', 'Helium']], ['Lampu jalan', ['Natrium']], ['Reklame', ['Neon']]], X = l => 74 + (l - 395) * 278 / 305, Z = l => 74 + (l - 584) * 278 / 8;
    let k = 0; const pasang = new Set(), tuntas = new Set(), pilih = pilihan(isi, 'Cahaya yang diselidiki', SAMPEL.map(x => x[0]), i => { k = i; pasang.clear(); segar(); }), s = bidang(isi, 262, 'Spektrum cahaya yang diselidiki di atas, spektrum lima unsur di bawahnya. Ketuk unsur untuk memasangnya.'), kata = kabar(isi); s.style.marginTop = '10px'; s.style.touchAction = 'manipulation';
    const tekan = u => { pasang.has(u) ? pasang.delete(u) : pasang.add(u); segar(); }, pita = (y, h, L, x = X) => `<rect x="70" y="${y}" width="286" height="${h}" rx="4" fill="#0b0d14"/>` + L.map(l => `<rect x="${r1(x(l) - 1.3)}" y="${y}" width="2.6" height="${h}" fill="${cahaya(l)}"/>`).join('');
    s.addEventListener('click', ev => { const g = ev.target.closest('[data-u]'); if(g) tekan(g.dataset.u); }); s.addEventListener('keydown', ev => { if((ev.key === 'Enter' || ev.key === ' ') && ev.target.dataset.u){ ev.preventDefault(); const u = ev.target.dataset.u; tekan(u); s.querySelector(`[data-u="${u}"]`).focus(); } });
    function segar(){
      const isiS = SAMPEL[k][1], garisS = isiS.flatMap(u => G[u]), punya = l => [...pasang].some(u => G[u].includes(l)), salah = [...pasang].filter(u => !isiS.includes(u)), sisa = garisS.filter(l => !punya(l)).length, benar = !sisa && !salah.length, dekat = l => l > 584.2 && l < 591.8; if(benar) tuntas.add(k);
      s.innerHTML = kecil(4, 31, 'cahaya', 'start', TINTA) + kecil(4, 46, 'ini', 'start', TINTA) + pita(14, 34, garisS) + garisS.filter(punya).map(l => `<path d="M${r1(X(l))} 50l-4 7h8z" ${warna(H)}/>`).join('')
        + NM.map((u, i) => { const y = 64 + i * 27, ada = pasang.has(u); return `<g data-u="${u}" tabindex="0" role="button" aria-pressed="${ada}" aria-label="${u}" style="cursor:pointer"><rect x="0" y="${y - 3}" width="358" height="26" rx="7" style="fill:${ada ? 'var(--surface-2)' : 'transparent'}"/>${pita(y, 20, G[u])}<rect x="70" y="${y}" width="286" height="20" rx="4" fill="none" style="stroke:${ada ? (isiS.includes(u) ? H : BURUK) : 'transparent'}" stroke-width="2.4"/>${kecil(4, y + 15, u, 'start', ada ? (isiS.includes(u) ? H : BURUK) : TINTA)}</g>`; }).join('')
        + kecil(211, 214, 'bagian kuning, diperbesar') + pita(220, 18, garisS.filter(dekat), Z) + pita(240, 18, [...pasang].flatMap(u => G[u]).filter(dekat), Z) + kecil(4, 234, 'cahaya', 'start') + kecil(4, 254, 'unsur', 'start');
      kata(!pasang.size ? 'Ketuk unsur yang garisnya cocok.' : k === 0 && pasang.has('Natrium') ? 'Garis natrium ada di sebelah kanan garis misterius itu. Dekat, tetapi <b>bukan</b> yang sama.' : salah.length ? `${salah[0]} punya garis yang tidak ada di cahaya ini. Lepaskan lagi.` : benar ? `Semua garisnya sudah ada pemiliknya: <b>${isiS.join(' dan ').toLowerCase()}</b>.` : `Cocok, tetapi ${sisa} garis belum ada pemiliknya.`, benar ? 'ok' : '');
      lapor(isi, {k, kuning: k === 0 && pasang.has('Natrium'), benar, tuntas: tuntas.size, matahari: tuntas.has(0), lampu: tuntas.has(1) && tuntas.has(2)});
    }
    pilih(0); segar();
  });
  misi('sidik', {kuning: k => k.kuning, matahari: k => k.matahari, lampu: k => k.lampu});

  /* ---------- 6. elektron satu per satu lewat dua celah. Peluang jatuhnya: cos² (dua celah) kali sinc² (lebar celah) ---------- */
  buat('celah', isi => {
    const X0 = 122, W = 232, Y0 = 12, HL = 158, BIN = 58; let dua = true, n = 0, henti = null, kilat = null, hit = Array(BIN).fill(0);
    const pilih = pilihan(isi, 'Banyak celah', ['Dua celah', 'Satu celah'], i => { dua = !i; kosong(); }), s = bidang(isi, 240, 'Kiri: elektron keluar dari sumber, melewati celah, lalu mengenai layar. Kanan: layar dilihat dari depan.'); s.style.marginTop = '10px'; const [dasar, atas] = lapis(s, ''), layar = document.createElementNS('http://www.w3.org/2000/svg', 'g'); s.insertBefore(layar, atas);
    tombol(isi, ['1 elektron', () => tembak(1)], ['+100', () => tembak(100)], ['+5.000', () => tembak(5000)]); const kata = kabar(isi);
    const sinc = x => x ? Math.sin(x) / x : 1, peluang = x => sinc(3.0 * x) ** 2 * (dua ? Math.cos(Math.PI * 4.5 * x) ** 2 : 1), undi = () => { for(;;){ const x = 2 * Math.random() - 1; if(Math.random() < peluang(x)) return x; } };
    const kosong = () => { if(henti){ henti(); henti = null; } n = 0; hit = Array(BIN).fill(0); layar.innerHTML = ''; kilat = null; latar(); segar(); };
    function tambah(b){ let d = ''; for(let i = 0; i < b; i++){ const x = undi(), px = X0 + W / 2 + x * W / 2, py = Y0 + 5 + Math.random() * (HL - 10); hit[Math.min(BIN - 1, Math.floor((x + 1) / 2 * BIN))]++; if(n < 7000) d += `M${r1(px)} ${r1(py)}h.01`; n++; kilat = [px, py]; } if(d) layar.insertAdjacentHTML('beforeend', `<path d="${d}" stroke="#b9ffd0" stroke-width="${b === 1 && n < 400 ? 2.8 : 1.7}" stroke-linecap="round" fill="none"/>`); }
    function tembak(b){
      if(henti){ henti(); henti = null; } let sudah = 0; const lama = b === 1 ? .7 : b === 100 ? 1.2 : 2.2;
      henti = gerakkan(lama, t => { const harus = b === 1 ? (t >= lama ? 1 : 0) : Math.floor(b * t / lama); if(harus > sudah){ tambah(harus - sudah); sudah = harus; } gambarkan(b === 1 ? t / lama : (t * 2.2) % 1); }, () => { henti = null; gambarkan(0); segar(); });
    }
    const latar = () => { const C = dua ? [[14, 70], [82, 88], [100, 166]] : [[14, 70], [82, 166]]; dasar.innerHTML = `<rect x="${X0}" y="${Y0}" width="${W}" height="${HL}" rx="6" fill="#0b0d14"/>` + C.map(([a, b]) => `<rect x="54" y="${a}" width="7" height="${b - a}" rx="1.5" fill="#7f8897"/>`).join('') + `<rect x="4" y="80" width="24" height="24" rx="5" fill="#3c4656"/><rect x="26" y="88" width="7" height="8" rx="2" fill="#2f62d9"/><rect x="98" y="14" width="6" height="152" rx="2" fill="#2b3545"/>` + kecil(2, 122, 'sumber', 'start') + kecil(57, 184, 'celah') + kecil(100, 184, 'layar') + kecil(X0, 234, 'jumlah titik di tiap tempat', 'start'); };
    function gambarkan(t = 0){
      const maks = Math.max(8, ...hit), lb = W / BIN, y0 = 217; let a = '';
      if(t > 0){ const x = 33 + t * 65; a += x < 54 ? `<circle cx="${r1(x)}" cy="92" r="3.6" fill="#2f62d9"/>` : (dua ? [76, 94] : [76]).map(y => { const r = Math.min(38, x - 57); return garis(`M${r1(57 + r * .5)} ${r1(y - r * .87)}A${r1(r)} ${r1(r)} 0 0 1 ${r1(57 + r * .5)} ${r1(y + r * .87)}`, D, 1.8, 'opacity=".8"'); }).join(''); }
      a += hit.map((v, i) => v ? `<rect x="${r1(X0 + i * lb)}" y="${r1(y0 - 38 * v / maks)}" width="${r1(lb - .6)}" height="${r1(38 * v / maks)}" ${warna(D)}/>` : '').join('') + `<path d="M${X0} ${y0 + .5}H${X0 + W}" style="stroke:var(--line-2)"/>`; if(kilat && n < 60) a += `<circle cx="${r1(kilat[0])}" cy="${r1(kilat[1])}" r="6" fill="none" stroke="#fff" stroke-width="1.4"/>`; atas.innerHTML = a;
    }
    function segar(){
      gambarkan(); const banyak = tulis(n);
      kata(!n ? (dua ? 'Tembakkan satu elektron dulu.' : 'Satu celah sudah ditutup. Tembakkan lagi.') : n < 30 ? `${banyak} elektron. Setiap elektron tiba sebagai <b>satu titik</b>, di tempat yang tidak bisa ditebak.` : n < 3000 ? `${banyak} elektron. Titik-titiknya masih tampak acak. Tambah lagi.` : dua ? `${banyak} elektron. Muncul garis terang dan gelap, <b>pola gelombang</b>, padahal elektronnya lewat satu per satu.` : `${banyak} elektron. Garisnya hilang. Pola tadi butuh kedua celah sekaligus.`, n >= 3000 ? 'ok' : '');
      lapor(isi, {dua, n});
    }
    pilih(0); latar(); segar();
  });
  misi('celah', {satu: k => k.dua && k.n > 0 && k.n < 30, pola: k => k.dua && k.n >= 3000, tutup: k => !k.dua && k.n >= 3000});

  /* ---------- 8. alamat elektron: n lantai, l lorong, m kamar, s ranjang ---------- */
  const BLOK = {s: '#f08a3c', p: '#2f9e74', d: '#3f7fe0', f: '#9a5bd0'}, tanda = v => v > 0 ? '+' + v : v < 0 ? '−' + -v : '0';
  buat('alamat', isi => {
    const s = bidang(isi, 216, 'Asrama empat lantai. Setiap lantai punya lorong s, p, d, f, dan setiap kamar punya dua ranjang.'), k = kendali(isi), N = geser(k, 'n, lantai', [1, 4, 1, 1], v => v, segar), L = geser(k, 'l, lorong', [0, 3, 1, 0], v => `${v}, lorong ${'spdf'[v]}`, segar), M = geser(k, 'm, kamar', [-3, 3, 1, 0], tanda, segar); let atasnya = true; const pilih = pilihan(isi, 's, ranjang', ['s = +½, atas', 's = −½, bawah'], i => { atasnya = !i; segar(); }), kata = kabar(isi); isi.querySelector('.deret').style.marginTop = '12px';
    const XG = [42, 68, 126, 216], KATA = ['satu kamar', 'tiga kamar', 'lima kamar', 'tujuh kamar'];
    function segar(){
      const n = N.v, l = L.v, m = M.v, adaL = l < n, ada = adaL && Math.abs(m) <= l; let t = '';
      for(let a = 1; a <= 4; a++){ const y = 6 + (4 - a) * 53; t += `<rect x="4" y="${y}" width="352" height="49" rx="7" style="fill:var(--surface-2);stroke:${a === n ? 'var(--w-d)' : 'transparent'}" stroke-width="2"/>` + teks(22, y + 33, a + '', warna(a === n ? D : SAMAR, 'font-size:18px')); for(let b = 0; b < a; b++){ const w = BLOK['spdf'[b]], aktif = a === n && b === l; t += kecil(XG[b] + (2 * b + 1) * 8.5, y + 13, a + 'spdf'[b], 'middle', aktif ? TINTA : SAMAR); for(let i = 0; i <= 2 * b; i++){ const x = XG[b] + i * 17, ini = aktif && ada && i - b === m; t += `<rect x="${x + 1}" y="${y + 17}" width="15" height="28" rx="3" fill="${w}" fill-opacity="${aktif ? .3 : .14}" stroke="${w}" stroke-opacity="${aktif ? 1 : .55}" stroke-width="${ini ? 2.4 : 1}"/><path d="M${x + 3} ${y + 31}H${x + 14}" stroke="${w}" stroke-opacity=".6"/>` + (ini ? `<circle cx="${x + 8.5}" cy="${y + (atasnya ? 24 : 38)}" r="5" fill="#2f62d9" stroke="#fff" stroke-width="1.4"/>` : ''); } } }
      s.innerHTML = t; const nama = n + 'spdf'[l];
      kata(!adaL ? `Alamat ini tidak ada. Lantai ${n} hanya punya lorong ${['', 's', 's dan p', 's, p, dan d'][n]}, jadi nomor lorongnya paling besar ${n - 1}.` : !ada ? `Alamat ini tidak ada. Lorong ${'spdf'[l]} hanya punya ${KATA[l]}: m dari ${tanda(-l)} sampai ${tanda(l)}.` : `Alamatnya ada, di orbital <b>${nama}</b>. Lantai ${n} punya ${n * n} kamar, jadi muat ${2 * n * n} elektron.`, ada ? 'ok' : 'no');
      lapor(isi, {n, l, m, ada});
    }
    pilih(0); segar();
  });
  misi('alamat', {tengah: k => k.n === 2 && k.l === 1 && k.m === 0, mustahil: k => !k.ada, lorong: k => k.ada && k.l === 3});
})();
