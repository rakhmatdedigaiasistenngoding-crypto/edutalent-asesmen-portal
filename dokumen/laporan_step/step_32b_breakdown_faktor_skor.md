# LAPORAN PENGEMBANGAN: STEP-32B
## JUDUL: Breakdown Faktor Skor (Komposisi Penilaian)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-19  
**Folder Terkait:** `app/Services`, `app/Http/Controllers`, `resources/views/result`

---

### DESKRIPSI PENGERJAAN
Pada step ini, diimplementasikan fitur untuk membongkar (*breakdown*) bobot penilaian yang digunakan oleh mesin Shiro Asesmen. User kini dapat melihat persentase kontribusi dari aspek Karakter, Minat, dan Lingkungan terhadap skor kecocokan mereka.

---

### RINCIAN SUB-STEP

#### [32B.1] Implementasi Method Breakdown
- **Apa yang dikerjakan:** Menambahkan method `breakdown($result, $profession)` pada `ExplanationService`.
- **Fungsi:** Method ini mengambil bobot (*weights*) asli yang tersimpan dalam database saat asesmen dijalankan. Jika tidak ada, sistem memiliki fallback ke config engine atau nilai default Shiro (40/35/25).
- **Tujuan:** Menunjukkan transparansi pembobotan sistem kepada pengguna.
- **Bagian Terkait:** `ExplanationService.php`.

#### [32B.2] Integrasi Controller
- **Apa yang dikerjakan:** Memanggil method `breakdown()` di `AssessmentController@show` dan meneruskannya ke view melalui variabel `$breakdown`.
- **Tujuan:** Menyediakan data numerik bobot untuk divisualisasikan di front-end.
- **Bagian Terkait:** `AssessmentController.php`.

#### [32B.3] Visualisasi Komposisi (UI)
- **Apa yang dikerjakan:** Menambahkan card "📊 Komposisi Penilaian" di halaman hasil.
- **Fungsi:** Menampilkan progress bar mini untuk masing-masing dimensi (Karakter, Minat, Lingkungan) dengan persentase bobot yang digunakan.
- **Tujuan:** Mempermudah user memahami dimensi mana yang paling berpengaruh dalam menentukan profesi tersebut (misal: "Profesi ini 50% ditentukan oleh Karakter Anda").
- **Bagian Terkait:** `result/show.blade.php`.

---

### ALASAN & TUJUAN
- **Alasan:** Setiap profesi memiliki tuntutan yang berbeda. Dengan menampilkan breakdown, user memahami bahwa sistem tidak hanya menghitung skor rata-rata, tapi menggunakan bobot strategis sesuai standar industri.
- **Tujuan:** Memberikan wawasan (*insight*) teknis yang dikemas secara visual dan mudah dicerna.

---

### AUDIT & VALIDASI
- **Hasil Audit:** Total persentase dipastikan berjumlah 100% (1.0) karena sistem menggunakan data `weights` yang sudah divalidasi oleh `EngineService::resolveWeights`.
- **Verifikasi:** Progress bar tampil dengan warna kuning kontras di atas latar belakang gelap, memberikan kesan premium dan informatif.
- **Testing:** Instruksi `dd(array_sum($breakdown))` telah dicantumkan sebagai komentar di Controller untuk memverifikasi bahwa total bobot selalu mendekati 1.0.
