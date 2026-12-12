# Catatan Pengerjaan Aplikasi (Development Log)

Semua perubahan kode, penambahan fitur, atau penghapusan fungsi harus dicatat di sini.

---

## [2026-04-18] - Penambahan Normalisasi Weight
**File:** `app/Services/EngineService.php`

- **Tindakan:** Menambahkan fungsi `resolveWeights`.
- **Alasan:** Memastikan bobot yang dikirim user selalu berjumlah 1 (100%) melalui proses normalisasi, dan menyediakan nilai default jika user tidak mengirimkan bobot.
- **Dampak:** Perhitungan skor menjadi lebih tangguh terhadap input yang tidak konsisten.

---

## [2026-04-19] - Dynamic Weighting & Normalisasi Bobot
**File:** `app/Services/EngineService.php`

- **Tindakan:** Mengimplementasikan dan memverifikasi method `resolveWeights()` dengan sistem normalisasi.
- **Alasan:** Menjamin total bobot selalu = 1 (100%) untuk stabilitas skor akhir, serta menangani kasus total bobot nol dengan fallback otomatis ke nilai default.
- **Dampak:** Integritas perhitungan skor terjamin meskipun input user tidak standar.
- **Backup:** `BKP_20260419_0353_EngineService_REV2.php`

---

## [2026-04-19] - Penambahan Unit Test Dynamic Weighting
**File:** `tests/Feature/EngineServiceTest.php`

- **Tindakan:** Menambahkan unit test `test_engine_weighting_affects_ranking`.
- **Alasan:** Memastikan perubahan bobot secara dinamis benar-benar merubah urutan profesi yang dihasilkan (ranking) dan sistem tetap stabil.
- **Dampak:** Verifikasi fitur dynamic weighting menjadi terotomatisasi.
- **Backup:** `BKP_20260419_0355_EngineServiceTest_REV1.php`

---

## [2026-04-19] - Penambahan Unit Test Edge Case Weighting
**File:** `tests/Feature/EngineServiceTest.php`

- **Tindakan:** Menambahkan unit test `test_engine_weighting_edge_cases`.
- **Alasan:** Memastikan sistem dapat menangani kasus ekstrem seperti bobot nol (all zero), bobot sangat besar (extreme), dan kunci bobot yang hilang (missing keys) tanpa error dan tetap menghasilkan skor valid.
- **Dampak:** Ketangguhan (*robustness*) sistem pembobotan terjamin dalam berbagai skenario input user.
- **Backup:** `BKP_20260419_0400_EngineServiceTest_REV2.php`

---

## [2026-04-19] - Step-13: Implementasi Domain Filtering
**File:** 
- `database/migrations/2026_04_19_040204_add_domain_to_professions_table.php`
- `app/Models/Profession.php`

- **Tindakan:** Membuat migration untuk kolom `domain` dan membuat model Eloquent `Profession`.
- **Alasan:** Menyiapkan struktur data untuk memfilter profesi berdasarkan bidang/domain sebelum proses ranking.
- **Dampak:** Sistem sekarang mendukung pengelolaan profesi melalui Eloquent dan siap untuk fitur filtering.
- **Backup:** (File baru, tidak perlu backup perubahan)

---

## [2026-04-19] - Step-14: Pembaruan Seeder dengan Domain
**File:** `database/seeders/ProfessionSeeder.php`

- **Tindakan:** Menambahkan kolom `domain` pada setiap data profesi di seeder.
- **Alasan:** Menyelaraskan data dummy dengan struktur database baru yang mendukung domain filtering.
- **Dampak:** Data profesi sekarang memiliki kategori bidang (Teknologi, Data, Kreatif).
- **Backup:** `BKP_20260419_0408_ProfessionSeeder_REV1.php`

---

## [2026-04-19] - Step-15: Integrasi Filtering Domain pada EngineService
**File:** `app/Services/EngineService.php`

- **Tindakan:** Mengintegrasikan model Eloquent `Profession` dan menambahkan logika `where('domain', ...)` pada awal method `run()`.
- **Alasan:** Memungkinkan penyaringan daftar profesi berdasarkan input bidang dari user sebelum proses kalkulasi similarity dilakukan.
- **Dampak:** Engine lebih efisien (memproses data yang relevan saja) dan mendukung fitur pencarian spesifik bidang.
- **Backup:** `BKP_20260419_0413_EngineService_REV3.php`

---

## [2026-04-19] - Step-16: Penambahan Unit Test Domain Filtering
**File:** `tests/Feature/EngineServiceTest.php`

- **Tindakan:** Menambahkan unit test `test_engine_domain_filtering`.
- **Alasan:** Memastikan filter domain pada `EngineService` membatasi data profesi dengan benar sesuai kategori yang dipilih (Teknologi, Kreatif, atau tanpa filter).
- **Dampak:** Verifikasi otomatis untuk fitur filtering telah tersedia, memudahkan pengujian regresi di masa depan.
- **Backup:** `BKP_20260419_0416_EngineServiceTest_REV3.php`

---

## [2026-04-19] - Step-17: Penguatan Logika dan Unit Test Edge Case Domain
**File:** 
- `app/Services/EngineService.php`
- `tests/Feature/EngineServiceTest.php`

- **Tindakan:** Mengatur fallback otomatis ke seluruh data jika domain tidak valid (null/kosong) atau tidak ditemukan di database. Menambahkan unit test `test_engine_domain_filtering_edge_cases`.
- **Alasan:** Menjamin sistem tetap berjalan (*robust*) meskipun user memasukkan domain yang tidak dikenal atau tidak lengkap.
- **Dampak:** Engine lebih tahan terhadap variasi input user dan selalu memberikan hasil (non-zero results) melalui mekanisme fallback.
- **Backup:** 
    - `BKP_20260419_0418_EngineService_REV4.php`
    - `BKP_20260419_0418_EngineServiceTest_REV4.php`

---

## [2026-04-19] - Step-18: Pembuatan Halaman Input Asesmen
**File:** `resources/views/assessment.blade.php`

- **Tindakan:** Membuat file Blade `assessment.blade.php` dengan struktur form lengkap (Trait, RIASEC, Environment, Domain).
- **Alasan:** Menyediakan antarmuka bagi pengguna untuk memasukkan data penilaian karakter ke dalam sistem.
- **Dampak:** Pengguna kini memiliki halaman front-end untuk memulai proses asesmen.
- **Backup:** (File baru, tidak perlu backup perubahan)

---

## [2026-04-19] - Step-19: Penambahan Reaktivitas Alpine.js
**File:** `resources/views/assessment.blade.php`

- **Tindakan:** Mengintegrasikan Alpine.js dan menambahkan binding `x-model` pada seluruh input form (trait, riasec, environment, domain).
- **Alasan:** Memungkinkan form menjadi reaktif di sisi klien, mempermudah manajemen state data sebelum pengiriman ke server.
- **Dampak:** Data input tersinkronisasi secara otomatis dengan object JavaScript, siap untuk diolah atau dikirim melalui fetch API di masa depan.
- **Backup:** `BKP_20260419_0957_assessment_REV1.php`

---

## [2026-04-19] - Step-20: Implementasi Mekanisme Submit Asesmen
**File:** 
- `routes/web.php`
- `app/Http/Controllers/AssessmentController.php`
- `resources/views/assessment.blade.php`
- `resources/views/results.blade.php`

- **Tindakan:** Mengimplementasikan alur submit form dari Blade ke Controller, memproses data melalui `EngineService`, dan menampilkan hasilnya di halaman baru.
- **Alasan:** Menghubungkan front-end dengan back-end untuk menghasilkan fungsionalitas aplikasi yang utuh.
- **Dampak:** Aplikasi kini dapat melakukan perhitungan rekomendasi profesi secara nyata berdasarkan input user melalui antarmuka web.
- **Backup:** 
    - `BKP_20260419_1001_web_REV1.php`
    - `BKP_20260419_1002_assessment_REV2.php`

---

## [2026-04-19] - Step-21: Finalisasi Tampilan Hasil (Revisit)
**File:** `resources/views/results.blade.php`

- **Tindakan:** Memastikan loop data di Blade bekerja sempurna dan memperjelas label kategori (Trait -> Karakter, RIASEC -> Minat, Env -> Lingkungan).
- **Alasan:** Meningkatkan keterbacaan hasil rekomendasi bagi pengguna akhir agar informasi lebih mudah dipahami secara intuitif.
- **Dampak:** Informasi hasil rekomendasi menjadi lebih informatif dan profesional.
- **Backup:** `BKP_20260419_1007_results_REV1.php`

---

## [2026-04-19] - Step-22: Upgrade Form ke AJAX (Fetch API)
**File:** 
- `app/Http/Controllers/AssessmentController.php`
- `resources/views/assessment.blade.php`

- **Tindakan:** Mengupgrade alur submit form menggunakan Fetch API di Alpine.js. Controller diubah untuk mengembalikan respons JSON. Menambahkan rendering hasil dinamis di bawah form tanpa reload halaman.
- **Alasan:** Meningkatkan pengalaman pengguna (UX) dengan interaktivitas yang lebih modern dan cepat.
- **Dampak:** Pengguna mendapatkan hasil asesmen secara instan di halaman yang sama. Animasi halus dan indikator loading ditambahkan untuk kenyamanan.
- **Backup:** 
    - `BKP_20260419_1011_AssessmentController_REV1.php`
    - `BKP_20260419_1011_assessment_REV3.php`

---

## [2026-04-19] - Step-24: Migrasi & Model AssessmentResult
**File:** 
- `database/migrations/2026_04_19_1120_create_assessment_results_table.php`
- `app/Models/AssessmentResult.php`

- **Tindakan:** Membuat file migrasi dan model untuk penyimpanan hasil asesmen. Mengimplementasikan skema tabel dengan kolom JSON untuk fleksibilitas tinggi, serta menambahkan Eloquent Casts pada model `AssessmentResult`.
- **Alasan:** Menyiapkan infrastruktur database untuk menyimpan snapshot input dan output asesmen guna keperluan audit, riwayat user, dan reproduksi hasil.
- **Kepatuhan:** Telah dipastikan sistem otentikasi belum terpasang (sesuai pengecekan `composer.json`) dan driver session menggunakan database.
- **Backup:** Sistem baru (tidak memerlukan backup file lama).

---

## [2026-04-19] - Step-25: Integrasi Penyimpanan Hasil (AssessmentResultService)
**File:** 
- `app/Services/EngineService.php`
- `app/Services/AssessmentResultService.php`
- `app/Http/Controllers/AssessmentController.php`

- **Tindakan:** Implementasi service khusus untuk penyimpanan hasil asesmen. Mengintegrasikan service ke controller dengan alur: ambil hasil full -> simpan ke DB dengan metadata terstandarisasi (UUID, IP, User Agent, Execution Time) -> kirim Top-3 ke UI.
- **Alasan:** Memisahkan tanggung jawab (Separation of Concerns). Menambahkan profiling `execution_time_ms` untuk monitoring performa engine.
- **Poin Penting:** Metadata menggunakan format nested JSON. `top_score` ditangani dengan *fallback safety* untuk mencegah error pada data kosong.
- **Backup:** Tidak diperlukan (file baru & penambahan minor).

---

## [2026-04-19] - Step-26: Fitur Riwayat Asesmen (History)
**File:** 
- `routes/web.php`
- `app/Http/Controllers/AssessmentController.php`
- `resources/views/assessment/history.blade.php`
- `resources/views/assessment.blade.php`

- **Poin Penting:** Menambahkan pemilihan kolom (`select`) pada query untuk mencegah payload JSON yang berat (`result_scores`) saat list.
- **Peningkatan UX:** Navigasi link "Riwayat" di halaman utama, badge identitas eksplisit ("Sumber: Session/Account"), dan persiapan route detail (`assessment.show`) untuk Step-27.
- **Formatting:** Standardisasi format tanggal (`d M Y H:i`) dan skor (`number_format`).

---

## [2026-04-19] - Step-27.2: Penyesuaian Tabel Assessment Results
**File:** 
- `app/Models/AssessmentResult.php`
- `database/migrations/2026_04_19_1257_add_identity_id_to_assessment_results_table.php`

- **Tindakan:** Mengubah struktur tabel `assessment_results` dengan menambahkan kolom `identity_id`, `mode`, dan `tenant_id`.
- **Alasan:** Menyiapkan tabel hasil untuk mendukung skema identitas baru tanpa memutus dukungan data lama (`user_id` & `session_id`).
- **Status:** File migrasi siap dijalankan.

---

## [2026-04-19] - Step-27.3: Relasi Eloquent Identity
**File:** 
- `app/Models/Identity.php`
- `app/Models/AssessmentResult.php`

- **Tindakan:** Mengimplementasikan relasi Eloquent antara `Identity` dan `AssessmentResult`.
- **Relasi:**
    - `Identity` -> `hasMany(AssessmentResult)`
    - `AssessmentResult` -> `belongsTo(Identity)`
- **Status:** Done. Struktur Model siap digunakan untuk query yang lebih kompleks.

---

## [2026-04-19] - Step-27.7: Update Konteks Controller
**File:** 
- `app/Http/Controllers/AssessmentController.php`

- **Tindakan:** Memperbarui data `$context` pada method `run()` untuk menyertakan `mode => 'public'` dan `tenant_id => null`.
- **Alasan:** Menyiapkan data yang diperlukan oleh `IdentityResolverService` agar hasil asesmen tersimpan dengan konteks identitas yang benar.
- **Backward Compatibility:** Tetap menjaga `user_id` dan `session_id` agar sistem history lama tidak rusak.
- **Status:** Done.

---
*(Entri berikutnya tambahkan di bawah ini)*

## [2026-04-19] - Step-28.1: Migration identity_tokens
**File:** 
- `database/migrations/2026_04_19_145100_create_identity_tokens_table.php`

- **Tindakan:** Membuat file migration untuk `identity_tokens`.
- **Alasan:** Menyiapkan struktur tabel database untuk mengelola token penghubung (`linking`), undangan (`invitation`), dan klaim hak milik (`claim`) terkait identitas.
- **Relasi:** Menautkan token ke tabel `identities` melalui kolom `identity_id`.
- **Status:** Done. Struktur tabel disiapkan tanpa foreign key terlebih dahulu sesuai pedoman sistem.

---

## [2026-04-19] - Step-28.2: Model IdentityToken
**File:** 
- `app/Models/IdentityToken.php`

- **Tindakan:** Membuat model Eloquent `IdentityToken`.
- **Alasan:** Menghubungkan tabel `identity_tokens` ke dalam ekosistem ORM Laravel.
- **Modifikasi:** Menambahkan proteksi `fillable`, instruksi *casting* kolom `datetime` untuk `expires_at` dan `used_at`, method relasi balik `belongsTo` ke model `Identity`, serta method helper `isValid` untuk memvalidasi status token.
- **Status:** Done.

---

## [2026-04-19] - Step-28.3: Token Service (IdentityTokenService)
**File:** 
- `app/Services/IdentityTokenService.php`

- **Tindakan:** Membuat service `IdentityTokenService`.
- **Alasan:** Menyediakan pusat logika (business logic) untuk pembuatan, validasi, dan penandaan penggunaan token.
- **Modifikasi:** Mengimplementasikan method `generate()` (token random 48 karakter, masa aktif dinamis), `validate()` (pengecekan di DB dan memanggil `isValid()`), serta `markAsUsed()` (memperbarui `used_at`).
- **Status:** Done.

---

## [2026-04-19] - Step-28.4: Access Policy Service
**File:** 
- `app/Services/AccessPolicyService.php`

- **Tindakan:** Membuat service `AccessPolicyService`.
- **Alasan:** Memisahkan logika pembatasan akses terkait siapa dan kapan suatu profil (Anonymous, Student, dsb) dapat ditautkan ke akun Personal.
- **Logika Utama:**
  - Melarang penautan otomatis jika konteks `mode` adalah `corporate_recruitment`.
  - Mengizinkan identitas `anonymous` tanpa batasan.
  - Membatasi identitas `student` agar tidak bisa ditautkan jika status `graduated` dan masa selesai (`ended_at`) sudah lewat lebih dari 1 tahun.
- **Status:** Done.

---

## [2026-04-19] - Step-28.5: Identity Linking Service (Core)
**File:** 
- `app/Services/IdentityLinkingService.php`

- **Tindakan:** Membuat service `IdentityLinkingService`.
- **Alasan:** Menyediakan fitur utama untuk menautkan (merger/link) profil identitas sementara ke profil identitas personal (akun resmi user).
- **Prosedur:**
  1. Validasi token via `IdentityTokenService`.
  2. Ekstraksi source identity.
  3. Mengambil atau membuat profil Personal (`Identity::TYPE_PERSONAL`) untuk *User* yang sedang aktif.
  4. Melewati pos pemeriksaan kelayakan melalui `AccessPolicyService::canLinkToPersonal`.
  5. Menautkan profil referensi (`linked_to_identity_id` diupdate ke ID profil personal).
  6. Menandai token sebagai telah digunakan.
- **Status:** Done.

---

## [2026-04-19] - Step-28.6: Endpoint Claim (Controller)
**File:** 
- `app/Http/Controllers/IdentityController.php`
- `routes/web.php`

- **Tindakan:** Membuat Controller `IdentityController` dan mendaftarkan route `POST /identity/link`.
- **Alasan:** Menyediakan endpoint *user-facing* untuk menerima permintaan penggabungan atau klaim identitas melalui token.
- **Implementasi:** Endpoint menerima input `token`, memvalidasinya, lalu mendelegasikan eksekusi pemrosesan pada `IdentityLinkingService`. Route ini diproteksi oleh middleware `auth` karena proses link membutuhkan informasi akun pengguna yang sedang login (`auth()->user()`).
- **Status:** Done.

---

## [2026-04-19] - Step-28.7: Generate Token (Entry Point)
**File:** 
- `app/Services/IdentityResolverService.php`

- **Tindakan:** Menginjeksikan `IdentityTokenService` dan menambahkan *listener* pasif pada proses resolusi identitas.
- **Alasan:** Menyediakan entry point strategis di mana instansi "Temporary" atau "Anonymous" yang baru diciptakan oleh sistem secara otomatis diberikan Token hak milik untuk keperluan penautan ke depannya.
- **Implementasi:** Pengecekan atribut `$identity->wasRecentlyCreated` pada objek Eloquent yang terbuat. Bila sistem mendeteksi identitas baru tersebut dibuat (misal: saat guest pertama kali menjalankan asesmen atau profil kandidat dibangun), akan di-_trigger_ `$tokenService->generate($identity)` di titik akhir.
- **Status:** Done.

---

## [2026-04-19] - Step-28.8: Update Query History (Multi-Identity)
**File:** 
- `app/Models/Identity.php`
- `app/Http/Controllers/AssessmentController.php`

- **Tindakan:** Memperbarui logika penarikan (fetching) riwayat hasil asesmen untuk menggabungkan seluruh jejak identitas yang saling terhubung.
- **Alasan:** Memastikan ketika seorang pengguna telah menautkan sesi Guest/Anonymous lamanya dengan akun Personal barunya, pengguna tersebut dapat melihat rekam jejak lamanya di halaman riwayat tanpa ada rekaman yang terputus.
- **Implementasi:** 
  - Penambahan formasi array helper pada Eloquent Identity (`getLinkedIdentityIds`) untuk memanen seluruh ID identitas turunan atau rujukan.
  - Penyesuaian `history()` di `AssessmentController`: kini mendelegasikan *Identity Resolution* lalu mensuplai `whereIn('identity_id', ...)` dengan sekumpulan ID jaringan tersebut, menggantikan metode kaku per `session_id`/`user_id`.
- **Status:** Done.

---

## [2026-04-19] - Step-28.9: Logging Audit & Hardening Tracker
**File:** 
- `app/Services/IdentityLinkingService.php`

- **Tindakan:** Mengimplementasikan Error Logging pada block `catch` di dalam Service penaut identitas.
- **Alasan:** Menghindari sistem dari menelan mentah-mentah eror (_swallowing exceptions_) yang terjadi di block Transaction agar tim developer dapat melacak indikasi *fraud*, upaya manipulasi berulang, atau isu fungsional terkait kegagalan pengaitan akun.
- **Implementasi:** Melontarkan log level `warning` dengan spesifikasi message dari blok `\Exception`, variabel `$token`, serta objek/identifier akun `$user->id`.
- **Catatan Pengembangan Selanjutnya (Next Level Hardening):** 
  _Bila sistem di-scale-up di masa depan, pertimbangkan untuk: (a) melakukan hashing terhadap token di database seperti halnya `password_reset`, (b) memonitor IP dari permintaan penggunaan token untuk menumpas abuse, dan (c) melahirkan event Audit Log penuh yang tersimpan di database setiap operasi Linking dieksekusi._
- **Status:** Done.

---

## [2026-04-19] - Step-29: Pembaruan Identity Linking UX & Auto-Link
**File:** 
- `app/Http/Controllers/AssessmentController.php`
- `app/Http/Controllers/IdentityController.php`
- `app/Services/IdentityResolverService.php`
- `app/Services/IdentityLinkingService.php`
- `app/Providers/AppServiceProvider.php`
- `resources/views/result/show.blade.php`
- `routes/web.php`

- **Tindakan:** Mengimplementasikan rangkaian UX untuk penautan identitas (linking) dari berbagai skenario (Guest, Manual, Smart Detect, dan Auto).
- **Detail Implementasi:**
  - **Step-29A (Guest UX):** Penambahan prompt card di halaman hasil yang mendorong user guest untuk menyimpan hasil asesmen via Alpine.js.
  - **Step-29B (Manual Token):** UI input token manual untuk user login agar bisa mengklaim hasil asesmen dari perangkat/sesi lain.
  - **Step-29C (Smart Detection):** Sistem otomatis mendeteksi jika di sesi yang sama terdapat data asesmen anonymous yang belum tertaut, lalu menampilkan tawaran "Hubungkan Data" satu-klik.
  - **Step-29D (Auto-Link Session):** Implementasi listener Event Login yang secara otomatis menautkan hasil asesmen ke akun user jika terdeteksi ada `assessment_token` di session saat proses login berlangsung.
- **Dampak:** Pengalaman penautan identitas menjadi sangat mulus (seamless), meningkatkan retensi user dan integritas data riwayat asesmen lintas sesi.
- **Status:** Done. Seluruh sub-step 29 (A-D) telah terverifikasi.

---

## [2026-04-19] - Step-29E: State UX Feedback (Success/Error/Warning)
**File:** 
- `resources/views/result/show.blade.php`
- `app/Http/Controllers/IdentityController.php`

- **Tindakan:** Menambahkan sistem feedback visual untuk berbagai status aksi (success, error, warning).
- **Implementasi:**
  - Pembuatan komponen Alert global di Blade yang merespons `session()->flash()`.
  - Integrasi pesan sukses pada proses penautan token manual dan deteksi sesi otomatis di Controller.
  - Memastikan pesan tetap muncul setelah halaman melakukan reload otomatis pasca-linking.
- **Dampak:** User mendapatkan kepastian status atas setiap tindakan yang dilakukan, menghilangkan kebingungan "aplikasi diam saja".
- **Status:** Done.

---

## [2026-04-19] - Step-29F: Mode Indicator (Guest vs User)
**File:** `resources/views/result/show.blade.php`

- **Tindakan:** Menambahkan indikator status identitas visual pada header halaman hasil.
- **Implementasi:** Menggunakan pengecekan `auth()->check()` untuk menampilkan badge "Mode: Guest" atau "Mode: Akun Anda" dengan styling minimalis di samping badge status analisis.
- **Alasan:** Memberikan kepastian konteks kepada user mengenai status kepemilikan data yang sedang ditampilkan, mengurangi potensi kebingungan antara data anonim dan data akun permanen.
- **Dampak:** UX yang lebih informatif dan transparan bagi pengguna.
- **Status:** Done.

---

## [2026-04-20] - Step-35: Implementasi Decision Support Layer (SPK Final)
**File:** 
- `app/Services/DecisionService.php`
- `app/Http/Controllers/AssessmentController.php`
- `resources/views/result/show.blade.php`

- **Tindakan:** Mengimplementasikan Sistem Pendukung Keputusan (SPK) yang komprehensif.
- **Rincian Sub-Step:**
  - **35A (Decision Score):** Implementasi formula agregasi `(Match * 0.7) + (Stability * 0.3)`.
  - **35B (Multi-Factor Ranking):** Menambahkan logika re-sorting `result_top_n` berdasarkan Decision Score.
  - **35C (User Preference):** Menambahkan selector mode "Eksplorasi" vs "Stabilitas" yang mengubah bobot kalkulasi secara dinamis.
  - **35D (Decision Reasoning):** Implementasi narasi adaptif untuk menjelaskan alasan dibalik peringkat teratas.
  - **35E (Confidence Level):** Implementasi label keyakinan (Tinggi, Cukup, Rendah) berdasarkan threshold skor.
  - **35F (Final UI):** Refinement UI kartu rekomendasi utama untuk menonjolkan metrik SPK.
- **Dampak:** Transformasi sistem dari sekadar kalkulator skor menjadi asisten pengambil keputusan yang cerdas dan transparan.
- **Status:** Done. Seluruh rangkaian Step 35 (A-F) telah selesai.

---

## [2026-04-20] - Perbaikan Temuan Audit STEP-35 (T-35-02, 03, 04, 05)
**File:**
- `app/Http/Controllers/AssessmentController.php`
- `tests/Unit/DecisionServiceTest.php` (baru)

- **T-35-02 (RESOLVED):** Refaktor pengolahan `result_top_n` menggunakan `array_map()` ke variabel terpisah `$sortedTopN`, menghindari mutasi langsung pada objek Eloquent `$result` di memori.
- **T-35-03 (RESOLVED):** Tambah validasi `in_array($rawPref, $allowedPreferences)` di Controller sebagai defense-in-depth sebelum nilai `$userPreference` digunakan.
- **T-35-04 (RESOLVED):** Tambah inisialisasi default `$decisionScore = 0` dan `$decisionReason = ''` sebelum blok kondisional, mencegah `Undefined variable` jika `result_top_n` kosong.
- **T-35-05 (RESOLVED):** Buat file `tests/Unit/DecisionServiceTest.php` dengan 10 test case yang menguji `calculateDecisionScore`, `confidenceLevel`, dan `explainDecision`.
- **T-35-01 (BY DESIGN):** Preferensi tidak persisten adalah perilaku yang disengaja (stateless via query param).
- **Dampak:** Kode lebih robust, defensif terhadap input tak valid, dan memiliki coverage otomatis.

---

## [2026-04-20] - STEP-36A & 36B: Production Hardening (Cache & Log)
**File:**
- `app/Http/Controllers/AssessmentController.php`
- `app/Services/IdentityLinkingService.php`

- **STEP-36A (Caching):** Implementasi `Cache::remember` untuk halaman hasil asesmen (10 menit). Mengurangi beban engine similarity dan simulasi skenario secara drastis.
- **STEP-36B (Logging):** Penambahan 3 titik logging strategis: `assessment_created`, `recommendation_accessed`, dan `identity_linked` untuk keperluan audit dan observability.
- **STEP-36C (Error Handling):** Implementasi `try-catch` global pada alur pengerjaan asesmen (AJAX) dan tampilan detail hasil. Menjamin sistem tetap memberikan feedback sopan meski terjadi kegagalan teknis.
- **STEP-36D (Optimization):** Implementasi memoization di `PersonalProfileService`, static caching di `EngineService`, dan eager loading di `AssessmentController`. Mengurangi redundansi query secara drastis.
- **STEP-36E (Security):** Penerapan Rate Limiting (Throttle Middleware) pada endpoint submit asesmen dan penautan identitas.
- **STEP-36F (UX):** Implementasi Loading State (spinner), Empty State (riwayat kosong), dan Error State (inline banner) untuk pengalaman pengguna yang lebih matang.
- **Refactor:** Perbaikan total struktur kurung kurawal dan penyeimbangan closure pada `AssessmentController`.
