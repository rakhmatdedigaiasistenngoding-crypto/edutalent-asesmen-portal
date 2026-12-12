---
name: asesmen-safe-release
description: Checklist pengamanan pra-rilis (secret scan, Laravel config/route cache, kompatibilitas filesystem Linux case-sensitive, verifikasi tes, dan kebersihan repositori) sebelum push atau deploy ke produksi.
---

# Safe Release & Production Hardening (`asesmen-safe-release`)

Skill ini wajib dijalankan sebelum melakukan `git push`, pembuatan *Merge/Pull Request*, atau deployment ke server produksi (Railway / VPS Linux / Hostinger).

## Checklist Wajib Pra-Rilis (0% Kompromi)

1. **Zero-Token Audit & Test Suite:**
   - Jalankan `python ai_asesmen/tools/asesmen_cli.py audit-all` → Pastikan **0 `BLOCKER`**.
   - Jalankan `php artisan test` → Pastikan **100% PASS** (termasuk tes `EngineService`, `ScoringService`, keamanan IDOR, dan AI Privacy Firewall).
2. **Secret & Credential Hygiene:**
   - Pastikan `.env`, `*.sqlite` (jika berisi data uji sensitif), `client_secret*.json`, dan `*refresh*token*` **TIDAK** terlacak Git (`git ls-files`) dan tercakup `.gitignore`.
3. **Kesiapan Produksi Linux & Laravel Cache:**
   - Simulasikan `php artisan config:cache` dan `php artisan route:cache` lalu bersihkan kembali bila di lokal (`config:clear`, `route:clear`). Jika `route:cache` gagal → masih ada Closure route di `routes/web.php` yang harus dipindah ke Controller.
   - Pastikan **tidak ada** `env()` di luar folder `config/` dan semua path file aset/JSON data menggunakan huruf besar-kecil (*casing*) yang persis sama dengan nama folder/file di disk.
4. **Keamanan Endpoint & Konfigurasi Produksi:**
   - `APP_ENV=production`, `APP_DEBUG=false`.
   - Tidak ada route publik `/seed-questions`, `/migrate-database`, atau `/debug-*`.
   - Tidak ada `->withoutVerifying()` pada HTTP client.
5. **Sinkronisasi Dokumentasi:**
   - Catat versi rilis, daftar perubahan, dan verifikasi di `docs/CHANGELOG.md` serta `docs/DB_MIGRATIONS.md` (bila ada DDL).
