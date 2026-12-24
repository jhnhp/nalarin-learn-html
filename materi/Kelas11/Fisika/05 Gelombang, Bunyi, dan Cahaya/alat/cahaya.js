/* Alat bab Gelombang, Bunyi, dan Cahaya, pelajaran 13-16: celah-ganda, celah-tunggal, kisi, polaroid.
   Ruang gelapnya selalu gelap di kedua tema, karena cahaya hanya terlihat di sana. Cahaya memakai warna aslinya;
   biru dan jingga menandai jalan pertama dan kedua, ungu hasil penjumlahannya, hijau yang diatur siswa. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, panah} = Alat;
  const D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)', TAU = 2 * Math.PI;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, sama = (a, b, t = 1e-6) => Math.abs(a - b) < t;
  // angka, tanda hitung, dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×÷+−≈]) /g, '\u00a0$1\u00a0').replace(/(\d) (λ|mm|nm|m|°|W\/m²)(?![\w])/g, '$1\u00a0$2');
  const teks = (x, y, t, w = INK, jangkar = 'middle', ukuran = 14, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" style="fill:${w}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // garis y = f(x) dari x0 sampai x1
  const lintas = (x0, x1, f, langkah = 2) => { let d = ''; for(let x = x0; ; x = Math.min(x1, x + langkah)){ d += (d ? 'L' : 'M') + r1(x) + ' ' + r1(f(x)); if(x >= x1) return d; } };
  const kurva = (x0, x1, f, w, t = 3.6, a = '') => `<path d="${lintas(x0, x1, f)}" fill="none" stroke="${w}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); let lama = ''; return (t, jenis = '') => { if(t + jenis === lama) return; lama = t + jenis; k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  // warna di layar gelap untuk panjang gelombang dalam nanometer; jalan pertama dan kedua di ruang gelap
  const CAHAYA = {450: '#5570ff', 520: '#35e06f', 650: '#ff4a38'}, RUANG = '#0d1222', BIRU = '#7ea2ff', JINGGA = '#ffb454', HIJAU = '#3ddc97', PUCAT = '#aeb8d4', PILIH = [['Merah', 650], ['Hijau', 520], ['Biru', 450]];
  const label = (x, y, t, w = PUCAT, jangkar = 'middle', ukuran = 13) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" fill="${w}" stroke="${RUANG}" stroke-width="4" stroke-linejoin="round" paint-order="stroke">${t}</text>`;
  // pita terang-gelap yang halus: terang(u) dari 0 sampai 1 untuk u = 0 sampai 1 di sepanjang kotaknya
  const pita = (id, c, x, y, w, h, terang, n = 128) => { const tegak = h > w; let o = `<linearGradient id="${id}" x1="0" y1="0" x2="${tegak ? 0 : 1}" y2="${tegak ? 1 : 0}">`; for(let i = 0; i <= n; i++) o += `<stop offset="${(i / n).toFixed(4)}" stop-color="${c}" stop-opacity="${terang(i / n).toFixed(2)}"/>`; return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000"/><defs>${o}</linearGradient></defs><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id})"/>`; };

  /* ---------- 13. dua celah, layarnya 2 m di belakangnya; 8 satuan = 1 mm di layar ---------- */
  buat('celah-ganda', isi => {
    const XB = 62, XL = 262, Y = 108, C = 8, s = bidang(isi, 346, 'Cahaya laser melewati dua celah lalu membentuk pita terang dan gelap di layar. Di bawahnya dua gelombang yang tiba di titik hijau dan jumlahnya.'), angka = hasil(isi, ['Selisih jalan', 'Jarak antarpita']), pilih = segmen(isi, 'Warna laser', PILIH.map(p => p[0]), i => { w = i; pilih(i); ubah(); }), k = kendali(isi), kata = kabar(isi); isi.querySelector('.segmen').parentNode.style.marginTop = '14px'; let w = 0;
    const y = geser(k, 'Letak titik hijau', [0, 12, .1, 1], v => tulis(v, 1) + ' mm', () => ubah()), d = geser(k, 'Jarak antarcelah', [.2, .5, .1, .4], v => tulis(v, 1) + ' mm', () => ubah()), lam = () => PILIH[w][1], lebar = () => lam() * .002 / d.v, selisih = t => t / lebar();
    function gambarkan(){
      const c = CAHAYA[lam()], h = 10 + d.v * 44, a = [XB, Y - h], b = [XB, Y + h], p = [XL, Y - y.v * C], la = Math.hypot(p[0] - a[0], p[1] - a[1]), lb = Math.hypot(p[0] - b[0], p[1] - b[1]), q = [p[0] + (b[0] - p[0]) * la / lb, p[1] + (b[1] - p[1]) * la / lb], n = selisih(y.v);
      let o = `<rect width="360" height="216" rx="12" fill="${RUANG}"/><rect y="${Y - 46}" width="${XB}" height="92" fill="${c}" fill-opacity=".28"/>`; for(const t of [a, b]) o += `<path d="M${XB} ${r1(t[1])}L${XL} 12V204Z" fill="${c}" fill-opacity=".07"/>`;
      o += `<path d="M${XB} 12V${r1(a[1] - 4)}M${XB} ${r1(a[1] + 4)}V${r1(b[1] - 4)}M${XB} ${r1(b[1] + 4)}V204" stroke="#8d99ba" stroke-width="7"/>` + label(8, 26, 'laser', c, 'start') + pita('g13c', c, XL, 12, 40, 192, u => Math.cos(Math.PI * selisih((u - .5) * 192 / C)) ** 2);
      for(let i = 0; i <= 12; i += 4) o += `<path d="M${XL + 40} ${Y - i * C}h6" stroke="${PUCAT}" stroke-width="1.6"/>` + label(XL + 50, Y - i * C + 5, i === 12 ? '12 mm' : i, PUCAT, 'start');
      o += `<path d="M${XB} ${r1(a[1])}L${p[0]} ${r1(p[1])}" stroke="${BIRU}" stroke-width="2.6"/><path d="M${XB} ${r1(b[1])}L${p[0]} ${r1(p[1])}" stroke="${JINGGA}" stroke-width="2.6"/>`; if(n > .12) o += `<path d="M${a[0]} ${r1(a[1])}L${r1(q[0])} ${r1(q[1])}" stroke="${PUCAT}" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M${b[0]} ${r1(b[1])}L${r1(q[0])} ${r1(q[1])}" stroke="${JINGGA}" stroke-width="7"/>` + label(XB + 12, b[1] + 24, 'selisih jalan', JINGGA, 'start');
      o += `<circle cx="${p[0]}" cy="${r1(p[1])}" r="7" fill="${HIJAU}" stroke="#fff" stroke-width="2"/>`;
      const g1 = x => Math.sin(TAU * (x - 16) / 94), g2 = x => Math.sin(TAU * (x - 16) / 94 + TAU * n), terang = Math.abs(Math.cos(Math.PI * n)); o += teks(16, 238, 'dari celah atas', D, 'start', 13) + teks(344, 238, 'dari celah bawah', J, 'end', 13) + kurva(16, 344, x => 260 - 12 * g1(x), D, 3) + kurva(16, 344, x => 260 - 12 * g2(x), J, 3, 'stroke-dasharray="7 5"') + teks(16, 292, 'jumlahnya', U, 'start', 13) + kurva(16, 344, x => 320 - 11 * (g1(x) + g2(x)), U, 3.6); s.innerHTML = o;
    }
    function ubah(){
      gambarkan(); const n = selisih(y.v), b = Math.round(n), g = Math.round(n + .5), rap = v => rapat(desimal(v, 2) + ' λ'); angka(rap(n), rapat(desimal(lebar(), 2) + ' mm'));
      if(Math.abs(n - b) <= .05) kata(b ? `<b>Terang ke-${b}.</b> Selisih jalannya ${b === 1 ? 'satu' : b} panjang gelombang, jadi keduanya sefase.` : '<b>Terang pusat.</b> Kedua jalannya sama panjang.', 'ok'); else if(Math.abs(n - g + .5) <= .05) kata(`<b>Gelap ke-${g}.</b> Selisih jalannya ${rap(g - .5)}, jadi keduanya saling menghapus.`, 'ok'); else kata('Di antara terang dan gelap. Geser lagi titiknya.'); lapor(isi, {n, d: d.v, lam: lam()});
    }
    pilih(0); ubah();
  });
  misi('celah-ganda', {gelap: k => Math.abs(k.n - .5) <= .05, kedua: k => Math.abs(k.n - 2) <= .05, renggang: k => k.d < .25 && k.lam === 650});

  /* ---------- 14. satu celah dilihat dari atas; layarnya 2 m di belakangnya, 4 satuan = 1 mm di layar. Terangnya digambar dengan akar supaya terang samping terlihat. ---------- */
  buat('celah-tunggal', isi => {
    const X = 180, C = 4, YC = 48, YL = 150, s = bidang(isi, 290, 'Cahaya laser dari atas melewati satu celah lalu melebar di layar. Di bawah layar ada grafik terangnya.'), angka = hasil(isi, ['Lebar terang pusat', 'Terang di titik hijau']), pilih = segmen(isi, 'Warna laser', PILIH.map(p => p[0]), i => { w = i; pilih(i); ubah(); }), k = kendali(isi), kata = kabar(isi); isi.querySelector('.segmen').parentNode.style.marginTop = '14px'; let w = 0;
    const a = geser(k, 'Lebar celah', [.05, .4, .05, .2], v => tulis(v, 2) + ' mm', () => ubah()), y = geser(k, 'Letak titik hijau', [0, 30, .25, 3], v => tulis(v, 2) + ' mm', () => ubah()), lam = () => PILIH[w][1], y1 = () => lam() * .002 / a.v, kuat = t => { const b = Math.PI * t / y1(); return Math.abs(b) < 1e-6 ? 1 : (Math.sin(b) / b) ** 2; };
    function gambarkan(){
      const c = CAHAYA[lam()], g = Math.max(2, a.v * 20), t = y1() * C, xp = X + y.v * C; let o = `<rect width="360" height="284" rx="12" fill="${RUANG}"/><rect x="${X - 34}" y="0" width="68" height="${YC}" fill="${c}" fill-opacity=".28"/><path d="M${r1(X - g)} ${YC}H${r1(X + g)}L${r1(X + t)} ${YL}H${r1(X - t)}Z" fill="${c}" fill-opacity=".3"/>` + label(X + 44, 24, 'laser', c, 'start');
      o += `<path d="M40 ${YC}H${r1(X - g)}M${r1(X + g)} ${YC}H320" stroke="#8d99ba" stroke-width="8"/>` + label(40, YC - 12, 'celah ' + tulis(a.v, 2) + ' mm', PUCAT, 'start') + pita('g14c', c, 20, YL, 320, 32, u => Math.sqrt(kuat((u - .5) * 320 / C)), 160);
      for(let i = -40; i <= 40; i += 20) o += `<path d="M${X + i * C} ${YL + 33}v5" stroke="${PUCAT}" stroke-width="1.6"/>` + label(X + i * C, YL + 52, i === 40 ? '40 mm' : tulis(i), PUCAT, i === 40 ? 'end' : i === -40 ? 'start' : 'middle').replace(`x="${X + 160}"`, 'x="352"').replace(`x="${X - 160}"`, 'x="8"');
      const f = v => 274 - 56 * kuat((v - X) / C); o += label(20, 226, 'terangnya', c, 'start') + `<path d="M20 274H340" stroke="${PUCAT}" stroke-width="1.4"/><path d="${lintas(20, 340, f, 1)}" fill="none" stroke="${c}" stroke-width="3" stroke-linejoin="round"/><path d="M${r1(xp)} ${YL - 8}V274" stroke="${HIJAU}" stroke-width="2" stroke-dasharray="4 4"/><circle cx="${r1(xp)}" cy="${YL + 16}" r="7" fill="${HIJAU}" stroke="#fff" stroke-width="2"/><circle cx="${r1(xp)}" cy="${r1(f(xp))}" r="5" fill="${HIJAU}" stroke="#fff" stroke-width="1.6"/>`; s.innerHTML = o;
    }
    function ubah(){
      gambarkan(); const n = y.v / y1(), b = Math.round(n), t = kuat(y.v) * 100, persen = desimal(t, t < 10 ? 1 : 0) + '%', samping = n > 1.2 && t > .9 * [0, 4.72, 1.65, .83, .5, .34, .24, .18, .14, .11, .09, .07][Math.floor(n)]; angka(rapat(desimal(2 * y1(), 1) + ' mm'), persen);
      if(n < .06) kata('<b>Terang pusat.</b> Di sini cahayanya paling kuat.', 'ok'); else if(b && Math.abs(n - b) <= .05) kata(`<b>Gelap ke-${b}.</b> Cahaya dari seluruh lebar celah saling menghapus di sini.`, 'ok'); else if(samping) kata(`<b>Terang samping ke-${Math.floor(n)}.</b> Kuatnya hanya ${persen} terang pusat.`, 'ok'); else kata(n < 1 ? 'Masih di dalam terang pusat, tetapi makin redup.' : 'Di antara gelap dan terang samping.'); lapor(isi, {n, a: a.v, lam: lam(), samping});
    }
    pilih(0); ubah();
  });
  misi('celah-tunggal', {gelap: k => Math.abs(k.n - 1) <= .05, samping: k => k.samping, lebar: k => k.a < .06 && k.lam === 650});

  /* ---------- 15. kisi di pusat busur derajat; sudutnya sesuai rumus d sin θ = nλ. Garis helium: 447, 502, 588, dan 668 nm. ---------- */
  buat('kisi', isi => {
    const X = 180, Y = 222, R = 172, HE = [[447, '#6a6cff', .7, 'biru'], [502, '#2fe08c', .7, 'hijau'], [588, '#ffd42a', 1, 'kuning'], [668, '#ff4a38', .85, 'merah']], LASER = [[650, CAHAYA[650], 1, 'laser']], s = bidang(isi, 262, 'Cahaya dari bawah melewati kisi, lalu memancar ke beberapa sudut di layar setengah lingkaran'), angka = hasil(isi, ['Jarak antarcelah', 'sin θ detektor']), pilih = segmen(isi, 'Sumber cahaya', ['Laser merah', 'Lampu helium'], i => { sumber = i; pilih(i); ubah(); }), k = kendali(isi), kata = kabar(isi); isi.querySelector('.segmen').parentNode.style.marginTop = '14px'; let sumber = 0;
    const N = geser(k, 'Garis tiap milimeter', [200, 600, 100, 300], v => v, () => ubah()), sudut = geser(k, 'Sudut detektor', [0, 80, .5, 5], v => tulis(v, 1) + '°', () => ubah()), jarak = () => 1e6 / N.v, garis = () => sumber ? HE : LASER, titik = (t, r) => [X + r * Math.sin(t), Y - r * Math.cos(t)];
    // semua arah terang: [sudut dalam radian, orde, garis]
    const arah = () => garis().flatMap(g => { const o = []; for(let n = 0; n * g[0] <= jarak(); n++) o.push([Math.asin(n * g[0] / jarak()), n, g]); return o; });
    function gambarkan(semua){
      const w = sumber ? '#ffe9b8' : CAHAYA[650]; let o = `<rect width="360" height="262" rx="12" fill="${RUANG}"/><path d="M${X - R} ${Y}A${R} ${R} 0 0 1 ${X + R} ${Y}" fill="none" stroke="#3a4466" stroke-width="9"/>`; for(let d = -90; d <= 90; d += 10){ const t = d * Math.PI / 180, p = titik(t, R + 5), q = titik(t, R + (d % 30 ? 9 : 12)); o += `<path d="M${r1(p[0])} ${r1(p[1])}L${r1(q[0])} ${r1(q[1])}" stroke="${PUCAT}" stroke-width="1.6"/>`; }
      for(const d of [0, 20, 40, 60]){ const p = titik(d * Math.PI / 180, R + 22); o += label(Math.min(342, p[0]), Math.max(16, p[1] + 5), d + '°'); }
      for(const [t, n, g] of semua) for(const u of n ? [-1, 1] : [1]){ const p = titik(u * t, R), c = n ? g[1] : w, a = titik(u * t, R - 9), b = titik(u * t, R + 7), kuat = g[2] * (n ? .75 / (1 + .25 * n) : .9); o += `<path d="M${X} ${Y}L${r1(p[0])} ${r1(p[1])}" stroke="${c}" stroke-width="${sumber ? 1.6 : 2.4}" stroke-opacity="${kuat.toFixed(2)}"/>` + (sumber ? `<path d="M${r1(a[0])} ${r1(a[1])}L${r1(b[0])} ${r1(b[1])}" stroke="${c}" stroke-width="3.4" stroke-linecap="round"/>` : `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="9" fill="${c}" fill-opacity=".35"/><circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="5" fill="${c}" stroke="#fff" stroke-width="1.4"/>`); }
      if(!sumber) for(const [t, n] of semua) if(n) for(const u of [-1, 1]){ const p = titik(u * t, R - 24); o += label(p[0], p[1] + 5, n, '#fff'); }
      o += `<rect x="${X - 14}" y="${Y + 6}" width="28" height="34" fill="${w}" fill-opacity=".4"/><rect x="${X - 34}" y="${Y - 4}" width="68" height="9" rx="2" fill="#8d99ba"/>` + Array.from({length: 1 + Math.round(N.v / 50)}, (_, i, m = Math.round(N.v / 50)) => `<path d="M${r1(X - 30 + 60 * i / m)} ${Y - 4}v9" stroke="${RUANG}" stroke-width="1.8"/>`).join('') + label(X - 42, Y + 32, sumber ? 'helium' : 'laser', w, 'end') + label(X + 42, Y + 32, 'kisi', PUCAT, 'start');
      const t = sudut.v * Math.PI / 180, p = titik(t, R + 1); o += `<path d="M${X} ${Y - 6}L${r1(p[0])} ${r1(p[1])}" stroke="${HIJAU}" stroke-width="2" stroke-dasharray="4 5"/><rect x="${r1(p[0] - 9)}" y="${r1(p[1] - 8)}" width="18" height="16" rx="4" fill="none" stroke="${HIJAU}" stroke-width="3.4" transform="rotate(${sudut.v} ${r1(p[0])} ${r1(p[1])})"/>`; s.innerHTML = o;
    }
    function ubah(){
      const semua = arah(); gambarkan(semua); const rad = sudut.v * Math.PI / 180, dekat = semua.map(a => [Math.abs(a[0] - rad) * 180 / Math.PI, a]).sort((a, b) => a[0] - b[0])[0], kena = dekat[0] <= .6 ? dekat[1] : null, n = kena && kena[1], g = kena && kena[2], banyak = 2 * Math.floor(jarak() / 650) + 1, d = jarak(); angka(rapat(desimal(d, 0) + ' nm'), desimal(Math.sin(rad), 3));
      if(kena && n){ const r = `<br>Di sini <b>d\u00a0sin\u00a0θ = ${n === 1 ? '' : n + ' × '}${g[0]} nm</b>.`; kata((sumber ? `<b>Garis ${g[3]}, orde ke-${n}.</b> ${r}` : `<b>Orde ke-${n}.</b> ${r}`) + (sumber && g[0] === 588 ? '<br>Inilah garis yang terlihat pada 1868.' : ''), 'ok'); } else if(kena) kata('<b>Terang pusat.</b> Semua warna lurus ke sini, jadi belum terurai.'); else kata(sumber ? 'Cahaya helium terurai menjadi garis-garis. Arahkan detektornya ke salah satunya.' : `Ada <b>${banyak} titik terang</b> di layar. Arahkan detektornya ke salah satunya.`);
      lapor(isi, {sumber, n, lam: g && g[0], banyak: sumber ? 0 : banyak});
    }
    pilih(0); ubah();
  });
  misi('kisi', {orde2: k => !k.sumber && k.n === 2, lima: k => k.banyak === 5, kuning: k => k.sumber === 1 && k.n > 0 && k.lam === 588});

  /* ---------- 16. lampu, polaroid tegak, polaroid tengah (boleh tidak ada), polaroid terakhir, lalu layar. Piringannya dilihat menyerong, jadi arah mendatar digambar 0,4 kali. ---------- */
  buat('polaroid', isi => {
    const Y = 104, R = 52, K = .4, s = bidang(isi, 226, 'Cahaya lampu bergetar ke segala arah, melewati polaroid satu per satu, lalu sampai di layar di kanan'), angka = hasil(isi, ['Setelah yang pertama', 'Sampai di layar']), pilih = segmen(isi, 'Banyak polaroid', ['Dua polaroid', 'Tiga polaroid'], i => { tiga = i; pilih(i); ubah(); }), k = kendali(isi), kata = kabar(isi); isi.querySelector('.segmen').parentNode.style.marginTop = '14px'; let tiga = 0;
    const akhir = geser(k, 'Sudut polaroid terakhir', [0, 90, 15, 0], v => v + '°', () => ubah()), tengah = geser(k, 'Sudut polaroid tengah', [0, 90, 15, 0], v => v + '°', () => ubah()), wadahTengah = k.lastElementChild, kosinus = d => Math.cos(d * Math.PI / 180) ** 2, persen = v => desimal(100 * v, 1) + '%';
    // titik di piringan pada jarak q searah sudut d dari tegak dan jarak t tegak lurus sudut itu
    const pada = (x, d, q, t = 0) => { const a = d * Math.PI / 180, u = q * Math.sin(a) + t * Math.cos(a), v = q * Math.cos(a) - t * Math.sin(a); return `${r1(x + K * u)} ${r1(Y - v)}`; };
    const piringan = (x, d, w, nama) => { let o = `<ellipse cx="${x}" cy="${Y}" rx="${r1(R * K)}" ry="${R}" fill="#55648c" fill-opacity=".5" stroke="${PUCAT}" stroke-width="2.4"/>`; for(const t of [-39, -26, -13, 13, 26, 39]){ const h = Math.sqrt(R * R - t * t) - 3; o += `<path d="M${pada(x, d, -h, t)}L${pada(x, d, h, t)}" stroke="#dbe3f7" stroke-width="1.5" stroke-opacity=".6"/>`; } return o + `<path d="M${pada(x, d, -R - 9)}L${pada(x, d, R + 9)}" stroke="${w}" stroke-width="3.6" stroke-linecap="round"/>` + label(x, Y + R + 32, d + '°', w, 'middle', 15) + label(x, 22, nama, w); };
    // arah getar cahaya: garis berujung panah ke dua sisi
    const getar = (x, d, p) => p < 2.5 ? '' : (p > 9 ? [1, -1].map(u => { const g = pada(x, d, u * p), a = pada(x, d, u * (p - 7), 6), b = pada(x, d, u * (p - 7), -6); return `<path d="M${a}L${g}L${b}" fill="none" stroke="${JINGGA}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>`; }).join('') : '') + `<path d="M${pada(x, d, -p)}L${pada(x, d, p)}" stroke="${JINGGA}" stroke-width="2.6" stroke-linecap="round"/>`;
    function susun(){ const d = tiga ? [0, tengah.v, akhir.v] : [0, akhir.v], I = [1, .5]; for(let i = 1; i < d.length; i++) I.push(I[i] * kosinus(d[i] - d[i - 1])); return [d, I]; }
    function gambarkan(){
      const [d, I] = susun(), xs = tiga ? [96, 174, 252] : [104, 238], XS = 326, batas = [38, ...xs, XS], nama = tiga ? ['pertama', 'tengah', 'terakhir'] : ['pertama', 'terakhir'], warna = tiga ? [BIRU, '#c9a6ff', HIJAU] : [BIRU, HIJAU]; let o = `<rect width="360" height="226" rx="12" fill="${RUANG}"/>`;
      for(let i = 0; i < I.length; i++) o += `<rect x="${batas[i]}" y="${Y - 15}" width="${batas[i + 1] - batas[i]}" height="30" fill="#fff2c4" fill-opacity="${(.5 * Math.sqrt(I[i])).toFixed(3)}"/>`;
      o += `<circle cx="26" cy="${Y}" r="17" fill="#ffd97a"/><circle cx="26" cy="${Y}" r="24" fill="#ffd97a" fill-opacity=".25"/>` + label(26, Y + 44, 'lampu') + `<ellipse cx="${XS}" cy="${Y}" rx="20" ry="${R}" fill="#000" stroke="${PUCAT}" stroke-width="2.4"/><ellipse cx="${XS}" cy="${Y}" rx="19" ry="${R - 1}" fill="#fff7dc" fill-opacity="${Math.min(1, (I[I.length - 1] / .5) ** .6).toFixed(3)}"/>` + label(XS, 22, 'layar');
      for(let i = 0; i < I.length; i++){ const x = (batas[i] + batas[i + 1]) / 2 + (i ? 0 : 5); o += i ? getar(x, d[i - 1], 30 * Math.sqrt(I[i] / .5)) : [0, 45, 90, 135].map(e => getar(x, e, 26)).join(''); if(i) o += label(i === I.length - 1 ? XS : x, Y + R + (i === I.length - 1 ? 32 : 58), persen(I[i]), '#fff', 'middle', 15); } o += label(56, Y + R + 58, '100%', '#fff', 'middle', 15); xs.forEach((x, i) => { o += piringan(x, d[i], warna[i], nama[i]); }); s.innerHTML = o;
    }
    function ubah(){
      wadahTengah.style.display = tiga ? '' : 'none'; gambarkan(); const [d, I] = susun(), sampai = I[I.length - 1], beda = d.slice(1).map((x, i) => Math.abs(x - d[i])); angka('50%', persen(sampai));
      if(sampai < 1e-9) kata(tiga ? 'Ada dua polaroid berurutan yang saling tegak lurus, jadi <b>gelap</b>.' : 'Kedua sumbunya tegak lurus. <b>Tidak ada cahaya yang lolos.</b>'); else kata(`Yang sampai: 50% × ${beda.map(b => `cos²\u00a0${b}°`).join(' × ')} = <b>${persen(sampai)}</b>` + (tiga && d[2] === 90 ? '<br>Tanpa polaroid tengah, layarnya gelap.' : ''), tiga && d[2] === 90 ? 'ok' : ''); lapor(isi, {tiga, akhir: akhir.v, sampai});
    }
    pilih(0); ubah();
  });
  misi('polaroid', {gelap: k => !k.tiga && k.akhir === 90, seperempat: k => Math.abs(k.sampai - .25) < 1e-6, tembus: k => k.tiga === 1 && k.akhir === 90 && k.sampai > .01});
})();
