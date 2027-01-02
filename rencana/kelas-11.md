# Rencana tulis ulang Kelas 11

Dibuat 23 Desember 2026. Isinya status penulisan ulang bab Kelas 11 di branch `SMA`, dengan gaya [halaman contoh](../contoh/README.md). Standar isinya ada di [rencana utama, bagian 6](nalarin-learn.md#6-standar-pelajaran-baru), dan langkahnya di [cara mengerjakan satu bab](kelas-7.md#cara-mengerjakan-satu-bab).

Yang tidak berubah: soal dan kunci kuis, nama folder bab, dan alamat pelajaran lama. Pelajaran yang digabung diteruskan dengan `lama:`.

## Matematika

Keempat bab dikerjakan bersamaan di cloud. Setiap sesi hanya mengubah folder babnya, gambarnya, dan baris babnya di tabel ini. Daftar pelajaran, peta soal, dan yang perlu dicek di buku ditulis di `bab.md` masing-masing.

| | Bab | Pelajaran | Daftar render |
|---|---|---:|---|
| ☑ | Matematika 1 Analisis Data Bivariat | 14 | `daftar-render-sma-11-mtk1.json` |
| ☑ | Matematika 2 Komposisi Fungsi dan Fungsi Invers | 13 | `daftar-render-sma-11-mtk2.json` |
| ☑ | Matematika 3 Transformasi Fungsi | 12 | `daftar-render-sma-11-mtk3.json` |
| ☑ | Matematika 4 Lingkaran | 15 | `daftar-render-sma-11-mtk4.json` |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, isi banyak pelajarannya, dan tulis ✔ di belakang judulnya setelah masuk `main`.

Ke-93 gambarnya sudah dirender penuh di Google Colab pada 24 Desember 2026 (`"jadi": true` di keempat daftar). Tidak ada lagi yang masih pratinjau.

## Fisika

Ketujuh bab dikerjakan bersamaan di cloud, mulai 24 Desember 2026, dengan aturan yang sama seperti Matematika. Setiap sesi hanya mengubah folder babnya, gambarnya, entri babnya di `katalog.json`, dan baris babnya di tabel ini.

Bukunya [Fisika Kelas 11](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Fisika-BS-KLS-XI.pdf). Halaman PDF = halaman buku ditambah 22.

| | Bab | Pelajaran | Halaman buku | Daftar render |
|---|---|---:|---|---|
| ☑ | Fisika 1 Vektor | 13 | 1–26 | `daftar-render-sma-11-fis1.json` |
| ☑ | Fisika 2 Kinematika | 17 | 27–62 | `daftar-render-sma-11-fis2.json` |
| ☑ | Fisika 3 Dinamika Gerak Partikel | 22 | 63–88 | `daftar-render-sma-11-fis3.json` |
| ☑ | Fisika 4 Fluida | 18 | 89–114 | `daftar-render-sma-11-fis4.json` |
| ☑ | Fisika 5 Gelombang, Bunyi, dan Cahaya | 17 | 115–148 | `daftar-render-sma-11-fis5.json` |
| ☑ | Fisika 6 Kalor | 17 | 149–172 | `daftar-render-sma-11-fis6.json` |
| ☑ | Fisika 7 Termodinamika | 17 | 173–206 | `daftar-render-sma-11-fis7.json` |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, isi banyak pelajarannya, dan tulis ✔ di belakang judulnya setelah masuk `main`.

- **Kuis:** setiap bab punya tiga paket. Paket 1 sudah lama ada di Learn. Paket 2 dan 3 disalin dari repo [Kuis](https://github.com/jhnhp/Kuis) dengan persetujuan pemilik (24 Desember 2026), dan sekarang ada untuk ketujuh bab. Materinya dicocokkan dengan ketiganya sejak awal.
- **Gambar:** adegannya ditulis di `contoh/blender/adegan_f11_<nama>.py`, satu berkas per bab. Nama adegannya tidak boleh sama dengan nama di berkas adegan lain. Gambar dipasang sebagai pratinjau dulu (`"jadi": false`), lalu render penuh ketujuh bab dikumpulkan dalam satu runtime Google Colab.

## Kimia

Ketujuh bab dikerjakan bersamaan di cloud, mulai 26 Desember 2026, dengan aturan yang sama seperti Fisika. Setiap sesi hanya mengubah folder babnya, gambarnya, entri babnya di `katalog.json`, dan baris babnya di tabel ini. Evaluasi Akhir ditulis setelah ketujuhnya selesai.

Bukunya [Kimia Kelas 11](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Kimia-BS-KLS-XI.pdf). Halaman PDF = halaman buku ditambah 14.

| | Bab | Pelajaran | Halaman buku | Daftar render | Awalan adegan |
|---|---|---:|---|---|---|
| ☐ | Kimia 1 Struktur Atom dan Sistem Periodik Unsur | | 1–30 | `daftar-render-sma-11-kim1.json` | `k11a_` |
| ☑ | Kimia 2 Ikatan Kimia | 18 | 31–62 | `daftar-render-sma-11-kim2.json` | `k11i_` |
| ☐ | Kimia 3 Stoikiometri | | 63–88 | `daftar-render-sma-11-kim3.json` | `k11s_` |
| ☐ | Kimia 4 Hidrokarbon | | 89–118 | `daftar-render-sma-11-kim4.json` | `k11h_` |
| ☐ | Kimia 5 Termokimia | | 119–154 | `daftar-render-sma-11-kim5.json` | `k11t_` |
| ☐ | Kimia 6 Kinetika Kimia | | 155–184 | `daftar-render-sma-11-kim6.json` | `k11l_` |
| ☐ | Kimia 7 Kesetimbangan Kimia | | 185–210 | `daftar-render-sma-11-kim7.json` | `k11e_` |
| ☐ | Kimia 8 Evaluasi Akhir | | semua | `daftar-render-sma-11-kim8.json` | `k11z_` |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, isi banyak pelajarannya, dan tulis ✔ di belakang judulnya setelah masuk `main`.

- **Kuis:** semua paketnya sudah ada di Learn. Bab 5 punya dua paket, bab lain satu.
- **Gambar:** adegannya ditulis di `contoh/blender/adegan_k11_<nama>.py`, satu berkas per bab, dan semua nama adegannya memakai awalan di tabel supaya tidak kembar. Gambar dipasang sebagai pratinjau dulu (`"jadi": false`), lalu render penuh ketujuh bab dikumpulkan dalam satu runtime Google Colab.
- **Rumus kimia** ditulis seperti di Kelas 10: `$\mathrm{H_2O}$`, `$\mathrm{Na^+}$`, dan reaksinya memakai `\rightarrow`. KaTeX di sini belum punya `\ce{}`.
- **Warna atom** sama di semua bab, mengikuti gambar Kelas 10: H putih, C abu gelap, O merah, N biru, Cl hijau, S kuning. Tambahan untuk Kelas 11: Na ungu. Elektron biru, proton merah, dan neutron abu.
