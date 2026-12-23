/* Alat halaman Discussion Text: kekuatan klaim harus mengikuti kekuatan buktinya. */
(() => {
  const {el, buat, lapor} = Alat;
  buat('kadar', isi => {
    const KATA = ['might improve', 'may improve', 'tend to improve', 'improve', 'always improve'], YAKIN = ['ragu', 'hati-hati', 'cukup yakin', 'yakin', 'mutlak'];
    const BUKTI = [['Cerita satu teman', 0, 'Kamu hanya punya cerita satu orang.'], ['Dua penelitian, hasilnya berbeda', 1, 'Penelitian di Inggris menemukan kenaikan nilai, yang di Swedia tidak.'], ['Andaikan: banyak penelitian sepakat', 2, 'Andaikan sepuluh penelitian di banyak negara hampir semuanya menemukan hal yang sama.']];
    const seg = el('<div class="deret" style="margin-top:0"><span class="segmen" role="group" aria-label="Bukti yang kamu punya"></span></div>'), kal = el('<p class="klaimnya" lang="en" aria-live="polite">Phone bans <mark></mark> exam results.</p>'), kot = el('<div class="geser"><label><span>Seberapa yakin kalimatnya</span><output></output><input type="range" min="0" max="4" step="1" value="3"></label></div>'), kabar = el('<div class="kabar" aria-live="polite"></div>');
    [seg, kal, kot, kabar].forEach(e => isi.appendChild(e)); const r = kot.querySelector('input'); let n = 1;
    const tombol = BUKTI.map(([t], i) => { const b = el(`<button type="button">${t}</button>`); b.onclick = () => { n = i; segar(); }; seg.firstElementChild.appendChild(b); return b; });
    function segar(){ const v = +r.value, [, pas, ket] = BUKTI[n], d = v - pas; tombol.forEach((b, i) => b.setAttribute('aria-pressed', i === n)); kal.querySelector('mark').textContent = KATA[v]; kot.querySelector('output').textContent = YAKIN[v];
      kabar.className = 'kabar ' + (d === 0 ? 'ok' : d > 0 ? 'no' : '');
      kabar.innerHTML = `${ket} ` + (v === 4 ? 'Kata <i lang="en">always</i> terlalu berani: satu sekolah yang nilainya tetap sudah cukup untuk membantahnya.' : d === 0 ? `<b>Pas.</b> <i lang="en">${KATA[v].split(' improve')[0]}</i> sesuai dengan kekuatan buktinya.` : d < 0 ? '<b>Terlalu ragu.</b> Buktimu mengizinkan kalimat yang lebih yakin.' : d === 1 ? '<b>Sedikit terlalu yakin.</b> Turunkan satu tingkat.' : '<b>Terlalu yakin.</b> Kalimat ini menjanjikan lebih banyak daripada buktinya.'); lapor(isi, {bukti: n, pas: d === 0}); }
    r.oninput = segar; segar();
  });
})();
