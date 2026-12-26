/* Alat untuk pelajaran 14 sampai 17 Dinamika Gerak Partikel. Arti warnanya sama di seluruh bab:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_f11_dinamika_momentum.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tengah = 'text-anchor="middle"', tebal = 'font-weight="700"';
  const satuan = (v, s, d = 0) => `${tulis(v, d)}\u00a0${s}`, bulat = v => Math.round(v * 1e6) / 1e6;
  const rapat = t => t.replace(/ /g, '\u00a0');   // hitungan pendek yang tidak boleh terpotong di ujung baris
  const tanda = (x, y, w, t) => `<path d="M${x} ${y - 4.5}h16" stroke="${w}" stroke-width="5"/>${teks(x + 22, y, t)}`;   // keterangan warna
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka]
  function grafik(x, y, w, h, tx, ty, judul, bawah){
    const X = v => x + (v - tx[0]) / (tx[1] - tx[0]) * w, Y = v => y + h - (v - ty[0]) / (ty[1] - ty[0]) * h; let o = '';
    for(let v = ty[0]; v <= ty[1] + 1e-9; v += ty[2]) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)" stroke-width="${v ? 1 : 1.6}"/>` + teks(x - 7, Y(v) + 4.5, tulis(v, ty[2] % 1 ? 1 : 0), 'text-anchor="end"');
    for(let v = tx[0]; v <= tx[1] + 1e-9; v += tx[2]) o += teks(X(v), y + h + 17, tulis(v, tx[2] % 1 ? 1 : 0), tengah);
    return {X, Y, html: `<path d="M${x} ${y}V${y + h}" stroke="var(--muted)" stroke-width="1.6"/>${o}${teks(x - 20, y - 10, judul, tebal)}${teks(x + w, y + h + 33, bawah, 'text-anchor="end"')}`};
  }
  const jalur = (g, titik, warna, lebar = 3) => titik.length > 1 ? `<path d="M${titik.map(([a, b]) => g.X(a).toFixed(1) + ' ' + g.Y(b).toFixed(1)).join('L')}" fill="none" stroke="${warna}" stroke-width="${lebar}" stroke-linejoin="round" stroke-linecap="round"/>` : '';

  /* ---------- 14. telur dijatuhkan: impulsnya sama, lama berhentinya berbeda ---------- */
  buat('telur', isi => {
    const M = .06, ATAS = 236, PM = 105, ALAS = [['Lantai', 2, 'lantai'], ['Handuk', 10, 'handuk'], ['Bantal', 60, 'bantal']], TINGGI = [.2, .45, .8, 1.25, 1.8], BATAS = 30; let n = 0, bekas = {}, y = 0, tekan = 0, maju = 0, akhir = '', henti = () => {};
    const tandai = segmen(isi, 'Alas tempat jatuh', ALAS.map(x => x[0]), i => { n = i; ulang(); });
    const s = bidang(isi, 286, 'Telur di atas alasnya di kiri, dan grafik gaya terhadap waktu di kanan. Hasilnya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, '<image class="alas" x="4" y="231" width="140" height="34"/>'), alas = dasar.querySelector('.alas');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const h = geser(kot, 'Ketinggian', [0, 4, 1, 2], u => satuan(TINGGI[u], 'm', TINGGI[u] * 10 % 1 ? 2 : 1), () => { bekas = {}; ulang(); });
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jatuhkan</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Kecepatan saat mendarat', 'Impuls', 'Lama berhenti', 'Gaya rata-rata']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const v = () => Math.sqrt(20 * TINGGI[h.v]), gaya = i => M * v() / ALAS[i][1] * 1000;
    function ulang(){ henti(); y = TINGGI[h.v]; tekan = maju = 0; akhir = ''; gambar(); }
    baris.firstChild.onclick = () => {
      ulang(); const T = Math.sqrt(TINGGI[h.v] / 5), pecah = gaya(n) > BATAS + 1e-9;   // jatuhnya sesuai waktu sebenarnya, saat berhenti diperlambat
      henti = gerakkan(T + 1.1, t => { if(t < T) y = TINGGI[h.v] - 5 * t * t; else { y = 0; maju = Math.min(1, (t - T) / 1); akhir = pecah ? 'pecah' : ''; tekan = pecah ? 0 : n * 5 * Math.sin(maju * Math.PI / 2); } gambar(); }, () => {
        maju = 1; y = 0; akhir = pecah ? 'pecah' : 'utuh'; bekas[n] = 1; gambar(); lapor(isi, {n, h: TINGGI[h.v], utuh: !pecah, banyak: Object.keys(bekas).length}); });
    };
    function gambar(){
      const g = grafik(198, 34, 150, 202, [0, 60, 20], [0, 200, 50], 'gaya (N)', 'waktu (ms)'), yb = ATAS - y * PM + tekan; let o = ''; alas.setAttribute('href', `${GAMBAR}alas-${ALAS[n][2]}.webp`);
      o += `<path d="M150 ${ATAS}V${ATAS - 1.9 * PM}" stroke="var(--muted)" stroke-width="1.6"/>`; for(const q of [0, .5, 1, 1.5]) o += `<path d="M144 ${ATAS - q * PM}h12" stroke="var(--muted)" stroke-width="1.6"/>`; o += teks(140, ATAS - PM + 4.5, '1 m', 'text-anchor="end"');
      o += akhir === 'pecah' ? `<image href="${GAMBAR}telur-pecah.webp" x="35" y="${ATAS - 17}" width="78" height="26"/>` : `<image href="${GAMBAR}telur-utuh.webp" x="62" y="${(yb - 24.6).toFixed(1)}" width="24" height="28"/>`;
      if(!maju && y > 0 && y < TINGGI[h.v]) o += panahTepi(100, yb - 24, 100, yb - 24 + 15 + 5 * Math.sqrt(20 * (TINGGI[h.v] - y)), HIJAU, 4.5);
      const kotak = (i, w, penuh) => { const x = g.X(0), a = Math.max(2.5, (g.X(ALAS[i][1]) - x) * w), t = g.Y(0) - g.Y(gaya(i)); return `<rect x="${x}" y="${(g.Y(0) - t).toFixed(1)}" width="${a.toFixed(1)}" height="${t.toFixed(1)}" fill="${BIRU}" fill-opacity="${penuh ? .75 : .18}" stroke="${BIRU}" stroke-width="1.5"/>`; };
      o += g.html; for(const i in bekas) if(+i !== n || !maju) o += kotak(+i, 1, false); if(maju) o += kotak(n, maju, true);
      o += `<path d="M198 ${g.Y(BATAS)}h150" stroke="${JINGGA}" stroke-width="2.5" stroke-dasharray="7 5"/><text x="348" y="${g.Y(BATAS) - 7}" font-size="13" font-weight="700" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" paint-order="stroke" text-anchor="end">batas pecah</text>`;
      atas.innerHTML = o; isiAngka(satuan(v(), 'm/s'), satuan(M * v(), 'N s', 2), satuan(ALAS[n][1], 'ms'), akhir ? satuan(gaya(n), 'N') : '…');
      const luas = Object.keys(bekas).length > 1 ? ' Luas semua kotaknya sama.' : '', kata = akhir === 'pecah' && maju === 1 ? `<b>Pecah.</b> Telur berhenti terlalu cepat, jadi gayanya besar.${luas}` : akhir === 'utuh' ? `<b>Utuh!</b> Berhentinya lebih lama, jadi gayanya kecil.${luas}` : maju ? 'Diperlambat: telur sedang berhenti.' : 'Pilih alas dan ketinggiannya, lalu jatuhkan.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); ulang();
  });
  misi('telur', {utuh: k => k.utuh && k.h === 1.8, batas: k => k.utuh && k.n === 1 && k.h === 1.25, tiga: k => k.banyak === 3});

  /* ---------- 15. astronaut melempar tas supaya terdorong ke pintu stasiun ---------- */
  buat('astronaut', isi => {
    const MA = 80, JARAK = 12, PM = 14, MULAI = 104, PINTU = MULAI + JARAK * PM, CEPAT = 8, NAPAS = 60, MASSA = [2, 5, 10]; let n = 0, w = 0, akhir = '', henti = () => {};
    const tandai = segmen(isi, 'Massa tas alat', MASSA.map(x => x + '\u00a0kg'), i => { n = i; ulang(); });
    const s = bidang(isi, 236, 'Astronaut di kiri dan pintu stasiun di kanan. Di bawahnya dua batang momentum. Hasilnya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const [, atas] = lapis(s, `<path d="M0 0H360V180H0Z" fill="#10172e"/>${Array.from({length: 46}, (_, i) => { const q = k => { const z = Math.sin((3 * i + k) * 12.9898 + 9.7) * 43758.5453; return z - Math.floor(z); }; return `<circle cx="${(q(0) * 360).toFixed(1)}" cy="${(q(1) * 176).toFixed(1)}" r="${i % 3 ? .9 : 1.5}" fill="#fff" opacity="${(.4 + q(2) * .5).toFixed(2)}"/>`; }).join('')}<image href="${GAMBAR}pintu-stasiun.webp" x="${PINTU - 26}" y="5" width="120" height="170"/>`);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const u = geser(kot, 'Kecepatan lempar', [1, 8, 1, 2], q => satuan(q, 'm/s'), ulang);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Lempar ke kiri</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Kecepatan astronaut (m/s)', 'Waktu sampai ke pintu (s)']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const V = () => MASSA[n] * u.v / MA, lama = () => JARAK / V(), pas = v => tulis(v, [0, 1, 2, 3, 4].find(d => Math.abs(v * 10 ** d - Math.round(v * 10 ** d)) < 1e-6));   // ditulis tepat, tanpa nol di belakang
    function ulang(){ henti(); w = 0; akhir = ''; gambar(); }
    baris.firstChild.onclick = () => { ulang(); const t = Math.min(NAPAS, lama()); henti = gerakkan(t / CEPAT, q => { w = Math.max(.001, q * CEPAT); gambar(); }, () => { w = t; akhir = lama() <= NAPAS + 1e-9 ? 'sampai' : 'habis'; gambar(); lapor(isi, {m: MASSA[n], v: V(), sampai: akhir === 'sampai'}); }); };
    function gambar(){
      const x = MULAI + V() * w * PM, tx = MULAI - 34 - u.v * w * PM, p = MASSA[n] * u.v, L = p / 80 * 120; let o = '';
      o += `<text x="12" y="22" font-size="13" font-weight="700" fill="#fff" stroke="#10172e" stroke-width="5" paint-order="stroke">oksigen ${Math.max(0, Math.ceil(NAPAS - w - 1e-9))}\u00a0s</text><rect x="12" y="30" width="110" height="8" rx="4" fill="#fff" opacity=".25"/><rect x="12" y="30" width="${(110 * Math.max(0, 1 - w / NAPAS)).toFixed(1)}" height="8" rx="4" fill="${w > 45 ? '#ff8a3d' : '#7dd3fc'}"/>`;
      if(tx > -20) o += `<image href="${GAMBAR}tas-alat.webp" x="${(tx - 14).toFixed(1)}" y="72" width="28" height="24"/>`; o += `<image href="${GAMBAR}astronaut-apung.webp" x="${(x - 35).toFixed(1)}" y="56" width="70" height="70" opacity="${akhir === 'sampai' ? .35 : 1}"/>`;
      if(w && akhir !== 'sampai') o += panahTepi(x + 26, 91, x + 26 + 14 + V() * 34, 91, HIJAU, 4.5); if(w && tx > 50) o += panahTepi(tx - 16, 84, tx - 30 - u.v * 3, 84, HIJAU, 4.5); if(!w) o += `<path d="M${MULAI} 150H${PINTU}M${MULAI} 145v10M${PINTU} 145v10" stroke="#fff" stroke-width="1.6"/><text x="${(MULAI + PINTU) / 2}" y="167" font-size="13" font-weight="700" fill="#fff" stroke="#10172e" stroke-width="5" paint-order="stroke" text-anchor="middle">12\u00a0m</text>`;
      o += `<path d="M180 188v26" stroke="var(--muted)" stroke-width="1.6"/>`; if(w) o += `<rect x="${(179 - L).toFixed(1)}" y="193" width="${L.toFixed(1)}" height="16" fill="${JINGGA}"/><rect x="181" y="193" width="${L.toFixed(1)}" height="16" fill="${BIRU}"/>`;
      o += teks(172, 230, w ? `tas: −${p}` : 'momentum tas', 'text-anchor="end"') + teks(188, 230, w ? `astronaut: +${p}` : 'momentum astronaut'); atas.innerHTML = o;
      isiAngka(w ? pas(V()) : '…', w ? tulis(lama(), lama() % 1 ? 1 : 0) : '…');
      const hit = `<b>${rapat(`${MASSA[n]} × ${u.v} = ${MA} × ${pas(V())}`)}</b>`, kata = akhir === 'sampai' ? `<b>Sampai!</b> Momentum keduanya sama besar dan berlawanan arah: ${hit}.` : akhir === 'habis' ? `<b>Oksigennya habis</b> sebelum sampai. Astronaut terlalu pelan: ${hit}.` : w ? 'Tas bergerak ke kiri, astronaut terdorong ke kanan. Waktunya dipercepat 8 kali.' : 'Pilih tas dan kecepatannya, lalu lempar.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); gambar();
  });
  misi('astronaut', {pulang: k => k.sampai, setengah: k => k.sampai && Math.abs(k.v - .5) < 1e-9, ringan: k => k.sampai && k.m === 2});

  /* ---------- 16. dua kereta: momentum selalu kekal, energi kinetik belum tentu ---------- */
  buat('tumbukan', isi => {
    const U = 6, S = 80, LEBAR = 82, Y = 76, PM = 14, A0 = 6, B0 = 152, TEPI = 360 - S - 4; let xa = 0, xb = 0, tabrak = false, akhir = false, henti = () => {};
    const s = bidang(isi, 250, 'Kereta merah A dan kereta biru B di atas rel, lalu batang momentum dan energi kinetik sebelum dan sesudah tumbukan. Angkanya ada di bawah gambar.');
    const [dasar, atas] = lapis(s, `<path d="M0 ${Y}H360V${Y + 7}H0Z" fill="var(--muted)" opacity=".45"/>${['merah', 'biru'].map(w => `<image class="${w}" href="${GAMBAR}kereta-${w}.webp" y="${Y - 27}" width="${S}" height="28"/>`).join('')}`), ka = dasar.querySelector('.merah'), kb = dasar.querySelector('.biru');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const a = geser(kot, 'Massa A', [1, 4, 1, 2], q => satuan(q, 'kg'), awal), b = geser(kot, 'Massa B', [1, 4, 1, 1], q => satuan(q, 'kg'), awal), e = geser(kot, 'Koefisien restitusi e', [0, 1, .1, .5], q => tulis(q, q % 1 ? 1 : 0), awal);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Tabrakkan</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Kecepatan A sesudahnya', 'Kecepatan B sesudahnya']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const sesudah = () => { const M = a.v + b.v; return [bulat((a.v - e.v * b.v) * U / M), bulat((1 + e.v) * a.v * U / M)]; };
    function awal(){ henti(); xa = A0; xb = B0; tabrak = akhir = false; gambar(); }
    baris.firstChild.onclick = () => {
      awal(); const [va, vb] = sesudah(), KENA = B0 - LEBAR, T = (KENA - A0) / (U * PM), sisa = Math.min(1.8, (TEPI - B0) / (vb * PM), va < 0 ? (KENA - 4) / (-va * PM) : 9);   // berhenti sebelum ada yang keluar dari gambar
      henti = gerakkan(T + sisa, t => { tabrak = t >= T; const q = Math.max(0, t - T); xa = A0 + U * PM * Math.min(t, T) + va * PM * q; xb = B0 + vb * PM * q; gambar(); }, () => { tabrak = akhir = true; gambar(); lapor(isi, {va, vb, e: e.v, hilang: hilang()}); });
    };
    const hilang = () => { const [va, vb] = sesudah(); return bulat(1 - (a.v * va * va + b.v * vb * vb) / (a.v * U * U)); };
    function gambar(){
      const [va, vb] = sesudah(), p0 = a.v * U, E0 = a.v * U * U / 2, X0 = 62, pp = 9.4, pe = 3.5, bulat1 = q => tulis(q, bulat(q) % 1 ? 1 : 0); let o = ''; ka.setAttribute('x', xa.toFixed(1)); kb.setAttribute('x', xb.toFixed(1));
      const beban = (x, m, w) => Array.from({length: m}, (_, i) => `<rect x="${(x + 13 + 14 * i).toFixed(1)}" y="${Y - 36.5}" width="12" height="15" rx="2" fill="#66708a" stroke="var(--surface)" stroke-width="1.5"/>`).join('') + `<text x="${(x + 40).toFixed(1)}" y="${Y - 9.5}" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">${w}</text>`;
      o += beban(xa, a.v, 'A') + beban(xb, b.v, 'B'); const panah = (x, v) => { const L = Math.sign(v) * (10 + Math.abs(v) * 7) / 2; return Math.abs(v) < .05 ? '' : panahTepi(x + 40 - L, Y - 50, x + 40 + L, Y - 50, HIJAU, 5); }; o += panah(xa, tabrak ? va : U) + (tabrak ? panah(xb, vb) : '');
      const batang = (x, w, y, warna) => Math.abs(w) < .3 ? '' : `<rect x="${Math.min(x, x + w).toFixed(1)}" y="${y}" width="${Math.abs(w).toFixed(1)}" height="13" fill="${warna}"/>`, M = 'var(--w-tabrak-a, #d9534a)', B = 'var(--w-tabrak-b, #2f62d9)', angkaTepi = (x, y, t) => `<text x="${x.toFixed(1)}" y="${y}" font-size="13" font-weight="700" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" paint-order="stroke">${t}</text>`;
      o += teks(6, 118, 'Momentum (kg m/s)', tebal) + teks(6, 137, 'sebelum') + teks(6, 155, 'sesudah') + teks(6, 192, 'Energi kinetik (J)', tebal) + teks(6, 211, 'sebelum') + teks(6, 229, 'sesudah'); o += `<path d="M${X0} 124v36M${X0} 198v36" stroke="var(--muted)" stroke-width="1.4"/>`;
      o += batang(X0, p0 * pp, 126, M) + angkaTepi(X0 + p0 * pp + 6, 137, p0) + batang(X0, E0 * pe, 200, M) + angkaTepi(X0 + E0 * pe + 6, 211, bulat1(E0));
      if(tabrak){ const pa = a.v * va, pb = b.v * vb, Ea = pa * va / 2, Eb = pb * vb / 2; o += pa >= 0 ? batang(X0, pa * pp, 144, M) + batang(X0 + pa * pp, pb * pp, 144, B) : batang(X0, pb * pp, 144, B) + `<rect x="${(X0 + p0 * pp).toFixed(1)}" y="150" width="${(-pa * pp).toFixed(1)}" height="8" fill="${M}" stroke="var(--surface)" stroke-width="1.5"/>`;
        o += angkaTepi(X0 + Math.max(p0, pb) * pp + 6, 155, pa < 0 ? `${bulat1(pb)} − ${bulat1(-pa)} = ${p0}` : p0) + batang(X0, Ea * pe, 218, M) + batang(X0 + Ea * pe, Eb * pe, 218, B); if(E0 - Ea - Eb > .05) o += `<rect x="${(X0 + (Ea + Eb) * pe).toFixed(1)}" y="218" width="${((E0 - Ea - Eb) * pe).toFixed(1)}" height="13" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="4 3"/>`; o += angkaTepi(X0 + E0 * pe + 6, 229, bulat1(Ea + Eb)); }
      atas.innerHTML = o; const arah = q => Math.abs(q) < .005 ? '0\u00a0m/s' : `${satuan(Math.abs(q), 'm/s', bulat(q * 10) % 1 ? 2 : bulat(q) % 1 ? 1 : 0)} ke\u00a0${q > 0 ? 'kanan' : 'kiri'}`; isiAngka(tabrak ? arah(va) : '…', tabrak ? arah(vb) : '…');
      const jenis = e.v === 1 ? '<b>Lenting sempurna.</b> Energi kinetiknya juga tetap.' : e.v ? `<b>Lenting sebagian.</b> Energi kinetik berkurang ${bulat1(E0 * hilang())}\u00a0J.` : `<b>Tidak lenting.</b> Keduanya menempel, energi kinetik berkurang ${bulat1(E0 * hilang())}\u00a0J.`, kata = akhir ? `${jenis} Momentum totalnya tetap ${p0}.` : tabrak ? 'Bandingkan panjang batang sebelum dan sesudahnya.' : 'A melaju 6\u00a0m/s ke arah B yang diam. Tebak dulu hasilnya, lalu tabrakkan.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    awal();
  });
  misi('tumbukan', {tukar: k => k.e === 1 && Math.abs(k.va) < 1e-6, balik: k => k.va < -1e-6, separuh: k => Math.abs(k.hilang - .5) < 1e-6});

  /* ---------- 17. tabrakan di simpang empat: momentum dijumlahkan sebagai vektor ---------- */
  buat('simpang', isi => {
    const CX = 150, CY = 135, MA = 1000, MB = [1000, 2000, 3000], PM = 4; let n = 0, w = -1, akhir = false, henti = () => {};
    const tandai = segmen(isi, 'Massa mobil B', MB.map(x => tulis(x) + '\u00a0kg'), i => { n = i; ulang(); });
    const s = bidang(isi, 270, 'Simpang empat dilihat dari atas. Mobil merah A datang dari barat, mobil biru B dari selatan. Hasil tabrakannya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const [, atas] = lapis(s, `<image href="${GAMBAR}simpang-atas.webp" width="360" height="270"/>`);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const a = geser(kot, 'Kecepatan A (ke timur)', [2, 20, 2, 10], q => satuan(q, 'm/s'), ulang), b = geser(kot, 'Kecepatan B (ke utara)', [2, 20, 2, 10], q => satuan(q, 'm/s'), ulang);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Kecepatan bersama', 'Sudut dari arah timur']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const hitung = () => { const px = MA * a.v, py = MB[n] * b.v, p = Math.hypot(px, py); return {px, py, p, v: bulat(p / (MA + MB[n])), q: Math.atan2(py, px)}; };
    function ulang(){ henti(); w = -1; akhir = false; gambar(); }
    baris.firstChild.onclick = () => { ulang(); const k = hitung(), geserN = 1.6; henti = gerakkan(1 + geserN, t => { w = t - 1; gambar(); }, () => { w = geserN; akhir = true; gambar(); lapor(isi, {...k, va: a.v, vb: b.v}); }); };
    function gambar(){
      const k = hitung(), G = 1.6, c = Math.cos(k.q), d = Math.sin(k.q), skala = 44 / 22; let o = ''; const mobil = (nama, x, y, q) => `<image href="${GAMBAR}${nama}.webp" x="-22" y="-12" width="44" height="24" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${q.toFixed(1)})"/>`;
      const panahLaju = (x, y, ux, uy, v) => panahTepi(x + ux * 24, y - uy * 24, x + ux * (36 + v * 2.2), y - uy * (36 + v * 2.2), HIJAU, 5);
      if(w <= 0){ const t = w; o += mobil('mobil-atas', CX - 14 + a.v * PM * t * 1.35, CY, 0) + mobil('mobil-biru-atas', CX, CY + 14 - b.v * PM * t * 1.35, -90); o += panahLaju(CX - 14 + a.v * PM * t * 1.35, CY, 1, 0, a.v) + panahLaju(CX, CY + 14 - b.v * PM * t * 1.35, 0, 1, b.v); }
      else { const L = Math.min(104, k.v * 6.6), t = Math.min(1, w / G), j = L * (1 - (1 - t) ** 2), x = CX + j * c, y = CY - j * d; o += `<path d="M${CX} ${CY}L${x.toFixed(1)} ${y.toFixed(1)}" stroke="#23262f" stroke-width="9" stroke-dasharray="3 4" opacity=".55"/><path d="M${CX} ${CY}h64" stroke="#fff" stroke-width="2" stroke-dasharray="5 4"/>`; o += mobil('mobil-biru-atas', x + 6 * c + 5, y - 6 * d + 9, -90 + 38 * t) + mobil('mobil-atas', x - 7 * c - 7, y + 7 * d - 5, -34 * t); }
      if(akhir){ const f = 68 / Math.max(k.px, k.py), x0 = 258, y0 = 234, x1 = x0 + k.px * f, y1 = y0 - k.py * f; o += `<rect x="246" y="150" width="110" height="116" rx="10" fill="var(--surface)" opacity=".95"/>`; const garis = Alat.panah; o += garis(x0, y0 + 7, x1, y0 + 7, BIRU, 3.5) + garis(x1 + 8, y0, x1 + 8, y1, JINGGA, 3.5) + garis(x0, y0, x1, y1, UNGU, 4) + teks((x0 + x1) / 2, y0 + 26, 'A', tebal + ' text-anchor="middle"') + teks(x1 + 17, (y0 + y1) / 2 + 5, 'B', tebal); }
      atas.innerHTML = o; const sudut = k.q * 180 / Math.PI; isiAngka(akhir ? satuan(k.v, 'm/s', bulat(k.v) % 1 ? bulat(k.v * 10) % 1 ? 2 : 1 : 0) : '…', akhir ? tulis(sudut, 0) + '°' : '…');
      const kata = akhir ? `Momentum A <b>${tulis(k.px)}</b> ke timur, momentum B <b>${tulis(k.py)}</b> ke utara. Resultannya <b>${tulis(k.p, 0)}</b>\u00a0kg\u00a0m/s, dibawa oleh ${tulis(MA + MB[n])}\u00a0kg.` : w > 0 ? 'Keduanya menempel dan meluncur bersama.' : 'Mobil A bermassa 1.000\u00a0kg. Atur kecepatannya, lalu jalankan.';
      if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); gambar();
  });
  misi('simpang', {serong: k => Math.abs(k.px - k.py) < 1e-6, sepuluh: k => Math.abs(k.v - 10) < 1e-6, utara: k => k.va > k.vb && k.py > k.px});
})();
