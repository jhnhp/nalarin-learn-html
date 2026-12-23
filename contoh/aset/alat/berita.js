/* Dua alat untuk halaman teks berita: memotong berita dari bawah, dan memilah kalimat seperti redaktur. */
(() => {
  const {el, buat, goyang, lapor} = Alat;
  const TANYA = {siapa: 'Siapa', apa: 'Apa', kapan: 'Kapan', dimana: 'Di mana', mengapa: 'Mengapa', bagaimana: 'Bagaimana'};

  /* ---------- piramida terbalik: paragraf terakhir dibuang lebih dulu ---------- */
  buat('potong', isi => {
    const TEKS = {
      berita: {nama: 'Berita', p: [
        ['Siswa SMP Cempaka menyumbangkan 1.200 buku bekas kepada empat taman baca desa pada Sabtu (7/11/2026). Buku-buku itu terkumpul dari bazar di halaman sekolah.', 'siapa apa kapan dimana'],
        ['Bazar digelar karena banyak rak taman baca di sekitar sekolah yang masih kosong.', 'mengapa'],
        ['Setiap pengunjung menukar dua buku bekas dengan satu kupon jajan. Panitia lalu memilah dan mengantar buku yang masih layak baca.', 'bagaimana'],
        ['Semula panitia hanya menargetkan 500 buku.', '']]},
      cerita: {nama: 'Cerita biasa', p: [
        ['Pagi itu langit cerah sekali. Sejak pukul enam panitia sudah memasang tenda di halaman sekolah.', 'dimana'],
        ['Pengunjung mulai datang membawa kardus. Setiap dua buku bekas ditukar dengan satu kupon jajan.', 'bagaimana'],
        ['Menjelang siang mejanya penuh. Panitia teringat rak-rak kosong di taman baca desa, alasan bazar ini diadakan.', 'mengapa'],
        ['Akhirnya, pada Sabtu (7/11/2026) itu, siswa SMP Cempaka menyumbangkan 1.200 buku kepada empat taman baca desa.', 'siapa apa kapan']]}};
    const seg = el('<div class="deret" style="margin-top:0"><span class="segmen" role="group" aria-label="Jenis teks"></span></div>'), kertas = el('<div class="kertas"></div>'), cip = el('<ul class="jawabnya" aria-label="Pertanyaan yang masih terjawab"></ul>'), kabar = el('<div class="kabar" aria-live="polite"></div>');
    const kot = el('<div class="geser"><label><span>Ruang yang tersisa di koran</span><output></output><input type="range" min="1" max="4" step="1" value="4"></label></div>'), r = kot.querySelector('input'), o = kot.querySelector('output');
    [seg, kertas, kot, cip, kabar].forEach(e => isi.appendChild(e)); let kini = 'berita';
    const tombol = Object.entries(TEKS).map(([k, t]) => { const b = el(`<button type="button">${t.nama}</button>`); b.onclick = () => { kini = k; segar(); }; b.dataset.k = k; seg.firstElementChild.appendChild(b); return b; });
    function segar(){ const n = +r.value, t = TEKS[kini].p; tombol.forEach(b => b.setAttribute('aria-pressed', b.dataset.k === kini)); o.textContent = `${n} paragraf`;
      kertas.innerHTML = t.map(([x], i) => i < n ? `<p>${x}</p>` : `<p class="buang"><span class="sr">Terpotong: </span>${x}</p>`).join('');
      const ada = new Set(t.slice(0, n).flatMap(x => x[1].split(' ').filter(Boolean))); cip.innerHTML = Object.entries(TANYA).map(([k, v]) => `<li class="${ada.has(k) ? 'ada' : ''}">${v}<span class="sr">${ada.has(k) ? ' terjawab' : ' tidak terjawab'}</span></li>`).join('');
      const inti = ['siapa', 'apa', 'kapan'].every(k => ada.has(k)); kabar.className = 'kabar' + (n === 4 ? '' : inti ? ' ok' : ' no');
      kabar.textContent = n === 4 ? 'Semua pertanyaan masih terjawab. Sekarang kurangi ruangnya.' : inti ? `Tersisa ${n} paragraf, tetapi pembaca masih tahu siapa, melakukan apa, dan kapan.` : 'Pembaca tidak lagi tahu apa yang sebenarnya terjadi. Bagian terpentingnya ada di paragraf yang terpotong.'; lapor(isi, {teks: kini, sisa: n}); }
    r.oninput = segar; segar();
  });

  /* ---------- redaktur: boleh masuk berita atau dibuang ---------- */
  buat('redaktur', isi => {
    const KALIMAT = [
      ['Bazar dibuka pukul 08.00 dan ditutup pukul 13.00.', 1, 'Fakta. Siapa pun bisa memeriksa jamnya.'],
      ['Suasananya sangat meriah dan menyenangkan.', 0, 'Pendapat penulis. Meriah menurut siapa? Pembaca tidak bisa memeriksanya.'],
      ['Panitia menerima 37 kardus buku.', 1, 'Fakta. Jumlahnya bisa dihitung ulang.'],
      ['“Ini bazar terbaik sejak saya mengajar di sini,” kata Pak Dodi, guru Bahasa Indonesia.', 1, 'Ini juga pendapat, tetapi milik narasumber yang jelas namanya. Tugas berita adalah melaporkan ucapannya.'],
      ['Sekolah lain seharusnya meniru kegiatan ini.', 0, 'Ajakan dari penulis. Kalau ada kepala dinas yang mengatakannya, tulis sebagai kutipan.']];
    const skor = el('<p class="skor" aria-live="polite" style="margin-top:14px"></p>'); let benar = 0, dijawab = 0; const tepat = [];
    KALIMAT.forEach(([t, ya, ket], i) => { const b = el(`<div class="pilah"><p>${t}</p><div class="deret" style="margin-top:0"><button type="button" class="btn sm" data-v="1">Boleh masuk</button><button type="button" class="btn sm" data-v="0">Buang</button></div><p class="hasilnya hidden" aria-live="polite"></p></div>`), h = b.querySelector('.hasilnya');
      b.querySelectorAll('button').forEach(x => x.onclick = () => { const kena = +x.dataset.v === ya; dijawab++; benar += kena; b.querySelectorAll('button').forEach(y => { y.disabled = true; if(+y.dataset.v === ya) y.classList.add('tepat'); }); b.classList.add(kena ? 'ok' : 'no'); if(!kena) goyang(b); h.innerHTML = `<b>${kena ? 'Tepat.' : 'Belum tepat.'}</b> ${ket}`; h.classList.remove('hidden');
        skor.textContent = dijawab === KALIMAT.length ? `${benar} dari ${KALIMAT.length} tepat.` : `${dijawab} dari ${KALIMAT.length} kalimat sudah diperiksa.`; if(kena) tepat.push(i); lapor(isi, {tepat, jumlah: KALIMAT.length}); }); isi.appendChild(b); });
    isi.appendChild(skor);
  });
})();
