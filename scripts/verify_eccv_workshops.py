from __future__ import annotations

import json
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parent.parent
WORKSHOPS_DIR = ROOT / "workshops"
INDEX_PATH = ROOT / "index.json"
SCHEMA_PATH = ROOT / "schema" / "workshop-metadata.schema.json"
EXPECTED_TOTAL = 93
EXPECTED_FULL = 26
EXPECTED_HALF = 67
EXPECTED_PAPERS_PER_WORKSHOP = 1
EXPECTED_CATEGORIES = 10


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    index_data = load_json(INDEX_PATH)
    schema = load_json(SCHEMA_PATH)

    category_dirs = sorted(path for path in WORKSHOPS_DIR.iterdir() if path.is_dir())
    assert len(category_dirs) == EXPECTED_CATEGORIES, (
        f"分类目录数量为 {len(category_dirs)}，预期为 {EXPECTED_CATEGORIES}。"
    )
    assert len(index_data["workshops"]) == EXPECTED_TOTAL, (
        f"index.json 中的 workshop 数量为 {len(index_data['workshops'])}，预期为 {EXPECTED_TOTAL}。"
    )
    assert len(index_data.get("categories", [])) == EXPECTED_CATEGORIES, (
        f"index.json 中的分类数量为 {len(index_data.get('categories', []))}，预期为 {EXPECTED_CATEGORIES}。"
    )

    full_count = 0
    half_count = 0
    total_papers = 0
    category_counts: dict[str, int] = {}

    for item in index_data["workshops"]:
        workshop_dir = ROOT / item["path"]
        assert workshop_dir.exists(), f"缺少目录：{workshop_dir}"
        assert workshop_dir.parent.parent == WORKSHOPS_DIR, (
            f"{workshop_dir} 不在 workshops/<category>/ 两级分类结构下。"
        )
        category = item.get("category")
        assert category and category.get("id"), f"{workshop_dir} 缺少 category 信息。"
        assert workshop_dir.parent.name == category["id"], (
            f"{workshop_dir} 的路径分类与 index.json category 不一致。"
        )
        category_counts[category["id"]] = category_counts.get(category["id"], 0) + 1

        metainfo_dir = workshop_dir / "metainfo"
        src_dir = workshop_dir / "demo1" / "src"
        metadata_path = metainfo_dir / "metadata.json"
        readme_path = metainfo_dir / "README.md"
        interpretation_path = metainfo_dir / "interpretation.md"
        papers_dir = metainfo_dir / "papers"
        paper_index_path = papers_dir / "index.json"
        paper_overview_path = papers_dir / "README.md"
        src_readme_path = src_dir / "README.md"

        for path in [
            metainfo_dir,
            src_dir,
            metadata_path,
            readme_path,
            interpretation_path,
            papers_dir,
            paper_index_path,
            paper_overview_path,
            src_readme_path,
        ]:
            assert path.exists(), f"缺少文件：{path}"

        for legacy in [
            workshop_dir / "metadata.json",
            workshop_dir / "README.md",
            workshop_dir / "sources",
        ]:
            assert not legacy.exists(), f"发现不应保留的旧结构：{legacy}"

        metadata = load_json(metadata_path)
        jsonschema.validate(metadata, schema)

        assert metadata["id"] == item["id"], f"{workshop_dir} 的 id 不一致。"
        assert metadata["slug"] == item["slug"], f"{workshop_dir} 的 slug 不一致。"
        assert metadata["title"] == item["title"], f"{workshop_dir} 的标题不一致。"
        assert metadata["duration"] == item["duration"], f"{workshop_dir} 的时长不一致。"
        assert metadata["summary_zh"].strip(), f"{workshop_dir} 的 summary_zh 为空。"
        assert metadata["main_contact_email"] == item["main_contact_email"], (
            f"{workshop_dir} 的主联系邮箱不一致。"
        )
        assert metadata["workspace_artifacts"]["metainfo_dir"] == "metainfo"
        assert metadata["workspace_artifacts"]["src_dir"] == "demo1/src"
        assert len(metadata["papers"]) >= EXPECTED_PAPERS_PER_WORKSHOP, (
            f"{workshop_dir} 的论文数量不足。"
        )

        paper_index = load_json(paper_index_path)
        assert len(paper_index) == len(metadata["papers"]), f"{workshop_dir} 的论文索引数量不一致。"

        readme_text = readme_path.read_text(encoding="utf-8")
        interpretation_text = interpretation_path.read_text(encoding="utf-8")
        assert metadata["title"] in readme_text, f"{workshop_dir} 的 README 未包含标题。"
        assert metadata["title"] in interpretation_text, f"{workshop_dir} 的解读未包含标题。"

        for paper in metadata["papers"]:
            paper_pdf_path = metainfo_dir / paper["pdf_path"]
            paper_metadata_path = metainfo_dir / paper["metadata_path"]
            paper_interpretation_path = metainfo_dir / paper["interpretation_path"]
            assert paper_pdf_path.exists(), f"缺少 PDF：{paper_pdf_path}"
            assert paper_metadata_path.exists(), f"缺少论文 metadata：{paper_metadata_path}"
            assert paper_interpretation_path.exists(), f"缺少论文解读：{paper_interpretation_path}"
            assert paper_pdf_path.stat().st_size > 1024, f"PDF 文件过小，可能下载失败：{paper_pdf_path}"

            single_paper_metadata = load_json(paper_metadata_path)
            assert single_paper_metadata["paper_id"] == paper["paper_id"], (
                f"{paper_metadata_path} 的 paper_id 不一致。"
            )
            assert single_paper_metadata["selection_reason_zh"].strip(), (
                f"{paper_metadata_path} 缺少 selection_reason_zh。"
            )

        total_papers += len(metadata["papers"])

        if metadata["duration"] == "full-day":
            full_count += 1
        elif metadata["duration"] == "half-day":
            half_count += 1

    assert full_count == EXPECTED_FULL, f"full-day 数量为 {full_count}，预期为 {EXPECTED_FULL}。"
    assert half_count == EXPECTED_HALF, f"half-day 数量为 {half_count}，预期为 {EXPECTED_HALF}。"
    assert index_data["counts"]["total"] == EXPECTED_TOTAL
    assert index_data["counts"]["full_day"] == EXPECTED_FULL
    assert index_data["counts"]["half_day"] == EXPECTED_HALF
    assert index_data.get("category_counts") == category_counts, "category_counts 与实际目录统计不一致。"
    for category in index_data.get("categories", []):
        assert category["workshop_count"] == category_counts.get(category["id"], 0), (
            f"分类 {category['id']} 的 workshop_count 与实际数量不一致。"
        )
    assert total_papers >= EXPECTED_TOTAL * EXPECTED_PAPERS_PER_WORKSHOP, "总论文数不足。"

    print("验证通过：目录结构、JSON schema、论文文件、数量统计和解读文件均正常。")


if __name__ == "__main__":
    main()
