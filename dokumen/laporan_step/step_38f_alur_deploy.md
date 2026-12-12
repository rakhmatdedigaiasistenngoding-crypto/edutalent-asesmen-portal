# LAPORAN PENGEMBANGAN: STEP-38F
## JUDUL: Deployment Workflow Standardization

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:** Root Directory (`deploy.sh`, `deploy.ps1`)

### Prosedur Deploy Baku:
1.  **Maintenance:** Mengaktifkan `php artisan down` untuk melindungi integritas data saat migrasi.
2.  **VCS:** Melakukan `git pull` untuk menyinkronkan kode produksi.
3.  **Dependencies:** Menjalankan `composer install` dengan flag `--optimize-autoloader` untuk kecepatan *class loading*.
4.  **Database:** Migrasi otomatis dengan flag `--force` (wajib di produksi).
5.  **Optimization:** Re-cache seluruh konfigurasi, rute, dan view.
6.  **Online:** Mengaktifkan kembali aplikasi dengan `php artisan up`.

### Tujuan:
Mencegah terjadinya *race condition* saat database berubah, meminimalkan *downtime*, dan memastikan performa aplikasi tetap maksimal setelah setiap update.

### Cara Penggunaan:
- Di Linux: `./deploy.sh`
- Di Windows: `.\deploy.ps1`
