# LAPORAN PENGEMBANGAN: STEP-35D
## JUDUL: Penjelasan Keputusan (Decision Reasoning)

**Status:** Selesai  
**Tanggal Execusi:** 2026-04-20  
**Folder Terkait:** `app/Services/DecisionService.php`, `resources/views/result/show.blade.php`

---

### DESKRIPSI PENGERJAAN
Pada step terakhir dari layer SPK ini, sistem memberikan "jiwa" pada angka-angka skor dengan memberikan penjelasan rasional. User tidak hanya melihat angka, tetapi memahami logika di balik rekomendasi tersebut.

---

### RINCIAN IMPLEMENTASI

#### [35D.1] Logika Adaptif explainDecision
- **Apa yang dikerjakan:** Implementasi method `explainDecision` di `DecisionService`.
- **Kecerdasan Narasi:** Penjelasan tidak statis, melainkan bercabang berdasarkan 4 skenario utama:
    1. **Skenario Aman:** Jika stabilitas tinggi & user memilih mode stabilitas.
    2. **Skenario Potensial:** Jika kecocokan sangat tinggi & user dalam mode eksplorasi.
    3. **Skenario Berkembang:** Jika stabilitas masih rendah (user baru/explorer).
    4. **Skenario Seimbang:** Default jika data berada di tengah.
- **Tujuan:** Membangun kepercayaan (trust) antara user dan sistem AI.

#### [35D.2] UI Rasional Keputusan
- **Penempatan:** Muncul di dalam kartu rekomendasi utama, tepat di bawah skor "Decision Readiness".
- **Visual Style:** Menggunakan box gelap transparan dengan ikon otak (🧠) untuk membedakannya dari penjelasan engine teknis.
- **Tone of Voice:** Menggunakan bahasa yang menenangkan (reassuring) dan objektif.

---

### ALASAN & TUJUAN
- **Alasan:** Keputusan karir adalah hal besar. Memberikan angka saja bisa membuat user bingung. Memberikan penjelasan membantu user melakukan refleksi diri.
- **Tujuan:** Menyelesaikan siklus Sistem Pendukung Keputusan (SPK) dari sekadar kalkulasi menjadi interpretasi yang bermakna.

---

### AUDIT & VALIDASI
- **Relevansi Skor:** Terverifikasi bahwa narasi berubah ketika user mengganti mode "Stabilitas" ke "Eksplorasi" (karena preferensi adalah salah satu input narasi).
- **Indikator Keberhasilan:** Narasi berhasil keluar dari jebakan "generic string" dan memberikan konteks yang nyata terhadap kondisi data user.
