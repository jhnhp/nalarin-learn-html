/* Isi pelajaran (blok di bab.json) menjadi HTML, beserta ikon dan tautan yang dipakai semua halaman.
   Dipakai di dua tempat supaya tampilannya selalu sama: js/bab.js di browser, dan
   scripts/bangun.js saat membuat halaman siap terbit. Karena itu berkas ini hanya mengolah
   teks dan tidak boleh menyentuh document atau window. Tombolnya diurus js/pelajaran.js. */
const Blok = (() => {
  const I = typeof Ikon !== 'undefined' ? Ikon : require('./ikon.js');   // Node memuatnya sendiri

  // diisi pemakainya lewat Blok.atur({...})
  const K = {
    akar: '',            // awalan alamat ke folder utama situs: '' atau '../../../../'
    jadi: false,         // true di situs hasil bangun: tautan menuju belajar/<bab>/<pelajaran>.html
    bersih: x => x,      // penyaring HTML
    rumus: x => x,       // perapi rumus; di browser rumus dirapikan setelah halaman tampil
    ukuran: () => '',    // atribut width dan height gambar, supaya halaman tidak melompat saat dimuat
  };
  const atur = o => Object.assign(K, o);

  const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const enc = path => path.split('/').map(encodeURIComponent).join('/');

  /* ---------- tautan ---------- */
  const slug = s => s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  // "Kelas11/Fisika/01 Vektor" → belajar/kelas11/fisika/01-vektor/<pelajaran>.html
  const alamat = (id, lesson) => 'belajar/' + id.split('/').map(slug).join('/') + '/' + (lesson ? lesson + '.html' : '');
  const babUrl = (id, lesson) => K.akar + (K.jadi ? alamat(id, lesson) : 'bab.html?bab=' + encodeURIComponent(id) + (lesson ? '&p=' + encodeURIComponent(lesson) : ''));
  const courseUrl = (kelas, mapel, kel) => K.akar + 'index.html?kelas=' + encodeURIComponent(kelas) + (kel ? '&kelompok=' + encodeURIComponent(kel) : '') + (mapel ? '&mapel=' + encodeURIComponent(mapel) : '');
  // Bab dengan beberapa paket soal → halaman pilih paket di Nalarin Kuis; satu kuis → langsung ke kuisnya.
  const kuisLink = list => K.akar + 'Kuis/index.html?' + (list.length > 1 ? 'bab=' + enc(list[0].path.split('/').slice(0, -1).join('/')) : 'kuis=' + enc(list[0].path));
  const PAKET_RE = /\s*\(Paket \d+\)\s*$/i;
  const samaJudul = list => list.every(k => (k.title || '').replace(PAKET_RE, '') === (list[0].title || '').replace(PAKET_RE, ''));
  const jenisIsi = list => samaJudul(list) ? 'paket soal' : 'kuis';           // "3 paket soal" atau "7 kuis"
  const paketInfo = list => list.length + ' ' + jenisIsi(list) + (new Set(list.map(k => k.questions)).size === 1 ? ' · ' + list[0].questions + ' soal per ' + (samaJudul(list) ? 'paket' : 'kuis') : '');
  // TKA SMA dibagi: mapel wajib dan mapel pilihan (kelas lain tidak dibagi)
  const TKA_WAJIB = ['Matematika', 'Bahasa Indonesia', 'Bahasa Inggris'];
  const kelompokOf = (kelas, mapel) => kelas === 'TKA SMA' ? (TKA_WAJIB.includes(mapel) ? 'Wajib' : 'Pilihan') : '';
  const kelasLabel = (kelas, mapel) => (kelas + ' ' + kelompokOf(kelas, mapel)).trim();   // "TKA SMA Wajib"

  /* ---------- ikon ---------- */
  const IKON = {
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    moon: '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    right: '<path d="M9 18l6-6-6-6"/>',
    left: '<path d="M15 18l-6-6 6-6"/>',
    arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    book: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 21V5"/>',
    play: '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/>',
    playfill: '<path d="M7 4.5v15l13-7.5z"/>',
    sim: '<path d="M6 12h4M8 10v4M15 11h.01M18 13h.01"/><rect x="2" y="6" width="20" height="12" rx="6"/>',
    pencil: '<path d="M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4"/>',
    check: '<path d="M4 12l5 5L20 6"/>',
    bulb: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    alert: '<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>',
    sigma: '<path d="M18 5H6l6 7-6 7h12"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
    max: '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    heart: '<path d="M12 20s-7.5-4.6-9.2-9.4C1.7 7.3 4 4 7.4 4c2 0 3.6 1.1 4.6 2.7C13 5.1 14.6 4 16.6 4 20 4 22.3 7.3 21.2 10.6 19.5 15.4 12 20 12 20z"/>',
    ext: '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    download: '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    quiz: '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
    users: '<path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="10" cy="7" r="4"/><path d="M20 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    printer: '<path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
    history: '<circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 15"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8M3.6 15h16.8M12 3a14 14 0 0 0 0 18M12 3a14 14 0 0 1 0 18"/>',
    alur: '<rect x="8" y="3" width="8" height="5" rx="1.5"/><path d="M12 8v5M9.5 11l2.5 2.5L14.5 11"/><rect x="8" y="16" width="8" height="5" rx="1.5"/>',
  };
  const ic = (name, style) => `<svg class="i"${style ? ` style="${style}"` : ''}><use href="#i-${name}"/></svg>`;
  // gambar semua ikon (atau hanya yang disebut); ditaruh sekali di awal <body>
  const sprite = nama => `<svg id="ikon" width="0" height="0" style="position:absolute" aria-hidden="true">${(nama || Object.keys(IKON)).map(n => `<symbol id="i-${n}" viewBox="0 0 24 24">${IKON[n]}</symbol>`).join('')}</svg>`;

  // ikon berwarna dari assets/ikon.svg (lihat js/ikon.js)
  const ikonMapel = m => I.svg(I.mapel(m), K.akar + 'assets/ikon.svg');
  const ikonGrup = nama => { const g = I.grup(nama); return g && {nama: g, svg: I.svg(g, K.akar + 'assets/ikon.svg')}; };
  const ikonBab = (b, kelas) => I.kotak(I.bab(b.title, b.mapel), K.akar + 'assets/ikon.svg', kelas);

  // jenis pelajaran: ikon dan label
  const KIND = {
    artikel:  {icon: 'book',   label: 'Artikel'},
    video:    {icon: 'play',   label: 'Video'},
    simulasi: {icon: 'sim',    label: 'Simulasi'},
    latihan:  {icon: 'pencil', label: 'Latihan'},
  };
  const kindOf = k => KIND[k] || KIND.artikel;

  /* ---------- teks di dalam blok ---------- */
  // Sel tabel satuan dan simbol yang memuat \, ^, atau _ tanpa pembatas dianggap rumus (materi lama).
  const SEL = /(<td\b[^>]*>)([\s\S]*?)(<\/td>)/gi;
  function bungkusSel(html){
    const bungkus = (semua, buka, isi, tutup) => {
      const t = isi.trim();
      return /[\\^_]/.test(t) && !/\\\(|\\\[|\$/.test(t) ? buka + '\\(' + t + '\\)' + tutup : semua;
    };
    return html.replace(/<table\b[^>]*\bvar-table\b[\s\S]*?<\/table>/gi, t => t.replace(SEL, bungkus))
      .replace(SEL, (semua, buka, isi, tutup) => /class="[^"]*\b(unit|sym)\b/.test(buka) ? bungkus(semua, buka, isi, tutup) : semua);
  }
  // Alamat relatif dihitung dari folder bab, tautan ke pelajaran lain mengikuti bentuk alamat situs, tautan luar dibuka di tab baru.
  const asset = (src, b) => /^(https?:)?\/\//i.test(src) ? src : src.startsWith('/') ? K.akar + src.slice(1) : K.akar + 'materi/' + enc(b.id) + '/' + enc(src);
  function tautan(html, b){
    return html.replace(/(<a\b[^>]*?\shref=")([^"]*)("[^>]*>)/gi, (_, awal, h, akhir) => {
      h = h.replace(/&amp;/g, '&');
      if(/^https?:/i.test(h)) return awal + esc(h) + akhir.replace(/>$/, ' target="_blank" rel="noopener">');
      if(h.startsWith('bab.html?')){ const q = new URLSearchParams(h.slice(9)); h = babUrl(q.get('bab') || b.id, q.get('p')); }
      else if(/^index\.html/.test(h)) h = K.akar + h;
      else if(!/^(mailto:|#)/.test(h)) h = asset(h, b);
      return awal + esc(h) + akhir;
    }).replace(/(<img\b[^>]*?\ssrc=")([^"]*)(")/gi, (_, awal, s, akhir) => awal + esc(asset(s.replace(/&amp;/g, '&'), b)) + akhir + ' loading="lazy"');
  }
  /* Peramban boleh memindahkan tanda baca atau satuan di samping rumus ke baris berikutnya, sehingga
     titik atau "m" berdiri sendiri. Karena itu keduanya dibungkus bersama rumusnya. */
  const RUMUS = /\\\((?:(?!\\\))[^])*\\\)|\$[^$]+\$/.source;
  const DASAR = '(?:[kcdmµGM]?(?:m|g|L|N|J|W|Pa|Hz|V|A|Ω|mol|C|T|H|F|eV|B)|TB|s|K|°C|jam|menit)[²³]?';
  const SATUAN = `${DASAR}(?:/${DASAR})?(?![\\p{L}\\d/])`;
  const TANDA = '[.,;:!?)”"%]';
  const NEMPEL = new RegExp(`\\$\\$[^]*?\\$\\$|[(“"]*(${RUMUS})(?:[ \u00a0]${SATUAN})?${TANDA}*`, 'gu');
  const SETELAH_TAG = new RegExp(`(\\\\\\)|\\$)(${TANDA}*)((?:</(?:b|i|em|strong|span|u|mark|small)>)+)(${TANDA}+)`, 'g');   // \(x\)</b>. → \(x\).</b>
  const rapat = html => !/\\\(|\$/.test(html) ? html : html.replace(SETELAH_TAG, '$1$2$4$3').split(/(<[a-zA-Z/!][^>]*>)/)
    .map((s, i) => i % 2 ? s : s.replace(NEMPEL, (m, rumus) => !rumus || m === rumus ? m : `<span class="nb">${m}</span>`)).join('');
  /* KaTeX memotong rumus setelah setiap =, +, dan −, lalu peramban turun baris di potongan mana pun yang penuh.
     Potongan satu ruas disatukan (span.ruas) supaya rumus panjang turun setelah = atau panah dulu, bukan di
     tengah (a + b), dan <wbr> di antaranya menandai tempat yang boleh dipatahkan: tanpa itu titik atau satuan
     setelah rumus bisa jatuh sendirian ke baris baru.
     hubung[i]: potongan ke-i berakhir dengan lambang hubungan? Hasil: [awal, akhir) tiap bagian. */
  function ruas(hubung){
    const o = []; let awal = 0;
    hubung.forEach((h, i) => { if(h || i === hubung.length - 1){ o.push([awal, i + 1]); awal = i + 1; } });
    return o.length > 1 ? o : hubung.map((h, i) => [i, i + 1]);
  }
  const isi = (html, b) => K.rumus(rapat(tautan(bungkusSel(K.bersih(String(html ?? ''))), b)));
  // judul: teks biasa, boleh memuat rumus dan <sub>/<sup>
  const judul = t => K.rumus(rapat(esc(t).replace(/&lt;(\/?su[bp])&gt;/g, '<$1>')));

  /* ---------- blok ---------- */
  const KARTU = {
    rumus: ['sigma', 'Rumus'],
    tips: ['bulb', 'Tips'],
    awas: ['alert', 'Hati-hati'],
    info: ['info', 'Ingat'],
    konteks: ['globe', 'Penerapan Konsep di Dunia Nyata'],
    sejarah: ['history', 'Kilas Balik Sejarah'],
    definisi: ['book', 'Definisi Konseptual'],
  };
  const kepala = (ikon, teks) => `<div class="ct">${ic(ikon, 'width:16px;height:16px')}<span>${judul(teks)}</span></div>`;

  const BLOK = {
    h: bl => { const t = bl.level === 3 ? 'h3' : 'h2'; return `<${t}>${judul(bl.text)}</${t}>`; },
    heading: (bl, b) => BLOK.h(bl, b),
    text: (bl, b) => `<div class="prose">${isi(bl.html, b)}</div>`,
    image(bl, b){
      const lebar = bl.width ? ` style="width:${esc(typeof bl.width === 'number' ? bl.width + 'px' : bl.width)}"` : '';
      return `<figure class="img${bl.asli ? ' asli' : ''}"><img src="${esc(asset(bl.src, b))}" alt="${esc(bl.alt)}" loading="lazy"${K.ukuran(bl.src, b)}${lebar}>${bl.caption ? `<figcaption>${isi(bl.caption, b)}</figcaption>` : ''}</figure>`;
    },
    callout(bl, b){
      const jenis = KARTU[bl.variant] ? bl.variant : 'info';
      return `<div class="callout prose ${jenis}">${kepala(KARTU[jenis][0], bl.title || KARTU[jenis][1])}<div class="prose">${isi(bl.html, b)}</div></div>`;
    },
    // urutan kejadian dari atas ke bawah; cabang = akibat yang terjadi bersamaan di akhir
    alur(bl, b){
      const li = (bl.items || []).map(x => `<li${x.penting ? ' class="penting"' : ''}>${isi(x.html, b)}</li>`);
      if(bl.cabang && bl.cabang.length) li.push(`<li class="cabang"><ul>${bl.cabang.map(x => `<li>${isi(x, b)}</li>`).join('')}</ul></li>`);
      return `<div class="callout prose bagan">${kepala('alur', bl.title || 'Urutannya')}<ol class="alur">${li.join('')}</ol></div>`;
    },
    // pemutar YouTube baru dimuat setelah diklik (youtube-nocookie)
    video(bl, b){
      const id = /^[A-Za-z0-9_-]{11}$/.test(String(bl.youtube || '')) ? bl.youtube : '';
      if(!id) return '<p class="muted">ID video YouTube tidak valid.</p>';
      const mulai = Number(bl.start) >= 0 ? Math.floor(Number(bl.start)) : 0;
      return `<div><div class="video"><button type="button" data-video="${id}" data-mulai="${mulai || 0}" aria-label="Putar video: ${esc(bl.title)}" style="background-image:url(https://i.ytimg.com/vi/${id}/hqdefault.jpg)"><span class="play"><svg class="i"><use href="#i-playfill"/></svg></span><span class="vt"><span>${esc(bl.title)}</span><small>${bl.channel ? 'YouTube · ' + esc(bl.channel) : 'YouTube'}</small></span></button></div>${bl.note ? `<p class="vnote" style="margin-top:8px">${isi(bl.note, b)}</p>` : ''}</div>`;
    },
    // alamatnya dipasang js/pelajaran.js supaya simulasi langsung memakai tema yang aktif
    sim(bl, b){
      const minta = Number(bl.height), tinggi = Number.isFinite(minta) ? Math.max(240, Math.min(2000, Math.round(minta))) : 480;
      return `<section class="card sim"><div class="sim-h"><span class="kind">${ic('sim')}</span><b>${judul(bl.title || 'Simulasi')}</b><button type="button" class="btn sm" data-penuh aria-label="Layar penuh">${ic('max', 'width:16px;height:16px')}</button></div><iframe class="simframe" data-src="${esc(asset(bl.src, b))}" title="${esc(bl.title || 'Simulasi')}" loading="lazy" style="height:${tinggi}px"></iframe>${bl.caption ? `<div class="cap">${isi(bl.caption, b)}</div>` : ''}</section>`;
    },
    // siswa mencoba sampai benar; petunjuk muncul setiap kali salah
    check(bl, b){
      const pilihan = Object.entries(bl.options || {}).map(([k, v]) => `<button type="button" class="opt"${k === bl.answer ? ' data-benar' : ''}><span class="k">${esc(k)}</span><span>${isi(v, b)}</span></button>`).join('');
      return `<section class="card check">${kepala('check', bl.title || 'Cek pemahaman')}<div class="qq prose">${isi(bl.question, b)}</div><div class="opts">${pilihan}</div><div aria-live="polite"><div class="fb no prose hidden"><b>Belum tepat.</b> <span>${isi(bl.hint || 'Coba pilih jawaban lain.', b)}</span></div><div class="fb ok prose hidden"><b>Benar!</b> <span>${isi(bl.explanation, b)}</span></div></div></section>`;
    },
    // langkah dibuka satu per satu
    example(bl, b){
      const langkah = (bl.steps || []).map(s => `<li class="hidden"><div class="prose">${isi(s, b)}</div></li>`).join('');
      return `<section class="card example"><div class="ct">${judul(bl.title || 'Contoh soal')}</div><div class="qq prose">${isi(bl.question, b)}</div><ol class="steps">${langkah}</ol>${bl.answer ? `<div class="ans prose hidden">Jawaban: <span>${isi(bl.answer, b)}</span></div>` : ''}<button type="button" class="btn sm" data-lanjut style="margin-top:12px">${ic('bulb', 'width:16px;height:16px')}<span>${langkah ? 'Tampilkan langkah 1' : 'Tampilkan jawaban'}</span></button></section>`;
    },
    cheatsheet(bl, b){
      const mega = !!bl.isMega;
      const judulnya = bl.title || (mega ? 'Mega Cheat Sheet: Ringkasan Lengkap Materi TKA' : 'Cheat Sheet: ' + b.title);
      const sub = bl.subtitle || (mega ? 'Rangkuman terpadu rumus kunci, konsep esensial, dan jalan pintas cepat untuk seluruh bab TKA.' : 'Rangkuman cepat rumus inti, definisi variabel, dan tips eliminasi kilat.');
      return `<section class="card cheatsheet-card"><div class="cs-header"><div class="cs-titles"><span class="cs-badge">${ic('sigma', 'width:12px;height:12px;vertical-align:-1px;margin-right:4px')}${bl.badge ? esc(bl.badge) : mega ? 'MEGA CHEAT SHEET TKA' : 'CHEAT SHEET UJIAN'}</span><h3 class="cs-title">${judul(judulnya)}</h3><p class="cs-sub">${judul(sub)}</p></div><button class="btn cs-print-btn" type="button" data-cetak title="Cetak atau simpan sebagai PDF">${ic('printer', 'width:16px;height:16px')}<span>${bl.badge ? 'Cetak (PDF)' : 'Cetak Cheat Sheet (PDF)'}</span></button></div><div class="cs-body prose">${K.rumus(rapat(tautan(bungkusSel(bl.html || ''), b)))}</div></section>`;
    },
    kuis: (bl, b) => kartuKuis(b, bl.text),
  };

  function kartuKuis(b, teks){
    const k = b.kuis[0]; if(!k) return '';
    const banyak = b.kuis.length > 1;
    const p = teks || (banyak
      ? (samaJudul(b.kuis)
        ? `${b.kuis.length} paket soal tentang ${b.title} di Nalarin Kuis, masing-masing ${k.questions} soal dengan pembahasan. Pilih salah satu paket, lalu coba paket lain untuk latihan tambahan.`
        : `${b.kuis.length} kuis tentang ${b.title} di Nalarin Kuis, semuanya dengan pembahasan. Pilih kuis yang ingin dikerjakan.`)
      : `${k.questions} soal tentang ${b.title} di Nalarin Kuis. Ada pembahasan untuk setiap soal.`);
    return `<section class="card quizcard"><img src="${K.akar}assets/icon.png" alt=""><div><h3>Siap menguji pemahamanmu?</h3><p>${judul(p)}</p></div><a class="btn" href="${esc(kuisLink(b.kuis))}">${banyak ? 'Pilih ' + jenisIsi(b.kuis) : 'Kerjakan kuis'} ${ic('arrow')}</a></section>`;
  }

  /* ---------- bagian halaman ----------
     b = isi bab.json ditambah id, kelas, mapel, no, kuis (dari katalog.json), dan buku (dari buku.json). */
  const judulHalaman = (b, L) => (L ? L.title + ' · ' : '') + b.title + ' · Nalarin Learn';

  // daftar pelajaran di samping
  function samping(b, idx){
    const li = b.lessons.map((l, i) => `<li><a href="${esc(babUrl(b.id, l.id))}" data-p="${esc(l.id)}"${i === idx ? ' class="on" aria-current="page"' : ''} title="${esc(l.title + ' · ' + kindOf(l.kind).label)}"><span class="kind">${ic(kindOf(l.kind).icon)}</span><span class="jd">${esc(l.title)}</span>${l.duration ? `<small>${esc(String(l.duration).replace(/\s*menit$/, ' mnt'))}</small>` : ''}</a></li>`).join('');
    const kuis = b.kuis.length ? `<div class="q"><a href="${esc(kuisLink(b.kuis))}">${ic('quiz')}<div>Uji pemahaman<small>${esc((b.kuis.length > 1 ? paketInfo(b.kuis) : b.kuis[0].questions + ' soal') + ' di Nalarin Kuis')}</small></div></a></div>` : '';
    return `<a class="up" href="${esc(b.kelas ? courseUrl(b.kelas, b.mapel, kelompokOf(b.kelas, b.mapel)) : K.akar + 'index.html')}">${ic('left', 'width:15px;height:15px')}${esc((b.mapel || '') + ' ' + (b.kelas ? kelasLabel(b.kelas, b.mapel) : ''))}</a><div class="ctx">${ikonBab(b)}Bab ${esc(b.no)}</div><h2>${esc(b.title)}</h2><ol data-bab="${esc(b.id)}">${li}</ol>${kuis}`;
  }

  // Hanya menautkan ke PDF di server Kemendikdasmen; bukunya sendiri tidak boleh disebarluaskan.
  const tombolBuku = k => `<a class="btn sm unduh" href="${esc(k.url)}" target="_blank" rel="noopener" title="${esc(k.judul)}. PDF dari Kemendikdasmen, terbuka di tab baru.">${ic('download', 'width:16px;height:16px')}Unduh buku resmi<small>PDF ${esc(k.mb)} MB</small></a>`;

  // Keterangan di bawah setiap pelajaran. Bab TKA tidak punya buku resmi, jadi sumbernya disebut berbeda; semua kelas lain memakai buku resmi.
  // Penjelasan lengkapnya di tentang.html; nomor WhatsApp-nya sama dengan nalarin-class.html dan Kuis/js/kuis.js.
  const lapor = pesan => 'https://wa.me/6282226730011?text=' + encodeURIComponent(pesan);
  const keteranganMateri = (b, L) => `<p class="asal">Sebagian besar materi Nalarin dibuat dengan AI (Claude), ${!/^TKA/.test(b.kelas) ? 'dengan buku resmi Kemendikdasmen sebagai sumber utama' : 'dengan kerangka TKA dan materi pelajaran sekolah sebagai acuan'}. Bisa saja ada yang keliru.<span><a href="${K.akar}tentang.html">Cara materi dibuat</a> · <a href="${esc(lapor(`Halo Nalarin, saya menemukan kesalahan di materi "${L.title}" (${b.mapel} ${b.kelas}, Bab ${b.no} ${b.title}):\n\n`))}" target="_blank" rel="noopener">Laporkan kesalahan</a></span></p>`;

  // isi satu pelajaran
  function pelajaran(b, idx){
    const L = b.lessons[idx];
    if(!L) return '<p class="muted">Bab ini belum punya pelajaran.</p>';
    const jenis = kindOf(L.kind), bl = L.blocks || [], akhir = idx === b.lessons.length - 1;
    const kepalaHalaman = `<div class="lesson-h"><small>${ic(jenis.icon, 'width:15px;height:15px')}<span>Bab ${esc(b.no)} · ${esc(b.title)} · Pelajaran ${idx + 1} dari ${b.lessons.length}</span></small><h1>${judul(L.title)}</h1><div class="meta"><span class="pill">${jenis.label}</span>${L.duration ? `<span class="pill">${ic('clock', 'width:13px;height:13px')}${esc(L.duration)}</span>` : ''}${b.buku ? tombolBuku(b.buku) : ''}</div></div>`;
    const draf = b.status === 'lengkap' ? '' : `<div class="draft" style="margin-bottom:20px">${ic('info')}<div><b>Materi masih draf.</b> Isi halaman ini adalah contoh sementara dan akan diganti. Kuis bab ini sudah bisa dikerjakan.</div></div>`;
    let blok = bl.map(x => BLOK[x.type] ? BLOK[x.type](x, b) : '').join('\n');
    if(akhir && b.kuis.length && !bl.some(x => x.type === 'kuis')) blok += kartuKuis(b);   // akhir bab: ajak mengerjakan kuis
    const pindah = (l, cls, label) => `<a class="${cls}" href="${esc(babUrl(b.id, l.id))}"><small>${label}</small><b>${judul(l.title)}</b></a>`;
    const sebelum = idx > 0 ? pindah(b.lessons[idx - 1], 'prev', '← Sebelumnya') : '<span></span>';
    const sesudah = !akhir ? pindah(b.lessons[idx + 1], 'next', 'Berikutnya →')
      : b.kuis[0] ? `<a class="next" href="${esc(kuisLink(b.kuis))}"><small>Selesai membaca? →</small><b>${b.kuis.length > 1 ? 'Pilih ' + jenisIsi(b.kuis) + ' bab ini' : 'Kerjakan kuis bab ini'}</b></a>` : '';
    return `${kepalaHalaman}${draf}<div class="blocks">${blok}</div><nav class="pager">${sebelum}${sesudah}</nav>${keteranganMateri(b, L)}`;
  }

  return {atur, esc, enc, slug, alamat, babUrl, courseUrl, kuisLink, jenisIsi, paketInfo, kelompokOf, kelasLabel,
    IKON, ic, ikonMapel, ikonBab, ikonGrup, sprite, kindOf, JENIS: Object.keys(BLOK), KARTU: Object.keys(KARTU), bungkusSel, ruas, judulHalaman, samping, pelajaran};
})();

if(typeof module !== 'undefined') module.exports = Blok;
