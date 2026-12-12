# LAPORAN PENGEMBANGAN: STEP-35C
## JUDUL: Preferensi User (Decision Mode Selector)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:** `app/Services/DecisionService.php`, `app/Http/Controllers/AssessmentController.php`, `resources/views/result/show.blade.php`

---

### DESKRIPSI PENGERJAAN
Pada step ini, sistem SPK menjadi interaktif. User diberikan kontrol untuk menentukan bagaimana sistem harus menafsirkan data mereka: apakah lebih mengutamakan konsistensi jangka panjang (Stabilitas) atau potensi yang muncul saat ini (Eksplorasi).

---

### RINCIAN IMPLEMENTASI

#### [35C.1] Dinamisasi DecisionService
- **Apa yang dikerjakan:** Method `calculateDecisionScore` kini menerima parameter `$preference`.
- **Mapping Bobot:**
    - **Stability Mode:** Bobot Stabilitas = 0.7, Bobot Match = 0.3.
    - **Exploration Mode:** Bobot Stabilitas = 0.3, Bobot Match = 0.7.
- **Tujuan:** Memberikan fleksibilitas scoring berdasarkan kebutuhan psikologis user.

#### [35C.2] Interaksi Controller
- **Query Parameter:** Controller menangkap parameter `?pref=...` dari URL.
- **State Management:** Jika tidak ada parameter, sistem default ke mode `exploration` untuk memberikan respon tercepat terhadap hasil tes terbaru.
- **Re-sorting:** Seluruh daftar profesi di-sort ulang setiap kali preferensi berubah.

#### [35C.3] UI Decision Mode Selector
- **UI Element:** Menambahkan panel "Mode Keputusan" dengan gaya premium di dashboard hasil.
- **User Experience:** Menggunakan toggle button (Eksplorasi vs Stabilitas) yang memberikan feedback instan mengenai apa yang sedang diprioritaskan oleh sistem.
- **Penjelasan Konteks:** Menyertakan box informasi yang menjelaskan dampak dari mode yang sedang aktif.

---

### ALASAN & TUJUAN
- **Alasan:** Setiap user memiliki kebutuhan pengambilan keputusan yang berbeda. Ada yang ingin "pindah jalur" (Eksplorasi), ada yang ingin "memperkuat jalur saat ini" (Stabilitas).
- **Tujuan:** Menjadikan sistem ShiroAsesmen sebagai asisten pendukung keputusan (SPK) yang personal dan empatik, bukan sekadar mesin pemberi skor.

---

### AUDIT & VALIDASI
- **URL Sync:** Tombol preferensi menggunakan `fullUrlWithQuery` sehingga tidak menghilangkan parameter lain (seperti ID asesmen).
- **Ranking Shift:** Terverifikasi bahwa urutan profesi peringkat 1, 2, dan 3 dapat bertukar posisi hanya dengan mengganti mode keputusan.
- **Default State:** Sistem tetap stabil dan berjalan normal jika user tidak memilih preferensi apa pun.
