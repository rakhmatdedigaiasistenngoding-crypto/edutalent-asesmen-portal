# KONSEP: ARSITEKTUR PENJELASAN DINAMIS (AI-DRIVEN)

**Status:** Draft / Conceptual  
**Versi:** 1.0  
**Tanggal:** 2026-04-20

## 1. Filosofi Sistem
Sistem penjelasan pada Shiro Asesmen tidak boleh bersifat statis. Penjelasan harus:
- **Dihasilkan oleh AI (Generated):** Menggunakan logika mesin/AI untuk merangkai narasi berdasarkan data mentah.
- **Dapat Diperbaharui (Updatable):** Hasil yang sudah disimpan harus bisa di-generate ulang jika model AI atau logika mesin berkembang menjadi lebih baik.
- **Sensitivitas Tinggi:** Perbedaan skor yang kecil sekalipun (misal: 0.85 vs 0.82) harus tercermin dalam diksi atau penekanan kalimat penjelasan.

## 2. Mekanisme Penyimpanan & Update
1.  **Initial Generation:** Saat asesmen selesai, `ExplanationService` men-generate teks awal dan menyimpannya ke kolom `result_scores` atau tabel meta terkait.
2.  **Version Tracking:** Setiap hasil penjelasan memiliki tag versi logika/AI.
3.  **Refresher Trigger:** Sistem menyediakan mekanisme (trigger) untuk men-generate ulang penjelasan bagi data lama jika ditemukan "Logic Version" yang lebih baru.

## 3. Dinamika Kalimat (Sensitivitas Skor)
Logika penyusunan kalimat harus mempertimbangkan:
- **Margin Keunggulan:** Jika skor Top 1 jauh di atas Top 2, kalimat harus bernada "Sangat Unggul". Jika tipis, kalimat harus bernada "Kompetitif dengan Alternatif".
- **Kombinasi Faktor:** Penjelasan harus menggabungkan alasan dari Trait, RIASEC, dan Env secara variatif, bukan sekadar list statis.

---
*Dokumen ini merupakan landasan untuk pengembangan modul "Intelligence Layer" tahap lanjut.*
