import json
import pathlib
import unittest
from collections import Counter

SSOT_DIR = pathlib.Path(__file__).resolve().parent.parent / "ssot"


class TestSSoTIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dims = json.loads((SSOT_DIR / "dimensions_v12.json").read_text(encoding="utf-8"))
        cls.questions = json.loads((SSOT_DIR / "questions_v12.json").read_text(encoding="utf-8"))
        cls.professions = json.loads((SSOT_DIR / "professions_v12.json").read_text(encoding="utf-8"))
        cls.pathways = json.loads((SSOT_DIR / "pathways_national_v12.json").read_text(encoding="utf-8"))

    def test_dimensions_count_and_weights(self):
        groups = self.dims["groups"]
        self.assertEqual([g["key"] for g in groups], ["riasec", "trait", "work_values", "environment"])
        core_dims = sum(len(g["dimensions"]) for g in groups)
        self.assertEqual(core_dims, 23)
        self.assertAlmostEqual(sum(g["default_weight"] for g in groups), 1.0, places=6)

        acad_group = self.dims["academic_group"]
        self.assertEqual(acad_group["key"], "academic_pref")
        self.assertEqual(len(acad_group["dimensions"]), 6)

    def test_questions_196_balanced_and_5_audience_wordings(self):
        self.assertEqual(len(self.questions), 196)
        core_keys = {d["key"] for g in self.dims["groups"] for d in g["dimensions"]}
        acad_keys = {d["key"] for d in self.dims["academic_group"]["dimensions"]}
        all_valid = core_keys | acad_keys
        expected_audiences = {"smp", "sma", "mahasiswa", "pekerja", "umum", "en"}

        by_dim = {}
        for q in self.questions:
            self.assertIn(q["dimension_key"], all_valid)
            self.assertIn(q["tipe"], ("Positif", "Reflektif"))
            self.assertNotIn("Uang/Gaji", q.get("dimensi_label", ""))
            wording = q.get("wording", {})
            self.assertEqual(set(wording.keys()), expected_audiences, f"Missing audience wording on Q#{q['id']}")
            for aud, txt in wording.items():
                self.assertTrue(isinstance(txt, str) and len(txt.strip()) >= 15, f"Short text Q#{q['id']} {aud}")
            by_dim.setdefault(q["dimension_key"], []).append(q)

        self.assertEqual(set(by_dim.keys()), all_valid)
        for dk in core_keys:
            counts = Counter(x["tipe"] for x in by_dim[dk])
            self.assertEqual(counts, {"Positif": 5, "Reflektif": 3}, f"Core dim {dk} imbalance: {counts}")
        for dk in acad_keys:
            counts = Counter(x["tipe"] for x in by_dim[dk])
            self.assertEqual(counts, {"Positif": 1, "Reflektif": 1}, f"Acad dim {dk} imbalance: {counts}")

        for pair_a, pair_b in (("smp", "pekerja"), ("smp", "mahasiswa"), ("sma", "pekerja"), ("pekerja", "umum")):
            diff_cnt = sum(1 for q in self.questions if q["wording"][pair_a] != q["wording"][pair_b])
            self.assertGreaterEqual(diff_cnt, 150, f"Low distinctiveness {pair_a} vs {pair_b}: {diff_cnt}/196")

    def test_stratified_subsets_and_module5_counts(self):
        sim = [q for q in self.questions if q.get("tier_simulasi")]
        cepat = [q for q in self.questions if q.get("tier_cepat")]
        standar = [q for q in self.questions if q.get("tier_standar")]
        lengkap = [q for q in self.questions if q.get("tier_lengkap")]

        self.assertEqual(len(sim), 23)
        self.assertEqual(len({q["dimension_key"] for q in sim}), 23)

        self.assertEqual(len(cepat), 52)  # 46 core + 6 academic_pref
        cepat_core = [q for q in cepat if q["group"] != "academic_pref"]
        self.assertEqual(len(cepat_core), 46)
        for dk in {q["dimension_key"] for q in cepat_core}:
            c = Counter(x["tipe"] for x in cepat_core if x["dimension_key"] == dk)
            self.assertEqual(c, {"Positif": 1, "Reflektif": 1})

        self.assertEqual(len(standar), 104)  # 92 core + 12 academic_pref
        standar_core = [q for q in standar if q["group"] != "academic_pref"]
        self.assertEqual(len(standar_core), 92)
        for dk in {q["dimension_key"] for q in standar_core}:
            c = Counter(x["tipe"] for x in standar_core if x["dimension_key"] == dk)
            self.assertEqual(c, {"Positif": 2, "Reflektif": 2})

        self.assertEqual(len(lengkap), 196)

    def test_national_pathways_34_smk_10_bidang_and_38_prodi(self):
        smk = self.pathways["smk_concentrations"]
        self.assertEqual(len(smk), 34)
        bidang_set = {c["bidang"] for c in smk}
        self.assertEqual(len(bidang_set), 10, f"Expected 10 Bidang Keahlian, got {bidang_set}")
        self.assertEqual(len(self.pathways["sma_fase_f_clusters"]), 6)
        self.assertEqual(len(self.pathways["ma_mak_pathways"]), 3)
        self.assertEqual(len(self.pathways["prodi_snbp_catalog"]), 38)

        for section in ("smk_concentrations", "sma_fase_f_clusters", "ma_mak_pathways", "prodi_snbp_catalog"):
            for item in self.pathways[section]:
                self.assertIn("academic_pref", item)
                self.assertEqual(len(item["academic_pref"]), 6)

    def test_professions_132_clean_and_valid_vectors(self):
        self.assertEqual(len(self.professions), 132)
        domains = {p["domain"] for p in self.professions}
        self.assertGreaterEqual(len(domains), 13)

        raw_text = (SSOT_DIR / "professions_v12.json").read_text(encoding="utf-8")
        q_text = (SSOT_DIR / "questions_v12.json").read_text(encoding="utf-8")
        for forbidden in ("Teknokrat", "Duta UTI", "Instrukur", "percapapan"):
            self.assertNotIn(forbidden, raw_text)
            self.assertNotIn(forbidden, q_text)

        smk_ids = {c["id"] for c in self.pathways["smk_concentrations"]}
        prodi_ids = {p["id"] for p in self.pathways["prodi_snbp_catalog"]}
        for p in self.professions:
            self.assertEqual(len(p["trait"]), 5)
            self.assertEqual(len(p["riasec"]), 6)
            self.assertEqual(len(p["work_values"]), 6)
            self.assertEqual(len(p["environment"]), 6)
            for grp in ("trait", "riasec", "work_values", "environment"):
                for v in p[grp]:
                    self.assertTrue(0.0 <= v <= 1.0, f"{p['name']} {grp} out of bounds: {v}")
            for cid in p["akademik"]["smk_konsentrasi_codes"]:
                self.assertIn(cid, smk_ids, f"Unknown SMK code {cid} in {p['name']}")
            for pid in p["akademik"].get("prodi_codes", []):
                self.assertIn(pid, prodi_ids, f"Unknown Prodi code {pid} in {p['name']}")
            if p["domain"] == "Seni, Desain & Industri Kreatif":
                self.assertNotIn("tm_pemesinan", p["akademik"]["smk_konsentrasi_codes"])
            if p["domain"] == "Kesehatan & Perawatan":
                self.assertNotIn("broadcasting", p["akademik"]["smk_konsentrasi_codes"])
            if p["domain"] == "Pendidikan & Pengembangan Manusia":
                self.assertNotIn("kes_keperawatan", p["akademik"]["smk_konsentrasi_codes"])
            self.assertGreaterEqual(len(p["akademik"].get("kuliah_prodi", [])), 3, f"{p['name']} kuliah_prodi < 3")
            self.assertGreaterEqual(len(p.get("jalur_non_formal", [])), 3, f"{p['name']} jalur_non_formal < 3")
            komp = p.get("kompetensi", {})
            self.assertGreaterEqual(len(komp.get("skill_utama", [])), 3, f"{p['name']} skill_utama < 3")
            self.assertGreaterEqual(len(komp.get("skill_pendukung", [])), 3, f"{p['name']} skill_pendukung < 3")

    def test_institutions_kb_v1_integrity_and_uti_verified_records(self):
        kb_path = SSOT_DIR / "institutions_kb_v1.json"
        self.assertTrue(kb_path.is_file(), f"Missing institutional KB SSoT: {kb_path}")
        kb = json.loads(kb_path.read_text(encoding="utf-8"))
        institutions = {inst["institution_id"]: inst for inst in kb.get("institutions", [])}
        self.assertIn("uti_teknokrat", institutions)
        self.assertIn("smk_budi_karya_natar", institutions)
        self.assertEqual(institutions["smk_budi_karya_natar"]["institution_type"], "school_smk")

        uti = institutions["uti_teknokrat"]
        self.assertEqual(uti["institution_type"], "university")
        self.assertEqual(uti["accreditation"]["institutional"]["sk_number"], "600/SK/BAN-PT/Ak/2.0/PT/IX/2026")
        contacts = uti["identity"]["contacts"]
        self.assertEqual(len(contacts.get("spmb_wa", [])), 3)
        self.assertTrue(set(["FTIK", "FEB", "FSIP", "PASCASARJANA"]).issubset(set(contacts.get("faculty_wa", {}).keys())))
        self.assertTrue(contacts.get("beasiswa_wa", {}).get("wa"))

        prodi_labels = [
            p["partner_prodi_label"]
            for fac in uti["faculties_and_programs"]
            for p in fac["programs"]
        ]
        self.assertEqual(len(prodi_labels), 14)

        uti_profile_path = SSOT_DIR.parent / "lite" / "profiles" / "teknokrat_kuliah.json"
        uti_profile = json.loads(uti_profile_path.read_text(encoding="utf-8"))
        self.assertEqual(set(prodi_labels), set(uti_profile["campus_partner_prodi"]))

        orgs = uti["student_organizations"]
        self.assertEqual(len(orgs["bem"]), 4)
        self.assertEqual(len(orgs["hima"]), 13)
        self.assertEqual(len(orgs["ukm"]), 22)
        self.assertEqual(len(orgs["communities"]), 5)
        self.assertGreaterEqual(len(uti["rankings_and_recognition"]), 6)
        socials = uti["identity"].get("social_media", [])
        self.assertGreaterEqual(len(socials), 6)
        for soc in socials:
            self.assertTrue(soc.get("platform"))
            self.assertTrue(str(soc.get("url", "")).startswith("https://"))

        for fac in uti["faculties_and_programs"]:
            for prog in fac["programs"]:
                self.assertTrue(prog.get("source_url"))
                self.assertTrue(prog.get("verified_at"))
        for rk in uti["rankings_and_recognition"]:
            self.assertTrue(rk.get("source_url"))
            self.assertTrue(rk.get("verified_at"))

        smp_dist = SSOT_DIR.parent / "dist" / "edutalent_lite_smp.html"
        if smp_dist.is_file():
            smp_txt = smp_dist.read_text(encoding="utf-8")
            self.assertNotIn("institutions_kb_v1", smp_txt)
            self.assertNotIn("Teknokrat", smp_txt)


if __name__ == "__main__":
    unittest.main()
