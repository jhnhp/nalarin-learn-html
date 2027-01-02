/* Alat bab Ekologi dan Pelestarian Lingkungan. Angkanya data contoh, kecuali titik pencatatan di alat pulau. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, sikap, pilihSikap, goyang} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_ekologi7.py
  const D = 'var(--w-d)', J = 'var(--w-j)', S = 'var(--w-s)', H = 'var(--w-h)';
  const kata = (x, y, t, k = {}) => `<text x="${x}" y="${y}" font-size="${k.u || 13}" font-weight="${k.b || 600}" fill="${k.w || 'var(--ink)'}" text-anchor="${k.a || 'middle'}"${k.tepi ? ' paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round"' : ''}>${t}</text>`;
  const garis = (x1, y1, x2, y2, w = 'var(--ink)', t = 2) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="${w}" stroke-width="${t}" stroke-linecap="round"/>`;
  const kabarBaru = isi => { const p = el('<p aria-live="polite" style="margin:10px 0 0;min-height:3em"></p>'); isi.appendChild(p); return p; };
  const tombol = (isi, nama, fn) => { const d = el(`<div class="deret"><button type="button" class="btn">${nama}</button></div>`), b = d.firstElementChild; isi.appendChild(d); b.onclick = fn; return b; };
  const besar = t => t[0].toUpperCase() + t.slice(1);
  // titik di gambar yang bisa ditekan dengan jari atau papan ketik
  const titikTekan = (atas, x, y, r, nama, i, dalam) => `<g role="button" tabindex="0" aria-label="${nama}" data-i="${i}" style="cursor:pointer"><circle cx="${x}" cy="${y}" r="${r}" fill="transparent"/>${dalam}</g>`;
  const dengarkan = (s, fn) => { const ke = e => { const g = e.target.closest('[data-i]'); if(g) fn(+g.dataset.i, g); }; s.addEventListener('click', ke); s.addEventListener('keydown', e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); ke(e); } }); };

  /* ---------- 1. kolam ---------- */
  buat('kolam', isi => {
    const ISI = [['Ikan', 184, 128, 0, 'bernapas, makan, dan berkembang biak'], ['Katak', 72, 116, 0, 'bergerak mencari makan dan bertelur'], ['Capung', 206, 55, 0, 'tumbuh dari telur menjadi serangga bersayap'], ['Siput', 304, 88, 0, 'makan, tumbuh, dan berkembang biak'], ['Teratai', 112, 106, 0, 'tumbuh dan membuat makanannya sendiri'], ['Alang-alang', 46, 44, 0, 'tumbuh dan bertambah banyak'], ['Air', 238, 144, 1, 'tidak hidup, tetapi menjadi tempat tinggal ikan'], ['Batu', 290, 118, 1, 'tidak tumbuh dan tidak bernapas'], ['Lumpur', 26, 172, 1, 'bukan makhluk hidup, walaupun banyak bakteri tinggal di dalamnya'], ['Cahaya Matahari', 326, 24, 1, 'tidak hidup, tetapi dipakai teratai membuat makanan']];
    let cari = 0; const kena = new Set(), s = bidang(isi, 190, 'Kolam dengan sepuluh titik yang bisa ditekan: enam makhluk hidup dan empat benda tak hidup.'), [, atas] = lapis(s, `<clipPath id="kolam-tepi"><rect width="360" height="190" rx="10"/></clipPath><image href="${GAMBAR}kolam.webp" width="360" height="190" clip-path="url(#kolam-tepi)"/><circle cx="326" cy="24" r="12" fill="#ffd34d"/><path d="M326 4v5M326 39v5M306 24h5M341 24h5M312 10l4 4M336 34l4 4M340 10l-4 4M316 34l-4 4" stroke="#ffd34d" stroke-width="3" stroke-linecap="round"/>`), kabar = kabarBaru(isi);
    const tandai = segmen(isi, 'Yang dicari', ['Cari yang hidup', 'Cari yang tidak hidup'], i => { cari = i; gambar(); }), isiAngka = hasil(isi, ['Makhluk hidup', 'Benda tak hidup']);
    dengarkan(s, i => { const [nama, , , jenis, sebab] = ISI[i]; if(jenis !== cari){ goyang(s); kabar.textContent = `${nama} ${jenis ? 'bukan makhluk hidup' : 'makhluk hidup'}. Coba titik lain.`; return; } kena.add(i); kabar.textContent = `${nama}: ${sebab}.`; gambar(); });
    function gambar(){
      atas.innerHTML = ISI.map(([nama, x, y, jenis], i) => titikTekan(atas, x, y, 17, nama, i, kena.has(i) ? `<circle cx="${x}" cy="${y}" r="9" fill="${jenis ? D : S}" stroke="#fff" stroke-width="2.5"/><path d="M${x - 4} ${y}l3 3.5l5.5 -7" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>` : `<circle cx="${x}" cy="${y}" r="7" fill="#fff" fill-opacity=".9" stroke="#26303f" stroke-width="2"/>`)).join('');
      const n = [0, 1].map(j => ISI.filter((x, i) => x[3] === j && kena.has(i)).length); isiAngka(`${n[0]} dari 6`, `${n[1]} dari 4`); lapor(isi, {n});
    }
    tandai(0); kabar.textContent = 'Tekan titik putih di gambar.'; gambar();
  });
  misi('kolam', {hidup: k => k.n[0] === 6, mati: k => k.n[1] === 4});

  /* ---------- 1b. kolam yang ditutup ---------- */
  buat('gelap', isi => {
    // [nama, x, y, minggu ke berapa mulai terganggu]; angkanya contoh, urutannya mengikuti siapa makan siapa
    const ISI = [['Alang-alang', 46, 44, 1], ['Teratai', 112, 106, 1], ['Siput', 304, 88, 3], ['Ikan', 184, 128, 4], ['Capung', 206, 55, 6], ['Katak', 72, 116, 7]], KATA = ['Kolamnya masih terbuka. Semua penghuninya sehat.', 'Tumbuhan tidak mendapat cahaya, jadi tidak bisa membuat makanan.', 'Tumbuhannya mulai layu dan tidak lagi memberi oksigen ke air.', 'Siput kekurangan daun untuk dimakan.', 'Oksigen di air menipis. Ikannya mulai lemas.', 'Bakteri menguraikan daun yang mati dan memakai sisa oksigennya.', 'Mangsa capung di air ikut habis.', 'Katak kehilangan serangga yang dimakannya.', 'Hampir semua penghuninya mati atau pergi, padahal airnya masih ada.'];
    const s = bidang(isi, 190, 'Kolam yang ditutup. Penghuni yang sudah terganggu diberi tanda seru; namanya tertulis di bawah gambar.'), [dasar, atas] = lapis(s, `<clipPath id="gelap-tepi"><rect width="360" height="190" rx="10"/></clipPath><g clip-path="url(#gelap-tepi)"><image href="${GAMBAR}kolam.webp" width="360" height="190"/><image href="${GAMBAR}kolam-gelap.webp" width="360" height="190" opacity="0"/></g>`), mati = dasar.querySelectorAll('image')[1], kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const g = geser(kot, 'Lama ditutup', [0, 8, 1, 0], v => v ? v + ' minggu' : 'belum', gambar), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Yang sudah terganggu']);
    function gambar(){ const kena = ISI.filter(x => g.v >= x[3]); mati.setAttribute('opacity', (g.v / 8).toFixed(2)); atas.innerHTML = kena.map(([, x, y]) => `<circle cx="${x}" cy="${y}" r="10" fill="${J}" stroke="#fff" stroke-width="2.5"/><text x="${x}" y="${y + 5}" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">!</text>`).join(''); kabar.textContent = KATA[g.v]; isiAngka(kena.length ? besar(kena.map(x => x[0].toLowerCase()).join(', ')) : 'belum ada'); lapor(isi, {v: g.v}); }
    gambar();
  });
  misi('gelap', {pertama: k => k.v === 1 || k.v === 2, semua: k => k.v >= 7});

  /* ---------- 2. jaring makanan ---------- */
  buat('jaring', isi => {
    const N = [['gandum', 110, 288], ['rumput', 258, 288], ['belalang', 60, 204], ['ulat', 212, 204], ['tikus', 314, 204], ['burung gereja', 160, 116], ['laba-laba', 46, 116], ['kadal', 262, 116], ['ular', 314, 30], ['elang', 110, 30]];
    const E = [[0, 2], [0, 4], [0, 5], [1, 2], [1, 3], [2, 6], [2, 5], [6, 5], [3, 5], [3, 7], [7, 8], [4, 8], [4, 9], [5, 9], [8, 9]];   // [yang dimakan, yang memakan]
    let hilang = -1; const s = bidang(isi, 330, 'Jaring makanan di ladang gandum. Panah mengarah ke yang memakan. Tekan satu makhluk untuk menghilangkannya.'), kabar = kabarBaru(isi), ulang = tombol(isi, 'Kembalikan', () => { hilang = -1; gambar(); });
    const makanan = n => E.filter(e => e[1] === n).map(e => e[0]), pemakan = n => E.filter(e => e[0] === n).map(e => e[1]);
    function akibat(h){   // akibat langsung, lalu akibat pada yang dimakan oleh yang bertambah
      const a = {}; if(h < 0) return a;
      pemakan(h).forEach(p => { a[p] = makanan(p).length === 1 ? 'habis' : 'turun'; }); makanan(h).forEach(m => { a[m] = 'naik'; });
      Object.keys(a).filter(n => a[n] === 'naik').forEach(n => makanan(+n).forEach(m => { if(m !== h) a[m] = a[m] === 'naik' && m > 1 ? 'naik' : a[m] === 'naik' || a[m] === '?' ? '?' : a[m] || 'turun'; })); return a;
    }
    dengarkan(s, i => { hilang = hilang === i ? -1 : i; gambar(); });
    const GAYA = {naik: [S, '▲'], turun: [J, '▼'], habis: [H, '▼▼'], '?': [D, '?']};
    function gambar(){
      const a = akibat(hilang);
      s.innerHTML = E.map(([p, q]) => { const [, x1, y1] = N[p], [, x2, y2] = N[q], L = Math.hypot(x2 - x1, y2 - y1), u = (x2 - x1) / L, v = (y2 - y1) / L, r1 = Math.min(26 / Math.max(Math.abs(u), .01), 24 / Math.max(Math.abs(v), .01)), r2 = Math.min(28 / Math.max(Math.abs(u), .01), (v < 0 ? 38 : 24) / Math.max(Math.abs(v), .01)); return `<g opacity="${p === hilang || q === hilang ? .15 : .75}">${Alat.panah(x1 + u * r1, y1 + v * r1, x2 - u * r2, y2 - v * r2, 'var(--muted)', 2.2)}</g>`; }).join('') +
        N.map(([nama, x, y], i) => titikTekan(s, x, y, 26, besar(nama), i, `<g opacity="${i === hilang ? .18 : 1}">${sikap(GAMBAR + 'makhluk.webp', 50, 40, 10, `x="${x - 25}" y="${y - 24}"`).replace('viewBox="0 ', `viewBox="${i * 50} `)}</g>` + (i === hilang ? `<path d="M${x - 14} ${y - 16}l28 28m0 -28l-28 28" stroke="${H}" stroke-width="4" stroke-linecap="round"/>` : '') + kata(x, y + 29, nama, {tepi: 1}) + (a[i] ? `<g transform="translate(${x + 21} ${y - 17})"><circle r="11" fill="${GAYA[a[i]][0]}" stroke="var(--surface)" stroke-width="2"/><text y="4" font-size="${a[i] === 'habis' ? 12 : 13}" font-weight="800" fill="#fff" text-anchor="middle"${a[i] === 'habis' ? ' textLength="17" lengthAdjust="spacingAndGlyphs"' : ''}>${GAYA[a[i]][1]}</text></g>` : ''))).join('');
      const daftar = j => Object.keys(a).filter(n => a[n] === j).map(n => N[n][0]).join(', '), b = [['naik', 'cenderung bertambah'], ['turun', 'cenderung berkurang'], ['habis', 'kehilangan semua makanannya'], ['?', 'bisa naik atau turun, karena pemakannya ada yang hilang dan ada yang bertambah']].filter(([j]) => daftar(j)).map(([j, t]) => `${besar(daftar(j))} ${t}.`);
      kabar.textContent = hilang < 0 ? 'Panah mengarah ke yang memakan. Tekan satu makhluk untuk menghilangkannya.' : `Tanpa ${N[hilang][0]}: ${b.join(' ')}`; ulang.disabled = hilang < 0; lapor(isi, {hilang, a});
    }
    gambar();
  });
  misi('jaring', {gereja: k => k.hilang === 5, tikus: k => k.a[4] === 'naik', ulat: k => k.a[3] === 'habis'});

  /* ---------- 3. piramida energi ---------- */
  buat('piramida', isi => {
    const NAMA = ['Fitoplankton', 'Zooplankton', 'Teri', 'Tongkol'], s = bidang(isi, 236, 'Empat batang energi dari fitoplankton di bawah sampai tongkol di atas. Panjang batangnya sebanding dengan energinya; angkanya tertulis di sebelahnya.');
    const [, atas] = lapis(s, NAMA.map((_, i) => sikap(GAMBAR + 'laut-kecil.webp', 66, 44, 4, `x="2" y="${184 - i * 58}"`).replace('viewBox="0 ', `viewBox="${i * 66} `)).join('')), kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const e = geser(kot, 'Energi di fitoplankton', [10000, 90000, 20000, 50000], v => tulis(v) + ' kJ', gambar), p = geser(kot, 'Yang diteruskan ke tingkat berikutnya', [5, 20, 1, 15], v => v + '%', gambar), isiAngka = hasil(isi, ['Sampai ke tongkol', 'Tidak sampai']);
    function gambar(){
      const E = [0, 1, 2, 3].map(i => e.v * (p.v / 100) ** i), rapi = v => tulis(v, v < 10 && v % 1 ? 1 : 0);
      atas.innerHTML = E.map((v, i) => { const y = 206 - i * 58, l = 276 * v / e.v; return `<rect x="76" y="${y}" width="${Math.max(l, .6).toFixed(1)}" height="20" rx="${Math.min(3, l / 2).toFixed(1)}" fill="${[S, D, J, H][i]}"/>` + kata(76, y - 7, NAMA[i], {a: 'start', b: 700}) + kata(352, y - 7, rapi(v) + ' kJ', {a: 'end'}); }).join('');
      isiAngka(rapi(E[3]) + ' kJ', tulis(100 - 100 * E[3] / e.v, 2) + '%'); lapor(isi, {e: e.v, p: p.v, atas: E[3]});
    }
    gambar();
  });
  misi('piramida', {sepuluh: k => k.p === 10, banyak: k => k.atas > 300, sedikit: k => k.atas < 5});

  /* ---------- 4. hubungan ---------- */
  buat('hubungan', isi => {
    const P = [['Burung jalak', 'Kerbau', 0, 0, 'Mutualisme', 'Jalak mendapat kutu untuk dimakan, kerbau terbebas dari kutu.'], ['Kutu daun', 'Tanaman cabai', 0, 1, 'Parasitisme', 'Kutu mengisap cairan tanaman, dan tanamannya menjadi lemah.'], ['Paku sarang burung', 'Pohon', 0, 2, 'Komensalisme', 'Paku mendapat tempat yang terang. Ia hanya menempel, tidak mengambil makanan pohon.'], ['Kadal', 'Belalang', 0, 1, 'Predasi', 'Kadal mendapat makanan, belalang dimakan.'], ['Bibit kiri', 'Bibit kanan', 1, 1, 'Kompetisi', 'Air, cahaya, dan mineral di pot yang sempit harus dibagi, jadi keduanya tumbuh lebih lambat.'], ['Bakteri di bintil', 'Kacang tanah', 0, 0, 'Mutualisme', 'Bakteri mendapat gula, kacang mendapat nitrogen yang bisa dipakai.']], PILIH = ['Untung', 'Rugi', 'Tidak terpengaruh'];
    let k = 0, salah = 0, a = -1, b = -1, tuntas = 0; const s = bidang(isi, 190, 'Pasangan makhluk hidup yang sedang dinilai. Namanya tertulis di bawah gambar.'), [dasar, atas] = lapis(s, sikap(GAMBAR + 'pasangan.webp', 240, 168, 6, 'x="60" y="0"')), foto = dasar.firstElementChild;
    const baris = [0, 1].map(j => { const d = el('<div style="margin-top:10px"><b></b></div>'); isi.appendChild(d); return {nama: d.firstElementChild, tandai: segmen(d, j ? 'Akibat bagi yang kedua' : 'Akibat bagi yang pertama', PILIH, i => { if(tuntas > k) return gambar(); if(j) b = i; else a = i; if(a >= 0 && b >= 0) periksa(); gambar(); })}; }), kabar = kabarBaru(isi), isiAngka = hasil(isi, ['Sudah benar', 'Meleset']), lanjut = tombol(isi, 'Pasangan berikutnya', () => { if(k < P.length - 1) k++; else { k = salah = tuntas = 0; } a = b = -1; kabar.textContent = ''; gambar(); });
    function periksa(){ const [x, y, u, v, nama, sebab] = P[k]; if(a === u && b === v){ tuntas = k + 1; kabar.innerHTML = `<b>${nama}.</b> ${sebab}`; } else { salah++; goyang(s); kabar.textContent = a !== u ? `Lihat lagi ${x.toLowerCase()}. Apa yang ia dapat atau kehilangan?` : `Lihat lagi ${y.toLowerCase()}. Apakah ada yang diambil darinya?`; a = a === u ? a : -1; b = b === v ? b : -1; } }
    function gambar(){ pilihSikap(foto, k); atas.innerHTML = kata(180, 186, `${P[k][0]} dan ${P[k][1].toLowerCase()}`, {u: 15, b: 700}); baris[0].nama.textContent = P[k][0]; baris[1].nama.textContent = P[k][1]; baris[0].tandai(a); baris[1].tandai(b); lanjut.disabled = tuntas <= k; lanjut.textContent = tuntas === P.length ? 'Ulangi' : 'Pasangan berikutnya'; isiAngka(`${tuntas} dari ${P.length}`, salah); lapor(isi, {tuntas, salah}); }
    gambar();
  });
  misi('hubungan', {satu: k => k.tuntas >= 1, semua: k => k.tuntas === 6, sempurna: k => k.tuntas === 6 && k.salah === 0});

  /* ---------- 5. perjalanan karbon ---------- */
  buat('karbon', isi => {
    const T = {udara: ['udara', 150, 30], pohon: ['tumbuhan', 126, 78], kerbau: ['hewan', 206, 108], tanah: ['tanah', 138, 172], fosil: ['batu bara', 268, 213], laut: ['laut', 46, 165]};
    const JALAN = {udara: [['Diserap daun untuk fotosintesis', 'pohon'], ['Larut di laut', 'laut']], pohon: [['Dimakan kerbau', 'kerbau'], ['Keluar saat tumbuhan bernapas', 'udara'], ['Daunnya gugur', 'tanah']], kerbau: [['Keluar saat kerbau bernapas', 'udara'], ['Jadi kotoran atau bangkai', 'tanah']], tanah: [['Diurai bakteri dan jamur', 'udara'], ['Terkubur jutaan tahun', 'fosil']], fosil: [['Ditambang dan dibakar pabrik', 'udara']], laut: [['Lepas lagi dari air', 'udara']]};
    let kini, jejak, henti = () => {}; const s = bidang(isi, 240, 'Bentang alam dengan satu atom karbon yang berpindah. Tempatnya sekarang tertulis di bawah gambar.'), [, atas] = lapis(s, `<clipPath id="karbon-tepi"><rect width="360" height="240" rx="10"/></clipPath><image href="${GAMBAR}bentang.webp" width="360" height="240" clip-path="url(#karbon-tepi)"/>`), kabar = kabarBaru(isi), pilihan = el('<div class="deret" style="flex-wrap:wrap"></div>'); isi.appendChild(pilihan);
    const atom = (x, y) => `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="13" fill="#1d2330" stroke="#fff" stroke-width="3"/><text x="${x.toFixed(1)}" y="${(y + 5).toFixed(1)}" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">C</text>`;
    function pergi(ke, cara){
      const [, x1, y1] = T[kini], [, x2, y2] = T[ke], lewat = kini === 'fosil' ? [318, 60] : null; jejak.push([cara, ke]); kini = ke; henti();
      henti = Alat.gerakkan(.9, t => { const q = t / .9, r = q * q * (3 - 2 * q); let x = x1 + (x2 - x1) * r, y = y1 + (y2 - y1) * r; if(lewat){ const k = r < .6 ? r / .6 : (r - .6) / .4; [x, y] = r < .6 ? [x1 + (lewat[0] - x1) * k, y1 + (lewat[1] - y1) * k] : [lewat[0] + (x2 - lewat[0]) * k, lewat[1] + (y2 - lewat[1]) * k]; } atas.innerHTML = atom(x, y); }); gambar();
    }
    function gambar(){ kabar.innerHTML = `Atomnya sekarang di <b>${T[kini][0]}</b>.<br><span class="muted">Jejak: udara${jejak.map(j => ' → ' + T[j[1]][0]).join('')}</span>`; pilihan.replaceChildren(...JALAN[kini].map(([cara, ke]) => { const b = el(`<button type="button" class="btn">${cara}</button>`); b.onclick = () => pergi(ke, cara); return b; })); lapor(isi, {jejak: jejak.map(j => j[1]).join(' '), kini}); }
    tombol(isi, 'Mulai lagi dari udara', mulai); function mulai(){ henti(); kini = 'udara'; jejak = []; atas.innerHTML = atom(T.udara[1], T.udara[2]); gambar(); } mulai();
  });
  misi('karbon', {hewan: k => /pohon kerbau udara/.test(k.jejak), pengurai: k => /tanah udara/.test(k.jejak), fosil: k => /fosil udara/.test(k.jejak)});

  /* ---------- 6. rusa di pulau ---------- */
  buat('pulau', isi => {
    const NYATA = [[1944, 29], [1957, 1350], [1963, 6000], [1966, 42]], WAKIL = 300, X = t => 46 + (t - 1944) * 7.3, Y = n => 246 - n / 7000 * 112, s = bidang(isi, 286, 'Pulau dengan rusa dan lumut keraknya, dan grafik jumlah rusa di bawahnya. Tahun, jumlah rusa, dan sisa lumut kerak tertulis di bawah.');
    // letak 24 rusa: tersebar rapi, digambar dari yang paling jauh; URUT menentukan mana yang muncul lebih dulu
    const LETAK = [...Array(24).keys()].map(i => { const b = Math.floor(i / 8), k = i % 8; return [24 + k * 43 + (b * 17 + k * 7) % 15, 48 + b * 25 + (k * 5 + b * 3) % 11, (i * 5 + b) % 3]; }), URUT = [11, 5, 18, 1, 14, 22, 8, 3, 20, 16, 7, 12, 0, 23, 9, 4, 17, 13, 6, 21, 2, 15, 10, 19];
    const [dasar, atas] = lapis(s, `<clipPath id="pulau-tepi"><rect width="360" height="110" rx="10"/></clipPath><g clip-path="url(#pulau-tepi)"><image href="${GAMBAR}tundra-gundul.webp" width="360" height="110"/><image href="${GAMBAR}tundra.webp" width="360" height="110"/>` + LETAK.map(([x, y, k]) => `<g>${sikap(GAMBAR + 'rusa.webp', 40, 32, 3, `x="${x - 20}" y="${y - 29}"`).replace('viewBox="0 ', `viewBox="${k * 40} `)}</g>`).join('') + '</g>' +
      [0, 2000, 4000, 6000].map(n => garis(46, Y(n), 350, Y(n), 'var(--line)', 1) + kata(37, Y(n) + 4, tulis(n), {a: 'end', w: 'var(--muted)'})).join('') + [1944, 1954, 1964, 1974, 1984].map(t => kata(X(t), 263, t, {w: 'var(--muted)', a: t === 1984 ? 'end' : 'middle'})).join('') + kata(50, 128, 'jumlah rusa', {a: 'start', w: 'var(--muted)'}) + `<circle cx="196" cy="276" r="4.5" fill="${J}"/>` + kata(205, 280, 'hitungan di pulau', {a: 'start', w: 'var(--muted)'}) + garis(110, 276, 126, 276, D, 3) + kata(132, 280, 'model', {a: 'start', w: 'var(--muted)'}));
    const lebat = dasar.querySelectorAll('image')[1], kawanan = [...dasar.querySelectorAll('.sikap')].map(e => e.parentNode);
    // model sederhana: rusa bertambah 34% setahun selama lumut keraknya cukup, dan mati saat lumutnya hampir habis
    const hitung = h => { let R = 29, F = 1; const o = []; for(let t = 1944; t <= 1984; t++){ o.push([R, F]); const c = Math.min(1, F / .8), n = R * (1 + .34 * c - .95 * (1 - c) ** 4 - h); F = Math.max(.005, Math.min(1, F + .4 * F * (1 - F) - R * 6e-5 * Math.min(1, F / .1))); R = Math.max(0, n); } return o; };
    let henti = () => {}; tombol(isi, 'Putar dari tahun 1944', () => { henti(); henti = Alat.gerakkan(6, t => { const v = 1944 + Math.round(40 * t / 6); if(v !== tahun.v || !t){ tahun.v = v; gambar(); } }); }).classList.add('primary');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const berhenti = () => { henti(); gambar(); }, tahun = geser(kot, 'Tahun', [1944, 1984, 1, 1944], v => v, berhenti), mangsa = geser(kot, 'Rusa yang dimakan pemangsa tiap tahun', [0, 40, 5, 0], v => v + '%', berhenti), isiAngka = hasil(isi, ['Jumlah rusa', 'Lumut kerak tersisa']);
    function gambar(){
      const o = hitung(mangsa.v / 100), i = tahun.v - 1944, [n, f] = o[i], banyak = n < 1 ? 0 : Math.max(1, Math.min(24, Math.round(n / WAKIL))), tampak = new Set(URUT.slice(0, banyak)); lebat.setAttribute('opacity', Math.min(1, f / .8).toFixed(2)); kawanan.forEach((e, k) => { e.style.display = tampak.has(k) ? '' : 'none'; });
      atas.innerHTML = `<path d="${o.slice(0, i + 1).map(([v], k) => (k ? 'L' : 'M') + X(1944 + k).toFixed(1) + ' ' + Y(Math.min(v, 7000)).toFixed(1)).join('')}" fill="none" stroke="${D}" stroke-width="3" stroke-linejoin="round"/><circle cx="${X(tahun.v)}" cy="${Y(Math.min(n, 7000)).toFixed(1)}" r="6" fill="${D}" stroke="var(--surface)" stroke-width="2"/>` + NYATA.filter(([t]) => t <= tahun.v).map(([t, v]) => `<circle cx="${X(t)}" cy="${Y(v)}" r="4.5" fill="${J}" stroke="var(--surface)" stroke-width="1.5"/>`).join('');
      isiAngka(tulis(Math.round(n)) + ' ekor', tulis(100 * f) + '%'); lapor(isi, {t: tahun.v, h: mangsa.v, n});
    }
    gambar();
  });
  misi('pulau', {runtuh: k => k.h === 0 && k.t >= 1966, sedang: k => k.t === 1984 && k.n >= 500, turun: k => k.t === 1984 && k.h > 0 && k.n < 29});

  /* ---------- 7. melacak pencemar ---------- */
  buat('lacak', isi => {
    const SUMBER = ['Kandang', 'Sawah', 'Kampung', 'Pabrik tahu'], URUT = [2, 0, 3, 1], X = [22, 88, 155, 218, 296], sy = x => 105 - 7.88 * 1.9 * Math.sin((x - 180) / 52 + .4), HURUF = 'ABCDE';
    let babak = 0, ambil, ketemu, jumlah = 0; const s = bidang(isi, 210, 'Sungai yang mengalir dari kiri ke kanan melewati kandang, sawah, kampung, dan pabrik tahu, dengan lima titik pengambilan air A sampai E.'), [, atas] = lapis(s, `<clipPath id="lacak-tepi"><rect width="360" height="210" rx="10"/></clipPath><image href="${GAMBAR}aliran.webp" width="360" height="210" clip-path="url(#lacak-tepi)"/>`), kabar = kabarBaru(isi);
    // oksigen terlarut (mg/L): normal di hulu sumbernya, turun tajam tepat sesudahnya, lalu naik pelan-pelan
    const oksigen = i => { const d = i - 1 - URUT[babak]; return d < 0 ? 7.6 - .1 * i : 2.1 + .8 * d; };
    dengarkan(s, i => { ambil.add(i); gambar(); }); const tandai = segmen(isi, 'Tebak sumbernya', SUMBER, i => { if(ketemu) return tandai(URUT[babak]); if(!ambil.size){ tandai(-1); kabar.textContent = 'Ambil contoh airnya dulu.'; return goyang(s); } if(i === URUT[babak]){ ketemu = true; jumlah++; } else { tandai(-1); goyang(s); kabar.textContent = `Bukan dari ${SUMBER[i].toLowerCase()}. Bandingkan air sebelum dan sesudah tempat itu.`; return; } gambar(); }), isiAngka = hasil(isi, ['Contoh air diambil', 'Sumber ditemukan']), lagi = tombol(isi, 'Kejadian berikutnya', () => { babak = (babak + 1) % 4; mulai(); });
    function gambar(){
      atas.innerHTML = [[56, 178, 'Kandang'], [122, 32, 'Sawah'], [196, 190, 'Kampung'], [243, 24, 'Pabrik tahu']].map(([x, y, t]) => kata(x, y, t, {tepi: 1, b: 700})).join('') + Alat.panahTepi(306, sy(326) + 1, 346, sy(346) + 3, D, 4) + X.map((x, i) => { const y = sy(x), o = oksigen(i); return titikTekan(s, x, y, 20, 'Titik ' + HURUF[i], i, ambil.has(i) ? `<rect x="${x - 17}" y="${y - 12}" width="34" height="24" rx="7" fill="${o < 5 ? J : S}" stroke="#fff" stroke-width="2"/><text x="${x}" y="${y + 5}" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">${tulis(o, 1)}</text>` : `<circle cx="${x}" cy="${y}" r="11" fill="#fff" stroke="#26303f" stroke-width="2"/><text x="${x}" y="${y + 5}" font-size="13" font-weight="800" fill="#26303f" text-anchor="middle">${HURUF[i]}</text>`); }).join('');
      kabar.textContent = ketemu ? `Ketemu. Oksigennya masih baik sebelum ${SUMBER[URUT[babak]].toLowerCase()}, lalu turun tajam sesudahnya.` : ambil.size ? 'Angka di gambar adalah oksigen di air, dalam mg/L. Dari mana limbahnya masuk?' : 'Ikan mati di titik E. Tekan huruf di sungai untuk mengambil contoh airnya.'; lagi.disabled = !ketemu; isiAngka(ambil.size, jumlah); lapor(isi, {ketemu, banyak: ambil.size, jumlah});
    }
    function mulai(){ ambil = new Set(); ketemu = false; tandai(-1); gambar(); } mulai();
  });
  misi('lacak', {temukan: k => k.ketemu, hemat: k => k.ketemu && k.banyak <= 2, dua: k => k.jumlah >= 2});

  /* ---------- 8. memulihkan jalak ---------- */
  buat('pulih', isi => {
    const T = ['Pasang kotak sarang', 'Lepaskan 12 burung tangkaran tiap tahun', 'Ajak warga menangkar, bukan menangkap', 'Patroli hutan', 'Tanam pohon buah', 'Pasang papan larangan'], pilih = new Set(), WAKIL = 10, X = i => 46 + i * 28.6, Y = n => 230 - n * 78 / 300;
    // tempat hinggap di tiga pasang dahan (tingginya sama dengan DAHAN di adegan eko7_dahan), diisi dari yang terdekat ke batang
    const HINGGAP = [0, 1, 2, 3, 4].flatMap(k => [.05, 2.15, 4.3].flatMap((z, b) => [-1, 1].map(a => { const x = 34 + k * 27 + b * 5; return [180 + a * x, 65 - 10 * (z - .27 + x / 164), a > 0 ? 1 : 0]; })));
    const s = bidang(isi, 264, 'Pohon dengan jalak bali di dahannya, dan diagram batang jumlah burung dari sekarang sampai sepuluh tahun lagi. Jumlah akhirnya tertulis di bawah.'), [dasar, atas] = lapis(s, `<clipPath id="pulih-tepi"><rect width="360" height="130" rx="10"/></clipPath><g clip-path="url(#pulih-tepi)"><image href="${GAMBAR}dahan.webp" width="360" height="130"/>` + T.map((_, i) => `<g class="tindakan">${sikap(GAMBAR + 'tindakan.webp', 60, 60, 6, `x="${i * 60}" y="67"`).replace('viewBox="0 ', `viewBox="${i * 60} `)}</g>`).join('') + HINGGAP.map(([x, y, k]) => `<g class="burung">${sikap(GAMBAR + 'jalak.webp', 30, 24, 2, `x="${(x - 15).toFixed(1)}" y="${(y - 23).toFixed(1)}"`).replace('viewBox="0 ', `viewBox="${k * 30} `)}</g>`).join('') + '</g>' +
      [0, 100, 200, 300].map(n => garis(40, Y(n), 356, Y(n), 'var(--line)', 1) + kata(35, Y(n) + 4, n, {a: 'end', w: 'var(--muted)'})).join('') + kata(44, 146, 'burung di alam', {a: 'start', w: 'var(--muted)'}) + [0, 2, 4, 6, 8, 10].map(i => kata(X(i) + 10, 246, i, {w: 'var(--muted)'})).join('') + kata(356, 260, 'tahun ke-', {a: 'end', w: 'var(--muted)'}));
    const kabar = kabarBaru(isi), deret = el('<div class="deret" style="flex-wrap:wrap;gap:8px"></div>'), alatnya = [...dasar.querySelectorAll('.tindakan')], burung = [...dasar.querySelectorAll('.burung')]; isi.appendChild(deret); let henti = () => {};
    // angka contoh: yang lahir dan yang ditangkap setiap tahun, sebagai bagian dari jumlah burung
    const hitung = () => { const ada = i => pilih.has(i), lahir = .1 + (ada(0) ? .15 : 0) + (ada(4) ? .05 : 0), tangkap = .3 - (ada(2) ? .15 : 0) - (ada(3) ? .12 : 0) - (ada(5) ? .02 : 0), o = [15]; for(let i = 0; i < 10; i++) o.push(o[i] * (1 + lahir - tangkap) + (ada(1) ? 12 : 0)); return o.map(Math.round); };
    const b = T.map((t, i) => { const x = el(`<button type="button" class="btn" aria-pressed="false">${t}</button>`); x.onclick = () => { if(pilih.has(i)) pilih.delete(i); else if(pilih.size < 3) pilih.add(i); else { goyang(deret); kabar.textContent = 'Uangnya hanya cukup untuk tiga tindakan. Lepas dulu satu pilihanmu.'; return; } gambar(); }; deret.appendChild(x); return x; }), isiAngka = hasil(isi, ['Tindakan dipilih', 'Sesudah 10 tahun']);
    function tahun(o, t){ const n = o[t]; atas.innerHTML = o.slice(0, t + 1).map((v, i) => `<rect x="${X(i)}" y="${Y(v)}" width="20" height="${230 - Y(v)}" rx="2" fill="${i ? D : 'var(--muted)'}"/>`).join('') + kata(X(t) + 10, Y(n) - 6, n, {b: 800}); const banyak = n < 1 ? 0 : Math.max(1, Math.round(n / WAKIL)); burung.forEach((e, k) => { e.style.display = k < banyak ? '' : 'none'; }); }
    function gambar(awal){
      const o = hitung(), a = o[10]; henti(); b.forEach((x, i) => { x.setAttribute('aria-pressed', pilih.has(i)); x.classList.toggle('primary', pilih.has(i)); alatnya[i].style.display = pilih.has(i) ? '' : 'none'; }); isiAngka(`${pilih.size} dari 3`, a + ' ekor');
      kabar.textContent = !pilih.size ? 'Tanpa tindakan, yang ditangkap lebih banyak daripada yang lahir.' : a >= 200 ? 'Burung bertambah dari dua arah: yang hilang berkurang dan yang datang bertambah.' : pilih.has(1) && !pilih.has(2) && !pilih.has(3) ? 'Burung yang dilepas tetap ditangkap lagi. Penyebabnya belum diatasi.' : a < 15 ? 'Belum cukup. Burungnya masih berkurang.' : 'Ada kemajuan. Bisakah lebih baik dengan pilihan lain?';
      if(awal === true) return tahun(o, 10); let lalu = -1; henti = Alat.gerakkan(2, t => { const k = Math.round(5 * t); if(k !== lalu) tahun(o, lalu = k); }, () => lapor(isi, {a, lepas: pilih.size === 1 && pilih.has(1)}));
    }
    gambar(true);
  });
  misi('pulih', {lepas: k => k.lepas, ratus: k => k.a >= 200});
})();
