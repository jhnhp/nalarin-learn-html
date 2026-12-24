---
judul: Perkalian Silang dan Momen Gaya
soal: 12 | 12 | 16, 20
ringkas: Mur roda macet. Gaya yang sama bisa gagal atau berhasil, tergantung tempat dan arah kamu mendorong kuncinya.
pola: sains
sampul: gambar/roda.webp
skrip: vektor
---

## Masalah | Mur yang macet

![Seseorang menekan ujung kunci roda yang panjang untuk melepas mur roda mobil](gambar/roda.webp)

Mur roda ini macet. Orang itu mendorong di dekat mur, dan murnya diam. Ia pindah ke ujung kunci, lalu murnya lepas.

:::tanya
Gayanya sama. Kenapa letak tangannya berpengaruh?
:::

## Tebak dulu | Menarik searah gagang

:::tebak sejajar
Kalau ujung kunci ditarik 250 N **searah gagangnya**, murnya …
- berputar cepat, karena gayanya besar
- berputar pelan
- * tidak berputar
terbukti: Gaya yang sejajar gagang hanya menarik kuncinya, tidak memutarnya.
meleset: Murnya diam. Gaya yang sejajar gagang hanya menarik kuncinya, tidak memutarnya.
:::

## Simulasi | Lepaskan murnya

:::alat kunci Kunci dan mur roda
Mur ini dikencangkan 100 N·m. Tanda titik di mur berarti vektornya keluar dari gambar, tanda silang berarti masuk.
misi: lepas | Lepaskan murnya dengan gaya 200 N saja
misi: nol | Pakai gaya 250 N, tetapi momen gayanya nol
misi: kencang | Kencangkan murnya dengan momen gaya 50 N·m
:::

## Konsep dan contoh | Hanya yang tegak lurus yang memutar

Kemampuan gaya untuk memutar disebut **momen gaya** atau torsi. Letak pegangan dari mur adalah $\vec{r}$. Perkaliannya disebut **perkalian silang** (*cross product*), dan hasilnya sebuah vektor.

:::rumus Besarnya
$$|\vec{A}\times\vec{B}| = AB\sin\theta$$
$$\tau = rF\sin\theta$$
:::

Lalu ke mana arah vektor hasilnya?

:::lab silang gambar/sim-silang.webp Perkalian silang di atas meja kaca
alt: Tampilan simulasi: vektor A biru dan B jingga di meja kaca berpetak, panah ungu tegak ke atas, dan tangan kanan dengan jempol ke atas
Putar B, lalu cocokkan jempol tangan kanan dengan panah ungunya.
misi: nol | Cari sudut yang membuat hasil kalinya nol
misi: besar | Buat besar hasil kalinya 9
misi: balik | Balikkan panah ungunya tanpa mengubah sudutnya
### Hasil
- Hasil kalinya nol kalau A dan B sejajar, yaitu pada sudut 0° dan 180°.
- Besar 9 tercapai dengan panjang 3 dan 3 yang saling tegak lurus.
- Menukar urutannya membalik arah hasilnya, dan besarnya tetap.
:::

:::tips Kaidah tangan kanan
Putar keempat jari dari vektor pertama ke vektor kedua. **Jempol menunjuk arah hasilnya**, tegak lurus dengan keduanya.
:::

:::svg gambar/putaran-ijk.svg
Searah panah hasilnya positif. Melawan panah hasilnya negatif, misalnya $\hat{j}\times\hat{i} = -\hat{k}$.
:::

:::bertahap
### Mengalikan komponen
Tentukan $\vec{A}\times\vec{B}$ kalau $\vec{A} = 2\hat{i} + 3\hat{j}$ dan $\vec{B} = \hat{i} + 4\hat{k}$.
1. $2\hat{i}\times\hat{i} = 0$, karena sejajar.
2. $2\hat{i}\times 4\hat{k} = -8\hat{j}$, karena melawan panah.
3. $3\hat{j}\times\hat{i} = -3\hat{k}$.
4. $3\hat{j}\times 4\hat{k} = 12\hat{i}$.
5. Hasilnya $12\hat{i} - 8\hat{j} - 3\hat{k}$.
### Momen gaya di bidang datar
Gaya $\vec{F} = 30\hat{i} + 50\hat{j}$ N bekerja di $\vec{r} = 0,2\hat{i} + 0,1\hat{j}$ m dari poros. Berapa momen gayanya?
1. $0,2\hat{i}\times 50\hat{j}$ memberi [[10]] $\hat{k}$.
2. $0,1\hat{j}\times 30\hat{i}$ memberi $-$ [[3]] $\hat{k}$.
3. Jumlahnya [[7]] $\hat{k}$ N·m.
### Coba sendiri
Kunci sepanjang 0,25 m didorong 120 N di ujungnya. Sudutnya 30° terhadap gagang. Berapa momen gayanya?
jawab: 15
satuan: N·m
keliru: 30 | Gayanya tidak tegak lurus. Kalikan dengan sin 30°.
keliru: 26 | Yang memutar adalah bagian yang tegak lurus gagang, jadi pakai sinus.
bahas: $\tau = 0,25 \times 120 \times 0,5 = 15$ N·m.
:::

:::info Catatan buku
Buku halaman 23 menulis bahwa momen gaya memerlukan gaya yang tegak lurus terhadap **perpindahan**. Yang dimaksud adalah tegak lurus terhadap **lengannya**, yaitu garis dari poros ke titik gaya.
:::

## Di dunia nyata | Dari bengkel sampai gim

:::nyata
### Kunci momen
ikon: gir
Mur roda mobil biasanya dikencangkan [80 sampai 120 N·m](https://www.carmudi.co.id/journal/kelihatan-sepele-salah-torsi-mur-roda-mobil-bisa-bikin-ban-lepas/). Bengkel mengukurnya dengan kunci momen.
### Cahaya di gim 3D
ikon: kubus
Arah hadap tiap segitiga dihitung dari [perkalian silang dua sisinya](https://wikis.khronos.org/opengl/Calculating_a_Surface_Normal). Dari situ gim tahu sisi mana yang terang.
:::

## Cek | Uji pemahamanmu

:::cek
Dua vektor besarnya 10 dan 3 satuan. Sudut apitnya 30°. Besar perkalian silangnya …

- [ ] 30
- [ ] 26
- [x] 15
- [ ] 0

Petunjuk: Perkalian silang memakai sinus.
Pembahasan: $10 \times 3 \times \sin 30^\circ = 15$.
:::

:::cek
Arah timur adalah $\hat{i}$, utara $\hat{j}$, dan atas $\hat{k}$. Arah $\hat{k}\times\hat{i}$ …

- [ ] selatan
- [x] utara
- [ ] barat
- [ ] bawah

Petunjuk: Ikuti panah pada lingkaran i, j, k.
Pembahasan: Setelah $\hat{k}$ dan $\hat{i}$, urutan berikutnya adalah $\hat{j}$, yaitu utara.
:::

:::cek
Mur macet didorong 100 N tegak lurus di ujung kunci 30 cm. Cara membuat momen gayanya dua kali lipat …

- [ ] mendorong dengan sudut 45° terhadap gagang
- [ ] memegang di tengah gagang
- [ ] menarik searah gagang
- [x] menyambung gagangnya sampai 60 cm

Petunjuk: Momen gaya sebanding dengan jarak pegangan dari mur.
Pembahasan: Dari $0,3 \times 100 = 30$ N·m menjadi $0,6 \times 100 = 60$ N·m.
:::
