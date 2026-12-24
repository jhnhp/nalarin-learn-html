/* Alat bab Usaha, Energi, dan Pesawat Sederhana, bagian pertama: dorong, rem, acuan, luncur, tangga, kincir.
   Bendanya render Blender, adegannya di contoh/blender/adegan_usaha8.py. Panah, kotak usaha, batang energi, air, dan angkanya digambar kode.
   Di seluruh bab g = 10 m/s². Warna: biru gaya, jingga perpindahan, hijau energi kinetik, ungu energi potensial, merah panas. */
(() => {
  const {svg, el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, lapis, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const gambar = (nama, w, h, x = 0, y = 0, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${n1(x)}" y="${n1(y)}" ${a} font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)">${t}</text>`;
  const teksTepi = (x, y, t, a = '') => teks(x, y, t, a + ' paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round"');   // terbaca di atas gambar
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm${i ? '' : ' primary'}">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  const baris = (isi, atas = 12) => { const d = el(`<div style="margin-top:${atas}px"></div>`); isi.appendChild(d); return d; };
  const utuh = t => String(t).replace(/ /g, '&nbsp;'), n1 = v => v.toFixed(1), jepit = (a, x, b) => Math.max(a, Math.min(b, x)), mulus = t => t * t * (3 - 2 * t);
  const catatan = (isi, kepala, banyak = 4) => { const P = ' style="padding:7px 5px"', t = el(`<div class="tabel" style="margin-top:14px;display:none"><table style="width:100%;font-size:14.5px"><thead><tr>${kepala.map(k => `<th${P}>${k}</th>`).join('')}</tr></thead><tbody></tbody></table></div>`), b = t.querySelector('tbody'); isi.appendChild(t); return r => { t.style.display = r.length ? '' : 'none'; b.innerHTML = r.slice(-banyak).reverse().map(k => `<tr>${k.map(x => `<td${P}>${utuh(x)}</td>`).join('')}</tr>`).join(''); }; };
  // kotak-kotak angka yang tetap sebaris di HP
  const angka = (isi, nama) => { const f = hasil(isi, nama), d = isi.lastElementChild; d.style.cssText = `grid-template-columns:repeat(${nama.length},minmax(0,1fr));gap:8px`; [...d.children].forEach(k => { k.style.cssText = 'padding:9px 9px;font-size:13.5px;line-height:1.3;display:flex;flex-direction:column;justify-content:space-between;gap:3px'; k.lastElementChild.style.cssText = 'font-size:18.5px;white-space:nowrap'; }); return f; };
  // gambar yang dipasang sekali lalu dipindah dan diganti sikapnya: (x, y) = letak titik pijak (px, py) kotaknya
  const sprit = (induk, nama, W, H, w, h, px, py, skala) => { const g = svg('g', {}, induk), kolom = Math.round(W / w); g.innerHTML = potong(nama, W, H, 0, 0, w, h, -px, -py); const v = g.firstChild;
    return (k, x, y, putar = 0, balik = 1) => { g.style.display = k == null ? 'none' : ''; if(k == null) return g; v.setAttribute('viewBox', `${k % kolom * w} ${Math.floor(k / kolom) * h} ${w} ${h}`); g.setAttribute('transform', `translate(${n1(x)} ${n1(y)}) rotate(${n1(putar)}) scale(${(skala * balik).toFixed(3)} ${skala.toFixed(3)})`); return g; }; };
  const orang = (induk, skala) => sprit(induk, 'tokoh', 960, 280, 120, 140, 50, 130, skala), barang = (induk, skala) => sprit(induk, 'benda', 720, 80, 80, 80, 40, 76, skala);
  // kotak usaha: tinggi = gaya, lebar = jarak searah gaya, luas = usaha. Yang terlalu tipis tetap digambar 2 satuan.
  const kotakUsaha = (x, alas, lebar, tinggi, warna = 'var(--w-d)') => `<rect x="${n1(x)}" y="${n1(alas - Math.max(2, tinggi))}" width="${n1(Math.max(2, lebar))}" height="${n1(Math.max(2, tinggi))}" fill="${warna}" fill-opacity="${lebar < 2 ? 1 : .26}"/>` + (lebar < 2 ? '' : `<rect x="${n1(x + 1)}" y="${n1(alas - tinggi + 1)}" width="${n1(lebar - 2)}" height="${n1(Math.max(1, tinggi - 2))}" fill="none" stroke="${warna}" stroke-width="2"/>`);
  // gerak yang tidak berhenti: fn(detik sejak gambar sebelumnya), hanya selama bidangnya terlihat di layar
  const terus = (s, fn) => { let nomor = 0, lalu = 0; const detak = kini => { const d = Math.min(.05, (kini - lalu) / 1000); lalu = kini; nomor = requestAnimationFrame(detak); fn(d); };
    new IntersectionObserver(e => { cancelAnimationFrame(nomor); if(e.at(-1).isIntersecting && !matchMedia('(prefers-reduced-motion: reduce)').matches){ lalu = performance.now(); nomor = requestAnimationFrame(detak); } }).observe(s); };
  // semua kendali dikunci selama gerakannya berjalan
  const kunci = (isi, v) => isi.querySelectorAll('button,input').forEach(b => { b.disabled = v; if(b.matches('.btn')) b.style.opacity = v ? .55 : ''; });
  const lantai = (y, x = 0, w = 360) => `<rect x="${x}" y="${y}" width="${w}" height="7" rx="3.5" fill="var(--line-2)"/>`;
  // ruang polos di belakang benda, dari atas sampai muka lantai
  const ruang = y => `<path d="M0 ${y}V14Q0 0 14 0H346Q360 0 360 14V${y}Z" fill="var(--surface-2)"/>${lantai(y)}`;

  /* ---------- 1. dorong: kapan gayamu dihitung sebagai usaha? ---------- */
  buat('dorong', isi => {
    const NAMA = ['Dorong peti', 'Dorong tembok', 'Bawa galon', 'Angkat galon'], M = 56, Q = M / 60, X0 = 72, Y = 158, ALAS = 281, GESEK = 100, GALON = 200;
    // penggeser kedua berganti arti menurut pekerjaannya: [nama, min, max, langkah, awal, satuan]
    const KEDUA = [['Jarak dorong', 1, 4, 1, 2, 'm'], ['Lama mendorong', 1, 5, 1, 1, 'menit'], ['Jarak jalan', 1, 4, 1, 2, 'm'], ['Tinggi angkat', .4, 1.2, .4, .4, 'm']];
    let kerja = 0, henti = () => {}, jejak = {}; const data = [], enam = new Set();
    const tN = segmen(isi, 'Pekerjaan', NAMA, i => { kerja = i; pasang(); }), s = bidang(isi, 303, 'Seorang anak mengerjakan salah satu dari empat pekerjaan. Di bawahnya tergambar kotak usaha: tingginya gaya, lebarnya jarak searah gaya.'); s.style.marginTop = '10px';
    const [dasar, atas] = lapis(s, ruang(Y)), bayang = barang(dasar, 60.6 / 80 * Q), peti = barang(dasar, 60.6 / 80 * Q), tembok = svg('g', {}, dasar), galon = barang(dasar, 33.5 / 80 * Q), anak = orang(dasar, Q);
    tembok.innerHTML = [0, 1, 2, 3, 4, 5].map(i => potong('benda', 720, 80, 587.2, 2, 25.6, 74, X0 + i * 34.9, Y - 101, 35.2)).join('');
    const k = kendali(isi), gF = geser(k, 'Gaya', [0, 300, 50, 150], v => v + ' N', () => siap()), g2 = geser(k, '', [1, 4, 1, 2], v => tulis(v, KEDUA[kerja][3] % 1 ? 1 : 0) + ' ' + KEDUA[kerja][5], () => siap()); deret(isi, ['Lakukan', 'Ulangi'], i => i ? siap() : jalan());
    const isiAngka = angka(isi, ['Gaya', 'Jarak searah gaya', 'Usaha']), kata = kabar(isi), tabel = catatan(isi, ['Pekerjaan', 'Gaya', 'Jarak searah&nbsp;gaya', 'Usaha']);
    const gaya = () => kerja > 1 ? GALON : gF.v;
    // pindah = perpindahan bendanya (m), searah = bagian yang searah gaya (m)
    const lukis = (mulai, pindah = 0, langkah = 0, getar = 0, menit = 0) => { const F = gaya(), searah = Math.round((kerja === 0 || kerja === 3 ? pindah : 0) * 10) / 10, W = F * searah, x = X0 + (kerja === 0 || kerja === 2 ? pindah * M : 0);
      bayang(kerja === 0 && pindah > .1 ? 0 : null, X0 + 25 * Q, Y).style.opacity = .25; peti(kerja === 0 ? 0 : null, x + 25 * Q, Y); tembok.style.display = kerja === 1 ? '' : 'none';
      if(kerja < 2) anak(langkah % 2, x - 30 * Q + getar, Y); else if(kerja === 2) anak(2 + langkah % 2, x, Y); else anak(pindah < .2 ? 4 : pindah < .6 ? 5 : pindah < 1 ? 6 : 14, x, Y);
      const gx = x + 17.5 * Q, gy = Y - (kerja === 2 ? 40 * Q : pindah * M); galon(kerja > 1 ? 1 : null, gx, gy);
      let p = (kerja === 3 ? [] : [0, 1, 2, 3, 4]).map(i => `<path d="M${X0 + i * M} ${Y + 7}v5" stroke="var(--muted)" stroke-width="1.6"/>${teks(X0 + i * M, Y + 25, i + (i === 4 ? ' m' : ''), 'font-size="14" fill="var(--muted)"')}`).join('') + `<path d="M${X0} 194V${ALAS}H352" fill="none" stroke="var(--line-2)" stroke-width="2"/>${teks(X0 - 7, 206, 'gaya', 'text-anchor="end" font-size="14" fill="var(--muted)"')}${teks(352, ALAS + 16, 'jarak searah gaya', 'text-anchor="end" font-size="14" fill="var(--muted)"')}`;
      if(mulai){ const f = F * .2, py = Y - 32 * Q;
        if(kerja < 2) p += panahTepi(x, py, x + f, py, 'var(--w-d)') + (F ? teks(x + 25, Y - (kerja ? 108 : 58), F + ' N', 'fill="var(--w-d)"') : '');
        else p += panahTepi(gx, gy - 30 * Q, gx, gy - 30 * Q - f, 'var(--w-d)') + teks(gx, gy - 30 * Q - f - 6, F + ' N', 'fill="var(--w-d)"');
        if(kerja === 3 && pindah > .05) p += panahTepi(gx + 34, Y, gx + 34, Y - pindah * M, 'var(--w-j)') + teks(gx + 42, Y - pindah * M / 2 + 5, tulis(pindah, 1) + ' m', 'text-anchor="start" fill="var(--w-j)"');
        if(kerja !== 3 && pindah > .05) p += panahTepi(X0, Y + 3.5, x, Y + 3.5, 'var(--w-j)');
        p += kotakUsaha(X0, ALAS, searah * M, F * .28) + (F ? teks(X0 - 7, ALAS - F * .14 + 5, F + ' N', 'text-anchor="end" fill="var(--w-d)"') : '') + teks(X0 + searah * M / 2, ALAS + 16, tulis(searah, searah % 1 ? 1 : 0) + ' m', 'fill="var(--w-j)"') + (kerja === 0 && pindah > .1 ? `<path d="M${X0} ${Y + 32}V${ALAS}M${n1(x)} ${Y + 32}V${n1(ALAS - F * .28)}" stroke="var(--w-j)" stroke-width="1.6" stroke-dasharray="2 4"/>` : '');
        const lebar = searah * M > 52; p += teks(lebar ? X0 + searah * M / 2 : X0 + searah * M + 10, ALAS - Math.max(F * .14, 12) + 6, tulis(W) + ' J', `font-size="18" font-weight="800"${lebar ? '' : ' text-anchor="start"'}`); }
      if(menit) p += teks(X0 + 103, Y - 108, 'menit ke-' + Math.ceil(menit), 'text-anchor="start"');
      atas.innerHTML = p; isiAngka(F + ' N', mulai ? tulis(searah, searah % 1 > .04 ? 1 : 0) + ' m' : '–', mulai ? tulis(W) + ' J' : '–'); };
    const lap = () => lapor(isi, {...jejak, enam: enam.size > 1});
    const siap = () => { henti(); kunci(isi, false); gF.r.disabled = kerja > 1; lukis(false); kata(['Petinya berat. Atur gaya dan jaraknya, lalu tekan Lakukan.', 'Temboknya kokoh. Atur gayamu dan lama mendorongnya, lalu tekan Lakukan.', 'Galon ini beratnya 200 N, jadi kamu menahannya ke atas dengan gaya 200 N selama berjalan.', 'Galon ini beratnya 200 N, jadi kamu mengangkatnya dengan gaya 200 N.'][kerja]); lap(); };
    const pasang = () => { const [n, a, b, c, v] = KEDUA[kerja]; tN(kerja); g2.g.firstElementChild.textContent = n; Object.assign(g2.r, {min: a, max: b, step: c}); g2.v = v; gF.v = kerja > 1 ? GALON : 150; siap(); };
    const jalan = () => { const F = gaya(), S = g2.v, diam = kerja === 1 || (kerja === 0 && F < GESEK), lama = diam ? kerja ? 1 + S * .4 : 1.2 : kerja === 3 ? .7 + S : S / (kerja === 2 ? 1.3 : .8 + F / 220); henti(); kunci(isi, true); kata(kerja === 1 ? 'Kamu mendorong sekuat gaya yang kamu pilih.' : 'Perhatikan ke mana gayanya dan ke mana bendanya berpindah.');
      henti = gerakkan(lama, t => { const q = t / lama, d = diam ? 0 : S * mulus(q); lukis(true, d, Math.floor(d / .36), diam && F ? .7 * Math.sin(t * 45) : 0, kerja === 1 ? Math.max(.01, q * S) : 0); }, () => { kunci(isi, false); gF.r.disabled = kerja > 1; const d = diam ? 0 : S, searah = kerja === 2 ? 0 : d, W = F * searah; lukis(true, d); selesai(F, S, searah, W); }); };
    const selesai = (F, S, searah, W) => { const hitung = utuh(`${F} N × ${tulis(searah, searah % 1 ? 1 : 0)} m = ${tulis(W)} J`); data.push([NAMA[kerja], F + ' N', tulis(searah, searah % 1 ? 1 : 0) + ' m', tulis(W) + ' J']); tabel(data);
      if(kerja === 0 && W === 600) enam.add(F); if(kerja === 1 && F === 300) jejak.tembok = true; if(kerja === 2 && S === 4) jejak.galon = true;
      if(!F) kata('Gayanya nol, jadi tidak ada yang terjadi. Naikkan dulu gayanya.', 'no');
      else if(kerja === 0) kata(W ? W === 600 && enam.size > 1 ? `<b>${hitung}</b> lagi. Gaya yang lebih kecil bisa memberi usaha yang sama, asal jaraknya lebih jauh.` : `Petinya bergeser ${S} m searah doronganmu, jadi usahanya <b>${hitung}</b>.` : `Gaya ${F} N belum cukup untuk menggeser peti ini. Jaraknya nol, jadi usahanya juga nol.`, W ? 'ok' : 'no');
      else if(kerja === 1) kata(`Kamu mendorong ${S} menit, tetapi temboknya tidak bergeser: <b>${hitung}</b>. Kamu lelah karena ototmu tetap memakai energi untuk menegang.`, 'ok');
      else kata(kerja === 2 ? `Gaya angkatmu ke atas, sedangkan galonnya ke samping. Ke arah atas ia tidak berpindah sama sekali, jadi <b>${hitung}</b>.` : `Kali ini galonnya berpindah ke atas, searah gayamu. Usahanya <b>${hitung}</b>.`, 'ok'); lap(); };
    pasang();
  });
  misi('dorong', {tembok: k => k.tembok, galon: k => k.galon, enam: k => k.enam});

  /* ---------- 2. rem: jarak rem mengikuti energi kinetik ----------
     Gaya rem 750 N (angka contoh), jadi jarak rem = Ek / 750. Jalannya bergeser 15 satuan per meter, sedangkan motornya digambar
     47 satuan per meter supaya terlihat; hanya garis bekas rem di bawah yang memakai skala meternya. */
  buat('rem', isi => {
    const GAYA = 750, MASSA = [150, 300], ZEBRA = 15, Q = .8, MX = 66, MY = 113, SKALA = 15, X0 = 14, SM = 4.1, Y0 = 159, B = 25; let beban = 0, mode = 'laju', pos = 0, putar = 0, henti = () => {}, jejak = {}; const data = [];
    const roda = [45.7, 118.3].map(x => MX + x * Q), depan = roda[1] + 17 * Q, kecil = v => tulis(v, v % 1 > .04 && v % 1 < .96 ? 1 : 0), kmh = v => Math.round(v * 3.6);
    const s = bidang(isi, 287, 'Motor melaju di jalan. Di bawahnya tergambar bekas rem dari beberapa percobaan, dengan skala meter yang sama.'), id = 'rem' + Math.random().toString(36).slice(2, 7);
    s.innerHTML = `<defs><clipPath id="${id}"><rect width="360" height="139" rx="14"/></clipPath></defs>`; const [dasar, atas] = lapis(s, `<g clip-path="url(#${id})"><rect width="360" height="139" fill="var(--surface-2)"/><g data-r="tepi">${gambar('tepi-jalan', 720, 90, 0, 1)}${gambar('tepi-jalan', 720, 90, 720, 1)}</g><rect y="89" width="360" height="50" fill="#6d7484"/><g data-r="garis"></g><g data-r="orang"></g><g data-r="motor"></g><g data-r="asap"></g></g>`);
    const r = n => dasar.querySelector(`[data-r="${n}"]`), tepi = r('tepi'), garis = r('garis'), asap = r('asap'), penunggu = orang(r('orang'), .72), motor = r('motor');
    motor.innerHTML = potong('motor', 320, 120, 0, 0, 160, 120, MX, MY - 117 * Q, 160 * Q) + roda.map(x => `<g data-jari stroke="#e6eaf2" stroke-width="1.1">${[0, 1, 2, 3, 4].map(i => { const a = i * Math.PI / 5, c = 9.6 * Q * Math.cos(a), d = 9.6 * Q * Math.sin(a); return `<path d="M${n1(x - c)} ${n1(MY - 17 * Q - d)}L${n1(x + c)} ${n1(MY - 17 * Q + d)}"/>`; }).join('')}</g>`).join(''); const jari = [...motor.querySelectorAll('[data-jari]')], badan = motor.firstElementChild;
    const k = kendali(isi), gV = geser(k, 'Kecepatan', [4, 20, 1, 10], v => `${v} m/s (${kmh(v)} km/jam)`, () => siap()), tB = segmen(baris(isi), 'Massa motor, pengendara, dan muatannya', ['150 kg', '300 kg, bermuatan'], i => { beban = i; siap(); }); const [, hapus] = deret(isi, ['Rem', 'Hapus catatan'], i => i ? bersih() : rem());
    const isiAngka = angka(isi, ['Kecepatan', 'Energi kinetik', 'Jarak rem']), kata = kabar(isi);
    const energi = (v, b = beban) => .5 * MASSA[b] * v * v, jarak = v => energi(v) / GAYA;
    // tempuh = jarak sejak mulai mengerem (null kalau belum mengerem), v = kecepatannya sekarang
    const latar = (tempuh = null, v = gV.v, t = 0) => { const g = -(pos * SKALA % 720), z = tempuh === null ? null : depan + (ZEBRA - tempuh) * SKALA; tepi.setAttribute('transform', `translate(${n1(g)} 0)`); jari.forEach((e, i) => e.setAttribute('transform', `rotate(${n1(putar)} ${n1(roda[i])} ${n1(MY - 17 * Q)})`));
      garis.innerHTML = Array.from({length: 9}, (_, i) => `<rect x="${n1((g % 60 + 60) % 60 + (i - 1) * 60)}" y="124" width="32" height="3.4" fill="#f4f5f8"/>`).join('') + (z === null || z > 380 || z < -60 ? '' : `<rect x="${n1(z)}" y="89" width="46" height="50" fill="#6d7484"/>` + [92, 102, 113, 126].map((y, i) => `<rect x="${n1(z)}" y="${y}" width="46" height="${5 + i}" fill="#fff"/>`).join('')) + (tempuh ? `<rect x="${n1(Math.max(0, roda[0] - tempuh * SKALA))}" y="${MY - 2.4}" width="${n1(Math.min(roda[0], tempuh * SKALA))}" height="3.4" rx="1.6" fill="#14161d"/>` : '');
      penunggu(z === null || z > 400 || z < -60 ? null : 15, (z || 0) + 23, 88);
      asap.innerHTML = tempuh && v > .3 ? Array.from({length: 7}, (_, i) => { const f = (t * 1.7 + i / 7) % 1; return `<circle cx="${n1(roda[0] - 6 - 46 * f)}" cy="${n1(MY - 4 - 15 * f)}" r="${n1(3 + 8 * f)}" fill="#dfe3ea" opacity="${n1(.62 * (1 - f))}"/>`; }).join('') : ''; };
    const tabel = (jalan = null) => { const semua = [...(jalan ? [jalan] : []), ...data.slice().reverse()].slice(0, 4), dasarY = Y0 + 4 * B, x = m => X0 + m * SM;
      atas.innerHTML = `<path d="M${n1(x(ZEBRA))} 143V${dasarY}" stroke="var(--bad)" stroke-width="1.8" stroke-dasharray="4 4"/>${teks(x(ZEBRA) + 6, 154, 'zebra cross', 'text-anchor="start" font-size="14" fill="var(--bad)"')}` + (semua.length ? '' : teks(x(48), Y0 + 52, 'bekas remnya muncul di sini', 'font-size="14" fill="var(--muted)"')) + semua.map((d, i) => { const y = Y0 + i * B; return `<rect x="${X0}" y="${y + 15}" width="${80 * SM}" height="8" rx="2" fill="#9aa2b2"/>${d.S ? `<rect x="${n1(x(d.s))}" y="${y + 16.6}" width="${n1((d.S - d.s) * SM)}" height="4.8" fill="#0f9d72"/>${teksTepi(352, y + 11.5, 'sisa energi kinetik', 'text-anchor="end" font-size="14" fill="var(--w-s)"')}` : ''}<rect x="${X0}" y="${y + 16.6}" width="${n1(Math.max(1, d.s * SM))}" height="4.8" rx="1" fill="#10121a"/><path d="M${n1(x(ZEBRA))} ${y + 13.6}v10.8" stroke="#ff4d63" stroke-width="2.2"/>${teksTepi(X0, y + 11.5, `${kmh(d.v)} km/jam, ${MASSA[d.b]} kg` + (d.S ? '' : `, ${tulis(energi(d.v, d.b))} J: ${kecil(d.s)} m`), 'text-anchor="start" font-size="14"')}`; }).join('') + `<path d="M${X0} ${dasarY + 2}H${x(80)}" stroke="var(--muted)" stroke-width="1.6"/>` + [0, 20, 40, 60, 80].map(m => `<path d="M${n1(x(m))} ${dasarY + 2}v5" stroke="var(--muted)" stroke-width="1.6"/>${teks(x(m) + (m ? 0 : 3), dasarY + 21, m + (m === 80 ? ' m' : ''), `font-size="14" fill="var(--muted)"${m === 80 ? ' text-anchor="end" dx="14"' : ''}`)}`).join(''); };
    const isiKotak = (v, e, j) => isiAngka(`${kecil(v)} m/s`, tulis(e) + ' J', j === null ? '–' : kecil(j) + ' m');
    const lap = () => { const ada = (v, b) => data.some(d => d.v === v && d.b === b); lapor(isi, {empat: MASSA.some((_, b) => ada(10, b) && ada(20, b)), muatan: data.some(d => d.b && ada(d.v, 0)), zebra: ada(12, 0)}); };
    const siap = () => { henti(); kunci(isi, false); hapus.disabled = !data.length; hapus.style.opacity = data.length ? '' : .55; tB(beban); mode = 'laju'; badan.setAttribute('viewBox', `${beban * 160} 0 160 120`); latar(); tabel(); isiKotak(gV.v, energi(gV.v), null); kata(`Motornya melaju ${kmh(gV.v)} km/jam. Setiap sekon ia menempuh ${gV.v} m. Tekan Rem.`); lap(); };
    const bersih = () => { data.length = 0; siap(); };
    const rem = () => { const v = gV.v, S = jarak(v), T = MASSA[beban] * v / GAYA, lama = Math.min(T, 4); henti(); kunci(isi, true); mode = 'rem'; const awal = pos; kata('Rodanya berhenti berputar, tetapi motornya masih meluncur. Rem menghabiskan energi kinetiknya sedikit demi sedikit.');
      henti = gerakkan(lama, t => { const q = t / lama, d = S * (2 * q - q * q), w = v * (1 - q); pos = awal + d; latar(d, w, t); tabel({v, b: beban, s: d, S}); isiKotak(w, energi(w), d); }, () => { mode = 'diam'; pos = awal + S; latar(S, 0); selesai(v, S); }); };
    const selesai = (v, S) => { const lalu = data.at(-1), b = beban, e = energi(v), sama = [...data].reverse().find(d => d.b === b && (d.v === v / 2 || d.v === v * 2)), ringan = [...data].reverse().find(d => d.v === v && d.b !== b); data.push({v, b, s: S}); tabel(); kunci(isi, false); isiKotak(0, 0, S);
      const dasarnya = `Rem menghabiskan <b>${utuh(tulis(e) + ' J')}</b>: ${utuh(`750 N × ${kecil(S)} m`)}.`; let t = dasarnya;
      if(sama && lalu.v !== v) t += v > sama.v ? ` Dibanding ${sama.v} m/s, kecepatannya dua kali dan energinya empat kali. Gaya remnya sama, jadi <b>jaraknya ikut empat kali</b>.` : ` Dibanding ${sama.v} m/s, kecepatannya setengah, tetapi energi dan jaraknya tinggal seperempat.`;
      else if(ringan) t += b ? ' Massanya dua kali, energinya dua kali, jadi <b>jaraknya juga dua kali</b>.' : ' Massanya setengah, jadi energi dan jaraknya juga setengah.';
      else if(S <= ZEBRA) t += !b && v === 12 ? ' Motornya berhenti tepat sebelum zebra cross. Dengan 13 m/s, garisnya sudah terlewat.' : ' Motornya berhenti sebelum zebra cross.'; else t += ` Zebra crossnya terlewat ${utuh(kecil(S - ZEBRA) + ' m')}.`;
      if(!b && v === 12 && (sama || ringan)) t += ' Zebra crossnya masih aman.';
      kata(t, S <= ZEBRA || sama || ringan ? 'ok' : 'no'); hapus.disabled = false; lap(); };
    terus(s, d => { if(mode !== 'laju') return; pos += gV.v * d; putar = (putar + gV.v * d * SKALA / (17 * Q) * 57.3) % 360; latar(); });
    siap();
  });
  misi('rem', {empat: k => k.empat, muatan: k => k.muatan, zebra: k => k.zebra});
})();
