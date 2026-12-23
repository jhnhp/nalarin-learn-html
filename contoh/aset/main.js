/* Halaman Main simulasi. Daftar DAFTAR dibaca buat.js saat membangun main.html dan halaman alat 2D di simulasi/,
   lalu dibaca browser untuk mencentang misinya. Urutan di sini sama dengan urutan kartunya.
   - pelajaran: id naskah asalnya; gambar: berkas di aset/gambar/; ajak: satu kalimat di kartu.
   - skrip: berkas di aset/alat/ (hanya alat 2D). teks: 1 bila isinya bacaan, bukan gambar.
   - misi: [kunci, kalimat, uji(k)]; k = keadaan yang dilaporkan alatnya lewat Alat.lapor. Misi simulasi 3D ditulis di naskahnya. */
(() => {
  const sama = (a, b) => Math.abs(a - b) < 1e-6;
  const DAFTAR = [
    {id: 'fisika', pelajaran: 'fisika', gambar: 'sim-fisika.webp', ajak: 'Bawa tabung raksa naik gunung, lalu baca tingginya.'},
    {id: 'lemari', pelajaran: 'matematika', skrip: 'pythagoras', gambar: 'lain-lemari.webp', judul: 'Menegakkan lemari', ajak: 'Muatkah lemari 2,4 meter berdiri di kamar setinggi 2,45 meter?', misi: [
      ['macet', 'Putar lemari sampai tersangkut di langit-langit', k => k.macet],
      ['berdiri', 'Cari ruangan yang membuat lemarinya bisa berdiri tegak', k => k.d === 90],
      ['puncak', 'Berhenti saat titik tertingginya 2,50 m, lebih tinggi daripada saat berdiri', k => k.puncak >= 2.495]]},
    {id: 'pasar', pelajaran: 'ekonomi', skrip: 'pasar', gambar: 'ekonomi-cabai.webp', judul: 'Pasar cabai', ajak: 'Geser permintaan dan penawaran, lalu lihat harganya bergerak.', misi: [
      ['mahal', 'Buat harga cabai naik sampai Rp80.000 per kg', k => !k.tahan && sama(k.harga, 80)],
      ['murah', 'Turunkan harganya menjadi Rp50.000 tanpa mematok harga', k => !k.tahan && sama(k.harga, 50)],
      ['kurang', 'Patok harganya sampai cabai di pasar kurang 25 ton', k => sama(k.kurang, 25)]]},
    {id: 'biologi', pelajaran: 'biologi', gambar: 'sim-biologi.webp', ajak: 'Putar selnya, lalu ikuti insulin sampai keluar.'},
    {id: 'redaktur', pelajaran: 'bahasa-indonesia', skrip: 'berita', teks: 1, gambar: 'main-redaktur.webp', judul: 'Jadi redaktur', ajak: 'Lima kalimat masuk ke mejamu. Mana yang boleh terbit?', misi: [
      ['kutipan', 'Temukan pendapat yang tetap boleh masuk berita', k => k.tepat.includes(3)],
      ['semua', 'Pilah kelima kalimat tanpa salah. Kalau ada yang meleset, tekan Ulang', k => k.tepat.length === k.jumlah]]},
    {id: 'kimia', pelajaran: 'kimia', gambar: 'sim-kimia.webp', ajak: 'Pasangkan dua logam, lalu lihat berapa volt yang keluar.'},
    {id: 'ubin', pelajaran: 'matematika-tingkat-lanjut', skrip: 'determinan', gambar: 'lain-matriks.webp', judul: 'Tarik ubinnya', ajak: 'Tarik dua panah, lalu lihat luas ubinnya berubah.', misi: [
      ['enam', 'Buat ubin yang luasnya 6 petak', k => Math.abs(k.det) === 6],
      ['persegi', 'Buat ubin berbentuk persegi yang luasnya 5 petak', k => Math.abs(k.det) === 5 && k.a * k.b + k.c * k.d === 0 && k.a * k.a + k.c * k.c === 5],
      ['cermin', 'Buat ubin yang terbalik, tetapi luasnya tetap 1 petak', k => k.det === -1]]},
    {id: 'ipa', pelajaran: 'ipa', gambar: 'sim-ipa.webp', ajak: 'Geser Bulan hari demi hari, lalu lihat bentuknya dari Bumi.'},
    {id: 'persegi', pelajaran: 'matematika', skrip: 'pythagoras', gambar: 'main-persegi.webp', judul: 'Tiga persegi', ajak: 'Kapan dua persegi kecil sama luas dengan yang besar?', misi: [
      ['siku', 'Buat luas persegi c sama dengan luas persegi a ditambah persegi b', k => sama(k.c2, k.ab)],
      ['tumpul', 'Buat luas persegi c lebih besar daripada gabungan keduanya', k => k.c2 > k.ab + 1e-6],
      ['lima', 'Buat luas persegi c tepat 25', k => sama(k.c2, 25)]]},
    {id: 'kadar', pelajaran: 'bahasa-inggris-tingkat-lanjut', skrip: 'diskusi', teks: 1, gambar: 'lain-ponsel.webp', judul: 'Seberapa yakin?', ajak: 'Cocokkan might, may, dan tend to dengan kekuatan buktinya.', misi: [
      ['satu', 'Cari kata yang pas untuk cerita satu teman', k => k.pas && k.bukti === 0],
      ['dua', 'Cari kata yang pas saat dua penelitian hasilnya berbeda', k => k.pas && k.bukti === 1],
      ['banyak', 'Cari kata yang pas saat banyak penelitian sepakat', k => k.pas && k.bukti === 2]]},
    {id: 'geser-segitiga', pelajaran: 'matematika', skrip: 'pythagoras', gambar: 'main-geser.webp', judul: 'Geser segitiganya', ajak: 'Empat keping segitiga, dua cara menyusun, satu bukti.', misi: [
      ['dua', 'Geser sampai ruang kosongnya menjadi dua persegi', k => k.pernah],
      ['balik', 'Kembalikan lagi menjadi satu persegi miring', k => k.pernah && k.t < .02]]},
    {id: 'bedah', pelajaran: 'bahasa-inggris', skrip: 'recount', teks: 1, gambar: 'lain-catatan.webp', judul: 'Berburu kata', ajak: 'Cari kata kerja lampau yang bersembunyi di cerita perjalanan ini.', misi: [
      ['warung', 'Temukan kata bahasa Inggris untuk warung makan', k => k.arti.has('food stall')],
      ['tak', 'Buka lensa kata kerja lampau, lalu ketuk lima kata kerja yang tidak beraturan', k => k.tak >= 5],
      ['negatif', 'Temukan kata kerja lampau yang memakai <i lang="en">did not</i>', k => k.lampau.has('did not go')]]},
    {id: 'potong', pelajaran: 'bahasa-indonesia', skrip: 'berita', teks: 1, gambar: 'lain-koran.webp', judul: 'Koran yang menyempit', ajak: 'Potong paragraf dari bawah. Masih pahamkah pembacanya?', misi: [
      ['satu', 'Sisakan satu paragraf berita, lalu lihat apa yang masih terjawab', k => k.teks === 'berita' && k.sisa === 1],
      ['cerita', 'Lakukan hal yang sama pada cerita biasa, lalu bandingkan', k => k.teks === 'cerita' && k.sisa === 1]]},
  ];
  if(typeof module === 'object') return void (module.exports = DAFTAR);

  const $$ = (s, e = document) => [...e.querySelectorAll(s)], $1 = (s, e = document) => e.querySelector(s);

  /* ---------- halaman satu alat 2D: gambarnya naik ke panggung, misinya dicek ---------- */
  const alat = DAFTAR.find(x => x.skrip && x.id === document.body.dataset.lab);
  if(alat){
    let tunda; addEventListener('keadaan', e => { clearTimeout(tunda); tunda = setTimeout(() => alat.misi.forEach(([k, , uji]) => { if(uji(e.detail)) Lab.misi(k); }), 420); });   // sekadar lewat saat menggeser belum dihitung
    addEventListener('DOMContentLoaded', () => { const l = $1('.lembar'), s = $1('.panel-kendali svg.bidang'); if(!s) return; const v = s.viewBox.baseVal; l.style.setProperty('--r', v.width / v.height); s.removeAttribute('style'); [$1('.panel-kendali .kunci'), s, $1('.panel-kendali .kabar')].forEach(x => x && l.appendChild(x)); });
    $1('#ulang').onclick = () => location.reload();
  }

  /* ---------- daftar kartu: saring per mapel, hitung misi, pilih acak ---------- */
  const kartu = $$('.main-grid .kartu'); if(!kartu.length) return;
  const cip = $$('.saring button'), pilih = m => { if(!cip.some(b => b.dataset.saring === m)) m = ''; cip.forEach(b => b.setAttribute('aria-pressed', b.dataset.saring === m)); kartu.forEach(k => k.hidden = !!m && k.dataset.mapel !== m); return m; };
  const dariAlamat = () => { if(pilih(decodeURIComponent(location.hash.slice(1)).replace(/-/g, ' '))) cip.find(b => b.getAttribute('aria-pressed') === 'true').scrollIntoView({inline: 'center', block: 'nearest'}); };
  cip.forEach(b => b.onclick = () => { const m = pilih(b.dataset.saring); try{ history.replaceState(null, '', m ? '#' + encodeURIComponent(m.replace(/ /g, '-')) : location.pathname + location.search); }catch(e){ location.replace('#' + m.replace(/ /g, '-')); } });
  const hitung = () => { let n = 0, t = 0; kartu.forEach(k => { const m = $$('[data-misi]', k), s = m.filter(x => x.classList.contains('sudah')).length; n += s; t += m.length; k.classList.toggle('tuntas', s === m.length); $1('.berapa', k).textContent = s === m.length ? 'Selesai' : s ? `${s} dari ${m.length}` : `${m.length} misi`; });
    $1('[data-total]').textContent = n === t ? `Semua ${t} misi selesai` : n ? `${n} dari ${t} misi selesai` : `${t} misi menunggumu`; $1('.kemajuan i').style.width = n / t * 100 + '%'; };
  dariAlamat(); addEventListener('hashchange', dariAlamat); hitung(); addEventListener('pageshow', hitung);
  $1('#acak').onclick = () => { const ada = kartu.filter(k => !k.hidden), sisa = ada.filter(k => !k.classList.contains('tuntas')), p = sisa.length ? sisa : ada; location.href = p[Math.floor(Math.random() * p.length)].getAttribute('href'); };
})();
