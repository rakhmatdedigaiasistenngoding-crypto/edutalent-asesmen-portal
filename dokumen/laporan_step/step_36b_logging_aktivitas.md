# LAPORAN PENGEMBANGAN: STEP-36B
## JUDUL: Logging Aktivitas (Observability)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:**  
- `app/Http/Controllers/AssessmentController.php`
- `app/Services/IdentityLinkingService.php`

---

### DESKRIPSI PENGERJAAN
Logging aktivitas sangat penting untuk memantau perilaku pengguna, mendeteksi anomali, dan melakukan audit jika terjadi masalah pada data. Pada step ini, kita menambahkan 3 titik logging utama.

---

### RINCIAN IMPLEMENTASI

#### [36B.1] Event: Assessment Created
- **Lokasi:** `AssessmentController@run` (setelah `$resultService->save()`).
- **Data yang Dicatat:** `result_id`, `user_id`, `identity_id`, `mode`, `execution_time_ms`.
- **Tujuan:** Mengetahui volume asesmen yang masuk dan performa engine secara real-time.

#### [36B.2] Event: Recommendation Accessed
- **Lokasi:** `AssessmentController@show` (sebelum `view()`).
- **Data yang Dicatat:** `result_id`, `user_id`, `session_id`, `preference`.
- **Tujuan:** Melacak seberapa sering hasil dibuka dan preferensi mana yang paling banyak digunakan user (Stabilitas vs Eksplorasi).
- **Catatan:** Log ini diletakkan di luar blok Cache agar setiap akses tetap tercatat meski datanya diambil dari cache.

#### [36B.3] Event: Identity Linked
- **Lokasi:** `IdentityLinkingService@performLink`.
- **Data yang Dicatat:** `source_identity_id`, `target_identity_id`, `user_id`.
- **Tujuan:** Audit keamanan untuk memantau proses migrasi data dari tamu (anonymous) ke akun personal (user).

---

### CARA VERIFIKASI (Testing)
1. Buka file `storage/logs/laravel.log`.
2. Lakukan pengerjaan asesmen baru → Cek log `assessment_created`.
3. Buka halaman hasil asesmen → Cek log `recommendation_accessed`.
4. Lakukan penautan identitas (linking) → Cek log `identity_linked`.

---

### AUDIT & VALIDASI
- **Struktur Data:** Menggunakan array asosiatif agar mudah di-parse oleh log aggregator (seperti ELK Stack atau CloudWatch).
- **Performa:** Penggunaan `Log::info` bersifat non-blocking (jika menggunakan driver yang tepat) dan minimal dampaknya terhadap latensi.
