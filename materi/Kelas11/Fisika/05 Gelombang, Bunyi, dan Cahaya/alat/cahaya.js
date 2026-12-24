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
})();
