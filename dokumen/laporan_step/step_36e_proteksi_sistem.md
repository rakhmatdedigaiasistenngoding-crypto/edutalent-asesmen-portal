# LAPORAN PENGEMBANGAN: STEP-36E
## JUDUL: Proteksi Sistem (Security Hardening)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:** `routes/web.php`

---

### DESKRIPSI PENGERJAAN
Menambahkan lapisan keamanan pada endpoint yang memiliki dampak besar terhadap integritas data (Identity Linking) dan performa server (Assessment Submission) menggunakan mekanisme throttling.

---

### RINCIAN IMPLEMENTASI

#### [36E.1] Throttling Assessment Submission
- **Route:** `POST /assessment/run`
- **Limit:** 10 request per 1 menit.
- **Alasan:** Proses pengerjaan asesmen melibatkan perhitungan engine yang cukup berat. Batasan ini mencegah bot/user nakal membebani CPU server.

#### [36E.2] Throttling Identity Linking
- **Route:** 
  - `POST /identity/link`
  - `POST /api/link-token`
  - `POST /api/link-session`
- **Limit:** 10 request per 1 menit.
- **Alasan:** Penautan identitas menggunakan token/session. Tanpa throttling, penyerang bisa mencoba melakukan brute force untuk menebak token dan mencuri identitas user lain.

---

### CARA VERIFIKASI (Testing)
1. Gunakan alat seperti Postman atau cURL.
2. Lakukan request ke endpoint `/assessment/run` sebanyak 11 kali dalam waktu kurang dari satu menit.
3. Pastikan pada request ke-11, server mengembalikan status **429 Too Many Requests**.

---

### AUDIT & VALIDASI
- **Middleware:** Menggunakan built-in middleware Laravel `throttle` yang efisien dan andal.
- **UX Impact:** Batasan 10x/menit tidak akan mengganggu user normal, karena proses pengisian asesmen biasanya memakan waktu lebih dari 1 menit.
