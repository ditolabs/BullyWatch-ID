# 📋 BullyWatch ID — Catatan Riwayat Versi (Changelog)
Basis Data Terbuka & Radar Pemantauan Kasus Perundungan & Kekerasan Institusi Pendidikan di Indonesia.

---

## [v2.2.0] — 2026-11-29 (Rilis Stabil Terkini)
### ✨ Fitur Baru & UX Enhancement
- **Tactical Search Bar dengan Tombol Fisik `[ Cari ]`:**
  - Menambahkan ikon visual `🔍` di sisi kiri input pencarian.
  - Menambahkan tombol hapus cepat `[ × ]` (*quick clear*) yang muncul otomatis saat ada teks ketikan.
  - Menambahkan tombol fisik `[ Cari ]` di sisi kanan input dan listener tombol `Enter` pada keyboard virtual HP.
  - Menutup keyboard virtual HP secara otomatis (`blur()`) saat tombol ditekan agar layar langsung lega menampilkan kartu hasil pencarian.
- **Kombinasi Dual Mode:** Tetap mempertahankan kemampuan *instant live filter (type-as-you-go)* sekaligus memberi kepastian klik bagi pengguna mobile.

---

## [v2.1.0] — 2026-11-29
### ⚡ Sistem Notifikasi & Real-Time Watcher
- **Talmo Dark Glass Live Toast Notification:**
  - Komponen notifikasi mengambang (*glassmorphism* gelap dengan aksen *cyan*) di pojok kanan bawah desktop / melayang pas di atas layar HP.
  - Dilengkapi indikator radar berkedip (*pulsing radar dot*) bertuliskan `⚡ LIVE UPDATE`.
- **Tombol Aksi "🔍 Lihat Kasus":**
  - Mengarahkan layar secara *smooth scroll* langsung ke kartu kasus yang baru diperbarui.
  - Kartu target otomatis berpendar dengan animasi efek *cyan glow highlight* selama 2,5 detik.
- **Pendeteksi Cerdas 2 Jalur:**
  - *Kunjungan Balik (localStorage):* Membandingkan jumlah kasus terakhir yang dilihat pembaca, memicu toast jika ada penambahan kasus baru.
  - *Live Background Watcher:* Memeriksa pembaruan `data.js` secara hening setiap 45 detik saat pembaca sedang berada di web.

---

## [v2.0.0] — 2026-11-29
### 🏛️ Milestone Arsip Nasional 10 Tahun (2016–2026)
- **Ekspansi Basis Data Masif:**
  - Melonjakkan total basis data dari 47 kasus menjadi **74 kasus terverifikasi nasional** yang mencakup 10 tahun penuh (2016 hingga 2026).
  - Mengintegrasikan kasus-kasus *landmark* historis: Kasus Diksar Mapala UII Gunung Lawu (2017), Taruna Akpol Semarang (2017), Taruna STIP Jakarta (2017 & 2024), Mahasiswa Autisme Gunadarma (2017), Siswi Thamrin City (2017), MOS SMA Taruna Indonesia Palembang (2019), Taruna ATKP Makassar (2019), Audrey Pontianak (2019), SMPN 147 Ciracas (2020), Ponpes Gontor (2022), SMP Cimanggu Cilacap (2023), SD Tambun Bekasi amputasi (2023), hingga kasus SMAN 7 Malang (2026).
- **Integrasi Kasus Surabaya (Disabilitas):**
  - Kasus bocah disabilitas Z (10) di Rungkut Medokan Ayu Surabaya (vonis 6 bulan pembinaan ABH Polrestabes Surabaya, Okt 2026).
  - Kasus pengeroyokan siswa ABK AM (16) di SMK Tegalsari Surabaya (Feb 2026).
- **Banner Resmi UNICEF & KPPPA Indonesia:**
  - Memasang infografis data statistik resmi nasional: 41% pelajar pernah dirundung (PISA), 2 dari 3 anak mengalami kekerasan, dan ~40% bunuh diri anak dipicu perundungan, lengkap dengan tautan unduh lembar fakta resmi UNICEF.
- **Perluasan Radar GPS:** Menambahkan koordinat untuk 16 kota/kabupaten baru di Sumatera, Jawa, Bali, Kalimantan, Sulawesi, hingga Gorontalo.

---

## [v1.4.0] — 2026-11-29
### 🛡️ Pengerasan Kode & Perbaikan Kritis (Tri-Role Protocol)
- **Fix Critical Scope Bug:** Memperbaiki `ReferenceError: sumberType is not defined` pada fungsi `applyFilters()`, memulihkan KPI angka 0 dan status *"Memuat kasus..."*.
- **Pembaruan Header:** Mengubah teks header kanan atas menjadi *"Diperbarui otomatis dengan Gemini AI"*.
- **Uji Otomatis AST / Node.js:** Menerapkan pengujian sintaks mesin sebelum setiap proses *git commit/push*.

---

## [v1.3.0] — 2026-11-29
### 🌐 Intelijen Sumber Media Sosial & Viralitas
- **Deteksi Sumber Viral:** Membedakan asal kasus yang pecah pertama kali di media sosial (`𝕏 Viral X`, `📸 Viral Sosmed`, `📰 Media Pers`).
- **Ergonomi Header Kartu & Tabel:** Menampilkan lencana sumber viral langsung di header setiap kartu kasus dan di kolom kedua tabel agar terbaca jelas di HP tanpa perlu geser layar.
- **Dropdown Filter Sumber:** Menambahkan filter kategori sumber media sosial pada panel filter.

---

## [v1.2.0] — 2026-11-29
### 🤖 Otomasi Scraper & Penjadwalan Cron
- **Penyisiran Otomatis GitHub Actions:** Menjalankan pemantauan Google News RSS dan media investigasi setiap 30 menit sekali (`*/30 * * * *`).
- **Injeksi Gemini AI Scraper:** Mengonfigurasi rahasia `GEMINI_API_KEY` untuk ekstraksi entitas otomatis (nama sekolah, tanggal, lokasi, kategori perundungan, status hukum, dan anonimitas anak sesuai UU No. 35/2014 & UU SPPA No. 11/2012).

---

## [v1.1.0] — 2026-11-29
### 🎨 Ergonomi Tampilan & Peta Taktis Dark
- **Optimasi Mobile:** Memangkas tinggi peta menjadi `240px` agar proporsional di layar ponsel, serta merampingkan padding kartu menjadi `12px 14px`.
- **OpenStreetMap Dark Filter:** Menerapkan filter CSS invert taktis pada tile OpenStreetMap untuk menghilangkan *watermark* API key basemap CARTO.
- **Urutan Kronologis Ketat:** Memastikan seluruh kasus tersortir menurun (*latest first*) dari tanggal terbaru 2026 ke tahun-tahun sebelumnya.

---

## [v1.0.0] — 2026-11-29
### 🚀 Inisiasi Proyek Awal
- Peluncuran repositori `BullyWatch-ID` di GitHub dengan tema arsitektur gelap (Talmo Studio Planner).
- Matriks 4 KPI utama (Insiden Tercatat, Total Korban, Sanksi/Vonis Hukum, Wilayah Terdampak).
- Peta sebaran interaktif Leaflet.js dan grafik tren batang Chart.js.
- Dual view switcher (Tampilan Kartu Dossier & Tampilan Tabel Data).
- Komitmen etika perlindungan identitas anak di bawah umur.
