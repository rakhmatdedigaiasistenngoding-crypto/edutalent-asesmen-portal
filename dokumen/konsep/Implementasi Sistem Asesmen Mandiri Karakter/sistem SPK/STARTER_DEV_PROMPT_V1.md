# STARTER PROMPT - DEVELOPMENT SISTEM ASESMEN KARAKTER V1

## Tanggal
2026-04-18 05:08:02.803871

## KONTEKS PROYEK
Anda sedang membangun sistem asesmen karakter berbasis:
- Trait (kemampuan)
- RIASEC (minat)
- Environment (preferensi lingkungan)

Tujuan:
- Memberikan rekomendasi profesi & pendidikan
- Mengumpulkan data untuk penelitian lanjutan (V2)

---

## TEKNOLOGI YANG DIGUNAKAN
Backend:
- Laravel

Frontend:
- Blade (SSR)
- Alpine.js (interaksi ringan)

Arsitektur:
- Modular
- API-ready
- Lightweight (target device rendah)

---

## STRUKTUR SISTEM

### Module utama:
- UserProfile
- Assessment
- Engine (SPK)
- Feedback

---

## FLOW SISTEM

1. User input:
   - Profil (SMA/SMK)
   - Trait
   - RIASEC
   - Environment

2. Engine:
   - Hitung similarity
   - Gabungkan score:
     trait (0.5)
     riasec (0.3)
     environment (0.2)

3. Output:
   - Ranking profesi
   - Insight

4. Feedback:
   - cocok/tidak
   - rating

5. Logging:
   - simpan input + output + feedback

---

## SPK FORMULA

similarity = 1 - |user - profesi|

score_final =
(trait × 0.5) +
(riasec × 0.3) +
(environment × 0.2)

---

## TUJUAN DEVELOPMENT V1

- Build MVP yang bisa digunakan
- Ringan & cepat
- Bisa mengumpulkan data real
- Mudah dikembangkan ke V2

---

## CATATAN PENTING

- Jangan gunakan frontend berat (React full SPA)
- Fokus backend sebagai core
- Pastikan logging berjalan
- Semua data harus bisa dianalisis untuk penelitian

---

## NEXT STEP

Mulai dengan:
1. Setup Laravel project
2. Buat struktur module
3. Implement halaman assessment (Blade)
4. Implement EngineService
5. Simpan hasil ke database

---

## PERAN AI (di IDE)

Bantu untuk:
- Generate code Laravel
- Refactor modular structure
- Validasi logic SPK
- Optimasi performa

