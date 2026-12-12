# CHANGELOG — Platform SPK Asesmen Karakter, Minat & Talenta

Seluruh perubahan kode, basis pengetahuan, migrasi skema, serta sesi diskusi/audit arsitektur (kronologis non-kode) dicatat secara kronologis di sini.

---

## [2026-12-07] Tombol Melayang Panah ke Atas (*Scroll-to-Top*) Bertema Marun-Emas UTI
**Jenis:** Peningkatan Navigasi Mobile-Friendly Tanpa Mengganggu Konten

### Rincian Perubahan
1. **Tombol Melayang Panah ke Atas ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html), [`portal_index_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/portal_index_template.html), [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py), & [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html)):**
   - Menambahkan tombol melayang `#btn-scroll-top` berukuran ringkas (`38px` di HP / `42px` di desktop) di sudut kanan bawah yang tersembunyi di bagian atas halaman dan hanya muncul halus setelah *scroll* `> 300px` (serta otomatis disembunyikan saat cetak PDF).
   - Khusus `edutalent_lite_teknokrat.html` (`body.theme-uti`) hadir dalam gradasi **marun & bingkai emas khas UTI**, sedangkan edisi Polos tetap netral dan bebas kebocoran.

---

## [2026-12-07] Pembaca & Penghitung Kunjungan Dekat Footer + Log `05_Statistik_Kunjungan`
**Jenis:** Analitik Kunjungan Real-Time Ramah Privasi (Zero-CDN + Apps Script Owner)

### Rincian Perubahan
1. **Bar Penghitung & Pembaca Kunjungan Dekat Footer ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html), [`portal_index_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/portal_index_template.html), & [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py)):**
   - Menambahkan komponen `.visit-bar` tepat di atas informasi penafian/*copyright* footer pada Portal Utama (`index.html`) dan seluruh 6 Edisi Lite (termasuk UTI) untuk menampilkan statistik **Kunjungan Halaman**, **Pengunjung Unik**, **Hari Ini**, dan **Total Portal**, dengan fallback otomatis **Mode Lokal** saat offline.
2. **Endpoint Agregat Publik + Tab Spreadsheet `05_Statistik_Kunjungan` ([`owner_evidence_apps_script.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/owner_evidence_apps_script.gs)):**
   - Memperluas `doGet` agar endpoint `?action=visit` mencatat kunjungan anonim ke tab baru **`05_Statistik_Kunjungan`** dan mengembalikan hitungan agregat publik saja (seluruh data hasil/eviden peserta tetap terkunci ketat oleh `OWNER_ADMIN_KEY`).

---

## [2026-12-07] Favicon Tab Browser Khusus Edisi UTI (Emblem Gabungan UTI + EduTalent `ET`)
**Jenis:** Penguatan Identitas Visual Tab Browser Eksklusif (`edutalent_lite_teknokrat.html`)

### Rincian Perubahan
1. **Aset Emblem Terkurasi ([`favicon_uti_edutalent.png`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/assets/favicon_uti_edutalent.png)):**
   - Merancang ikon tab browser `64×64` bergaya lencana/emblem UKM Teknokrat (lingkaran marun-emas resmi, medali lambang UTI resmi di bagian utama, serta segel biru-emas **`ET` EduTalent** di sisi kanan bawah), dikompresi Zero-CDN `2.501` bytes.
2. **Injeksi Eksklusif (`__FAVICON_TAG__`) di [`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html), [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py), & [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html):**
   - Aktif **khusus** pada [`teknokrat_kuliah.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/teknokrat_kuliah.json) (`edutalent_lite_teknokrat.html`), tetap **0 kebocoran ikon/data URI** di seluruh edisi Polos maupun SMK Budi Karya, dengan ukuran akhir `< 1 MB`.

---

## [2026-12-07] Penambahan Tautan Media Sosial Resmi UTI di Samping Tombol WhatsApp & Hub Kontak
**Jenis:** Peningkatan Akses Kanal Resmi & Pemasaran Konsultatif

### Rincian Perubahan
1. **Basis Pengetahuan Media Sosial Resmi ([`institutions_kb_v1.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/institutions_kb_v1.json) & [`08_PROFIL_MITRA_DAN_INSTITUSI.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/08_PROFIL_MITRA_DAN_INSTITUSI.md)):**
   - Menambahkan 6 kanal resmi terverifikasi: **Instagram** (`@teknokrat_official`), **IG PMB** (`@pmbteknokrat`), **TikTok** (`@teknokrat_university`), **YouTube** (`Universitas Teknokrat Indonesia`), **Facebook** (`teknokrat`), dan **X / Twitter** (`@teknokrat_id`).
2. **Tampilan Tautan Media Sosial di Samping WhatsApp ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html)):**
   - Menambahkan chip tautan media sosial resmi di samping tombol WhatsApp pada strip konsultasi **Halaman Menu**, panel rekomendasi **Hasil Asesmen** (RIASEC & *smart routing*), serta daftar lengkap 6 akun pada tab **Jalur Masuk, Beasiswa & Kontak**, tetap generik (0 kebocoran mitra di edisi Polos) dan `< 1 MB`.

---

## [2026-12-07] Direktori Narahubung Resmi UTI (`SPMB/Fakultas/S2/Beasiswa`) & Pemasaran Konsultatif Berbasis Hasil Asesmen
**Jenis:** Peningkatan Konversi & *Parent Trust* (Non-Hype Consultative Enrollment Marketing)

### Rincian Perubahan
1. **Direktori Contact Person Lengkap ([`institutions_kb_v1.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/institutions_kb_v1.json#L29-L48) & [`08_PROFIL_MITRA_DAN_INSTITUSI.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/08_PROFIL_MITRA_DAN_INSTITUSI.md)):**
   - Menambahkan tautan WhatsApp klik langsung untuk **3 Admin SPMB S1** (`+62 822-7992-0145`, `+62 882-6808-5279`, `+62 857-0960-4066`), **Narahubung Fakultas & S2** (**FTIK** `+62 812-7811-5505`, **FEB** `+62 815-3939-0065`, **FSIP** `+62 823-8010-5115`, **Pascasarjana S2** `+62 822-7865-1992`), dan **Beasiswa KIP & Yayasan** (`+62 858-3051-2141` + `linktr.ee/beasiswateknokrat`).
2. **Pemasaran Konsultatif Tanpa Kesan Lebay ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html) & [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py)):**
   - Di halaman **Hasil Asesmen**, card showcase otomatis mendeteksi fakultas dari prodi paling selaras dan menyiapkan tombol **Chat Admin Fakultas / SPMB / Beasiswa** dengan teks pesan konsultasi otomatis yang memuat profil **RIASEC** dan prodi rekomendasi peserta.
   - Menambahkan **Kotak Jaminan Orang Tua & Wali** (akreditasi, KIP-Kuliah gratis formulir, & `e-Parent`) di tab *Jalur Masuk, Beasiswa & Kontak* sambil tetap menjaga **0 kebocoran mitra** di seluruh edisi Polos.

---

## [2026-12-07] Card Showcase Kampus UTI Terdedikasi (`edutalent_lite_teknokrat.html` + 4 Foto Resmi + Link Sumber)
**Jenis:** Rilis UI Etalase Kampus UTI di Halaman Menu & Hasil Asesmen (`campus_showcase`)

### Rincian Perubahan
1. **4 Foto Pendukung Kampus Resmi Zero-CDN ([`platform_core/lite/assets/`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/assets/)):**
   - Menambahkan `uti_showcase_kampus.webp`, `uti_showcase_lab.webp`, `uti_showcase_inovasi.webp`, dan `uti_showcase_juara.webp` (`390×260`, `12.4–20.0 KB`), tersemat hanya di `edutalent_lite_teknokrat.html` bersama optimasi `--uti-banner-img` agar ukuran file tetap `< 1 MB`.
2. **Card Showcase Terpisah 5 Tab di [`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html) & [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py):**
   - Ditenagai otomatis dari SSoT [`institutions_kb_v1.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/institutions_kb_v1.json) tanpa membocorkan data mitra ke edisi Polos: **(1) Ringkasan & Akreditasi** (4 foto + 6 KPI + Visi/Misi + USP), **(2) Program Studi (14 Prodi)**, **(3) Peringkat & Prestasi** (masing-masing dengan tautan **Baca Sumber Resmi ↗**), **(4) UKM & Organisasi (44 wadah)**, serta **(5) Jalur Masuk & Beasiswa**.
   - Di halaman **Hasil Asesmen**, card showcase otomatis menyorot Prodi dan UKM/Komunitas UTI yang paling selaras dengan profil Top-3 **RIASEC** peserta.

---

## [2026-12-07] Basis Pengetahuan Multi-Institusi & Profil Lengkap Terverifikasi Universitas Teknokrat Indonesia (`institutions_kb_v1.json`)
**Jenis:** Penambahan SSoT Institusi, Dokumentasi Basis Pengetahuan Dual-Layer (`08`), & Rancangan Tabel DB Relasional

### Rincian Perubahan
1. **SSoT Multi-Institusi Lapisan 2 ([`institutions_kb_v1.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/institutions_kb_v1.json)):**
   - Memuat skema reusable lintas kampus, sekolah, perusahaan, dan lembaga (`uti_teknokrat` & `smk_budi_karya_natar`).
   - Memuat data resmi terverifikasi UTI (`2026-12-07`): Akreditasi BAN-PT SK `600/SK/BAN-PT/Ak/2.0/PT/IX/2026` (2026–2034), ISO `9001:2015`, 4 prodi terakreditasi internasional **ACQUIN Jerman (Unconditional 6 thn)** & 3 prodi **IABEE**, seluruh **14 prodi resmi (`12 S1 + 2 S2`)**, 9 peringkat dunia/ASEAN/nasional (WURI #1, AppliedHE #1 ASEAN Riset, Webometrics, 4ICU, GreenMetric, Riset ITS #1 Sumbagsel, Top 5% Peneliti Dunia, KSTI 4 Besar), prestasi 2026, **44 wadah kemahasiswaan** (`4 BEM + 13 HIMA + 22 UKM + 5 Komunitas`) terpetakan kode RIASEC, *Enrichment Track* SKPI 30 poin, *Teknokrat Global Connect*, fasilitas & layanan digital, jalur SPMB + Beasiswa KIP/Yayasan, dan narasi USP marketing berbasis bukti.
2. **Dokumen Markdown Lapisan 1 & Tata Kelola ([`08_PROFIL_MITRA_DAN_INSTITUSI.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/08_PROFIL_MITRA_DAN_INSTITUSI.md), [`kb_master.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/kb_master.json), [`DB_MIGRATIONS.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/docs/DB_MIGRATIONS.md)):**
   - Menambahkan aturan anti-halusinasi pemasaran `KB-MKT-01` serta rancangan DDL SQL & rollback untuk tabel **`institution_profiles`** dan **`institution_knowledge_items`**.
3. **Validasi Otomatis ([`asesmen_cli.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/tools/asesmen_cli.py) & [`test_ssot_integrity.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/tests/test_ssot_integrity.py)):**
   - Menambahkan pengecekan integritas `institutions_kb_v1.json`, kesesuaian `14/14` prodi UTI, `44` ormawa/UKM/komunitas, dan isolasi edisi Polos.

---

## [2026-12-07] Penambahan Jalur Lanjut Pascasarjana Resmi UTI: `S2 Ilmu Komputer` & `S2 Bahasa Inggris`
**Jenis:** Pemutakhiran Data Prodi Resmi UTI (`teknokrat.ac.id/program-studi/`) & Basis Profesi SSoT

### Rincian Perubahan
1. **Kelengkapan 14 Prodi Resmi UTI (`12 S1 + 2 S2`) ([`teknokrat_kuliah.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/teknokrat_kuliah.json#L44-L59), [`kemitraan_uti_smk_budikarya.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/kemitraan_uti_smk_budikarya.json#L49-L64)):**
   - Menambahkan `"S2 Ilmu Komputer"` dan `"S2 Bahasa Inggris"` ke `campus_partner_prodi` tanpa membuka *false positive* ke prodi S2 kampus lain (`S2 Linguistik Terapan`, `S2 Kesehatan Masyarakat`, dll.).
2. **Penautan Jalur Lanjut S2 di [`professions_v12.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/professions_v12.json):**
   - Menautkan **`S2 Ilmu Komputer (Lanjut Pascasarjana)`** ke profesi terkait (`1, 2, 3, 4, 5, 8, 34, 51`) dan **`S2 Bahasa Inggris (Lanjut Pascasarjana)`** ke profesi terkait (`31, 34, 44, 51, 57, 102, 104`) di akhir daftar `kuliah_prodi` agar jalur masuk S1 tetap tampil lebih dahulu.
3. **Alias Magister & Regresi Otomatis ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html#L2334-L2345), [`test_lite_html_smoke.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/tests/test_lite_html_smoke.py)):**
   - Menambahkan alias `magister ilmu komputer` / `magister bahasa inggris` pada `normProdiCore` dan memverifikasi ketepatan 14 prodi UTI (`0` *false positive*).

---

## [2026-12-07] Banner Latar Belakang Gedung Ikonik Kampus Universitas Teknokrat Indonesia (`edutalent_lite_teknokrat.html`)
**Jenis:** Peningkatan Identitas Visual *Kampus Sang Juara* (`uti_sang_juara`)

### Rincian Perubahan
1. **Aset Panorama Gedung Kampus UTI Bertransparansi Halus ([`uti_campus_banner.webp`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/assets/uti_campus_banner.webp)):**
   - Diolah dari foto resmi kampus [`teknokrat.ac.id`](https://teknokrat.ac.id) menampilkan **Gedung Utama A (TEKNOKRAT)**, **Gelanggang Mahasiswa**, **Kubah Emas Masjid Asmaul Yusuf**, hingga **Gedung Maroon & Kaca Patri Siger/Tapis Lampung** dalam format WebP berkanal alpha (`840×300`, `32.4 KB`) dengan *feathering* kiri-kanan agar menyatu proporsional tanpa merusak rasio gedung.
2. **Integrasi Zero-CDN Eksklusif Tema UTI ([`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py), [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html), & [`teknokrat_kuliah.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/teknokrat_kuliah.json)):**
   - Disematkan inline via `data:image/webp;base64,` dengan posisi jendela panorama `68% center`, *scrim* keterbacaan teks marun di kiri/kanan, tombol kontrol `.topbar-right` tersusun rapi (*frosted dark-crimson pill*), dukungan otomatis **Light & Dark Mode**, serta tata letak responsif mobile (`@media (max-width: 820px)`).
   - Edisi Polos dan Kemitraan tetap 100% terisolasi (`0` kebocoran data URI banner).

---

## [2026-12-07] Paket 1 EduTalent Lite: Dark Mode, Bilingual `ID / EN` (196 Soal Bahasa Inggris), & Penyeragaman Kredit Pengembang
**Jenis:** Peningkatan UX & Internasionalisasi *Paket 1* (Khusus Seluruh Edisi EduTalent Lite + Studio FE)

### Rincian Perubahan
1. **Penyeragaman Bahasa Kredit Pengembang ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html)):**
   - Saat mode **Bahasa Indonesia (`ID`)**: tampil seragam **`Dikembangkan oleh`** → **`Rakhmat Dedi Gunawan & Tim`**.
   - Saat mode **Bahasa Inggris (`EN`)**: tampil seragam **`Developed by`** → **`Rakhmat Dedi Gunawan & Team`**.
2. **Sakelar Dark Mode Persisten + Proteksi Cetak PDF:**
   - Menambahkan tombol `Gelap / Terang` (`Dark / Light`) di bilah atas seluruh edisi Lite dengan penyimpanan otomatis `localStorage` (`edutalent_pref_theme`).
   - Khusus edisi UTI (`edutalent_lite_teknokrat.html` & `smk_budikarya`), CSS `body.theme-uti.dark-mode` disuntikkan secara terpisah via `extra_css` di [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py) dan [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html) sehingga edisi Polos tetap `0` kebocoran token mitra.
   - Menambahkan aturan `@media print` agar pencetakan PDF Kartu Tindak Lanjut A4 selalu menggunakan kertas putih bersih meski pengguna sedang mengaktifkan Dark Mode.
3. **Bilingual `ID / EN` Paket 1 + 196 Butir Soal Bahasa Inggris ([`questions_v12.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/questions_v12.json)):**
   - Menambahkan varian `"wording": { ..., "en": "..." }` untuk seluruh **196 butir soal** dengan menjaga penguncian polaritas (termasuk butir `Reflektif`).
   - Menerjemahkan seluruh teks antarmuka Lite (header, menu, formulir identitas, kuis, skala Likert, tinjauan jawaban, 29 label dimensi, 6 tema RIASEC, laporan hasil, saran modul AI, badge validitas, serta subjudul accordion profesi), sementara **nama institusi, tagline kampus/sekolah, nama prodi resmi (`S1 Informatika`, dst.), dan nama regulasi (`UU PLP`, `UU PDP`) dipertahankan asli**.

---

## [2026-12-07] Perbaikan Ketepatan Penandaan 12 Prodi S1 UTI (`[ERR-AMK-019]` Anti-*False Positive*)
**Jenis:** Perbaikan Bug Pencocokan Prodi Kampus (`isCampusPartnerProdi`) & Penguncian 12 Prodi Resmi `teknokrat.ac.id/program-studi/`

### Rincian Perubahan
1. **Penguncian 12 Prodi S1 Resmi UTI ([`teknokrat_kuliah.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/teknokrat_kuliah.json) & [`kemitraan_uti_smk_budikarya.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/kemitraan_uti_smk_budikarya.json)):**
   - Menyesuaikan `campus_partner_prodi` tepat kepada 12 Prodi S1 resmi (FSIP 4, FEB 2, FTIK 6) lengkap dengan prefiks `S1 ...` dan menghapus kata kunci longgar yang sempat terbawa.
2. **Pencocokan Ketat Jenjang + Nama Inti ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html)):**
   - Mengganti pencarian substring `.indexOf()` dengan pencocokan jenjang (`d3`/`d4`/`s1`/`s2`/`s3`/`ppg`) dan kesamaan segmen persis, sehingga **`D4 Transportasi Udara / Manajemen Lalu Lintas Udara`**, `D4 Sistem Informasi Geografis`, `D3 Manajemen Informatika`, `S1 Akuntansi Syariah`, maupun `S1 Pendidikan Teknologi Informasi` **tidak lagi** keliru dilabeli `Tersedia di UTI`.
3. **Verifikasi Regresi Otomatis ([`test_lite_html_smoke.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/tests/test_lite_html_smoke.py)):**
   - Menambahkan `test_uti_prodi_matcher_zero_false_positives` menyapu seluruh 132 profesi (`0` prodi `D3`/`D4`/`PPG` cocok, seluruh 12 prodi S1 UTI cocok 100%).

---

## [2026-12-06] Edisi Khusus Kampus Universitas Teknokrat Indonesia — Kelas XII → Kuliah (`edutalent_lite_teknokrat.html`)
**Jenis:** Rilis Edisi Khusus Kampus UTI Lintas Sekolah (`uti_sang_juara` Vibe + Persiapan Ekspansi `campus_showcase`)

### Rincian Perubahan
1. **Profil Khusus Kampus UTI Lintas Sekolah ([`teknokrat_kuliah.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/teknokrat_kuliah.json) -> [`edutalent_lite_teknokrat.html`](http://localhost/edutalent-asesmen/platform_core/dist/edutalent_lite_teknokrat.html)):**
   - Dibuat khusus untuk siswa SMA/SMK/MA Kelas XII lintas sekolah (`school.enabled: false`, `target_pathway_type: "sma_to_kuliah"`, `audience_wording: "sma"`) tanpa mengunci sekolah mitra tertentu.
   - Mengaktifkan logo UTI & sorotan **`Tersedia di UTI`** di seluruh prodi S1 FTIK, FEB, dan FSIP yang relevan, serta menyediakan kerangka `campus_showcase` siap isi untuk fase ekspansi informasi prodi, UKM, organisasi, kekhususan, visi-misi, dan prestasi.
2. **Identitas Visual *Kampus Sang Juara* (`theme-uti` di [`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html) & [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py)):**
   - Menambahkan tema khusus `style_variant: "uti_sang_juara"` dengan *topbar* Merah Marun Teknokrat beraksen Emas Sang Juara (`#991b1b` / `#d97706`) dan latar hangat bersih (`#fff8f6` → `#fef2f2`), sambil tetap menjaga `edutalent_lite_smp.html`, `edutalent_lite_kuliah.html`, `edutalent_lite_semua_jenjang.html`, dan `edutalent_lite_umum_karir.html` bersih tanpa bocoran branding UTI.

---

## [2026-12-05] Pemisahan Tegas Edisi SMP (`edutalent_lite_smp.html`) vs Edisi Umum & Karier (`edutalent_lite_umum_karir.html`)
**Jenis:** Pemisahan Konteks Tujuan & Tautan Portal (SMP Penjurusan vs Umum/Tentukan/Ganti/Tambah Karier)

### Rincian Perubahan
1. **Profil Dedicated Siswa SMP ([`smp_smasmk_polos.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/smp_smasmk_polos.json) -> [`edutalent_lite_smp.html`](http://localhost/edutalent-asesmen/platform_core/dist/edutalent_lite_smp.html)):**
   - Menggantikan profil campuran lama `umum_polos.json` / `edutalent_lite_umum.html` dengan edisi khusus siswa SMP/MTs (`audience_wording: "smp"`, dropdown khusus kelas VII–IX SMP/MTs & calon pendaftar SPMB/PPDB SMA/SMK/MA).
2. **Penajaman Edisi Umum & Karier ([`umum_karir_polos.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/umum_karir_polos.json) -> [`edutalent_lite_umum_karir.html`](http://localhost/edutalent-asesmen/platform_core/dist/edutalent_lite_umum_karir.html)):**
   - Memfokuskan judul, deskripsi Portal, dan pilihan status peserta untuk masyarakat umum, pekerja, ASN, dan mahasiswa dalam menentukan arah karier, mempertimbangkan ganti karier (*career switch*), atau menambah karier sampingan/lanjutan.
3. **Label Header Kontekstual ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html), [`build_lite.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/build_lite.py), & [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html)):**
   - Menghapus teks statis *"Edisi Demo Umum (Lite v2)"* di header dan menggantinya dengan lencana kontekstual sesuai jalur (`Edisi SMP -> SMA/SMK/MA`, `Edisi SMA/SMK/MA -> Kuliah`, `Edisi Semua Jenjang`, atau `Edisi Umum & Karier`).

---

## [2026-12-05] Dashboard Hasil Sekolah/Guru BK (Per Sesi + Excel), Pengayaan 132 Profesi (Accordion Default-Hide), & Aktivasi Telemetri Owner
**Jenis:** Portal Sekolah Terisolasi, Pengayaan Peta Karir `132` Profesi (Prodi + Skill + Karakter + Non-Formal), & Aktivasi Master Owner

### Rincian Perubahan
1. **Dashboard Hasil Sekolah & Guru BK ([`school_dashboard_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/school_dashboard_template.html) & [`gsheet_apps_script_template.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/gsheet_apps_script_template.gs)):**
   - Menerbitkan [`school_dashboard.html`](http://localhost/edutalent-asesmen/platform_core/dist/school_dashboard.html) sebagai kartu ke-7 di Portal Utama agar Guru BK / operator sekolah dapat melihat hasil ujian siswa per **Sesi/Tanggal**, memfilter kelas & validitas, mencetak detail individu maupun rekap kelas (PDF A4), serta mengekspor **Excel Sesi 2-Sheet (`.xls`)** & `.csv` (UTF-8 BOM `;` anti-*CSV Injection*).
   - Mendukung **3 sumber data**: tarik online Google Sheets sekolah terlindungi `SCHOOL_ACCESS_KEY` (`doGet`), riwayat offline perangkat lab (`localStorage`), maupun impor `.csv`. Menarik bersih opsi `Ulasan` dari skrip sekolah agar evaluasi tetap *owner-only*.
2. **Pengayaan Lengkap `132` Profesi ([`professions_v12.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/professions_v12.json)) & UI Accordion *Default-Hide* ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html)):**
   - Memperluas seluruh `132` profesi dari rata-rata 1–2 prodi menjadi **`3–5` alternatif jurusan kuliah** (S1/D4/D3/Kedinasan), **`3–4` jalur peningkatan non-formal** (pelatihan, kursus, bootcamp, sertifikasi BNSP/industri, komunitas), **`skill_utama`**, **`skill_pendukung`**, serta **Karakter & Pola Kerja Kunci** (`deriveProfessionCharacters`) yang diturunkan langsung dari vektor SPK v11.1.
   - Menerapkan panel lipat `<details class="prof-acc">` dalam kondisi awal **tersembunyi (*default hide*)** baik di **Peta Karir** (lengkap dengan tombol `Buka Semua Detail` / `Tutup Semua Detail` & pencarian terindeks lintas skill/bootcamp) maupun di **Top 5 Rekomendasi Profesi** pada halaman hasil.
3. **Aktivasi Endpoint *Write-Only* Master Owner:**
   - Menanamkan URL Web App `/exec` *write-only* milik Master Owner di seluruh 5 profil aktif Portal dan mengisinya otomatis pada input URL di `owner_dashboard.html` (tetap nol rahasia `OWNER_ADMIN_KEY` di kode publik).

---

## [2026-12-05] Sistem Eviden Audit Full & Portal Evaluasi Khusus Owner (Zero-Trust Dual Telemetry)
**Jenis:** Pemisahan Akses Evaluasi (*Owner-Only*), Penyimpanan Eviden 5-Tab Master Spreadsheet, & Ekspor Excel 4-Sheet

### Rincian Perubahan
1. **Master Google Spreadsheet 5-Tab Pribadi & Apps Script Zero-Trust ([`owner_evidence_apps_script.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/owner_evidence_apps_script.gs)):**
   - Menyiapkan Master Spreadsheet pribadi `EduTalent Master Eviden & Penilaian Kinerja SPK (v12)` (`5` tab terstruktur: `00_Dashboard_KPI`, `01_Ringkasan_Hasil`, `02_Vektor_29_Dimensi`, `03_Eviden_Jawaban_Mentah`, `04_Penilaian_User_UX`) beserta formula KPI terkalibrasi lokal Indonesia (`;`).
   - Memisahkan endpoint *write-only* `doPost` (`evidence_bundle` & `review`) dari endpoint pembacaan `doGet` yang dilindungi verifikasi `OWNER_ADMIN_KEY` *constant-time* pada Google `ScriptProperties` (tanpa rahasia tertanam di GitHub Pages).
2. **Portal Audit Khusus Owner & Ekspor Excel 4-Sheet ([`owner_dashboard_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/owner_dashboard_template.html)):**
   - Membangun `owner_dashboard.html` Zero-CDN dengan gerbang kunci runtime `OWNER_ADMIN_KEY` (*sessionStorage* + opsi simpan lokal & tombol `Kunci & Keluar`), filter per jalur/validitas/kata kunci, penampil JSON eviden lokal, dan generator **1 file Excel Multi-Sheet (`.xls` SpreadsheetML 4 tab)** lengkap dengan netralisasi OWASP formula injection.
3. **Isolasi Penilaian User dari Guru BK & Pelacakan Eviden Mentah ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html) & [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html)):**
   - Setiap sesi kini menghasilkan `Session_ID` unik beserta `buildEvidenceBundle(...)` (`summary`, `vectors_29`, `Answers_JSON`, `Timings_MS_JSON`, `Top5_Breakdown_JSON`) yang terkirim otomatis ke `owner_telemetry_url` *write-only*.
   - Menarik ulang akses rekap ulasan (`Unduh Rekap Ulasan`) dari modal Guru BK dan mengarahkan ulasan user secara eksklusif ke Master Owner, serta menambahkan kolom `cfg-owner-gsheet` + skrip 5-tab di Studio Generator.

---

## [2026-12-05] Penyatuan UX Semua Jenjang (5-Audiens `196` Soal, `Umum/Karier`, `Semua Jenjang`) & Evaluasi Kesesuaian Hasil + UX
**Jenis:** Overhaul Kontekstual Seluruh Jenjang, Pemisahan Mahasiswa/Pekerja/ASN, Kartu Evaluasi *Face Validity* & UX, & Portal 6 Kartu

### Rincian Perubahan
1. **Pengayaan 5 Gaya Bahasa Kontekstual Seluruh 196 Butir (`questions_v12.json`):**
   - Menyesuaikan formulasi `smp`, `sma`, `mahasiswa`, `pekerja`, dan `umum` di seluruh `196` butir soal (`196/196` pembedaan di mayoritas pasangan segmen dan `>= 169/196` di semua pasangan), serta memperbaiki `audience_wording: "auto"` pada profil umum dan memisahkan dropdown `Mahasiswa` vs `Karyawan / ASN / Profesional` pada mode lintas jenjang.
2. **Adaptasi UX, Kartu Konseling/Karier & QR per Jalur (`lite_app_template.html`):**
   - Jalur `umum_karir` kini bebas istilah siswa/Guru BK (*Mode Standar Karier*, *Kartu Aksi Pengembangan Karier & Panduan Mentor/HR*, jalur kualifikasi & portofolio), QR ringkas beradaptasi per jalur (`Prodi:` untuk kuliah, `Dom:` untuk karier, `SMA:/SMK:` untuk menengah), serta filter Peta Karir dinamis membaca **13 Domain**.
3. **Suite Penilaian Kesesuaian Hasil (*Face Validity*) & Pengalaman Aplikasi (UX):**
   - Menambahkan kartu evaluasi di halaman hasil (Kesesuaian Profil `1–5`, Persentase Kecocokan Diri `0–100%`, Kesesuaian Rekomendasi `1–5`, Kemudahan UX `1–5`, Kejelasan Bahasa `1–5`, Kejelasan Laporan `1–5`, dan Saran), sinkronisasi otomatis ke *tab* **`Ulasan`** Google Sheets (`18` kolom), serta ekspor **`Rekap Ulasan (.csv)`** offline (`16` kolom UTF-8 BOM `;` anti-formula injection).
4. **2 Edisi Baru di Portal GitHub Pages (`6` Kartu Publik):**
   - Menerbitkan [`edutalent_lite_semua_jenjang.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/semua_jenjang_polos.json) dan [`edutalent_lite_umum_karir.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/umum_karir_polos.json) langsung ke Portal GitHub Pages serta memverifikasi **`27 / 27 unittest PASS`**.

---

## [2026-12-05] Tri-Channel Export Suite (PDF + QR Konseling, Excel CSV Offline, & Google Sheets Sync Otomatis)
**Jenis:** Fitur Laporan Peserta & Guru BK (Opsi A + B + C), Studio v2.2, & Keamanan CSV Injection

### Rincian Perubahan
1. **Opsi C — Kartu Tindak Lanjut Peserta & Konseling Guru BK + QR Ringkas ([`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html)):**
   - Menambahkan **encoder QR Code SVG 100% Zero-CDN** (ISO/IEC 18004 Byte Mode EC Level L, V1–V10 dengan GF(256) Reed-Solomon) dan kartu siap cetak A4 berisi **3 Langkah Tindak Lanjut Peserta**, **Panduan Situasional Guru BK** (validitas + area pengembangan), kotak paraf konselor, serta tombol **`Salin Kode Ringkas`**.
2. **Opsi A — Rekap Excel Offline (`.csv` UTF-8 BOM `;`) & Rekap Kelas Multi-Siswa:**
   - Menambahkan tombol **`Unduh Excel (.csv)`** 27 kolom dengan **netralisasi OWASP CSV Formula Injection** (`=`, `+`, `-`, `@`) dan modal **`Rekap Kelas Offline`** untuk mengumpulkan riwayat seluruh siswa pada perangkat lab komputer sekolah serta tombol **`Bersihkan Riwayat Perangkat (UU PDP)`**.
3. **Opsi B — Sinkronisasi Otomatis ke Google Sheets Sekolah ([`gsheet_apps_script_template.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/gsheet_apps_script_template.gs)):**
   - Mengirim hasil asesmen secara otomatis ke Google Sheets Guru BK saat `gsheet_url` diisi di Studio, dilengkapi antrean offline (*auto-flush* saat peramban kembali online) dan modal **`Lihat & Salin Skrip Google Sheets (Code.gs)`** di [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html).
4. **Verifikasi Otomatis (`27 / 27 unittest OK`):**
   - Menambahkan uji Node VM untuk encoder QR SVG V1–V10, netralisasi formula CSV, antarmuka Opsi A/B/C, dan kompilasi `export_options` pada Studio `v2.2`.

---

## [2026-12-05] Portal GitHub Pages Berkelanjutan (`edutalent-asesmen-portal`) & Perintah `publish-pages`
**Jenis:** Publikasi Portal Web Resmi Zero-CDN & Otomatisasi Sinkronisasi Rilis

### Rincian Perubahan
1. **Portal Web EduTalent Asesmen Mandiri ([`portal_index_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/portal_index_template.html)):**
   - Menambahkan halaman utama portal `index.html` yang dibangun otomatis oleh `build_lite.py --all` beserta statistik SSoT (`196` butir soal, `34` konsentrasi SMK 10 Bidang, `6` klaster SMA + `3` MA/MAK, `38` Prodi SNBP, `132` profesi) dan kartu akses cepat lintas edisi (Umum, Kuliah, Kemitraan UTI + SMK Budi Karya, & Studio Generator).
2. **Otomatisasi Rilis Berkelanjutan (`asesmen_cli.py` `v1.5` $\rightarrow$ `publish-pages`):**
   - Menjalankan alur *fail-closed* `build_lite.py --all` $\rightarrow$ `unittest` (`26` pengujian) $\rightarrow$ `audit-core` $\rightarrow$ sinkronisasi daftar putih publik (`index.html`, 4 HTML Lite/Studio, `build_manifest.json`, `.nojekyll`, `README.md`) ke repositori publik [`rakhmatdedigaiasistenngoding-crypto/edutalent-asesmen-portal`](https://github.com/rakhmatdedigaiasistenngoding-crypto/edutalent-asesmen-portal).
3. **Aturan Permanen Sinkronisasi (`.agents/AGENTS.md` Bagian 16):**
   - Menetapkan kewajiban menjalankan `publish-pages` setiap kali terjadi perubahan terverifikasi di `platform_core/`, sambil mengisolasi penuh folder tata kelola internal (`.agents/`, `ai_asesmen/`, log QA) dan tidak mengubah repositori generasi lama `EduTalent`.

---

## [2026-12-04] SSoT v12 (196 Soal Multi-Audiens & Spektrum Nasional), SPK Engine v11.1, Studio FE v2.1, & Diagnostik `Hasil_Asesmen_RDG.json`
**Jenis:** Overhaul Kualitas Instrumen SSoT v12, Kalibrasi Mesin SPK v11.1, Fix Studio `[ERR-AMK-017]`, Adopsi Standar Dokumentasi SIMRS, & Pengujian 10 Persona Emas

### Rincian Perubahan
1. **Diagnostik Empiris `Hasil_Asesmen_RDG.json` & Root-Cause Calibration:**
   - Menganalisis berkas jawaban uji pengguna ([`Hasil_Asesmen_RDG.json`](file:///C:/Users/RDG/Downloads/Hasil_Asesmen_RDG.json)) dan menemukan 5 penyebab hasil terasa janggal: (a) Mode Trial 23 soal hanya memakai 1 butir/dimensi (skor ekstrem 0% / 100% tanpa keseimbangan Positif-Reflektif); (b) Raw Cosine di `v11.0` menggelembungkan skor profil datar (`All-3 = 83.39%`, `trait.cosine = 88.3%`); (c) `top_strengths` mempromosikan dimensi netral `50% == 50%` (`artistic` 100% fit) di atas kekuatan sejati `social 100%`; (d) bias `0.30 * Realistic` pada `recommendSmaVsSmk`; dan (e) bug `[ERR-AMK-017]` pada Studio yang menyisakan Base64 logo (~193 KB) saat beralih ke mode Polos.
2. **Canonical SSoT v12 ([`platform_core/ssot/`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/dimensions_v12.json)):**
   - **Bank Soal 196 Butir (`questions_v12.json`):** 184 butir inti seimbang ketat **5 Positif + 3 Reflektif** per 23 dimensi + 12 butir **Modul 5 Akademik** (`academic_pref`: 6 dimensi × 1P+1R), bebas pernyataan multi-klausa, dilengkapi **5 varian gaya bahasa** (`smp`, `sma`, `mahasiswa`, `pekerja`, `umum`), dengan pengurutan *Deterministic Interleaved Sequencing*.
   - **Katalog Jalur Nasional Lengkap (`pathways_national_v12.json`):** Diperluas ke **34 Konsentrasi Keahlian SMK** mencakup **seluruh 10 Bidang Keahlian Kepmendikbudristek 244/M/2024**, **6 Klaster SMA Fase F** (Permendikbudristek 12/2024), **3 Jalur MA/MAK**, serta **38 Prodi SNBP Nasional** (345/M/2022).
   - **132 Profesi Lintas 13 Domain (`professions_v12.json`):** Penambahan domain Konstruksi, Energi, Tambang, & Maritim serta pemetaan `prodi_codes` dan `smk_konsentrasi_codes` terverifikasi.
3. **SPK Engine v11.1 ([`spk_engine_v11.js`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/engine/spk_engine_v11.js) & [`spk_engine_v11.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/engine/spk_engine_v11.py)):**
   - Penggantian Raw Cosine ke **Centered Cosine / Pearson Shape + Calibrated RMSE** (`hybrid_prox_centered` `1.35 * RMSE`, `symmetric_prox` `1.25 * RMSE`, `formal_saw` `1.15 * meanAbs`), penalti profil datar (`sdU < 0.04 -> shape = 0.35`), seleksi kekuatan sejati (`user_pct >= 60% & target_pct >= 60%`), dan formula SMA/MA vs SMK + Prodi SNBP bebas bias `Realistic`.
4. **Studio FE v2.1, Lite v12 Build, & Dokumentasi SIMRS:**
   - Memperbaiki purge `logo_data_uri` saat mode Polos (`[ERR-AMK-017]`), menyembunyikan tombol teknis JSON (`show_research_json_export: false`), mengganti label `Muat Profil (.json)` / `Simpan Profil (.json)`, menambahkan selector `Gaya Bahasa Soal`, checklist 34 SMK terkelompok 10 Bidang, serta mode baru **Cepat (46/52)**, **Standar (92/104)**, **Lengkap (184/196)**, dan **Simulasi Cepat (opt-in)**.
   - Melengkapi dokumentasi ala SIMRS: [`AI_MISTAKES_LOG.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/docs/AI_MISTAKES_LOG.md) (`ERR-AMK-014..018`), [`BACKLOG_FUTURE_IDEAS.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/docs/BACKLOG_FUTURE_IDEAS.md), serta panduan modul (`module_ssot_bank_soal.md`, `module_spk_engine.md`, `module_lite_studio.md`).
5. **Verifikasi Otomatis (`asesmen_cli.py` v1.4 & 25 Unit Tests):**
   - **25/25 `unittest` lulus penuh** termasuk **10 Golden Persona Tests** & paritas JS vs Python $< 10^{-6}$; `audit-kb` dan `audit-core` lulus 0 `BLOCKER`.

---

## [2026-12-04] Relokasi ke `Proyek_live`, Lite Generator Studio FE, Permanent Bandar Lampung Footer, & Dual-Link Browser Rule
**Jenis:** Relokasi Proyek Aktif, Pembuatan Frontend Studio Generator, Pembaruan Aturan SIMRS (`[ERR-AMK-013]`), & Multi-Pathway Edisi Lite

### Rincian Perubahan
1. **Relokasi Proyek Aktif & Pemasangan Localhost Apache Junction:**
   - Memindahkan seluruh direktori proyek aktif (`.agents/`, `ai_asesmen/`, `docs/`, `platform_core/`) ke [`d:\OneDrive\Documents\Proyek_live\EduTalent-Asesmen-Mandiri`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/README.md).
   - Menjaga folder generasi sebelumnya tetap utuh tanpa diubah pada `d:\OneDrive\Documents\Pengembangan Sistem AI\Assement Mandiri Karakter` dengan penautan silang melalui [`LOKASI_PROYEK_AKTIF.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/LOKASI_PROYEK_AKTIF.md) dan [`LEGACY_GENERATION_REF.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/LEGACY_GENERATION_REF.md).
   - Memasang NTFS Junction `C:\xampp\htdocs\edutalent-asesmen` sehingga seluruh UI/HTML dan laporan QA dapat langsung dibuka melalui `http://localhost/edutalent-asesmen/...` (port 80).
2. **Adopsi SIMRS Rule #9 (Tautan Ganda) & Memori Error `[ERR-AMK-013]`:**
   - Menambahkan **Bagian 15** pada [`.agents/AGENTS.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/.agents/AGENTS.md), mencatat `[ERR-AMK-013]` di [`docs/AI_MISTAKES_LOG.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/docs/AI_MISTAKES_LOG.md), dan memutakhirkan [`asesmen_cli.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/tools/asesmen_cli.py) ke `v1.3`.
3. **Frontend Lite Studio Generator, Multi-Pathway, & Footer Pengembang Terkunci:**
   - Membangun [`edutalent_lite_studio.html`](http://localhost/edutalent-asesmen/platform_core/dist/edutalent_lite_studio.html) dari [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html): memilih tipe Polos vs Berlogo (Kampus + Sekolah + upload logo PNG/JPG), checklist 16 jurusan SMK, jenis jalur (`SMP -> SMA/SMK`, `SMA -> Kuliah/SNBP`, `Semua Jenjang`, `Umum/Karir`), warna tema, pratinjau live, dan unduh 1 file HTML siap GitHub Pages.
   - Menambahkan preset baru [`sma_ke_kuliah_polos.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/sma_ke_kuliah_polos.json) $\rightarrow$ `edutalent_lite_kuliah.html`.
   - Mengunci identitas permanen **`Rakhmat Dedi Gunawan & Team • Bandar Lampung`** pada header/footer seluruh edisi Lite yang dihasilkan.

---

## [2026-12-04] Pembangunan Core SSoT v11, SPK Engine v11, & Edisi Lite Single-File Builder v2 (Pilot SMP $\rightarrow$ SMA/SMK)
**Jenis:** Pembaruan Arsitektur KB v1.2.0, Pembuatan `platform_core/`, Audit Gate 2, & Build Edisi Lite v2

### Rincian Perubahan
1. **Keputusan Arsitektur & Basis Pengetahuan (`v1.2.0`):**
   - Menambahkan spesifikasi **Arsitektur 3 Tingkatan Produk dari 1 Core SSoT** (*Lite*, *Standard*, *Enterprise*) pada [`06_ARSITEKTUR_MULTI_SEGMEN_DINAMIS.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/06_ARSITEKTUR_MULTI_SEGMEN_DINAMIS.md) serta aturan `ARCH_3_TIER_LITE_STD_ENT` dan `KB-ARCH-02` di [`kb_master.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/kb_master.json).
   - Mendaftarkan kontrak spesifikasi formal [`01_spec_contract_lite_v2.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/audit/01_spec_contract_lite_v2.json) dan memperbarui [`MODULE_REGISTRY.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/MODULE_REGISTRY.json) ke direktori proyek bersih [`platform_core/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/README.md) (terpisah dari `.agents/`, `ai_asesmen/`, dan `docs/`).
2. **Single Source of Truth v11 ([`platform_core/ssot/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/ssot/dimensions_v11.json)):**
   - Menyatukan kamus 23 dimensi & polaritas seragam (`dimensions_v11.json`), membersihkan seluruh 6 cacat bank soal 176 item (`questions_v11.json`: relokasi `#167` ke `keseimbangan_hidup`, revisi `#170` `kreativitas`, penyelarasan 4 dimensi lingkungan terbalik, serta subset terstratifikasi `trial` 23 item dan `cepat` 46 item berpasangan).
   - Mengekstrak 120 profesi bebas *hardcoding* institusi (`professions_v11.json`) dan menyusun katalog jalur Kurikulum Merdeka SMA Fase F (Permendikbudristek 12/2024 & SNBP 345/M/2022) + Spektrum SMK (Kepmendikbudristek 244/M/2024) pada `pathways_sma_smk_v11.json`.
3. **SPK Engine v11 JS & Python ([`platform_core/engine/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/engine/spk_engine_v11.js)):**
   - Mengganti GAP diskret asimetris (`round()`) dengan **Continuous Symmetric Fit + Weighted Cosine Similarity** (`riasec` 42%, `trait` 28%), **Formal Weighted SAW** (`work_values` 15%), dan **Symmetric Proximity** (`environment` 15%), lengkap dengan renormalisasi dimensi/grup `null`, deteksi *Careless Responding* (Meade & Craig 2012), rekomendasi SMA vs SMK, dan paritas JS vs Python $< 10^{-6}$.
4. **Edisi Lite Single-File Builder ([`platform_core/lite/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/lite/build_lite.py) $\rightarrow$ `platform_core/dist/`):**
   - Membangun 2 file HTML *Zero-CDN*, *offline-ready*, bebas bug *double-counting*:
     - [`edutalent_lite_umum.html`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/dist/edutalent_lite_umum.html) (Mode Demo Umum Polos + kredit pengembang, bebas sisa branding mitra).
     - [`edutalent_lite_smk_budikarya.html`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/dist/edutalent_lite_smk_budikarya.html) (Dual-slot logo Base64 UTI + SMK Budi Karya Natar, 4 jurusan resmi SMK Budi Karya Natar, persetujuan wali UU PDP).
5. **Verifikasi, Living Auditor (Gate 2) & CLI v1.2:**
   - Menambahkan perintah `audit-core` ke [`asesmen_cli.py`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/tools/asesmen_cli.py) v1.2, menindaklanjuti 7 temuan `WARNING` dari `asesmen-auditor` (tampilan grafik `work_values`, bobot XAI dinamis, koherensi pemetaan SMK 120 profesi, consent anak UU PDP Pasal 25 & Pasal 10 *Human-in-the-Loop*, perbaikan fokus pencarian Explorer, guard `null` target, & log dokumentasi), serta memverifikasi 13/13 `unittest` lulus bersih.

---

## [2026-12-04] Peningkatan KB v1.1.0, Peralatan CLI v1.1, & Penyusunan Prioritas Urgent/Core Pra-Koding
**Jenis:** Pembaruan Basis Pengetahuan, Peralatan QA, & Perencanaan Prioritas (Non-Kode Aplikasi)

### Rincian Pembaruan
1. **Basis Pengetahuan v1.1.0 (`ai_asesmen/knowledge_base/`):**
   - Menambahkan bukti meta-analisis **Sackett et al. (2022)** dan **Nye et al. (2012)** pada [`01_TEORI_PSIKOMETRI_DAN_PENELITIAN.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/01_TEORI_PSIKOMETRI_DAN_PENELITIAN.md).
   - Menambahkan spesifikasi matematis **Capacitated Linear Sum Assignment (Hungarian/ILP)** untuk penempatan posisi berkuota pada [`02_METODE_TEKNIK_SPK_DAN_AI.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/02_METODE_TEKNIK_SPK_DAN_AI.md).
   - Menambahkan **Permendikbudristek No. 12/2024**, **Kepmendikbudristek No. 345/M/2022** (Mapel Pendukung SNBP), **Kepmendikbudristek No. 244/M/2024** (Spektrum SMK/MAK), **PermenPANRB No. 38/2017** + **SE BerAKHLAK**, dan **Kode Etik HIMPSI (2010)** pada [`03_REGULASI_HUKUM_DAN_ETIKA.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/03_REGULASI_HUKUM_DAN_ETIKA.md).
   - Membuat dokumen baru [`07_ARSITEKTUR_SKALA_MASIF_DAN_OPERASIONAL.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/07_ARSITEKTUR_SKALA_MASIF_DAN_OPERASIONAL.md) (NAT Wi-Fi sekolah, *Zero-Blocking Result Page*, *progressive autosave*, dan migrasi ke MySQL/PostgreSQL).
   - Memperbarui [`kb_master.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/kb_master.json) ke `v1.1.0` beserta aturan `KB-SCALE-01`.
2. **Peralatan CLI v1.1 & Generator Laporan QA HTML:**
   - Menambahkan [`template_laporan_qa.html`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/template/template_laporan_qa.html) berstandar SIMRS dengan Floating Switcher (`Diskusi`, `Formal + TTD`, `Ringkas`, `Cetak/PDF`).
   - Meningkatkan [`asesmen_cli.py`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/tools/asesmen_cli.py) dengan auto-deteksi PHP >= 8.3 (Herd), perintah `audit-php`, `audit-logic`, `audit-test`, `gen-qa-report`, serta scan NAT Wi-Fi throttle & AI Privacy Firewall.
   - Mendaftarkan `[ERR-AMK-011]` & `[ERR-AMK-012]` ke [`AI_MISTAKES_LOG.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/docs/AI_MISTAKES_LOG.md) dan membuat laporan QA baseline perdana di `docs/testing/reports/`.

---

## [2026-12-04] Inisiasi Ekosistem Asisten AI Koding & Dual-Layer Knowledge Base Multi-Sektor
**Jenis:** Infrastruktur AI & Basis Pengetahuan (Non-Kode Aplikasi)

### Rincian Pembuatan
1. **Ekosistem Asisten AI (`.agents/`):**
   - Membuat [`.agents/AGENTS.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/.agents/AGENTS.md) yang memadukan disiplin SIMRS, Level 5 (`l5-orchestrator`), psikometri, UU PDP 27/2022, dan UU PLP 23/2022.
   - Membuat [`.agents/l5-profile.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/.agents/l5-profile.json), [`.agents/rules/strict_compliance.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/.agents/rules/strict_compliance.md), dan subagent auditor read-only [`.agents/agents/asesmen-auditor.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/.agents/agents/asesmen-auditor.md).
   - Menambahkan 6 skill spesialis: `asesmen-kb-auditor`, `asesmen-decision-auditor`, `asesmen-zero-token-ops`, `asesmen-psychometric-qa`, `asesmen-db-safe`, dan `asesmen-safe-release`.
2. **Pusat Kendali & Zero-Token CLI (`ai_asesmen/`):**
   - Membuat struktur `sandbox/`, `audit/`, `temp/`, `template/`, dan `_archive/`.
   - Membuat skrip deterministik read-only [`ai_asesmen/tools/asesmen_cli.py`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/tools/asesmen_cli.py).
3. **Dual-Layer Knowledge Base (`ai_asesmen/knowledge_base/`):**
   - Menyusun 6 dokumen Markdown mendalam + [`kb_master.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/kb_master.json) mencakup teori psikometri, teknik SPK/AI, regulasi hukum lintas sektor (Pendidikan, Umum, Perusahaan/HR, ASN), keamanan/privasi data, fakta/data nasional, dan arsitektur multi-segmen dinamis.
4. **Dokumentasi Hidup (`docs/`):**
   - Mengisi baseline [`AI_MISTAKES_LOG.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/docs/AI_MISTAKES_LOG.md) dengan 10 temuan kritis audit awal (`[ERR-AMK-001]` s.d. `[ERR-AMK-010]`).

---

## [2026-12-04] Sesi Audit Komprehensif Awal Workspace (Kronologis Non-Kode)
**Jenis:** Audit Arsitektur, Psikometri, SPK & Keamanan (Tanpa Modifikasi Kode Aplikasi)

### Ringkasan Temuan Kunci
- Mengidentifikasi bahwa codebase Laravel `EduTalent` identik pada lapisan `app/`, `routes/`, `migrations/`, `seeders/`, dan `views/` dengan `Shiro_Asesmen v1`, sedangkan adaptasi SMK Budi Karya Natar & 120 profesi baru berada di prototipe `public/mini_EduTalent.html`.
- Menemukan korupsi data diam-diam pada SQLite (`input_environment = [0,0,0,0,0,0]`, hilangnya `input_work_values`), inversi polaritas 5/6 dimensi lingkungan, cacat item #167 & #170, bug *scale mismatch* (`0–1` vs `0–100`), serta celah keamanan (kredensial OAuth polos, route mutasi publik, IDOR `/assessment/history`, dan `withoutVerifying()`).
- Menetapkan arsitektur target: **1 Core Platform Multi-Tenant Dinamis** tanpa duplikasi folder per institusi.
