# 07. Arsitektur Skala Masif, Konkurensi Tinggi & Ketahanan Operasional

Dokumen ini melengkapi basis pengetahuan teknis untuk memastikan platform mampu beroperasi secara stabil ketika digunakan secara serentak oleh ratusan hingga ribuan peserta di **sekolah, kampus, rekrutmen perusahaan, maupun instansi pemerintah** di seluruh Indonesia.

---

## 1. Jebakan NAT Wi-Fi Sekolah/Kampus/Kantor pada Rate Limiting

- **Masalah Nyata di Lapangan:** Satu sekolah atau lab komputer berisi 40–300 siswa umumnya mengakses internet melalui **1 alamat IP publik yang sama (NAT)**.
- **Bug di Kode Saat Ini:** Route `POST /assessment/run` menggunakan `throttle:10,1` berbasis IP murni ([routes/web.php](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/EdtuTalent%20SMK%20Budi%20Karya%20Natar/EduTalent/routes/web.php#L37)). Dalam skenario ujian/asesmen serentak di satu kelas, siswa ke-11 hingga ke-40 akan langsung diblokir oleh error **`HTTP 429 Too Many Requests`**.
- **Solusi Arsitektur Wajib:**
  - Gunakan *composite rate-limiter key* berbasis `user_id` atau `session_id` / `participant_token` (mis. maks 10 submit/menit per sesi peserta), ditambah batas burst IP yang jauh lebih longgar (atau berbasis kapasitas tenant/ruangan) untuk mencegah DDoS tanpa memblokir siswa satu sekolah.

---

## 2. *Zero-Blocking Result Page*: Pisahkan AI Generatif dari *Critical Path*

- **Masalah Konkurensi Puncak (*Thundering Herd*):** Jika 3.000 peserta menekan tombol "Selesai" dalam rentang 5 menit, memanggil API LLM eksternal (Gemini) secara sinkron di dalam HTTP request (`AssessmentController::show()`) akan mengakibatkan:
  1. PHP-FPM / web worker tersumbat menunggu respons HTTP eksternal (latency 3–15 detik per user).
  2. Kuota *Rate Limit* (RPM/TPM) Gemini API langsung habis (`429`), menyebabkan halaman hasil lambat atau gagal.
- **Arsitektur Wajib (`Instant Deterministic + Async AI Enrichment`):**
  1. **Jalur Instan (< 150 ms):** Hitung skor SPK + hasilkan **Deterministic Grounded Narrative Engine** (template dinamis berbasis faktor dominan & XAI aktual) langsung saat submit sehingga halaman hasil terbuka seketika tanpa menunggu LLM.
  2. **Jalur Asinkron (Laravel Queue + Circuit Breaker):** Antrekan pekerjaan pengayaan narasi AI ke `jobs` queue dengan batas *concurrency*, retry backoff, dan *circuit breaker* (jika API eksternal down, tetap tampilkan narasi deterministik bermutu tinggi secara mulus).

---

## 3. Ketahanan Koneksi & *Offline-Resilient Progressive Autosave*

- Banyak siswa SMK/SMA di daerah mengakses menggunakan ponsel *entry-level* atau jaringan seluler yang tidak stabil selama pengerjaan 176 soal (durasi 15–25 menit).
- **Kewajiban Teknis UI Kuis:**
  1. **Local Persistence:** Setiap klik jawaban langsung disimpan ke `localStorage` (terkunci dengan `attempt_token` & `session_id`) sehingga *refresh* browser atau sinyal putus tidak menghapus jawaban.
  2. **Debounced Server Checkpoint:** Kirim *batch checkpoint* ke server setiap 10–15 soal atau setiap 30 detik.
  3. **Idempotent Submission:** Gunakan `idempotency_key` pada tombol submit agar ketukan ganda (*double-tap*) di layar HP tidak menciptakan hasil asesmen duplikat di database.

---

## 4. Infrastruktur Database, Indexing & Ekspor Massal

1. **Migrasi Mesin Database untuk Produksi:** SQLite sangat baik untuk pengembangan lokal dan unit test (`:memory:`), tetapi **tidak boleh dipakai pada produksi dengan penulisan serentak masif** karena risiko `SQLSTATE[HY000]: database is locked`. Gunakan **MySQL 8.0+ / MariaDB 10.6+ / PostgreSQL**.
2. **Indeks Komposit Wajib:** Seluruh query tabel besar wajib memakai indeks komposit `tenant_id` (`(tenant_id, created_at)`, `(tenant_id, identity_id)`, `(tenant_id, session_id)`).
3. **Ekspor Rekap Massal Asinkron:** Ekspor PDF/Excel ratusan hingga ribuan peserta pada dashboard Guru BK/HR/ASN wajib dijalankan lewat **Laravel Job Batching + progress bar**, bukan eksekusi sinkron yang memicu *504 Gateway Timeout*.
