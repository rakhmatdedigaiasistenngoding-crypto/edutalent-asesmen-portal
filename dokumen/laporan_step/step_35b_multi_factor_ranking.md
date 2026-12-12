# LAPORAN PENGEMBANGAN: STEP-35B
## JUDUL: Ranking dengan Multi Faktor (Decision Re-Sorting)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:** `app/Http/Controllers/AssessmentController.php`, `resources/views/result/show.blade.php`

---

### DESKRIPSI PENGERJAAN
Pada step ini, sistem mengubah cara menentukan peringkat profesi. Peringkat tidak lagi hanya ditentukan oleh skor kecocokan teknis (Engine Match), tetapi diurutkan ulang berdasarkan **Decision Score** (70% Match + 30% Stability).

---

### RINCIAN IMPLEMENTASI

#### [35B.1] Perhitungan Skor Masal
- **Apa yang dikerjakan:** Di `AssessmentController`, sistem kini melakukan loop pada seluruh item dalam `result_top_n`.
- **Eksekusi:** Memanggil `DecisionService::calculateDecisionScore` untuk setiap profesi alternatif.
- **Tujuan:** Mendapatkan bobot "kesiapan keputusan" untuk setiap pilihan karir yang tersedia.

#### [35B.2] Re-Sorting Logic
- **Algoritma:** Menggunakan `usort` dengan pembanding `decision_score`.
- **Efek:** Jika profesi peringkat #2 memiliki stabilitas yang jauh lebih tinggi daripada profesi #1, maka profesi #2 bisa naik menjadi peringkat #1 yang baru.
- **Konsistensi:** Seluruh data pendukung (Career Path, Skill Gap, dll) langsung disesuaikan dengan urutan baru ini.

#### [35B.3] Visualisasi Perbandingan
- **UI Update:** Menampilkan badge **"Decision Score"** di samping **"Match Score"** pada setiap item profesi (Utama maupun Alternatif).
- **Transparansi:** User dapat melihat alasan kenapa suatu profesi berada di peringkat atas (karena kombinasi kecocokan dan kemantapan karakter).

---

### ALASAN & TUJUAN
- **Alasan:** Rekomendasi yang paling "cocok secara data" belum tentu yang paling "bijak" untuk dipilih jika pola karakter user pada area tersebut masih sangat fluktuatif.
- **Tujuan:** Memberikan rekomendasi yang lebih cerdas dan berorientasi jangka panjang, bukan hanya sekadar kemiripan statistik sesaat.

---

### AUDIT & VALIDASI
- **Urutan Dinamis:** Terverifikasi bahwa urutan profesi dapat berubah jika terdapat variasi stabilitas pada dimensi terkait.
- **Sinkronisasi View:** Property `result->result_top_n` diperbarui sebelum dikirim ke view untuk memastikan konsistensi tampilan peringkat #1, #2, dst.
