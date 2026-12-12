# Engineering Best Practices — Platform SPK Asesmen Multi-Sektor

Dokumen ini menjadi buku pintar standar arsitektur perangkat lunak proyek agar siap skala masif, aman, dan dapat dipertanggungjawabkan secara akademik.

---

## 1. Arsitektur 1 Core Multi-Tenant (No Copy-Paste Codebase)
- Seluruh variasi sekolah (SMP/SMA/SMK), kampus (PTN/PTS), perusahaan, instansi ASN, dan umum berjalan di atas **1 basis kode Laravel**.
- Perbedaan branding, daftar jurusan/prodi/jabatan, modul aktif, dan bobot SPK diatur melalui tabel `tenants` & `assessment_profiles`, bukan menyalin folder proyek.

## 2. Integritas Data & Mesin SPK
- **Single Source of Truth (`database/data/`):** Bank soal dan kamus profesi disimpan terpusat dalam JSON kanonik yang terlacak Git dan di-seed secara idempoten (`updateOrCreate`).
- **Kontrak DTO Eksplisit:** Layanan hitung (`ScoringService`, `EngineService`, `DecisionService`, `ExplanationService`) bertukar data memakai struktur array/DTO terstandar dengan unit skala yang jelas (`0.0–1.0` atau `0–100%`).
- **Mode Singkat Tanpa Penalti Nol:** Dimensi yang tidak teruji pada Mode Trial/Cepat bernilai `null` dengan renormalisasi bobot pada dimensi terukur.

## 3. Privacy-by-Design (UU PDP 27/2022) & AI Privacy Firewall
- **Zero PII ke LLM Eksternal:** Sebelum memanggil `GeminiService`, seluruh payload disanitasi melalui *mapper* yang hanya meloloskan vektor skor anonim, kode segmen generik, dan nama/domain profesi.
- **Consent & Data Anak:** Setiap sesi teridentifikasi milik anak (<18 thn) mencatat persetujuan wali di `user_consents`; mode eksplorasi anonim tidak boleh mewajibkan WhatsApp/email.
- **Enkripsi & Pseudonimisasi:** Kolom PII menggunakan cast `encrypted`; ekspor dataset penelitian memakai hash `HMAC-SHA256` dengan filter `research_opt_in = true`.

## 4. Keamanan & Kesiapan Produksi Laravel 13
- Pisahkan guard/alur login Admin/Konselor/HR (password + rate limit + RBAC policy) dari sesi peserta.
- Setiap akses ke hasil asesmen melewati Policy (`tenant_id` + kepemilikan `user_id`/`session_id`).
- Gunakan `config('services.*')` (bebas `env()` di `app/`), Controller route (bebas Closure), TLS terverifikasi penuh (bebas `withoutVerifying()`), dan DomPDF tanpa `isRemoteEnabled` eksternal.

## 5. Modular UI (Blade SSR + Alpine.js)
- Pertahankan arsitektur ringan *mobile-first* tanpa beban transpilasi JSX/Babel di sisi klien.
- Gunakan layout master (`layouts/app.blade.php`) dan Blade Components agar tidak terjadi duplikasi ribuan baris HTML antar halaman hasil.
