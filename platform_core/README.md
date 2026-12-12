# `platform_core/` — Canonical Single Core Platform (SSoT + Engine v11 + Multi-Edition)

Direktori proyek inti yang terpisah rapi dari lapisan tata kelola AI (`.agents/`, `ai_asesmen/`, `docs/`), mengikuti disiplin arsitektur **SIMRS**.

## Struktur Direktori
- `ssot/`: **Single Source of Truth v11** (kamus 23 dimensi & polaritas seragam, 176 butir soal psikometrik terverifikasi, 120 profesi netral lintas 12 domain, serta katalog jalur Kurikulum Merdeka SMA Fase F & Spektrum SMK 244/M/2024).
- `engine/`: **SPK Engine v11** (*Continuous Symmetric Fit + Weighted Cosine Similarity + Formal Weighted SAW + Null Renormalization + Careless Responding Detector*) dalam JavaScript (`spk_engine_v11.js`) dan Python (`spk_engine_v11.py`) dengan paritas matematis `< 1e-6`.
- `lite/`: **Edisi Lite Single-File Builder** (`build_lite.py`, `profiles/`, `assets/`, `template/`).
- `dist/`: Luaran HTML statis *Zero-CDN* siap deploy ke GitHub Pages + `build_manifest.json`.
- `tests/`: Suite pengujian deterministik SSoT, paritas matematis JS vs Python, dan *smoke test* end-to-end HTML Lite.
- *(Tahap Berikutnya)* `app_laravel/`: **Edisi Standard** (Multi-Tenant DB + RBAC + UU PDP) & **Edisi Enterprise** (*Intimate Grounded AI + RAG Chatbot*).
