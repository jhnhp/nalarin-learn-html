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
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn, utama]) => { const b = el(`<button type="button" class="btn sm${utama ? ' primary' : ''}"${t === '↺' ? ' aria-label="Ulangi"' : ''}>${/</.test(t) ? `<span>${t}</span>` : t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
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
    function jawab(i){ const m = kartu[ke]; if(!m || masuk.includes(m)) return; if(i !== m.k){ Alat.goyang(deret[i]); kata(m.salah, 'no'); return; } masuk.push(m); lukisBak(); if(m.sesudah) papan.innerHTML = `<clipPath id="${kunci}"><rect width="360" height="200" rx="14"/></clipPath><g clip-path="url(#${kunci})">${lukis(m, 0, 0, 360, 200, false, true)}</g>`; kata(m.benar, 'ok'); deret.forEach(b => b.classList.add('hidden')); lanjut.classList.remove('hidden'); lanjut.textContent = ke < kartu.length - 1 ? 'Berikutnya' : 'Selesai'; lapor(isi, {benar: masuk.length}); }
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
  // manometer 100 x 100 pada skala s; nilai dibanding maks memutar jarumnya
  const manometer = (x, y, s, nilai, maks, satuan) => { const a = -135 + 270 * jepit(nilai / maks, 0, 1.04); return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})">` + gambar('manometer', 0, 0, 100, 100) + [0, .5, 1].map(q => { const t = (-135 + 270 * q) * Math.PI / 180, j = q === .5 ? 22.5 : 23; return `<text x="${r1(50 + j * Math.sin(t))}" y="${r1(46.5 - j * Math.cos(t) + 4.4)}" font-size="${r1(13.2 / s)}" font-weight="700" text-anchor="middle" fill="#333a46">${tulis(maks * q)}</text>`; }).join('') + `<text x="50" y="${s < 1 ? 82 : 78}" font-size="${r1(13.2 / s)}" font-weight="700" text-anchor="middle" fill="#5b6472">${satuan}</text><g transform="rotate(${r1(a)} 50 46.5)"><path d="M48.4 53L49.4 17.5H50.6L51.6 53Z" fill="#d2342c"/></g><circle cx="50" cy="46.5" r="4.2" fill="#2b303b"/></g>`; };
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

  /* ---------- 3. batu kapur di ruang bakar ----------
     Tekanan setimbang CO₂ mengikuti data CaCO₃: 24 kPa pada 800 °C dan 101 kPa pada 898 °C. Satu bongkah = 0,04 mol, ruangnya 10 L. */
  buat('kapur', isi => {
    const pilih = segmen(isi, 'Keran', ['Keran tertutup', 'Keran terbuka'], i => { buka = i; pilih(i); acuan = null; lukis(true); }), s = bidang(isi, 214, 'Ruang bakar berisi bongkah batu kapur dan molekul karbon dioksida, dengan keran di atasnya dan manometer di kanan'), kl = id(); s.style.marginTop = '12px';
    const k = kendali(isi), suhu = geser(k, 'Suhu', [700, 950, 2, 800], v => v + ' °C', () => lukis(true)), batu = geser(k, 'Batu kapur', [6, 12, 1, 6], v => v + ' bongkah', tambahBatu); tombol(isi, ['↺', ulang]); const angka = hasil(isi, ['Tekanan (kPa)', rh('CaCO3') + ' tersisa']), kata = kabar(isi);
    s.innerHTML = `<defs>${kilau(kl)}</defs>` + gambar('ruang', 2, 3, 198.1, 208) + '<g></g><g></g><g></g><g></g><g></g>'; const [tumpuk, molekulnya, kilatan, keran, kanan] = [...s.children].slice(2), X0 = 21, X1 = 181, Y0 = 56, DASAR = 194;
    const MOL = .04, R = 8.314, VOL = 10, Peq = c => 101 * Math.exp(-18429 * (1 / (c + 273.15) - 1 / 1171.15)), tekan = () => n * R * (suhu.v + 273.15) / VOL; let buka = 0, n = 0, kapur = 6 * MOL, tohor = 0, tukar = 0, keluar = 0, acuan = null, terbukti = false, akhir = '', banyak = 6, hitung = 0;
    const TEMPAT = [...Array(6)].map((_, i) => [X0 + 14 + 26.4 * i, DASAR - 11]).concat([...Array(4)].map((_, i) => [X0 + 40 + 26.6 * i, DASAR - 28]), [[X0 + 67, DASAR - 44], [X0 + 93, DASAR - 44]]);
    const W = kawanan(s, molekulnya, kl, {kotak: [X0, Y0, X1, DASAR - 34], skala: .6, laju: 34, benih: 23, langkah});
    const atasTumpukan = () => DASAR - (banyak > 10 ? 58 : banyak > 6 ? 42 : 25), sumber = () => TEMPAT[Math.floor(W.acak() * banyak)], sisa = () => kapur / (kapur + tohor);
    function lukisBatu(){ const f = 1 - sisa(); tumpuk.innerHTML = TEMPAT.slice(0, banyak).map(([x, y], i) => [0, 1].map(b => `<svg x="${r1(x - 17)}" y="${r1(y - 13)}" width="34" height="25.5" viewBox="${40 * (i % 4)} ${30 * b} 40 30"${b ? ` opacity="${r1(100 * f) / 100}"` : ''}><image href="${GAMBAR}batu.webp" width="160" height="60"/></svg>`).join('')).join(''); }
    const lepas = () => { const [x, y] = sumber(); kilat(kilatan, x, y - 6, D); return W.tambah('CO2', x, y - 14, {vx: .5 * (W.acak() - .5), vy: -1}); }, serap = () => { const m = W.M.filter(m => !m.naik).sort((a, b) => b.y - a.y)[0]; if(m){ kilat(kilatan, m.x, m.y, J); W.buang(m); } };
    function langkah(dt){
      const T = suhu.v, eq = Peq(T) * VOL / (R * (T + 273.15)); W.K.kotak = [X0, Y0, X1, atasTumpukan()];
      if(buka){ n = Math.max(0, n - n * 2.4 * dt); const d = Math.min(kapur, .05 * Math.sqrt(Peq(T) / 100) * dt); kapur -= d; tohor += d; keluar += d / .009; while(keluar >= 1){ keluar--; lepas(); } W.M.forEach(m => { if(!m.naik){ m.naik = true; m.kejar = true; m.t = 0; m.dari = [m.x, m.y]; } }); [...W.M].forEach(m => { m.t += dt / 1.5; const f = m.t, g = jepit(f / .6, 0, 1), h = jepit((f - .6) / .4, 0, 1); m.x = m.dari[0] + (101 + 5 * Math.sin(m.dari[0]) - m.dari[0]) * g * g * (3 - 2 * g); m.y = m.dari[1] + (Y0 - 4 - m.dari[1]) * g - 56 * h; m.q += 90 * dt; if(f >= 1) W.buang(m); }); }
      else{ let d = (eq - n) * 1.1 * dt; d = d > 0 ? Math.min(d, kapur) : -Math.min(-d, tohor); n += d; kapur -= d; tohor += d; [...W.M].forEach(m => { if(m.naik){ m.naik = false; m.kejar = false; if(m.y < Y0) W.buang(m); } }); const mau = Math.round(tekan() / 7); hitung += dt; if(hitung > .07){ hitung = 0; const ada = W.M.length; if(ada < mau) lepas(); else if(ada > mau) serap(); }
        if(setimbang() && kapur > 0){ tukar += dt; if(tukar > .8){ tukar = 0; lepas(); serap(); } } }
      lukis();
    }
    const setimbang = () => !buka && kapur > 1e-6 && Math.abs(tekan() - Peq(suhu.v)) < .02 * Peq(suhu.v) + .1;
    function lukis(paksa){
      const P = tekan(), pas = setimbang(), q = sisa(), kini = `${buka}${Math.round(P * 2)}${Math.round(q * 200)}${banyak}${suhu.v}${pas}${kapur > 1e-6}`; if(kini === akhir && !paksa) return; akhir = kini; lukisBatu();
      if(pas){ if(acuan && acuan[0] === suhu.v && banyak > acuan[1]) terbukti = true; else if(!acuan || acuan[0] !== suhu.v){ acuan = [suhu.v, banyak]; terbukti = false; } }
      keran.innerHTML = `<g transform="translate(101 24)"><rect x="-10.4" y="-3" width="20.8" height="6" rx="3" fill="#cfd6df" stroke="#59606e" stroke-width="1" transform="rotate(${buka ? 90 : 0})"/><path d="M12 0H26" stroke="#59606e" stroke-width="5"/><rect x="22" y="-15" width="8" height="30" rx="4" fill="#d9362b" stroke="#8d1d15" stroke-width="1" transform="rotate(${buka ? 90 : 0} 26 0)"/></g>`;
      kanan.innerHTML = manometer(222, 30, 1.24, P, 200, 'kPa') + kecil(284, 176, `tekanan ${rs('CO2')}`) + (Math.abs(P - 101) < 3 ? kecil(284, 196, '= 1 atm', 'middle', H) : '');
      angka(desimal(P, P < 10 ? 1 : 0), desimal(100 * q, 0) + '%');
      const habis = kapur <= 1e-6; kata(habis ? buka ? `<b>Habis.</b> Semua batunya sudah menjadi kapur tohor, CaO.` : `Tidak ada ${rh('CaCO3')} lagi, jadi tidak ada kesetimbangan. Tekan ↺ untuk batu yang baru.` : buka ? `${rh('CO2')} pergi, jadi reaksi balik tidak punya bahan. Batunya <b>terus terurai</b>.` : pas ? terbukti ? `Batunya bertambah, tetapi tekanannya <b>tetap ${desimal(P, P < 10 ? 1 : 0)} kPa</b>. Yang menentukan hanya suhunya.` : `<b>Setimbang.</b> Untuk setiap ${rh('CO2')} yang lepas, satu ${rh('CO2')} terikat lagi.` : tekan() < Peq(suhu.v) ? `Batunya terurai, dan tekanan ${rh('CO2')} naik.` : `${rh('CO2')} bergabung lagi dengan CaO, jadi tekanannya turun.`, habis && buka || pas ? 'ok' : '');
      lapor(isi, {terbukti: pas && terbukti, satu: pas && Math.abs(P - 101) < 3, habis: habis && buka});
    }
    function tambahBatu(){ const b = batu.v; if(b < banyak) acuan = null; kapur = Math.max(0, kapur + (b - banyak) * MOL * (b > banyak ? 1 : sisa())); if(b < banyak) tohor *= b / banyak; banyak = b; lukis(true); }
    function ulang(){ W.kosongkan(); kilatan.innerHTML = ''; n = 0; banyak = batu.v = 6; kapur = 6 * MOL; tohor = 0; buka = 0; suhu.v = 800; pilih(0); acuan = null; terbukti = false; if(DIAM) for(let i = 0; i < 200; i++) langkah(.05); lukis(true); }
    if(DIAM) [suhu, batu].forEach(g => g.r.addEventListener('input', () => { for(let i = 0; i < 400; i++) langkah(.05); }));
    ulang();
  });
  misi('kapur', {tambah: k => k.terbukti, satu: k => k.satu, habis: k => k.habis});

  /* ---------- 3b. homogen atau heterogen ---------- */
  buat('pilah-wujud', isi => {
    // stoples tertutup dengan isi menurut wujudnya: gas, larutan, padatan, atau cairan
    const stoples = ({gas, larutan, padat, cair}) => { const titik = (n, x0, y0, w, h, W2) => [...Array(n)].map((_, i) => `<circle cx="${r1(x0 + w * ((i * .7549 + .13) % 1))}" cy="${r1(y0 + h * ((i * .5698 + .21) % 1))}" r="4.4" fill="${W2[(i + (i >> 2)) % W2.length]}" stroke="rgba(20,24,40,.4)" stroke-width=".8"/>`).join('');
      return `<rect x="112" y="78" width="136" height="112" rx="16" fill="#eaf4f8" fill-opacity=".55"/>` + (larutan ? `<path d="M113 112H247V174Q247 189 232 189H128Q113 189 113 174Z" fill="${larutan[0]}" fill-opacity=".55"/>` + titik(12, 124, 122, 112, padat ? 38 : 56, larutan[1]) : '') + (cair ? `<path d="M113 152H247V174Q247 189 232 189H128Q113 189 113 174Z" fill="${cair}"/>` : '') + (gas ? titik(gas[0], 122, 88, 116, cair || padat ? 54 : 92, gas[1]) : '') + (padat ? `<path d="M118 188Q124 174 142 177Q156 164 176 172Q196 160 212 174Q236 172 242 188Z" fill="${padat}" stroke="rgba(20,24,40,.35)" stroke-width="1.2"/>` : '') + `<rect x="112" y="78" width="136" height="112" rx="16" fill="none" stroke="#7f98a8" stroke-width="3"/><path d="M122 92V168" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/><rect x="104" y="66" width="152" height="16" rx="6" fill="#8f9bb0" stroke="#5f6b80" stroke-width="1.4"/>`; };
    const lukis = (m, x, y, w, h, mini, sudah) => mini ? `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="7" fill="var(--surface)" stroke="var(--line-2)" stroke-width="1.2"/>` + teks(x + w / 2, y + h / 2 + 5, rs(m.s), `style="font-size:${w < 60 ? 13 : 16}px${m.s.length > 5 && w < 60 ? ';letter-spacing:-.6px' : ''}"`) : `<rect x=".8" y=".8" width="358.4" height="198.4" rx="14" fill="var(--line)" fill-opacity=".35" stroke="var(--line-2)" stroke-width="1.6"/>` + m.n.map((t, i) => teks(180, (m.n.length > 1 ? 24 : 38) + 22 * i, rs(t), 'style="font-size:17px"')).join('') + (sudah ? stoples(m.w) : stoples({}) + `<text x="180" y="146" font-size="40" font-weight="800" text-anchor="middle" fill="${SAMAR}">?</text>`);
    pilahKartu(isi, {label: 'Persamaan reaksi di atas, dan dua kotak di bawah: homogen dan heterogen', kelompok: ['Homogen', 'Heterogen'], lukis, akhir: 'Homogen: satu wujud. Heterogen: dua wujud atau lebih.', kartu: [
      {n: ['N2O4(g) ⇌ 2NO2(g)'], s: 'N2O4', k: 0, sesudah: 1, w: {gas: [16, ['#b5622a', '#eef1f6']]}, tanya: 'Baca wujud setiap zat di dalam kurung.', benar: 'Benar. Kedua zatnya gas.', salah: 'Huruf di dalam kurungnya sama atau berbeda?'},
      {n: ['AgCl(s) ⇌', 'Ag^+(aq) + Cl^−(aq)'], s: 'AgCl', k: 1, sesudah: 1, w: {larutan: ['#cfe6f7', ['#b9c0cc', '#3fae5a']], padat: '#f4f4f2'}, tanya: 'Garam ini hampir tidak larut di air.', benar: 'Benar. Ada padatan di dasar dan ion di larutan.', salah: 'AgCl berwujud (s), ion-ionnya (aq).'},
      {n: ['Fe^3+(aq) + SCN^−(aq)', '⇌ FeSCN^2+(aq)'], s: 'Fe^3+', k: 0, sesudah: 1, w: {larutan: ['#c8321f', ['#e0a35a', '#efc62f', '#7d1f14']]}, tanya: 'Hasilnya berwarna merah darah.', benar: 'Benar. Semuanya larut dalam air, jadi satu wujud.', salah: 'Adakah yang bukan (aq)?'},
      {n: ['Br2(l) ⇌ Br2(g)'], s: 'Br2', k: 1, sesudah: 1, w: {gas: [9, ['#a5481f']], cair: '#7c2410'}, tanya: 'Hanya ada satu zat di dalam botol ini.', benar: 'Benar. Zatnya satu, tetapi wujudnya dua: cairan dan gas.', salah: 'Yang dibandingkan wujudnya, bukan nama zatnya.'},
      {n: ['CO(g) + H2O(g)', '⇌ CO2(g) + H2(g)'], s: 'CO', k: 0, sesudah: 1, w: {gas: [18, ['#565d6d', '#dc3b2b', '#eef1f6', '#7fb4e8']]}, tanya: 'Ada air di sini. Wujudnya apa?', benar: 'Benar. Airnya berupa uap, jadi semuanya gas.', salah: 'Lihat lagi huruf di belakang air.'},
      {n: ['2NaHCO3(s) ⇌ Na2CO3(s)', '+ H2O(g) + CO2(g)'], s: 'NaHCO3', k: 1, sesudah: 1, w: {gas: [10, ['#dc3b2b', '#7fb4e8']], padat: '#fafaf7'}, tanya: 'Soda kue yang dipanaskan.', benar: 'Benar. Dua padatan bersama dua gas.', salah: 'Cari zat berwujud (s) dan zat berwujud (g).'}]});
  });
  misi('pilah-wujud', {semua: k => k.benar === 6});

  /* ---------- 4. mencari perbandingan yang tetap ----------
     Empat wadah pada suhu yang sama. Pangkat tiap konsentrasi digeser sampai keempat batangnya sama tinggi. N₂O₄ pada 25 °C (Kc 0,0059) dan HI pada 443 °C (Kc 50). */
  const naik = n => n > 1 ? `<tspan dy="-6" font-size=".72em">${n}</tspan><tspan dy="6">\u200b</tspan>` : '';
  const siku = (z, n = 1) => `[${rs(z)}]${naik(n)}`;
  // dua angka penting; yang sangat besar atau sangat kecil ditulis dengan pangkat sepuluh
  const ringkas = v => { if(v >= 1e5 || v < 1e-3){ const e = Math.floor(Math.log10(v) + 1e-9); return `${tulis(v / 10 ** e, 1)}·10<tspan dy="-5" font-size=".74em">${e < 0 ? '−' : ''}${Math.abs(e)}</tspan>`; } const d = Math.max(0, 1 - Math.floor(Math.log10(v) + 1e-9)); return v >= 100 ? tulis(+v.toPrecision(3)) : tulis(+v.toPrecision(2), d); };
  buat('cari-k', isi => {
    const R = [{r: 'N2O4(g) ⇌ 2NO2(g)', T: '25 °C', z: ['NO2', 'N2O4'], benar: '2,1', koef: 'koefisien reaksinya, 2 dan 1', w: '#8a3a10', pekat: c => .1 + 12 * c[0], d: [[.0154, .0400], [.0243, .100], [.0384, .250], [.0615, .640]]},
      {r: 'H2(g) + I2(g) ⇌ 2HI(g)', T: '443 °C', z: ['HI', 'H2', 'I2'], benar: '2,1,1', koef: 'koefisien reaksinya, 2, 1, dan 1', w: '#7a2bb0', pekat: c => .1 + 36 * c[2], d: [[.0707, .010, .010], [.0632, .004, .020], [.0500, .025, .002], [.0212, .003, .003]]}];
    const pilih = segmen(isi, 'Reaksi', R.map(q => rh(q.z[q.z.length > 2 ? 0 : 1])), i => { k = i; atur(); }), s = bidang(isi, 352, 'Empat wadah gas pada suhu yang sama, tabel konsentrasinya, dan empat batang hasil perbandingannya'); s.style.marginTop = '12px';
    const wadah = R.map(q => { const w = kendali(isi), G = q.z.map(z => geser(w, `Pangkat [${rh(z)}]`, [1, 3, 1, 1], v => String(v), lukis)); return {w, G}; }), kata = kabar(isi), CX = [106, 180, 254, 328]; let k = 0;
    const tabung = (x, w, a, n) => `<path d="M${x - 17} 52Q${x - 17} 38 ${x - 5} 34V24H${x + 5}V34Q${x + 17} 38 ${x + 17} 52V82a17 17 0 0 1 -34 0Z" fill="${w}" fill-opacity="${r1(100 * Math.min(.92, a)) / 100}" stroke="#7f98a8" stroke-width="2" stroke-linejoin="round"/><path d="M${x - 10} 54V80" stroke="#fff" stroke-opacity=".75" stroke-width="3.4" stroke-linecap="round"/>` + teks(x + 1, 72, n);
    function atur(){ pilih(k); wadah.forEach(({w}, i) => w.classList.toggle('hidden', i !== k)); lukis(); }
    function lukis(){
      const q = R[k], P = wadah[k].G.map(g => g.v), V = q.d.map(c => c.reduce((a, x, i) => i ? a / x ** P[i] : x ** P[0], 1)), M = Math.max(...V), sama = P.join() === q.benar, B = q.z.length, y1 = 122 + 19 * (B - 1), yb = y1 + 54, dasar = 344;
      s.innerHTML = teks(180, 14, rs(q.r) + `<tspan fill="${SAMAR}" font-weight="600">, ${q.T}</tspan>`) + q.d.map((c, i) => tabung(CX[i], q.w, q.pekat(c), i + 1)).join('') + q.z.map((z, j) => kecil(4, 122 + 19 * j, siku(z), 'start', j ? D : J) + q.d.map((c, i) => kecil(CX[i], 122 + 19 * j, tulis(c[j], 4).replace(/0$/, ''), 'middle', 'var(--ink)')).join('')).join('')
        + `<path d="M4 ${y1 + 10}H356" stroke="var(--line-2)" stroke-width="1.2"/>` + kecil(4, yb - 14, 'dihitung:', 'start') + teks(180, yb - 22, siku(q.z[0], P[0]), warna(J, 'font-size:15px')) + `<path d="M130 ${yb - 15}H230" stroke="var(--ink)" stroke-width="1.6"/>` + teks(180, yb + 1, q.z.slice(1).map((z, i) => siku(z, P[i + 1])).join(' '), warna(D, 'font-size:15px'))
        + V.map((v, i) => { const h = Math.max(2.5, (dasar - yb - 34) * v / M); return `<rect x="${CX[i] - 21}" y="${r1(dasar - h)}" width="42" height="${r1(h)}" rx="4" fill="${sama ? U : SAMAR}" fill-opacity="${sama ? 1 : .55}"/>` + kecil(CX[i], dasar - h - 6, ringkas(v), 'middle', sama ? U : 'var(--ink)'); }).join('') + `<path d="M76 ${dasar}H358" stroke="var(--ink)" stroke-width="1.6"/>`;
      kata(sama ? `<b>Keempatnya sama.</b> Pangkatnya sama dengan ${q.koef}.` : `Belum sama. Yang terbesar <b>${M / Math.min(...V) >= 10 ? tulis(M / Math.min(...V)) : tulis(M / Math.min(...V), 1)} kali</b> yang terkecil.`, sama ? 'ok' : ''); lapor(isi, {k, sama});
    }
    atur();
  });
  misi('cari-k', {satu: x => x.sama && x.k === 0, dua: x => x.sama && x.k === 1});

  /* ---------- 4b. menyusun Kc zat demi zat ---------- */
  buat('susun-kc', isi => {
    // z: [rumus, koefisien, wujud, sisi]; sisi 1 = hasil reaksi
    const R = [{z: [['N2', 1, 'g', 0], ['H2', 3, 'g', 0], ['NH3', 2, 'g', 1]], b: 1}, {z: [['Fe2O3', 1, 's', 0], ['CO', 3, 'g', 0], ['Fe', 2, 's', 1], ['CO2', 3, 'g', 1]], b: 1}, {z: [['CH3COOH', 1, 'aq', 0], ['H2O', 1, 'l', 0], ['CH3COO^−', 1, 'aq', 1], ['H3O^+', 1, 'aq', 1]], b: 2}], WUJUD = {s: 'padat', l: 'cair', g: 'gas', aq: 'larutan'};
    const s = bidang(isi, 196, 'Persamaan reaksi di atas dan rumus tetapan kesetimbangan yang sedang disusun di bawahnya'), nama = ['Atas', 'Bawah', 'Tidak ditulis'], [a, b, c, lanjut, lagi] = tombol(isi, ...nama.map((t, i) => [t, () => jawab(i)]), ['Reaksi berikutnya', () => { r++; j = 0; tampil(); }, 1], ['↺', () => { r = j = 0; tampil(); }]), kata = kabar(isi); let r = 0, j = 0;
    const tujuan = z => 'sl'.includes(z[2]) ? 2 : z[3] ? 0 : 1;
    function lukis(){
      const q = R[r], sudah = q.z.slice(0, j), suku = (z, i) => `<tspan fill="${i === j ? U : i < j ? SAMAR : 'var(--ink)'}"${i === j ? ' text-decoration="underline"' : ''}>${z[1] > 1 ? z[1] : ''}${rs(z[0])}(${z[2]})</tspan>`, sisi = k => q.z.map((z, i) => [z, i]).filter(([z]) => z[3] === k).map(([z, i]) => suku(z, i)).join(' + '), P = [0, 1, 2].map(t => sudah.filter(z => tujuan(z) === t)), habis = j >= q.z.length;
      const isian = (x, y, Z, t) => Z.length ? teks(x, y, Z.map(z => siku(z[0], z[1])).join(' '), warna(t ? D : J, 'font-size:18px')) : habis ? '' : `<rect x="${x - 40}" y="${y - 18}" width="80" height="25" rx="7" fill="none" stroke="var(--line-2)" stroke-width="1.6" stroke-dasharray="5 5"/>`;
      s.innerHTML = `<rect x=".8" y=".8" width="358.4" height="194.4" rx="14" fill="var(--line)" fill-opacity=".3" stroke="var(--line-2)" stroke-width="1.6"/>` + (q.b > 1 ? teks(180, 26, sisi(0) + ' ⇌') + teks(180, 48, sisi(1)) : teks(180, 34, sisi(0) + ' ⇌ ' + sisi(1), q.z.length > 3 ? 'style="font-size:13.4px"' : ''))
        + teks(66, 118, `K<tspan dy="4" font-size=".7em">c</tspan><tspan dy="-4"> =</tspan>`, warna(U, 'font-size:20px;font-style:italic')) + isian(214, 102, P[0], 0) + `<path d="M104 112H324" stroke="var(--ink)" stroke-width="2"/>` + isian(214, 136, P[1], 1) + kecil(18, 180, 'tidak ditulis: ' + (P[2].map(z => `${rs(z[0])}(${z[2]})`).join(', ') || '…'), 'start');
    }
    function tampil(){ const q = R[r], habis = j >= q.z.length, akhir = habis && r === R.length - 1; [a, b, c].forEach(x => x.classList.toggle('hidden', habis)); lanjut.classList.toggle('hidden', !habis || akhir); lagi.classList.toggle('hidden', !akhir); lukis(); if(!habis) kata((j ? '' : r ? 'Reaksi baru. ' : '') + `Ke mana <b>${rh(q.z[j][0])}</b>, koefisien ${q.z[j][1]}, wujudnya ${WUJUD[q.z[j][2]]}?`); }
    function jawab(i){ const q = R[r], z = q.z[j], t = tujuan(z), n = rh(z[0]); if(i !== t){ Alat.goyang([a, b, c][i]); kata(t === 2 ? `${n} berwujud ${WUJUD[z[2]]}. Konsentrasi zat padat dan cair murni tidak berubah.` : i === 2 ? `${n} berwujud ${WUJUD[z[2]]}, jadi ikut ditulis.` : z[3] ? `${n} ada di ruas kanan. Hasil reaksi ditulis di atas.` : `${n} ada di ruas kiri. Pereaksi ditulis di bawah.`, 'no'); return; }
      j++; tampil(); if(j >= q.z.length) kata(['Selesai. Koefisien setiap zat menjadi <b>pangkat</b> konsentrasinya.', `Selesai. ${rh('Fe2O3')} dan Fe padat, jadi tidak ada di rumusnya.`, 'Selesai. Airnya cairan murni, jadi tidak ditulis.'][r], 'ok'); lapor(isi, {benar: r + (j >= q.z.length ? 1 : 0)}); }
    tampil();
  });
  misi('susun-kc', {tiga: x => x.benar === 3});

  /* ---------- 5. tabel M-B-S: mula-mula, bereaksi, setimbang ----------
     Satu gambar molekul = 0,5 mol, wadahnya 10 L. z: [zat, koefisien (hasil reaksi negatif), mol mula-mula] */
  buat('tabel-mbs', isi => {
    const R = [{n: 'NH3', z: [['N2', 1, 4], ['H2', 3, 9], ['NH3', -2, 0]], maks: 2.5}, {n: 'SO3', z: [['SO2', 2, 4], ['O2', 1, 3], ['SO3', -2, 0]], maks: 1.5}], kl = id(), XS = [121, 215, 309], V = 10;
    const pilih = segmen(isi, 'Reaksi', R.map(q => rh(q.n)), i => { k = i; x.r.max = R[i].maks; x.v = 0; pilih(i); lukis(); }), s = bidang(isi, 262, 'Tiga kotak molekul dan tabel mula-mula, bereaksi, serta setimbang untuk tiap zat'); s.style.marginTop = '12px'; let k = 0;
    const x = geser(kendali(isi), 'Reaksinya berjalan', [0, 2.5, .5, 0], v => `${desimal(v, 1)} dari ${desimal(R[k].maks, 1)}`, lukis), angka = hasil(isi, ['K<sub style="line-height:0">c</sub> dari tabel ini']), kata = kabar(isi);
    const tanda = v => v > 0 ? '−' + desimal(v, 1) : v < 0 ? '+' + desimal(-v, 1) : '0';
    function lukis(){
      const q = R[k], X = x.v, sisa = q.z.map(([, c, n]) => n - c * X), M = sisa.map(n => n / V), hasilnya = M[2] ** 2 / (M[0] ** q.z[0][1] * M[1] ** q.z[1][1]);
      const baris = (y, nama, isinya, w = 'var(--ink)') => kecil(2, y, nama, 'start', w === U ? U : SAMAR) + XS.map((cx, i) => teks(cx, y, isinya[i], warna(w === null ? q.z[i][1] > 0 ? D : J : w))).join('');
      s.innerHTML = `<defs>${kilau(kl)}</defs>` + q.z.map(([z, c, n], i) => { const kol = z === 'H2' ? 5 : z[0] === 'S' ? 3 : 4, ada = Math.round(2 * sisa[i]), penuh = Math.max(ada, 2 * n), dx = 84 / kol, dy = z === 'H2' ? 21.5 : z === 'NH3' || z[0] === 'S' ? 29 : 42, besar = {H2: .92, N2: .98, NH3: 1, SO2: .74, O2: .98, SO3: .72}[z]; return `<rect x="${XS[i] - 45}" y="2" width="90" height="92" rx="10" fill="var(--line)" fill-opacity=".5" stroke="var(--line-2)" stroke-width="1.8"/>` + [...Array(penuh)].map((_, j) => molekul(kl, z, XS[i] - 42 + dx * (j % kol + .5), 4.5 + dy * (Math.floor(j / kol) + .5), besar, z.length > 2 && z !== 'NH3' ? 9 * (j % 3) - 9 : 23 * j, j < ada ? '' : 'opacity=".2"')).join('') + teks(XS[i], 114, (i === 1 ? '+ ' : i === 2 ? '⇌ ' : '') + (Math.abs(c) > 1 ? Math.abs(c) : '') + rs(z), warna(c > 0 ? D : J, 'font-size:15.5px')); }).join('')
        + `<path d="M2 124H358" stroke="var(--ink)" stroke-width="1.6"/>` + baris(145, 'Mula-mula', q.z.map(z => desimal(z[2]))) + baris(170, 'Bereaksi', q.z.map(z => tanda(z[1] * X)), null) + `<path d="M2 181H358" stroke="var(--line-2)" stroke-width="1.4"/><rect x="0" y="185" width="360" height="27" rx="7" fill="${U}" fill-opacity=".12"/>` + baris(203, 'Setimbang', sisa.map(n => desimal(n, 1)), U) + baris(233, 'dibagi 10', M.map(m => desimal(m, 2) + ' M')) + kecil(180, 257, 'satu gambar = 0,5 mol, wadah 10 L');
      angka(X ? desimal(+hasilnya.toPrecision(2), 3) : '0'); const [a, b, c] = q.z;
      kata(X ? `${rh(a[0])}, ${rh(b[0])}, dan ${rh(c[0])} berubah dengan perbandingan <b>${a[1]} : ${b[1]} : ${-c[1]}</b>, sama dengan koefisiennya.` : 'Belum ada yang bereaksi. Geser untuk menjalankan reaksinya.', X ? 'ok' : ''); lapor(isi, {k, X});
    }
    pilih(0); lukis();
  });
  misi('tabel-mbs', {ukur: q => q.k === 0 && q.X === 1, tetapan: q => q.k === 0 && q.X === 2, so3: q => q.k === 1 && q.X === 1});

  /* ---------- 6. derajat disosiasi: berapa bagian yang terurai ---------- */
  buat('terurai', isi => {
    const R = [{n: 'N2O4', p: 1, h: [['NO2', 2]], r: 'N2O4 ⇌ 2NO2', langkah: .1}, {n: 'NH3', p: 2, h: [['N2', 1], ['H2', 3]], r: '2NH3 ⇌ N2 + 3H2', langkah: .2}], kl = id();
    const pilih = segmen(isi, 'Zat yang terurai', R.map(q => rh(q.n)), i => atur(i)), s = bidang(isi, 236, 'Kiri: wadah berisi molekul yang sebagian terurai. Kanan: hitungan derajat disosiasinya'); s.style.marginTop = '12px';
    const a = geser(kendali(isi), 'Bagian yang terurai', [0, 1, .1, 0], v => desimal(100 * v) + '%', ubah), kata = kabar(isi); let k = 0, unit = 0, akhir = '';
    s.innerHTML = `<defs>${kilau(kl)}</defs><rect x="3" y="3" width="196" height="230" rx="14" fill="var(--line)" fill-opacity=".4" stroke="var(--line-2)" stroke-width="2.4"/><rect x="4.5" y="4.5" width="193" height="227" rx="12.6" fill="#a5551c" fill-opacity="0"/><g></g><g></g><g></g>`; const [, latar, warnaGas, kilatan, wadah, kanan] = s.children;
    const W = kawanan(s, wadah, kl, {kotak: [6, 6, 196, 230], skala: .86, laju: 26, benih: 31}), punya = j => W.M.filter(m => m.j === j);
    // satu unit reaksi: p molekul pecah menjadi isi h, atau sebaliknya
    function maju(){ const q = R[k], P = punya(q.n), u = P[Math.floor(W.acak() * P.length)], lain = P.filter(m => m !== u).sort((m, n) => Math.hypot(m.x - u.x, m.y - u.y) - Math.hypot(n.x - u.x, n.y - u.y)).slice(0, q.p - 1), G = [u, ...lain], x = G.reduce((t, m) => t + m.x, 0) / G.length, y = G.reduce((t, m) => t + m.y, 0) / G.length; kilat(kilatan, x, y, D); G.forEach(W.buang); let i = 0; const n = q.h.reduce((t, h) => t + h[1], 0); q.h.forEach(([j, b]) => { for(let c = 0; c < b; c++, i++){ const f = 2 * Math.PI * i / n + .4; W.tambah(j, jepit(x + 11 * Math.cos(f), 18, 184), jepit(y + 11 * Math.sin(f), 18, 218), {vx: Math.cos(f), vy: Math.sin(f)}); } }); }
    function mundur(){ const q = R[k], u = punya(q.h[0][0])[0], G = []; q.h.forEach(([j, b]) => G.push(...punya(j).filter(m => !G.includes(m)).sort((m, n) => Math.hypot(m.x - u.x, m.y - u.y) - Math.hypot(n.x - u.x, n.y - u.y)).slice(0, b))); const x = u.x, y = u.y; kilat(kilatan, x, y, J); G.forEach(W.buang); for(let c = 0; c < q.p; c++) W.tambah(q.n, jepit(x + 24 * c, 20, 180), y); }
    function ubah(){ const mau = Math.round(a.v * 10 / R[k].p); while(unit < mau){ unit++; maju(); } while(unit > mau){ unit--; mundur(); } lukis(); }
    function lukis(){
      const q = R[k], b = unit * q.p, n = 10 - b + unit * q.h.reduce((t, h) => t + h[1], 0), al = b / 10; warnaGas.setAttribute('fill-opacity', k ? 0 : r1(100 * .4 * al) / 100); latar.setAttribute('fill-opacity', k ? .9 : .4);
      const baris = [[q.n, 10 - b, D], ...q.h.map(([j, c]) => [j, c * unit, J])];
      kanan.innerHTML = teks(281, 20, rs(q.r), 'style="font-size:14.5px"') + teks(232, 66, 'α =', warna(U, 'font-size:20px;font-style:italic')) + teks(283, 53, String(b), warna(J, 'font-size:17px')) + '<path d="M262 60H304" stroke="var(--ink)" stroke-width="1.8"/>' + teks(283, 78, '10', warna(D, 'font-size:17px')) + teks(333, 66, '= ' + desimal(al, 1), warna(U, 'font-size:17px')) + kecil(281, 98, 'terurai / mula-mula')
        + baris.map(([j, c, w], i) => kecil(216, 128 + 23 * i, rs(j), 'start', w) + teks(350, 128 + 23 * i, String(c), warna(w, 'text-anchor:end;font-size:16px'))).join('') + `<path d="M214 ${137 + 23 * (baris.length - 1)}H354" stroke="var(--line-2)" stroke-width="1.6"/>` + kecil(216, 158 + 23 * (baris.length - 1), 'jumlah', 'start', 'var(--ink)') + teks(350, 158 + 23 * (baris.length - 1), String(n), 'style="text-anchor:end;font-size:16px"');
      kata(b ? `<b>${b} dari 10</b> molekul ${rh(q.n)} terurai. Jumlah molekul seluruhnya menjadi ${n}.` : `Belum ada ${rh(q.n)} yang terurai. Geser untuk menguraikannya.`); lapor(isi, {k, al, n, H: unit * 3});
    }
    function atur(i){ k = i; pilih(i); unit = 0; a.r.step = R[i].langkah; a.v = 0; kilatan.innerHTML = ''; W.sebar(Array(10).fill(R[i].n)); lukis(); }
    atur(0);
  });
  misi('terurai', {separuh: x => x.k === 0 && x.al === .5, jumlah: x => x.k === 0 && x.n === 16, hidrogen: x => x.k === 1 && x.H === 6});
  /* ---------- 7. tekanan parsial: setiap gas menabrak dinding sendiri-sendiri ----------
     Volume dan suhunya tetap, jadi setiap 1 mol menyumbang 1,5 atm. Satu gambar molekul = 1 mol. */
  buat('parsial', isi => {
    const Z = [['N2', 'Nitrogen', D], ['O2', 'Oksigen', J], ['CO2', 'Karbon dioksida', H]], AWAL = [2, 0, 0], kl = id(), X1 = 156, Y1 = 233;
    const s = bidang(isi, 236, 'Kiri: tabung berisi molekul gas yang menabrak dinding. Tengah: manometer. Kanan: batang tekanan total yang tersusun dari tekanan tiap gas'), k = kendali(isi), G = Z.map(([z, n], i) => geser(k, n, [0, 4, 1, AWAL[i]], v => v + ' mol', () => ubah(i)));
    tombol(isi, ['↺', () => { G.forEach((g, i) => { g.v = AWAL[i]; }); isiUlang(); }]); const kata = kabar(isi); let kini = 0, dulu = [...AWAL];
    s.innerHTML = `<defs>${kilau(kl)}</defs><path d="M${X1} 46H172" stroke="#8f9bb0" stroke-width="9"/><rect x="3" y="3" width="${X1 - 3}" height="${Y1 - 3}" rx="14" fill="var(--line)" fill-opacity=".5" stroke="var(--line-2)" stroke-width="2.4"/><g></g><g></g><g></g>`; const [, , , ketukan, wadah, kanan] = s.children;
    const W = kawanan(s, wadah, kl, {kotak: [6, 6, X1 - 3, Y1 - 3], skala: .95, laju: 52, benih: 41, langkah});
    // tanda di dinding, tepat di tempat molekulnya menabrak
    const ketuk = (x, y, tegak, w) => { const r = unsur('rect', {x: r1(tegak ? x - 3 : x - 11), y: r1(tegak ? y - 11 : y - 3), width: tegak ? 6 : 22, height: tegak ? 22 : 6, rx: 3, fill: w}, ketukan); r.animate([{opacity: 1}, {opacity: 0}], {duration: 900}).onfinish = () => r.remove(); };
    function langkah(dt){ const [x0, y0, x1, y1] = W.K.kotak; for(const m of W.M){ m.tunda = (m.tunda || 0) - dt; if(m.tunda > 0) continue; const e = .05, w = Z.find(z => z[0] === m.j)[2], kiri = m.x < x0 + m.r + e, kn = m.x > x1 - m.r - e, atas = m.y < y0 + m.r + e, bawah = m.y > y1 - m.r - e; if(kiri || kn) ketuk(kiri ? 4 : X1, m.y, true, w); if(atas || bawah) ketuk(m.x, atas ? 4 : Y1, false, w); if(kiri || kn || atas || bawah) m.tunda = .35; } }
    function isiUlang(){ dulu = G.map(g => g.v); kini = 0; W.sebar(Z.flatMap(([z], i) => Array(dulu[i]).fill(z))); lukis(); }
    function ubah(i){ const z = Z[i][0]; while(dulu[i] < G[i].v){ dulu[i]++; W.tambah(z, 24, 24 + 180 * W.acak(), {vx: 1.1, vy: W.acak() - .5}); } while(dulu[i] > G[i].v){ dulu[i]--; W.buang(W.M.find(m => m.j === z)); } kini = i; lukis(); }
    function lukis(){
      const n = G.map(g => g.v), N = n.reduce((a, b) => a + b, 0), P = 1.5 * N, T = 226, X = 251; let y = T, o = '';
      n.forEach((m, i) => { if(!m) return; const h = 16 * m; o += `<rect x="${X}" y="${y - h + .8}" width="24" height="${h - 1.6}" rx="3" fill="${Z[i][2]}"/>` + kecil(X + 29, y - h / 2 + 4.8, `${rs(Z[i][0])} ${desimal(1.5 * m, 1)} atm`, 'start', Z[i][2]); y -= h; });
      kanan.innerHTML = manometer(163, 4, .84, P, 18, 'atm') + kecil(205, 112, 'total', 'middle') + teks(205, 132, desimal(P, 1) + ' atm', 'style="font-size:17px"') + kecil(205, 178, 'semua gas') + teks(205, 198, N + ' mol', 'style="font-size:15px"') + (N ? `<path d="M${X - 4} ${y}H${X - 9}V${T}H${X - 4}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` : '') + `<path d="M${X - 6} ${T + .8}H${X + 25}" stroke="var(--ink)" stroke-width="1.6"/>` + o;
      const ada = n.filter(v => v).length, q = Z[kini], b = n[kini]; const bagian = i => `<b>${desimal(1.5 * n[i], 1)} atm</b>`;
      kata(!N ? 'Tabungnya kosong. Isi dengan gas.' : ada === 1 ? `Isinya hanya ${rh(Z[n.findIndex(v => v)][0])}, jadi seluruh tekanannya berasal dari gas itu.` : kini && n[0] ? `Tekanan totalnya ${desimal(P, 1)} atm. Bagian ${rh('N2')} tetap ${n[0]} mol, jadi tekanannya ${n[0] === 2 ? 'tetap ' : ''}${bagian(0)}.` : b ? `${rh(q[0])}: ${b} dari ${N} mol, jadi tekanannya ${b}/${N} × ${desimal(P, 1)} atm = ${bagian(kini)}.` : 'Setiap gas menabrak dinding sendiri-sendiri.');
      lapor(isi, {n, P});
    }
    isiUlang();
  });
  misi('parsial', {oksigen: x => x.n[0] === 2 && x.P === 6 && !x.n[2], sama: x => x.n[0] > 0 && x.n.every(v => v === x.n[0]), separuh: x => x.n[0] > 0 && x.n[1] > 0 && x.n[2] === x.n[0] + x.n[1]});
  /* ---------- 8. dari Kc ke Kp: setiap molekul gas membawa satu RT ---------- */
  buat('delta-n', isi => {
    // a: pereaksi, b: hasil reaksi. Satu anggota satu molekul; bintang = zat padat, tidak membawa RT
    const R = [{n: 'NO2', r: 'N2O4(g) ⇌ 2NO2(g)', a: ['N2O4'], b: ['NO2', 'NO2']}, {n: 'HI', r: 'H2(g) + I2(g) ⇌ 2HI(g)', a: ['H2', 'I2'], b: ['HI', 'HI']}, {n: 'NH3', r: 'N2(g) + 3H2(g) ⇌ 2NH3(g)', a: ['N2', 'H2', 'H2', 'H2'], b: ['NH3', 'NH3']}, {n: 'CO', r: 'C(s) + CO2(g) ⇌ 2CO(g)', a: ['C*', 'CO2'], b: ['CO', 'CO']}], RGAS = .082, kl = id();
    const pilih = segmen(isi, 'Reaksi', R.map(q => rh(q.n)), i => atur(i)), s = bidang(isi, 232, 'Pecahan berisi RT: di atas garis untuk setiap molekul hasil reaksi, di bawah garis untuk setiap molekul pereaksi'); s.style.marginTop = '12px';
    const suhu = geser(kendali(isi), 'Suhu', [200, 1000, 50, 300], v => tulis(v) + ' K', lukis), [coretlah] = tombol(isi, ['Coret sepasang RT', () => { coret++; lukis(); }, 1], ['↺', () => atur(k)]), angka = hasil(isi, ['RT', 'K<sub style="line-height:0">p</sub> dibagi K<sub style="line-height:0">c</sub>']), kata = kabar(isi); let k = 0, coret = 0;
    const gas = L => L.filter(z => !z.endsWith('*')).length, tetapan = h => `K<tspan dy="4" font-size=".7em">${h}</tspan><tspan dy="-4">\u200b</tspan>`;
    const arang = (x, y) => `<path d="M${x - 17} ${y + 8}L${x - 13} ${y - 7}L${x - 1} ${y - 12}L${x + 14} ${y - 6}L${x + 17} ${y + 6}L${x + 5} ${y + 12}Z" fill="#3b4150" stroke="#1d212b" stroke-width="1.4" stroke-linejoin="round"/><path d="M${x - 13} ${y - 7}L${x + 1} ${y - 2}L${x + 14} ${y - 6}M${x + 1} ${y - 2}L${x + 5} ${y + 12}" fill="none" stroke="#7b8498" stroke-width="1.2"/>`;
    function lukis(){
      const q = R[k], A = gas(q.a), B = gas(q.b), pasang = Math.min(A, B), sisa = B - A, habis = coret >= pasang, RT = RGAS * suhu.v, kali = RT ** Math.abs(sisa);
      const deret = (L, atas) => { let g = 0; return L.map((z, i) => { const x = 232 + (i - (L.length - 1) / 2) * 60, padat = z.endsWith('*'), y = atas ? 86 : 134, ym = atas ? 60 : 188, w = atas ? J : D, hilang = !padat && g++ < coret; return (padat ? arang(x, ym - 8) + kecil(x, 152, 'padat') : molekul(kl, z, x, ym, 1.5, z === 'HI' ? -12 : 0) + `<g opacity="${hilang ? .38 : 1}"><rect x="${x - 23}" y="${y}" width="46" height="28" rx="8" fill="${w}"/><text x="${x}" y="${y + 20}" font-size="17" font-weight="800" font-style="italic" text-anchor="middle" fill="#fff">RT</text></g>` + (hilang ? `<path d="M${x - 25} ${y + 27}L${x + 25} ${y + 1}" stroke="${BURUK}" stroke-width="3.4" stroke-linecap="round"/>` : '')); }).join(''); };
      s.innerHTML = `<defs>${kilau(kl)}</defs>` + teks(180, 20, rs(q.r)) + teks(50, 130, `${tetapan('p')} = ${tetapan('c')} ×`, warna(U, 'font-size:19px;font-style:italic')) + `<path d="M106 124H358" stroke="var(--ink)" stroke-width="2"/>` + deret(q.b, true) + deret(q.a, false)
        + (habis ? teks(232, 226, sisa ? `Δn = ${B} − ${A} = ${sisa < 0 ? '−' : ''}${Math.abs(sisa)}` : `Δn = ${B} − ${A} = 0`, warna(U, 'font-size:16px')) : '');
      coretlah.classList.toggle('hidden', habis); angka(desimal(RT, 1), !habis ? '…' : sisa < 0 ? '1/' + desimal(kali, 0) : desimal(kali, 1));
      kata(!habis ? coret ? 'Masih ada yang berpasangan. Coret lagi.' : `Setiap molekul gas membawa satu <b>RT</b>, karena P = [ ] × RT.${k === 3 ? ' Karbonnya padat, jadi tidak membawa apa-apa.' : ''}` : sisa > 0 ? `Tersisa ${sisa} RT <b>di atas</b>, jadi K<sub style="line-height:0">p</sub> = ${desimal(kali, 1)} × K<sub style="line-height:0">c</sub>.` : sisa < 0 ? `Tersisa ${-sisa} RT <b>di bawah</b>, jadi K<sub style="line-height:0">c</sub> dibagi ${desimal(RT, 1)} dua kali.` : `Semua RT habis tercoret. <b>K<sub style="line-height:0">p</sub> = K<sub style="line-height:0">c</sub></b> pada suhu berapa pun.`, habis ? 'ok' : ''); lapor(isi, {k, habis, sisa, T: suhu.v});
    }
    function atur(i){ k = i; pilih(i); coret = 0; lukis(); }
    atur(0);
  });
  misi('delta-n', {suhu: x => x.k === 0 && x.habis && x.T === 400, habis: x => x.habis && !x.sisa, bawah: x => x.habis && x.sisa < 0});
  /* ---------- 9. kartu reaksi: dibalik, dikali, dijumlahkan ----------
     Setiap kartu {zat: koefisien}, pereaksi negatif. m = pengali, b = 1 kalau dibalik. */
  buat('kartu-k', isi => {
    const S = {SO2: -1, O2: -.5, SO3: 1}, R = [{t: {SO2: -2, O2: -1, SO3: 2}, c: [[S, 5]]}, {t: {SO3: -2, SO2: 2, O2: 1}, c: [[S, 5]]}, {t: {N2: -1, O2: -2, NO2: 2}, c: [[{N2: -1, O2: -1, NO: 2}, 2e-25], [{NO2: -2, NO: 2, O2: 1}, 1.6e-10]]}];
    const pilih = segmen(isi, 'Tujuan', R.map((_, i) => 'Tujuan ' + (i + 1)), i => atur(i)), s = bidang(isi, 262, 'Di atas: reaksi yang dituju. Di tengah: kartu reaksi yang K-nya sudah diketahui. Di bawah: hasil penjumlahan kartu dan K-nya'); s.style.marginTop = '12px';
    const mana = segmen(isi, 'Kartu yang diubah', ['Kartu 1', 'Kartu 2'], i => { aktif = i; mana(i); lukis(); }), rel = isi.lastElementChild; rel.style.marginTop = '12px';
    tombol(isi, ['Balik', () => ubah(o => { o.b = 1 - o.b; return 'b'; })], ['Kali 2', () => ubah(o => { if(o.m > 2) return ''; o.m *= 2; return 'm'; })], ['Bagi 2', () => ubah(o => { if(o.m < 2) return ''; o.m /= 2; return 'd'; })], ['↺', () => atur(k)]); const kata = kabar(isi); let k = 0, aktif = 0, O = [];
    const sub = i => `K<tspan dy="4" font-size=".7em">${i}</tspan><tspan dy="-4">\u200b</tspan>`, bil = v => v === .5 ? '½' : v === 1 ? '' : desimal(v, 1), suku = (z, v) => `${bil(v)}${rs(z)}`;
    const persamaan = (kiri, kanan, coret = []) => [kiri, kanan].map(L => L.map(([z, v]) => coret.includes(z) ? `<tspan fill="${SAMAR}" text-decoration="line-through">${suku(z, v)}</tspan>` : suku(z, v)).join(' + ')).join(' ⇌ ');
    const sisi = o => Object.entries(o).filter(([, v]) => v < 0).map(([z, v]) => [z, -v]), kanannya = o => Object.entries(o).filter(([, v]) => v > 0), rumus = o => persamaan(sisi(o), kanannya(o));
    const hasilKartu = ([z], o) => Object.fromEntries(Object.entries(z).map(([a, v]) => [a, v * o.m * (o.b ? -1 : 1)])), tetapan = ([, K], o) => K ** (o.m * (o.b ? -1 : 1)), lambang = (i, o) => { const p = sub(i + 1) + (o.m > 1 ? `<tspan dy="-6" font-size=".7em">${o.m}</tspan><tspan dy="6">\u200b</tspan>` : ''); return o.b ? '1/' + p : p; };
    function hitung(){ const q = R[k], kiri = {}, kanan = {}; q.c.forEach((c, i) => { const h = hasilKartu(c, O[i]); sisi(h).forEach(([z, v]) => { kiri[z] = (kiri[z] || 0) + v; }); kanannya(h).forEach(([z, v]) => { kanan[z] = (kanan[z] || 0) + v; }); }); const bersih = {}; [...new Set([...Object.keys(kiri), ...Object.keys(kanan)])].forEach(z => { const v = (kanan[z] || 0) - (kiri[z] || 0); if(v) bersih[z] = v; });
      const cocok = Object.keys(q.t).length === Object.keys(bersih).length && Object.entries(q.t).every(([z, v]) => bersih[z] === v); return {kiri: Object.entries(kiri), kanan: Object.entries(kanan), coret: Object.keys(kiri).filter(z => kanan[z]), bersih, cocok, K: q.c.reduce((t, c, i) => t * tetapan(c, O[i]), 1)}; }
    function lukis(balik = -1){
      const q = R[k], h = hitung(), dua = q.c.length > 1; rel.classList.toggle('hidden', !dua);
      const kartu = q.c.map((c, i) => { const y = dua ? 50 + 64 * i : 74, o = O[i], asli = !o.b && o.m === 1; return `<g class="krt"><rect x="1.5" y="${y}" width="357" height="58" rx="11" fill="var(--surface)" stroke="${dua && i === aktif ? U : 'var(--line-2)'}" stroke-width="${dua && i === aktif ? 3 : 2}"/>` + teks(180, y + 23, rumus(hasilKartu(c, o)), 'style="font-size:16px"') + (asli ? teks(180, y + 47, `${sub(i + 1)} = ${ringkas(c[1])}`, warna(U, 'font-size:15px')) : teks(180, y + 47, `${lambang(i, o)} = ${ringkas(tetapan(c, o))}`, warna(U, 'font-size:15px'))) + '</g>'; }).join('');
      s.innerHTML = kecil(4, 17, 'tujuan', 'start') + teks(180, 34, rumus(q.t), warna(H, 'font-size:17px')) + kartu + `<rect x="1.5" y="184" width="357" height="76" rx="11" fill="${h.cocok ? U : 'var(--line)'}" fill-opacity="${h.cocok ? .13 : .4}"/>` + (dua ? teks(180, 202, persamaan(h.kiri, h.kanan, h.coret), 'style="font-size:14.5px;font-weight:600"') : kecil(180, 202, 'hasilnya')) + teks(180, 224, Object.keys(h.bersih).length ? rumus(h.bersih) : '…', warna(h.cocok ? H : 'var(--ink)', 'font-size:16px')) + teks(180, 249, `K = ${q.c.map((_, i) => lambang(i, O[i])).join(' × ')} = ${ringkas(h.K)}`, warna(U, 'font-size:16px'));
      if(balik >= 0 && !DIAM){ const g = s.querySelectorAll('.krt')[balik], y = dua ? 79 + 64 * balik : 103; g.style.transformOrigin = `180px ${y}px`; g.animate([{transform: 'scaleY(.06)'}, {transform: 'scaleY(1)'}], {duration: 260, easing: 'ease-out'}); }
      lapor(isi, {k, cocok: h.cocok}); return h;
    }
    function ubah(fn){ const i = R[k].c.length > 1 ? aktif : 0, a = fn(O[i]); if(!a){ kata('Koefisiennya sudah di batasnya.', 'no'); return; } const h = lukis(a === 'b' ? i : -1), apa = a === 'b' ? 'Reaksinya dibalik, jadi pembilang dan penyebutnya bertukar: K menjadi <b>1/K</b>.' : a === 'm' ? 'Semua koefisiennya dikali 2, jadi semua pangkatnya juga: K menjadi <b>K²</b>.' : 'Semua koefisiennya dibagi 2, jadi K diakarkan.'; kata(h.cocok ? R[k].c.length > 1 ? `Cocok! ${rh('2NO')} muncul di kiri dan kanan, jadi hilang. Reaksinya dijumlahkan, nilai K <b>dikalikan</b>.` : 'Cocok! ' + apa : apa, h.cocok ? 'ok' : ''); }
    function atur(i){ k = i; pilih(i); aktif = 0; mana(0); O = R[i].c.map(() => ({b: 0, m: 1})); lukis(); kata(i === 2 ? 'Jumlahkan dua kartu ini. Apa yang harus diubah dulu?' : 'Ubah kartunya sampai sama dengan tujuan.'); }
    atur(0);
  });
  misi('kartu-k', {satu: x => x.cocok && x.k === 0, dua: x => x.cocok && x.k === 1, tiga: x => x.cocok && x.k === 2});
  /* ---------- 10. Q dibanding K: ke mana reaksinya bergeser ----------
     10 satuan H₂ + I₂ ⇌ 2HI, K = 64 (sekitar 370 °C), jadi setimbang di 2 H₂, 2 I₂, dan 16 HI dari mana pun mulainya. */
  buat('q-k', isi => {
    const kl = id(), s = bidang(isi, 268, 'Wadah berisi molekul hidrogen, iodin, dan hidrogen iodida. Di bawahnya garis bilangan: penanda Q bergerak menuju K'), k = kendali(isi), awal = geser(k, 'HI di awal', [0, 10, 1, 4], v => `${2 * v} molekul`, pasang);
    const tebakan = tombol(isi, ['Ke kiri', () => jawab(-1)], ['Diam', () => jawab(0)], ['Ke kanan', () => jawab(1)], ['↺', () => pasang()]), kata = kabar(isi), X0 = 24, X1 = 336; let x = 4, jalan = false, arah = null, hutang = 0, lepasnya = 0;
    s.innerHTML = `<defs>${kilau(kl)}</defs><rect x="2" y="2" width="356" height="142" rx="14" fill="var(--line)" fill-opacity=".55" stroke="var(--line-2)" stroke-width="2.4"/><rect x="3.2" y="3.2" width="353.6" height="139.6" rx="12.8" fill="#7a2bb0" fill-opacity="0"/><g></g><g></g><g></g>`; const [, , ungu, kilatan, wadah, bawah] = s.children;
    const W = kawanan(s, wadah, kl, {kotak: [5, 5, 355, 141], skala: .84, laju: 30, benih: 17, langkah}), Q = x => x === 10 ? Infinity : (2 * x / (10 - x)) ** 2, tulisQ = q => q === Infinity ? '∞' : q >= 100 ? desimal(q, 0) : desimal(+q.toPrecision(2), 2), px = v => X0 + (X1 - X0) * v / 10;
    const dekat = (j, m) => W.M.filter(n => n.j === j && n !== m).sort((p, q) => Math.hypot(p.x - m.x, p.y - m.y) - Math.hypot(q.x - m.x, q.y - m.y))[0];
    // satu kejadian: H₂ + I₂ menjadi 2 HI, atau sebaliknya
    function kejadian(maju){ if(maju){ const a = W.M.find(m => m.j === 'I2'), b = dekat('H2', a); kilat(kilatan, a.x, a.y, D); W.ganti(a, 'HI'); W.ganti(b, 'HI'); b.x = jepit(a.x + 20, 18, 340); b.y = a.y; } else{ const a = W.M.find(m => m.j === 'HI'), b = dekat('HI', a); kilat(kilatan, a.x, a.y, J); W.ganti(a, 'I2'); W.ganti(b, 'H2'); b.x = jepit(a.x + 20, 18, 340); b.y = a.y; } }
    function langkah(dt){ if(!jalan) return; lepasnya += dt; if(lepasnya < .55) return; lepasnya = 0; const d = Math.sign(8 - x); if(!d){ jalan = false; selesai(); return; } kejadian(d > 0); x += d; lukis(); if(x === 8){ jalan = false; selesai(); } }
    function lukis(){
      const q = Q(x), a = 10 - x, b = 2 * x, m = px(x), kx = px(8); ungu.setAttribute('fill-opacity', r1(100 * .02 * a) / 100);
      bawah.innerHTML = teks(180, 166, `Q = ${siku('HI', 2)} / (${siku('H2')}${siku('I2')}) = ${b}² / (${a} × ${a}) = ${tulisQ(q)}`, warna(H, 'font-size:14.5px')) + `<path d="M${X0} 218H${X1}" stroke="var(--line-2)" stroke-width="6" stroke-linecap="round"/>` + (x === 8 ? '' : `<path d="M${r1(m)} 218H${r1(kx + (x < 8 ? -9 : 9))}" stroke="${H}" stroke-width="6" stroke-linecap="round" stroke-dasharray="1 11"/>`)
        + `<path d="M${kx} 204V232" stroke="${U}" stroke-width="4" stroke-linecap="round"/>` + teks(kx, 250, 'K = 64', warna(U, 'font-size:15px')) + kecil(X0, 246, '0') + kecil(X1, 246, '∞') + `<path d="M${r1(m)} 212l-9 -15h18Z" fill="${H}"/>` + teks(m, 192, 'Q', warna(H, 'font-size:16px')) + kecil(110, 246, 'hasil reaksi kurang', 'middle', D) + kecil(X1 - 2, 264, 'berlebih', 'end', J);
    }
    const benar = () => Math.sign(8 - awal.v), nama = {'-1': 'kiri', 0: 'diam', 1: 'kanan'};
    function pasang(){ x = awal.v; jalan = false; arah = null; lepasnya = 0; kilatan.innerHTML = ''; W.sebar([...Array(10 - x).fill('H2'), ...Array(10 - x).fill('I2'), ...Array(2 * x).fill('HI')]); tebakan.slice(0, 3).forEach(b => b.classList.remove('hidden')); lukis(); kata('Bandingkan Q dengan K. Ke mana reaksinya akan bergeser?'); lapor(isi, {}); }
    function jawab(d){ if(d !== benar()){ Alat.goyang(tebakan[d + 1]); kata(benar() > 0 ? 'Q masih di bawah 64. Hasil reaksinya kurang atau berlebih?' : benar() < 0 ? 'Q sudah melewati 64. Hasil reaksinya kurang atau berlebih?' : 'Berapa Q, dan berapa K?', 'no'); return; } arah = d; tebakan.slice(0, 3).forEach(b => b.classList.add('hidden')); if(!d || DIAM){ x = 8; if(d) W.sebar(['H2', 'H2', 'I2', 'I2', ...Array(16).fill('HI')]); lukis(); selesai(); return; } jalan = true; lepasnya = .3; kata(d > 0 ? '<b>Q &lt; K.</b> Hasil reaksinya masih kurang, jadi reaksi bergeser ke kanan …' : '<b>Q &gt; K.</b> Hasil reaksinya berlebih, jadi reaksi bergeser ke kiri …'); }
    function selesai(){ kata(arah ? `Q sudah sama dengan K, dan reaksinya <b>setimbang</b>. Ubah campuran awalnya, lalu tebak lagi.` : '<b>Q = K.</b> Campuran ini sudah setimbang sejak awal.', 'ok'); lapor(isi, {arah}); }
    pasang();
  });
  misi('q-k', {kanan: x => x.arah === 1, kiri: x => x.arah === -1, diam: x => x.arah === 0});
  /* ---------- 11. besi(III) tiosianat: zatnya ditambah atau diambil ----------
     Fe³⁺ + SCN⁻ ⇌ FeSCN²⁺, K = 140 per M. Konsentrasi dalam mM; mula-mula 5 mM Fe³⁺ dan 5 mM SCN⁻. NaOH mengendapkan sebagian Fe³⁺. Pengenceran diabaikan. */
  buat('tiosianat', isi => {
    const K = .14, KB = .42, N = {F: ['Fe^3+', D], S: ['SCN^−', H], P: ['FeSCN^2+', J]}, kl = id(), s = bidang(isi, 252, 'Kiri: tabung reaksi berisi larutan merah, dan tabung pembanding dengan warna semula. Kanan: grafik konsentrasi terhadap waktu, dan batang Q dibanding K');
    const B = tombol(isi, ['+ ' + rh('Fe^3+'), () => beri('F')], ['+ ' + rh('SCN^−'), () => beri('S')], ['+ NaOH', () => beri('N')], ['↺', ulang]), kata = kabar(isi); B.forEach(b => { b.style.padding = '8px 10px'; });
    // kesetimbangan dari jumlah total Fe dan SCN
    const eq = (f, c) => { const b = f + c + 1 / K; return (b - Math.sqrt(b * b - 4 * f * c)) / 2; }, P0 = eq(5, 5), pekat = p => .12 + .85 * (1 - Math.exp(-p / 2)); let c, G, tanda, T, aksi, beres, endap, henti = () => {};
    const tabung = (x, w, y0, dasar, muka, p, e) => { const r = w / 2; return `<clipPath id="${kl}${x}"><path d="M${x - r} ${muka}H${x + r}V${dasar - r}a${r} ${r} 0 0 1 -${w} 0Z"/></clipPath><g clip-path="url(#${kl}${x})"><rect x="${x - r}" y="${muka}" width="${w}" height="${dasar - muka}" fill="#f0c56a"/><rect x="${x - r}" y="${muka}" width="${w}" height="${dasar - muka}" fill="#a80f1a" fill-opacity="${r1(100 * pekat(p)) / 100}"/>${e ? `<ellipse cx="${x}" cy="${dasar + 4}" rx="${r}" ry="${12 + 7 * e}" fill="#7a3f16"/>` : ''}</g><path d="M${x - r - 4} ${y0}H${x + r + 4}M${x - r} ${y0}V${dasar - r}a${r} ${r} 0 0 0 ${w} 0V${y0}" fill="none" stroke="#7f98a8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M${x - r + 7} ${muka + 8}V${dasar - r}" stroke="#fff" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/>`; };
    s.innerHTML = '<g></g><g></g><g></g>'; const [kiri, tetes, kanan] = s.children, Q = () => c.P / (c.F * c.S);
    const A = {x0: 182, y0: 142, x1: 357, y1: 26, fy: v => 142 - 108 * v / 12, ty: [[5, '5'], [10, '10']], nx: 'waktu'};
    function lukis(){
      const t0 = Math.max(-3, T - 20), fx = t => A.x0 + (A.x1 - 8 - A.x0) * (t - t0) / 23, V = G.filter(g => g[0] >= t0), q = Q(), dekat = Math.abs(q / K - 1) < .03, lb = v => Math.min(118, 62 * v / K);
      kiri.innerHTML = tabung(46, 62, 84, 224, 116, c.P, endap) + tabung(116, 28, 120, 224, 136, P0, 0) + kecil(46, 246, 'sekarang', 'middle', 'var(--ink)') + kecil(116, 246, 'semula');
      kanan.innerHTML = kecil(268, 13, ['F', 'S', 'P'].map(z => kata2(rs(N[z][0]), N[z][1])).join('   ')) + sumbu(A) + kecil(178, 24, 'mM', 'end') + tanda.filter(t => t >= t0).map(t => `<path d="M${r1(fx(t))} 28V142" stroke="${SAMAR}" stroke-width="1.4" stroke-dasharray="3 4"/>`).join('') + ['F', 'S', 'P'].map((z, i) => jejak(V.map(g => [fx(g[0]), A.fy(Math.min(12, g[i + 1]))]), N[z][1], i === 1 ? 'stroke-dasharray="7 4" stroke-linecap="butt"' : '')).join('')
        + [['K', K, U, 180], ['Q', q, H, 204]].map(([n, v, w, y]) => teks(188, y + 12, n, warna(w, 'font-size:16px')) + `<rect x="202" y="${y}" width="${r1(lb(v))}" height="15" rx="4" fill="${w}"/>`).join('') + kecil(268, 244, dekat ? 'Q = K, setimbang' : q < K ? 'Q &lt; K, ke kanan' : 'Q &gt; K, ke kiri', 'middle', 'var(--ink)');
    }
    const catat = () => { G.push([T, c.F, c.S, c.P]); if(G.length > 900) G.shift(); };
    function beri(z){
      if(z !== 'N' && c[z] > 8.4){ kata('Larutannya sudah sangat pekat. Tekan ↺ untuk mulai lagi.', 'no'); return; } if(z === 'N' && c.F < .8){ kata(`${rh('Fe^3+')} hampir habis, jadi tidak ada lagi yang bisa diendapkan.`, 'no'); return; }
      henti(); catat(); aksi = z; beres = false; const n = z === 'N' ? 'Fe^3+' : N[z][0]; if(z === 'N'){ c.F *= .4; endap = Math.min(3, endap + 1); } else c[z] += 3; tanda.push(T); catat(); lukis();
      kata(z === 'N' ? `NaOH mengendapkan ${rh(n)}, jadi Q naik melewati K. Reaksi bergeser <b>ke kiri</b>.` : `${rh(n)} melonjak, jadi Q turun di bawah K. Reaksi bergeser <b>ke kanan</b>.`); lapor(isi, {});
      const selesai = () => { tetes.innerHTML = ''; beres = true; lukis(); kata(z === 'N' ? 'Setimbang lagi, dan warnanya <b>lebih pudar</b>.' : `Setimbang lagi, dan larutannya <b>lebih merah</b>. Tambahan ${rh(n)} tidak habis: grafiknya tetap lebih tinggi daripada sebelum ditambah.`, 'ok'); lapor(isi, {aksi, beres, pudar: c.P < .85 * P0}); };
      const maju = dt => { const d = KB * (K * c.F * c.S - c.P) * dt; c.F -= d; c.S -= d; c.P += d; T += dt; }; if(DIAM){ for(let i = 0; i < 120; i++){ maju(.05); catat(); } selesai(); return; }
      let lalu = 0; const cat = z === 'F' ? '#c98a2a' : '#a9c8dc'; henti = gerakkan(6, t => { const dt = Math.min(.1, t - lalu); lalu = t; maju(dt); catat(); const f = t / .5; tetes.innerHTML = t < 1.1 ? gambar('pipet', 34, -26 - 40 * jepit((t - .6) / .5, 0, 1), 24, 96, `opacity="${r1(10 * jepit((1.1 - t) / .3, 0, 1)) / 10}"`) + (f < 1 ? `<path d="M46 ${r1(72 + 40 * f * f)}q-5 8 0 12q5 -4 0 -12Z" fill="${cat}" stroke="rgba(20,24,40,.35)" stroke-width=".8"/>` : '') : ''; lukis(); }, selesai);
    }
    function ulang(){ henti(); tetes.innerHTML = ''; c = {F: 5 - P0, S: 5 - P0, P: P0}; T = 0; endap = 0; tanda = []; aksi = ''; beres = false; G = [[-3, c.F, c.S, c.P], [0, c.F, c.S, c.P]]; lukis(); kata('Setimbang. Tambahkan sesuatu, lalu perhatikan warna dan grafiknya.'); lapor(isi, {}); }
    ulang();
  });
  misi('tiosianat', {besi: x => x.beres && x.aksi === 'F', lain: x => x.beres && x.aksi === 'S', pudar: x => x.beres && x.pudar});
})();
