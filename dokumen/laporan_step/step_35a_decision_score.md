# LAPORAN PENGEMBANGAN: STEP-35A
## JUDUL: Skor Keputusan Terpadu (Decision Score)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:** `app/Services/DecisionService.php`, `app/Http/Controllers/AssessmentController.php`

---

### DESKRIPSI PENGERJAAN
Pada step ini, sistem naik ke level "Decision Support" dengan tidak hanya menampilkan skor kecocokan mentah dari engine, tapi juga mempertimbangkan faktor stabilitas karakter user di masa lalu untuk menghasilkan skor yang lebih "siap ambil keputusan".

---

### RINCIAN IMPLEMENTASI

#### [35A.1] DecisionService
- **Apa yang dikerjakan:** Membuat `App\Services\DecisionService.php`.
- **Logika:** Mengimplementasikan method `calculateDecisionScore($recommendation, $stability)`.
- **Formula:** `(Engine Match Score * 0.7) + (Stability Score * 0.3)`.
- **Filosofi:** 
    - 70% Bobot: Kecocokan teknis (Engine).
    - 30% Bobot: Kepastian karakter (Stability).
    - Hasil tinggi berarti user tidak hanya "cocok secara data", tapi juga "stabil secara karakter" untuk profesi tersebut.

#### [35A.2] Integrasi Controller & UI
- **Injeksi:** `DecisionService` diinjeksi ke `AssessmentController@show`.
- **Sinkronisasi Data:** Menggunakan hasil dari `PersonalProfileService::calculateStability` untuk memberi input ke formula keputusan.
- **UI Element:** Menambahkan widget **"Decision Readiness"** di dashboard hasil untuk menunjukkan seberapa matang rekomendasi tersebut bagi user.

---

### ALASAN & TUJUAN
- **Alasan:** Skor dari engine mungkin tinggi di tes pertama, tapi jika di tes kedua jawaban user berubah drastis (stabilitas rendah), maka skor engine tersebut belum "decision-ready".
- **Tujuan:** Memberikan keyakinan tambahan kepada user. Jika Decision Score tinggi, artinya sistem sangat yakin dengan rekomendasi tersebut berdasarkan histori data user.

---

### AUDIT & VALIDASI
- **Stability Sensitivity:** 
    - Engine 80% + Stability 90% = **83% Decision Score**.
    - Engine 80% + Stability 30% = **65% Decision Score**.
- **Indikator Keberhasilan:** Skor terbukti berubah dinamis mengikuti kestabilan pola jawaban user di masa lalu.
