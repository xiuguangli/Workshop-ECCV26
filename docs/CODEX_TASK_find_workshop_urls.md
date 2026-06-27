# Task: Find Official Workshop URLs for ECCV 2026 Workshops

## Goal

Search the internet for the **official homepage URL** of each workshop listed below, verify the URL is accessible and corresponds to the **ECCV 2026** edition, then update the workshop's `metadata.json` and the root `index.json` accordingly.

---

## Background

This project tracks all 93 accepted workshops at ECCV 2026 (Malmö, Sweden, Sep 8–13). Each workshop has:
- An individual metadata file at `workshops/<folder>/metainfo/metadata.json`
- A corresponding entry in the root `index.json`

We have already found URLs for 46 workshops. The remaining **47 workshops** listed below still have `"official_workshop_url": null`.

---

## Workshops Needing URLs

Below are all workshops that still need their `official_workshop_url` field populated. For each one, you are given the workshop ID, title, main organizer, and contact email — use these as search clues.

```
ID   1: Agent in World: Living Worlds with Interactive Agents (organizer: Zhixiang Wang, wangzx1994@gmail.com)
ID   7: UniWorld: Universal Representations for Perception, Reasoning, and World Modeling (organizer: Wei-Hong Li, whli.bristol@gmail.com)
ID  16: Real-World Video Representation Learning (organizer: Estefania Talavera, e.talaveramartinez@utwente.nl)
ID  17: Workshop on Neuromorphic Vision (NeVi) (organizer: Federico Becattini, federico.becattini@unisi.it)
ID  24: The Path to Manufacturing: Evolving 3D Generation to Intelligent Computer-Aided Design (organizer: Chenyu Wang, chenyuwang@connect.hku.hk)
ID  25: Privacy-Preserving Visual Localization and Mapping (organizer: Torsten Sattler, torsten.sattler@cvut.cz)
ID  26: The 4th AI for Visual Arts Workshop and Challenges (AI4VA) (organizer: Deblina Bhattacharjee, db2466@bath.ac.uk)
ID  36: 3rd Workshop on Quantum Computer Vision and Machine Learning (QCVML) (organizer: Frances Yang, frances.yfy@gmail.com)
ID  40: 3rd International Workshop on Privacy-Preserving Computer Vision (organizer: Vivek Sharma, sharma.vivek@live.in)
ID  41: Privacy, Fairness, Accountability and Transparency in Computer Vision (PFATCV) (organizer: Fani Deligianni, fani.deligianni@glasgow.ac.uk)
ID  43: World Models in the Loop: Towards Application-Driven World Model Evaluation (organizer: Olaf Dünkel, oduenkel@mpi-inf.mpg.de)
ID  48: AI for Climate and Conservation (AICC) (organizer: Aleksis Pirinen, aleksis.pirinen@ri.se)
ID  49: 3rd Workshop on More Exploration, Less Exploitation (MELEX) (organizer: Vasileios Belagiannis, vasileios.belagiannis@fau.de)
ID  58: Efficient Visual Generation (EVG) (organizer: Shiqi Yang, shiqi.yang147.jp@gmail.com)
ID  61: CV4GOOD: Computer Vision for Humanitarian Action (organizer: Pier Luigi Dovesi, pier@thegoodailab.org)
ID  62: 3rd Neural SLAM Workshop (NeuSLAM) (organizer: Martin R. Oswald, m.r.oswald@uva.nl)
ID  63: 2nd Workshop on MUCG: Multimodal Large Language Models for Unified Comprehension and Generation (organizer: Shengqiong Wu, shengqiong.wu@cs.ox.ac.uk)
ID  64: Scalable 3D Scene Generation and 3D Geometric Scene Understanding (organizer: Miaomiao Liu, miaomiao.liu@anu.edu.au)
ID  65: How to Build Effective World Models for Embodied AI (organizer: Amir Rasouli, arasouli.ai@gmail.com)
ID  66: Women in Computer Vision (organizer: Supatta Viriyavisuthisakul, supatta.viri@gmail.com)
ID  67: Workshop on Embodied Multimodal Reasoning in Physical Environments (organizer: Shijie Li, Li_Shijie@a-star.edu.sg)
ID  68: Wild3D: 3D Modeling, Reconstruction, and Generation in the Wild (organizer: Wei-Chiu Ma, weichiu@cornell.edu)
ID  69: Recovering 6D Object Pose (organizer: Tomas Hodan, tom.hodan@gmail.com)
ID  70: Vision for Art and Culture (VISART) VIII (organizer: Stuart James, stuart.a.james@durham.ac.uk)
ID  71: Interactive Social Avatars with the 4th GENEA Gesture Generation Challenge (organizer: Joanna Materzyńska, jomat@meta.com)
ID  72: 3rd Workshop on Explainable CV (eXCV): Challenges and Opportunities in the Era of Foundation Models (organizer: Amin Parchami-Araghi, mparcham@mpi-inf.mpg.de)
ID  73: 2nd Workshop on Foundation Data for Industrial Tech Transfer (organizer: Yoshihiro Fukuhara, gatheluck@gmail.com)
ID  74: Workshop on Geometric Intelligence: From Vision to Scientific Discovery (organizer: Lennart Bastian, lbastian@ic.uc.uk)
ID  75: Wearables AI Workshop: Towards Building Real-time Multimodal Contextual Assistants (organizer: Seungwhan Moon, shanemoon@meta.com)
ID  76: 3D in the Era of World Models (organizer: Hanwen Jiang, hwjiang1510@gmail.com)
ID  77: OpenSUN3D: Workshop and Challenge on Open-World 3D Scene Understanding and Representations (organizer: Francis Engelmann, francis.engelmann@usi.ch)
ID  78: Physical AI: Understanding and Building the Physical World (organizer: Yushi Lan, lanyushi15@gmail.com)
ID  79: Multimodal Digital Agents Workshop (organizer: Piper Wolters, piperw@allenai.org)
ID  80: 3rd Workshop on Computer Vision for Ecology (organizer: Julia Chae, chaenayo@mit.edu)
ID  81: Human–Scene Interaction (HSI): Towards Scene-Aware Motion, Communication, and Embodied Agents (organizer: Anna Deichler, deichler@kth.se)
ID  82: Event-Based Multimodal Vision: Imaging, Perception, and Understanding (organizer: Hanyu Zhou, hyzhouboy@gmail.com)
ID  83: Human-inspired Computer Vision (organizer: Lucia Schiatti, lucia.schiatti@iit.it)
ID  84: Human Motion-Informed World Models and Socially Intelligent Action (organizer: Yufei Zhu, yufei.zhu@oru.se)
ID  85: Human Motion in Real-World and Clinical Setting – Benchmark and Challenge on Parkinsonian Gait (organizer: Babak Taati, taati@cs.toronto.edu)
ID  86: 3D Human Understanding (Third Edition) (organizer: Rawal Khirodkar, rawalkhirodkar@gmail.com)
ID  87: Medical Foundation Models and Benchmarks (organizer: Xiangteng He, xiangteng.he@ubc.ca)
ID  88: The 3rd Workshop and Challenge on Unlearning and Model Editing (U&ME) (organizer: Iacopo Masi, masi@di.uniroma1.it)
ID  89: Force-Grounded, Cross-View Articulated Manipulation (organizer: Zuria Bauer, zbauer@ethz.ch)
ID  90: ViLMa – 2nd Workshop on Visual Localization and Mapping: From Optimization to 3D Foundation Models (organizer: Niclas Zeller, niclas.zeller@h-ka.de)
ID  91: Visual Object Tracking and Segmentation Challenge VOTS2026 Workshop (organizer: Matej Kristan, matej.kristan@fri.uni-lj.si)
ID  92: SLoMO: Story-Level Movie Understanding and Audio Description (organizer: Junyu Xie, jyx@robots.ox.ac.uk)
ID  93: Workshop on Human-AI Co-Creation (organizer: Yiming Wang, ywang@fbk.eu)
```

---

## How to Search

For each workshop, try the following search strategies in order:

1. **Search by exact title**: `"<workshop title>" ECCV 2026`
2. **Search by short name** (if it has one, e.g., "ABAW", "UNCV"): `"<short_name>" ECCV 2026 workshop`
3. **Search by organizer name**: `"<organizer_name>" ECCV 2026 workshop`
4. **Common URL patterns** to try fetching directly:
   - `https://<short-name>.github.io/`
   - `https://<short-name>-eccv2026.github.io/`
   - `https://<short-name>-workshop.github.io/`

---

## How to Verify a URL

A URL is valid if **all** of the following are true:

1. The URL is **publicly accessible** (HTTP 200, no login redirect).
   - ⚠️ Google Sites pages (`sites.google.com/view/...`) sometimes redirect to a Google sign-in page. If the fetched HTML contains `<base href="https://accounts.google.com/v3/signin/"`, consider the page **non-public** and set URL to `null`.
2. The page content mentions **ECCV 2026** (or "European Conference on Computer Vision 2026").
3. The page content is clearly about **this specific workshop** (matches the title or topic).

If a URL redirects (e.g., `meta http-equiv="refresh"`), follow the redirect and verify the final target.

---

## How to Update Files

For each workshop where you find a valid URL:

### 1. Update `workshops/<folder>/metainfo/metadata.json`

- Set `"official_workshop_url"` to the verified URL string.
- Remove `"official_workshop_url"` from the `"missing_fields"` array.

**Example** — before:
```json
{
  "official_workshop_url": null,
  "missing_fields": [
    "official_workshop_url",
    "cfp_url",
    ...
  ]
}
```

After:
```json
{
  "official_workshop_url": "https://example-workshop.github.io/",
  "missing_fields": [
    "cfp_url",
    ...
  ]
}
```

### 2. Update root `index.json`

Find the corresponding entry in `index.json` (match by `"id"` field) and set `"official_workshop_url"` to the same URL.

### 3. Leave as `null` if no URL found

If you cannot find a publicly accessible, verified homepage for a workshop, do **NOT** make up a URL. Leave `"official_workshop_url": null` and keep `"official_workshop_url"` in the `"missing_fields"` array.

---

## Folder Name Convention

Each workshop folder is named as `<ID:03d>-<slug>`. For example:
- Workshop 61 → `workshops/061-cv4good-computer-vision-for-humanitarian-action/`
- Workshop 93 → `workshops/093-workshop-on-human-ai-co-creation/`

You can find the exact folder path from `index.json` → `"path"` field.

---

## Validation

After all updates, run:

```bash
python3 scripts/verify_eccv_workshops.py
```

It should print: `验证通过：目录结构、JSON schema、论文文件、数量统计和解读文件均正常。`

---

## Implementation Approach

You can write a Python script similar to the one below to batch-apply updates. First collect all `(id, url)` pairs you've verified, then run:

```python
#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path("/data/lxg/work/ECCVWorkShop26")
WORKSHOPS_DIR = ROOT / "workshops"
INDEX_PATH = ROOT / "index.json"

# Fill in verified URLs here. Only include workshops where you found a valid URL.
UPDATES = {
    # 61: "https://example.github.io/",
    # 62: "https://example2.github.io/",
    # ...
}

def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def main():
    # Update individual metadata files
    for wdir in sorted(WORKSHOPS_DIR.iterdir()):
        meta_path = wdir / "metainfo" / "metadata.json"
        if not meta_path.exists():
            continue
        meta = load_json(meta_path)
        wid = meta["id"]
        if wid not in UPDATES:
            continue
        url = UPDATES[wid]
        meta["official_workshop_url"] = url
        missing = meta.get("missing_fields", [])
        if "official_workshop_url" in missing:
            missing.remove("official_workshop_url")
        write_json(meta_path, meta)
        print(f"Updated metadata for workshop {wid}")

    # Update index.json
    index = load_json(INDEX_PATH)
    for item in index["workshops"]:
        if item["id"] in UPDATES:
            item["official_workshop_url"] = UPDATES[item["id"]]
    write_json(INDEX_PATH, index)
    print("Updated index.json")

if __name__ == "__main__":
    main()
```

---

## Notes

- The sandbox does NOT have internet access for `curl`/`wget`. Use whatever web search capability Codex provides.
- Process workshops in batches (e.g., 10 at a time) to avoid overwhelming context.
- Many workshops use GitHub Pages (`*.github.io`), Google Sites, or custom domains.
- Some workshops are new (1st edition) and may not have a homepage yet — that's OK, leave as `null`.
