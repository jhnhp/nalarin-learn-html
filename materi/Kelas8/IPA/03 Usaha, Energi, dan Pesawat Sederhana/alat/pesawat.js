/* Alat bab Usaha, Energi, dan Pesawat Sederhana, bagian kedua: tukar, tuas, golong, papan, ulir, katrol, gir, lengan.
   Bendanya render Blender, adegannya di contoh/blender/adegan_usaha8.py. Panah, tali, kotak usaha, dan angkanya digambar kode.
   Setiap alat memperlihatkan gaya x jarak di kedua sisinya. Warna: biru gaya dan usahamu, jingga beban dan usaha pada beban, merah panas. */
(() => {
  const {svg, el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, lapis, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const gambar = (nama, w, h, x = 0, y = 0, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${n1(x)}" y="${n1(y)}" ${a} font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)">${t}</text>`;
  const teksTepi = (x, y, t, a = '') => teks(x, y, t, a + ' paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round"');   // terbaca di atas gambar
  // tulisan di atas gambar yang ramai: kotak kecil sewarna kartu; rata -1 mulai di x, 0 di tengah, 1 berakhir di x
  const label = (x, y, t, warna = 'var(--ink)', rata = 0) => { const w = t.length * 8.1 + 13, a = x - w * (rata + 1) / 2; return `<rect x="${n1(a)}" y="${n1(y - 11)}" width="${n1(w)}" height="22" rx="7" fill="var(--surface)"/>${teks(a + w / 2, y + 5.2, t, `fill="${warna}"`)}`; };
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm${i ? '' : ' primary'}">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  const baris = (isi, atas = 12) => { const d = el(`<div style="margin-top:${atas}px"></div>`); isi.appendChild(d); return d; };
  const utuh = t => String(t).replace(/ /g, '&nbsp;'), n1 = v => v.toFixed(1), jepit = (a, x, b) => Math.max(a, Math.min(b, x)), mulus = t => t * t * (3 - 2 * t);
  const catatan = (isi, kepala, banyak = 4) => { const P = ' style="padding:7px 4px"', t = el(`<div class="tabel" style="margin-top:14px;display:none"><table style="width:100%;font-size:14.5px"><thead><tr>${kepala.map(k => `<th${P}>${k}</th>`).join('')}</tr></thead><tbody></tbody></table></div>`), b = t.querySelector('tbody'); isi.appendChild(t); return r => { t.style.display = r.length ? '' : 'none'; b.innerHTML = r.slice(-banyak).reverse().map(k => `<tr>${k.map(x => `<td${P}>${/</.test(x) ? x : utuh(x)}</td>`).join('')}</tr>`).join(''); }; };
  const duaBaris = (a, b) => `${a}<br><span style="font-size:13px;color:var(--muted)">${utuh(b)}</span>`;   // isi tabel dengan keterangan kecil di bawahnya
  const rapi = v => tulis(v, 2).replace(/,?0+$/, '');   // "0,25", "3,33", "10"
  // tali: tepi cokelat tua dan inti terang, melalui titik-titik [x, y]
  const tali = (P, w = 2.6) => { const d = 'M' + P.map(p => p.map(n1).join(' ')).join('L'); return `<path d="${d}" fill="none" stroke="#8f7640" stroke-width="${w}" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="#efdcae" stroke-width="${n1(w - 1)}" stroke-linejoin="round"/>`; };
  // kotak-kotak angka yang tetap sebaris di HP
  const angka = (isi, nama) => { const f = hasil(isi, nama), d = isi.lastElementChild; d.style.cssText = `grid-template-columns:repeat(${nama.length},minmax(0,1fr));gap:8px`; [...d.children].forEach(k => { k.style.cssText = 'padding:9px 9px;font-size:13.5px;line-height:1.3;display:flex;flex-direction:column;justify-content:space-between;gap:3px'; k.lastElementChild.style.cssText = 'font-size:18.5px;white-space:nowrap'; }); return f; };
  // gambar yang dipasang sekali lalu dipindah dan diganti sikapnya: (x, y) = letak titik pijak (px, py) kotaknya
  const sprit = (induk, nama, W, H, w, h, px, py, skala) => { const g = svg('g', {}, induk), kolom = Math.round(W / w); g.innerHTML = potong(nama, W, H, 0, 0, w, h, -px, -py); const v = g.firstChild;
    return (k, x, y, putar = 0, balik = 1) => { g.style.display = k == null ? 'none' : ''; if(k == null) return g; v.setAttribute('viewBox', `${k % kolom * w} ${Math.floor(k / kolom) * h} ${w} ${h}`); g.setAttribute('transform', `translate(${n1(x)} ${n1(y)}) rotate(${n1(putar)}) scale(${(skala * balik).toFixed(3)} ${skala.toFixed(3)})`); return g; }; };
  const orang = (induk, skala) => sprit(induk, 'tokoh', 960, 280, 120, 140, 50, 130, skala), barang = (induk, skala) => sprit(induk, 'benda', 720, 80, 80, 80, 40, 76, skala);
  // kotak usaha: tinggi = gaya, lebar = jarak searah gaya, luas = usaha. Yang terlalu tipis tetap digambar 2 satuan.
  const ringkas = v => tulis(v, 1).replace(/,0$/, '');   // "4 m", "7,2 m"
  const kotakUsaha = (x, alas, lebar, tinggi, warna = 'var(--w-d)') => `<rect x="${n1(x)}" y="${n1(alas - Math.max(2, tinggi))}" width="${n1(Math.max(2, lebar))}" height="${n1(Math.max(2, tinggi))}" fill="${warna}" fill-opacity="${lebar < 2 ? 1 : .26}"/>` + (lebar < 2 ? '' : `<rect x="${n1(x + 1)}" y="${n1(alas - tinggi + 1)}" width="${n1(lebar - 2)}" height="${n1(Math.max(1, tinggi - 2))}" fill="none" stroke="${warna}" stroke-width="2"/>`);
  // seret yang juga jalan ke atas dan ke bawah: tanpa ini, HP menganggap jarinya sedang menggulir halaman
  const seret = (s, e, fn) => { e.addEventListener('touchstart', x => x.preventDefault(), {passive: false}); Alat.seret(s, e, fn); };
  // gerak yang tidak berhenti: fn(detik sejak gambar sebelumnya), hanya selama bidangnya terlihat di layar
  const terus = (s, fn) => { let nomor = 0, lalu = 0; const detak = kini => { const d = Math.min(.05, (kini - lalu) / 1000); lalu = kini; nomor = requestAnimationFrame(detak); fn(d); };
    new IntersectionObserver(e => { cancelAnimationFrame(nomor); if(e.at(-1).isIntersecting && !matchMedia('(prefers-reduced-motion: reduce)').matches){ lalu = performance.now(); nomor = requestAnimationFrame(detak); } }).observe(s); };
  // semua kendali dikunci selama gerakannya berjalan
  const kunci = (isi, v) => isi.querySelectorAll('button,input').forEach(b => { b.disabled = v; if(b.matches('.btn')) b.style.opacity = v ? .55 : ''; });
  const lantai = (y, x = 0, w = 360) => `<rect x="${x}" y="${y}" width="${w}" height="7" rx="3.5" fill="var(--line-2)"/>`;
  // ruang polos di belakang benda, dari atas sampai muka lantai
  const ruang = y => `<path d="M0 ${y}V14Q0 0 14 0H346Q360 0 360 14V${y}Z" fill="var(--surface-2)"/>${lantai(y)}`;

  /* ---------- 1. tukar: gaya yang kecil dibayar dengan apa? ----------
     Mesinnya tertutup dan menyesuaikan diri dengan gaya tangan: usaha pada karung = efisiensi x gaya x tarikan. */
  buat('tukar', isi => {
    const BERAT = 500, M = 23, ALAS = 290, XA = 104, XB = 16, HEMAT = [1, .8]; let gesek = 0, henti = () => {}, jejak = {}; const data = [];
    const s = bidang(isi, 312, 'Seseorang menarik tali yang masuk ke mesin tertutup. Di sisi lain, mesin itu mengangkat karung ke rak. Di bawahnya tergambar dua kotak usaha.'); s.setAttribute('viewBox', '0 18 360 294');
    const [dasar, atas] = lapis(s, `<path d="M0 162V32Q0 18 14 18H346Q360 18 360 32V162Z" fill="var(--surface-2)"/>${potong('mesin-kotak', 360, 230, 0, 0, 360, 170, 0, 0)}<g data-r="tali"></g>`), talinya = dasar.querySelector('[data-r="tali"]'), karung = barang(dasar, .4), penarik = svg('g', {}, dasar); penarik.innerHTML = potong('mesin-kotak', 360, 230, 0, 170, 60, 60, 0, 0);
    const k = kendali(isi), gF = geser(k, 'Gaya tarikmu', [50, 500, 50, 250], v => v + ' N', () => siap()), gS = geser(k, 'Panjang tarikan', [1, 10, .5, 1], v => ringkas(v) + ' m', () => siap()), tG = segmen(baris(isi), 'Gesekan di dalam mesin', ['Tanpa gesekan', 'Dengan gesekan'], i => { gesek = i; siap(); }); tG(0); deret(isi, ['Tarik', 'Ulangi'], i => i ? siap() : jalan());
    const isiAngka = angka(isi, ['Karung naik', 'Usahamu', 'Usaha pada karung']), kata = kabar(isi), tabel = catatan(isi, ['Gaya', 'Tarikan', 'Karung&nbsp;naik', 'Usahamu']), J = v => `<b>${utuh(tulis(v) + ' J')}</b>`, m = v => utuh(rapi(v) + ' m');
    const lukis = (tarik, mulai) => { const F = gF.v, W = F * tarik, masuk = W * HEMAT[gesek], naik = masuk / BERAT, yb = 158 - M * naik, x = XA + M * tarik, tinggi = F * .2, buang = (1 - HEMAT[gesek]) * M * tarik;
      karung(2, 28, yb); talinya.innerHTML = tali([[28, 52], [28, yb - 23]], 2.4) + tali([[99, 140], [x, 140]], 2.4); penarik.setAttribute('transform', `translate(${n1(x - 14)} 104)`); penarik.firstChild.setAttribute('viewBox', `${60 * (Math.floor(tarik * 2) % 4)} 170 60 60`);
      atas.innerHTML = panahTepi(x, 113, x + tinggi, 113, 'var(--w-d)') + teksTepi(Math.min(336, x + Math.max(14, tinggi / 2)), 101, F + ' N', 'fill="var(--w-d)"') + label(28, yb - 49, BERAT + ' N', 'var(--w-j)') +
        `<path d="M8 ${ALAS}H352" stroke="var(--line-2)" stroke-width="2"/><rect x="${XA + 1}" y="${n1(ALAS - tinggi)}" width="${n1(M * gS.v - 2)}" height="${n1(tinggi)}" fill="none" stroke="var(--w-d)" stroke-width="1.6" stroke-dasharray="4 4" opacity=".6"/>` +
        (mulai ? kotakUsaha(XA, ALAS, M * tarik, tinggi) + (buang > .5 ? `<rect x="${n1(x - buang)}" y="${n1(ALAS - tinggi)}" width="${n1(buang)}" height="${n1(tinggi)}" fill="var(--bad)" opacity=".75"/>` : '') + kotakUsaha(XB, ALAS, M * naik, BERAT * .2, 'var(--w-j)') +
          teks(XA + 8, ALAS - tinggi - 7, 'usahamu ' + tulis(W) + ' J', 'text-anchor="start" fill="var(--w-d)"') + (buang > .5 ? teks(XA + 132, ALAS - tinggi - 7, 'panas ' + tulis(W - masuk) + ' J', 'text-anchor="start" fill="var(--bad)"') : '') + teks(3, ALAS - BERAT * .2 - 7, 'karung ' + tulis(masuk) + ' J', 'text-anchor="start" fill="var(--w-j)"') + teks(XB + M * naik + 6, ALAS - 83, BERAT + ' N', 'text-anchor="start" fill="var(--w-j)"') + teks(XB + M / 2 + 3, ALAS + 17, rapi(naik) + ' m', 'fill="var(--w-j)"') : '') +
        teks(XA - 5, ALAS - tinggi / 2 + 5, F + ' N', 'text-anchor="end" fill="var(--w-d)"') + teks(XA + M * (mulai ? tarik : gS.v) / 2, ALAS + 17, rapi(mulai ? tarik : gS.v) + ' m', 'fill="var(--w-d)"'); isiAngka(rapi(naik) + ' m', tulis(W) + ' J', tulis(masuk) + ' J'); };
    const siap = () => { henti(); lukis(0, false); kata('Mesin di dalam kotak menyesuaikan diri dengan gayamu. Tekan <b>Tarik</b>, lalu perhatikan karungnya.'); };
    const usai = tarik => { const F = gF.v, W = F * tarik, masuk = W * HEMAT[gesek], naik = masuk / BERAT, sampai = naik > .999, kali = rapi(BERAT / F); lukis(tarik, true);
      if(sampai && F <= 100) jejak.rak = true; if(sampai && gesek) jejak.gesek = true; if(!sampai && W < BERAT) jejak.kurang = true;
      const awal = sampai ? `Karung sampai di rak sesudah talinya kamu tarik <b>${m(tarik)}</b>. ` : 'Karungnya belum sampai di rak. ';
      kata(awal + (sampai ? gesek ? `Kamu memberi ${J(W)}, tetapi karung hanya menerima ${J(masuk)}. Yang ${J(W - masuk)} menjadi panas karena gesekan di dalam mesin.` : F === BERAT ? `Gayamu sama dengan berat karung, jadi tarikanmu juga sama dengan naiknya karung.` : `Gayamu ${kali} kali lebih kecil daripada berat karung, jadi tarikanmu ${kali} kali lebih panjang daripada naiknya karung. Usahanya tetap ${J(W)}.`
        : gesek ? `Kamu memberi ${J(W)}, tetapi yang diterima karung hanya ${J(masuk)}. Karung ini memerlukan ${J(BERAT)} untuk naik 1 m.` : `Kamu baru memberi ${J(W)}, padahal karung ini memerlukan ${J(BERAT)} untuk naik 1 m.`), sampai ? 'ok' : '');
      data.push([F + ' N', rapi(tarik) + ' m', rapi(naik) + ' m', duaBaris(utuh(tulis(W) + ' J'), gesek ? 'ada gesekan' : 'tanpa gesekan')]); tabel(data); lapor(isi, {...jejak}); };
    const jalan = () => { henti(); const akhir = Math.min(gS.v, BERAT / (HEMAT[gesek] * gF.v)), lama = Math.max(.9, akhir * .34); kunci(isi, true); kata('Talinya sedang ditarik …'); henti = gerakkan(lama, t => lukis(akhir * t / lama, true), () => { kunci(isi, false); usai(akhir); }); };
    siap();
  });
  misi('tukar', {rak: k => k.rak, kurang: k => k.kurang, gesek: k => k.gesek});
})();
