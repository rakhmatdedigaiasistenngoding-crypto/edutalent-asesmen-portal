import json
import pathlib
import subprocess
import sys
import unittest

CORE_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CORE_DIR / "engine"))
import spk_engine_v11 as py_eng  # noqa: E402

SSOT_DIR = CORE_DIR / "ssot"
JS_ENGINE_PATH = CORE_DIR / "engine" / "spk_engine_v11.js"


def _make_persona_answers(qs, high_dims=None, low_dims=None, flat_val=None, base_ms=4200):
    high_dims = set(high_dims or [])
    low_dims = set(low_dims or [])
    ans = {}
    tim = {}
    for idx, q in enumerate(qs):
        dk = q["dimension_key"]
        pos = q["tipe"] != "Reflektif"
        if flat_val is not None:
            v = flat_val
        elif dk in high_dims:
            v = 5 if pos else 1
        elif dk in low_dims:
            v = 1 if pos else 5
        else:
            # Realistic moderate spread (around 3 or 4 positivized) to avoid synthetic zero-variance
            target_pos = 4 if (idx % 3 == 0) else 3
            v = target_pos if pos else (6 - target_pos)
        ans[q["id"]] = v
        tim[q["id"]] = base_ms
    return ans, tim


class TestSpkGoldenPersonas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dims = json.loads((SSOT_DIR / "dimensions_v12.json").read_text(encoding="utf-8"))
        cls.questions = json.loads((SSOT_DIR / "questions_v12.json").read_text(encoding="utf-8"))
        cls.professions = json.loads((SSOT_DIR / "professions_v12.json").read_text(encoding="utf-8"))
        cls.pathways = json.loads((SSOT_DIR / "pathways_national_v12.json").read_text(encoding="utf-8"))

    def _run(self, mode, pathway, high_dims=None, low_dims=None, flat_val=None, base_ms=4200):
        qs = py_eng.select_questions_for_mode(self.questions, mode, pathway)
        ans, tim = _make_persona_answers(qs, high_dims, low_dims, flat_val, base_ms)
        cfg = {"target_pathway_type": pathway, "school_majors": []}
        return py_eng.run_full_assessment(self.questions, ans, tim, self.professions, self.pathways, self.dims, cfg, mode)

    def test_1_all3_neutral_flat_penalized_and_flagged(self):
        res = self._run("standar", "smp_to_smasmk", flat_val=3, base_ms=4200)
        self.assertEqual(res["validity"]["status"], "RENDAH")
        self.assertLess(res["top_professions"][0]["score"], 65.0)

    def test_2_all5_yeasaying_flagged_rendah(self):
        res = self._run("standar", "smp_to_smasmk", flat_val=5, base_ms=4200)
        self.assertEqual(res["validity"]["status"], "RENDAH")
        self.assertIn("LONGSTRING", res["validity"]["flags"])
        self.assertIn("INCONSISTENT_PAIRING", res["validity"]["flags"])

    def test_3_speeding_detected(self):
        res = self._run("cepat", "smp_to_smasmk", high_dims={"realistic"}, base_ms=750)
        self.assertIn("SPEEDING", res["validity"]["flags"])

    def test_4_r_otomotif_tkr_prefers_smk_otomotif(self):
        res = self._run(
            "standar", "smp_to_smasmk",
            high_dims={"realistic", "conscientiousness", "env_teknis", "acad_vokasi_praktik", "acad_stem_komputasi"},
            low_dims={"artistic", "social", "env_outdoor", "acad_sosial_hukum", "acad_seni_bahasa"},
        )
        self.assertEqual(res["validity"]["status"], "VALID")
        self.assertGreaterEqual(res["jalur_pendidikan"]["smk_tendency_pct"], 58)
        top_smk_ids = [s["id"] for s in res["jalur_pendidikan"]["smk_national_ranked"][:3]]
        self.assertTrue(any(x.startswith("to_") or x.startswith("tm_") for x in top_smk_ids), top_smk_ids)

    def test_5_ce_akuntansi_recommends_smk_akl_and_akuntan(self):
        res = self._run(
            "standar", "smp_to_smasmk",
            high_dims={"conventional", "investigative", "conscientiousness", "stabilitas", "env_terstruktur", "env_formal", "acad_vokasi_praktik", "acad_ekonomi_bisnis"},
            low_dims={"realistic", "artistic", "extraversion", "env_outdoor", "acad_seni_bahasa"},
        )
        self.assertEqual(res["validity"]["status"], "VALID")
        self.assertGreaterEqual(res["jalur_pendidikan"]["smk_tendency_pct"], 55)
        top_profs = [p["name"] for p in res["top_professions"][:5]]
        self.assertTrue(any("Akuntan" in n or "Auditor" in n or "Keuangan" in n or "Analis" in n for n in top_profs), top_profs)
        top_smk_ids = [s["id"] for s in res["jalur_pendidikan"]["smk_national_ranked"][:3]]
        self.assertIn("akl", top_smk_ids)

    def test_6_is_dokter_prefers_sma_and_kedokteran(self):
        res = self._run(
            "standar", "sma_to_kuliah",
            high_dims={"investigative", "social", "conscientiousness", "agreeableness", "kontribusi_sosial", "env_kolaboratif", "acad_sains_hayati"},
            low_dims={"enterprising", "acad_vokasi_praktik"},
        )
        self.assertEqual(res["validity"]["status"], "VALID")
        self.assertGreaterEqual(res["jalur_pendidikan"]["sma_tendency_pct"], 55)
        top_profs = [p["name"] for p in res["top_professions"][:5]]
        self.assertTrue(any("Dokter" in n or "Medis" in n or "Apoteker" in n for n in top_profs), top_profs)
        top_prodi = [p["name"] for p in res["jalur_pendidikan"]["prodi_snbp_ranked"][:4]]
        self.assertTrue(any("Kedokteran" in x or "Farmasi" in x for x in top_prodi), top_prodi)

    def test_7_ia_informatika_recommends_software_data(self):
        res = self._run(
            "lengkap", "sma_to_kuliah",
            high_dims={"investigative", "artistic", "openness", "kreativitas", "otonomi", "env_teknis", "acad_stem_komputasi"},
            low_dims={"env_formal", "acad_vokasi_praktik", "acad_sosial_hukum"},
        )
        self.assertEqual(res["validity"]["status"], "VALID")
        top_profs = [p["name"] for p in res["top_professions"][:5]]
        self.assertTrue(any(k in n for n in top_profs for k in ("Software", "Data", "AI", "Game", "UI/UX", "Informatika")), top_profs)

    def test_8_ec_bisnis_manajemen_prefers_ekonomi(self):
        res = self._run(
            "cepat", "sma_to_kuliah",
            high_dims={"enterprising", "conventional", "extraversion", "pencapaian", "env_formal", "acad_ekonomi_bisnis"},
            low_dims={"realistic", "env_teknis", "acad_vokasi_praktik"},
        )
        self.assertEqual(res["validity"]["status"], "VALID")
        top_prodi = [p["name"] for p in res["jalur_pendidikan"]["prodi_snbp_ranked"][:4]]
        self.assertTrue(any(k in x for x in top_prodi for k in ("Manajemen", "Akuntansi", "Ekonomi", "Bisnis")), top_prodi)

    def test_9_sr_strengths_never_promote_50pct_tie_above_true_strength(self):
        res = self._run(
            "standar", "smp_to_smasmk",
            high_dims={"social", "realistic", "conscientiousness", "kontribusi_sosial", "env_teknis", "env_kolaboratif"},
            low_dims={"openness"},
        )
        self.assertEqual(res["validity"]["status"], "VALID")
        top_strength_dims = [s["key"] for s in res["top_professions"][0]["top_strengths"]]
        # Genuine 100% strength like social/realistic must beat a neutral ~50% artistic dimension
        self.assertTrue(any(d in top_strength_dims for d in ("social", "realistic", "kontribusi_sosial", "env_teknis")), top_strength_dims)
        self.assertGreaterEqual(res["top_professions"][0]["top_strengths"][0]["user_pct"], 60)

    def test_10_sa_pendidikan_and_10_persona_js_python_parity(self):
        personas = [
            ("all3", "standar", "smp_to_smasmk", set(), set(), 3, 4200),
            ("all5", "standar", "smp_to_smasmk", set(), set(), 5, 4200),
            ("speed", "cepat", "smp_to_smasmk", {"realistic"}, set(), None, 750),
            ("tkr", "standar", "smp_to_smasmk", {"realistic", "env_teknis", "acad_vokasi_praktik"}, {"artistic"}, None, 4200),
            ("akl", "standar", "smp_to_smasmk", {"conventional", "conscientiousness", "acad_vokasi_praktik"}, {"artistic"}, None, 4200),
            ("med", "standar", "sma_to_kuliah", {"investigative", "social", "acad_sains_hayati"}, {"acad_vokasi_praktik"}, None, 4200),
            ("info", "lengkap", "sma_to_kuliah", {"investigative", "artistic", "openness", "acad_stem_komputasi"}, {"env_formal"}, None, 4200),
            ("bisnis", "cepat", "sma_to_kuliah", {"enterprising", "extraversion", "acad_ekonomi_bisnis"}, {"realistic"}, None, 4200),
            ("sr", "standar", "smp_to_smasmk", {"social", "realistic", "kontribusi_sosial"}, {"openness"}, None, 4200),
            ("pend", "standar", "umum_karir", {"social", "artistic", "kontribusi_sosial", "kreativitas"}, set(), None, 4200),
        ]
        cases = []
        py_outs = []
        for name, mode, pathway, hi, lo, fv, ms in personas:
            qs = py_eng.select_questions_for_mode(self.questions, mode, pathway)
            ans, tim = _make_persona_answers(qs, hi, lo, fv, ms)
            cfg = {"target_pathway_type": pathway, "school_majors": []}
            py_outs.append((name, py_eng.run_full_assessment(self.questions, ans, tim, self.professions, self.pathways, self.dims, cfg, mode)))
            cases.append({"mode": mode, "pathway": pathway, "answers": {str(k): v for k, v in ans.items()}, "timings": {str(k): v for k, v in tim.items()}})

        node_script = """
const fs = require('fs');
const path = require('path');
const eng = require(process.argv[1]);
const ssotDir = process.argv[2];
const dims = JSON.parse(fs.readFileSync(path.join(ssotDir, 'dimensions_v12.json'), 'utf8'));
const qs = JSON.parse(fs.readFileSync(path.join(ssotDir, 'questions_v12.json'), 'utf8'));
const profs = JSON.parse(fs.readFileSync(path.join(ssotDir, 'professions_v12.json'), 'utf8'));
const pathways = JSON.parse(fs.readFileSync(path.join(ssotDir, 'pathways_national_v12.json'), 'utf8'));
const cases = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = cases.map(c => {
  const r = eng.runFullAssessment(qs, c.answers, c.timings, profs, pathways, dims, { target_pathway_type: c.pathway, school_majors: [] }, c.mode);
  return { top: r.top_professions[0], smk_pct: r.jalur_pendidikan.smk_tendency_pct, sma_pct: r.jalur_pendidikan.sma_tendency_pct, validity: r.validity.status };
});
process.stdout.write(JSON.stringify(out));
"""
        proc = subprocess.run(
            ["node", "-e", node_script, str(JS_ENGINE_PATH), str(SSOT_DIR)],
            input=json.dumps(cases),
            capture_output=True,
            text=True,
            check=True,
        )
        js_outs = json.loads(proc.stdout)
        for (name, py_r), js_r in zip(py_outs, js_outs):
            self.assertEqual(py_r["top_professions"][0]["id"], js_r["top"]["id"], name)
            self.assertLess(abs(py_r["top_professions"][0]["score"] - js_r["top"]["score"]), 1e-6, name)
            self.assertEqual(py_r["jalur_pendidikan"]["smk_tendency_pct"], js_r["smk_pct"], name)
            self.assertEqual(py_r["validity"]["status"], js_r["validity"], name)


if __name__ == "__main__":
    unittest.main()
