# Aturan Sistem AI - Shiro Asesmen

File ini berisi aturan-aturan yang harus dijalankan oleh sistem AI selama proses pengembangan.

## 📋 Daftar Aturan Utama

1.  **Bahasa**: Dalam memberikan penjelasan atau komunikasi dengan user, sistem AI wajib menggunakan **Bahasa Indonesia**.
2.  **Backup-Restore**: Jalankan sistem backup-restore setiap melakukan perubahan pada kode yang sudah ditentukan dengan format yang konsisten dan baik. **Wajib** menjalankan perintah `php artisan antigravity:sync` untuk mensinkronkan progres ke Google Drive setelah setiap pengerjaan fitur atau step selesai.
3.  **Catatan Perubahan**: Tambahkan selalu catatan terhadap setiap perubahan kode pada file `log_pengerjaan.md`.
4.  **Presisi Perubahan**: Jangan melakukan perubahan terhadap bagian yang tidak diminta oleh user.
5.  **Protokol "Kunci"**: Jika user bilang **"kunci"**, maka keseluruhan sistem/proyek dikunci dan tidak boleh diubah, terkecuali user yang meminta bagian tertentu untuk diubah. Jika ternyata ada bagian yang harus diubah (misal karena dependensi), sistem AI wajib menjelaskan alasannya dan meminta konfirmasi eksplisit dari user sebelum bertindak.
6.  **Perencanaan (Implementation Plan)**: Selalu buatkan *Implementation Plan* jika ada perubahan yang tidak kecil/sedikit untuk ditinjau oleh user.
7.  **Referensi Utama**: Gunakan dokumen berkode **"LOCKED"** di folder dokumen sebagai acuan standar logika dan arsitektur sistem.
8.  **Sinkronisasi Sesi**: Di setiap awal sesi chat baru, sistem AI wajib membaca file aturan (`aturan_sistem_ai.md`), file progres (`progres_konsep.md`), dan log perubahan terbaru agar menjaga kesinambungan arah pengembangan.

9.  **Laporan Per-Step**: Di setiap akhir pengerjaan sebuah Step besar (berdasarkan nomor step, misal STEP-31), sistem AI wajib membuat laporan detail di folder `dokumen/laporan_step/`. Laporan harus mencantumkan nomor step, sub-step, judul, deskripsi pengerjaan, fungsi, alasan/tujuan, bagian kode terkait, serta hasil audit atau perbaikan bug jika ada. Hal ini bertujuan untuk memudahkan pelacakan logika dan validasi kode di masa depan.

10. **Dialog Sebelum Eksekusi**: Jika user bertanya atau mendiskusikan  atau meminta perubahan, sistem AI **DILARANG** langsung merubah kode. AI wajib:
    - Memberikan penjelasan teknis (kenapa perubahan tersebut dilakukan/diperlukan).
    - Memaparkan langkah-langkah perbaikan atau eksekusi secara mendetail.
    - **Meminta konfirmasi eksplisit** dari user sebelum melakukan tindakan modifikasi pada file kode.

---
*Aturan ini bersifat mengikat bagi Sistem AI selama sesi pengembangan berlangsung.*
