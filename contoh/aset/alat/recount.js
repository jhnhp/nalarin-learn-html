/* Alat halaman Recount Text: satu teks dibaca lewat tiga lensa (arti kata, bagian teks, kata kerja lampau), dan bisa didengarkan. */
(() => {
  const {el, buat, lapor} = Alat;
  // [kata|bentuk dasar|arti]; tanpa bentuk dasar berarti bukan kata kerja lampau
  const TEKS = [
    ['Orientation', 'Siapa, kapan, dan di mana. Dua kalimat sudah cukup.', 'Last Saturday, my [cousin||sepupu] Dimas and I [took|take|naik (kendaraan)] the train from Bandung to Garut. It [was|be|adalah] my first train trip, and I [brought|bring|membawa] my father’s old camera.'],
    ['Event 1', 'Kejadian pertama, dimulai dari pagi.', 'The train [left|leave|berangkat] at a quarter past seven. I [had|have|punya, mendapat] seat 12A, so I [sat|sit|duduk] by the window. We [passed|pass|melewati] [rice fields||sawah], [bridges||jembatan], and small stations. I [took|take|mengambil (foto)] so many pictures that I [forgot|forget|lupa] to eat my breakfast.'],
    ['Event 2', 'Masalahnya muncul. Bagian inilah yang membuat ceritanya menarik.', 'When we [arrived|arrive|tiba] in Garut, it [started|start|mulai] to rain. We [ran|run|berlari] to a small [food stall||warung makan] and [waited|wait|menunggu] there. The [owner||pemilik], Bu Tati, [gave|give|memberi] us hot tea and [told|tell|menceritakan] us stories about the town.'],
    ['Event 3', 'Akibat dari hujan itu, lalu perjalanan pulang.', 'The rain [stopped|stop|berhenti] two hours later. It [was|be|adalah; di sini tidak perlu diterjemahkan] too late for the [hot springs||pemandian air panas], so we [did not go|go|tidak pergi] there. We [walked|walk|berjalan] around the station, [bought|buy|membeli] dodol for our families, and [caught|catch|naik (kereta) tepat waktu] the afternoon train home.'],
    ['Re-orientation', 'Penutup: perasaan penulis dan yang paling ia ingat.', 'We [missed|miss|tidak sempat mendatangi] the place we [wanted|want|ingin] to see, but I still [smiled|smile|tersenyum] when I [looked|look|melihat] at the photos. My [favourite||kesukaan] one [was|be|adalah; “was not” berarti bukan] not a view. It [was|be|adalah] Bu Tati with her [teapot||teko].']];
  const WARNA = ['var(--c)', 'var(--warn)', 'var(--warn)', 'var(--warn)', 'var(--ok)'], polos = t => t.replace(/\[([^|\]]+)\|[^\]]*\]/g, '$1');
  const bisa = 'speechSynthesis' in window; let suara = null;
  const cari = () => { const v = speechSynthesis.getVoices().filter(x => /^en/i.test(x.lang)); suara = v.find(x => /en[-_](US|GB)/i.test(x.lang)) || v[0] || null; };
  if(bisa){ cari(); speechSynthesis.addEventListener && speechSynthesis.addEventListener('voiceschanged', cari); }
  const ucap = (t, laju, mulai, usai) => { const u = new SpeechSynthesisUtterance(t.replace(/’/g, "'")); u.lang = suara ? suara.lang : 'en-US'; if(suara) u.voice = suara; u.rate = laju; u.onstart = mulai || null; u.onend = () => usai && usai(true); u.onerror = e => usai && usai(e.error === 'canceled' || e.error === 'interrupted' ? null : false); speechSynthesis.speak(u); };

  buat('bedah', isi => {
    isi.classList.add('bedah', 'lensa-arti');
    const atas = el('<div class="deret" style="margin-top:0"><span class="segmen" role="group" aria-label="Cara membaca"></span></div>'); isi.appendChild(atas);
    const LENSA = [['arti', 'Arti kata', 'Ketuk kata bergaris titik untuk melihat artinya dan mendengar bunyinya.'], ['bagian', 'Bagian teks', 'Setiap paragraf punya tugas. Perhatikan urutannya.'], ['lampau', 'Kata kerja lampau', 'Ketuk kata kerjanya untuk melihat bentuk dasarnya.']];
    const petunjuk = el('<p class="perintah" style="margin:12px 0 0" aria-live="polite"></p>'), teks = el('<div class="teks" lang="en"><h3>A Short Trip to Garut</h3></div>'), tip = el('<div class="tip hidden" role="status"><b lang="en"></b><span></span></div>'), daftar = el('<div class="duakol hidden"></div>'), pesan = el('<p class="pesan no" aria-live="polite"></p>');
    TEKS.forEach(([n, ket, p], i) => { const d = el(`<div class="par" style="--w:${WARNA[i]}"><small lang="id"><b lang="en">${n}</b>${ket}</small><p></p></div>`);
      d.querySelector('p').innerHTML = p.replace(/\[([^|\]]+)\|([^|\]]*)\|([^\]]+)\]/g, (_, k, dasar, arti) => `<span class="kt${dasar ? ' v' + (/ed$/.test(k) ? '' : ' tak') : ''}" tabindex="0" role="button" data-dasar="${dasar}" data-arti="${arti}">${k}</span>`); teks.appendChild(d); });
    [petunjuk, teks, daftar, pesan, tip].forEach(e => isi.appendChild(e));
    // daftar pasangan kata kerja, disusun dari teksnya sendiri
    const pasang = [[], []]; teks.querySelectorAll('.kt.v').forEach(k => { const s = `${k.dataset.dasar} → <strong>${k.textContent}</strong>`, g = pasang[+k.classList.contains('tak')]; if(k.textContent !== 'did not go' && !g.includes(s)) g.push(s); });
    daftar.innerHTML = `<div><b>Beraturan: tambah -ed</b><span lang="en">${pasang[0].join('<br>')}</span></div><div><b>Tidak beraturan: dihafal</b><span lang="en">${pasang[1].join('<br>')}</span></div>`;
    let lensa = 'arti'; const buru = {arti: new Set(), lampau: new Set()}, tak = new Set([...teks.querySelectorAll('.kt.v.tak')].map(x => x.textContent)); tak.delete('did not go');
    const tutup = () => { tip.classList.add('hidden'); teks.querySelectorAll('.pilih').forEach(x => x.classList.remove('pilih')); };
    const tombol = LENSA.map(([k, n, ket]) => { const b = el(`<button type="button" aria-pressed="${k === lensa}">${n}</button>`); b.onclick = () => { tutup(); isi.classList.remove('lensa-' + lensa); lensa = k; isi.classList.add('lensa-' + k); tombol.forEach(x => x.setAttribute('aria-pressed', x === b)); petunjuk.textContent = ket; daftar.classList.toggle('hidden', k !== 'lampau');
      teks.querySelectorAll('.kt').forEach(x => { const aktif = k === 'arti' || k === 'lampau' && x.classList.contains('v'); x.tabIndex = aktif ? 0 : -1; aktif ? x.setAttribute('role', 'button') : x.removeAttribute('role'); }); }; atas.firstElementChild.appendChild(b); return b; });
    petunjuk.textContent = LENSA[0][2];
    const buka = k => { if(lensa === 'bagian' || lensa === 'lampau' && !k.classList.contains('v')) return; const lama = k.classList.contains('pilih'); tutup(); if(lama) return; k.classList.add('pilih');
      const d = k.dataset.dasar, jenis = k.textContent === 'did not go' ? 'negatif: did not + bentuk dasar' : k.classList.contains('tak') ? 'tidak beraturan' : 'beraturan';
      tip.children[0].textContent = lensa === 'lampau' && d ? `${d} → ${k.textContent}` : k.textContent; tip.children[1].textContent = lensa === 'lampau' ? `${jenis}. Artinya: ${k.dataset.arti}` : k.dataset.arti; tip.classList.remove('hidden'); buru[lensa].add(k.textContent); lapor(isi, {...buru, tak: [...buru.lampau].filter(w => tak.has(w)).length});
      const a = k.getClientRects()[0], b = isi.getBoundingClientRect(); tip.style.left = Math.max(8, Math.min(b.width - tip.offsetWidth - 8, a.left - b.left)) + 'px'; tip.style.top = a.bottom - b.top + 6 + 'px';
      if(bisa && !membaca){ speechSynthesis.cancel(); ucap(k.textContent, .85); } };
    teks.addEventListener('click', e => { const k = e.target.closest('.kt'); k ? buka(k) : tutup(); }); teks.addEventListener('keydown', e => { const k = e.target.closest('.kt'); if(k && (e.key === 'Enter' || e.key === ' ')){ e.preventDefault(); buka(k); } if(e.key === 'Escape') tutup(); });
    document.addEventListener('click', e => { if(!teks.contains(e.target)) tutup(); });

    /* dengarkan per paragraf; paragraf yang sedang dibaca disorot */
    let membaca = false; if(!bisa) return;
    const b = el('<button type="button" class="btn sm"><svg class="i" style="width:18px;height:18px" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16.5 8.5a5 5 0 010 7M19 6a8.5 8.5 0 010 12"/></svg><span>Dengarkan</span></button>'), pelan = el('<label class="saklar"><input type="checkbox"> <span>Pelan</span></label>'); atas.appendChild(b); atas.appendChild(pelan);
    const par = [...teks.querySelectorAll('.par')], usai = () => { membaca = false; par.forEach(x => x.classList.remove('dibaca')); b.lastElementChild.textContent = 'Dengarkan'; };
    b.onclick = () => { if(membaca){ usai(); speechSynthesis.cancel(); return; } speechSynthesis.cancel(); pesan.textContent = ''; membaca = true; b.lastElementChild.textContent = 'Berhenti';
      const baca = i => { if(!membaca || i >= TEKS.length) return usai(); ucap(polos(TEKS[i][2]), pelan.querySelector('input').checked ? .65 : .92, () => { par.forEach((x, n) => x.classList.toggle('dibaca', n === i && membaca)); }, ya => { if(ya) baca(i + 1); else { if(ya === false) pesan.textContent = 'Perangkat ini belum punya suara bahasa Inggris.'; usai(); } }); }; baca(0); };
    addEventListener('pagehide', () => speechSynthesis.cancel());
  });
})();
