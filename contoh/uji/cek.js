/* Memeriksa halaman contoh di peramban tanpa jendela. Jalankan dari folder contoh/:
     node uji/cek.js                semua halaman, lalu semua misi
     node uji/cek.js halaman        tampilan saja: HP 390 dan laptop 1280, terang dan gelap
     node uji/cek.js misi           memainkan semua misi di Main simulasi sampai tercentang
     node uji/cek.js halaman pasar  hanya halaman yang namanya mengandung "pasar"
     node uji/cek.js learn IPA/04   pelajaran gaya baru di Learn yang alamatnya mengandung "IPA/04": tampilannya, lalu misi tiap alat
                                    dan simulasinya. Langkah misinya ditulis di materi/<bab>/uji-alat.js
   Komputer Linux atau yang intinya 4 ke bawah diuji satu per satu dengan batas waktu lebih panjang (paksa dengan TANPA_GPU=1).
   Kalau CDN tidak bisa dibuka, pasang salinan npm-nya dulu: lihat ../scripts/pustaka.js.
   Yang dicetak hanya yang bermasalah. Pemeriksa ini tidak tahu apakah tampilannya enak dilihat, jadi tetap buka halamannya. */
'use strict';
const fs = require('fs'), http = require('http'), os = require('os'), path = require('path'), {spawn} = require('child_process'), Pustaka = require('../../scripts/pustaka.js');
const AKAR = path.join(__dirname, '..'), LEARN = path.join(AKAR, '..'), [, , jenis = '', saring = ''] = process.argv, sementara = fs.mkdtempSync(path.join(os.tmpdir(), 'cek-contoh-'));
const LAMBAT = !!process.env.TANPA_GPU || process.platform === 'linux' || os.cpus().length <= 4, KALI = LAMBAT ? 4 : 1;
const TIPE = {'.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json', '.woff2': 'font/woff2', '.wasm': 'application/wasm'};
const server = http.createServer((m, r) => {
  const a = decodeURIComponent(m.url.split(/[?#]/)[0]), pustaka = Pustaka.letak(a), f = pustaka || path.join(LEARN, a);
  if(!pustaka && !f.startsWith(LEARN + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()){ r.writeHead(404); return r.end(); }
  r.writeHead(200, {'Content-Type': TIPE[path.extname(f)] || 'application/octet-stream'}); r.end(!pustaka && /\.(html|js)$/.test(f) ? Pustaka.lokal(fs.readFileSync(f, 'utf8')) : fs.readFileSync(f));
});
const TIGA_D = ['fisika', 'kimia', 'biologi', 'ipa'], SIAP = "document.querySelector('#kendali input,#kendali button') && !document.querySelector('.muat')";

// beberapa peramban sekaligus; tiap peramban punya catatan siswanya sendiri
const jalankan = (nama, tugas, serempak) => new Promise(selesai => {
  if(!tugas.length) return selesai('');
  const f = path.join(sementara, nama + '.json'); fs.writeFileSync(f, JSON.stringify(tugas)); let o = '';
  const p = spawn(process.execPath, [path.join(__dirname, 'potret.js'), f, String(serempak)]); p.stdout.on('data', d => { o += d; }); p.stderr.on('data', d => { o += d; }); p.on('close', () => selesai(o));
});
const pecah = o => o.split(/^# /m).slice(1).map(s => { const [k, ...b] = s.trimEnd().split('\n'); return {k: k.replace(/ \([\d.]+ dtk\)$/, ''), b: b.map(x => x.trim()).filter(Boolean)}; });
const giliran = (t, n) => Array.from({length: n}, (_, i) => t.filter((_, k) => k % n === i));
// kelompok: [nama, tugas, serempak]; bersamaan, atau satu per satu di komputer yang lambat
async function semuanya(kelompok){
  if(!LAMBAT) return (await Promise.all(kelompok.map(k => jalankan(...k)))).flatMap(pecah);
  const h = []; for(const k of kelompok) h.push(...pecah(await jalankan(...k))); return h;
}

async function halaman(U){
  const audit = 'document.querySelectorAll("details").forEach(d=>d.open=true);' + fs.readFileSync(path.join(__dirname, 'audit.js'), 'utf8'), biasa = [], berat = [];
  const semua = [...fs.readdirSync(AKAR).filter(f => f.endsWith('.html')), ...fs.readdirSync(path.join(AKAR, 'simulasi')).filter(f => f.endsWith('.html')).map(f => 'simulasi/' + f)].filter(f => f.includes(saring));
  for(const f of semua) for(const hp of [true, false]) for(const tema of ['light', 'dark']){
    const d3 = TIGA_D.some(k => f === `simulasi/${k}.html`);
    (d3 ? berat : biasa).push({nama: `${f.replace('.html', '')} ${hp ? 'HP' : 'laptop'} ${tema === 'dark' ? 'gelap' : 'terang'}`, url: U + f, hp, tema, siap: d3 ? SIAP : null, tunggu: d3 ? 900 : 500, js: audit, batas: 45000 * KALI});
  }
  const h = await semuanya([...giliran(biasa, 3).map((t, i) => ['biasa' + i, t, 3]), ['berat', berat, LAMBAT ? 1 : 2]]);
  const buruk = h.filter(x => x.b.join() !== 'bersih'); buruk.forEach(x => console.log(`${x.k}\n   ${x.b.join('\n   ')}`));
  console.log(`Tampilan: ${h.length} dari ${biasa.length + berat.length} pemeriksaan selesai, ${buruk.length} perlu dilihat.`);
  return h.length === biasa.length + berat.length && !buruk.some(x => x.b.some(b => /^(MELEBAR|gambar rusak|id ganda|GALAT|GAGAL|\d{3} )/.test(b)));
}

async function misi(U){
  const {MAIN, alat} = require('./main_misi.js'), ada = MAIN.filter(id => id.includes(saring));
  const T = ada.map(id => ({nama: id, url: `${U}simulasi/${id}.html?dari=main`, w: 900, h: 640, tema: 'light', siap: TIGA_D.includes(id) ? SIAP : null, tunggu: TIGA_D.includes(id) ? 900 : 300, batas: 60000 * KALI, js: alat(id)}));
  const h = await semuanya([...giliran(T.filter(t => !TIGA_D.includes(t.nama)), 2), ...giliran(T.filter(t => TIGA_D.includes(t.nama)), 2)].map((t, i) => ['misi' + i, t, 1]));
  const buruk = h.filter(x => !/^LENGKAP/.test(x.b[x.b.length - 1])); buruk.forEach(x => console.log(`${x.k}\n   ${x.b.join('\n   ')}`));
  console.log(`Misi: ${h.length - buruk.length} dari ${T.length} simulasi bisa diselesaikan semua misinya.`);
  return h.length === T.length && !buruk.length;
}

// pelajaran Learn yang punya "pola", beserta halaman simulasi 3D-nya
async function learn(U){
  const audit = 'document.querySelectorAll("details").forEach(d=>d.open=true);' + fs.readFileSync(path.join(__dirname, 'audit.js'), 'utf8'), {learn: langkah} = require('./main_misi.js');
  const bacaJson = f => JSON.parse(fs.readFileSync(f, 'utf8')), biasa = [], berat = [], main = []; let bolong = 0;
  const TAMPIL = "document.querySelector('.bagian') && document.fonts.status === 'loaded' && [...document.images].every(i => i.complete || i.loading === 'lazy')";
  for(const b of bacaJson(path.join(LEARN, 'katalog.json')).bab){
    const d = path.join(LEARN, 'materi', b.id), berkas = path.join(d, 'uji-alat.js'), uji = fs.existsSync(berkas) ? require(berkas) : {};
    for(const L of bacaJson(path.join(d, 'bab.json')).lessons){
      if(!L.pola || !`${b.id}/${L.id}`.includes(saring)) continue;
      const nama = t => L.blocks.filter(x => x.type === t && x.misi).map(x => x.nama), url = `${U}bab.html?bab=${encodeURIComponent(b.id)}&p=${L.id}`, sim = n => `${U}materi/${encodeURI(b.id)}/sim/${n}.html`;
      for(const hp of [true, false]) for(const tema of ['light', 'dark']){
        const layar = `${hp ? 'HP' : 'laptop'} ${tema === 'dark' ? 'gelap' : 'terang'}`, sama = {hp, tema, tunggu: 900, js: audit, batas: 45000 * KALI};
        biasa.push({nama: `${L.id} ${layar}`, url, siap: TAMPIL, ...sama});
        for(const s of nama('lab')) berat.push({nama: `sim/${s} ${layar}`, url: sim(s), siap: SIAP, ...sama});
      }
      const kurang = [...[...nama('alat'), ...nama('sim')].filter(n => !(uji[L.id] || {})[n]), ...nama('lab').map(n => 'sim/' + n).filter(n => !uji[n])];
      if(kurang.length){ bolong++; console.log(`${L.id}\n   langkah misi belum ditulis di uji-alat.js: ${kurang.join(', ')}`); }
      const mainkan = (nama, url, siap) => { if(uji[nama]) main.push({nama, url, w: 900, h: 640, tema: 'light', siap, tunggu: 900, batas: 60000 * KALI, js: langkah(uji[nama])}); };
      mainkan(L.id, url, TAMPIL); for(const s of nama('lab')) mainkan('sim/' + s, sim(s), SIAP);
    }
  }
  const h = await semuanya([['learn', biasa, 4], ['berat', berat, LAMBAT ? 1 : 2]]), buruk = h.filter(x => x.b.join() !== 'bersih'); buruk.forEach(x => console.log(`${x.k}\n   ${x.b.join('\n   ')}`));
  const m = await semuanya(giliran(main, 2).map((t, i) => ['misi' + i, t, 2])), gagal = m.filter(x => x.b.join() !== 'LENGKAP'); gagal.forEach(x => console.log(`${x.k}\n   ${x.b.join('\n   ')}`));
  console.log(`Learn: ${h.length} dari ${biasa.length + berat.length} pemeriksaan tampilan selesai, ${buruk.length} perlu dilihat. Misi: ${m.length - gagal.length} dari ${main.length} halaman tuntas.`);
  return h.length === biasa.length + berat.length && !buruk.some(x => x.b.some(b => /^(MELEBAR|gambar rusak|id ganda|GALAT|GAGAL|\d{3} )/.test(b))) && m.length === main.length && !gagal.length && !bolong;
}

server.listen(0, '127.0.0.1', async () => {
  const U = `http://localhost:${server.address().port}/contoh/`; let ya = true;
  if(jenis === 'learn') return process.exit(await learn(U.replace(/contoh\/$/, '')) ? 0 : 1);
  if(jenis !== 'misi') ya = await halaman(U) && ya;
  if(jenis !== 'halaman') ya = await misi(U) && ya;
  process.exit(ya ? 0 : 1);
});
