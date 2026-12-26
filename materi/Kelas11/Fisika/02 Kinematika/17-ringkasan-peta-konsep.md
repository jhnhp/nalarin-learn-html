---
judul: Rangkuman dan Latihan Campuran
ringkas: Sebelum memilih rumus, lihat dulu percepatannya. Apakah nol, tetap, atau terus berbelok?
pola: rangkuman
---

## Peta konsep | Lihat percepatannya dulu

:::svg gambar/peta-gerak.svg
Hijau kecepatannya, merah bata percepatannya.
:::

:::alur Satu benda
Gambar geraknya dan pilih arah positifnya
**Bagaimana percepatannya?**
- Nol: GLB
- Tetap dan segaris dengan geraknya: GLBB
- $g$ ke bawah sambil bergerak mendatar: hitung x dan y terpisah
- Diberi rumus yang memuat $t$: turunkan atau integralkan
- Berputar: pakai $\theta$, $\omega$, dan $\alpha$
:::

:::alur Dua benda
Pakai titik acuan dan waktu mulai yang sama
**Apa yang ditanyakan?**
- Bertemu atau menyusul: samakan posisinya
- Dilihat dari benda lain: kurangkan kecepatannya
- Dibawa arus atau *travelator*: jumlahkan kecepatannya
- Roda yang dirantai atau bersinggungan: kelajuan tepinya sama
- Roda sepusat: kecepatan sudutnya sama
:::

## Lembar rangkuman | Satu halaman untuk dicetak

:::rangkuman Rangkuman Kinematika
Semua yang perlu diingat dari bab ini dalam satu lembar.

### Posisi dan perpindahan
$\Delta\vec{r} = \vec{r}_2 - \vec{r}_1$. Jarak adalah panjang lintasannya.

### Rata-rata
Kelajuan $= \frac{\text{jarak total}}{\text{waktu total}}$. Kecepatan $= \frac{\Delta\vec{r}}{\Delta t}$.

### Gerak relatif
$v_{BA} = v_B - v_A$. Arah yang berlawanan diberi tanda negatif.

### Menyeberang sungai
Haluan tegak lurus: $t = \frac{L}{v_p}$, hanyut $v_a t$. Tiba tepat di seberang: $v = \sqrt{v_p^2 - v_a^2}$.

### Kecepatan dan percepatan sesaat
$v = \frac{dx}{dt}$ dan $a = \frac{dv}{dt}$. Untuk arah sebaliknya, integralkan. Melambat kalau $a$ berlawanan arah dengan $v$.

### Grafik
Kemiringan grafik posisi: kecepatan. Kemiringan grafik kecepatan: percepatan, dan luasnya perpindahan.

### GLB dan GLBB
- GLB: $x = x_0 + vt$
- $v = v_0 + at$
- $\Delta x = v_0t + \frac12at^2$
- $v^2 = v_0^2 + 2a\,\Delta x$

### Jarak henti
$v_0t_r + \frac{v_0^2}{2a}$. Kelajuan dua kali, jarak pengeremannya empat kali.

### Gerak vertikal
Percepatannya selalu $g$ ke bawah. Di puncak $v = 0$ dan $h = \frac{v_0^2}{2g}$.

### Dilempar mendatar
$x = v_0t$, dan jatuhnya $y = \frac12gt^2$.

### Gerak parabola
$v_x = v_0\cos\theta$ tetap, $v_y = v_0\sin\theta - gt$. Kalau mendarat sama tinggi: $h = \frac{v_0^2\sin^2\theta}{2g}$ dan $R = \frac{v_0^2\sin 2\theta}{g}$.

### Gerak melingkar beraturan
$\omega = 2\pi f = \frac{2\pi}{T}$, $v = \omega r$, dan $a_s = \frac{v^2}{r} = \omega^2r$ ke pusat.

### Roda yang terhubung
Dirantai atau bersinggungan: $\omega_1r_1 = \omega_2r_2$. Sepusat: $\omega_1 = \omega_2$.

### Melingkar berubah beraturan
Rumus GLBB dengan $\theta$, $\omega$, $\alpha$. Di tepinya $a_t = \alpha r$ dan $a = \sqrt{a_t^2 + a_s^2}$.
:::

## Jebakan umum | Cari yang pernah kamu lakukan

| Salah | Benar |
|---|---|
| Pergi 40 km/jam, pulang 60 km/jam, jadi rata-ratanya 50 km/jam | 48 km/jam, karena waktu perginya lebih lama |
| Percepatan negatif berarti melambat | Melambat kalau $a$ berlawanan arah dengan $v$ |
| Di titik tertinggi percepatannya nol | Percepatannya tetap $g$ ke bawah |
| Kelajuan dua kali, jarak pengereman dua kali | Empat kali |
| Luas di bawah sumbu waktu selalu ditambahkan | Untuk perpindahan, luas itu dikurangkan |
| Benda yang dilempar mendatar jatuh lebih lambat | Sama lama dengan benda yang dijatuhkan |
| Berputar dengan kelajuan tetap berarti tanpa percepatan | Ada percepatan ke pusat |
| Dua gir yang dirantai berputar sama cepat | Yang sama kelajuan tepinya |

## Latihan campuran | Caranya tidak diberi tahu

:::cek
Lift dipercepat dari keadaan diam sampai 4 m/s dalam 3 s. Setelah melaju tetap 6 s, lift melambat dan berhenti dalam 2 s. Tinggi yang ditempuhnya …

- [ ] 24 m
- [x] 34 m
- [ ] 44 m
- [ ] 22 m

Petunjuk: Gambar grafik kecepatannya, lalu hitung luasnya.
Pembahasan: Luasnya $\frac12 \times 3 \times 4 + 6 \times 4 + \frac12 \times 2 \times 4 = 34$ m. Hasil 44 m muncul kalau lift dianggap melaju 4 m/s sejak awal.
:::

:::cek
Dua mobil remot berhadapan sejauh 22,5 m. Keduanya mulai dari diam dan saling mendekat dengan percepatan 3 m/s² dan 2 m/s². Keduanya bertemu setelah …

- [x] 3 s
- [ ] 2,1 s
- [ ] 4,5 s
- [ ] 9 s

Petunjuk: Jarak yang ditempuh keduanya berjumlah 22,5 m.
Pembahasan: Jarak keduanya $\frac12 \times 3 \times t^2 + \frac12 \times 2 \times t^2$, yaitu $2,5t^2$. Dari $2,5t^2 = 22,5$ diperoleh $t^2 = 9$, jadi $t = 3$ s.
:::

:::cek
Bola ditendang 25 m/s dengan sudut 53° ke arah dinding sejauh 30 m. Pakai $\sin 53^\circ \approx 0,8$ dan $\cos 53^\circ \approx 0,6$. Bola mengenai dinding pada ketinggian …

- [ ] 60 m
- [ ] 40 m
- [x] 20 m
- [ ] 30 m

Petunjuk: Cari waktunya dulu dari gerak mendatar.
Pembahasan: Waktunya $\frac{30}{25 \times 0,6} = 2$ s, jadi tingginya $25 \times 0,8 \times 2 - 5 \times 2^2 = 20$ m. Hasil 40 m muncul kalau gravitasinya lupa dihitung.
:::

:::cek
Jarum menit sebuah jam dinding dua kali lebih panjang daripada jarum jamnya. Perbandingan kelajuan ujung jarum menit dan ujung jarum jam adalah …

- [ ] 2 : 1
- [ ] 6 : 1
- [x] 24 : 1
- [ ] 12 : 1

Petunjuk: Saat jarum jam berputar sekali, berapa kali jarum menit berputar?
Pembahasan: Jarum menit berputar 12 kali lebih cepat dan panjangnya 2 kali. Karena $v = \omega r$, kelajuannya $12 \times 2 = 24$ kali, atau 24 : 1.
:::

:::cek
Keretamu melaju lurus dengan kecepatan tetap. Di dalamnya, kamu melempar bola tegak lurus ke atas. Bola itu jatuh …

- [ ] di belakangmu, karena keretanya terus maju
- [x] kembali ke tanganmu
- [ ] di depanmu, karena terdorong kereta
- [ ] di sampingmu, karena udaranya diam

Petunjuk: Berapa kecepatan mendatar bola saat lepas dari tanganmu?
Pembahasan: Bola bergerak mendatar secepat kereta, sama seperti kamu, jadi kembali ke tanganmu. Dilihat dari luar kereta, lintasannya parabola.
:::

:::kuis
Ada 3 paket, masing-masing 20 soal dengan pembahasan, dari posisi dan perpindahan sampai gerak parabola dan gerak melingkar. Kerjakan satu paket dulu, lalu pakai yang lain untuk latihan tambahan.
:::
