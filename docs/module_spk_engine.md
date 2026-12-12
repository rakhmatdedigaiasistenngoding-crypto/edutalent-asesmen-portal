# Dokumentasi Modul: SPK Engine v11.1 (`docs/module_spk_engine.md`)

**Lokasi Modul:** [`platform_core/engine/spk_engine_v11.js`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/engine/spk_engine_v11.js) & [`spk_engine_v11.py`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/engine/spk_engine_v11.py)

---

## 1. Perbaikan Matematis `v11.0` $\rightarrow$ `v11.1` (Temuan Empiris Audit & Kasus RDG)

1. **Centered Cosine / Pearson Shape + Calibrated Proximity (`[ERR-AMK-014]`):**
   - Pada `v11.0`, profil datar (`All-3`) tetap mencetak `83.39%` karena *raw cosine* pada nilai positif selalu $\approx 0.90$.
   - Pada `v11.1`, `riasec` (`42%`) dan `trait` (`28%`) memakai:
     - $\text{prox} = \text{clamp}_{[0,1]}(1 - 1.35 \cdot \sqrt{\sum w'_i (u_i - t_i)^2})$
     - $\text{shape} = 0.35$ bila $\sigma_u < 0.04$ (profil datar), jika tidak $(r_{\text{Pearson}}(u, t) + 1)/2$.
     - Skor grup = $0.55 \cdot \text{prox} + 0.45 \cdot \text{shape}$.
   - `environment` (`15%`) memakai $\text{clamp}_{[0,1]}(1 - 1.25 \cdot \text{RMSE}_w)$; `work_values` (`15%`) memakai Formal SAW terkalibrasi $\text{clamp}_{[0,1]}(1 - 1.15 \sum w'_i |u_i - t_i|)$.
2. **Interleaved Question Sequencing (`[ERR-AMK-015]`):**
   - `selectQuestionsForMode` menyusun butir secara round-robin antar-dimensi serta selang-seling Positif–Reflektif sehingga **0 pasangan berturut-turut** memiliki `dimension_key` yang sama.
3. **Unbiased `recommendSmaVsSmk` (`[ERR-AMK-016]`):**
   - Mengganti bobot tetap `0.30 * Realistic` dengan kombinasi rasio skor klaster terkuat (`50%`), skor terukur `acad_vokasi_praktik` (`35%`), dan keseimbangan konteks `15%`.
4. **Filter Kekuatan Sejati di `top_strengths` (`[ERR-AMK-016]`):**
   - Mengutamakan dimensi dengan `user >= 0.60 && target >= 0.60` alih-alih mengangkat dimensi netral `50% == 50%`.

---

## 2. Catatan Bedah Kasus Nyata: `Hasil_Asesmen_RDG.json` (Mode Trial v11.0)
- **Fakta dari JSON:** Responden `RDG` mengisi Mode Trial `23` soal (`validity: VALID`, `avg: 6 detik`, `IRV: 0.93`). Skor vektor utama: `Social=100%`, `Realistic=75%`, `Conscientiousness=75%`, `env_teknis=100%`, `Kreativitas=100%`, `Otonomi=100%`, `Kontribusi Sosial=100%`, namun **`openness = 0%`** (karena diuji 1 butir Reflektif `#8`) dan **`agreeableness = 25%`** (1 butir `#38`).
- **Mengapa Hasil v11.0 Terasa Aneh:**
  1. `Guru Pendidikan Jasmani` (`#1, 77.79%`) memperoleh `riasec.cosine = 97.77%` dan `trait.cosine = 88.3%` meskipun `trait.prox` cuma `51.16%` (inflasi *raw cosine*).
  2. `top_strengths` menempatkan `Artistic (50% vs 50% -> fit 100%)` di posisi #1 mengalahkan `Social (100% vs 95%)`.
  3. Kerapuhan 1 butir/dimensi menjatuhkan `openness = 0%` walau `kreativitas = 100%`, lalu formula `SMA vs SMK` yang bias ke `Realistic` menarik condong `SMK 59%` dengan Top-1 `Perhotelan`.
- Seluruh 3 anomali tersebut teratasi langsung oleh **Engine `v11.1` + SSoT `v12`**.
