# AI Mistakes & Historical Bug Memory (`docs/AI_MISTAKES_LOG.md`)

Dokumen ini dikelola mengikuti skill `ai-error-log-tracker`. AI **WAJIB** membaca log ini sebelum memodifikasi kode inti untuk mencegah pengulangan kesalahan yang sama.

---

## `[ERR-AMK-001]` Mismatch Key Dimensi Lingkungan (`environment_pref` vs `environment`)
- **Lokasi File / Modul:** `QuestionSeeder.php` vs `ScoringService.php`
- **Ciri-Ciri Error (Symptoms):** Seluruh 11 baris `assessment_results` di `database.sqlite` memiliki `input_environment = [0,0,0,0,0,0]`.
- **Analisis Penyebab (Root Cause):** `QuestionSeeder` memetakan modul `preferensi_lingkungan` ke `dimension = 'environment_pref'`, sementara `ScoringService::mapAnswersToVectors()` hanya menginisialisasi key `'environment'`. Akibatnya seluruh jawaban 36 soal lingkungan terbuang diam-diam.
- **Solusi & Pelajaran (Lesson Learned):** Seluruh nama dimensi dan indeks vektor wajib diambil dari satu kamus konstanta tunggal (*Single Source of Truth*) dan diverifikasi oleh unit test + `asesmen_cli.py audit-soal`.

## `[ERR-AMK-002]` Inversi Polaritas pada 5 dari 6 Dimensi Lingkungan
- **Lokasi File / Modul:** `ShiroAsesmen_QuestionBank_176.json` vs `ProfessionSeeder.php` / `InsightService.php` / `GeminiService.php`
- **Ciri-Ciri Error (Symptoms):** Skor tinggi pada soal positif lingkungan justru berlawanan arti dengan vektor target profesi (mis. soal mengukur *Mandiri* & *Low Pressure*, tetapi vektor profesi memaknai tinggi sebagai *Kolaboratif* & *High Pressure*).
- **Analisis Penyebab (Root Cause):** Tim penyusun soal dan tim penyusun vektor profesi mendefinisikan kutub `0.0` dan `1.0` secara terbalik tanpa kamus polaritas terpusat.
- **Solusi & Pelajaran (Lesson Learned):** Tetapkan definisi kutub `0.0` dan `1.0` secara eksplisit di `kb_master.json` / kamus konstruk, lalu lakukan uji unit arah polaritas sebelum seeder dijalankan.

## `[ERR-AMK-003]` Hilangnya `work_values` pada Persistensi DB dan Simulasi Skenario
- **Lokasi File / Modul:** `AssessmentResultService.php`, migrasi `assessment_results`, & `AssessmentController.php`
- **Ciri-Ciri Error (Symptoms):** `work_values` dipakai saat asesmen awal (`EngineService::run`), tetapi tidak pernah disimpan ke DB sehingga hilang saat `ScenarioService` dijalankan di `AssessmentController::show()`.
- **Analisis Penyebab (Root Cause):** Skema tabel `assessment_results` tidak ditambahkan kolom `input_work_values` saat upgrade ke v10 (5-6-6-6).
- **Solusi & Pelajaran (Lesson Learned):** Setiap penambahan dimensi di SPK wajib disertai migrasi penyimpanan penuh dan uji reproduksibilitas hasil.

## `[ERR-AMK-004]` Scale Mismatch (`0.0–1.0` vs `0–100%`) di Layanan XAI & Decision
- **Lokasi File / Modul:** `ExplanationService.php`, `InsightService.php`, `DecisionService.php`
- **Ciri-Ciri Error (Symptoms):** `interpretScore()` dan `explainDecision()` membandingkan skor `0–100` terhadap ambang `0.8`, sedangkan `InsightService::analyzeTopProfession()` mengalikan skor `0–100` dengan `100` lagi.
- **Analisis Penyebab (Root Cause):** Perubahan skala output `EngineService` dari `0–1` menjadi `0–100` tidak diikuti pembaruan kontrak pada layanan hilir maupun test suite.
- **Solusi & Pelajaran (Lesson Learned):** Gunakan tipe/skala eksplisit pada kontrak DTO (`score_pct` `0..100` atau `score_norm` `0..1`) dan pertahankan unit test yang sinkron.

## `[ERR-AMK-005]` Bug `array_reverse(..., true)` Mempertahankan Key pada Skenario Simulasi
- **Lokasi File / Modul:** `ScenarioService.php` (baris 53)
- **Ciri-Ciri Error (Symptoms):** Skenario `shift_interest` menghasilkan rekomendasi profesi dan skor identik dengan kondisi baseline.
- **Analisis Penyebab (Root Cause):** `array_reverse($input, true)` mempertahankan key numerik `0..5`, sehingga lookup `$target[$i]` di `EngineService` tetap membaca nilai pada indeks yang sama.
- **Solusi & Pelajaran (Lesson Learned):** Gunakan `array_values(array_reverse($input))` atau transformasi permutasi kunci eksplisit yang diuji oleh unit test.

## `[ERR-AMK-006]` `QuestionSeeder` Bergantung pada Folder Ter-`.gitignore` & Salah Casing Linux
- **Lokasi File / Modul:** `QuestionSeeder.php` & `.gitignore`
- **Ciri-Ciri Error (Symptoms):** `php artisan db:seed` gagal saat deploy ke Linux/Railway karena folder `dokumen/` tidak masuk Git dan path tertulis `dokumen/gemini/` (huruf kecil) vs `dokumen/Gemini/`.
- **Analisis Penyebab (Root Cause):** File data produksi diletakkan di folder dokumentasi non-Git dan hanya diuji di Windows (*case-insensitive*).
- **Solusi & Pelajaran (Lesson Learned):** Seluruh file data master aplikasi wajib disimpan di `database/data/` yang terlacak Git dengan penamaan huruf kecil konsisten.

## `[ERR-AMK-007]` Pemanggilan `env()` di Luar `config/` Mematikan Integrasi Saat `config:cache`
- **Lokasi File / Modul:** `GeminiService.php` & `deploy.sh`
- **Ciri-Ciri Error (Symptoms):** `env('GEMINI_API_KEY')` selalu mengembalikan `null` setelah `php artisan config:cache` dijalankan di produksi.
- **Analisis Penyebab (Root Cause):** Laravel menonaktifkan pembacaan `.env` saat cache konfigurasi aktif dan hanya melayani nilai lewat `config()`.
- **Solusi & Pelajaran (Lesson Learned):** Dilarang memanggil `env()` di luar folder `config/`. Selalu daftarkan di `config/services.php` dan panggil via `config('services.gemini.key')`.

## `[ERR-AMK-008]` Closure Routes di `routes/web.php` Mematahkan `php artisan route:cache`
- **Lokasi File / Modul:** `routes/web.php` & `deploy.sh`
- **Ciri-Ciri Error (Symptoms):** `php artisan route:cache` gagal karena tidak dapat melakukan serialisasi Closure route.
- **Analisis Penyebab (Root Cause):** Logika controller ditulis langsung sebagai fungsi anonim di file routing.
- **Solusi & Pelajaran (Lesson Learned):** Seluruh route wajib menunjuk metode Controller atau Invokable Controller.

## `[ERR-AMK-009]` Celah IDOR pada Query Guest (`where('user_id', auth()->id())`)
- **Lokasi File / Modul:** `AssessmentController::index()`
- **Ciri-Ciri Error (Symptoms):** Pengunjung tamu (`auth()->id() === null`) mendapat seluruh riwayat asesmen tamu lain di database.
- **Analisis Penyebab (Root Cause):** Laravel menerjemahkan `where('user_id', null)` menjadi `WHERE user_id IS NULL`.
- **Solusi & Pelajaran (Lesson Learned):** Wajib periksa `auth()->check()`; jika guest, filter ketat berdasarkan `session_id` + token sesi yang valid.

## `[ERR-AMK-010]` Penyimpanan Kredensial OAuth Polos di Folder Kerja Cloud
- **Lokasi File / Modul:** `Implementasi Sistem Asesmen Mandiri Karakter/client_secret_*.json` & `Kode Refresh Token.txt`
- **Ciri-Ciri Error (Symptoms):** Secret OAuth dan refresh token Google tersimpan terbuka dalam teks polos di folder sinkronisasi OneDrive.
- **Analisis Penyebab (Root Cause):** Kredensial pengujian diletakkan langsung di folder proyek untuk kemudahan sementara namun lupa dicabut/dipindahkan.
- **Solusi & Pelajaran (Lesson Learned):** Segera revoke kredensial yang pernah tersimpan polos, simpan rahasia hanya di `.env` lokal / secret manager produksi, dan jalankan `asesmen_cli.py audit-security` secara rutin.

## `[ERR-AMK-011]` Jebakan Rate Limit `throttle:10,1` Berbasis IP pada Jaringan NAT Wi-Fi Sekolah/Kampus
- **Lokasi File / Modul:** `routes/web.php` (`POST /assessment/run`)
- **Ciri-Ciri Error (Symptoms):** Saat asesmen serentak di satu lab komputer atau Wi-Fi sekolah/kampus (1 IP publik bersama/NAT), peserta ke-11 dalam 1 menit akan ditolak dengan `HTTP 429 Too Many Requests`.
- **Analisis Penyebab (Root Cause):** Rate limiter bawaan Laravel `throttle:10,1` mengunci kuota per alamat IP tanpa mempertimbangkan `session_id` / `participant_token`.
- **Solusi & Pelajaran (Lesson Learned):** Gunakan *composite rate-limiter key* berbasis `session_id` / `participant_token` + batas burst IP yang ramah jaringan institusi.

## `[ERR-AMK-012]` Test Suite Usang Tidak Sinkron dengan Kontrak Engine v10 (11/22 Test Gagal)
- **Lokasi File / Modul:** `tests/Feature/EngineServiceTest.php` & `tests/Unit/DecisionServiceTest.php`
- **Ciri-Ciri Error (Symptoms):** Eksekusi `php artisan test` menghasilkan `11 failed, 11 passed` karena ekspektasi tes masih memakai skala `0–1`, 3 profesi, dan bobot dinamis lama.
- **Analisis Penyebab (Root Cause):** Kontrak metode `EngineService` dan `DecisionService` diubah menjadi `0–100` dan 6 profesi tanpa memperbarui dan memverifikasi unit/feature test setelahnya.
- **Solusi & Pelajaran (Lesson Learned):** Setiap perubahan kontrak Service wajib langsung memperbarui test suite serta lulus `asesmen_cli.py audit-test` sebelum rilis.

---

### [ERR-AMK-013] Menyajikan Tautan HTML/Web Tunggal `file:///` Tanpa Tautan Langsung Browser `http://localhost/` (Lalai Mengadopsi SIMRS Rule #9)
- **Lokasi:** Respons AI sesi pembangunan Edisi Lite v2 (sebelum pemindahan ke `d:\OneDrive\Documents\Proyek_live\EduTalent-Asesmen-Mandiri`)
- **Gejala:** Setelah menghasilkan file HTML statis (`edutalent_lite_umum.html`, `edutalent_lite_smk_budikarya.html`, dan laporan QA HTML), AI hanya menampilkan tautan `file:///...` (membuka kode sumber di editor IDE) tanpa menyertakan tautan HTTP lokal (`http://localhost/edutalent-asesmen/...`) yang langsung membuka aplikasi di browser.
- **Akar Penyebab (*Root Cause*):** Saat menyusun `.agents/AGENTS.md` dari SIMRS (`c:\xampp\htdocs\sim-rsj-new\.agents\AGENTS.md`), **Bagian 9 (*Akses Lokal & Tautan Pengujian HTML/UI di Browser*)** belum ikut diadopsi dan junction Apache lokal di `C:\xampp\htdocs\` belum dibuat.
- **Riwayat Percobaan:**
  1. Ditegur langsung oleh pengguna agar menyelaraskan aturan tautan ganda SIMRS.
- **Solusi & Pelajaran (Lesson Learned):** Mengadopsi secara permanen **Bagian 15 (Akses Lokal & Tautan Ganda Browser + Kode Sumber)** pada [`.agents/AGENTS.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/.agents/AGENTS.md) dan membuat NTFS junction `C:\xampp\htdocs\edutalent-asesmen` $\rightarrow$ `d:\OneDrive\Documents\Proyek_live\EduTalent-Asesmen-Mandiri` (Apache port 80 tanpa `:8080`). Mulai saat ini, **SETIAP** file HTML, halaman web, atau laporan QA HTML wajib menyajikan tautan ganda: `[Buka di Browser](http://localhost/edutalent-asesmen/...)` + `[Lihat Kode Sumber](file:///...)`.

---

### [ERR-AMK-014] Inflasi Skor *Raw Cosine Similarity* pada Profil Datar/Netral (`All-3 = 83.39%`)
- **Lokasi:** `platform_core/engine/spk_engine_v11.js` (`computeContinuousGroupFit`) & `spk_engine_v11.py` (ditemukan via simulasi 10 persona & bedah `Hasil_Asesmen_RDG.json`).
- **Gejala:** Responden yang memilih Netral (`3`) di seluruh soal tetap memperoleh kecocokan `83.39%` (`Fullstack Developer`), dan pada kasus `RDG` komponen `trait.cosine` mencapai `88.3%` meskipun `trait.prox` hanya `51.16%`.
- **Akar Penyebab (*Root Cause*):** *Raw Cosine Similarity* pada vektor non-negatif `[0..1]` mengukur sudut dari titik asal `(0,0,...)`, bukan simpangan dari rata-rata (*profile shape*), sehingga dua vektor positif hampir selalu menghasilkan kosinus `~0.85–0.98` meski bentuk puncaknya berbeda jauh.
- **Solusi & Pelajaran (Lesson Learned):** Mengganti *Raw Cosine* di **SPK v11.1** dengan **Centered Cosine / Pearson Shape Similarity** ($u'_i = u_i - \bar{u}$) plus *flat-profile guard* ($\sigma_u < 0.04 \rightarrow \text{shape} = 0.35$) serta *calibrated Euclidean distance* (`1.35 * RMSE`), divalidasi lewat `test_spk_golden_personas.py` (`All-3` harus $< 65\%$).

---

### [ERR-AMK-015] False-Positive `LONGSTRING` pada Responden Jujur Akibat Urutan Soal Berkelompok Per Dimensi
- **Lokasi:** `selectQuestionsForMode()` pada `spk_engine_v11.{js,py}` & urutan `id` di `questions_v11.json`.
- **Gejala:** Pada simulasi 7 persona jujur di Mode Lengkap (`176` soal), **6 dari 7 persona** memicu peringatan `PERINGATAN (LONGSTRING)`.
- **Akar Penyebab (*Root Cause*):** Soal diurutkan menaik berdasarkan `id`, sehingga 8–10 soal positif dari dimensi yang sama tampil berurutan sekaligus seluruh 18 soal reflektif menumpuk di akhir (`#159–#176`).
- **Solusi & Pelajaran (Lesson Learned):** Menerapkan **Deterministic Interleaved Sequencing** (round-robin antar dimensi serta selang-seling Positif–Reflektif) agar **tidak pernah ada 2 soal berturut-turut dari dimensi yang sama**; mencegah kelelahan dan *false positive* `LONGSTRING`.

---

### [ERR-AMK-016] Bias `Realistic` pada Rumus `SMA vs SMK` & Jebakan `50% == 50%` di `top_strengths`
- **Lokasi:** `recommendSmaVsSmk()` & `rankTargets()` pada `spk_engine_v11.{js,py}`.
- **Gejala:** Persona `CE` Akuntansi mendapat skor SMK Akuntansi `92.85%` vs SMA Ekonomi `82.2%`, namun balance bar menampilkan `SMA 55% vs SMK 45%`; di kasus `RDG`, `top_strengths` menampilkan `Artistic 50% vs Target 50% -> fit 100%` sebagai kekuatan #1.
- **Akar Penyebab (*Root Cause*):** Rumus `recommendSmaVsSmk` memberi bobot tetap `0.30 * Realistic` untuk seluruh SMK (padahal SMK Akuntansi, MPLB, BDP, DKV, Farmasi tidak mengandalkan `Realistic`), dan `top_strengths` mengurutkan semata-mata berdasarkan `1 - |u - t|` tanpa mensyaratkan skor tinggi (`u >= 0.60, t >= 0.60`).
- **Solusi & Pelajaran (Lesson Learned):** Menghitung kecenderungan `SMA vs SMK` dari rasio klaster terkuat + variabel Modul 5 `acad_vokasi_praktik` + keseimbangan konteks, dan memprioritaskan `u >= 0.60 && t >= 0.60` pada `top_strengths`.

---

### [ERR-AMK-017] Kebocoran `logo_data_uri` Base64 (~193 KB) Saat Berpindah ke Mode Polos di Studio
- **Lokasi:** `platform_core/lite/template/studio_template.html` (`readFormToConfig()`).
- **Gejala:** Di screenshot pengguna, file polos `edutalent_lite_umum_1.html` berukuran `415.1 KB` (seharusnya `~233 KB`) karena `logo_data_uri` Base64 dari preset sebelumnya tidak ikut dihapus ketika radio `Polos` dipilih.
- **Solusi & Pelajaran (Lesson Learned):** Menghapus eksplisit `logo_data_uri` (`''`), `school_majors`, dan `campus_partner_prodi` saat slot/mode berlogo nonaktif di `readFormToConfig()`, ditambah unit test verifikasi `0` token `data:image/` pada build Polos.

---

### [ERR-AMK-018] Kerentanan Mode Trial 1-Item-Per-Dimensi, Rasio Reflektif Timpang (8:1), & 28 Soal Jargon Kerja Dewasa
- **Lokasi:** `questions_v11.json` & Mode `trial` (`23` soal).
- **Gejala:** Pada `Hasil_Asesmen_RDG.json`, 1 jawaban pada item Reflektif `#8` langsung menjatuhkan `openness = 0%` padahal `kreativitas = 100%`; seluruh sub-dimensi RIASEC/Values/Env hanya punya 1 item reflektif, 11 item bersifat *double-barreled*, dan 28 item masih memakai jargon kerja dewasa untuk siswa SMP.
- **Solusi & Pelajaran (Lesson Learned):** Merombak SSoT menjadi **`v12`** (`184` butir inti = **5 Positif + 3 Reflektif** per semua 23 dimensi + `12` butir Modul 5 Akademik/Vokasi = **196 butir**), menghilangkan kalimat *double-barreled*, menyediakan **5 varian bahasa adaptif segmen (`smp`, `sma`, `mahasiswa`, `pekerja`, `umum`)**, dan menetapkan **Mode Cepat (`46/52` soal, berpasangan)** serta **Mode Standar Pelajar (`92/104` soal)** sebagai standar ukur yang sah.

---

### [ERR-AMK-019] False-Positive Penandaan Prodi Mitra Kampus Akibat `.indexOf()` Substring Longgar (`D4 Transportasi Udara / Manajemen Lalu Lintas Udara`)
- **Lokasi:** `isCampusPartnerProdi()` pada `lite_app_template.html` & `campus_partner_prodi` pada `teknokrat_kuliah.json` / `kemitraan_uti_smk_budikarya.json`.
- **Gejala:** Pada edisi khusus Universitas Teknokrat Indonesia (`edutalent_lite_teknokrat.html`), prodi yang jelas bukan milik UTI seperti **`D4 Transportasi Udara / Manajemen Lalu Lintas Udara`**, `D4 Sistem Informasi Geografis`, atau `S1 Manajemen Zakat & Wakaf` ikut diberi lencana emas `(Tersedia di UTI)`.
- **Akar Penyebab (*Root Cause*):**
  1. `isCampusPartnerProdi()` menggunakan `low.indexOf(p.toLowerCase()) !== -1` (pencocokan substring polos), sehingga kata `"manajemen"` di `"Manajemen Lalu Lintas Udara"`, `"sistem informasi"` di `"Sistem Informasi Geografis"`, atau `"informatika"` di `"D3 Manajemen Informatika"` langsung dianggap cocok.
  2. Daftar `campus_partner_prodi` sebelumnya tidak menyertakan jenjang eksplisit `S1 ...` dan bahkan memasukkan token generik (`Pendidikan Guru`, `Pendidikan Bahasa`, `Pendidikan Jasmani`) tanpa menyaring jenjang `D3`/`D4`/`PPG`.
- **Solusi & Pelajaran (Lesson Learned):**
  1. Mengunci `campus_partner_prodi` tepat ke **12 Prodi S1 resmi** `https://teknokrat.ac.id/program-studi/` dengan awalan jenjang `S1 ...` eksplisit.
  2. Mengganti `.indexOf()` dengan pencocokan **persamaan segmen + jenjang (`d3`/`d4`/`s1`/`s2`/`s3`/`ppg`)** beserta alias resmi terbatas (`teknik informatika -> informatika`, `pend. bahasa inggris -> pendidikan bahasa inggris`, `pend. olahraga -> pendidikan olahraga`, `teknik sipil & infrastruktur -> teknik sipil`) dan penolakan prodi majemuk (`+`), plus regression unit test `test_uti_prodi_matcher_zero_false_positives` menyapu seluruh 132 profesi.
