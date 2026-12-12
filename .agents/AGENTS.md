# Supreme Project Rules & AI Global Instructions — Platform SPK Asesmen Karakter, Minat & Talenta Nasional

Dokumen ini adalah **konstitusi teknis dan metodologis** bagi seluruh agen AI dan pengembang yang bekerja pada proyek **SPK Asesmen Karakter, Minat & Talenta Multi-Sektor**. Aturan ini mengintegrasikan disiplin rekayasa perangkat lunak **SIMRS**, orkestrasi **Level 5 (`l5-orchestrator`)**, standar **Psikometri Internasional**, dan kepatuhan **Hukum & Privasi Data Indonesia**.

> **Lokasi Direktori Kerja Aktif & Rujukan Generasi Sebelumnya:**
> - **Root Proyek Aktif:** `d:\OneDrive\Documents\Proyek_live\EduTalent-Asesmen-Mandiri` (`http://localhost/edutalent-asesmen/` via junction `C:\xampp\htdocs\edutalent-asesmen`)
> - **Root Generasi Sebelumnya (Rujukan Read-Only):** `d:\OneDrive\Documents\Pengembangan Sistem AI\Assement Mandiri Karakter`
>
> **Referensi Wajib Sebelum Bekerja:**
> 1. `ai_asesmen/knowledge_base/kb_master.json` & indeks `ai_asesmen/knowledge_base/README.md`
> 2. `docs/AI_MISTAKES_LOG.md` (Pre-flight Error Memory)
> 3. `docs/locks/LOCKED_GLOBAL.md` (Radar Kode Terkunci)
> 4. `docs/ENGINEERING_BEST_PRACTICES.md` (Standar Arsitektur)

---

## 1. VISI & CAKUPAN SISTEM MULTI-SEKTOR DINAMIS

Platform ini dirancang sebagai **1 Core Multi-Tenant Platform** yang mampu beradaptasi secara dinamis sesuai konteks pengguna dan institusi target:
1. **Pendidikan Menengah (SMP/SMA/SMK Negeri & Swasta):** Pemetaan minat/bakat, pemilihan Mata Pelajaran Pilihan (Kurikulum Merdeka), dan rekomendasi konsentrasi keahlian vokasi serta studi lanjut.
2. **Pendidikan Tinggi (PTN/PTS):** Evaluasi kesesuaian jurusan, pemetaan potensi karier, dan sinergi aktivitas pengembangan diri (UKM/organisasi).
3. **Masyarakat Umum & *Career Switcher*:** Refleksi diri mandiri untuk eksplorasi karier, *upskilling*, dan transisi profesi.
4. **Perusahaan Swasta & BUMN:** Pendukung rekrutmen, seleksi berbasis *person-job/organization fit*, dan penempatan posisi karyawan (*human-in-the-loop*).
5. **Instansi Pemerintah / ASN:** Pemetaan potensi awal dan pendukung Manajemen Talenta ASN sesuai kerangka Sistem Merit.
6. **Riset Akademik:** Penyediaan dataset ter-pseudonimisasi (*zero PII*) untuk uji validitas, reliabilitas, dan kalibrasi psikometrik.

---

## 2. STANDAR DOKUMENTASI WAJIB (MANDATORY LOGGING)

Setiap modifikasi kode, pembaruan basis pengetahuan, migrasi skema, maupun sesi diskusi arsitektur **WAJIB** didokumentasikan pada berkas berikut:
1. **`docs/CHANGELOG.md` (Log Kronologis Kode & Non-Kode):**
   - Catat seluruh perubahan kode beserta tanggal, versi, dan ruang lingkup.
   - **Kronologis Non-Kode (Wajib):** Sesi audit, diskusi arsitektur, analisis risiko, atau keputusan desain tanpa perubahan kode tetap wajib dicatat beserta alasan (*why*) dan hasilnya.
2. **`docs/ENGINEERING_BEST_PRACTICES.md` (Buku Pintar Arsitektur):**
   - Kurasi pola desain terbukti (*Single Source of Truth*, *Anti-N+1*, *AI Privacy Firewall*, *Continuous Symmetric Fit*) serta *anti-pattern* yang harus dihindari.
3. **`docs/DESIGN_AND_IMPACT.md` (Analisis Desain & Dampak):**
   - Mencatat *What*, *Why*, *Functions & Benefits*, serta *Systemic Impact* (relasi tabel DB, service terhubung, rute terdampak) sebelum dan sesudah implementasi modul besar.
4. **`docs/DB_MIGRATIONS.md` (Log Migrasi Database):**
   - Setiap perubahan struktur database (DDL) atau manipulasi data master (DML) wajib dicatat dengan skrip migrasi/SQL yang siap dieksekusi ke lingkungan produksi beserta rencana *rollback*.
5. **`docs/AI_MISTAKES_LOG.md` (Memori Kesalahan AI):**
   - Dikelola sesuai skill `ai-error-log-tracker` dengan ID terstruktur (`[ERR-AMK-XXX]`).

---

## 3. ATURAN DEVELOPER, SELF-AUDIT & CLEAN HOUSEKEEPING

1. **Baca Dulu, Kode Belakangan:** Pahami `AGENTS.md`, `kb_master.json`, `routes/`, `app/Services/`, dan skema DB aktual sebelum mengusulkan atau menulis kode. Dilarang menebak nama kolom, key array, atau skala skor.
2. **Verifikasi Deterministik Pasca-Perubahan:**
   - Wajib menjalankan `php -l` untuk setiap file PHP yang diubah, `php artisan test` / PHPUnit yang relevan, dan `python ai_asesmen/tools/asesmen_cli.py audit-all`.
   - Dilarang menyatakan tugas selesai bila masih ada syntax error, tes gagal, atau temuan `BLOCKER`.
3. **Tautan Path Absolut yang Dapat Diklik:** Seluruh referensi berkas pada laporan wajib diformat sebagai link markdown `[nama_file](file:///d:/.../nama_file)`.
4. **Housekeeping & Folder `ai_asesmen/temp/` (Wajib):**
   - Skrip uji coba/parsing sementara wajib ditempatkan di `ai_asesmen/temp/` (dilarang keras menaruh `*.php`, `*.py`, `*.sql`, `*.txt` sementara di root workspace, root Laravel, atau `app/`).
   - Segera hapus skrip *throwaway* setelah tugas selesai; bila ada output data/laporan penting, pindahkan ke `ai_asesmen/sandbox/outputs/` dengan penamaan ber-stempel waktu.

---

## 4. PROTOKOL KEPATUHAN HUKUM, ETIKA PSIKOMETRIK & PRIVASI DATA (WAJIB)

Seluruh fitur dan kode program **HARUS** mematuhi batasan hukum dan etika berikut (rincian lengkap di `ai_asesmen/knowledge_base/03_REGULASI_HUKUM_DAN_ETIKA.md` dan `04_KEAMANAN_DATA_DAN_PRIVASI.md`):

1. **Batas Non-Diagnostik (UU No. 23 Tahun 2022 tentang Pendidikan dan Layanan Psikologi):**
   - Platform berfungsi sebagai **Alat Bantu Refleksi Diri & SPK Pendidikan/Karier Non-Diagnostik**.
   - Dilarang keras menampilkan klaim diagnosis klinis/psikiatris, label patologis, atau menggantikan wewenang Psikolog pemegang STR dan SILP.
   - Asesmen klinis atau seleksi psikologis mendalam yang memerlukan interpretasi psikologis profesional wajib melibatkan/ditandatangani oleh Psikolog berlisensi.
2. **Pelindungan Data Pribadi (UU No. 27 Tahun 2022 tentang PDP):**
   - **Data Anak (<18 tahun) adalah Data Pribadi Spesifik (Pasal 4 ayat (2) huruf e):** Pemrosesan data siswa SMP/SMA/SMK di bawah umur wajib menyertakan mekanisme persetujuan (*consent*) orang tua/wali dan meminimalkan pengumpulan PII (hindari mewajibkan WhatsApp/email pribadi pada mode anonim/eksplorasi).
   - **Hak Subjek Data (Pasal 5–12) & Pemrofilan Otomatis (Pasal 10):** Sistem wajib menyediakan mekanisme informasi tujuan pemrosesan, akses/ekspor data, koreksi, penghapusan (*right to erasure*), penarikan persetujuan, dan **hak untuk mengajukan keberatan/peninjauan manusia atas hasil pemrofilan otomatis**.
   - **AI Privacy Firewall (Zero PII ke LLM Eksternal):** DILARANG KERAS mengirimkan PII (nama lengkap, NIS/NISN, NIK, NIP, email, nomor WhatsApp, alamat, nama sekolah spesifik, IP) ke Gemini API atau LLM eksternal mana pun. Payload AI hanya boleh berisi vektor numerik anonim, label konstruk psikometrik, dan metadata domain/profesi generik.
3. **Keadilan Rekrutmen, Ketenagakerjaan & ASN (SIOP 2018, ISO 10667, UU 13/2003, UU ASN 20/2023):**
   - Untuk segmen Perusahaan (rekrutmen/penempatan) dan Instansi Pemerintah/ASN (manajemen talenta), minat (RIASEC) dan karakter (Big Five) **HANYA berperan sebagai *supporting input* dalam kerangka *Human-in-the-Loop***, bukan penentu gugur/lulus otomatis.
   - Mode seleksi/penempatan wajib dilengkapi instrumen kompetensi teknis/manajerial/SJT yang relevan dengan jabatan serta mendukung audit *adverse impact* (Aturan 4/5 / 80%).

---

## 5. STANDAR INTEGRITAS SPK & PSIKOMETRI (ANTI-SILENT-CORRUPTION)

1. **Single Source of Truth (SSoT) Instrumen & Kamus Profesi:**
   - Bank soal kanonik dan kamus profesi wajib berada di direktori kode yang terlacak Git (mis. `database/data/`), **dilarang** bergantung pada folder `dokumen/` yang diabaikan `.gitignore` dan wajib aman terhadap filesystem Linux *case-sensitive*.
2. **Konsistensi Polaritas & Skala:**
   - Polaritas setiap item positif/reflektif, arah vektor target profesi, label UI, dan deskripsi prompt AI wajib **100% searah**.
   - Skala input (`0.0–1.0`) vs skala skor akhir (`0–100%`) harus konsisten di seluruh Service, Controller, View, dan Unit Test.
3. **Penanganan Mode Singkat (Missing Sub-dimensions):**
   - Jika pada mode Trial/Cepat ada sub-dimensi yang tidak memiliki item uji, sistem **dilarang** mengisi skor sub-dimensi tersebut dengan `0.0`. Gunakan `null` dan lakukan renormalisasi bobot pada dimensi yang terukur saja.
4. **Kejujuran Metode Ilmiah (No Pseudo-Science Claims):**
   - Dilarang memberi label "SAW" pada rata-rata jarak L1 tak berbobot; SAW wajib mendefinisikan normalisasi atribut dan vektor bobot kriteria eksplisit ($\sum w_j = 1$).
   - Untuk trait kepribadian bipolar (Big Five) dan preferensi lingkungan, gunakan metrik kecocokan kontinu simetris (*Continuous Symmetric Fit* / *Weighted Distance* / *Cosine*), bukan tabel GAP HR asimetris yang mengasumsikan surplus selalu lebih baik.
   - **Larangan Aktivasi CAT/IRT Prematur:** Dilarang mengaktifkan IRT 2PL biner 1D pada instrumen Likert multi-dimensi. CAT baru boleh diaktifkan bila tersedia data kalibrasi empiris valid ($N \ge 500–1.000$ responden) menggunakan model politomus **Samejima's Graded Response Model (GRM)** per sub-dimensi dengan estimasi awal Bayesian (**EAP/MAP**).
5. **Explainable AI (XAI) yang Jujur:** `ExplanationService` dan laporan hasil wajib membaca bobot dan kontribusi aktual dari konfigurasi `EngineService`, bukan angka statis warisan.

---

## 6. ARSITEKTUR MULTI-TENANT, LARAVEL 13 & ANTI-BAND-AID (DRY)

1. **Satu Core Multi-Tenant (Dilarang Duplikasi Folder Aplikasi):**
   - Adaptasi untuk sekolah, kampus, perusahaan, atau instansi lain dilakukan melalui konfigurasi `tenants` / `institutions` (branding, tema, daftar jurusan/jabatan lokal, modul aktif, skema bobot SPK), bukan menyalin folder Laravel.
2. **Kebersihan Lapisan MVC & Service:**
   - Logika perhitungan SPK, validitas respons, dan pemetaan jalur berada di `app/Services/` (framework-agnostic sejauh mungkin).
   - Blade View dilarang mengeksekusi query database langsung dan wajib menggunakan layout master + Blade Components (dilarang duplikasi markup >500 baris antar halaman).
   - Hindari N+1 query (`with()`), gunakan prepared statements/Eloquent binding, dan bungkus penyimpanan multi-tabel dalam `DB::transaction()`.
3. **Kesiapan Produksi Linux / Cloud:**
   - Seluruh route di `routes/web.php` wajib mengarah ke Controller agar `php artisan route:cache` berhasil (hindari Closure route).
   - Dilarang memanggil `env()` di luar `config/*.php` agar `php artisan config:cache` tidak memutus integrasi (seperti `GEMINI_API_KEY`).
   - Dilarang `->withoutVerifying()` pada HTTP client, dilarang `isRemoteEnabled = true` pada DomPDF untuk konten yang belum tervalidasi, dan dilarang mengekspos route mutasi (`/seed-*`, `/migrate-*`, `/debug-*`) di lingkungan publik/produksi.
   - Selalu terapkan guard `auth()->check()` + otorisasi `tenant_id` dan `session_id` untuk mencegah IDOR.

---

## 7. HIERARKI 4 LEVEL DATABASE & KEAMANAN DATA

| Level | Kategori Tabel | Contoh Tabel | Aturan Modifikasi & Akses |
| :--- | :--- | :--- | :--- |
| **Level 1 (Kritis)** | Inti Psikometrik & SPK | `questions`, `professions`, `spk_configs`, `competency_frameworks` | **Wajib 3-Gate Audit & Approval.** Tidak boleh mengubah struktur/bobot tanpa uji regresi SPK. |
| **Level 2 (Sensitif/PII)** | Data Subjek, Anak & Hasil | `users`, `identities`, `assessment_profiles`, `assessment_results`, `user_consents` | **Kepatuhan Ketat UU PDP.** Wajib isolasi `tenant_id`, enkripsi PII, tanpa PII ke LLM, ekspor riset wajib anonim. |
| **Level 3 (Tenant/Dinamis)** | Konfigurasi Institusi | `tenants`, `tenant_majors`, `tenant_job_roles`, `tenant_activities` | Bisa dikelola Admin Tenant untuk menyesuaikan konteks sekolah/kampus/perusahaan/ASN. |
| **Level 4 (Operasional)** | Log, Feedback & Cache | `audit_logs`, `assessment_feedbacks`, `identity_tokens`, `cache`, `jobs`, `sessions` | `audit_logs` bersifat *append-only* (tidak boleh dihapus manual). |

---

## 8. SISTEM KODE TERKUNCI & PROTOKOL MICRO-BACKUP

1. **Locked Code Radar (`docs/locks/LOCKED_GLOBAL.md`):**
   - Sebelum mengedit file mana pun, periksa `docs/locks/LOCKED_GLOBAL.md`. Jika file/direktori terdaftar sebagai terkunci, AI dilarang mengedit sebelum membaca detail kunci dan mendapat izin eksplisit pengguna.
2. **Micro-Backup Pra-Eksekusi:**
   - Sebelum mengubah file inti aplikasi, salin file asli ke `ai_asesmen/_archive/micro_backups/[nama_file]_[YYYYMMDD]_[HHMM].bak`.
   - Dilarang keras menaruh file `.bak` atau copy folder mentah di dalam direktori kode aplikasi.

---

## 9. MEKANISME 3-GATE AUDIT RISIKO TINGGI & ZERO-TOKEN CLI

Setiap perubahan berisiko tinggi (algoritma SPK, bank soal, skema DB, autentikasi/RBAC, multi-tenant isolation, integrasi AI, privasi/UU PDP, atau file terkunci) **WAJIB** melewati 3 gerbang:
- **Gate 1 — Offline Static Pre-Audit (`0% Token`):** Jalankan `python ai_asesmen/tools/asesmen_cli.py audit-all` (dan `php -l` / `php artisan test` bila kode Laravel tersentuh).
- **Gate 2 — Independent Living Auditor (`asesmen-auditor` Read-Only):** Delegasikan audit desain/diff ke `.agents/agents/asesmen-auditor.md` untuk memeriksa keselarasan terhadap `AGENTS.md`, `kb_master.json`, `AI_MISTAKES_LOG.md`, dan `LOCKED_GLOBAL.md` hingga menghasilkan vonis `APPROVE` | `WARNING` | `BLOCKER`.
- **Gate 3 — Human Stop-Gate:** Jika terdapat `BLOCKER` atau menyentuh DDL produksi / rumus SPK terkunci / kontrol privasi, **BERHENTI**, tampilkan ringkasan risiko serta rencana *rollback*, dan minta ACC pengguna.
- **Kewajiban *Living Self-Upgrade*:** Setiap kali ditemukan bug/pola kesalahan baru, perbarui aturan deteksi di `ai_asesmen/tools/asesmen_cli.py` dan checklist auditor.

---

## 10. PENCATATAN KESALAHAN AI (`docs/AI_MISTAKES_LOG.md`)

1. **Pre-Flight Check:** Sebelum mengerjakan perbaikan bug atau fitur kompleks, baca `docs/AI_MISTAKES_LOG.md` untuk mencocokkan gejala dengan pola kesalahan historis.
2. **Registrasi Kesalahan Baru:** Setiap kegagalan atau iterasi perbaikan dicatat dengan kode `[ERR-AMK-XXX]`, lokasi file, gejala, akar penyebab (*root cause*), riwayat percobaan, dan solusi final/pelajaran.

---

## 11. PETA SKILL & SUBAGENT PROYEK (SKILL ROUTING MAP)

| # | Kondisi / Trigger | Skill / Subagent | Lokasi |
| :---: | :--- | :--- | :--- |
| 1 | Audit rancangan berisiko tinggi (SPK/DB/Auth/Privasi) | `asesmen-decision-auditor` | `.agents/skills/asesmen-decision-auditor/SKILL.md` |
| 2 | Audit independen read-only sebelum eksekusi/rilis | `asesmen-auditor` *(Subagent)* | `.agents/agents/asesmen-auditor.md` |
| 3 | Pembaruan / validasi Basis Pengetahuan (teori, hukum, data) | `asesmen-kb-auditor` | `.agents/skills/asesmen-kb-auditor/SKILL.md` |
| 4 | Cek statis soal, profesi, DB, keamanan, KB tanpa token | `asesmen-zero-token-ops` | `.agents/skills/asesmen-zero-token-ops/SKILL.md` |
| 5 | Pengujian SPK, psikometri, *fairness*, & laporan QA HTML | `asesmen-psychometric-qa` | `.agents/skills/asesmen-psychometric-qa/SKILL.md` |
| 6 | Perubahan skema DB, seeder, migrasi, atau anonimisasi riset | `asesmen-db-safe` | `.agents/skills/asesmen-db-safe/SKILL.md` |
| 7 | Persiapan commit/push/deploy ke server produksi (Linux) | `asesmen-safe-release` | `.agents/skills/asesmen-safe-release/SKILL.md` |
| 8 | Orkestrasi multi-agen terstruktur (Phase-Gated Hybrid) | `l5-orchestrator` *(Global)* | `C:\Users\RDG\.gemini\config\skills\l5-orchestrator\SKILL.md` |
| 9 | Pencatatan & pencocokan pola error AI | `ai-error-log-tracker` *(Global)* | `C:\Users\RDG\.gemini\config\skills\ai-error-log-tracker\SKILL.md` |

---

## 12. STANDAR PENGUJIAN BERTAHAP & TATA KELOLA LAPORAN MUTU HTML

Mengikuti standar mutu **SIMRS** dan **docs/testing/README.md**:
1. Seluruh laporan pengujian visual HTML disimpan terisolasi di `docs/testing/reports/` (dilarang bercampur di root atau `docs/`).
2. Penamaan wajib ber-stempel waktu dan versi: `laporan_pengujian_[modul]_YYYYMMDD_HHMM_v[N].html`.
3. **Strict Anti-Overwrite:** Dilarang menimpa laporan pengujian lama.
4. Laporan HTML wajib dilengkapi **Floating Mode Switcher** (`Diskusi`, `Formal`, `Ringkas`, `Cetak/PDF`) dan bebas PII nyata (gunakan pseudonim/data sintetis).

---

## 13. ATURAN RESPON DISKUSI VS EKSEKUSI & PERSISTENT CONFIRMATION

1. **Jawab Dulu, Eksekusi Belakangan:** Jika pengguna bertanya atau berdiskusi (mengandung pertanyaan `?` atau tanpa perintah ubah kode eksplisit), AI dilarang mengubah kode aplikasi. Jelaskan konsep/temuan dan tunggu persetujuan eksplisit.
2. **Urutan Penomoran:** Jika pengguna memberi daftar pertanyaan bernomor (`1, 2, 3`), jawab berurutan sesuai nomor.
3. **Persistent Confirmation Prompt:** Jika terdapat temuan krusial/keputusan arsitektur yang belum diputuskan pengguna pada giliran sebelumnya, AI wajib menagih konfirmasi secara jelas di awal dan ringkas di akhir respons.

---

## 14. KEWAJIBAN PEMBERSIHAN AKHIR SESI

Sebelum menutup sesi kerja apa pun, AI wajib memastikan:
1. Tidak ada skrip sementara tertinggal di root workspace, root aplikasi, atau `app/`.
2. Seluruh temuan/perubahan telah tercatat di `docs/CHANGELOG.md` (dan `docs/AI_MISTAKES_LOG.md` bila ada perbaikan bug).
3. `python ai_asesmen/tools/asesmen_cli.py audit-bersih` berjalan bersih.

---

## 15. AKSES LOKAL & TAUTAN GANDA BROWSER + KODE SUMBER (ADOPSI WAJIB SIMRS RULE #9)

Setiap kali AI membuat, memperbarui, atau menguji file HTML/aplikasi web/laporan QA HTML di proyek ini:
1. **Format Localhost Tanpa Port 8080:** Wajib menggunakan HTTP standar Apache melalui NTFS Junction `C:\xampp\htdocs\edutalent-asesmen` (`http://localhost/edutalent-asesmen/...`). Dilarang menggunakan port `:8080`.
2. **Sajikan Tautan Ganda (Browser + Kode Sumber):** AI **WAJIB** menampilkan kedua jenis tautan berdampingan untuk SETIAP berkas web/HTML agar pengguna bisa langsung klik membuka UI di browser maupun meninjau kode sumber:
   - `[Buka di Browser](http://localhost/edutalent-asesmen/path/ke/file.html)`
   - `[Lihat Kode Sumber](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/path/ke/file.html)`
3. **Larangan Tautan Tunggal `file:///`:** Dilarang menyajikan hanya tautan `file:///` untuk aplikasi HTML, halaman preview, Studio Generator, maupun laporan QA HTML.
4. **Identitas Pengembang Permanen Edisi Lite:** Seluruh HTML hasil generator Edisi Lite (polos maupun berlogo, lintas seluruh jenjang) **wajib selalu menampilkan kredit pengembang `Rakhmat Dedi Gunawan & Team • Bandar Lampung`** pada footer.

---

## 16. SINKRONISASI BERKELANJUTAN GITHUB PAGES (`publish-pages`)

Untuk menjaga agar versi demo publik di GitHub Pages selalu mutakhir seiring pengembangan:
1. **Repositori Publik Portal:** `rakhmatdedigaiasistenngoding-crypto/edutalent-asesmen-portal` (`https://rakhmatdedigaiasistenngoding-crypto.github.io/edutalent-asesmen-portal/`), dipublikasikan melalui branch `main` `/` dengan `.nojekyll`.
2. **Pemicu Wajib Setelah Perubahan Core:** Setiap kali AI memodifikasi dan memverifikasi perubahan di `platform_core/` (`ssot/`, `engine/`, `lite/`, `profiles/`) atau profil HTML Lite, AI **WAJIB** menjalankan `python ai_asesmen/tools/asesmen_cli.py publish-pages` setelah `unittest` dan `audit-core` lulus 100% (`0 BLOCKER`).
3. **Batas Whitelist Publik & Isolasi Arsip:** Perintah `publish-pages` hanya menyinkronkan artefak `platform_core/dist/` yang masuk daftar putih (`index.html`, `edutalent_lite_umum.html`, `edutalent_lite_kuliah.html`, `edutalent_lite_smk_budikarya.html`, `edutalent_lite_studio.html`, `build_manifest.json`), `.nojekyll`, dan `README.md`. **DILARANG** mendorong folder tata kelola internal (`.agents/`, `ai_asesmen/`, log QA internal) atau memodifikasi repositori generasi lama `rakhmatdedigaiasistenngoding-crypto/EduTalent`.
4. **Penyajian Tautan Lengkap:** Saat melaporkan rilis/pembaruan UI Lite ke pengguna, sajikan tautan **GitHub Pages (Live)** berdampingan dengan **Localhost (Browser)** dan **Kode Sumber (`file:///...`)**.
