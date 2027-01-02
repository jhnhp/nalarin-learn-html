---
judul: Polarisasi dan Hukum Malus
soal: 6, 14 | 14, 20 | 6, 16
ringkas: Polaroid hanya meloloskan cahaya yang bergetar searah dengannya.
pola: sains
sampul: gambar/polaroid.webp
skrip: cahaya
---

## Masalah | Dua lembar yang sama

![Dua lembar plastik yang sama di depan layar laptop. Lembar yang tegak tembus pandang, lembar yang diputar tampak hitam](gambar/polaroid.webp)

Kedua lembar plastik ini sama persis. Yang satu tegak dan tembus pandang. Yang lain diputar seperempat putaran, lalu tampak hitam.

:::tanya
Kenapa memutar plastik bening bisa memadamkan layar?
:::

## Tebak dulu | Tambah satu lembar lagi

Plastik itu bernama **polaroid**.

:::tebak sisipan
Dua polaroid bersilangan tampak hitam. Lalu polaroid ketiga disisipkan miring di antara keduanya. Sekarang …
- tetap hitam
- makin hitam
- * cahayanya muncul lagi
terbukti: Menambah polaroid malah memunculkan cahaya. Buktikan di alat berikut.
meleset: Cahayanya malah muncul lagi. Buktikan di alat berikut.
:::

## Simulasi | Putar polaroidnya

:::alat polaroid Lampu, polaroid, dan layar
Garis di polaroid adalah **sumbu transmisinya**, yaitu arah getar yang lolos. Panah jingga adalah arah getar cahaya.
misi: gelap | Putar polaroid terakhir sampai layarnya gelap
misi: seperempat | Buat cahaya yang sampai ke layar tepat 25%
misi: tembus | Gelapkan lagi, lalu sisipkan polaroid ketiga sampai cahayanya muncul
:::

## Konsep dan contoh | Arah getar yang lolos

:::svg gambar/polarisasi.svg
Goyangan yang searah celah lolos. Yang tegak lurus celah tertahan.
:::

**Polarisasi** adalah tersaringnya arah getar gelombang. Hanya gelombang **transversal** yang bisa dipolarisasi. Bunyi di udara longitudinal, jadi tidak bisa.

:::svg gambar/malus.svg
Polaroid kedua hanya meloloskan bagian getaran yang searah sumbunya.
:::

:::rumus Hukum Malus
Cahaya lampu **tak terpolarisasi**: getarannya ke segala arah. Setelah polaroid pertama (**polarisator**), sisanya setengah:
$$I_1 = \frac{1}{2} I_0$$
Setelah polaroid kedua (**analisator**), dengan $\theta$ sudut antara kedua sumbunya:
$$I_2 = I_1 \cos^2\theta$$
:::

:::jebakan
### Polaroid pertama
salah: Polaroid pertama tidak mengurangi cahaya lampu.
benar: Cahaya lampu berkurang setengah, ke mana pun polaroidnya diputar. Hukum Malus dipakai **mulai polaroid kedua**.
:::

:::contoh Dua polaroid
Cahaya lampu 100 W/m² melewati dua polaroid. Sudut antara sumbunya 45°. Berapa intensitas yang lolos?

1. Setelah polaroid pertama: $I_1 = \frac{1}{2} \times 100 = 50$ W/m².
2. Kuadrat kosinusnya: $\cos^2 45^\circ = \frac{1}{2}$.
3. Setelah polaroid kedua: $I_2 = 50 \times \frac{1}{2} = 25$ W/m².

Jawaban: 25 W/m²
:::

:::bertahap
### Cahaya layar
Cahaya layar laptop sudah terpolarisasi. Intensitasnya 60 W/m². Polaroid dipasang miring 60° terhadap arah getarnya.
1. Cahayanya sudah terpolarisasi, jadi tidak dibagi dua lagi.
2. $\cos^2 60^\circ = \frac{1}{4}$, jadi $I = 60 \times \frac{1}{4} = 15$ W/m²
### Tiga polaroid
Cahaya lampu 80 W/m² melewati tiga polaroid bersudut 0°, 45°, lalu 90°.
1. Setelah yang pertama: $\frac{1}{2} \times 80 = 40$ W/m²
2. Setelah yang kedua: [[20]] W/m²
3. Sudut kedua dan ketiga juga 45°, jadi tinggal [[10]] W/m²
### Mencari sudut
Cahaya lampu 200 W/m² melewati dua polaroid. Yang lolos 25 W/m². Berapa derajat sudut antara sumbunya?
jawab: 60
satuan: derajat
keliru: 69 | Setelah polaroid pertama sisanya 100 W/m², bukan 200 W/m².
keliru: 30 | $\cos^2 30^\circ = \frac{3}{4}$. Yang dicari seperempat.
bahas: Setelah polaroid pertama sisanya 100 W/m². Jadi $\cos^2\theta = \frac{25}{100} = \frac{1}{4}$, $\cos\theta = \frac{1}{2}$, dan sudutnya 60°.
:::

:::info Catatan buku
Halaman 144 menyebut $I_0$ intensitas mula-mula. Di $I = I_0 \cos^2\theta$, itu intensitas **sesudah** polaroid pertama. Kacamata merah-biru di gambarnya juga memisahkan warna, bukan arah getar.
:::

## Di dunia nyata | Kacamata dan layar

:::svg gambar/silau.svg
Silau dari air bergetar **mendatar**. Lensa polaroid bersumbu **tegak** menahannya, jadi ikannya terlihat.
:::

:::nyata
### Layar LCD
ikon: chip
Layar LCD [diapit dua polaroid](https://wp.optics.arizona.edu/oscoutreach/lcd-screen/). Kristal cair di antaranya mengatur cahaya yang lolos di setiap titik.
### Kacamata 3D di bioskop
ikon: lensa
Dua gambar [diproyeksikan dengan polarisasi berbeda](https://en.wikipedia.org/wiki/Polarized_3D_system). Setiap lensa hanya meloloskan satu gambar, jadi mata kiri dan kanan melihat gambar yang berbeda.
:::

## Cek | Uji pemahamanmu

:::cek
Dua polaroid dipasang dengan sumbu saling tegak lurus. Cahaya lampu yang lolos …

- [ ] 50%
- [ ] 25%
- [x] 0%
- [ ] 100%

Petunjuk: Berapa $\cos 90^\circ$?
Pembahasan: $\cos^2 90^\circ = 0$, jadi tidak ada cahaya yang lolos.
:::

:::cek
Cahaya lampu 60 W/m² melewati satu polaroid. Yang lolos …

- [x] 30 W/m², ke mana pun polaroidnya diputar
- [ ] 60 W/m², karena hanya ada satu polaroid
- [ ] 15 W/m², ke mana pun polaroidnya diputar
- [ ] 0 sampai 60 W/m², tergantung arah polaroidnya

Petunjuk: Cahaya lampu bergetar ke segala arah.
Pembahasan: Setengah cahayanya terserap: $\frac{1}{2} \times 60 = 30$ W/m². Arah polaroidnya tidak berpengaruh.
:::

:::cek
Tali digoyang ke atas-bawah, lalu melewati celah pagar yang mendatar. Di balik pagar, talinya …

- [ ] bergoyang sama lebar
- [x] hampir diam
- [ ] bergoyang ke kiri-kanan
- [ ] bergoyang lebih lebar

Petunjuk: Apakah goyangannya searah dengan celahnya?
Pembahasan: Goyangannya tegak lurus celah, jadi tertahan. Cahaya di dua polaroid bersilangan juga begitu.
:::
