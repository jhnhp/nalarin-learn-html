/* Untuk komputer yang tidak bisa membuka CDN, misalnya Claude Code di cloud: server lokal mengambil
   KaTeX, three.js, dan peta dunia dari salinan npm. Pasang sekali di folder sementara, jangan di repo:

     npm install --prefix /tmp/pustaka katex@0.16.9 three@0.188.0 world-atlas@2.0.2
     export PUSTAKA=/tmp/pustaka/node_modules

   Dipakai `scripts/bangun.js --lihat` dan `contoh/uji/cek.js`. Tanpa PUSTAKA tidak ada yang berubah. */
'use strict';
const fs = require('fs'), path = require('path');
const CDN = /https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/KaTeX\/[\d.]+\/|https:\/\/cdn\.jsdelivr\.net\/npm\/([\w-]+)@[\d.]+\//g;
const FOLDER = process.env.PUSTAKA && path.resolve(process.env.PUSTAKA), AWAL = '/_pustaka/';

module.exports = {
  // isi .html atau .js dengan alamat CDN yang sudah diganti
  lokal: isi => FOLDER ? isi.replace(CDN, (_, nama) => AWAL + (nama || 'katex/dist') + '/') : isi,
  // letak berkas untuk alamat /_pustaka/…, atau null
  letak(alamat){ if(!FOLDER || !alamat.startsWith(AWAL)) return null; const p = path.join(FOLDER, alamat.slice(AWAL.length)); if(!p.startsWith(FOLDER + path.sep)) return null;
    // jsdelivr membuat sendiri berkas .min.js; paket npm three hanya punya versi biasanya
    const biasa = p.replace(/\.min\.js$/, '.js'); return !fs.existsSync(p) && fs.existsSync(biasa) ? biasa : p; },
};
