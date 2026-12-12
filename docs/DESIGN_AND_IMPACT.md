# Design & Systemic Impact Log (`docs/DESIGN_AND_IMPACT.md`)

Dokumen ini mencatat rasional arsitektur (*What, Why, Functions & Benefits*) dan analisis dampak sistemik (*Systemic Impact*) untuk setiap perubahan atau fitur lintas modul.

---

## [2026-12-05] Dashboard Hasil Sekolah Terisolasi, Pengayaan Peta Karir 132 Profesi (*Default Hide*), & Telemetri Owner Live

- **What:** Penambahan [`school_dashboard_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/school_dashboard_template.html) -> `school_dashboard.html`, pemutakhiran [`gsheet_apps_script_template.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/gsheet_apps_script_template.gs) (`SCHOOL_ACCESS_KEY`), pengayaan skema `132` profesi di [`professions_v12.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/professions_v12.json) + komponen `<details class="prof-acc">` (*default hide*), serta aktivasi `owner_telemetry_url` *write-only* pada seluruh profil Portal.
- **Why:** Guru BK membutuhkan dasbor per sesi ujian dengan cetak PDF & Export Excel yang terisolasi bersih dari evaluasi pemilik; peserta membutuhkan referensi prodi lebih luas (tidak hanya 2 jurusan) lengkap dengan jalur non-formal (kursus/bootcamp/komunitas), skill utama/pendukung, dan karakter kerja tanpa membuat tampilan memanjang.
- **Functions & Benefits:**
  - *Default-Hidden Accordion:* Menjaga tampilan kartu tetap ringkas di layar maupun PDF A4 sambil tetap memungkinkan pencarian lintas skill dan bootcamp di Peta Karir.
  - *Dual Security Boundary:* Sekolah menggunakan `SCHOOL_ACCESS_KEY` sendiri (`Hasil_Asesmen` saja), sementara Master Owner menggunakan `OWNER_ADMIN_KEY` sendiri (`5` tab eviden + `04_Penilaian_User_UX`), keduanya bebas rahasia di repositori GitHub Pages.
- **Systemic Impact:** Portal GitHub Pages (`~3.7 MB` total, `< 0.4%` kuota GitHub Pages) kini memuat 6 aplikasi/studio + Dashboard Sekolah + Panel Owner, seluruhnya Zero-CDN dan terverifikasi penuh.

---

## [2026-12-05] Isolasi Evaluasi Khusus Owner & Arsitektur Audit Eviden Penuh (5-Tab Master + Excel Multi-Sheet)

- **What:** Pemisahan jalur telemetri menjadi **dual channel** (`gsheet_url` sekolah hanya menerima ringkasan asesmen, sedangkan `owner_telemetry_url` menerima `evidence_bundle` lengkap + `review` evaluasi user), penghapusan ekspor ulasan dari modal Guru BK, serta penambahan halaman [`owner_dashboard_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/owner_dashboard_template.html) -> `owner_dashboard.html` dan [`owner_evidence_apps_script.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/owner_evidence_apps_script.gs).
- **Why:** Pemilik sistem membutuhkan seluruh evaluasi kecocokan diri/UX dan data eviden mentah (skor 29 dimensi, seluruh jawaban butir, latensi per item, top-5 breakdown) tersimpan aman hanya pada akun pribadi dan hanya dapat dilihat atau diunduh ke Excel lewat Portal Owner tanpa risiko kebocoran rahasia di repositori GitHub Pages statis.
- **Functions & Benefits:**
  - *Zero-Trust Key Gate:* Tidak ada token baca di HTML/GitHub Pages; endpoint `doGet` Apps Script mewajibkan `OWNER_ADMIN_KEY` dari `ScriptProperties` yang diketik owner saat login di browser.
  - *Full Reproducibility Evidence:* Dengan `Answers_JSON`, `Timings_MS_JSON`, dan `29_Dimensi`, kinerja SPK v11.1 dapat diaudit ulang secara empiris untuk setiap sesi maupun dikorelasikan terhadap rating `Persen_Sesuai_Diri`.
  - *Multi-Sheet Excel Export:* Pemilik dapat mengunduh 1 berkas `.xls` SpreadsheetML berisi 4 worksheet terformat dari browser dalam satu klik.
- **Systemic Impact:** Menambah daftar putih Portal GitHub Pages dengan `owner_dashboard.html`, menjaga seluruh 6 profil polos bebas partner leak, dan lulus `28/28 unittest` + `audit-core`.

---

## [2026-12-05] Penyatuan Konteks Lintas Jenjang, Evaluasi *Face Validity* & UX, serta 2 Edisi Portal Baru

- **What:** Pengayaan bahasa 5 audiens pada `196` butir [`questions_v12.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/questions_v12.json), pemisahan pilihan status `Mahasiswa` vs `Karyawan/ASN/Profesional`, adaptasi penuh UI & payload QR untuk jalur `umum_karir` vs `sma_to_kuliah` vs `smp_to_smasmk`, kartu penilaian Kesesuaian Hasil + Pengalaman Aplikasi (tersambung ke tab `Ulasan` Google Sheets & `.csv`), serta penerbitan `edutalent_lite_semua_jenjang.html` dan `edutalent_lite_umum_karir.html`.
- **Why:** Audit lintas jenjang membuktikan mesin SPK sudah berjalan di seluruh segmen, tetapi konteks teks untuk karyawan/ASN masih membawa nuansa siswa/Guru BK, penyesuaian bahasa antar-audiens baru menyentuh ~37 butir, serta belum ada instrumen evaluasi kesesuaian diri & UX untuk pengumpulan bukti *face validity* lapangan.
- **Functions & Benefits:**
  - Setiap segmen peserta mendapat pertanyaan, judul mode, kartu hasil, dan QR ringkas yang sesuai realitas tahap hidupnya.
  - Penilaian `Persen_Sesuai_Diri`, `Sesuai_Profil_1_5`, dan 3 metrik UX menjadi basis data kuantitatif siap riset sekaligus umpan balik perbaikan aplikasi.
- **Systemic Impact:** Portal GitHub Pages kini melayani **6 kartu lengkap** (Umum SMP, Kuliah SNBP, Semua Jenjang, Karier/Pekerja, Kemitraan UTI+SMK, & Studio `v2.2`), seluruhnya Zero-CDN dan lulus `27/27 unittest`.

---

## [2026-12-05] Tri-Channel Export Suite (Opsi A Excel CSV + Opsi B Auto Google Sheets + Opsi C PDF & QR Konseling)

- **What:** Penyatuan ketiga jalur pelaporan hasil asesmen secara opsional dan fleksibel ke dalam [`lite_app_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/lite_app_template.html), [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html), profil JSON, dan [`gsheet_apps_script_template.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/gsheet_apps_script_template.gs).
- **Why:** Kebutuhan lapangan terbagi tiga: peserta membutuhkan panduan refleksi ringkas siap cetak + QR (**Opsi C**), Guru BK dengan akses internet membutuhkan rekap otomatis online real-time di Spreadsheet (**Opsi B**), dan sekolah tanpa internet atau butuh arsip luring membutuhkan file Excel rapi per siswa maupun kolektif satu kelas (**Opsi A**).
- **Functions & Benefits:**
  - *Zero-CDN QR SVG Encoder* memadatkan ringkasan profil ke kode batang portabel tanpa memanggil API eksternal.
  - *Excel `.csv` UTF-8 BOM (`;`)* langsung terbuka rapi di Excel Indonesia sambil menetralkan potensi *CSV Formula Injection*.
  - Studio menyediakan tombol 1-klik salin `Code.gs` lengkap beserta sakelar aktif/nonaktif setiap saluran ekspor.
- **Systemic Impact:** Seluruh profil (`Umum`, `Kuliah`, `Kemitraan UTI + SMK Budi Karya`) kini mendukung ketiga saluran serentak dengan tetap menjaga `show_research_json_export: false` secara default dan lulus `27/27 unittest`.

---

## [2026-12-05] Portal GitHub Pages Berkelanjutan (`edutalent-asesmen-portal`) & CLI `publish-pages`

- **What:** Penambahan `portal_index_template.html` untuk membangun `platform_core/dist/index.html` otomatis, pengujian smoke `test_portal_index_zero_cdn_links_and_no_local_path_leaks`, serta perintah `publish-pages` di `ai_asesmen/tools/asesmen_cli.py` (`v1.5`) + aturan wajib Bagian 16 di `.agents/AGENTS.md`.
- **Why:** Memberikan satu tautan publik GitHub Pages (`https://rakhmatdedigaiasistenngoding-crypto.github.io/edutalent-asesmen-portal/`) yang selalu mengikuti perkembangan versi SPK, SSoT, dan Studio tanpa mengekspos dokumen tata kelola internal (`.agents/`, `ai_asesmen/`) atau mengganggu repositori lama `EduTalent`.
- **Functions & Benefits:**
  - Portal `index.html` selalu menampilkan ukuran file, hash SHA-256 singkat, serta 3 rilis terbaru secara otomatis dari `CHANGELOG.md` dengan tautan relatif yang jalan identik di Localhost maupun GitHub Pages.
  - Perintah `publish-pages` bersifat *fail-closed*: tidak akan mem-push jika `build_lite.py`, `unittest`, atau `audit-core` gagal.
- **Systemic Impact:** Seluruh perubahan pada `platform_core/` kini tersinkron ke produksi demo statis hanya dengan satu perintah deterministik tanpa ketergantungan GitHub Actions atau token workflow.

---

## [2026-12-04] Kalibrasi SPK v11.1, SSoT v12 Multi-Audiens (196 Soal + 34 SMK/10 Bidang + 38 Prodi + 132 Profesi), & Studio v2.1

- **What:** Peningkatan menyeluruh SSoT ke **v12** (`dimensions_v12.json`, `questions_v12.json`, `professions_v12.json`, `pathways_national_v12.json`), pembaruan algoritma mesin SPK ke **v11.1** (`spk_engine_v11.js` & `spk_engine_v11.py`), perbaikan bug *residual logo leak* `[ERR-AMK-017]` & UX tombol JSON di `studio_template.html` / `lite_app_template.html`, serta adopsi dokumentasi modul dan backlog standar SIMRS.
- **Why:** Audit empiris terhadap `Hasil_Asesmen_RDG.json` membuktikan 4 kelemahan struktural pada rilis awal: (1) mode 1-butir/dimensi terlalu rentan noise ekstrem tanpa penyeimbang reflektif; (2) *Raw Cosine* menggelembungkan profil datar `All-3` hingga `83.39%` dan menyembunyikan kontras sifat sejati; (3) bobot `Realistic` pada pembanding SMA vs SMK terlalu agresif; dan (4) bahasa kuesioner tunggal belum adaptif untuk SMP, SMA, mahasiswa, pekerja, dan umum sekaligus belum mewakili seluruh 10 Bidang Keahlian SMK 244/M/2024 dan 38 Prodi SNBP 345/M/2022.
- **Functions & Benefits:**
  - *Centered Pearson Shape* + RMSE terkalibrasi menurunkan skor acak/datar `All-3` dari `83.39%` menjadi `< 65%` (*RENDAH*) sekaligus mempertajam diferensiasi profil sejati (`Akuntan`, `Dokter`, `TKR/Teknik`, `Software/Game Dev`, `Manajemen`).
  - *Deterministic Interleaved Sequencing* menjaga urutan pertanyaan berimbang dan mencegah false-positive `LONGSTRING` pada responden jujur.
  - 5 varian *wording* membuat 1 basis SSoT dapat langsung relevan untuk SMP Kelas IX, SMA/SMK/MA, Mahasiswa, ASN/Karyawan, maupun Umum.
- **Systemic Impact:**
  - Seluruh 4 HTML hasil build (`edutalent_lite_studio.html` `624 KB`, `edutalent_lite_smk_budikarya.html` `586 KB`, `edutalent_lite_umum.html` `393 KB`, `edutalent_lite_kuliah.html` `393 KB`) terverifikasi **25/25 unit test PASS** (termasuk 10 Golden Persona + paritas JS/Python $< 10^{-6}$) dan `audit-core` 0 `BLOCKER`.
  - Tombol `Unduh Data Riset (JSON)` disembunyikan secara default (`show_research_json_export: false`) menunggu keputusan pengguna mengenai format ekspor ramah Guru BK (`.csv`, Google Sheet sync, atau PDF/QR).

---

## [2026-12-04] Relokasi `Proyek_live`, Lite Studio Generator FE, Footer Pengembang Terkunci, & Dual-Link Browser

- **What:** Pemindahan proyek aktif ke `d:\OneDrive\Documents\Proyek_live\EduTalent-Asesmen-Mandiri`, pemasangan Apache Junction `C:\xampp\htdocs\edutalent-asesmen`, adopsi SIMRS Rule #9 di `AGENTS.md` Bagian 15, penambahan preset `sma_to_kuliah` & `umum_karir`, penguncian footer `Rakhmat Dedi Gunawan & Team • Bandar Lampung`, serta pembangunan [`studio_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html).
- **Why:** Menyatukan lokasi kerja proyek aktif di `Proyek_live` tanpa memutus rujukan ke generasi awal, menghilangkan ketergantungan edit JSON/CLI bagi non-programmer lewat Frontend Studio Generator, dan menjamin setiap demo HTML dapat langsung diuji di browser lewat `http://localhost/edutalent-asesmen/...` sambil mempertahankan identitas pengembang Bandar Lampung.
- **Functions & Benefits:** Admin sekolah/mitra atau pengembang dapat meracik Edisi Lite baru (Polos maupun Berlogo Kampus+Sekolah, lintas semua jenjang) secara visual offline dalam browser lalu mengunduh 1 file HTML siap publish ke GitHub Pages.
- **Systemic Impact:** Seluruh unit test (`test_lite_studio.py` & `test_lite_html_smoke.py`) memvalidasi hasil kompilasi JS di Studio dan menjamin identitas pengembang + kota `Bandar Lampung` tidak dapat dihapus oleh konfigurasi mana pun.

---

## [2026-12-04] Pemisahan `platform_core/`, Core SSoT v11, SPK Engine v11, & Lite Builder v2

- **What:** Pembangunan direktori proyek inti [`platform_core/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/platform_core/README.md) (terpisah dari lapisan tata kelola AI `.agents/`, `ai_asesmen/`, `docs/`), penyusunan SSoT v11 bebas cacat polaritas (`ssot/`), mesin SPK v11 berparitas JS & Python (`engine/`), serta generator HTML statis 1-file *dual-slot branding* (`lite/` $\rightarrow$ `dist/`).
- **Why:**
  1. Memenuhi arsitektur **1 Core $\rightarrow$ 3 Tingkatan Produk** (*Lite*, *Standard*, *Enterprise*) sehingga Edisi Lite tidak lagi dibuat lewat *copy-paste* manual yang memicu *drift* rumus dan bug *double-counting*.
  2. Menghilangkan *cliff effect* (`round()`) dan bias asimetris HR pada trait bipolar (Big Five/RIASEC/Lingkungan), sekaligus mendukung **Pilot Tahap 1 (Siswa SMP Kelas IX & PPDB SMA/SMK)**.
  3. Memungkinkan penggantian logo/nama Kampus Mitra dan Sekolah Mitra dalam $< 1$ menit lewat JSON konfigurasi, atau menghasilkan versi polos untuk demo umum.
- **Functions & Benefits:**
  - 100% cakupan 23 dimensi bahkan pada Mode Trial 23 soal dan Uji Konsistensi Reflektif pada Mode Cepat 46 soal.
  - Paritas numerik mutlak ($< 10^{-6}$) antara mesin JavaScript (Lite) dan Python (referensi verifikasi).
  - Nol ketergantungan CDN eksternal (*offline-ready*), tahan XSS (`escHtml`), dan dilengkapi *parental consent* UU PDP serta penafian non-diagnostik UU PLP 23/2022.
- **Systemic Impact:**
  - **Folder Arsip Lama (`EdtuTalent SMK Budi Karya Natar/`, `ShiroPathEdu/`, `Implementasi Sistem Asesmen Mandiri Karakter/`):** Tidak dimodifikasi sama sekali (terjaga utuh sebagai arsip referensi).
  - **Kesiapan Tahap Berikutnya:** `platform_core/ssot/` dan spesifikasi `spk_engine_v11` siap langsung dijadikan kontrak tunggal untuk konsolidasi Laravel **Edisi Standard** & layanan AI **Edisi Enterprise**.

---

## [2026-12-04] Desain Fondasi Ekosistem AI Koding & Dual-Layer Knowledge Base

- **What:** Pembentukan struktur `.agents/`, `ai_asesmen/` (termasuk Dual-Layer Knowledge Base + `asesmen_cli.py`), dan `docs/` di root workspace tanpa mengubah kode aplikasi eksisting.
- **Why:** Target pengembangan platform diperluas menjadi sistem masif multi-sektor (SMP/SMA/SMK, PTN/PTS, Masyarakat Umum, Perusahaan/HR, Instansi/ASN) yang menuntut akuntabilitas akademik/psikometrik, kepatuhan hukum (UU PDP 27/2022, UU PLP 23/2022, UU ASN 20/2023), serta disiplin AI koding bebas regresi.
- **Functions & Benefits:**
  - Menghilangkan *silent bugs* dan *band-aid bias* lewat 3-Gate Audit dan Living Auditor (`asesmen-auditor`).
  - Memangkas pemakaian token AI untuk pemeriksaan rutin melalui `asesmen_cli.py` (0% token).
  - Menjadikan aturan psikometri, SPK, hukum, dan privasi sebagai kontrak terstruktur (`kb_master.json`) yang dapat diaudit otomatis.
- **Systemic Impact:**
  - **Kode Eksisting (`EduTalent/` & `ShiroPathEdu/`):** Tidak disentuh (0 perubahan).
  - **Pengembangan Selanjutnya:** Seluruh refaktorisasi P0–P3 wajib merujuk ke `.agents/AGENTS.md` dan `ai_asesmen/knowledge_base/`.
