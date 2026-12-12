"""SPK Engine v11.1 (Python Canonical Mirror).

Provides deterministic interleaved question selection, 5-audience text
adaptation, stateless scoring across core (23 dims) + optional student
academic module (6 dims), Meade & Craig (2012) careless responding checks,
Centered Cosine / Pearson Shape + Calibrated Symmetric Proximity + Formal SAW,
and unbiased SMA/MA vs SMK + Prodi SNBP ranking.
Mathematically identical (< 1e-6) to `spk_engine_v11.js`.
"""

import math
from typing import Any, Dict, List, Optional

DEFAULT_GROUP_WEIGHTS: Dict[str, float] = {
    "riasec": 0.42,
    "trait": 0.28,
    "work_values": 0.15,
    "environment": 0.15,
}

DEFAULT_GROUP_METRICS: Dict[str, str] = {
    "riasec": "hybrid_prox_centered",
    "trait": "hybrid_prox_centered",
    "work_values": "formal_saw",
    "environment": "symmetric_prox",
    "academic_pref": "symmetric_prox",
}


def clamp(min_val: float, max_val: float, x: float) -> float:
    if x < min_val:
        return min_val
    if x > max_val:
        return max_val
    return x


def clamp01(x: float) -> float:
    return clamp(0.0, 1.0, x)


def round2(x: float) -> float:
    return math.floor((x + 1e-12) * 100.0 + 0.5) / 100.0


def round4(x: float) -> float:
    return math.floor((x + 1e-12) * 10000.0 + 0.5) / 10000.0


def _is_student_pathway(pathway_type: Optional[str]) -> bool:
    pt = str(pathway_type or "smp_to_smasmk").lower()
    return pt in ("smp_to_smasmk", "sma_to_kuliah", "semua_jenjang")


def get_question_text(q: Dict[str, Any], audience_wording: Optional[str] = None) -> str:
    if audience_wording and isinstance(q.get("wording"), dict) and q["wording"].get(audience_wording):
        return q["wording"][audience_wording]
    return q.get("soal", "")


def select_questions_for_mode(
    all_questions: List[Dict[str, Any]],
    mode: str = "standar",
    pathway_type: Optional[str] = "smp_to_smasmk",
) -> List[Dict[str, Any]]:
    m = (mode or "standar").lower()
    include_acad = _is_student_pathway(pathway_type)

    filtered: List[Dict[str, Any]] = []
    for q in all_questions:
        is_acad = q.get("group") == "academic_pref"
        if is_acad and (not include_acad or m in ("simulasi", "trial")):
            continue
        if m in ("simulasi", "trial"):
            if q.get("tier_simulasi"):
                filtered.append(q)
        elif m == "cepat":
            if q.get("tier_cepat"):
                filtered.append(q)
        elif m == "standar":
            if q.get("tier_standar"):
                filtered.append(q)
        else:
            if q.get("tier_lengkap", True) is not False:
                filtered.append(q)

    sorted_qs = sorted(filtered, key=lambda q: int(q["id"]))
    buckets: Dict[str, Dict[str, List[Dict[str, Any]]]] = {}
    dim_order: List[str] = []
    for q in sorted_qs:
        dk = q["dimension_key"]
        if dk not in buckets:
            buckets[dk] = {"pos": [], "ref": []}
            dim_order.append(dk)
        if q.get("tipe") == "Reflektif":
            buckets[dk]["ref"].append(q)
        else:
            buckets[dk]["pos"].append(q)

    mixed_by_dim: Dict[str, List[Dict[str, Any]]] = {}
    max_len = 0
    for dk in dim_order:
        b = buckets[dk]
        arr: List[Dict[str, Any]] = []
        pi = ri = 0
        while pi < len(b["pos"]) or ri < len(b["ref"]):
            if pi < len(b["pos"]):
                arr.append(b["pos"][pi])
                pi += 1
            if ri < len(b["ref"]):
                arr.append(b["ref"][ri])
                ri += 1
        mixed_by_dim[dk] = arr
        if len(arr) > max_len:
            max_len = len(arr)

    interleaved: List[Dict[str, Any]] = []
    for p in range(max_len):
        for dk in dim_order:
            lst = mixed_by_dim[dk]
            if p < len(lst):
                interleaved.append(lst[p])
    return interleaved


def _lookup_ans(answers: Dict[Any, Any], qid: Any) -> Optional[float]:
    val = answers.get(qid, answers.get(str(qid)))
    if val is None:
        return None
    try:
        num = float(val)
    except (TypeError, ValueError):
        return None
    if 1.0 <= num <= 5.0:
        return num
    return None


def score_responses(
    questions: List[Dict[str, Any]],
    raw_answers_map: Dict[Any, Any],
    dimensions_ssot: Dict[str, Any],
) -> Dict[str, Any]:
    sums: Dict[str, float] = {}
    counts: Dict[str, int] = {}
    answers = raw_answers_map or {}
    has_acad_questions = False

    for q in questions:
        if q.get("group") == "academic_pref":
            has_acad_questions = True
        num = _lookup_ans(answers, q["id"])
        if num is None:
            continue
        eff = (6.0 - num) if q.get("tipe") == "Reflektif" else num
        norm = (eff - 1.0) / 4.0
        dk = q["dimension_key"]
        sums[dk] = sums.get(dk, 0.0) + norm
        counts[dk] = counts.get(dk, 0) + 1

    vectors: Dict[str, List[Optional[float]]] = {}
    by_dim: Dict[str, Optional[float]] = {}
    core_total = 0
    core_measured = 0

    for grp in dimensions_ssot.get("groups", []):
        arr: List[Optional[float]] = []
        for dim in grp.get("dimensions", []):
            core_total += 1
            dk = dim["key"]
            c = counts.get(dk, 0)
            if c > 0:
                val = sums[dk] / c
                arr.append(val)
                by_dim[dk] = val
                core_measured += 1
            else:
                arr.append(None)
                by_dim[dk] = None
        vectors[grp["key"]] = arr

    acad_total = 0
    acad_measured = 0
    acad_grp = dimensions_ssot.get("academic_group")
    if acad_grp and isinstance(acad_grp.get("dimensions"), list):
        a_arr: List[Optional[float]] = []
        for adim in acad_grp["dimensions"]:
            acad_total += 1
            adk = adim["key"]
            ac = counts.get(adk, 0)
            if ac > 0:
                aval = sums[adk] / ac
                a_arr.append(aval)
                by_dim[adk] = aval
                acad_measured += 1
            else:
                a_arr.append(None)
                by_dim[adk] = None
        vectors[acad_grp["key"]] = a_arr

    include_acad_count = has_acad_questions or acad_measured > 0
    total_dims = core_total + (acad_total if include_acad_count else 0)
    measured_dims = core_measured + (acad_measured if include_acad_count else 0)

    return {
        "vectors": vectors,
        "byDimension": by_dim,
        "counts": counts,
        "measuredCoreDims": core_measured,
        "totalCoreDims": core_total,
        "measuredAcadDims": acad_measured,
        "measuredDims": measured_dims,
        "totalDims": total_dims,
        "coverageRatio": round4(measured_dims / total_dims) if total_dims > 0 else 0.0,
    }


def evaluate_validity(
    questions: List[Dict[str, Any]],
    raw_answers_map: Dict[Any, Any],
    timings_ms: Optional[Dict[Any, Any]] = None,
) -> Dict[str, Any]:
    answers = raw_answers_map or {}
    timings = timings_ms or {}
    raw_seq: List[float] = []
    time_seq: List[float] = []
    pair_buckets: Dict[str, Dict[str, List[float]]] = {}

    for q in questions:
        num = _lookup_ans(answers, q["id"])
        if num is None:
            continue
        raw_seq.append(num)

        t_val = timings.get(q["id"], timings.get(str(q["id"])))
        if t_val is not None:
            try:
                t_num = float(t_val)
                if t_num > 0:
                    time_seq.append(t_num)
            except (TypeError, ValueError):
                pass

        eff = (6.0 - num) if q.get("tipe") == "Reflektif" else num
        norm = (eff - 1.0) / 4.0
        dk = q["dimension_key"]
        bucket = pair_buckets.setdefault(dk, {"pos": [], "ref": []})
        if q.get("tipe") == "Reflektif":
            bucket["ref"].append(norm)
        else:
            bucket["pos"].append(norm)

    n = len(raw_seq)
    if n == 0:
        return {
            "status": "RENDAH",
            "flags": ["TIDAK_ADA_JAWABAN"],
            "metrics": {"answered": 0, "avg_seconds_per_item": None, "max_longstring": 0, "irv": 0.0, "inconsistent_pairs": 0, "total_paired_dims": 0},
            "message": "Belum ada jawaban yang tersimpan untuk dievaluasi.",
        }

    flags: List[str] = []

    avg_sec: Optional[float] = None
    min_timing_req = min(n, max(5, math.floor(n * 0.5)))
    if len(time_seq) >= min_timing_req and len(time_seq) > 0:
        avg_sec = round2((sum(time_seq) / len(time_seq)) / 1000.0)
        if avg_sec < 1.5:
            flags.append("SPEEDING")

    max_run = 1
    cur_run = 1
    for i in range(1, n):
        if raw_seq[i] == raw_seq[i - 1]:
            cur_run += 1
            if cur_run > max_run:
                max_run = cur_run
        else:
            cur_run = 1
    longstring_limit = min(12, math.ceil(0.55 * n))
    if n >= 8 and max_run >= longstring_limit:
        flags.append("LONGSTRING")

    mean = sum(raw_seq) / n
    sq_diff = sum((x - mean) ** 2 for x in raw_seq)
    irv = round4(math.sqrt(sq_diff / n))
    if n >= 10 and irv < 0.35:
        flags.append("LOW_VARIANCE")

    paired_dims = 0
    inconsistent_pairs = 0
    for bk in pair_buckets.values():
        if bk["pos"] and bk["ref"]:
            paired_dims += 1
            p_avg = sum(bk["pos"]) / len(bk["pos"])
            r_avg = sum(bk["ref"]) / len(bk["ref"])
            if abs(p_avg - r_avg) >= 0.50 - 1e-9:
                inconsistent_pairs += 1
    incons_rate = round4(inconsistent_pairs / paired_dims) if paired_dims > 0 else 0.0
    if paired_dims >= 4 and incons_rate >= 0.45:
        flags.append("INCONSISTENT_PAIRING")

    status = "VALID"
    message = "Pola jawaban konsisten dan wajar untuk dianalisis sebagai pendukung keputusan."
    if len(flags) >= 2 or ("LOW_VARIANCE" in flags and "LONGSTRING" in flags):
        status = "RENDAH"
        message = "Terdeteksi pola pengisian kurang reflektif (misalnya jawaban seragam beruntun, terlalu cepat, atau berlawanan antar-butir). Pertimbangkan mengulang agar pemetaan lebih akurat."
    elif len(flags) == 1:
        status = "PERINGATAN"
        message = f"Sebagian pola jawaban menunjukkan indikasi tergesa-gesa atau kurang variatif ({flags[0]}). Gunakan hasil ini bersama diskusi guru BK/orang tua."

    return {
        "status": status,
        "flags": flags,
        "metrics": {
            "answered": n,
            "avg_seconds_per_item": avg_sec,
            "max_longstring": max_run,
            "irv": irv,
            "inconsistent_pairs": inconsistent_pairs,
            "total_paired_dims": paired_dims,
            "inconsistency_rate": incons_rate,
        },
        "message": message,
    }


def compute_continuous_group_fit(
    user_arr: Optional[List[Optional[float]]],
    target_arr: Optional[List[Optional[float]]],
    mode: str,
    dim_weights: Optional[List[float]] = None,
) -> Optional[Dict[str, Any]]:
    if not isinstance(user_arr, list) or not isinstance(target_arr, list) or not user_arr:
        return None

    valid_indices: List[int] = []
    raw_w: List[float] = []
    w_sum = 0.0
    length = min(len(user_arr), len(target_arr))

    for i in range(length):
        u = user_arr[i]
        t = target_arr[i]
        if u is not None and t is not None:
            w = float(dim_weights[i]) if (dim_weights and i < len(dim_weights)) else 1.0
            if w > 0.0:
                valid_indices.append(i)
                raw_w.append(w)
                w_sum += w

    if not valid_indices or w_sum <= 0.0:
        return None

    if mode == "formal_saw":
        abs_sum = 0.0
        for idx_pos, idx in enumerate(valid_indices):
            nw = raw_w[idx_pos] / w_sum
            abs_sum += nw * abs(float(user_arr[idx]) - float(target_arr[idx]))
        saw_clamped = clamp01(1.0 - (1.15 * abs_sum))
        return {"score": saw_clamped, "prox": saw_clamped, "cosine": None, "dims_used": len(valid_indices)}

    sq_err = 0.0
    u_bar = 0.0
    t_bar = 0.0
    for idx_pos, idx in enumerate(valid_indices):
        nw = raw_w[idx_pos] / w_sum
        u_val = float(user_arr[idx])
        t_val = float(target_arr[idx])
        diff = u_val - t_val
        sq_err += nw * diff * diff
        u_bar += nw * u_val
        t_bar += nw * t_val

    rmse = math.sqrt(sq_err)
    if mode == "symmetric_prox":
        sym_prox = clamp01(1.0 - (1.25 * rmse))
        return {"score": sym_prox, "prox": sym_prox, "cosine": None, "dims_used": len(valid_indices)}

    prox = clamp01(1.0 - (1.35 * rmse))
    cov = 0.0
    var_u = 0.0
    var_t = 0.0
    for idx_pos, idx in enumerate(valid_indices):
        nw = raw_w[idx_pos] / w_sum
        du = float(user_arr[idx]) - u_bar
        dt = float(target_arr[idx]) - t_bar
        cov += nw * du * dt
        var_u += nw * du * du
        var_t += nw * dt * dt

    sd_u = math.sqrt(var_u)
    sd_t = math.sqrt(var_t)
    if sd_u < 0.04:
        shape = 0.35
    elif sd_t < 0.04:
        shape = 0.50
    else:
        pearson = clamp(-1.0, 1.0, cov / (sd_u * sd_t))
        shape = clamp01((pearson + 1.0) / 2.0)

    hybrid = clamp01((0.55 * prox) + (0.45 * shape))
    return {"score": hybrid, "prox": prox, "cosine": shape, "dims_used": len(valid_indices)}


def rank_targets(
    user_vectors: Dict[str, List[Optional[float]]],
    targets: List[Dict[str, Any]],
    dimensions_ssot: Optional[Dict[str, Any]] = None,
    group_weights_override: Optional[Dict[str, float]] = None,
    include_academic: bool = False,
) -> List[Dict[str, Any]]:
    groups_meta = (dimensions_ssot or {}).get("groups", [])
    weights_cfg: Dict[str, float] = {}
    metrics_cfg: Dict[str, str] = {}
    dim_labels_by_group: Dict[str, List[Dict[str, Any]]] = {}

    if groups_meta:
        for gm in groups_meta:
            gk = gm["key"]
            weights_cfg[gk] = (
                group_weights_override[gk]
                if group_weights_override and gk in group_weights_override
                else gm["default_weight"]
            )
            metrics_cfg[gk] = gm.get("metric") or DEFAULT_GROUP_METRICS.get(gk, "symmetric_prox")
            dim_labels_by_group[gk] = gm.get("dimensions", [])
    else:
        weights_cfg = {**DEFAULT_GROUP_WEIGHTS, **(group_weights_override or {})}
        metrics_cfg = dict(DEFAULT_GROUP_METRICS)

    if include_academic and dimensions_ssot and dimensions_ssot.get("academic_group"):
        ag = dimensions_ssot["academic_group"]
        aw = float(ag.get("pathway_weight", 0.22))
        core_scale = 1.0 - aw
        for k in list(weights_cfg.keys()):
            weights_cfg[k] = float(weights_cfg[k]) * core_scale
        weights_cfg[ag["key"]] = aw
        metrics_cfg[ag["key"]] = ag.get("metric", "symmetric_prox")
        dim_labels_by_group[ag["key"]] = ag.get("dimensions", [])

    group_keys = list(weights_cfg.keys())
    ranked: List[Dict[str, Any]] = []

    for tgt in targets:
        group_results: Dict[str, Dict[str, Any]] = {}
        active_weight_sum = 0.0

        for gk in group_keys:
            w = float(weights_cfg.get(gk, 0.0) or 0.0)
            if w <= 0.0:
                continue
            fit = compute_continuous_group_fit(user_vectors.get(gk), tgt.get(gk), metrics_cfg[gk], None)
            if fit is not None:
                group_results[gk] = fit
                active_weight_sum += w

        final_unit = 0.0
        weights_used: Dict[str, float] = {}
        breakdown: Dict[str, Any] = {}
        if active_weight_sum > 0.0:
            for agk, gres in group_results.items():
                norm_w = float(weights_cfg[agk]) / active_weight_sum
                weights_used[agk] = round4(norm_w)
                final_unit += norm_w * gres["score"]
                breakdown[agk] = {
                    "score_pct": round2(gres["score"] * 100.0),
                    "prox_pct": round2(gres["prox"] * 100.0),
                    "cosine_pct": round2(gres["cosine"] * 100.0) if gres["cosine"] is not None else None,
                    "weight_applied": round4(norm_w),
                }

        dim_alignments: List[Dict[str, Any]] = []
        for gk_name in group_keys:
            u_vec = user_vectors.get(gk_name)
            t_vec = tgt.get(gk_name)
            dims_list = dim_labels_by_group.get(gk_name, [])
            if not u_vec or not t_vec:
                continue
            for di in range(min(len(u_vec), len(t_vec))):
                if u_vec[di] is None or t_vec[di] is None:
                    continue
                meta = dims_list[di] if di < len(dims_list) else {"label": f"{gk_name}_{di}", "student_label": f"{gk_name}_{di}"}
                u_f = float(u_vec[di])
                t_f = float(t_vec[di])
                prox_dim = 1.0 - abs(u_f - t_f)
                priority = (0.65 * prox_dim) + (0.35 * ((u_f + t_f) / 2.0))
                dim_alignments.append({
                    "group": gk_name,
                    "key": meta.get("key", f"{gk_name}_{di}"),
                    "label": meta.get("student_label") or meta.get("label"),
                    "user_pct": round2(u_f * 100.0),
                    "target_pct": round2(t_f * 100.0),
                    "fit_pct": round2(prox_dim * 100.0),
                    "is_true_strength": (u_f >= 0.60 - 1e-9 and t_f >= 0.60 - 1e-9),
                    "priority": priority,
                })

        true_strengths = sorted(
            [a for a in dim_alignments if a["is_true_strength"]],
            key=lambda a: (-a["priority"], -a["fit_pct"]),
        )
        strengths = true_strengths[:3]
        if len(strengths) < 3:
            fallback = sorted(
                [a for a in dim_alignments if not a["is_true_strength"]],
                key=lambda a: (-a["fit_pct"], -a["target_pct"]),
            )
            strengths.extend(fallback[: 3 - len(strengths)])

        gaps = sorted(dim_alignments, key=lambda a: (a["fit_pct"], -a["target_pct"]))[:2]

        ranked.append({
            "id": tgt["id"],
            "name": tgt["name"],
            "domain": tgt.get("domain") or tgt.get("bidang") or tgt.get("rumpun"),
            "score": round2(final_unit * 100.0),
            "breakdown": breakdown,
            "weights_used": weights_used,
            "top_strengths": strengths,
            "growth_notes": gaps,
            "source": tgt,
        })

    ranked.sort(key=lambda r: (-r["score"], str(r["id"])))
    return ranked


def recommend_sma_vs_smk(
    scoring_result: Dict[str, Any],
    ranked_professions: List[Dict[str, Any]],
    pathways_ssot: Dict[str, Any],
    profile_config: Optional[Dict[str, Any]] = None,
    dimensions_ssot: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    vectors = scoring_result["vectors"]
    acad_vec = vectors.get("academic_pref") or []
    has_acad = any(v is not None for v in acad_vec)

    smk_all = rank_targets(vectors, (pathways_ssot or {}).get("smk_concentrations", []), dimensions_ssot, None, has_acad)
    sma_all = rank_targets(vectors, (pathways_ssot or {}).get("sma_fase_f_clusters", []), dimensions_ssot, None, has_acad)
    ma_mak_all = rank_targets(vectors, (pathways_ssot or {}).get("ma_mak_pathways", []), dimensions_ssot, None, has_acad)
    prodi_all = rank_targets(vectors, (pathways_ssot or {}).get("prodi_snbp_catalog", []), dimensions_ssot, None, has_acad)

    r_score = vectors["riasec"][0] if (vectors.get("riasec") and vectors["riasec"][0] is not None) else 0.5
    i_score = vectors["riasec"][1] if (vectors.get("riasec") and vectors["riasec"][1] is not None) else 0.5
    env_teknis = vectors["environment"][0] if (vectors.get("environment") and vectors["environment"][0] is not None) else 0.5
    openness = vectors["trait"][0] if (vectors.get("trait") and vectors["trait"][0] is not None) else 0.5

    top_smk = smk_all[0]["score"] if smk_all else 50.0
    top_sma = sma_all[0]["score"] if sma_all else 50.0
    cluster_ratio = (top_smk / (top_smk + top_sma)) if (top_smk + top_sma) > 0 else 0.5
    vokasi_pref = float(acad_vec[0]) if (has_acad and acad_vec[0] is not None) else 0.50
    applied_num = (float(r_score) + float(env_teknis)) / 2.0
    concept_num = (float(i_score) + float(openness)) / 2.0
    applied_ratio = (applied_num / (applied_num + concept_num)) if (applied_num + concept_num) > 0 else 0.5

    smk_unit = (0.50 * cluster_ratio) + (0.35 * vokasi_pref) + (0.15 * applied_ratio)
    smk_pct = max(20, min(80, math.floor(smk_unit * 100.0 + 0.5)))
    sma_pct = 100 - smk_pct

    if smk_pct >= 55:
        track_label = "Kecenderungan Lebih Kuat ke Jalur Vokasi Praktik (SMK / MAK)"
        track_rationale = "Keselarasan tertinggi ada pada konsentrasi keahlian terapan (termasuk orientasi belajar berbasis proyek/bengkel/lab). Lulusan SMK/MAK tetap memiliki peluang melanjutkan ke D4/S1."
    elif sma_pct >= 55:
        track_label = "Kecenderungan Lebih Kuat ke Jalur Akademik Konseptual (SMA Fase F / MA)"
        track_rationale = "Kekuatan analitis, konseptual, serta kesesuaian dengan rumpun keilmuan akademik memberi kecocokan lebih tinggi pada pemilihan Mata Pelajaran Pilihan Fase F SMA/MA menuju perguruan tinggi."
    else:
        track_label = "Seimbang — Terbuka Kuat di Kedua Jalur (SMA/MA maupun SMK/MAK)"
        track_rationale = "Skor kecocokan klaster SMA/MA dan SMK Anda berimbang. Anda dapat memilih berdasarkan preferensi porsi praktik langsung vs pendalaman konsep teori serta kesiapan studi lanjut."

    partner_ids = (profile_config or {}).get("school_majors") or []
    partner_ranked = [item for item in smk_all if item["id"] in partner_ids] if partner_ids else []

    notice = None
    if partner_ranked and smk_all:
        best_partner = partner_ranked[0]
        best_national = smk_all[0]
        if best_national["id"] not in partner_ids and (best_national["score"] - best_partner["score"]) >= 2.0:
            sma_name = sma_all[0]["name"] if sma_all else "-"
            notice = (
                f'Catatan Transparansi Psikometrik: Di luar jurusan sekolah mitra, minat dominan Anda juga memiliki kecocokan tinggi '
                f'dengan konsentrasi nasional "{best_national["name"]}" ({best_national["score"]}%) atau jalur SMA "{sma_name}".'
            )

    return {
        "smk_tendency_pct": smk_pct,
        "sma_tendency_pct": sma_pct,
        "track_label": track_label,
        "track_rationale": track_rationale,
        "smk_national_ranked": smk_all,
        "sma_fase_f_ranked": sma_all,
        "ma_mak_ranked": ma_mak_all,
        "prodi_snbp_ranked": prodi_all,
        "partner_school_majors_ranked": partner_ranked,
        "national_alternative_notice": notice,
    }


def run_full_assessment(
    all_questions: List[Dict[str, Any]],
    raw_answers_map: Dict[Any, Any],
    timings_ms: Optional[Dict[Any, Any]],
    professions: List[Dict[str, Any]],
    pathways_ssot: Dict[str, Any],
    dimensions_ssot: Dict[str, Any],
    profile_config: Optional[Dict[str, Any]] = None,
    mode: str = "standar",
) -> Dict[str, Any]:
    pathway_type = (profile_config or {}).get("target_pathway_type", "smp_to_smasmk")
    session_questions = select_questions_for_mode(all_questions, mode, pathway_type)
    scoring = score_responses(session_questions, raw_answers_map, dimensions_ssot)
    validity = evaluate_validity(session_questions, raw_answers_map, timings_ms)
    group_weights = (profile_config or {}).get("spk_weights")
    ranked_professions = rank_targets(scoring["vectors"], professions, dimensions_ssot, group_weights, False)
    jalur = recommend_sma_vs_smk(scoring, ranked_professions, pathways_ssot, profile_config, dimensions_ssot)

    riasec_group = next((g for g in dimensions_ssot.get("groups", []) if g["key"] == "riasec"), None)
    riasec_ranked: List[Dict[str, Any]] = []
    if riasec_group and scoring["vectors"].get("riasec"):
        for idx, dm in enumerate(riasec_group["dimensions"]):
            v = scoring["vectors"]["riasec"][idx]
            if v is not None:
                riasec_ranked.append({
                    "code": dm["code"],
                    "key": dm["key"],
                    "label": dm["label"],
                    "student_label": dm["student_label"],
                    "score_pct": round2(v * 100.0),
                    "summary": dm["summary"],
                    "strengths": dm["strengths"],
                    "tips": dm["tips"],
                })
        riasec_ranked.sort(key=lambda r: (-r["score_pct"], r["code"]))

    m_low = (mode or "standar").lower()
    confidence = "Tinggi"
    if validity["status"] == "RENDAH" or scoring["coverageRatio"] < 0.70 or m_low in ("simulasi", "trial"):
        confidence = "Rendah (Simulasi 1 Butir/Dimensi)" if (validity["status"] == "VALID" and m_low in ("simulasi", "trial")) else "Rendah"
    elif validity["status"] == "PERINGATAN" or scoring["coverageRatio"] < 1.0 or m_low == "cepat":
        confidence = "Sedang"

    return {
        "engine_version": "v11.1.0",
        "mode": mode or "standar",
        "total_questions": len(session_questions),
        "scoring": scoring,
        "validity": validity,
        "confidence_level": confidence,
        "riasec_ranked": riasec_ranked,
        "top_professions": ranked_professions[:10],
        "all_professions_ranked": ranked_professions,
        "jalur_pendidikan": jalur,
    }
