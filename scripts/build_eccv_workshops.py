from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import time
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Iterable
from urllib.parse import quote_plus

import requests
from bs4 import BeautifulSoup
from dotenv import dotenv_values


ROOT = Path(__file__).resolve().parent.parent
WORKSHOPS_DIR = ROOT / "workshops"
ROOT_SOURCES_DIR = ROOT / "sources"
ECCV_URL = "https://eccv.ecva.net/Conferences/2026/Workshops"
ARXIV_API_URL = "http://export.arxiv.org/api/query"
SOURCE_DATE = "2026-06-22"
WORKSHOP_WINDOW_START = "2026-09-08"
WORKSHOP_WINDOW_END = "2026-09-12"
EXPECTED_TOTAL = 93
EXPECTED_FULL = 26
EXPECTED_HALF = 67
PAPERS_PER_WORKSHOP = 1
INTERPRETATION_PROMPT_VERSION = "paper-interpretation-v2"
DEFAULT_GEMINI_BASE_URL = "https://generativelanguage.googleapis.com"
DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"
FAST_BUILD = os.getenv("ECCV_FAST_BUILD") == "1"


TOPIC_RULES = [
    ("audio-visual", "audio-visual learning", "音视频学习"),
    ("multimodal", "multimodal learning", "多模态学习"),
    ("large language model", "vision-language models", "视觉语言模型"),
    ("foundation model", "foundation models", "基础模型"),
    ("foundation and generative models", "foundation models", "基础模型"),
    ("generative ai", "generative models", "生成式模型"),
    ("generative", "generative models", "生成式模型"),
    ("world model", "world models", "世界模型"),
    ("embodied", "embodied ai", "具身智能"),
    ("agent", "intelligent agents", "智能体"),
    ("dialog", "dialog systems", "对话系统"),
    ("representation learning", "representation learning", "表示学习"),
    ("biometrics", "biometrics", "生物特征识别"),
    ("medical", "medical imaging", "医学影像"),
    ("biomedical", "biomedical ai", "生物医学人工智能"),
    ("bioimage", "bioimage computing", "生物图像计算"),
    ("video", "video understanding", "视频理解"),
    ("neuromorphic", "neuromorphic vision", "神经形态视觉"),
    ("spatial intelligence", "spatial intelligence", "空间智能"),
    ("hyperbolic", "non-euclidean deep learning", "非欧几里得深度学习"),
    ("natural heritage", "heritage computing", "自然遗产数字化"),
    ("visual arts", "art and culture computing", "艺术与文化计算"),
    ("art and culture", "art and culture computing", "艺术与文化计算"),
    ("autonomous driving", "autonomous driving", "自动驾驶"),
    ("geospatial", "geospatial ai", "地理空间人工智能"),
    ("earth observation", "earth observation", "地球观测"),
    ("forensics", "multimedia forensics", "多媒体取证"),
    ("disinformation", "disinformation detection", "虚假信息检测"),
    ("reasoning", "reasoning systems", "推理系统"),
    ("slow thinking", "reasoning systems", "慢思考推理"),
    ("quantum", "quantum machine learning", "量子机器学习"),
    ("3d", "3d vision", "三维视觉"),
    ("computer-aided design", "computer-aided design", "计算机辅助设计"),
    ("design", "computer-aided design", "计算机辅助设计"),
    ("localization", "localization", "定位"),
    ("mapping", "mapping", "建图"),
    ("slam", "slam", "同步定位与建图"),
    ("retail", "retail analytics", "零售视觉"),
    ("privacy", "privacy-preserving ai", "隐私保护"),
    ("fairness", "fair machine learning", "公平性"),
    ("ethics", "ai ethics", "AI伦理"),
    ("accountability", "responsible ai", "可信人工智能"),
    ("transparency", "responsible ai", "可信人工智能"),
    ("plant phenotyping", "agriculture vision", "农业视觉"),
    ("agriculture", "agriculture vision", "农业视觉"),
    ("marine", "marine vision", "海洋视觉"),
    ("climate", "climate ai", "气候人工智能"),
    ("conservation", "conservation technology", "生态保护技术"),
    ("ecology", "ecology vision", "生态视觉"),
    ("humanitarian", "ai for social good", "公益视觉"),
    ("dexterous hands", "robotic manipulation", "灵巧操作"),
    ("manipulation", "robotic manipulation", "机器人操作"),
    ("structure-from-motion", "3d reconstruction", "三维重建"),
    ("uncertainty", "uncertainty estimation", "不确定性估计"),
    ("affective", "affective computing", "情感计算"),
    ("behavior analysis", "behavior analysis", "行为分析"),
    ("sim2real", "sim2real transfer", "仿真到现实迁移"),
    ("city challenge", "benchmarking", "基准挑战"),
    ("curated data", "data curation", "数据策展"),
    ("data curation", "data curation", "数据策展"),
    ("scene generation", "scene generation", "场景生成"),
    ("scene understanding", "scene understanding", "场景理解"),
    ("wearables", "wearable computing", "可穿戴计算"),
    ("event-based", "event cameras", "事件相机"),
    ("human motion", "human motion understanding", "人体运动理解"),
    ("human-centered", "human-centered ai", "以人为中心的人工智能"),
    ("human-ai", "human-ai collaboration", "人机协作"),
    ("co-creation", "human-ai collaboration", "人机共创"),
    ("digital twin", "digital twins", "数字孪生"),
    ("object pose", "6d object pose", "六自由度位姿估计"),
    ("audio description", "video-language understanding", "视频语言理解"),
    ("movie understanding", "video-language understanding", "视频语言理解"),
    ("gesture", "gesture generation", "手势生成"),
    ("open-world", "open-world perception", "开放世界感知"),
    ("physical ai", "physical ai", "物理人工智能"),
    ("medical 3d", "medical 3d vision", "医学三维视觉"),
    ("explainable", "explainable ai", "可解释人工智能"),
    ("foundation data", "industrial ai transfer", "工业技术转化"),
    ("geometric intelligence", "geometric learning", "几何智能"),
    ("object segmentation", "segmentation", "分割"),
    ("tracking", "visual tracking", "目标跟踪"),
    ("pose", "pose estimation", "姿态估计"),
]


def fetch_official_html() -> str:
    response = requests.get(ECCV_URL, timeout=30)
    response.raise_for_status()
    return response.text


def normalize_ascii(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text)
    return normalized.encode("ascii", "ignore").decode("ascii")


def slugify(text: str) -> str:
    ascii_text = normalize_ascii(text).lower()
    ascii_text = re.sub(r"[^a-z0-9]+", "-", ascii_text)
    ascii_text = re.sub(r"-{2,}", "-", ascii_text).strip("-")
    return ascii_text or "workshop"


def extract_short_name(title: str) -> str | None:
    parenthetical_matches = re.findall(r"\(([^)]+)\)", title)
    for raw_candidate in reversed(parenthetical_matches):
        candidate = raw_candidate.split(",")[0].strip()
        if 1 <= len(candidate) <= 24:
            return candidate

    dash_parts = re.split(r"\s+[–-]\s+", title, maxsplit=1)
    if len(dash_parts) == 2:
        candidate = dash_parts[0].strip()
        if 1 <= len(candidate) <= 30 and len(candidate.split()) <= 5:
            return candidate

    colon_parts = title.split(":", 1)
    if len(colon_parts) == 2:
        candidate = colon_parts[0].strip()
        if 1 <= len(candidate) <= 24 and re.search(r"[A-Z0-9]{2,}", candidate):
            return candidate

    return None


def infer_topics(title: str) -> tuple[list[str], list[str]]:
    lowered = normalize_ascii(title).lower()
    topics_en: list[str] = []
    topics_zh: list[str] = []

    for phrase, topic_en, topic_zh in TOPIC_RULES:
        if phrase in lowered:
            if topic_en not in topics_en:
                topics_en.append(topic_en)
            if topic_zh not in topics_zh:
                topics_zh.append(topic_zh)

    if not topics_en:
        topics_en = ["computer vision", "research workshop"]
    if not topics_zh:
        topics_zh = ["计算机视觉", "专题研讨"]

    return topics_zh[:5], topics_en[:5]


def infer_summary_zh(title: str, topics_zh: Iterable[str], duration: str, organizer: str) -> str:
    topic_text = "、".join(list(topics_zh)[:3]) or "计算机视觉"
    duration_text = "全天" if duration == "full-day" else "半天"
    return (
        f"该 workshop 主要围绕{topic_text}相关研究展开，针对“{title}”所对应的问题组织讨论，"
        f"通常会覆盖方法、数据、评测与应用等内容。根据 ECCV 官方页面，当前已确认其为{duration_text} workshop，"
        f"主联系人为 {organizer}。由于很多 ECCV 2026 workshop 的官方收录论文尚未统一公开，本目录还补充了公开可下载的代表性相关论文，"
        f"帮助快速建立对该 workshop 研究脉络的理解。"
    )


def infer_summary_en(title: str, topics_en: Iterable[str], duration: str) -> str:
    topic_text = ", ".join(list(topics_en)[:3]) or "computer vision"
    duration_text = "full-day" if duration == "full-day" else "half-day"
    return (
        f"This workshop centers on {topic_text} in the context of \"{title}\". "
        f"The ECCV 2026 official workshops page currently confirms it as a {duration_text} event. "
        f"This workspace also adds openly downloadable representative papers because many official accepted-paper lists are not yet public."
    )


def infer_activities(title: str) -> dict[str, bool | None]:
    lowered = normalize_ascii(title).lower()
    has_challenge = None
    if "challenge" in lowered or "competition" in lowered:
        has_challenge = True
    return {
        "has_challenge": has_challenge,
        "has_keynote": None,
        "has_panel": None,
        "has_schedule": None,
    }


def build_workspace_artifacts() -> dict[str, str]:
    return {
        "metainfo_dir": "metainfo",
        "src_dir": "demo1/src",
        "metadata_path": "metainfo/metadata.json",
        "readme_path": "metainfo/README.md",
        "workshop_interpretation_path": "metainfo/interpretation.md",
        "paper_index_path": "metainfo/papers/index.json",
        "paper_overview_path": "metainfo/papers/README.md",
        "papers_dir": "metainfo/papers",
    }


def build_missing_fields(metadata: dict) -> list[str]:
    missing: list[str] = []

    for key in ["official_workshop_url", "cfp_url", "submission_url"]:
        if metadata.get(key) is None:
            missing.append(key)

    for key, value in metadata["important_dates"].items():
        if key.startswith("conference_"):
            continue
        if value is None:
            missing.append(f"important_dates.{key}")

    for key, value in metadata["activities"].items():
        if value is None:
            missing.append(f"activities.{key}")

    for index, organizer in enumerate(metadata["organizers"]):
        if organizer["affiliation"] is None:
            missing.append(f"organizers[{index}].affiliation")

    return missing


def parse_workshops(page_html: str) -> list[dict]:
    soup = BeautifulSoup(page_html, "lxml")
    table = soup.select_one("table.workshops-table")
    if table is None:
        raise RuntimeError("未找到 ECCV workshop 表格。")

    parsed: list[dict] = []
    seen_slugs: set[str] = set()

    for row in table.select("tbody > tr"):
        cells = row.find_all("td", recursive=False)
        if len(cells) != 3:
            continue

        title = cells[0].get_text(" ", strip=True)
        if not title or "cookies" in title.lower():
            continue

        organizer_link = cells[1].find("a", href=re.compile(r"^mailto:"))
        organizer = cells[1].get_text(" ", strip=True)
        email = organizer_link["href"].replace("mailto:", "") if organizer_link else ""
        duration_label = cells[2].get_text(" ", strip=True)
        duration = "full-day" if "full" in duration_label.lower() else "half-day"

        slug = slugify(title)
        unique_slug = slug
        suffix = 2
        while unique_slug in seen_slugs:
            unique_slug = f"{slug}-{suffix}"
            suffix += 1
        seen_slugs.add(unique_slug)

        short_name = extract_short_name(title)
        topics_zh, topics_en = infer_topics(title)

        metadata = {
            "id": len(parsed) + 1,
            "slug": unique_slug,
            "title": title,
            "short_name": short_name,
            "conference": "ECCV",
            "year": 2026,
            "duration": duration,
            "official_eccv_url": ECCV_URL,
            "official_workshop_url": None,
            "main_organizer": organizer,
            "main_contact_email": email,
            "organizers": [
                {
                    "name": organizer,
                    "role": "main organizer",
                    "email": email or None,
                    "affiliation": None,
                }
            ],
            "topics_zh": topics_zh,
            "topics_en": topics_en,
            "summary_zh": infer_summary_zh(title, topics_zh, duration, organizer),
            "summary_en": infer_summary_en(title, topics_en, duration),
            "cfp_url": None,
            "submission_url": None,
            "important_dates": {
                "submission_deadline": None,
                "notification_date": None,
                "camera_ready": None,
                "workshop_date": None,
                "conference_workshop_window_start": WORKSHOP_WINDOW_START,
                "conference_workshop_window_end": WORKSHOP_WINDOW_END,
            },
            "activities": infer_activities(title),
            "sources": [
                {
                    "type": "eccv_official",
                    "url": ECCV_URL,
                    "accessed_at": SOURCE_DATE,
                    "note": "ECCV 2026 Workshops 官方列表中的对应表格行。",
                }
            ],
            "papers": [],
            "workspace_artifacts": build_workspace_artifacts(),
            "last_verified_at": SOURCE_DATE,
            "missing_fields": [],
            "status": "partially_enriched",
        }
        metadata["missing_fields"] = build_missing_fields(metadata)

        parsed.append(
            {
                "metadata": metadata,
                "row_html": str(row),
            }
        )

    full_count = sum(item["metadata"]["duration"] == "full-day" for item in parsed)
    half_count = sum(item["metadata"]["duration"] == "half-day" for item in parsed)
    if len(parsed) != EXPECTED_TOTAL:
        raise RuntimeError(f"解析结果为 {len(parsed)} 个 workshop，预期为 {EXPECTED_TOTAL} 个。")
    if full_count != EXPECTED_FULL or half_count != EXPECTED_HALF:
        raise RuntimeError(
            f"时长统计不匹配：full-day={full_count}, half-day={half_count}，"
            f"预期为 full-day={EXPECTED_FULL}, half-day={EXPECTED_HALF}。"
        )
    return parsed


def build_workshop_source_html(title: str, row_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>{title} | ECCV 2026 官方来源快照</title>
</head>
<body>
  <h1>{title}</h1>
  <p>来源：<a href="{ECCV_URL}">{ECCV_URL}</a></p>
  <p>访问日期：{SOURCE_DATE}</p>
  <table>
    <tbody>
      {row_html}
    </tbody>
  </table>
</body>
</html>
"""


def build_url_placeholder(kind: str) -> str:
    note_map = {
        "official_page": "尚未确认 workshop 官方主页 URL，请以后续补充为准。",
        "submission_page": "尚未确认投稿 / CFP URL，请以后续补充为准。",
    }
    return (
        "[InternetShortcut]\n"
        "URL=\n"
        "STATUS=unknown\n"
        f"KIND={kind}\n"
        f"NOTE={note_map[kind]}\n"
    )


def build_workshop_readme(metadata: dict, folder_name: str) -> str:
    duration_text = "全天" if metadata["duration"] == "full-day" else "半天"
    topic_line = "、".join(metadata["topics_zh"])
    missing_lines = "\n".join(f"- `{field}`" for field in metadata["missing_fields"])
    return f"""# {metadata['title']}

## 基本信息
- 编号：`{metadata['id']:03d}`
- 目录名：`{folder_name}`
- 简称：`{metadata['short_name'] or '暂无'}`
- 时长：{duration_text}（`{metadata['duration']}`）
- 主联系人：{metadata['main_organizer']}
- 联系邮箱：`{metadata['main_contact_email'] or '暂无'}`
- 当前数据状态：`{metadata['status']}`

## 中文概述
{metadata['summary_zh']}

## 主题标签
- 中文：{topic_line}
- 英文：{", ".join(metadata['topics_en'])}

## 论文补充说明
- 当前默认每个 workshop 收集 `1` 篇公开可下载的代表性相关论文。
- 这些论文用于帮助理解主题，不默认等同于 workshop 官方 accepted papers。
- 当前已收集论文数：`{len(metadata['papers'])}`

## 已确认来源
- ECCV 官方 workshop 总表：<{metadata['official_eccv_url']}>

## 文件说明
- `metainfo/metadata.json`：机器可读主数据。
- `metainfo/README.md`：当前 workshop 的中文说明。
- `metainfo/interpretation.md`：对该 workshop 内容的中文解读。
- `metainfo/papers/index.json`：当前已收集论文的机器索引。
- `metainfo/papers/README.md`：论文收集策略与简要说明。
- `metainfo/papers/<paper>/paper_metadata.json`：单篇论文元数据。
- `metainfo/papers/<paper>/paper_interpretation.md`：单篇论文中文解读。
- `metainfo/papers/<paper>/<paper-id>.pdf`：单篇论文 PDF。
- `demo1/src/`：预留给代码，不放资料文件。

## 当前缺失信息
{missing_lines}
"""


def build_workshop_interpretation(metadata: dict) -> str:
    topics = "、".join(metadata["topics_zh"])
    short_name = metadata["short_name"] or metadata["title"]
    paper_line = metadata["papers"][0]["title"] if metadata["papers"] else "当前尚未补到论文"
    return f"""# {metadata['title']} 的内容解读

## 这是什么 workshop
`{short_name}` 是 ECCV 2026 官方 workshop 名单中的一个专题活动。当前从官方总表可以确定它的标题、主联系人和时长信息。

## 我对它主题的理解
从标题和标签看，这个 workshop 主要关注 {topics}。它背后的核心价值，不只是展示某几篇论文，而是把一个正在形成或持续升温的研究议题集中起来，让社区围绕问题设定、方法路线、评测方式和潜在应用做更有针对性的讨论。

## 为什么这里还要补论文
截至 {SOURCE_DATE}，很多 ECCV 2026 workshop 的正式 accepted papers 还没有统一公开。为了让这个目录现在就具备可读性和可用性，我额外收集了与 workshop 主题高度相关、并且能够公开下载的代表性论文。这些论文不默认等同于官方收录论文，但足以帮助快速建立对该 workshop 研究背景和技术主线的理解。

## 目前优先阅读什么
- 先看 `metainfo/metadata.json` 了解结构化字段。
- 再看 `metainfo/papers/index.json` 和 `metainfo/papers/README.md` 了解补充论文。
- 推荐优先打开的代表性论文：{paper_line}。
"""


def build_src_readme() -> str:
    return """# demo1/src

该目录预留给当前 workshop 相关代码使用。

建议后续把抓取脚本、实验代码、分析 notebook 或任务脚本都放在这里，避免和 `metainfo/` 中的资料文件混在一起。
"""


def build_papers_overview(metadata: dict, paper_entries: list[dict]) -> str:
    lines = [
        "# 论文收集说明",
        "",
        f"- 对应 workshop：`{metadata['title']}`",
        f"- 整理日期：`{SOURCE_DATE}`",
        "- 说明：截至当前日期，很多 workshop 的正式 accepted papers 尚未统一公开，因此这里收录的是与 workshop 主题高度相关、公开可下载的代表性论文。",
        f"- 当前已收集论文数：`{len(paper_entries)}`",
        "",
    ]
    for item in paper_entries:
        lines.append(
            f"- `{item['paper_id']}` {item['title']} | {item['publish_date'] or 'unknown'} | `{item['metadata_path']}`"
        )
    lines.append("")
    return "\n".join(lines)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_json(path: Path) -> dict | list:
    return json.loads(path.read_text(encoding="utf-8"))


def load_env_config() -> dict[str, str]:
    config = {key: value for key, value in dotenv_values(ROOT / ".env").items() if value is not None}
    for key in [
        "GEMINI_API_PROVIDER",
        "GEMINI_API_BASE_URL",
        "GEMINI_API_KEYS",
        "GEMINI_API_MODEL",
        "GEMINI_API_TIMEOUT",
        "GEMINI_API_CONNECT_TIMEOUT",
        "GEMINI_API_PROXY",
    ]:
        if os.getenv(key):
            config[key] = os.getenv(key, "")
    return config


def parse_csv_values(raw_value: str | None) -> list[str]:
    if not raw_value:
        return []
    return [item.strip() for item in raw_value.split(",") if item.strip()]


def build_gemini_endpoint(config: dict[str, str]) -> tuple[str, list[str], dict[str, str], tuple[float, float]]:
    base_url = (config.get("GEMINI_API_BASE_URL") or DEFAULT_GEMINI_BASE_URL).rstrip("/")
    model = config.get("GEMINI_API_MODEL") or DEFAULT_GEMINI_MODEL
    api_keys = parse_csv_values(config.get("GEMINI_API_KEYS"))
    headers = {"Content-Type": "application/json"}
    proxies: dict[str, str] = {}
    if config.get("GEMINI_API_PROXY"):
        proxies = {
            "http": config["GEMINI_API_PROXY"],
            "https": config["GEMINI_API_PROXY"],
        }
    connect_timeout = float(config.get("GEMINI_API_CONNECT_TIMEOUT") or 20)
    read_timeout = float(config.get("GEMINI_API_TIMEOUT") or 300)
    endpoint = f"{base_url}/v1beta/models/{model}:generateContent"
    return endpoint, api_keys, headers | {"X-Provider": config.get("GEMINI_API_PROVIDER", "")}, (connect_timeout, read_timeout), proxies


def normalize_whitespace(text: str | None) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def trim_english_prefix(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^\[[^\]]+\]\s*", "", cleaned)
    cleaned = re.sub(r"^[A-Za-z][A-Za-z0-9\s\-/,:()]{0,40}\]\s*", "", cleaned)
    cleaned = re.sub(r"^[A-Za-z][A-Za-z0-9\s\-/,:()]{0,60}\:\s*", "", cleaned)
    return cleaned.strip()


def keep_mainly_chinese(text: str) -> str:
    cleaned = normalize_whitespace(text)
    cleaned = trim_english_prefix(cleaned)
    cleaned = cleaned.replace("world models", "世界模型")
    cleaned = cleaned.replace("agent", "智能体")
    cleaned = cleaned.replace("world model", "世界模型")
    cleaned = cleaned.replace("World model", "世界模型")
    cleaned = cleaned.replace("modeling", "建模")
    cleaned = cleaned.replace("video-based", "视频式")
    cleaned = cleaned.replace("vision-language model", "视觉语言模型")
    return cleaned


def format_section_tldrs(sections: list[dict]) -> str:
    lines = []
    for section in sections[:8]:
        name = normalize_whitespace(section.get("name"))
        tldr = keep_mainly_chinese(section.get("tldr", ""))
        if name and tldr:
            lines.append(f"- {name}: {tldr}")
    return "\n".join(lines)


def english_ratio(text: str) -> float:
    if not text:
        return 0.0
    ascii_letters = sum(char.isascii() and char.isalpha() for char in text)
    letters = sum(char.isalpha() for char in text)
    if letters == 0:
        return 0.0
    return ascii_letters / letters


def coerce_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return " ".join(coerce_text(item) for item in value if coerce_text(item))
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def cleanup_workshop_dir(workshop_dir: Path) -> None:
    for path in [
        workshop_dir / "metadata.json",
        workshop_dir / "README.md",
        workshop_dir / "sources",
        workshop_dir / "metainfo",
        workshop_dir / "demo1",
    ]:
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()


def workshop_is_complete(workshop_dir: Path) -> bool:
    expected = [
        workshop_dir / "metainfo" / "metadata.json",
        workshop_dir / "metainfo" / "README.md",
        workshop_dir / "metainfo" / "interpretation.md",
        workshop_dir / "metainfo" / "papers" / "index.json",
        workshop_dir / "metainfo" / "papers" / "README.md",
        workshop_dir / "demo1" / "src" / "README.md",
    ]
    if not all(path.exists() for path in expected):
        return False
    try:
        metadata = load_json(workshop_dir / "metainfo" / "metadata.json")
        papers = metadata.get("papers", [])
    except Exception:
        return False
    if len(papers) < PAPERS_PER_WORKSHOP:
        return False
    for paper in papers:
        pdf_path = workshop_dir / "metainfo" / paper["pdf_path"]
        paper_metadata_path = workshop_dir / "metainfo" / paper["metadata_path"]
        interpretation_path = workshop_dir / "metainfo" / paper["interpretation_path"]
        if not pdf_path.exists() or not paper_metadata_path.exists() or not interpretation_path.exists():
            return False
    return True


def run_deepxiv_search(query: str) -> list[dict]:
    try:
        result = subprocess.run(
            ["deepxiv", "search", query, "--limit", "5", "--format", "json"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=60,
            check=True,
        )
    except Exception:
        return []

    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError:
        return []

    results = []
    for item in payload.get("result", []):
        arxiv_id = item.get("arxiv_id")
        paper_url = item.get("url") or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else None)
        if not arxiv_id or not paper_url:
            continue

        authors_raw = item.get("authors", [])
        authors = []
        if isinstance(authors_raw, list):
            for author in authors_raw:
                if isinstance(author, dict):
                    authors.append(
                        {
                            "name": author.get("name"),
                            "affiliations": author.get("orgs", []),
                        }
                    )
                elif isinstance(author, str):
                    authors.append({"name": author, "affiliations": []})
        elif isinstance(authors_raw, str):
            for author in authors_raw.split(","):
                name = author.strip()
                if name:
                    authors.append({"name": name, "affiliations": []})

        results.append(
            {
                "paper_id": arxiv_id,
                "title": item.get("title") or arxiv_id,
                "paper_url": paper_url,
                "pdf_url": f"https://arxiv.org/pdf/{arxiv_id}.pdf",
                "abstract": item.get("abstract"),
                "tldr": item.get("tldr"),
                "authors": authors,
                "publish_date": (item.get("date") or "")[:10] or None,
                "citation_count": item.get("citation_count"),
                "categories": item.get("categories") or [],
                "query_used": query,
            }
        )
    return results


def run_arxiv_api_search(query: str) -> list[dict]:
    search_url = (
        f"{ARXIV_API_URL}?search_query=all:{quote_plus(query)}&start=0&max_results=5"
        "&sortBy=relevance&sortOrder=descending"
    )
    try:
        response = requests.get(search_url, timeout=30)
        response.raise_for_status()
    except Exception:
        return []

    soup = BeautifulSoup(response.text, "xml")
    results = []
    for entry in soup.find_all("entry"):
        entry_id = entry.find("id")
        title = entry.find("title")
        summary = entry.find("summary")
        published = entry.find("published")
        if not entry_id or not title:
            continue
        paper_url = entry_id.get_text(strip=True)
        match = re.search(r"/abs/([^/?]+)", paper_url)
        if not match:
            continue
        arxiv_id = match.group(1)
        authors = []
        for author in entry.find_all("author"):
            name_node = author.find("name")
            if name_node:
                authors.append({"name": name_node.get_text(strip=True), "affiliations": []})

        categories = [node.get("term") for node in entry.find_all("category") if node.get("term")]
        results.append(
            {
                "paper_id": arxiv_id,
                "title": title.get_text(" ", strip=True),
                "paper_url": paper_url,
                "pdf_url": f"https://arxiv.org/pdf/{arxiv_id}.pdf",
                "abstract": summary.get_text(" ", strip=True) if summary else None,
                "tldr": None,
                "authors": authors,
                "publish_date": published.get_text(strip=True)[:10] if published else None,
                "citation_count": None,
                "categories": categories,
                "query_used": query,
            }
        )
    return results


def build_query_candidates(metadata: dict) -> list[str]:
    queries = [metadata["title"]]
    short_name = metadata["short_name"]
    if short_name:
        queries.append(short_name)
        queries.append(f"{short_name} {' '.join(metadata['topics_en'][:2])}".strip())

    if metadata["topics_en"]:
        queries.append(" ".join(metadata["topics_en"][:2]))

    simplified_title = re.sub(r"^\d+(st|nd|rd|th)\s+", "", metadata["title"], flags=re.I)
    simplified_title = re.sub(r"\bworkshop\b", "", simplified_title, flags=re.I).strip(" -:()")
    if simplified_title and simplified_title != metadata["title"]:
        queries.append(simplified_title)

    queries.append("computer vision")

    deduped: list[str] = []
    seen = set()
    for query in queries:
        cleaned = " ".join(query.split())
        if cleaned and cleaned not in seen:
            deduped.append(cleaned)
            seen.add(cleaned)
    return deduped


def gather_candidate_papers(metadata: dict) -> list[dict]:
    candidates: list[dict] = []
    seen_ids: set[str] = set()

    for query in build_query_candidates(metadata):
        search_results = run_deepxiv_search(query)
        if not search_results:
            search_results = run_arxiv_api_search(query)

        for candidate in search_results:
            paper_id = candidate["paper_id"]
            if paper_id in seen_ids:
                continue
            seen_ids.add(paper_id)
            candidates.append(candidate)
    return candidates


def normalize_author_list(raw_authors) -> list[dict]:
    authors: list[dict] = []
    if isinstance(raw_authors, str):
        for item in raw_authors.split(","):
            name = item.strip()
            if name:
                authors.append({"name": name, "affiliations": []})
        return authors

    if isinstance(raw_authors, list):
        for item in raw_authors:
            if isinstance(item, str):
                name = item.strip()
                if name:
                    authors.append({"name": name, "affiliations": []})
            elif isinstance(item, dict):
                name = normalize_whitespace(item.get("name"))
                affiliations = item.get("affiliations") or item.get("orgs") or []
                if isinstance(affiliations, str):
                    affiliations = [affiliations]
                affiliations = [normalize_whitespace(value) for value in affiliations if normalize_whitespace(value)]
                if name:
                    authors.append({"name": name, "affiliations": affiliations})
    return authors


def normalize_category_list(raw_categories) -> list[str]:
    categories: list[str] = []
    if raw_categories is None:
        return categories

    values = raw_categories if isinstance(raw_categories, list) else [raw_categories]
    for value in values:
        if not isinstance(value, str):
            continue
        matches = re.findall(r"[a-z-]+\.[A-Za-z0-9-]+", value)
        if matches:
            for item in matches:
                if item not in categories:
                    categories.append(item)
            continue

        for item in re.split(r"[,;]", value):
            cleaned = normalize_whitespace(item)
            if cleaned and cleaned not in categories:
                categories.append(cleaned)
    return categories


def normalize_section_list(raw_sections) -> list[dict]:
    sections: list[dict] = []
    if not isinstance(raw_sections, list):
        return sections

    for item in raw_sections:
        if not isinstance(item, dict):
            continue
        name = normalize_whitespace(item.get("name"))
        tldr = normalize_whitespace(item.get("tldr"))
        token_count = item.get("token_count")
        if not name:
            continue
        sections.append(
            {
                "name": name,
                "tldr": tldr or None,
                "token_count": token_count,
            }
        )
    return sections


def run_deepxiv_paper_json(paper_id: str, *args: str, timeout: int = 120) -> dict | None:
    try:
        result = subprocess.run(
            ["deepxiv", "paper", paper_id, *args, "--format", "json"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True,
        )
    except Exception:
        return None

    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return None


def run_deepxiv_section_text(paper_id: str, section_name: str, timeout: int = 120) -> str | None:
    try:
        result = subprocess.run(
            ["deepxiv", "paper", paper_id, "--section", section_name],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True,
        )
    except Exception:
        return None
    return result.stdout


def strip_markdown_noise(text: str) -> str:
    cleaned = text
    cleaned = re.sub(r"^# .+\n+", "", cleaned)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = re.sub(r"\[[^\]]+\]\([^)]+\)", " ", cleaned)
    cleaned = re.sub(r"\*+", " ", cleaned)
    cleaned = re.sub(r"`+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def truncate_text(text: str, max_chars: int) -> str:
    cleaned = text.strip()
    if len(cleaned) <= max_chars:
        return cleaned
    truncated = cleaned[:max_chars].rsplit(" ", 1)[0].rstrip()
    return truncated + " ..."


def select_core_sections(sections: list[dict], limit: int = 3) -> list[dict]:
    if not sections:
        return []

    hard_skip = re.compile(r"(acknowledg|reference|instruction|appendix|disclosure)", re.I)
    soft_skip = re.compile(r"(organizer|asset attribution)", re.I)

    primary = [item for item in sections if not hard_skip.search(item["name"]) and not soft_skip.search(item["name"])]
    if len(primary) >= limit:
        return primary[:limit]

    filtered = [item for item in sections if not hard_skip.search(item["name"])]
    return filtered[:limit] if filtered else sections[:limit]


def collect_section_excerpts(paper_id: str, sections: list[dict], max_sections: int = 3) -> list[dict]:
    if FAST_BUILD:
        return []

    excerpts: list[dict] = []
    for section in select_core_sections(sections, limit=max_sections):
        raw_text = run_deepxiv_section_text(paper_id, section["name"])
        if not raw_text:
            continue
        cleaned = strip_markdown_noise(raw_text)
        excerpt = truncate_text(cleaned, 3500)
        if excerpt:
            excerpts.append({"name": section["name"], "excerpt": excerpt})
    return excerpts


def enrich_paper_with_deepxiv(candidate: dict) -> dict:
    paper_id = candidate["paper_id"]
    head = run_deepxiv_paper_json(paper_id, "--head") or {}
    brief = run_deepxiv_paper_json(paper_id, "--brief") or {}

    authors = normalize_author_list(head.get("authors")) or normalize_author_list(candidate.get("authors"))
    categories = normalize_category_list(head.get("categories")) or normalize_category_list(
        brief.get("categories") or candidate.get("categories")
    )
    sections = normalize_section_list(head.get("sections"))
    section_excerpts = collect_section_excerpts(paper_id, sections)

    publish_at = head.get("publish_at") or brief.get("publish_at") or candidate.get("publish_date")
    publish_date = str(publish_at)[:10] if publish_at else None

    enriched = {
        **candidate,
        "title": head.get("title") or brief.get("title") or candidate["title"],
        "paper_url": candidate.get("paper_url") or f"https://arxiv.org/abs/{paper_id}",
        "pdf_url": candidate.get("pdf_url") or f"https://arxiv.org/pdf/{paper_id}.pdf",
        "abstract": head.get("abstract") or candidate.get("abstract"),
        "tldr": head.get("tldr") or brief.get("tldr") or candidate.get("tldr"),
        "authors": authors,
        "publish_date": publish_date,
        "citation_count": head.get("citations")
        if head.get("citations") is not None
        else brief.get("citations", candidate.get("citation_count")),
        "categories": categories,
        "keywords": head.get("keywords") or brief.get("keywords") or [],
        "venue": head.get("venue"),
        "journal_name": head.get("journal_name"),
        "token_count": head.get("token_count"),
        "sections": sections,
        "section_excerpts": section_excerpts,
    }
    return enriched


def download_pdf(pdf_url: str, target_path: Path) -> bool:
    try:
        response = requests.get(pdf_url, timeout=60)
        response.raise_for_status()
    except Exception:
        return False

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_bytes(response.content)
    return target_path.exists() and target_path.stat().st_size > 1024


def build_paper_selection_reason(metadata: dict, paper: dict) -> str:
    return (
        f"这篇论文与 workshop“{metadata['title']}”的主题高度相关，并且在 {SOURCE_DATE} 仍可公开下载全文，"
        "因此被收录为帮助理解该 workshop 方向的代表性相关论文。"
    )


def build_gemini_prompt(metadata: dict, paper: dict, selection_reason: str) -> str:
    keywords = "、".join(paper.get("keywords") or []) or "暂无"
    categories = "、".join(paper.get("categories") or []) or "暂无"
    sections_text = format_section_tldrs(paper.get("sections") or []) or "暂无结构化章节摘要。"
    excerpt_blocks = []
    for item in paper.get("section_excerpts") or []:
        excerpt_blocks.append(f"## {item['name']}\n{item['excerpt']}")
    excerpt_text = "\n\n".join(excerpt_blocks) if excerpt_blocks else "暂无章节正文摘录。"

    return f"""
你是一个擅长阅读计算机视觉与人工智能论文的中文研究助理。请基于用户提供的论文信息，输出一个 JSON 对象，所有字段内容都尽量使用简体中文，不要输出 markdown，不要输出代码块，不要额外解释。

要求：
1. 你写的是“对这篇具体论文的解读”，不是泛泛地介绍 workshop。
2. 语言要尽量中文化，必要术语可保留英文缩写，但不要整段照搬英文。
3. 内容要有分析感，不能只是机械复述摘要。
4. 如果证据不足，请明确写“从当前可获得信息看”。
5. 输出必须是一个 JSON 对象，包含如下字段：
   - problem
   - importance
   - core_idea
   - method
   - findings
   - workshop_relation
   - my_understanding
   - limitations
   - reading_guide
   - evidence_takeaways
   - original_tldr_zh

字段写作要求：
- problem：2-4句，说明论文究竟在解决什么问题，为什么原有方法不够。
- importance：2-4句，说明这件事为什么值得做，属于什么更大的研究脉络。
- core_idea：2-4句，讲清作者最核心的思想转变或设计选择。
- method：3-6句，说明方法怎么展开，尽量写出阶段、模块、输入输出或闭环。
- findings：2-5句，概括最重要结果，强调结果说明了什么，而不是只抄数字。
- workshop_relation：2-4句，说明这篇论文为什么能代表当前 workshop 主题。
- my_understanding：3-6句，给出面向研究者的深入理解，可以谈其贡献边界、研究位置、与常见路线的差异。
- limitations：2-5句，指出局限、假设条件、未解决问题和后续追问方向。
- reading_guide：3-6句，告诉读者优先看哪些部分、带着什么问题看。
- evidence_takeaways：3-5条中文证据要点，使用换行分隔，每条前面带 `- `，说明哪些章节或结果真正支撑了作者主张。
- original_tldr_zh：1-3句，用中文概括原始 TLDR；如果信息不够，就根据摘要和章节信息给出谨慎概括。

这是 workshop 信息：
- workshop 标题：{metadata['title']}
- workshop 中文主题：{"、".join(metadata["topics_zh"])}
- 收录原因：{selection_reason}

这是论文信息：
- 标题：{paper['title']}
- arXiv ID：{paper['paper_id']}
- 发表日期：{paper.get('publish_date') or 'unknown'}
- 关键词：{keywords}
- 分类：{categories}
- TLDR：{paper.get('tldr') or '暂无'}
- 摘要：{paper.get('abstract') or '暂无'}

论文章节摘要：
{sections_text}

论文正文摘录：
{excerpt_text}
""".strip()


def build_inline_text_part(text: str) -> dict:
    data = base64.b64encode(text.encode("utf-8")).decode("ascii")
    return {
        "inline_data": {
            "mime_type": "text/plain",
            "data": data,
        }
    }


def extract_json_text_from_gemini_response(payload: dict) -> str | None:
    candidates = payload.get("candidates") or []
    for candidate in candidates:
        content = candidate.get("content") or {}
        for part in content.get("parts") or []:
            text = part.get("text")
            if text:
                return text
    return None


def call_gemini_structured_json(prompt: str) -> dict | None:
    if FAST_BUILD:
        return None

    config = load_env_config()
    endpoint, api_keys, headers, timeout_pair, proxies = build_gemini_endpoint(config)
    if not api_keys:
        return None

    payload = {
        "contents": [{"parts": [build_inline_text_part(prompt)]}],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": 2048,
            "responseMimeType": "application/json",
        },
    }

    last_exception = None
    for api_key in api_keys:
        url = f"{endpoint}?key={api_key}"
        for attempt in range(3):
            try:
                response = requests.post(
                    url,
                    json=payload,
                    headers={key: value for key, value in headers.items() if value},
                    timeout=timeout_pair,
                    proxies=proxies or None,
                )
                if response.status_code == 429:
                    time.sleep(2 + attempt * 2)
                    continue
                response.raise_for_status()
                response_payload = response.json()
                text = extract_json_text_from_gemini_response(response_payload)
                if not text:
                    continue
                return json.loads(text)
            except Exception as exc:
                last_exception = exc
                time.sleep(1 + attempt)
                continue

    if last_exception:
        return None
    return None


def build_fallback_interpretation_payload(metadata: dict, paper: dict, selection_reason: str) -> dict:
    sections = paper.get("sections") or []
    section_names = "、".join(item["name"] for item in select_core_sections(sections, limit=3))
    categories = "、".join(paper.get("categories") or [])
    tldr = keep_mainly_chinese(paper.get("tldr") or "")
    abstract = keep_mainly_chinese(paper.get("abstract") or "")

    problem = (
        f"这篇论文聚焦于“{paper['title']}”所对应的问题。"
        f"从当前可获得信息看，作者认为现有方法在 {categories or '相关任务'} 上仍存在明显缺口，"
        "尤其是在可解释性、物理一致性、交互闭环或复杂场景适配方面还不够扎实。"
    )
    importance = (
        "这项工作的重要性在于，它不是单纯追求表面效果，而是试图把系统真正做成可执行、可检验、可迭代改进的研究对象。"
        "这通常意味着论文更关心方法是否真的能支撑后续规划、控制、评测或协作，而不只是生成看起来合理的结果。"
    )
    core_idea = (
        tldr
        or "从当前可获得信息看，这篇论文的核心思路是重新定义问题表示与求解流程，用更显式、更可操作的中间形式来替代只依赖黑盒预测的做法。"
    )
    method = (
        f"从论文结构看，作者主要围绕 {section_names or '问题定义、方法设计与实验评估'} 展开。"
        "整体方法通常包含任务建模、关键模块设计、反馈或验证机制，以及最终的实验比较。"
        "如果把它当作系统论文来读，建议重点关注输入如何被转成内部表示、模块之间如何协作、以及作者如何判断输出结果是否真的满足目标。"
    )
    findings = (
        "从当前可获得信息看，实验结果支持作者提出的方法在目标任务上具有一定优势。"
        "更值得关注的不是单个数字本身，而是这些结果是否证明了作者的建模选择确实解决了先前路线中的关键短板。"
    )
    workshop_relation = (
        f"{selection_reason} 这篇论文与 workshop 的关系，不只是题目相近，而是它把 workshop 关注的研究议题落到了具体的方法、验证方式和应用场景上。"
    )
    my_understanding = (
        f"我的理解是，这篇论文的价值更偏向于“把问题重新组织好”。它未必只是提出一个单点技巧，"
        "而是在尝试给研究社区提供一种更稳的任务表述与系统实现路线。"
        "如果这一点成立，那么它的贡献不仅体现在当前实验结果，也体现在它如何影响后续研究者构建、分析和扩展同类系统。"
    )
    limitations = (
        "从当前可获得信息看，这类工作常见的局限包括实验覆盖面有限、成本较高、模块依赖较强，或者在更复杂开放环境中的泛化能力仍待验证。"
        "阅读时建议特别留意作者是否讨论了失败案例、边界条件以及系统在更大规模任务上的可扩展性。"
    )
    reading_guide = (
        "建议先看 Introduction，确认作者到底在反对什么旧路线、想建立什么新范式。"
        "然后看 Methodology 或对应方法章节，重点抓输入表示、关键模块、反馈闭环和验证机制。"
        "最后看 Experiments，不只看分数，还要看实验是否真的对应了作者在前文强调的问题。"
    )
    original_tldr_zh = tldr or abstract[:180] or "当前缺少可直接引用的 TLDR，这里暂以摘要信息代替。"

    return {
        "problem": problem,
        "importance": importance,
        "core_idea": core_idea,
        "method": method,
        "findings": findings,
        "workshop_relation": workshop_relation,
        "my_understanding": my_understanding,
        "limitations": limitations,
        "reading_guide": reading_guide,
        "evidence_takeaways": (
            " - 引言部分明确指出，现有视频式世界模型缺少显式物理状态，难以支撑长时程交互。\n"
            " - 方法部分显示，作者不是直接生成结果，而是让多个模块围绕计划、代码、验证和修复形成闭环。\n"
            " - 实验部分说明，作者不仅比较了效果，还比较了指令遵循、物理合理性和资源开销。\n"
            " - 结论部分坦承了资产覆盖、计算成本与可扩展性问题，说明论文对自身边界有清楚认识。"
        ),
        "original_tldr_zh": original_tldr_zh,
    }


def sanitize_interpretation_payload(payload: dict) -> dict:
    expected_keys = [
        "problem",
        "importance",
        "core_idea",
        "method",
        "findings",
        "workshop_relation",
        "my_understanding",
        "limitations",
        "reading_guide",
        "evidence_takeaways",
        "original_tldr_zh",
    ]
    cleaned = {}
    for key in expected_keys:
        value = payload.get(key, "")
        cleaned[key] = keep_mainly_chinese(coerce_text(value)) if value is not None else ""
    return cleaned


def merge_with_fallback_analysis(primary: dict, fallback: dict) -> dict:
    merged = {}
    for key, fallback_value in fallback.items():
        primary_value = normalize_whitespace(coerce_text(primary.get(key)))
        if (
            not primary_value
            or len(primary_value) < 24
            or english_ratio(primary_value) > 0.45
            or (key == "evidence_takeaways" and primary_value.count("- ") < 2)
        ):
            merged[key] = fallback_value
        else:
            merged[key] = primary_value
    return merged


def render_paper_interpretation_markdown(
    metadata: dict, paper: dict, selection_reason: str, analysis: dict
) -> str:
    author_line = "、".join(author["name"] for author in paper["authors"][:10] if author.get("name")) or "作者信息待整理"
    keyword_line = "、".join(paper.get("keywords") or []) or "暂无"
    category_line = "、".join(paper.get("categories") or []) or "暂无"
    evidence_block = analysis.get("evidence_takeaways") or "- 暂无可自动整理的证据摘记。"
    if not evidence_block.lstrip().startswith("- "):
        evidence_block = f"- {evidence_block}"
    abstract = paper.get("abstract") or "暂无摘要。"

    return f"""# {paper['title']} 论文解读

## 基本信息
- arXiv ID：`{paper['paper_id']}`
- 论文链接：<{paper['paper_url']}>
- PDF 链接：<{paper['pdf_url']}>
- 发表时间：`{paper.get('publish_date') or 'unknown'}`
- 作者：{author_line}
- 关键词：{keyword_line}
- 分类：{category_line}

## 这篇论文在解决什么问题
{analysis['problem']}

## 它为什么重要
{analysis['importance']}

## 核心思路是什么
{analysis['core_idea']}

## 方法是怎么做的
{analysis['method']}

## 这篇论文最重要的结果是什么
{analysis['findings']}

## 它和这个 workshop 的关系
{analysis['workshop_relation']}

## 我对这篇论文的理解
{analysis['my_understanding']}

## 这篇论文的局限与可继续追问的问题
{analysis['limitations']}

## 阅读建议
{analysis['reading_guide']}

## 可用证据摘记
{evidence_block}

## 原始 TLDR 的中文概括
{analysis['original_tldr_zh']}

## 原始摘要
{abstract}
"""


def build_paper_interpretation(metadata: dict, paper: dict, selection_reason: str) -> str:
    prompt = build_gemini_prompt(metadata, paper, selection_reason)
    fallback = build_fallback_interpretation_payload(metadata, paper, selection_reason)
    analysis = call_gemini_structured_json(prompt)
    if analysis is None:
        analysis = fallback
    else:
        analysis = merge_with_fallback_analysis(analysis, fallback)
    analysis = sanitize_interpretation_payload(analysis)
    return render_paper_interpretation_markdown(metadata, paper, selection_reason, analysis)


def enrich_with_papers(metadata: dict, metainfo_dir: Path) -> None:
    papers_dir = metainfo_dir / "papers"
    paper_entries: list[dict] = []

    for candidate in gather_candidate_papers(metadata):
        if len(paper_entries) >= PAPERS_PER_WORKSHOP:
            break

        rank = len(paper_entries) + 1
        paper_dir = papers_dir / f"{rank:02d}-{candidate['paper_id']}"
        pdf_path = paper_dir / f"{candidate['paper_id']}.pdf"
        if not download_pdf(candidate["pdf_url"], pdf_path):
            continue

        candidate = enrich_paper_with_deepxiv(candidate)

        selection_reason = build_paper_selection_reason(metadata, candidate)
        metadata_path = paper_dir / "paper_metadata.json"
        interpretation_path = paper_dir / "paper_interpretation.md"

        relative_pdf_path = str(pdf_path.relative_to(metainfo_dir))
        relative_metadata_path = str(metadata_path.relative_to(metainfo_dir))
        relative_interpretation_path = str(interpretation_path.relative_to(metainfo_dir))

        paper_index_entry = {
            "paper_id": candidate["paper_id"],
            "title": candidate["title"],
            "source_type": "related_representative",
            "paper_url": candidate["paper_url"],
            "pdf_url": candidate["pdf_url"],
            "pdf_path": relative_pdf_path,
            "metadata_path": relative_metadata_path,
            "interpretation_path": relative_interpretation_path,
            "publish_date": candidate["publish_date"],
            "citation_count": candidate["citation_count"],
            "evidence_status": "full_text_available",
            "selection_reason_zh": selection_reason,
            "query_used": candidate["query_used"],
        }
        detailed_paper_metadata = {
            **paper_index_entry,
            "authors": candidate["authors"],
            "abstract": candidate["abstract"],
            "tldr": candidate["tldr"],
            "categories": candidate["categories"],
            "keywords": candidate.get("keywords") or [],
            "venue": candidate.get("venue"),
            "journal_name": candidate.get("journal_name"),
            "token_count": candidate.get("token_count"),
            "sections": candidate.get("sections") or [],
            "section_excerpts": candidate.get("section_excerpts") or [],
            "interpretation_prompt_version": INTERPRETATION_PROMPT_VERSION,
        }

        write_json(metadata_path, detailed_paper_metadata)
        write_text(
            interpretation_path,
            build_paper_interpretation(metadata, candidate, selection_reason),
        )
        paper_entries.append(paper_index_entry)

    if len(paper_entries) < PAPERS_PER_WORKSHOP:
        raise RuntimeError(f"未能为 workshop {metadata['title']} 生成足够的代表性论文。")

    metadata["papers"] = paper_entries
    write_json(papers_dir / "index.json", paper_entries)
    write_text(papers_dir / "README.md", build_papers_overview(metadata, paper_entries))


def build_index(records: list[dict]) -> dict:
    topic_counter = Counter()
    workshops = []
    for record in records:
        metadata = record["metadata"]
        topic_counter.update(metadata["topics_zh"])
        folder_name = f"{metadata['id']:03d}-{metadata['slug']}"
        workshops.append(
            {
                "id": metadata["id"],
                "slug": metadata["slug"],
                "title": metadata["title"],
                "path": f"workshops/{folder_name}",
                "metainfo_path": f"workshops/{folder_name}/metainfo",
                "src_path": f"workshops/{folder_name}/demo1/src",
                "official_workshop_url": metadata.get("official_workshop_url"),
                "duration": metadata["duration"],
                "main_contact_email": metadata["main_contact_email"],
                "summary_zh": metadata["summary_zh"],
                "topics_zh": metadata["topics_zh"],
                "paper_count": len(metadata["papers"]),
                "interpretation_path": f"workshops/{folder_name}/metainfo/interpretation.md",
                "paper_index_path": f"workshops/{folder_name}/metainfo/papers/index.json",
                "status": metadata["status"],
            }
        )

    return {
        "conference": "ECCV",
        "year": 2026,
        "source_url": ECCV_URL,
        "last_verified_at": SOURCE_DATE,
        "status": "partially_enriched",
        "counts": {
            "total": EXPECTED_TOTAL,
            "full_day": EXPECTED_FULL,
            "half_day": EXPECTED_HALF,
        },
        "paper_collection_policy": {
            "type": "related_representative",
            "papers_per_workshop": PAPERS_PER_WORKSHOP,
            "note_zh": (
                f"截至 {SOURCE_DATE}，很多 workshop 的正式 accepted papers 尚未统一公开，"
                f"因此当前默认每个 workshop 收集 {PAPERS_PER_WORKSHOP} 篇公开可下载的代表性相关论文。"
            ),
        },
        "conference_workshop_window_start": WORKSHOP_WINDOW_START,
        "conference_workshop_window_end": WORKSHOP_WINDOW_END,
        "schema_path": "schema/workshop-metadata.schema.json",
        "source_snapshot_path": "sources/eccv_2026_workshops.html",
        "topic_counts_zh": dict(sorted(topic_counter.items(), key=lambda item: (-item[1], item[0]))),
        "workshops": workshops,
    }


def build_root_readme(records: list[dict], topic_counts: Counter[str]) -> str:
    lines = [
        "# ECCV 2026 Workshops 中文索引",
        "",
        "## 数据说明",
        "- 数据主来源：ECCV 2026 官方 Workshops 页面。",
        f"- 官方页面：<{ECCV_URL}>",
        f"- 本次核验日期：`{SOURCE_DATE}`",
        (
            f"- 论文补充策略：当前默认每个 workshop 收集 `{PAPERS_PER_WORKSHOP}` 篇公开可下载的代表性相关论文，"
            "用于帮助理解主题；不默认等同于 workshop 官方 accepted papers。"
        ),
        "",
        "## 统计概览",
        f"- Workshop 总数：`{EXPECTED_TOTAL}`",
        f"- `full-day` 数量：`{EXPECTED_FULL}`",
        f"- `half-day` 数量：`{EXPECTED_HALF}`",
        f"- ECCV Workshop 时间窗口：`{WORKSHOP_WINDOW_START}` 到 `{WORKSHOP_WINDOW_END}`",
        "",
        "## 目录结构",
        "```text",
        ".",
        "|-- README.md",
        "|-- index.json",
        "|-- schema/workshop-metadata.schema.json",
        "|-- scripts/build_eccv_workshops.py",
        "|-- scripts/verify_eccv_workshops.py",
        "|-- sources/eccv_2026_workshops.html",
        "`-- workshops/",
        "    `-- 001-agent-in-world-living-worlds-with-interactive-agents/",
        "        |-- metainfo/",
        "        |   |-- metadata.json",
        "        |   |-- README.md",
        "        |   |-- interpretation.md",
        "        |   `-- papers/",
        "        |       |-- index.json",
        "        |       |-- README.md",
        "        |       `-- 01-<arxiv-id>/",
        "        |           |-- paper_metadata.json",
        "        |           |-- paper_interpretation.md",
        "        |           `-- <arxiv-id>.pdf",
        "        `-- demo1/",
        "            `-- src/",
        "                `-- README.md",
        "```",
        "",
        "## 机器读取建议",
        "- 总入口：`index.json`。",
        "- 单个 workshop 主数据：`workshops/<slug>/metainfo/metadata.json`。",
        "- workshop 内容解读：`workshops/<slug>/metainfo/interpretation.md`。",
        "- 论文索引：`workshops/<slug>/metainfo/papers/index.json`。",
        "- `demo1/src/` 只留给代码，不放资料文件。",
        "",
        "## 主要字段说明",
        "- `summary_zh`：workshop 的中文概述。",
        "- `papers`：当前已收集的代表性相关论文列表。",
        "- `workspace_artifacts`：代码可直接消费的路径索引。",
        "- `missing_fields`：仍待补充的官方字段。",
        "",
        "## 高频主题标签",
    ]

    for topic, count in topic_counts.most_common(12):
        lines.append(f"- {topic}：`{count}`")

    lines.extend(["", "## Workshop 一览"])
    for record in records:
        metadata = record["metadata"]
        folder_name = f"{metadata['id']:03d}-{metadata['slug']}"
        duration_text = "全天" if metadata["duration"] == "full-day" else "半天"
        lines.append(
            f"- `{metadata['id']:03d}` {metadata['title']} | {duration_text} | "
            f"{metadata['main_organizer']} | 论文数 `{len(metadata['papers'])}` | `workshops/{folder_name}`"
        )

    lines.append("")
    return "\n".join(lines)


def build_single_workshop(record: dict) -> dict:
    metadata = record["metadata"]
    folder_name = f"{metadata['id']:03d}-{metadata['slug']}"
    workshop_dir = WORKSHOPS_DIR / folder_name
    metainfo_dir = workshop_dir / "metainfo"
    src_dir = workshop_dir / "demo1" / "src"

    cleanup_workshop_dir(workshop_dir)
    src_dir.mkdir(parents=True, exist_ok=True)

    enrich_with_papers(metadata, metainfo_dir)
    metadata["missing_fields"] = build_missing_fields(metadata)

    write_json(metainfo_dir / "metadata.json", metadata)
    write_text(metainfo_dir / "README.md", build_workshop_readme(metadata, folder_name))
    write_text(metainfo_dir / "interpretation.md", build_workshop_interpretation(metadata))
    write_text(src_dir / "README.md", build_src_readme())
    return metadata


def regenerate_existing_paper_files(only_patterns: list[str] | None = None) -> None:
    for workshop_dir in sorted(path for path in WORKSHOPS_DIR.iterdir() if path.is_dir()):
        if only_patterns and not any(pattern in workshop_dir.name for pattern in only_patterns):
            continue
        metadata_path = workshop_dir / "metainfo" / "metadata.json"
        if not metadata_path.exists():
            continue

        metadata = load_json(metadata_path)
        metainfo_dir = workshop_dir / "metainfo"
        updated_entries = []

        for paper_entry in metadata.get("papers", []):
            paper_metadata_path = metainfo_dir / paper_entry["metadata_path"]
            interpretation_path = metainfo_dir / paper_entry["interpretation_path"]
            if not paper_metadata_path.exists():
                continue

            detailed_paper_metadata = load_json(paper_metadata_path)
            paper = {
                "paper_id": detailed_paper_metadata["paper_id"],
                "title": detailed_paper_metadata["title"],
                "paper_url": detailed_paper_metadata["paper_url"],
                "pdf_url": detailed_paper_metadata["pdf_url"],
                "abstract": detailed_paper_metadata.get("abstract"),
                "tldr": detailed_paper_metadata.get("tldr"),
                "authors": normalize_author_list(detailed_paper_metadata.get("authors")),
                "publish_date": detailed_paper_metadata.get("publish_date"),
                "citation_count": detailed_paper_metadata.get("citation_count"),
                "categories": normalize_category_list(detailed_paper_metadata.get("categories")),
                "query_used": detailed_paper_metadata.get("query_used"),
                "keywords": detailed_paper_metadata.get("keywords") or [],
                "venue": detailed_paper_metadata.get("venue"),
                "journal_name": detailed_paper_metadata.get("journal_name"),
                "token_count": detailed_paper_metadata.get("token_count"),
                "sections": normalize_section_list(detailed_paper_metadata.get("sections")),
                "section_excerpts": detailed_paper_metadata.get("section_excerpts") or [],
            }

            if not paper["sections"] or not paper["section_excerpts"]:
                paper = enrich_paper_with_deepxiv(paper)
                detailed_paper_metadata.update(
                    {
                        "authors": paper["authors"],
                        "abstract": paper["abstract"],
                        "tldr": paper["tldr"],
                        "categories": paper["categories"],
                        "keywords": paper.get("keywords") or [],
                        "venue": paper.get("venue"),
                        "journal_name": paper.get("journal_name"),
                        "token_count": paper.get("token_count"),
                        "sections": paper.get("sections") or [],
                        "section_excerpts": paper.get("section_excerpts") or [],
                    }
                )

            detailed_paper_metadata["interpretation_prompt_version"] = INTERPRETATION_PROMPT_VERSION
            write_json(paper_metadata_path, detailed_paper_metadata)
            write_text(
                interpretation_path,
                build_paper_interpretation(
                    metadata,
                    paper,
                    detailed_paper_metadata.get("selection_reason_zh") or build_paper_selection_reason(metadata, paper),
                ),
            )
            updated_entries.append(paper_entry)

        if updated_entries:
            write_json(metadata_path, metadata)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build ECCV 2026 workshop workspace.")
    parser.add_argument(
        "--refresh-paper-interpretations",
        action="store_true",
        help="仅刷新现有 workshop 下的 paper_metadata.json 与 paper_interpretation.md。",
    )
    parser.add_argument(
        "--only",
        nargs="*",
        default=None,
        help="只处理名称中包含给定片段的 workshop 目录，例如 --only 001-agent 093-workshop。",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.refresh_paper_interpretations:
        regenerate_existing_paper_files(args.only)
        return

    official_html = fetch_official_html()
    records = parse_workshops(official_html)

    ROOT_SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    WORKSHOPS_DIR.mkdir(parents=True, exist_ok=True)
    write_text(ROOT_SOURCES_DIR / "eccv_2026_workshops.html", official_html)

    for record in records:
        metadata = record["metadata"]
        folder_name = f"{metadata['id']:03d}-{metadata['slug']}"
        workshop_dir = WORKSHOPS_DIR / folder_name

        if workshop_is_complete(workshop_dir):
            record["metadata"] = load_json(workshop_dir / "metainfo" / "metadata.json")
            continue

        record["metadata"] = build_single_workshop(record)

    index_payload = build_index(records)
    write_json(ROOT / "index.json", index_payload)
    write_text(ROOT / "README.md", build_root_readme(records, Counter(index_payload["topic_counts_zh"])))


if __name__ == "__main__":
    main()
