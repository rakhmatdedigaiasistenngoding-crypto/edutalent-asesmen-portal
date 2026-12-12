---
name: asesmen-zero-token-ops
description: Panduan dan eksekutor operasi audit statis/deterministik lokal tanpa token AI menggunakan python ai_asesmen/tools/asesmen_cli.py (audit soal, profesi, database SQLite, keamanan/privasi, KB, dan kebersihan repo).
---

# Zero-Token Deterministic Operations (`asesmen-zero-token-ops`)

Skill ini memastikan seluruh pemeriksaan statis, validasi data bank soal/profesi, inspeksi read-only SQLite, serta pemindaian celah keamanan berjalan secara deterministik lokal (`0% AI / 0 Token`) melalui [`ai_asesmen/tools/asesmen_cli.py`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/tools/asesmen_cli.py).

## Katalog Perintah CLI (`python ai_asesmen/tools/asesmen_cli.py <command>`)

| Perintah | Fungsi Deterministik (Read-Only / 0 Token) |
| :--- | :--- |
| `help` | Menampilkan seluruh perintah dan contoh pemakaian CLI |
| `audit-soal [path]` | Memvalidasi struktur, kuota modul, keseimbangan item positif/reflektif, duplikasi teks, dan keselarasan mapping `QuestionSeeder` & `ScoringService` |
| `audit-profesi` | Membandingkan konsistensi jumlah/domain profesi antara SQLite, `ProfessionSeeder`, dan `mini_EduTalent.html` serta memeriksa rentang & distribusi vektor |
| `audit-db` | Inspeksi read-only `database.sqlite`: jumlah baris, deteksi `input_environment = [0,0,0,0,0,0]`, kolom `input_work_values`, tabel `users`, dan parameter IRT |
| `audit-security` | Memindai kebocoran file kredensial, route mutasi publik (`/seed-*`, `/migrate-*`, `/debug-*`), jebakan NAT Wi-Fi `throttle:10,1`, `withoutVerifying()`, `env()` di luar `config/`, Closure routes, IDOR, AI Privacy Firewall, & risiko casing path Linux |
| `audit-php` | Menjalankan `php -l` pada seluruh file PHP aplikasi (auto-detect PHP >= 8.3 Herd) |
| `audit-logic` | Memindai bug logika & *scale/key mismatch* pada Services & Controllers (`ExplanationService`, `DecisionService`, `InsightService`, `ScenarioService`, `AdminDashboardController`, `CareerPathService`) |
| `audit-test` | Menjalankan PHPUnit *in-memory* (`php artisan test --no-ansi`) menggunakan PHP >= 8.3 |
| `audit-kb` | Memvalidasi struktur `kb_master.json` v1.1, kelengkapan sitasi, anti-duplikasi kode aturan, dan keberadaan 7 dokumen Markdown KB |
| `audit-bersih` | Memeriksa file sampah/skrip sementara (`scratch_*.php`, `test_gemini.php`, `script.py`, `.bak` liar) di luar `ai_asesmen/` |
| `audit-all` | Menjalankan seluruh audit statis (termasuk `audit-php` & `audit-logic`) dan mencetak rekap status (`PASS` / `WARNING` / `BLOCKER`) |
| `gen-qa-report [modul]` | Menghasilkan laporan visual HTML ber-stempel waktu dengan Floating Switcher dan anti-overwrite di `docs/testing/reports/` |

## Aturan *Continuous Static-Task Mapping*
Setiap kali ditemukan kebutuhan pengecekan berulang ($\ge 2$ kali) selama pengembangan, tambahkan sub-perintah baru ke `asesmen_cli.py` (wajib **READ-ONLY**, tanpa pernah mencetak isi kredensial rahasia) dan daftarkan di tabel ini.
