/* Alat bab Kesetimbangan Kimia. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_kesetimbangan.py.
   Warna: biru pereaksi dan laju maju, jingga produk dan laju balik, ungu K, hijau Q. Warna atom sama di semua bab Kimia 11. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, svg: unsur} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', KARAT = 'var(--w-h)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)';
  const r1 = v => +v.toFixed(1), jepit = (v, a, b) => Math.max(a, Math.min(b, v)), DIAM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // rumus kimia: "Fe(SCN)^2+" atau "N2O4" menjadi angka kecil di bawah dan muatan di atas, untuk HTML (rh) dan untuk teks SVG (rs)
  const pecah = t => t.replace(/([A-Za-z)\]])(\d+)/g, '$1_$2_').replace(/\^(\d*[+−])/g, '^$1^');
  const rh = t => pecah(t).replace(/_(\d+)_/g, '<sub style="line-height:0">$1</sub>').replace(/\^([^^]+)\^/g, '<sup style="line-height:0">$1</sup>'), rs = t => pecah(t).replace(/_(\d+)_/g, '<tspan dy="3.6" font-size=".74em">$1</tspan><tspan dy="-3.6">\u200b</tspan>').replace(/\^([^^]+)\^/g, '<tspan dy="-5.4" font-size=".74em">$1</tspan><tspan dy="5.4">\u200b</tspan>');
  // rumus, angka, dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×+−:<>≈·⇌→]) /g, '\u00a0$1\u00a0').replace(/(\d) (?=(?:°C|K|kPa|atm|bar|J|kJ|L|mL|m³|cm³|m|cm|kg|g|s|mol|M|kali|mmHg|detik|jam|hari|molekul|ribu)(?![\p{L}\d]))/gu, '$1\u00a0');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn, utama]) => { const b = el(`<button type="button" class="btn sm${utama ? ' primary' : ''}"${t === '↺' ? ' aria-label="Ulangi"' : ''}>${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  let nomor = 0; const id = () => 'setimbang' + ++nomor;

  /* ---------- atom dan molekul: [atom, x, y] dari pusatnya ---------- */
  const ATOM = {H: [4.6, '#f1f1ec'], C: [6.2, '#565d6d'], O: [6, '#dc3b2b'], N: [6.2, '#3c6be0'], S: [7.4, '#efc62f'], Cl: [7.2, '#3fae5a'], P: [7.4, '#f08a2e'], Br: [8, '#9a3d1e'], I: [9, '#8a55cf'], Cu: [8.6, '#d98a4a'], Fe: [7.8, '#c0672c'], Ca: [8.4, '#8fb5a6'], Ar: [6.4, '#7fd0d8']};
  const MOLEKUL = {H2: [['H', -3.4, 0], ['H', 3.4, 0]], N2: [['N', -4.2, 0], ['N', 4.2, 0]], O2: [['O', -4.2, 0], ['O', 4.2, 0]], I2: [['I', -6.4, 0], ['I', 6.4, 0]], HI: [['I', -2, 0], ['H', 8.2, 0]], NO: [['N', -4, 0], ['O', 4, 0]], NO2: [['O', -7.4, 3.6], ['O', 7.4, 3.6], ['N', 0, -1.8]], N2O4: [['O', -11.4, -6.6], ['O', -11.4, 6.6], ['O', 11.4, -6.6], ['O', 11.4, 6.6], ['N', -5, 0], ['N', 5, 0]],
    NH3: [['H', -6.2, 3.6], ['H', 6.2, 3.6], ['N', 0, -1], ['H', 0, 6.4]], H2O: [['H', -5.4, 3.8], ['H', 5.4, 3.8], ['O', 0, -1]], CO: [['C', -4, 0], ['O', 4, 0]], CO2: [['O', -9, 0], ['O', 9, 0], ['C', 0, 0]], SO2: [['O', -8, 4], ['O', 8, 4], ['S', 0, -1.6]], SO3: [['O', 0, -9.4], ['O', -8.2, 4.8], ['O', 8.2, 4.8], ['S', 0, 0]], SO4: [['O', -8.4, -4], ['O', 8.4, -4], ['S', 0, 0], ['O', 0, 9.2], ['O', 0, -3.4]], Ar: [['Ar', 0, 0]]};
  // satu kilau per bidang gambar, dipasang di <defs>; semua atom memakainya
  const kilau = k => `<radialGradient id="${k}" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".42" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></radialGradient>`;
  const atom = (k, a, x = 0, y = 0, s = 1) => { const [r, w] = ATOM[a], p = `cx="${r1(x)}" cy="${r1(y)}" r="${r1(r * s)}"`; return `<circle ${p} fill="${w}"/><circle ${p} fill="url(#${k})" stroke="rgba(20,24,40,.4)" stroke-width=".7"/>`; };
  const molekul = (k, n, x = 0, y = 0, s = 1, putar = 0, lain = '') => `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(putar)}) scale(${s})" ${lain}>${MOLEKUL[n].map(([a, u, v]) => atom(k, a, u, v)).join('')}</g>`;

  /* kartu yang dipilah satu per satu ke dalam 2 atau 3 kelompok; yang sudah benar pindah ke kotaknya, dan di akhir kotaknya memenuhi bidang */
  const pilahKartu = (isi, {label, kelompok, kartu, lukis, akhir}) => {
    const n = kelompok.length, L = (360 - 8 * (n - 1)) / n, kol = Math.floor((L - 4) / 56), baris = Math.ceil(Math.max(...kelompok.map((_, i) => kartu.filter(m => m.k === i).length)) / kol), T = 236 + 32 * baris, kunci = id(), s = bidang(isi, T, label), papan = unsur('g', {}, s), bak = unsur('g', {}, s);
    const semua = tombol(isi, ...kelompok.map((g, i) => [g, () => jawab(i)]), ['Berikutnya', () => { ke++; tampil(); }, 1], ['↺', () => { ke = 0; masuk = []; tampil(); }]), deret = semua.slice(0, n), [lanjut, lagi] = semua.slice(n), kata = kabar(isi); let ke = 0, masuk = [];
    const lukisBak = habis => { const y0 = habis ? .8 : 208; bak.innerHTML = kelompok.map((g, i) => { const x = i * (L + 8), M = masuk.filter(m => m.k === i), b = habis ? M.length : 0, h = habis ? (T - 34 - 5 * (b - 1)) / b : 28; return `<rect x="${r1(x + .8)}" y="${y0}" width="${r1(L - 1.6)}" height="${r1(T - y0 - .8)}" rx="10" fill="var(--line)" fill-opacity=".35" stroke="var(--line-2)" stroke-width="1.6"/>` + kecil(x + L / 2, y0 + 17, g, 'middle', 'var(--ink)') + M.map((m, j) => habis ? lukis(m, x + 6, 26 + j * (h + 5), L - 12, h, true) : lukis(m, x + (L - kol * 56 + 4) / 2 + (j % kol) * 56, 231 + Math.floor(j / kol) * 32, 52, 28, true)).join(''); }).join(''); };
    function tampil(){
      const m = kartu[ke], habis = !m; deret.forEach(b => b.classList.toggle('hidden', habis)); lanjut.classList.add('hidden'); lagi.classList.toggle('hidden', !habis);
      papan.innerHTML = habis ? '' : `<clipPath id="${kunci}"><rect width="360" height="200" rx="14"/></clipPath><g clip-path="url(#${kunci})">${lukis(m, 0, 0, 360, 200, false)}</g>`; lukisBak(habis); kata(habis ? akhir : m.tanya || '', habis ? 'ok' : '');
    }
    function jawab(i){ const m = kartu[ke]; if(!m || masuk.includes(m)) return; if(i !== m.k){ Alat.goyang(deret[i]); kata(m.salah, 'no'); return; } masuk.push(m); lukisBak(); kata(m.benar, 'ok'); deret.forEach(b => b.classList.add('hidden')); lanjut.classList.remove('hidden'); lanjut.textContent = ke < kartu.length - 1 ? 'Berikutnya' : 'Selesai'; lapor(isi, {benar: masuk.length}); }
    tampil();
  };
  // foto dengan judul di atas pita gelap; versi kecilnya tanpa judul
  const lukisFoto = (m, x, y, w, h, mini) => mini ? gambar(m.g, x, y, w, h, 'preserveAspectRatio="xMidYMid slice"') : gambar(m.g, x, y, w, h, 'preserveAspectRatio="xMidYMid slice"') + `<rect x="${x}" y="${y + h - 36}" width="${w}" height="36" fill="#0a0f2c" fill-opacity=".72"/><text x="${x + w / 2}" y="${y + h - 13}" font-size="16" font-weight="700" text-anchor="middle" fill="#fff">${m.n}</text>`;

  /* ---------- 1. terusi yang dipanaskan ---------- */
  buat('terusi', isi => {
    const s = bidang(isi, 236, 'Cawan berisi terusi di atas pelat pemanas. Di kanan, kaca pembesar memperlihatkan satu ion tembaga, satu ion sulfat, dan molekul air yang terikat'), k = kendali(isi), kl = id();
    const suhu = geser(k, 'Suhu pelat', [25, 250, 5, 25], v => v + ' °C', panaskan), [tetes] = tombol(isi, ['Teteskan air', tetesi], ['↺', ulang]), angka = hasil(isi, ['Massa (g)', 'Air per ' + rh('CuSO4')]), kata = kabar(isi);
    s.innerHTML = `<defs>${kilau(kl)}<clipPath id="${kl}l"><circle cx="280" cy="86" r="74"/></clipPath></defs>` + gambar('pelat', 4, 164, 184, 71.6) + '<g></g><g></g><g></g><g></g><g></g>'; const [cawan, uap, pipet, lup, tanda] = [...s.children].slice(2);
    const MASSA = {5: 1, 3: .856, 1: .711, 0: .639}, PUDAR = {5: 0, 3: .5, 1: .86, 0: 1}, TEMPAT = [[-23, -20], [23, -20], [-23, 14], [23, 14], [40, 42]], CX = 278, CY = 78; let air = 5, basah = false, henti = () => {}, jalan = false;
    cawan.innerHTML = gambar('cawan-biru', 31, 102, 130, 75) + gambar('cawan-putih', 31, 102, 130, 75, 'opacity="0"');
    // lup: ion Cu di tengah, sulfat di bawahnya, dan air di lima tempatnya; lepas = berapa molekul air sedang terbang, t = 0..1
    const lukisLup = (sisa, lepas = 0, t = 0, balik = false) => { const urut = [4, 3, 2, 1, 0], ada = TEMPAT.map((_, i) => urut.indexOf(i)); lup.innerHTML = `<path d="M150 128L216 116M146 122L222 58" stroke="${SAMAR}" stroke-width="1.4" stroke-dasharray="3 4"/><circle cx="280" cy="86" r="74" fill="${sisa + (balik ? 0 : lepas) > 2 ? '#dbe8ff' : '#f3f3ee'}"/><g clip-path="url(#${kl}l)">` + molekul(kl, 'SO4', CX - 14, CY + 44, 1.25) + TEMPAT.map(([x, y], i) => { const j = 4 - ada[i], pergi = j >= sisa && j < sisa + lepas; if(j >= sisa + lepas) return ''; const q = pergi ? balik ? 1 - t : t : 0; return molekul(kl, 'H2O', CX + x * (1 + q * 1.4), CY + y - 120 * q * q, 1.25, (i < 4 ? Math.atan2(-x, y + 3) * 180 / Math.PI : 90) + q * 160, q ? `opacity="${r1(10 * (1 - q * .5)) / 10}"` : ''); }).join('') + atom(kl, 'Cu', CX, CY - 3, 1.35) + '</g><circle cx="280" cy="86" r="74" fill="none" stroke="var(--line-2)" stroke-width="4"/>' + kecil(280, 180, rs('Cu^2+, SO4^2−, dan air')); };
    const lukis = () => { cawan.children[1].setAttribute('opacity', PUDAR[air]); tanda.innerHTML = `<text x="70.6" y="211.4" font-size="15" font-weight="700" text-anchor="middle" fill="#8df0a8">${suhu.v} °C</text>`; angka(tulis(MASSA[air], 2), String(air)); tetes.disabled = air === 5 || jalan; };
    const KATA = {5: `Terusi yang biru. Setiap satuan ${rh('CuSO4')} mengikat 5 molekul air.`, 3: 'Dua molekul air lepas. Birunya mulai pudar.', 1: 'Tinggal satu molekul air. Kristalnya hampir putih.', 0: 'Semua airnya sudah lepas. Yang tersisa serbuk putih.'};
    const cerita = () => { if(air < 5 && suhu.v <= 40) kata(air ? 'Sudah dingin, tetapi warnanya tidak kembali. Airnya sudah pergi.' : 'Sudah dingin, tetapi <b>tetap putih</b>. Yang hilang airnya, bukan hanya panasnya.', 'no'); else kata(basah && air === 5 ? 'Biru lagi! Airnya terikat kembali, dan cawannya <b>menjadi hangat</b>.' : KATA[air], basah && air === 5 ? 'ok' : ''); lapor(isi, {air, T: suhu.v, basah}); };
    function panaskan(){ if(jalan) return; const T = suhu.v, baru = Math.min(air, T >= 200 ? 0 : T >= 109 ? 1 : T >= 63 ? 3 : 5), lepas = air - baru; if(!lepas){ lukis(); cerita(); return; } basah = false; const lama = air; air = baru; henti(); lukis(); cerita();
      henti = gerakkan(1.3, t => { const q = t / 1.3; lukisLup(baru, lepas, q); cawan.children[1].setAttribute('opacity', PUDAR[lama] + (PUDAR[baru] - PUDAR[lama]) * q); uap.innerHTML = q < 1 ? [...Array(6)].map((_, i) => { const f = q * 1.5 - [.1, .42, 0, .3, .2, .48][i]; return f > 0 && f < 1 ? `<g opacity="${r1(10 * (1 - f)) / 10}">${molekul(kl, 'H2O', 60 + 14 * i + 6 * Math.sin(5 * f + i), 112 - 90 * f, .9, 90 * f + 40 * i)}</g>` : ''; }).join('') : ''; }, () => { uap.innerHTML = ''; lukisLup(air); }); }
    function tetesi(){ if(jalan || air === 5) return; if(suhu.v > 60){ kata('Pelatnya masih panas, jadi airnya langsung menguap lagi. Dinginkan dulu.', 'no'); return; } henti(); uap.innerHTML = ''; jalan = true; const lama = air, tambah = 5 - air; lukis();
      henti = gerakkan(2.2, t => { const a = jepit(t / .4, 0, 1), f = jepit((t - .5) / .45, 0, 1), q = jepit((t - .95) / .8, 0, 1); pipet.innerHTML = t < 1.8 ? gambar('pipet', 84, -34 + 24 * a - 40 * jepit((t - 1.4) / .4, 0, 1), 24, 96, `opacity="${t > 1.4 ? r1(10 * (1.8 - t) / .4) / 10 : 1}"`) + (f > 0 && f < 1 ? `<path d="M96 ${r1(66 + 60 * f * f)}q-5 8 0 12q5 -4 0 -12Z" fill="#4da6e8"/>` : '') : ''; lukisLup(lama, tambah, q, true); cawan.children[1].setAttribute('opacity', PUDAR[lama] * (1 - q)); if(t > 1.8) uap.innerHTML = hangat((t - 1.8) / .4); }, () => { jalan = false; air = 5; basah = true; lukis(); lukisLup(5); pipet.innerHTML = ''; uap.innerHTML = hangat(1); cerita(); }); }
    const hangat = q => `<g opacity="${r1(10 * q) / 10}">` + [66, 96, 126].map(x => `<path d="M${x} 100q-6 -7 0 -14t0 -14" fill="none" stroke="${KARAT}" stroke-width="3.4" stroke-linecap="round"/>`).join('') + kecil(96, 62, 'panas keluar', 'middle', KARAT) + '</g>';
    function ulang(){ henti(); jalan = false; air = 5; basah = false; suhu.v = 25; uap.innerHTML = pipet.innerHTML = ''; lukis(); lukisLup(5); cerita(); }
    ulang();
  });
  misi('terusi', {putih: k => k.air === 0, dingin: k => k.air === 0 && k.T <= 40, biru: k => k.basah && k.air === 5});

  /* ---------- 1b. enam peristiwa: bisa berbalik atau tidak ---------- */
  buat('pilah-balik', isi => pilahKartu(isi, {label: 'Foto peristiwa di atas, dan dua kotak di bawah: bisa berbalik dan tidak bisa', kelompok: ['Bisa berbalik', 'Tidak bisa'], lukis: lukisFoto, akhir: 'Baterai, gel silika, dan darah setiap hari bolak-balik. Tiga lainnya hanya sekali jalan.', kartu: [
    {g: 'kertas', n: 'Kertas terbakar', k: 1, tanya: 'Bisakah hasilnya diubah menjadi bahan semula?', benar: 'Ya, ini sekali jalan. Abu dan asap tidak bisa dijadikan kertas lagi.', salah: 'Bayangkan abu dan asapnya. Bisakah dijadikan kertas lagi?'},
    {g: 'ponsel', n: 'Baterai ponsel diisi ulang', k: 0, tanya: 'Saat dipakai, bahan di dalam baterai bereaksi. Saat diisi?', benar: 'Benar. Listrik dari pengisi daya membalik reaksinya, jadi bahannya kembali seperti semula.', salah: 'Baterai ini sudah diisi ratusan kali, dan bahannya masih bisa dipakai lagi.'},
    {g: 'telur', n: 'Telur dimasak', k: 1, tanya: 'Kalau telurnya didinginkan?', benar: 'Benar. Protein telur berubah bentuk dan saling mengunci. Didinginkan pun tetap matang.', salah: 'Pernahkah telur matang menjadi mentah lagi setelah dingin?'},
    {g: 'silika', n: 'Gel silika menyerap uap air', k: 0, tanya: 'Butirnya biru saat kering dan merah muda saat lembap.', benar: 'Benar. Dipanaskan di oven, airnya lepas dan butirnya biru lagi.', salah: 'Ingat terusi tadi. Apa yang terjadi kalau airnya diusir dengan panas?'},
    {g: 'darah', n: 'Darah mengikat oksigen', k: 0, tanya: 'Hemoglobin mengikat oksigen di paru-paru. Di otot?', benar: 'Benar. Diikat di paru-paru, dilepas di otot, lalu diikat lagi, sepanjang hidupmu.', salah: 'Kalau oksigennya tidak pernah lepas lagi, ototmu tidak kebagian.'},
    {g: 'kembang', n: 'Kembang api meledak', k: 1, tanya: 'Serbuknya menyala, lalu …', benar: 'Benar. Serbuknya sudah berubah menjadi asap dan abu.', salah: 'Bisakah asap di langit dikumpulkan menjadi kembang api baru?'}]}));
  misi('pilah-balik', {semua: k => k.benar === 6});

  /* ---------- molekul yang melayang di dalam kotak ----------
     Tiap molekul: {j: jenis, x, y, vx, vy, q: putaran, w: laju putar}. langkah(dt) dipanggil di setiap gambar baru, jadi alatnya bisa mengatur reaksinya.
     Berjalan hanya selama alatnya terlihat di layar. */
  const kawanan = (svg, wadah, k, {kotak, skala = .62, laju = 24, benih = 7, langkah = () => {}}) => {
    let a = benih, jalan = false, lalu = 0; const M = [], K = {kotak, laju}, acak = () => (a = (a * 16807) % 2147483647) / 2147483647;
    const lukis = m => { m.isi.innerHTML = MOLEKUL[m.j].map(([b, u, v]) => atom(k, b, u, v)).join(''); m.r = Math.max(...MOLEKUL[m.j].map(([b, u, v]) => Math.hypot(u, v) + ATOM[b][0])) * skala; }, taruh = m => m.e.setAttribute('transform', `translate(${r1(m.x)} ${r1(m.y)})`), putar = m => m.isi.setAttribute('transform', `rotate(${r1(m.q)}) scale(${skala})`);
    const tambah = (j, x, y, lain = {}) => { const [x0, y0, x1, y1] = K.kotak, s = 2 * Math.PI * acak(), v = .6 + .8 * acak(), m = {j, x: x ?? x0 + 12 + (x1 - x0 - 24) * acak(), y: y ?? y0 + 12 + (y1 - y0 - 24) * acak(), vx: v * Math.cos(s), vy: v * Math.sin(s), q: 360 * acak(), w: 80 * (acak() - .5), ...lain}; m.e = unsur('g', {}, wadah); m.isi = unsur('g', {}, m.e); lukis(m); taruh(m); putar(m); M.push(m); return m; };
    const buang = m => { m.e.remove(); const i = M.indexOf(m); if(i >= 0) M.splice(i, 1); }, ganti = (m, j) => { m.j = j; lukis(m); putar(m); }, kosongkan = () => { while(M.length) buang(M[0]); };
    // titik awal yang tersebar rata, supaya tidak menumpuk
    const sebar = (jenis) => { kosongkan(); const [x0, y0, x1, y1] = K.kotak, n = jenis.length, kol = Math.max(1, Math.round(Math.sqrt(n * (x1 - x0) / (y1 - y0)))), brs = Math.ceil(n / kol), urut = [...jenis.keys()].sort((p, q) => (p * 7919 + 13) % 101 - (q * 7919 + 13) % 101); urut.forEach((p, i) => { const c = i % kol, b = Math.floor(i / kol), isi = b === brs - 1 ? n - kol * (brs - 1) : kol; tambah(jenis[p], x0 + (x1 - x0) * (c + .5) / isi + 4 * (acak() - .5), y0 + (y1 - y0) * (b + .5) / brs + 4 * (acak() - .5)); }); };
    function detak(w){
      if(!jalan) return; const dt = Math.min(.05, (w - lalu) / 1000 || 0); lalu = w; langkah(dt); const [x0, y0, x1, y1] = K.kotak;
      for(const m of M){ if(!m.kejar){ m.x += m.vx * K.laju * dt; m.y += m.vy * K.laju * dt; m.q += m.w * dt; if(m.x < x0 + m.r){ m.x = x0 + m.r; m.vx = Math.abs(m.vx); } if(m.x > x1 - m.r){ m.x = x1 - m.r; m.vx = -Math.abs(m.vx); } if(m.y < y0 + m.r){ m.y = y0 + m.r; m.vy = Math.abs(m.vy); } if(m.y > y1 - m.r){ m.y = y1 - m.r; m.vy = -Math.abs(m.vy); } } }
      for(let i = 0; i < M.length; i++) for(let j = 0; j < i; j++){ const p = M[i], q = M[j]; if(p.kejar || q.kejar) continue; const dx = p.x - q.x, dy = p.y - q.y, L = Math.hypot(dx, dy) || 1, rapatnya = (p.r + q.r) * .92 - L; if(rapatnya > 0){ const u = dx / L, v = dy / L, d = rapatnya * Math.min(.5, 9 * dt); p.x += u * d; p.y += v * d; q.x -= u * d; q.y -= v * d; const a = (p.vx - q.vx) * u + (p.vy - q.vy) * v; if(a < 0){ p.vx -= a * u; p.vy -= a * v; q.vx += a * u; q.vy += a * v; } } }
      for(const m of M){ if(!m.kejar){ m.x = jepit(m.x, x0 + m.r, x1 - m.r); m.y = jepit(m.y, y0 + m.r, y1 - m.r); const v = Math.hypot(m.vx, m.vy); if(v < .55 || v > 1.5){ const f = v < .05 ? 0 : (v < .55 ? .55 : 1.5) / v; m.vx = f ? m.vx * f : .55; m.vy *= f || 1; } } taruh(m); putar(m); }
      requestAnimationFrame(detak);
    }
    if(!DIAM) new IntersectionObserver(e => { const ya = e[0].isIntersecting; if(ya && !jalan){ jalan = true; lalu = performance.now(); requestAnimationFrame(detak); } else if(!ya) jalan = false; }).observe(svg);
    return {M, K, acak, tambah, buang, ganti, kosongkan, sebar, segarkan: () => M.forEach(taruh)};
  };
  // lingkaran kecil yang mengembang lalu hilang, tanda satu reaksi baru terjadi
  const kilat = (g, x, y, w) => { const c = unsur('circle', {cx: r1(x), cy: r1(y), r: 14, fill: 'none', stroke: w, 'stroke-width': 3}, g); if(DIAM){ c.remove(); return; } c.style.transformOrigin = `${r1(x)}px ${r1(y)}px`; c.animate([{opacity: .95, transform: 'scale(.5)'}, {opacity: 0, transform: 'scale(1.7)'}], {duration: 650}).onfinish = () => c.remove(); };
  /* sumbu grafik kecil di kotak (x0, y0)-(x1, y1), y0 di bawah; ty: angka di sumbu tegak [nilai, tulisan] */
  const sumbu = ({x0, y0, x1, y1, fy, ty = [], nx = 'waktu'}) => ty.map(([v, t]) => `<path d="M${x0 - 4} ${r1(fy(v))}H${x1 - 4}" stroke="var(--line-2)" stroke-width="1"/>` + kecil(x0 - 7, fy(v) + 4.5, t, 'end')).join('') + `<path d="M${x0} ${y1}V${y0}H${x1}" fill="none" stroke="var(--ink)" stroke-width="1.6"/><path d="M${x0 - 3.5} ${y1 + 5}L${x0} ${y1 - 2}L${x0 + 3.5} ${y1 + 5}ZM${x1 - 5} ${y0 - 3.5}L${x1 + 2} ${y0}L${x1 - 5} ${y0 + 3.5}Z" fill="var(--ink)"/>` + (nx ? kecil(x1, y0 + 16, nx, 'end') : '');
  const jejak = (P, w, lain = '') => P.length > 1 ? `<path d="M${P.map(([x, y]) => r1(x) + ' ' + r1(y)).join('L')}" fill="none" stroke="${w}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" ${lain}/>` : '';
  const rentang = (a, b, n) => Array.from({length: n + 1}, (_, i) => a + (b - a) * i / n);
  const kata2 = (t, w) => `<tspan style="fill:${w}">${t}</tspan>`;

  /* ---------- 2. N₂O₄ dan NO₂ sampai setimbang: 40 satuan NO₂ di satu wadah tertutup ----------
     laju maju k1·n(N₂O₄), laju balik k2·n(NO₂)²; setimbang di 12 N₂O₄ dan 16 NO₂, dari mana pun mulainya */
  buat('dinamis', isi => {
    const K1 = .114, K2 = K1 * 12 / 256, LAMA = 24, mulai = segmen(isi, 'Isi wadah mula-mula', [rs('N2O4'), rs('NO2')].map((_, i) => 'Mulai dari ' + rh(i ? 'NO2' : 'N2O4')), i => atur(i));
    const s = bidang(isi, 240, 'Kiri: wadah tertutup berisi molekul N₂O₄ dan NO₂ yang terus berubah satu menjadi yang lain. Kanan: grafik jumlah molekul dan grafik laju reaksi terhadap waktu'), kl = id();
    const [tandai] = tombol(isi, ['Tandai satu molekul', () => { if(tanda) lepasTanda(); else pasangTanda(); }], ['↺', () => atur(mode)]), angka = hasil(isi, ['Molekul ' + rh('N2O4'), 'Molekul ' + rh('NO2')]), kata = kabar(isi);
    s.innerHTML = `<defs>${kilau(kl)}</defs><rect x="3" y="3" width="166" height="234" rx="14" fill="var(--surface)" stroke="var(--line-2)" stroke-width="2.4"/><rect x="4.5" y="4.5" width="163" height="231" rx="12.6" fill="#a5551c" fill-opacity="0"/><g></g><g></g><g></g><g></g>`; const [, , warnaGas, kilatan, wadah, cincin, grafik] = s.children;
    s.style.marginTop = '12px'; let mode = 0, n = 20, t = 0, G = [], hutang = [0, 0], tanda = null, ganti = 0, sejak = 0, akhir = '', pasangan = [], mantap = false;
    const W = kawanan(s, wadah, kl, {kotak: [6, 6, 166, 234], skala: .66, langkah}), jumlah = () => [W.M.filter(m => m.j === 'N2O4').length, W.M.filter(m => m.j === 'NO2').length];
    const bertanda = m => tanda && m.id === tanda;
    function pasangTanda(){ const m = W.M.filter(m => m.j === 'NO2')[0] || W.M[0]; W.M.forEach((x, i) => { x.id = i + 1; }); tanda = m.id; ganti = 0; sejak = 0; tandai.textContent = 'Lepas tandanya'; cerita(); }
    function lepasTanda(){ tanda = null; cincin.innerHTML = ''; tandai.textContent = 'Tandai satu molekul'; cerita(); }
    const berganti = () => { ganti++; sejak = 0; cerita(); };
    // satu N₂O₄ pecah menjadi dua NO₂; molekul bertanda didahulukan kalau sudah lama tidak berganti
    function pecahkan(){ const A = W.M.filter(m => m.j === 'N2O4'); if(!A.length) return; const m = (sejak > 2.5 && A.find(bertanda)) || A[Math.floor(W.acak() * A.length)], q = m.q * Math.PI / 180, c = Math.cos(q), d = Math.sin(q); kilat(kilatan, m.x, m.y, D);
      const b = W.tambah('NO2', m.x + 7 * c, m.y + 7 * d, {vx: c, vy: d, q: m.q + 90}); W.ganti(m, 'NO2'); m.x -= 7 * c; m.y -= 7 * d; m.vx = -c; m.vy = -d; b.id = 0; if(bertanda(m)) berganti(); }
    // dua NO₂ yang paling dekat saling mendekat, lalu menjadi satu N₂O₄
    function jodohkan(){ const A = W.M.filter(m => m.j === 'NO2' && !m.kejar); if(A.length < 2) return; let p = null, dekat = 1e9; const C = sejak > 2.5 ? A.filter(bertanda) : []; for(const u of C.length ? C : A) for(const v of A) if(u !== v){ const j = Math.hypot(u.x - v.x, u.y - v.y); if(j < dekat){ dekat = j; p = [u, v]; } } p.forEach(m => { m.kejar = true; }); pasangan.push({p, t: 0, dari: p.map(m => [m.x, m.y, m.q]), ke: [(p[0].x + p[1].x) / 2, (p[0].y + p[1].y) / 2]}); }
    function langkah(dt){
      t += dt; sejak += dt; const r = [K1 * n, K2 * (40 - 2 * n) ** 2]; n += (r[1] - r[0]) * dt; hutang[0] += r[0] * dt; hutang[1] += r[1] * dt;
      // penggabungan butuh 0,4 detik, jadi dimulai lebih awal. Setelah setimbang, setiap penggabungan langsung diikuti satu pemecahan, jadi jumlahnya tetap 12 dan 16
      if(!mantap && !pasangan.length && Math.abs(n - 12) < .12 && W.M.filter(m => m.j === 'N2O4').length === 12){ mantap = true; hutang = [0, .5]; }
      while(!mantap && hutang[0] >= 1){ hutang[0]--; pecahkan(); } while(hutang[1] + (mantap ? 0 : .4 * r[1]) >= 1){ hutang[1]--; jodohkan(); }
      pasangan = pasangan.filter(o => { o.t += dt / .4; const f = Math.min(1, o.t), [u, v] = o.p, a = Math.atan2(o.dari[1][1] - o.dari[0][1], o.dari[1][0] - o.dari[0][0]); o.p.forEach((m, i) => { const e = i ? 1 : -1; m.x = o.dari[i][0] + (o.ke[0] + e * 5 * Math.cos(a) - o.dari[i][0]) * f; m.y = o.dari[i][1] + (o.ke[1] + e * 5 * Math.sin(a) - o.dari[i][1]) * f; }); if(f < 1) return true;
        const m = bertanda(v) ? v : u, z = m === u ? v : u; kilat(kilatan, o.ke[0], o.ke[1], J); W.ganti(m, 'N2O4'); m.x = o.ke[0]; m.y = o.ke[1]; m.q = a * 180 / Math.PI; m.kejar = false; W.buang(z); if(bertanda(m)) berganti(); if(mantap) pecahkan(); return false; });
      const tt = tanda && W.M.find(bertanda); if(tt) cincin.innerHTML = `<circle cx="${r1(tt.x)}" cy="${r1(tt.y)}" r="${tt.j === 'NO2' ? 13 : 16}" fill="none" stroke="${U}" stroke-width="3"/>`;
      if(!G.length || t - G[G.length - 1][0] > .2){ G.push([t, n, r[0], r[1]]); if(G.length > 400) G.shift(); lukis(); }
    }
    const X0 = 208, X1 = 356, maks = () => mode ? 9 : 2.5, geserX = () => Math.max(0, t - LAMA);
    function lukis(){
      const g0 = geserX(), fx = q => X0 + (X1 - 10 - X0) * (q - g0) / LAMA, A = {x0: X0, y0: 96, x1: X1, y1: 20, fy: v => 96 - 70 * v / 40, ty: [[20, '20'], [40, '40']], nx: ''}, B = {x0: X0, y0: 216, x1: X1, y1: 140, fy: v => 216 - 70 * v / maks(), ty: mode ? [[3, '3'], [6, '6'], [9, '9']] : [[1, '1'], [2, '2']]}, V = G.filter(q => q[0] >= g0), i = V.findIndex(q => Math.abs(q[2] - q[3]) < .04 * q[2]);
      const [a, b] = jumlah(), tenang = Math.abs(K1 * n - K2 * (40 - 2 * n) ** 2) < .04 * K1 * n; let o = '';
      if(i >= 0){ const x = fx(V[i][0]); o += [A, B].map(q => `<rect x="${r1(x)}" y="${q.y1}" width="${r1(Math.max(0, fx(t) - x))}" height="${q.y0 - q.y1}" fill="${U}" fill-opacity=".13"/>`).join(''); }
      o += sumbu(A) + sumbu(B) + jejak(V.map(q => [fx(q[0]), A.fy(q[1])]), D) + jejak(V.map(q => [fx(q[0]), A.fy(40 - 2 * q[1])]), J) + jejak(V.map(q => [fx(q[0]), B.fy(Math.min(q[2], maks()))]), D) + jejak((i < 0 ? V : V.slice(0, i + 1)).map(q => [fx(q[0]), B.fy(Math.min(q[3], maks()))]), J) + (i < 0 ? '' : jejak(V.slice(i).map(q => [fx(q[0]), B.fy(Math.min(q[3], maks()))]), J, 'stroke-dasharray="6 6" stroke-linecap="butt"')) + kecil(X0 + 74, 12, `jumlah: ${kata2(rs('N2O4'), D)}, ${kata2(rs('NO2'), J)}`) + kecil(X0 + 74, 132, `laju: ${kata2('maju', D)}, ${kata2('balik', J)}`);
      grafik.innerHTML = o; warnaGas.setAttribute('fill-opacity', r1(100 * (.04 + .34 * b / 40)) / 100); angka(String(a), String(b)); const kini = `${mode}${tenang}${ganti}${!!tanda}${t < 2.5}`; if(kini !== akhir){ akhir = kini; cerita(tenang); }
    }
    function cerita(tenang = Math.abs(K1 * n - K2 * (40 - 2 * n) ** 2) < .04 * K1 * n){
      kata(tanda ? ganti ? `Molekul bertanda sudah berubah <b>${ganti} kali</b>${tenang ? ', padahal grafik jumlahnya mendatar' : ''}.` : 'Ikuti molekul yang dilingkari ungu.' : tenang ? `<b>Setimbang.</b> Kedua lajunya sama, jadi jumlahnya tetap. Reaksinya masih berjalan.` : t < 2.5 ? `Kilat biru: ${rh('N2O4')} pecah. Kilat jingga: dua ${rh('NO2')} bergabung.` : mode ? 'Laju balik lebih besar, jadi ' + rh('NO2') + ' berkurang.' : 'Laju maju lebih besar, jadi ' + rh('N2O4') + ' berkurang.', tenang || ganti > 2 ? 'ok' : ''); lapor(isi, {mode, tenang, ganti});
    }
    function atur(i){ mode = i; mulai(i); n = i ? 0 : 20; t = 0; G = []; hutang = [0, 0]; pasangan = []; mantap = false; akhir = ''; tanda = null; ganti = 0; cincin.innerHTML = kilatan.innerHTML = ''; tandai.textContent = 'Tandai satu molekul'; W.sebar(Array(i ? 40 : 20).fill(i ? 'NO2' : 'N2O4')); if(DIAM){ for(let q = 0; q < 24; q += .05){ const a = K1 * n, b = K2 * (40 - 2 * n) ** 2; if(!(Math.round(q * 20) % 4)) G.push([q, n, a, b]); n += (b - a) * .05; } t = 24; W.sebar([...Array(12).fill('N2O4'), ...Array(16).fill('NO2')]); } lukis(); }
    atur(0);
  });
  misi('dinamis', {setimbang: k => k.tenang, balik: k => k.mode === 1 && k.tenang, ikuti: k => k.ganti >= 3});
})();
