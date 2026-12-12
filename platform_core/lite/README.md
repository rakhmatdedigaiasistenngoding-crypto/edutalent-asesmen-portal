# EduTalent Lite Single-File Builder

Generator deterministik untuk menghasilkan **1 file HTML statis (`Zero-CDN`, siap offline & GitHub Pages)** dari Master SSoT (`platform_core/ssot/`) + konfigurasi profil (`profiles/*.json`).

## Cara Membuat Versi Sekolah Baru atau Mode Polosan (< 1 Menit)

1. Salin [`PROFILE_TEMPLATE.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/PROFILE_TEMPLATE.json) menjadi misalnya `profiles/sman1_lampung.json`.
2. Letakkan logo sekolah/kampus di folder `platform_core/lite/assets/`.
3. Edit `profiles/sman1_lampung.json`:
   - `branding.campus.enabled`: `true`/`false` + `name`, `short_name`, `tagline`, `logo_path` (otomatis di-embed menjadi Base64 ke dalam HTML).
   - `branding.school.enabled`: `true`/`false` + `name`, `short_name`, `tagline`, `logo_path`.
   - `branding.developer`: identitas pengembang tetap terjaga di header/footer.
   - `school_majors`: daftar ID konsentrasi dari `ssot/pathways_sma_smk_v11.json` (kosongkan `[]` jika SMA umum atau ingin semua jurusan nasional aktif).
   - `integrations.gsheet_url`: isi URL Google Apps Script bila sekolah mengaktifkan pencatatan opsional, atau biarkan `null`.
4. Jalankan perintah build:
   ```powershell
   # Build satu profil spesifik:
   python platform_core/lite/build_lite.py --profile platform_core/lite/profiles/sman1_lampung.json

   # Atau build seluruh profil resmi sekaligus:
   python platform_core/lite/build_lite.py --all
   ```
5. Ambil hasilnya di `platform_core/dist/` dan salin langsung sebagai `index.html` di GitHub Pages (tanpa perlu server, PHP, atau database).
