"""Deterministic Single-File Builder for EduTalent Lite v2 & Frontend Studio.

Compiles Master SSoT (`platform_core/ssot/*.json`) + SPK Engine v11 (`spk_engine_v11.js`)
+ profile configuration (`profiles/*.json`) + embedded Base64 logos into standalone
Zero-CDN HTML files in `platform_core/dist/`. Also compiles `edutalent_lite_studio.html`.
"""

import argparse
import base64
import hashlib
import html as html_lib
import json
import mimetypes
import pathlib
import re
from datetime import datetime, timedelta, timezone

CORE_DIR = pathlib.Path(__file__).resolve().parent.parent
SSOT_DIR = CORE_DIR / "ssot"
ENGINE_JS_PATH = CORE_DIR / "engine" / "spk_engine_v11.js"
LITE_DIR = CORE_DIR / "lite"
TEMPLATE_PATH = LITE_DIR / "template" / "lite_app_template.html"
STUDIO_TEMPLATE_PATH = LITE_DIR / "template" / "studio_template.html"
PORTAL_TEMPLATE_PATH = LITE_DIR / "template" / "portal_index_template.html"
SCHOOL_DASH_TEMPLATE_PATH = LITE_DIR / "template" / "school_dashboard_template.html"
OWNER_DASH_TEMPLATE_PATH = LITE_DIR / "template" / "owner_dashboard_template.html"
GSHEET_SCRIPT_PATH = LITE_DIR / "gsheet_apps_script_template.gs"
OWNER_GSHEET_SCRIPT_PATH = LITE_DIR / "owner_evidence_apps_script.gs"
OWNER_SPREADSHEET_URL = "https://docs.google.com/spreadsheets/d/1KJL_WC2NyZRZpnA8O7OlNYJqt4KoSRjUhPS8YBkK-Q8/edit"
OWNER_DEFAULT_EXEC_URL = "https://script.google.com/macros/s/AKfycbyU1D2z8nW2wtlKiBaRupESpFr_ledOdiNGsGUrdfMRpmhmMUJJQHXpU-t03ajZOf-D/exec"
PROFILES_DIR = LITE_DIR / "profiles"
DIST_DIR = CORE_DIR / "dist"
CHANGELOG_PATH = CORE_DIR.parent / "docs" / "CHANGELOG.md"

LOCKED_DEVELOPER = {
    "name": "Rakhmat Dedi Gunawan & Team",
    "city": "Bandar Lampung",
    "tagline": "Pengembang Platform SPK Asesmen Karakter, Minat & Talenta",
    "year": "2026",
}


def _safe_json_for_script(obj: object) -> str:
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return raw.replace("</", "<\\/")


def _embed_logo_data_uri(rel_path: str) -> str:
    if not rel_path:
        return ""
    img_path = (LITE_DIR / rel_path).resolve()
    if not img_path.is_file():
        raise FileNotFoundError(f"Logo file not found: {img_path}")
    mime, _ = mimetypes.guess_type(str(img_path))
    if img_path.suffix.lower() == ".webp":
        mime = "image/webp"
    if not mime:
        mime = "image/png"
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def _load_ssot() -> dict:
    return {
        "dimensions": json.loads((SSOT_DIR / "dimensions_v12.json").read_text(encoding="utf-8")),
        "questions": json.loads((SSOT_DIR / "questions_v12.json").read_text(encoding="utf-8")),
        "professions": json.loads((SSOT_DIR / "professions_v12.json").read_text(encoding="utf-8")),
        "pathways": json.loads((SSOT_DIR / "pathways_national_v12.json").read_text(encoding="utf-8")),
    }


def _hydrate_campus_showcase(cfg: dict, embed_gallery: bool = True) -> None:
    showcase = cfg.get("campus_showcase")
    if not isinstance(showcase, dict) or not showcase.get("enabled"):
        return
    inst_id = showcase.get("institution_id")
    kb_path = SSOT_DIR / "institutions_kb_v1.json"
    if not inst_id or not kb_path.is_file():
        return
    kb_data = json.loads(kb_path.read_text(encoding="utf-8"))
    inst_map = {item.get("institution_id"): item for item in kb_data.get("institutions", [])}
    inst = inst_map.get(inst_id)
    if not inst:
        return

    gallery_out = []
    if embed_gallery:
        for photo in showcase.get("gallery_photos") or []:
            rel_p = photo.get("path") or ""
            if not rel_p:
                continue
            gallery_out.append({
                "data_uri": _embed_logo_data_uri(rel_p),
                "caption": photo.get("caption", ""),
                "source_url": photo.get("source_url", ""),
            })
    showcase["gallery_photos"] = gallery_out
    dev_src = inst.get("development_and_international_programs", {})
    global_prog = dev_src.get("global_program") or dev_src.get("teknokrat_global_connect") or {}
    showcase["data"] = {
        "institution_id": inst.get("institution_id"),
        "identity": inst.get("identity", {}),
        "vision_mission": inst.get("vision_mission", {}),
        "accreditation": inst.get("accreditation", {}),
        "faculties_and_programs": inst.get("faculties_and_programs", []),
        "rankings_and_recognition": inst.get("rankings_and_recognition", []),
        "student_achievements_highlights": inst.get("student_achievements_highlights", []),
        "student_organizations": inst.get("student_organizations", {}),
        "development_and_international_programs": {
            "enrichment_track": dev_src.get("enrichment_track", {}),
            "global_program": global_prog,
            "supporting_centers": dev_src.get("supporting_centers", []),
        },
        "facilities_and_digital_ecosystem": inst.get("facilities_and_digital_ecosystem", {}),
        "scholarships_and_admissions": inst.get("scholarships_and_admissions", {}),
        "marketing_value_propositions": inst.get("marketing_value_propositions", []),
        "consultative_marketing": inst.get("consultative_marketing", {}),
    }


def _prepare_profile(profile_path: pathlib.Path) -> dict:
    cfg = json.loads(profile_path.read_text(encoding="utf-8"))
    branding = cfg.setdefault("branding", {})
    for slot_key in ("campus", "school"):
        slot = branding.setdefault(slot_key, {"enabled": False})
        if slot.get("enabled") and slot.get("logo_path"):
            slot["logo_data_uri"] = _embed_logo_data_uri(slot["logo_path"])
        else:
            slot["logo_data_uri"] = ""
    branding["developer"] = dict(LOCKED_DEVELOPER, **(branding.get("developer") or {}))
    branding["developer"]["name"] = LOCKED_DEVELOPER["name"]
    branding["developer"]["city"] = LOCKED_DEVELOPER["city"]
    _hydrate_campus_showcase(cfg, embed_gallery=True)
    return cfg


def build_profile(profile_path: pathlib.Path) -> dict:
    ssot = _load_ssot()
    cfg = _prepare_profile(profile_path)
    theme = cfg.get("theme", {})
    template_html = TEMPLATE_PATH.read_text(encoding="utf-8")
    engine_js = ENGINE_JS_PATH.read_text(encoding="utf-8")

    campus_enabled = bool(cfg.get("branding", {}).get("campus", {}).get("enabled"))
    school_enabled = bool(cfg.get("branding", {}).get("school", {}).get("enabled"))
    title_parts = [cfg.get("app_title", "EduTalent Asesmen Mandiri")]
    if school_enabled and cfg["branding"]["school"].get("short_name"):
        title_parts.append(cfg["branding"]["school"]["short_name"])
    elif campus_enabled and not school_enabled and cfg["branding"]["campus"].get("short_name"):
        title_parts.append(cfg["branding"]["campus"]["short_name"])
    elif not campus_enabled and not school_enabled:
        title_parts.append("Edisi Mandiri")

    is_uti_theme = theme.get("style_variant") == "uti_sang_juara"
    body_class = "theme-uti" if is_uti_theme else ""
    uti_banner_uri = _embed_logo_data_uri(theme.get("banner_bg_path") or "assets/uti_campus_banner.webp") if is_uti_theme else ""
    favicon_path = theme.get("favicon_path") or ""
    favicon_uri = _embed_logo_data_uri(favicon_path) if favicon_path else ""
    favicon_tag = f'\n  <link rel="icon" type="image/png" href="{favicon_uri}">' if favicon_uri else ""
    extra_css = (
        f'\n    body.theme-uti {{ --uti-banner-img: url("{uti_banner_uri}"); }}\n'
        "    body.theme-uti .topbar { position: relative; overflow: hidden; min-height: 152px; padding: 20px 24px; "
        "background-image: linear-gradient(92deg, rgba(110, 14, 18, 0.42) 0%, rgba(127, 29, 29, 0.14) 44%, rgba(127, 29, 29, 0.12) 74%, rgba(69, 10, 10, 0.48) 100%), var(--uti-banner-img), linear-gradient(135deg, #7f1d1d 0%, #991b1b 55%, #b91c1c 100%); "
        "background-size: 100% 100%, auto 100%, 100% 100%; background-position: center, 68% center, center; background-repeat: no-repeat; "
        "border: 1px solid #7f1d1d; border-bottom: 4px solid #f59e0b; color: #fff; box-shadow: 0 14px 32px -14px rgba(127, 29, 29, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.16); }\n"
        "    body.theme-uti .topbar .brand-logo { background: #fff; border: 2px solid #fbbf24; padding: 4px; }\n"
        "    body.theme-uti .topbar .brand-role { color: #fde68a; text-shadow: 0 2px 10px rgba(30, 5, 5, 0.62); }\n"
        "    body.theme-uti .topbar .brand-name { color: #ffffff; text-shadow: 0 2px 10px rgba(30, 5, 5, 0.62); }\n"
        "    body.theme-uti .topbar .brand-tag { color: #fee2e2; text-shadow: 0 2px 10px rgba(30, 5, 5, 0.62); }\n"
        "    body.theme-uti .topbar-right { flex-direction: column; align-items: flex-end; gap: 8px; }\n"
        "    body.theme-uti .topbar .dev-pill { background: rgba(45, 8, 12, 0.58); border-color: rgba(253, 230, 138, 0.45); color: #fef2f2; backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); }\n"
        "    body.theme-uti .topbar .dev-pill strong { color: #fde68a; }\n"
        "    body.theme-uti .topbar .ux-lang-group, body.theme-uti .topbar .ux-theme-btn { background: rgba(45, 8, 12, 0.58); border-color: rgba(253, 230, 138, 0.48); color: #fef2f2; backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); }\n"
        "    body.theme-uti .topbar .ux-btn { color: #fde68a; }\n"
        "    body.theme-uti .topbar .ux-btn.active { background: #f59e0b; color: #450a0a; }\n"
        "    body.theme-uti .hero-badge { background: #fef2f2; border-color: #f59e0b; color: #991b1b; }\n"
        "    body.theme-uti .mode-card:hover { border-color: #d97706; box-shadow: 0 12px 26px -12px rgba(153, 27, 27, 0.28); }\n"
        "    body.theme-uti .chip.partner { background: #fef3c7; border-color: #d97706; color: #991b1b; }\n"
        "    body.theme-uti .prof-card.rank-1 { border-left-color: #d97706; background: #fffbeb; }\n"
        "    body.theme-uti.dark-mode { background: linear-gradient(180deg, #1c0f12 0%, #0f172a 100%); }\n"
        "    body.theme-uti.dark-mode .topbar { background-image: linear-gradient(92deg, rgba(35, 6, 10, 0.62) 0%, rgba(69, 10, 10, 0.34) 48%, rgba(69, 10, 10, 0.34) 76%, rgba(24, 6, 10, 0.68) 100%), var(--uti-banner-img), linear-gradient(135deg, #3b080a 0%, #5c1114 55%, #450a0a 100%); background-size: 100% 100%, auto 100%, 100% 100%; background-position: center, 68% center, center; background-repeat: no-repeat; border-color: #7f1d1d; border-bottom: 4px solid #f59e0b; color: #fff; }\n"
        "    body.theme-uti.dark-mode .topbar .brand-logo { background: #ffffff; border-color: #fbbf24; }\n"
        "    body.theme-uti.dark-mode h2, body.theme-uti.dark-mode h3, body.theme-uti.dark-mode .prof-name, body.theme-uti.dark-mode .acc-toggle { color: #fca5a5; }\n"
        "    body.theme-uti.dark-mode .section-heading { border-bottom-color: #451a1a; }\n"
        "    body.theme-uti.dark-mode .hero-badge { background: rgba(153, 27, 27, 0.45); border-color: #ef4444; color: #fecaca; }\n"
        "    body.theme-uti.dark-mode .btn-primary { background: linear-gradient(135deg, #991b1b, #b91c1c); border-color: #b91c1c; }\n"
        "    body.theme-uti.dark-mode .btn-primary:hover { background: linear-gradient(135deg, #7f1d1d, #991b1b); }\n"
        "    body.theme-uti.dark-mode .mode-card:hover { border-color: #f87171; background: rgba(127, 29, 29, 0.25); }\n"
        "    body.theme-uti.dark-mode .chip.partner { background: rgba(217, 119, 6, 0.2); border-color: #f59e0b; color: #fde68a; }\n"
        "    body.theme-uti.dark-mode .prof-card.rank-1 { border-left-color: #f59e0b; background: rgba(217, 119, 6, 0.14); }\n"
        "    body.theme-uti .scroll-top-btn { background: linear-gradient(135deg, #991b1b 0%, #7f1d1d 100%); border: 2px solid #fbbf24; color: #fde68a; box-shadow: 0 8px 20px -4px rgba(127, 29, 29, 0.48), 0 0 0 2px rgba(251, 191, 36, 0.18); }\n"
        "    body.theme-uti .scroll-top-btn:hover { background: linear-gradient(135deg, #b91c1c 0%, #991b1b 100%); color: #ffffff; border-color: #fde68a; }\n"
        "    body.theme-uti.dark-mode .scroll-top-btn { background: linear-gradient(135deg, #7f1d1d 0%, #450a0a 100%); border-color: #f59e0b; color: #fde68a; }\n"
        "    @media (max-width: 820px) {\n"
        "      body.theme-uti .topbar { min-height: 168px; background-image: linear-gradient(180deg, rgba(110, 14, 18, 0.78) 0%, rgba(127, 29, 29, 0.50) 55%, rgba(69, 10, 10, 0.82) 100%), var(--uti-banner-img), linear-gradient(135deg, #7f1d1d 0%, #991b1b 55%, #b91c1c 100%); background-size: 100% 100%, cover, 100% 100%; background-position: center, 74% center, center; }\n"
        "      body.theme-uti.dark-mode .topbar { background-image: linear-gradient(180deg, rgba(35, 6, 10, 0.86) 0%, rgba(69, 10, 10, 0.58) 55%, rgba(24, 6, 10, 0.88) 100%), var(--uti-banner-img), linear-gradient(135deg, #3b080a 0%, #5c1114 55%, #450a0a 100%); background-size: 100% 100%, cover, 100% 100%; background-position: center, 74% center, center; }\n"
        "      body.theme-uti .topbar-right { width: 100%; flex-direction: row; justify-content: space-between; align-items: center; }\n"
        "    }"
    ) if is_uti_theme else ""
    replacements = {
        "__PAGE_TITLE__": " - ".join(title_parts),
        "__FAVICON_TAG__": favicon_tag,
        "__BODY_CLASS__": body_class,
        "__THEME_EXTRA_CSS__": extra_css,
        "__THEME_PRIMARY__": theme.get("primary", "#1e3a8a"),
        "__THEME_SECONDARY__": theme.get("secondary", "#0284c7"),
        "__THEME_ACCENT__": theme.get("accent", "#d97706"),
        "__THEME_BG_FROM__": theme.get("bg_from", "#f0f9ff"),
        "__THEME_BG_TO__": theme.get("bg_to", "#e0f2fe"),
        "__PROFILE_JSON__": _safe_json_for_script(cfg),
        "__SSOT_JSON__": _safe_json_for_script(ssot),
        "__ENGINE_JS__": engine_js,
    }

    rendered = template_html
    for placeholder, val in replacements.items():
        rendered = rendered.replace(placeholder, val)

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_filename = cfg.get("output_filename") or f"{cfg.get('profile_id', profile_path.stem)}.html"
    out_path = DIST_DIR / out_filename
    out_path.write_text(rendered, encoding="utf-8")

    sha256 = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "type": "lite_app",
        "profile_id": cfg.get("profile_id", profile_path.stem),
        "profile_file": profile_path.name,
        "output_file": out_filename,
        "target_pathway_type": cfg.get("target_pathway_type", "smp_to_smasmk"),
        "bytes": out_path.stat().st_size,
        "sha256": sha256,
        "campus_branding": campus_enabled,
        "school_branding": school_enabled,
        "gsheet_enabled": bool(cfg.get("integrations", {}).get("gsheet_url")),
    }


def build_studio() -> dict:
    ssot = _load_ssot()
    engine_js = ENGINE_JS_PATH.read_text(encoding="utf-8")
    app_tpl = TEMPLATE_PATH.read_text(encoding="utf-8")
    studio_tpl = STUDIO_TEMPLATE_PATH.read_text(encoding="utf-8")

    default_logos = {
        "uti": _embed_logo_data_uri("assets/logo_uti.png"),
        "smk_budikarya": _embed_logo_data_uri("assets/logo_smk_budikarya.jpg"),
        "uti_banner": _embed_logo_data_uri("assets/uti_campus_banner.webp"),
        "uti_favicon": _embed_logo_data_uri("assets/favicon_uti_edutalent.png"),
    }

    logo_path_to_key = {
        "assets/logo_uti.png": "uti",
        "assets/logo_smk_budikarya.jpg": "smk_budikarya",
    }

    presets = []
    preset_labels = {
        "smp_smasmk_polos": "1. Polos (SMP -> SMA/SMK/MA)",
        "sma_ke_kuliah_polos": "2. Polos (SMA -> Kuliah SNBP)",
        "semua_jenjang_polos": "3. Polos (Semua Jenjang Lintas Tahap)",
        "umum_karir_polos": "4. Polos (Umum / Pekerja — Tentukan, Ganti & Tambah Karier)",
        "kemitraan_uti_smk_budikarya": "5. Kemitraan (UTI + SMK Budi Karya)",
        "teknokrat_kuliah": "6. Khusus Kampus UTI (Kelas XII -> Kuliah)",
    }
    preset_order = [
        "smp_smasmk_polos",
        "sma_ke_kuliah_polos",
        "semua_jenjang_polos",
        "umum_karir_polos",
        "kemitraan_uti_smk_budikarya",
        "teknokrat_kuliah",
    ]
    for p in sorted(PROFILES_DIR.glob("*.json")):
        if p.name.startswith("PROFILE_TEMPLATE"):
            continue
        cfg = json.loads(p.read_text(encoding="utf-8"))
        branding = cfg.setdefault("branding", {})
        logo_keys = {}
        for slot_key in ("campus", "school"):
            slot = branding.setdefault(slot_key, {"enabled": False})
            lp = slot.get("logo_path") or ""
            if slot.get("enabled") and lp in logo_path_to_key:
                logo_keys[slot_key] = logo_path_to_key[lp]
                slot["logo_data_uri"] = ""
            elif slot.get("enabled") and lp:
                slot["logo_data_uri"] = _embed_logo_data_uri(lp)
            else:
                slot["logo_data_uri"] = ""
        branding["developer"] = dict(LOCKED_DEVELOPER, **(branding.get("developer") or {}))
        branding["developer"]["name"] = LOCKED_DEVELOPER["name"]
        branding["developer"]["city"] = LOCKED_DEVELOPER["city"]
        if logo_keys:
            cfg["_logo_keys"] = logo_keys
        _hydrate_campus_showcase(cfg, embed_gallery=False)
        cfg["_label"] = preset_labels.get(cfg.get("profile_id"), cfg.get("profile_id"))
        presets.append(cfg)

    presets.sort(key=lambda c: preset_order.index(c.get("profile_id")) if c.get("profile_id") in preset_order else 99)

    gsheet_script = GSHEET_SCRIPT_PATH.read_text(encoding="utf-8") if GSHEET_SCRIPT_PATH.is_file() else ""
    owner_gsheet_script = OWNER_GSHEET_SCRIPT_PATH.read_text(encoding="utf-8") if OWNER_GSHEET_SCRIPT_PATH.is_file() else ""
    replacements = {
        "__STUDIO_SSOT_JSON__": _safe_json_for_script(ssot),
        "__STUDIO_ENGINE_JS_JSON__": _safe_json_for_script(engine_js),
        "__STUDIO_APP_TEMPLATE_JSON__": _safe_json_for_script(app_tpl),
        "__STUDIO_DEFAULT_LOGOS_JSON__": _safe_json_for_script(default_logos),
        "__STUDIO_PRESETS_JSON__": _safe_json_for_script(presets),
        "__STUDIO_GSHEET_SCRIPT_JSON__": _safe_json_for_script(gsheet_script),
        "__STUDIO_OWNER_GSHEET_SCRIPT_JSON__": _safe_json_for_script(owner_gsheet_script),
    }

    rendered = studio_tpl
    for ph, val in replacements.items():
        rendered = rendered.replace(ph, val)

    out_filename = "edutalent_lite_studio.html"
    out_path = DIST_DIR / out_filename
    out_path.write_text(rendered, encoding="utf-8")
    sha256 = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "type": "studio_generator",
        "profile_id": "lite_studio_generator",
        "profile_file": "studio_template.html",
        "output_file": out_filename,
        "bytes": out_path.stat().st_size,
        "sha256": sha256,
        "campus_branding": True,
        "school_branding": True,
    }


def _sanitize_md_line(text: str) -> str:
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    clean = clean.replace(r"$\rightarrow$", "\u2192").replace(r"\rightarrow", "\u2192")
    clean = re.sub(r"\*\*([^*]+)\*\*", r"\1", clean)
    clean = re.sub(r"\*([^*]+)\*", r"\1", clean)
    clean = re.sub(r"`([^`]+)`", r"\1", clean)
    clean = re.sub(r"(?:file:///[^\s)]+|https?://localhost[^\s)]*|[A-Za-z]:\\[^\s)]+)", "", clean)
    clean = re.sub(r"[^\s]*\\[^\s]*", "", clean)
    return re.sub(r"\s+", " ", clean).strip(" .,:;-")


def _extract_recent_changelog_html(limit: int = 3) -> str:
    if not CHANGELOG_PATH.is_file():
        return '<div class="release-item"><p class="release-title">Rilis Awal Portal</p></div>'
    lines = CHANGELOG_PATH.read_text(encoding="utf-8", errors="ignore").splitlines()
    entries = []
    cur = None
    for ln in lines:
        s = ln.strip()
        if s.startswith("## ["):
            if cur:
                entries.append(cur)
                if len(entries) >= limit:
                    break
            cur = {"title": _sanitize_md_line(s.lstrip("# ").strip()), "bullets": []}
        elif cur and re.match(r"^\d+\.\s+", s):
            item_txt = re.sub(r"^\d+\.\s+", "", s)
            cleaned = _sanitize_md_line(item_txt)
            if cleaned and len(cur["bullets"]) < 4:
                cur["bullets"].append(cleaned)
    if cur and len(entries) < limit:
        entries.append(cur)

    blocks = []
    for ent in entries[:limit]:
        lis = "".join(f"<li>{html_lib.escape(b)}</li>" for b in ent["bullets"])
        blocks.append(
            '<div class="release-item">'
            f'<div class="release-title">{html_lib.escape(ent["title"])}</div>'
            f'<ul class="release-list">{lis}</ul>'
            "</div>"
        )
    return "\n      ".join(blocks) if blocks else '<div class="release-item"><div class="release-title">EduTalent Portal Aktif</div></div>'


def build_portal_index(builds: list, ssot: dict, engine_version: str, built_at_dt: datetime) -> dict:
    card_catalog = {
        "edutalent_lite_smp.html": {
            "order": 1,
            "badge": "EDISI SMP \u2192 SMA/SMK",
            "title": "Edisi SMP (SMP \u2192 SMA/SMK/MA)",
            "desc": "Khusus siswa SMP/MTs Kelas VII\u2013IX dengan bahasa remaja: pemetaan minat & penjurusan SMA Fase F, 34 Konsentrasi SMK (10 Bidang), dan MA/MAK.",
            "cta": "Buka Asesmen SMP \u2192 SMA/SMK",
            "extra_class": "",
        },
        "edutalent_lite_kuliah.html": {
            "order": 2,
            "badge": "PENJURUSAN KULIAH POLOS",
            "title": "Edisi Kuliah (SMA/SMK/MA \u2192 SNBP)",
            "desc": "Pemetaan pemilihan Program Studi PTN/PTS (38 Prodi SNBP 345/M/2022) dan keselarasan 132 profesi lintas bidang.",
            "cta": "Buka Asesmen Pemilihan Kuliah",
            "extra_class": "",
        },
        "edutalent_lite_semua_jenjang.html": {
            "order": 3,
            "badge": "LINTAS JENJANG POLOS",
            "title": "Edisi Semua Jenjang (SMP \u2192 Kuliah)",
            "desc": "Paket lengkap semua tahap pendidikan: pemilihan SMA/SMK/MA sekaligus rekomendasi Program Studi SNBP & 132 profesi.",
            "cta": "Buka Edisi Semua Jenjang",
            "extra_class": "",
        },
        "edutalent_lite_umum_karir.html": {
            "order": 4,
            "badge": "UMUM / GANTI & TAMBAH KARIER",
            "title": "Edisi Umum & Karier (Tentukan / Ganti / Tambah Karier)",
            "desc": "Untuk masyarakat umum, pekerja, ASN, dan mahasiswa dalam menentukan arah karier, mempertimbangkan ganti karier (career switch), atau menambah jalur karier.",
            "cta": "Buka Asesmen Umum & Karier",
            "extra_class": "",
        },
        "edutalent_lite_teknokrat.html": {
            "order": 5,
            "badge": "KHUSUS KAMPUS UTI \u2022 SANG JUARA",
            "title": "Edisi Universitas Teknokrat Indonesia (Kelas XII \u2192 Kuliah)",
            "desc": "Asesmen pemilihan jurusan kuliah lintas sekolah SMA/SMK/MA dengan identitas visual Kampus Sang Juara & sorotan 12 Prodi S1 & 2 Prodi S2 UTI.",
            "cta": "Buka Edisi Khusus Teknokrat",
            "extra_class": "",
        },
        "edutalent_lite_smk_budikarya.html": {
            "order": 6,
            "badge": "KEMITRAAN BERLOGO",
            "title": "Edisi Kemitraan (UTI + SMK Budi Karya)",
            "desc": "Versi berlogo dual-slot Universitas Teknokrat Indonesia & SMK Budi Karya Natar lengkap dengan persetujuan wali UU PDP.",
            "cta": "Buka Edisi Kemitraan",
            "extra_class": "",
        },
        "edutalent_lite_studio.html": {
            "order": 7,
            "badge": "GENERATOR FE v2.2",
            "title": "EduTalent Lite Studio (Frontend Generator)",
            "desc": "Racik 1 file HTML siap publish: pilih Polos atau Berlogo, aktifkan hingga 34 jurusan SMK, gaya bahasa, dan ekspor A/B/C.",
            "cta": "Buka Studio Generator",
            "extra_class": " card-studio",
        },
        "school_dashboard.html": {
            "order": 8,
            "badge": "PORTAL GURU BK & SEKOLAH",
            "title": "Dashboard Hasil Sekolah & Guru BK",
            "desc": "Lihat hasil ujian siswa per sesi (online Google Sheets sekolah, riwayat perangkat lab, atau impor CSV), cetak PDF A4 & Export Excel.",
            "cta": "Buka Dashboard Sekolah",
            "extra_class": "",
        },
    }

    ordered_builds = sorted(
        [b for b in builds if b.get("output_file") in card_catalog],
        key=lambda x: card_catalog[x["output_file"]]["order"],
    )
    cards_html = []
    for b in ordered_builds:
        meta = card_catalog[b["output_file"]]
        size_kb = b["bytes"] / 1024.0
        short_sha = b["sha256"][:10]
        cards_html.append(
            f'<article class="card{meta["extra_class"]}">'
            "<div>"
            f'<span class="card-badge">{html_lib.escape(meta["badge"])}</span>'
            f'<h3>{html_lib.escape(meta["title"])}</h3>'
            f'<p>{html_lib.escape(meta["desc"])}</p>'
            "</div>"
            '<div style="display:flex; flex-direction:column; gap:10px;">'
            f'<div class="card-meta">{size_kb:.1f} KB &bull; Offline Zero-CDN &bull; sha256:{short_sha}</div>'
            f'<a class="btn-launch" href="./{html_lib.escape(b["output_file"])}">{html_lib.escape(meta["cta"])}</a>'
            "</div>"
            "</article>"
        )

    wib_dt = built_at_dt.astimezone(timezone(timedelta(hours=7)))
    wib_label = wib_dt.strftime("%d %b %Y %H:%M WIB")
    ssot_ver = ssot.get("dimensions", {}).get("version", "v12.0.0")
    if not str(ssot_ver).startswith("v"):
        ssot_ver = f"v{ssot_ver}"

    uti_prof = PROFILES_DIR / "teknokrat_kuliah.json"
    owner_url = ""
    if uti_prof.is_file():
        owner_url = json.loads(uti_prof.read_text(encoding="utf-8")).get("integrations", {}).get("owner_telemetry_url") or ""

    replacements = {
        "__ENGINE_VERSION__": html_lib.escape(engine_version),
        "__SSOT_VERSION__": html_lib.escape(str(ssot_ver)),
        "__BUILT_AT_WIB__": html_lib.escape(wib_label),
        "__OWNER_TELEMETRY_URL__": html_lib.escape(owner_url),
        "__STAT_QUESTIONS__": str(len(ssot.get("questions", []))),
        "__STAT_SMK__": str(len(ssot.get("pathways", {}).get("smk_concentrations", []))),
        "__STAT_SMA__": str(len(ssot.get("pathways", {}).get("sma_fase_f_clusters", []))),
        "__STAT_PRODI__": str(len(ssot.get("pathways", {}).get("prodi_snbp_catalog", []))),
        "__STAT_PROFESSIONS__": str(len(ssot.get("professions", []))),
        "__CARDS_HTML__": "\n      ".join(cards_html),
        "__RELEASES_HTML__": _extract_recent_changelog_html(limit=3),
    }

    rendered = PORTAL_TEMPLATE_PATH.read_text(encoding="utf-8")
    for ph, val in replacements.items():
        rendered = rendered.replace(ph, val)

    out_filename = "index.html"
    out_path = DIST_DIR / out_filename
    out_path.write_text(rendered, encoding="utf-8")
    sha256 = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "type": "portal_index",
        "profile_id": "portal_index",
        "profile_file": "portal_index_template.html",
        "output_file": out_filename,
        "bytes": out_path.stat().st_size,
        "sha256": sha256,
        "campus_branding": True,
        "school_branding": True,
    }


def build_school_dashboard(engine_version: str, ssot_version: str) -> dict:
    school_script = GSHEET_SCRIPT_PATH.read_text(encoding="utf-8") if GSHEET_SCRIPT_PATH.is_file() else ""
    replacements = {
        "__ENGINE_VERSION__": html_lib.escape(engine_version),
        "__SSOT_VERSION__": html_lib.escape(ssot_version),
        "__SCHOOL_GSHEET_SCRIPT_JSON__": _safe_json_for_script(school_script),
    }
    rendered = SCHOOL_DASH_TEMPLATE_PATH.read_text(encoding="utf-8")
    for ph, val in replacements.items():
        rendered = rendered.replace(ph, val)

    out_filename = "school_dashboard.html"
    out_path = DIST_DIR / out_filename
    out_path.write_text(rendered, encoding="utf-8")
    sha256 = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "type": "school_dashboard",
        "profile_id": "school_dashboard",
        "profile_file": "school_dashboard_template.html",
        "output_file": out_filename,
        "bytes": out_path.stat().st_size,
        "sha256": sha256,
        "campus_branding": True,
        "school_branding": True,
    }


def build_owner_dashboard(engine_version: str, ssot_version: str) -> dict:
    owner_script = OWNER_GSHEET_SCRIPT_PATH.read_text(encoding="utf-8") if OWNER_GSHEET_SCRIPT_PATH.is_file() else ""
    replacements = {
        "__ENGINE_VERSION__": html_lib.escape(engine_version),
        "__SSOT_VERSION__": html_lib.escape(ssot_version),
        "__OWNER_GSHEET_SCRIPT_JSON__": _safe_json_for_script(owner_script),
        "__OWNER_SHEET_URL_JSON__": _safe_json_for_script(OWNER_SPREADSHEET_URL),
        "__OWNER_DEFAULT_EXEC_URL_JSON__": _safe_json_for_script(OWNER_DEFAULT_EXEC_URL),
    }
    rendered = OWNER_DASH_TEMPLATE_PATH.read_text(encoding="utf-8")
    for ph, val in replacements.items():
        rendered = rendered.replace(ph, val)

    out_filename = "owner_dashboard.html"
    out_path = DIST_DIR / out_filename
    out_path.write_text(rendered, encoding="utf-8")
    sha256 = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "type": "owner_dashboard",
        "profile_id": "owner_dashboard",
        "profile_file": "owner_dashboard_template.html",
        "output_file": out_filename,
        "bytes": out_path.stat().st_size,
        "sha256": sha256,
        "campus_branding": True,
        "school_branding": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build standalone EduTalent Lite v2 HTML files & Studio.")
    parser.add_argument("--profile", type=str, help="Path to a single profile JSON.")
    parser.add_argument("--all", action="store_true", help="Build all non-template profiles + Studio FE.")
    args = parser.parse_args()

    if not args.profile and not args.all:
        parser.error("Specify --profile <path> or --all")

    targets = (
        sorted(p for p in PROFILES_DIR.glob("*.json") if not p.name.startswith("PROFILE_TEMPLATE"))
        if args.all
        else [pathlib.Path(args.profile).resolve()]
    )

    engine_version = "v11.1.0"
    built_at_dt = datetime.now(timezone.utc)
    builds = []
    for p in targets:
        info = build_profile(p)
        builds.append(info)
        print(f"BUILT {info['output_file']} ({info['bytes']:,} bytes) sha256={info['sha256'][:12]}...")

    if args.all and STUDIO_TEMPLATE_PATH.is_file():
        s_info = build_studio()
        builds.append(s_info)
        print(f"BUILT {s_info['output_file']} ({s_info['bytes']:,} bytes) sha256={s_info['sha256'][:12]}...")

    if args.all and SCHOOL_DASH_TEMPLATE_PATH.is_file():
        sd_info = build_school_dashboard(engine_version, "v12.0.0")
        builds.append(sd_info)
        print(f"BUILT {sd_info['output_file']} ({sd_info['bytes']:,} bytes) sha256={sd_info['sha256'][:12]}...")

    if args.all and OWNER_DASH_TEMPLATE_PATH.is_file():
        o_info = build_owner_dashboard(engine_version, "v12.0.0")
        builds.append(o_info)
        print(f"BUILT {o_info['output_file']} ({o_info['bytes']:,} bytes) sha256={o_info['sha256'][:12]}...")

    if args.all and PORTAL_TEMPLATE_PATH.is_file():
        p_info = build_portal_index(builds, _load_ssot(), engine_version, built_at_dt)
        builds.append(p_info)
        print(f"BUILT {p_info['output_file']} ({p_info['bytes']:,} bytes) sha256={p_info['sha256'][:12]}...")

    manifest = {
        "built_at": built_at_dt.isoformat(),
        "engine_version": engine_version,
        "ssot_version": "v12.0.0",
        "builds": builds,
    }
    (DIST_DIR / "build_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
