/* Alat bab Gelombang, Bunyi, dan Cahaya, pelajaran 1-5: pegas, tali, dua-perahu, rakit, pantul.
   Pelajaran 6-12 ada di bunyi.js, dan pelajaran 13-16 di cahaya.js.
   Arti warna di seluruh bab: biru gelombang utama, jingga gelombang kedua atau pantulan, hijau arah rambat dan cepat rambat, ungu hasil superposisi. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, panah} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)', TAU = 2 * Math.PI;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, sama = (a, b, t = 1e-6) => Math.abs(a - b) < t;
  // angka, tanda hitung, dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×+−:≈]) /g, '\u00a0$1\u00a0').replace(/(\d) (m\/s|m|cm|Hz|s|kali)\b/g, '$1\u00a0$2');
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = INK, jangkar = 'middle', ukuran = 14, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" style="fill:${w}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // garis y = f(x) dari x0 sampai x1
  const lintas = (x0, x1, f, langkah = 2) => { let d = ''; for(let x = x0; ; x = Math.min(x1, x + langkah)){ d += (d ? 'L' : 'M') + r1(x) + ' ' + r1(f(x)); if(x >= x1) return d; } };
  const kurva = (x0, x1, f, w, t = 3.6, a = '') => `<path d="${lintas(x0, x1, f)}" fill="none" stroke="${w}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); let lama = ''; return (t, jenis = '') => { if(t + jenis === lama) return; lama = t + jenis; k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, daftar) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return daftar.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  // gerak terus-menerus: fn(detik sejak gambar sebelumnya). Berhenti di luar layar, dan mulai diam kalau siswa memilih gerak yang dikurangi.
  function jalan(isi, wadah, fn){
    let hidup = !matchMedia('(prefers-reduced-motion: reduce)').matches, tampak = false, lalu = 0, nomor = 0; const b = el('<button type="button" class="btn sm"></button>');
    const minta = () => { if(!nomor && hidup && tampak && !document.hidden) nomor = requestAnimationFrame(kini => { nomor = 0; const dt = Math.min(.05, (kini - lalu) / 1000); lalu = kini; fn(dt); minta(); }); }, mulai = () => { lalu = performance.now(); minta(); }, nama = () => { b.textContent = hidup ? 'Jeda' : 'Jalankan'; };
    b.onclick = () => { hidup = !hidup; nama(); mulai(); }; nama(); wadah.appendChild(b); new IntersectionObserver(([x]) => { tampak = x.isIntersecting; if(tampak) mulai(); }).observe(isi); document.addEventListener('visibilitychange', mulai);
  }

  /* ---------- 1. satu gelombang di pegas panjang; pegasnya 4 m = 268 satuan ---------- */
  buat('pegas', isi => {
    const X0 = 50, L = 268, Y = 92, V = 118, T = .85, LAMA = L / V + T + .5, s = bidang(isi, 176, 'Pegas panjang dengan pita jingga, dipegang di ujung kiri. Lonceng tergantung di ujung kanannya.'), k = kendali(isi), p = geser(k, 'Letak pita', [.5, 3.5, .5, 2], v => desimal(v) + ' m dari tangan', () => { t = -1; gambarkan(); }), kata = kabar(isi);
    let t = -1, jenis = 0, henti = () => {}, kirimJenis = new Set(), tempat = new Set();
    const [samping, dorong] = deret(isi, [['Goyang ke atas-bawah', () => kirim(0)], ['Dorong lalu tarik', () => kirim(1)]]);
    // satu getaran penuh, mulai dan selesai dengan halus
    const getar = u => { const q = (t - u * L / V) / T; return t < 0 || q <= 0 || q >= 1 ? 0 : Math.sin(TAU * q) * Math.sin(Math.PI * q) ** 1.2; };
    const pusat = u => { const g = getar(u); return jenis ? [X0 + L * u + 17 * g, Y] : [X0 + L * u, Y - 34 * g]; };
    function gulungan(a, b, depan){ let d = ''; for(let i = a; i < b; i++) for(let j = 0; j <= 8; j++){ const q = Math.PI * ((depan ? 0 : 1) + j / 8), [x, y] = pusat(Math.min(1, (i + (depan ? 0 : .5) + j / 16) / 44)); d += (j ? 'L' : 'M') + r1(x + 5 * Math.sin(q)) + ' ' + r1(y - 15 * Math.cos(q)); } return d; }
    function gambarkan(){
      const n = Math.round(p.v / 4 * 44), [x, y] = pusat(n / 44), [tx, ty] = pusat(0), g = getar(1), bunyi = t > L / V && t < LAMA ? Math.sin((t - L / V) * 26) * 16 * Math.exp(-(t - L / V) * 1.6) : 0, w = '#7d889b';
      let o = `<path d="M336 8V34M322 8H350" stroke="${SAMAR}" stroke-width="5" stroke-linecap="round"/><g transform="rotate(${r1(bunyi)} 336 34)"><path d="M336 34v8M322 72c4-6 4-12 5-18 1-8 5-12 9-12s8 4 9 12c1 6 1 12 5 18Z" fill="#e2b13c" stroke="#8a6414" stroke-width="2" stroke-linejoin="round"/><circle cx="336" cy="75" r="4.5" fill="#8a6414"/></g>`;
      if(Math.abs(bunyi) > 2) o += `<path d="M317 50q-7 9 0 18M309 45q-10 14 0 28M354 52q5 8 0 16" fill="none" stroke="${J}" stroke-width="2.6" stroke-linecap="round"/>`;
      const [ex, ey] = pusat(1); o += `<path d="M${r1(ex)} ${r1(ey)}C330 ${r1(ey)} 336 90 336 79" fill="none" stroke="${SAMAR}" stroke-width="2.4"/>`;
      o += `<path d="${gulungan(0, 44, false)}" fill="none" stroke="${w}" stroke-width="2" stroke-opacity=".7"/><path d="${gulungan(0, 44, true)}" fill="none" stroke="${w}" stroke-width="2.6" stroke-linecap="round"/>`;
      const X = X0 + L * n / 44; o += jenis ? `<path d="M${r1(X - 17)} ${Y + 48}h34" stroke="${J}" stroke-width="2" stroke-dasharray="3 4"/>` : `<path d="M${r1(X)} ${Y - 34}v68" stroke="${J}" stroke-width="2" stroke-dasharray="3 4"/>`;
      o += `<path d="${gulungan(n, n + 1, false)}${gulungan(n, n + 1, true)}" fill="none" stroke="${J}" stroke-width="4.6" stroke-linecap="round"/><path d="M${r1(x + 1)} ${r1(y + 14)}c-6 8 5 13 -3 24l7-3 5 5c4-10-4-16-3-26Z" fill="${J}" stroke="var(--surface)" stroke-width="1"/>`;
      o += gambar('lengan', tx - 45, ty - 16, 56, 32); if(t >= 0 && t < LAMA) o += panah(120, 160, 218, 160, H, 4) + teks(228, 165, 'arah rambat', H, 'start', 13); s.innerHTML = o;
    }
    function kirim(j){
      henti(); jenis = j; kata('Lihat pitanya, lalu lihat loncengnya.');
      henti = Alat.gerakkan(LAMA, d => { t = d; gambarkan(); }, () => { t = -1; gambarkan(); kirimJenis.add(j); tempat.add(p.v); kata(j ? 'Pitanya bergerak <b>maju-mundur, searah</b> arah rambat, lalu kembali ke tempatnya. Yang sampai ke lonceng hanya energinya.' : 'Pitanya bergerak <b>naik-turun, tegak lurus</b> arah rambat, lalu kembali ke tempatnya. Yang sampai ke lonceng hanya energinya.', 'ok'); lapor(isi, {atas: kirimJenis.has(0), dorong: kirimJenis.has(1), tempat: tempat.size}); });
    }
    kata('Kirim satu gelombang ke lonceng di ujung sana.'); gambarkan();
  });
  misi('pegas', {atas: k => k.atas, dorong: k => k.dorong, pindah: k => k.tempat > 1});
})();
