# LOG - SPK Model v1

## Tanggal
2026-04-18 03:03:01

## Aktivitas
- Membuat SPK Model v1
- Menggunakan metode weighted matching
- Menentukan threshold kecocokan

## Formula
score = sum(user_trait[i] * profession_trait[i]) / total_weight

## Output
- ranking profesi
- kategori kecocokan (high, medium, low)

## Catatan
- Model masih sederhana (MVP)
- Bisa dikembangkan ke multi-factor (RIASEC, environment)

## File Output
- SPK_Config_v1.json
