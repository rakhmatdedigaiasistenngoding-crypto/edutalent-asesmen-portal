# LOG - SPK v1 Enhanced

## Tanggal
2026-04-18 03:31:12

## Update
- Upgrade dari WSM basic ke WSM Enhanced
- Menggunakan similarity function
- Menambahkan threshold evaluasi

## Formula
score = sum(w_i * (1 - |u_i - p_i|)) / sum(w_i)

## Catatan
- Lebih akurat dibanding versi sebelumnya
- Tetap ringan untuk MVP
