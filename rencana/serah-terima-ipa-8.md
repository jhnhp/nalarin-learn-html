# Serah terima: IPA 8 Perubahan Iklim (Kelas 10)

Dibuat 23 Desember 2026, untuk sesi yang mengerjakan bab ini tanpa PDF buku. Hapus berkas ini setelah babnya selesai dan isinya sudah pindah ke `bab.md`.

**Keadaan:** 14 dari 15 bab Kelas 10 di branch `SMA` sudah bergaya baru. Tinggal bab ini. Isi lamanya masih ada di `materi/Kelas10/IPA/08 Perubahan Iklim/bab.json`, belum ada satu pun naskah barunya.

**Contoh yang ditiru:** `materi/Kelas10/IPA/07 Energi Terbarukan/` (naskah, `bab.md`, `alat/energi.js`, `uji-alat.js`) dan `contoh/blender/adegan_energi.py`.

## Daftar pelajaran

Nama berkas memakai alamat lama supaya tautannya tetap jalan. Angka soal dari `Kuis/Kelas10/IPA/08 Perubahan Iklim/soal.json`.

| # | Alamat (nama berkas) | Judul | Soal | Pembuka | Alat dan misinya |
|---:|---|---|---|---|---|
| 1 | `cuaca-vs-iklim-dan-atmosfer` | Cuaca atau Iklim? | 1, 2 | Hari yang dingin di tengah kemarau panjang | Kumpulkan suhu harian sampai rata-rata 30 tahunnya terlihat |
| 2 | `fisika-efek-rumah-kaca-antropogenik` | Selimut Bumi | 8 | Dua planet: satu berselimut, satu tidak | **Cerita bab ini** (Foote, Tyndall, Keeling). Atur CO₂ dan lihat panas yang masuk dan keluar |
| 3 | `penyebab-antropogenik-utama` | Dari Mana Gasnya | 5, 12, 13 | Hutan yang dibakar untuk kebun | Seimbangkan sumber dan penyerap karbon |
| 4 | `satu-liter-bensin` (baru) | Satu Liter Bensin | 10, 19, 20 | Knalpot di lampu merah | Setarakan pembakaran, lalu hitung massa CO₂ |
| 5 | `feedback-loop-iklim-albedo` | Es yang Memantulkan | 7 | Beruang kutub di es yang menyusut | Cairkan esnya, lihat panas yang terserap bertambah |
| 6 | `dampak-oseanografi-pengasaman-laut` | Laut yang Memanas dan Naik | 14, 16 | Karang yang memutih | Naikkan suhu air, lalu hitung laut naik ditambah tanah turun |
| 7 | `el-nino-dan-la-nina` (baru) | El Niño dan La Niña | 17, 18 | Sawah retak dan sawah terendam | Pindahkan air hangat di Pasifik, lihat hujannya pindah. Ganti `sim/enso.html` |
| 8 | `dampak-cuaca-ekstrem-dan-sosial` | Panen, Air, dan Penyakit | 11 | Nyamuk yang bisa hidup di dataran tinggi | Naikkan suhu, lihat daerah nyamuk meluas |
| 9 | `lapisan-ozon-dan-protokol-montreal` | Lubang Ozon | 3, 4, 9 | Kaleng semprot tahun 1970-an | Satu atom klorin merusak ozon berkali-kali. Ganti `sim/ozon.html` |
| 10 | `mitigasi-adaptasi-dan-kebijakan-paris` | Mitigasi dan Adaptasi | 6, 15 | Kota pesisir yang menyusun rencana | Susun rencana kota dengan anggaran terbatas |
| 11 | `ringkasan-peta-konsep` | Rangkuman dan Latihan Campuran | – | – | – |

Angka yang dipakai kuis, jangan dipakai di contoh, cek, atau tebak: laut naik 5 mm/tahun dengan tanah turun 7 cm/tahun (soal 16); curah hujan 560, 410, 180, dan 400 mm (17, 18); $\mathrm{2C_8H_{18} + 25O_2}$ dan 57 g isooktana (19, 20). Untuk pelajaran 4 pakai bahan bakar lain, misalnya $\mathrm{C_7H_{16} + 11O_2 \rightarrow 7CO_2 + 8H_2O}$.

## Isi buku siswa, Bab VIII, halaman 231–272 (ringkasan)

- 234: perubahan iklim menurut PBB adalah perubahan suhu dan pola cuaca jangka panjang. Iklim adalah pola cuaca di suatu daerah dalam waktu lama.
- 235–239, gejalanya: suhu Bumi naik; suhu laut naik; es menyusut (es putih memantulkan panas; es laut Arktik musim panas berkurang 12,2% per dekade; es Jayawijaya tersisa sekitar 1%); muka laut naik 97 mm dengan rata-rata 3,3 mm per tahun, sedangkan di pesisir seperti Semarang tanahnya ikut turun.
- 239–241: El Niño menghangatkan Pasifik tengah dan timur, sehingga Indonesia kering. La Niña sebaliknya, Indonesia lebih basah. Netral di antaranya.
- 242–245, dampaknya: kekeringan, banjir, gagal panen, penyakit (demam berdarah, malaria, diare), karang memutih, beruang kutub, dan jenis kelamin penyu yang ditentukan suhu pasir (267).
- 246–249: kurva Keeling sejak 1958; efek rumah kaca yang wajar menjaga Bumi sekitar 15 °C.
- 249–259, penyebabnya: alih fungsi lahan, freon (CFC) dan ozon, kendaraan dan katalitik konverter, plastik dari minyak bumi, sampah organik yang tertutup (metana).
- 260–263: mitigasi mengurangi gasnya (hutan, plastik), adaptasi menyesuaikan diri (varietas tahan kering).
- 263–264: Perjanjian Paris, UNFCCC (Rio 1992), IPCC.

### Kekeliruan di buku (tulis di `bab.md`; yang penting jadi kotak "Catatan buku")

- 235 dan 263: target Paris ditulis "di bawah 1,5 °C". Yang benar jauh di bawah 2 °C, dan diupayakan 1,5 °C.
- 243: kalimat tentang tanaman busuk terendam menyebut El Niño, seharusnya La Niña.
- 246: CO₂ disebut terus naik sejak zaman Eosen. Kenaikan yang dibahas terjadi sejak zaman industri.
- 247: ppm dijelaskan sebagai mg per kg. Untuk gas di udara, ppm adalah banyak molekul per sejuta molekul udara.
- 247: belerang dioksida, NO, dan NO₂ dimasukkan sebagai gas rumah kaca. Yang utama uap air, CO₂, metana, N₂O, dan ozon.
- 248: inframerah disebut dipantulkan dan tidak bisa keluar. Yang terjadi: diserap lalu dipancarkan lagi ke segala arah, dan sebagian tetap lepas.
- 248: kenaikan suhu 0,6–0,9 °C sudah usang.
- 251: Freon 22 ditulis CHClF₃. Yang benar [CHClF₂](https://en.wikipedia.org/wiki/Chlorodifluoromethane).
- 252: HFC disebut menaikkan CO₂. HFC sendiri gas rumah kaca yang kuat.
- 254: $\mathrm{2N_2 + 5O_2 \rightarrow 2N_2O_2}$ tidak setara, seharusnya $\mathrm{2N_2O_5}$. Persamaan NOx di sebelahnya memakai N dan Oₓ, seharusnya $\mathrm{N_2}$ dan $\mathrm{O_2}$.

## Fakta yang sudah dicek (23 Desember 2026)

- [Eunice Foote](https://en.wikipedia.org/wiki/Eunice_Newton_Foote), 1856: dua tabung kaca, empat termometer, dan pompa udara. Tabung berisi CO₂ paling panas, lalu ia menulis bahwa atmosfer berisi gas itu akan membuat Bumi panas.
- [John Tyndall](https://en.wikipedia.org/wiki/John_Tyndall), 1859: mengukur gas yang menyerap panas.
- [Kurva Keeling](https://en.wikipedia.org/wiki/Keeling_Curve): Maret 1958 di Mauna Loa, 313 ppm. Angka terbaru belum ada di halaman itu, ambil dari NOAA.
- [NASA, suhu](https://science.nasa.gov/earth/explore/earth-indicators/global-temperature/): tahun 2025 1,19 °C di atas rata-rata 1951–1980.
- [Protokol Montreal](https://en.wikipedia.org/wiki/Montreal_Protocol): disepakati 16 September 1987, berlaku 1 Januari 1989. Ozon pulih sekitar 2040, dan sekitar 2066 di Antarktika.
- [Penipisan ozon](https://en.wikipedia.org/wiki/Ozone_depletion): Molina dan Rowland 1974, lubang di Antarktika diumumkan 1985. Angka "100.000 molekul ozon per atom klorin" **belum dicek** di teks aslinya.
- [Perjanjian Paris](https://en.wikipedia.org/wiki/Paris_Agreement): disepakati 12 Desember 2015, dibuka untuk ditandatangani 22 April 2016.
- [Puncak Jaya](https://en.wikipedia.org/wiki/Puncak_Jaya): gletsernya tinggal 0,165 km² pada 2024, hilang sekitar 99% sejak 1850.
- [Metana](https://www.epa.gov/ghgemissions/understanding-global-warming-potentials): 27–30 kali CO₂ dalam 100 tahun.

## Aturan yang gampang terlewat

- Satu rumus satu baris `$$ … $$`. Dua rumus yang digabung dengan `\qquad` terpotong setelah tanda = di layar HP (keluhan pemilik).
- Tabel paling banyak 3 kolom pendek, teks di gambar minimal 13 px, dan misi alat tidak boleh sudah tercapai sejak awal.
- `lapor()` dipanggil paling banyak sekali sedetik selama animasi, karena misi baru dinilai 420 ms setelah laporan terakhir.
- Simulasi `efek-rumah-kaca.html` milik Kelas 9, jangan diubah. Simulasi lama di `sim/` bab ini boleh tidak dipakai lagi, tetapi berkasnya dibiarkan.
- Gambar didaftarkan di `contoh/blender/daftar-render-sma.json`. Yang belum dirender penuh tetap `"jadi": false`, nanti dirender di laptop.
