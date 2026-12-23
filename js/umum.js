/* Bagian bersama untuk semua halaman: tema, penyaring HTML, dan katalog. Ikon dan tautan ada di js/blok.js. */

const $ = id => document.getElementById(id);
const P = new URLSearchParams(location.search);
const mk = (tag, cls, text) => { const e = document.createElement(tag); if(cls) e.className = cls; if(text != null) e.textContent = text; return e; };
const nat = (a, b) => a.localeCompare(b, 'id', {numeric: true});
const {esc, enc, babUrl, courseUrl, kuisLink, jenisIsi, paketInfo, kelompokOf, kelasLabel, ic, ikonMapel, ikonBab, ikonGrup, kindOf} = Blok;

// Sanitasi HTML konten sebelum dimasukkan ke DOM. Konten tetap mendukung
// markup materi, tetapi elemen aktif dan atribut/event berbahaya dibuang.
function sanitizeHTML(html){
  const template = document.createElement('template');
  template.innerHTML = String(html ?? '');
  template.content.querySelectorAll('script,style,iframe,object,embed,form,input,button,link,meta,base,svg,math').forEach(el => el.remove());
  template.content.querySelectorAll('*').forEach(el => {
    [...el.attributes].forEach(attr => {
      const name = attr.name.toLowerCase();
      const value = attr.value.trim();
      if(name.startsWith('on') || name === 'srcdoc' || name === 'style'){
        el.removeAttribute(attr.name);
        return;
      }
      if(name === 'href' || name === 'src' || name === 'xlink:href' || name === 'action' || name === 'formaction'){
        const isImage = name === 'src' && el.tagName === 'IMG';
        const hasScheme = /^[a-z][a-z0-9+.-]*:/i.test(value);
        const safeScheme = isImage ? /^https?:/i.test(value) : /^(https?:|mailto:|#)/i.test(value);
        const allowed = !/^\/\//.test(value) && !/[\u0000-\u001f]/.test(value) && (!hasScheme || safeScheme);
        if(!allowed){
          el.removeAttribute(attr.name);
        }
      }
    });
  });
  return template.innerHTML;
}

Blok.atur({bersih: sanitizeHTML, jadi: 'jadi' in document.documentElement.dataset});   // data-jadi dipasang scripts/bangun.js

/* ---------- tema (kunci yang sama dengan Nalarin Kuis) ---------- */
const THEME_COLOR = {light: '#2447F9', dark: '#060a1c'};
function setTheme(t){
  document.documentElement.dataset.theme = t;
  const m = document.querySelector('meta[name="theme-color"]'); if(m) m.content = THEME_COLOR[t];
  document.querySelectorAll('iframe.simframe').forEach(f => { try{ if(f.contentWindow && new URL(f.src, location.href).origin === location.origin) f.contentWindow.postMessage({theme: t}, location.origin); }catch(e){} });
  dispatchEvent(new CustomEvent('tema', {detail: t}));   // alat 2D yang menggambar dengan warna tema
}
(function(){
  let t = null; try{ t = localStorage.getItem('nalarin:theme'); }catch(e){}
  setTheme(t || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));
})();
document.addEventListener('DOMContentLoaded', () => {
  const b = $('theme'); if(!b) return;
  b.onclick = () => {
    const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(t); try{ localStorage.setItem('nalarin:theme', t); }catch(e){}
  };
});

// kertas selalu memakai tema terang; setelah mencetak, temanya kembali
let temaLayar = 'light';
addEventListener('beforeprint', () => { temaLayar = document.documentElement.dataset.theme; setTheme('light'); });
addEventListener('afterprint', () => setTheme(temaLayar));

if(!$('ikon')) document.body.insertAdjacentHTML('afterbegin', Blok.sprite());   // halaman jadi sudah membawa ikonnya sendiri

/* ---------- jejak belajar ----------
   Disimpan di perangkat siswa saja, dengan id bab dan id pelajaran (bukan alamat halaman):
   {selesai: {"Kelas7/IPA/04 Gerak dan Gaya": ["gaya-gesek", …]}, terakhir: {bab, p}}
   Id yang sudah tidak ada di materi dibiarkan tersimpan, tetapi tidak dihitung. */
const Jejak = (() => {
  const KUNCI = 'nalarin:belajar';
  const mentah = () => { try{ return localStorage.getItem(KUNCI) || ''; }catch(e){ return ''; } };
  function baca(){
    let d = null; try{ d = JSON.parse(mentah()); }catch(e){}
    const objek = x => x && typeof x === 'object' && !Array.isArray(x);
    const o = {selesai: Object.create(null), terakhir: null}; if(!objek(d)) return o;
    if(objek(d.selesai)) Object.keys(d.selesai).forEach(k => { if(Array.isArray(d.selesai[k])) o.selesai[k] = d.selesai[k]; });
    if(objek(d.terakhir) && d.terakhir.bab) o.terakhir = d.terakhir;
    return o;
  }
  const simpan = d => { try{ localStorage.setItem(KUNCI, JSON.stringify(d)); }catch(e){} };
  return {
    mentah, baca,
    buka(bab, p){ const d = baca(); d.terakhir = {bab, p}; simpan(d); },
    tandai(bab, p){ const d = baca(), s = d.selesai[bab] = d.selesai[bab] || []; if(!s.includes(p)){ s.push(p); simpan(d); } },
    // id pelajaran yang sudah selesai, hanya dari daftar yang masih ada
    selesai(bab, ids){ const s = baca().selesai[bab] || []; return ids.filter(p => s.includes(p)); },
    hapus(){ try{ localStorage.removeItem(KUNCI); }catch(e){} },
  };
})();
// tautan pelajaran diberi centang, juga untuk pembaca layar
function centang(a){
  if(a.classList.contains('selesai')) return;
  a.classList.add('selesai'); a.appendChild(mk('span', 'sr', ' (selesai dibaca)'));
}
function bilahMaju(n, total){
  const e = mk('div', 'maju'); e.innerHTML = '<span class="bilah"><i></i></span><small></small>';
  e.querySelector('i').style.width = (total ? n / total * 100 : 0) + '%';
  e.querySelector('small').textContent = `${n} dari ${total} pelajaran selesai`;
  return e;
}

/* ---------- katalog ---------- */
let _katalog = null;
function loadKatalog(){
  return _katalog || (_katalog = fetch('katalog.json', {cache: 'no-cache'}).then(r => {
    if(!r.ok) throw new Error('katalog.json tidak ditemukan');
    return r.json();
  }));
}
// "Kelas 11" → jenjang untuk pengelompokan di beranda
function jenjang(kelas){
  if(/\bSMP\b/i.test(kelas)) return 'SMP';      // "TKA SMP" ikut grup SMP
  if(/\bSMA\b/i.test(kelas)) return 'SMA';      // "TKA SMA" ikut grup SMA
  const n = parseInt((kelas.match(/\d+/) || [0])[0], 10);
  if(n >= 10) return 'SMA';
  if(n >= 7) return 'SMP';
  return 'Lainnya';
}
// Mapel umum Kelas 10–12 dan mapel wajib TKA sama untuk SMA dan SMK, jadi babnya tampil di kedua jenjang.
// Mapel lain (IPA, Fisika, Ekonomi, dan lainnya) hanya tampil di SMA.
const MAPEL_SMK = ['Bahasa Indonesia', 'Bahasa Inggris', 'Matematika', 'Pendidikan Pancasila', 'PJOK', 'Sejarah'];
const untukSMK = b => jenjang(b.kelas) === 'SMA' && MAPEL_SMK.includes(b.mapel) && kelompokOf(b.kelas, b.mapel) !== 'Pilihan';
function showError(box, msg){
  const sendiri = /^(localhost|127\.0\.0\.1|)$/.test(location.hostname);     // kosong: berkasnya dibuka langsung, tanpa server
  box.innerHTML = `<div class="card empty">${ic('alert', 'width:28px;height:28px')}<p style="margin-top:8px">${msg}</p>
    ${sendiri ? '<p style="font-size:14px;margin-top:6px">Di komputer sendiri, buka situs ini lewat <code>node scripts/bangun.js --lihat</code>.</p>' : ''}</div>`;
}
