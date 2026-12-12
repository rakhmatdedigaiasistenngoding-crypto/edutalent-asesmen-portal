import json
import pathlib
import random
import subprocess
import sys
import unittest

CORE_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CORE_DIR / "engine"))
import spk_engine_v11 as py_eng  # noqa: E402

SSOT_DIR = CORE_DIR / "ssot"
JS_ENGINE_PATH = CORE_DIR / "engine" / "spk_engine_v11.js"


class TestSpkV11AndParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dims = json.loads((SSOT_DIR / "dimensions_v12.json").read_text(encoding="utf-8"))
        cls.questions = json.loads((SSOT_DIR / "questions_v12.json").read_text(encoding="utf-8"))
        cls.professions = json.loads((SSOT_DIR / "professions_v12.json").read_text(encoding="utf-8"))
        cls.pathways = json.loads((SSOT_DIR / "pathways_national_v12.json").read_text(encoding="utf-8"))

    def test_continuous_symmetric_fit_centered_shape_and_flat_penalty(self):
        target = [0.75, 0.50, 0.50, 0.50, 0.50]
        left = [0.60, 0.50, 0.50, 0.50, 0.50]
        right = [0.90, 0.50, 0.50, 0.50, 0.50]
        fit_left = py_eng.compute_continuous_group_fit(left, target, "symmetric_prox")
        fit_right = py_eng.compute_continuous_group_fit(right, target, "symmetric_prox")
        self.assertAlmostEqual(fit_left["score"], fit_right["score"], places=9)

        # Continuity around 0.62 vs 0.63 and asymmetry at 0.87
        f62 = py_eng.compute_continuous_group_fit([0.62, 0.5, 0.5, 0.5, 0.5], target, "hybrid_prox_centered")["score"]
        f63 = py_eng.compute_continuous_group_fit([0.63, 0.5, 0.5, 0.5, 0.5], target, "hybrid_prox_centered")["score"]
        f87 = py_eng.compute_continuous_group_fit([0.87, 0.5, 0.5, 0.5, 0.5], target, "hybrid_prox_centered")["score"]
        self.assertLess(abs(f63 - f62), 0.02)
        self.assertGreater(f87, f62)

        # Flat neutral profile [0.5]*6 must be penalized by centered shape (shape == 0.35, not raw cosine ~0.91)
        flat_fit = py_eng.compute_continuous_group_fit(
            [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
            [0.95, 0.85, 0.25, 0.20, 0.70, 0.40],
            "hybrid_prox_centered",
        )
        self.assertAlmostEqual(flat_fit["cosine"], 0.35, places=6)
        self.assertLess(flat_fit["score"], 0.62)

    def test_null_dimension_and_group_renormalization(self):
        target = [0.8, 0.8, 0.8, 0.8, 0.8]
        partial_user = [0.8, None, 0.8, None, None]
        fit = py_eng.compute_continuous_group_fit(partial_user, target, "hybrid_prox_centered")
        self.assertEqual(fit["dims_used"], 2)
        self.assertGreater(fit["prox"], 0.99)

        # Group-level null renormalization (e.g., missing environment entirely)
        vectors = {
            "riasec": [0.9, 0.9, 0.4, 0.2, 0.5, 0.8],
            "trait": [0.9, 0.9, 0.4, 0.6, 0.8],
            "work_values": [0.8, 0.9, 0.4, 0.9, 0.9, 0.7],
            "environment": [None, None, None, None, None, None],
        }
        ranked = py_eng.rank_targets(vectors, self.professions[:5], self.dims)
        self.assertNotIn("environment", ranked[0]["weights_used"])
        self.assertAlmostEqual(sum(ranked[0]["weights_used"].values()), 1.0, places=4)

    def test_stateless_edit_immune_to_double_counting(self):
        qs = py_eng.select_questions_for_mode(self.questions, "cepat", "smp_to_smasmk")
        answers = {q["id"]: 4 for q in qs}
        r1 = py_eng.score_responses(qs, answers, self.dims)
        for val in (1, 5, 2, 4):
            answers[qs[0]["id"]] = val
        r2 = py_eng.score_responses(qs, answers, self.dims)
        self.assertEqual(r1["vectors"], r2["vectors"])

    def test_interleaved_sequence_prevents_false_positive_longstring(self):
        # Simulate domain-extreme respondent whose answers vary by dimension; interleaving breaks identical runs
        qs = py_eng.select_questions_for_mode(self.questions, "standar", "smp_to_smasmk")
        normal_timings = {q["id"]: 3800 for q in qs}
        honest_ans = {}
        high_dims = {"social", "artistic", "openness", "kontribusi_sosial", "kreativitas", "env_kolaboratif"}
        for q in qs:
            if q["dimension_key"] in high_dims:
                honest_ans[q["id"]] = 5 if q["tipe"] == "Positif" else 1
            else:
                honest_ans[q["id"]] = 2 if q["tipe"] == "Positif" else 4
        v_ok = py_eng.evaluate_validity(qs, honest_ans, normal_timings)
        self.assertEqual(v_ok["status"], "VALID")
        self.assertEqual(v_ok["flags"], [])
        self.assertLess(v_ok["metrics"]["max_longstring"], 12)

        # Flat straight-lining '4' with speeding must still be caught as RENDAH
        flat_ans = {q["id"]: 4 for q in qs}
        fast_timings = {q["id"]: 500 for q in qs}
        v_bad = py_eng.evaluate_validity(qs, flat_ans, fast_timings)
        self.assertEqual(v_bad["status"], "RENDAH")
        self.assertIn("SPEEDING", v_bad["flags"])
        self.assertIn("LONGSTRING", v_bad["flags"])
        self.assertIn("LOW_VARIANCE", v_bad["flags"])
        self.assertIn("INCONSISTENT_PAIRING", v_bad["flags"])

    def test_python_vs_nodejs_parity_across_25_profiles(self):
        rng = random.Random(20261204)
        cases = []
        modes = ["simulasi", "cepat", "standar", "lengkap"]
        for i in range(25):
            mode = modes[i % 4]
            pathway = "umum_karir" if i % 5 == 0 else "smp_to_smasmk"
            qs = py_eng.select_questions_for_mode(self.questions, mode, pathway)
            ans = {}
            timings = {}
            for q in qs:
                if i == 24 and rng.random() < 0.25:
                    continue
                ans[str(q["id"])] = rng.randint(1, 5)
                timings[str(q["id"])] = rng.randint(800, 7000)
            cases.append({"mode": mode, "pathway": pathway, "answers": ans, "timings": timings})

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
  const profileCfg = { target_pathway_type: c.pathway, school_majors: ['tjkt_tkj', 'tm_pemesinan', 'to_tkr', 'to_tsm'] };
  const r = eng.runFullAssessment(qs, c.answers, c.timings, profs, pathways, dims, profileCfg, c.mode);
  return {
    top_scores: r.top_professions.slice(0, 5).map(p => [p.id, p.score]),
    sma_pct: r.jalur_pendidikan.sma_tendency_pct,
    smk_pct: r.jalur_pendidikan.smk_tendency_pct,
    top_smk: r.jalur_pendidikan.smk_national_ranked[0].id,
    top_ma: r.jalur_pendidikan.ma_mak_ranked[0].id,
    top_prodi: r.jalur_pendidikan.prodi_snbp_ranked[0].id,
    validity: r.validity.status,
    coverage: r.scoring.coverageRatio
  };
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
        js_results = json.loads(proc.stdout)

        for idx, c in enumerate(cases):
            profile_cfg = {
                "target_pathway_type": c["pathway"],
                "school_majors": ["tjkt_tkj", "tm_pemesinan", "to_tkr", "to_tsm"],
            }
            py_res = py_eng.run_full_assessment(
                self.questions, c["answers"], c["timings"], self.professions, self.pathways, self.dims, profile_cfg, c["mode"]
            )
            js_res = js_results[idx]
            py_top = [[p["id"], p["score"]] for p in py_res["top_professions"][:5]]
            self.assertEqual(len(py_top), len(js_res["top_scores"]))
            for (pid_py, sc_py), (pid_js, sc_js) in zip(py_top, js_res["top_scores"]):
                self.assertEqual(pid_py, pid_js, f"Rank order mismatch case {idx}")
                self.assertLess(abs(sc_py - sc_js), 1e-6, f"Score mismatch case {idx}")
            self.assertEqual(py_res["jalur_pendidikan"]["sma_tendency_pct"], js_res["sma_pct"])
            self.assertEqual(py_res["jalur_pendidikan"]["smk_tendency_pct"], js_res["smk_pct"])
            self.assertEqual(py_res["jalur_pendidikan"]["ma_mak_ranked"][0]["id"], js_res["top_ma"])
            self.assertEqual(py_res["jalur_pendidikan"]["prodi_snbp_ranked"][0]["id"], js_res["top_prodi"])
            self.assertEqual(py_res["validity"]["status"], js_res["validity"])
            self.assertAlmostEqual(py_res["scoring"]["coverageRatio"], js_res["coverage"], places=4)


if __name__ == "__main__":
    unittest.main()
