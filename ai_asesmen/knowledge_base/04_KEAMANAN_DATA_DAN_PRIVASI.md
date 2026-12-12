# 04. Keamanan Data, Privacy-by-Design & Hardening Aplikasi

Dokumen ini menerjemahkan ketentuan **UU PDP No. 27 Tahun 2022**, **PP No. 71 Tahun 2019 (PSTE)**, **PerBSSN No. 4 Tahun 2021 (SMKI)**, **ISO/IEC 27001:2022**, serta **OWASP Top 10 / ASVS Level 2** menjadi kontrol rekayasa perangkat lunak yang wajib diterapkan pada basis kode Laravel.

---

## 1. Prinsip *Privacy-by-Design* & *Data Minimization*

1. **Minimisasi PII Berbasis Mode:**
   - **Mode Anonim / Eksplorasi Mandiri:** **DILARANG** mewajibkan nama lengkap, nomor WhatsApp, dan email (cukup token sesi acak yang dapat diunduh sebagai kode pemulihan).
   - **Mode Siswa/Mahasiswa/Karyawan Terdaftar:** Kumpulkan hanya atribut yang mutlak diperlukan oleh tujuan asesmen dan hapus/pisahkan PII dari tabel analitik.
2. **Pemisahan Data Identitas vs Data Psikometrik (*Pseudonymization*):**
   - Pisahkan tabel `identities` (berisi PII terenkripsi) dari tabel `assessment_results` (berisi vektor skor dan `subject_pseudo_id`). Dengan demikian, ekspor data untuk riset atau analitik tren tidak perlu menyentuh kolom identitas pribadi.
3. **Persetujuan (*Consent*) & Perlindungan Data Anak (<18 Tahun):**
   - Tambah tabel `user_consents` yang mencatat `subject_id`, `consent_type` (`privacy_policy`, `parental_guardian`, `research_opt_in`, `ai_narration_opt_in`), `policy_version`, `is_granted`, `guardian_name` / `guardian_verification_ref` (bila usia < 18), `granted_at`, `revoked_at`, dan `ip_hash`.
   - Tanpa `privacy_policy` (dan `parental_guardian` untuk pelajar di bawah umur), pemrosesan data teridentifikasi wajib ditolak oleh aplikasi.

---

## 2. AI Privacy Firewall (*Zero PII to External LLM*)

Mengirimkan nama siswa, NIS, email, atau asal sekolah ke API LLM eksternal (seperti Gemini API) berisiko melanggar **UU PDP** (transfer/pemrosesan data pribadi oleh pihak ketiga tanpa dasar persetujuan khusus).
- **Kontrak Wajib `GeminiService` / `LlmNarrationService`:**
  - **DILARANG** menyertakan: `name`, `nis`, `nisn`, `nik`, `nip`, `email`, `whatsapp`, `school_name`, `company_name`, `ip_address`.
  - **YANG DIIZINKAN:** Hanya `segment_type` generik (mis. `"smk_student"`), vektor anonim (`trait`, `riasec`, `work_values`, `environment`), serta daftar Top-N profesi beserta skor & faktor kontribusinya.
  - Seluruh endpoint LLM wajib menggunakan header `x-goog-api-key` (bukan query string URL yang mudah terekam di server access log) dan **wajib** memakai verifikasi TLS penuh (**dilarang keras `->withoutVerifying()`**).

---

## 3. Arsitektur Isolasi Multi-Tenant & RBAC Granular

Untuk mencegah kebocoran data lintas sekolah, kampus, perusahaan, atau instansi:
1. **Tenant Scoping Global:** Setiap tabel operasional dan data pengguna memiliki kolom `tenant_id` (kecuali akun umum di *tenant* publik default) dan dilindungi oleh **Laravel Policy / Global Scope**.
2. **Matriks Hak Akses (RBAC):**
   - `super_admin`: Tata kelola platform, kesehatan sistem, manajemen tenant (akses ke PII peserta dibatasi/diaudit ketat).
   - `tenant_admin`: Kelola profil institusi, daftar jurusan/jabatan lokal, kelola akun konselor/HR, lihat agregat statistik tenant.
   - `counselor_assessor` (Guru BK / Konselor Kampus / HR Recruiter / Assessor ASN): Lihat hasil peserta **hanya dalam `tenant_id` miliknya** (dan unit/kelas yang ditugaskan), tambah catatan *human review*, ekspor rekap resmi.
   - `licensed_psychologist` (Psikolog Mitra ber-STR/SILP): Akses supervisi & validasi laporan psikologis mendalam.
   - `participant` (Siswa/Mahasiswa/Umum/Kandidat/ASN): Lihat hasil sendiri, ajukan keberatan/tinjauan manusia (Pasal 10 UU PDP), unduh salinan data, atau hapus data.
   - `researcher`: Hanya mengakses view/ekspor ter-pseudonimisasi yang memiliki `research_opt_in = true`.

---

## 4. Kriptografi, Audit Trail & Hardening Laravel 13

| Domain Kontrol | Spesifikasi Wajib | Anti-Pattern yang Dilarang |
| :--- | :--- | :--- |
| **Autentikasi Admin/Konselor vs Peserta** | Pisahkan rute & guard login Admin/Konselor (email+password hash Argon2id/Bcrypt + opsional MFA + rate limiter) dari alur registrasi/token sesi peserta. | Menggabungkan `/login` hanya untuk form sesi tanpa login password admin, atau membiarkan tabel `users` kosong. |
| **Proteksi IDOR (`assessment/history` & `result/{id}`)** | Guest hanya boleh melihat hasil yang cocok dengan `session_id` aktif + token sesi valid; User terautentikasi harus melewati Laravel Policy (`tenant_id` + `user_id`/`linked_identities`). | `where('user_id', auth()->id())` tanpa cek `auth()->check()` (menghasilkan `WHERE user_id IS NULL` dan membocorkan semua hasil tamu!). |
| **Enkripsi Data *At-Rest* & *In-Transit*** | HTTPS/TLS 1.2–1.3 wajib di produksi; gunakan cast `encrypted` Laravel untuk kolom PII sensitif (`whatsapp`, `nik`, `nip`, `email` bila perlu searchable via *blind index* HMAC). | Menyimpan nomor HP/NIK dalam teks polos tanpa enkripsi atau mematikan verifikasi SSL (`withoutVerifying()`). |
| **Kebersihan Route & Konfigurasi** | Semua route lewat Controller (`php artisan route:cache` sukses); baca `.env` hanya di `config/*.php` (`config:cache` aman). | Route publik `/seed-questions`, `/migrate-database`, `/debug-*`, atau `env()` langsung di `app/Services/`. |
| **Keamanan Browser & PDF Export** | CSP tanpa `'unsafe-eval'`; DomPDF memakai `isRemoteEnabled = false` dan seluruh aset gambar/font dimuat dari path lokal terverifikasi. | `isRemoteEnabled = true` (risiko SSRF) atau pengiriman PII lewat `mode: 'no-cors'` ke endpoint Google Apps Script tanpa autentikasi. |
| **Manajemen Rahasia (Secret Hygiene)** | Rahasia disimpan di Environment Variables server / Secret Manager. | Menyimpan file `client_secret*.json` atau `Refresh Token.txt` di folder kerja yang tersinkronisasi cloud/Git. |
| **Audit Trail & Retensi** | Tabel `audit_logs` (*append-only*) mencatat siapa melihat/mengekspor/mengubah/menghapus hasil siapa beserta timestamp & IP. Kebijakan retensi otomatis (mis. data tamu anonim kedaluwarsa 90 hari). | Menghapus atau mengubah log audit secara manual. |

---

## 5. Rencana Respons Insiden (Kepatuhan Pasal 46 UU PDP)
1. **Deteksi & Isolasi (< 1 jam):** Cabut kredensial/token terkompromi, kunci endpoint terdampak, amankan log forensik.
2. **Penilaian Dampak (< 24 jam):** Identifikasi kategori data (apakah termasuk Data Anak/Spesifik), jumlah subjek terdampak, dan akar penyebab.
3. **Notifikasi Resmi ($\le 3 \times 24$ jam):** Kirim pemberitahuan tertulis kepada subjek data terdampak (dan orang tua/wali bila melibatkan anak) serta lembaga pengawas PDP memuat: data yang terungkap, waktu/cara terjadinya, dan langkah mitigasi.
