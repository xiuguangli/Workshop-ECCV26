# ECCV 2026 Workshop Research Task

## 目标
按照 `index.json` 里的 `workshops` 列表，研究每个 workshop 的公开信息，并把结果整理成结构化研究资料。

> **执行顺序**：不再严格按 `id` 顺序。改为**按优先级分组执行**（见下方"研究优先级"章节），优先研究有 challenge/competition 的 workshop。

## 研究方式
- 只使用内置网络搜索/网页工具完成核验。
- 不使用固定路线爬虫脚本。
- 只记录**公开可访问**且**能够明确对应 ECCV 2026 workshop** 的信息。
- 不确定的内容保持空值，不猜测、不补造。

## 研究优先级

> ⚠️ 当前日期 2026-06 底，ECCV 会议 2026-09-08 到 2026-09-12。很多 challenge deadline 可能在 7-8 月，时间紧迫。

### P0 — 最高优先级：有 challenge/competition/benchmark 的 workshop
标题中含 challenge/competition/benchmark 或已知有比赛的 workshop，需要**最先且最深入**研究：

| ID | Workshop 名称 | 关键词 |
|----|--------------|--------|
| 11 | BEAM 2 | Benchmarking |
| 26 | AI4VA | Challenge |
| 44 | Perception Test | Challenge |
| 55 | ABAW 11th | Competition |
| 56 | AI City Challenge 10th | Challenge |
| 69 | Recovering 6D Object Pose | Challenge |
| 71 | GENEA Challenge 4th | Challenge |
| 77 | OpenSUN3D | Challenge |
| 85 | Parkinsonian Gait | Benchmark + Challenge |
| 87 | Medical Foundation Models | Benchmarks |
| 88 | U&ME 3rd | Challenge |
| 91 | VOTS2026 | Challenge |

> 还需在研究过程中发现更多「标题不含但实际有 challenge」的 workshop，动态加入此列表。

### P1 — 高优先级：接受论文投稿且 deadline 未过的 workshop
### P2 — 一般优先级：其余 workshop

---

## 每个 Workshop 要收集的信息

### 1. Workshop 基础信息
- 标题、简称、届次（`edition_number`）、年份
- official workshop URL
- ECCV 官方列表链接
- 日期、地点、半天/全天
- 主联系人、组织者、组织者 affiliation

### 2. Workshop 内容信息
- 这个 workshop 主要研究什么
- 关键词 / 主题标签
- 它和 ECCV 主会的关系
- 今年最重要的研究方向

### 3. Tracks / Challenges / Prizes
- 是否有 track
- 每个 track 的独立页面
- 是否有 challenge
- challenge 的任务定义
- 输入是什么，输出是什么
- 评测指标是什么
- 是否有奖金、奖金金额、名次对应奖励

### 4. Challenge 详细信息（新增 — P0 workshop 必填）
对于每个 challenge，需要额外收集：

```
challenge_name          — challenge 名称
challenge_url           — challenge 独立页面
platform                — 比赛平台 (CodaLab / EvalAI / 自建 / 其他)
registration_url        — 注册链接
registration_deadline   — 注册截止日期
submission_deadline     — 提交截止日期
max_submissions_per_day — 每天最多提交次数
team_limit              — 队伍人数限制
dataset:
  name                  — 数据集名称
  download_url          — 下载链接
  size                  — 数据集大小
  format                — 数据格式 (e.g., PNG, COCO JSON, NIfTI)
  license               — 数据集许可证
  requires_application  — 是否需要申请才能获取
evaluation:
  metrics               — 评测指标列表
  evaluation_server_url — 评测服务器
  test_set_availability — 测试集可用性 (public / hidden / submission-based)
baseline:
  code_url              — baseline 代码仓库
  paper_url             — baseline 论文
  performance           — baseline 在评测指标上的表现
leaderboard_url         — 排行榜链接
prizes:
  has_prize             — 是否有奖金
  total_amount          — 奖金总额
  breakdown             — 各名次奖金分配
rules_url               — 比赛规则页面
```

### 5. 往届信息（新增 — 有往届的 workshop）
对于非首届的 workshop（如 "11th"、"3rd"、"4th" 等），收集：

```
edition_number          — 第几届
previous_editions       — 往届链接列表 [{year, url}]
previous_winners        — 往届获奖方案 [{year, team, method, code_url, paper_url}]
previous_top_scores     — 往届最佳成绩 [{year, metric, value}]
trend_analysis          — 方法趋势（如: CNN → Transformer → Foundation Model）
```

### 6. 相关论文
- workshop 官方提到的论文
- benchmark / challenge 的源论文
- baseline / 方法论文
- 特邀报告相关论文

### 7. 论文解读
如果论文是 benchmark / challenge / task 提出论文，需要额外说明：
- `task_name`
- `task_purpose`
- `task_input`
- `task_output`
- `evaluation_metric`
- `prize`（如果有）

### 8. 论文投稿信息（新增）
如果 workshop 接受论文投稿，收集：

```
paper_submission_format  — 投稿格式 (ECCV format? 页数限制?)
review_type              — 审稿方式 (peer review / 组织者审核 / extended abstract)
publication_venue        — 论文集出版方 (ECCVW proceedings? Springer? PMLR?)
double_blind             — 是否双盲
supplementary_allowed    — 是否允许补充材料
arxiv_policy             — 是否允许预发布到 arXiv
```

### 9. Keynote / Invited Speaker（新增）
收集受邀报告人信息：

```
keynotes:
  - speaker_name        — 演讲者姓名
    affiliation         — 所属机构
    talk_title          — 报告题目
    speaker_homepage    — 个人主页
```

### 10. 参赛可行性评估（新增 — P0 workshop 必填）
对于有 challenge 的 workshop，评估：

```
participation_difficulty    — 入门难度 (低/中/高)
required_compute            — 预估所需计算资源 (单卡 / 多卡 / 集群)
required_expertise          — 需要的技术栈列表
data_availability           — 数据可用性 (公开下载 / 需申请 / 需签协议)
baseline_availability       — 是否有官方 baseline 代码
team_size_recommendation    — 建议团队规模
estimated_time_investment   — 预估投入时间
registration_required       — 是否需要单独注册
registration_url            — 比赛注册链接
deadline_urgency            — 紧急程度 (已过期 / <2周 / <1月 / >1月 / 未知)
days_until_deadline         — 距离截止天数 (可为 null)
is_deadline_passed          — 是否已过期
```

### 11. 相关资源
- 官网
- CFP
- submission 页面
- OpenReview
- GitHub / dataset / leaderboard
- 视频、slides、公告页

---

## 保存格式
建议每个 workshop 生成两份文件：
- `metainfo/research.json`
- `metainfo/research.md`

其中 `research.json` 放结构化信息，`research.md` 放人类可读总结。

## 建议字段模板
- `workshop_id`
- `title`
- `short_name`
- `edition_number`
- `official_workshop_url`
- `official_eccv_workshop_page`
- `duration`
- `location`
- `organizers`
- `important_dates`
- `deadline_urgency`
- `tracks`
- `challenges`
- `challenge_details`（含 dataset, evaluation, baseline, leaderboard）
- `prizes`
- `related_resources`
- `papers`
- `paper_submission_info`（format, page limit, review type）
- `keynotes`
- `previous_editions`
- `participation_feasibility`（difficulty, compute, expertise, data）
- `source_log`
- `gaps`
- `student_action_items`（注册、下载数据、跑 baseline 等 TODO）

## 证据标准
优先级从高到低：
1. workshop 官方主页
2. ECCV 官方 workshop 列表
3. OpenReview
4. 组织者主页
5. 论文原文 / arXiv
6. 其他公开公告页

如果页面无法证明它是 ECCV 2026 的官方 workshop 页面，或者页面有登录/跳转问题，就不要写成确定值。

---

## 学生快速行动指南

对于每个有 challenge 的 workshop，额外整理一份行动清单：

```
☐ 确认 deadline 是否还来得及
☐ 注册比赛平台账号
☐ 下载/申请数据集
☐ 跑通 baseline 代码
☐ 阅读往届 Top 方案（如有往届）
☐ 评估自己的技术栈匹配度
☐ 确定团队成员分工
☐ 制定参赛时间表
```

---

## 数据回写规则

收集到的信息**不能只放在 `research.json` / `research.md` 里**，必须同步回写到已有的项目文件中，保持数据一致性。

### 回写目标一览

| 收集到的信息 | 回写到 | 具体字段 |
|------------|-------|---------|
| Workshop 日期 | `metadata.json` | `important_dates.workshop_date` |
| 论文提交截止日期 | `metadata.json` | `important_dates.submission_deadline` |
| 通知日期 | `metadata.json` | `important_dates.notification_date` |
| Camera-ready 截止 | `metadata.json` | `important_dates.camera_ready` |
| CFP 链接 | `metadata.json` | `cfp_url` |
| 投稿链接 | `metadata.json` | `submission_url` |
| 是否有 challenge | `metadata.json` | `activities.has_challenge` |
| 是否有 keynote | `metadata.json` | `activities.has_keynote` |
| 是否有 panel | `metadata.json` | `activities.has_panel` |
| 是否有 schedule | `metadata.json` | `activities.has_schedule` |
| 组织者 affiliation | `metadata.json` | `organizers[].affiliation` |
| 访问了的来源 | `metadata.json` | `sources[]` (追加) |
| 中文概述（改进版） | `metadata.json` | `summary_zh` |
| 英文概述（改进版） | `metadata.json` | `summary_en` |
| 英文主题标签 | `metadata.json` | `topics_en[]` |
| 中文主题标签 | `metadata.json` | `topics_zh[]` |

### Schema 约束

> ⚠️ 当前 `metadata.json` 的 schema（[workshop-metadata.schema.json](schema/workshop-metadata.schema.json)）设定了 `additionalProperties: false`，因此以下**新增字段不能直接写入 `metadata.json`**，需要放在 `research.json` 中：
> - `challenge_details`（比赛详细信息）
> - `previous_editions`（往届信息）
> - `keynotes`（受邀报告人列表）
> - `paper_submission_info`（投稿格式信息）
> - `participation_feasibility`（参赛可行性评估）
> - `student_action_items`（行动清单）
>
> 如果后续需要将这些字段也纳入 `metadata.json`，应**先更新 schema 文件**，再回写数据。

### 回写操作流程（每个 workshop）

#### Step 1. 更新 `metainfo/metadata.json`

对于 schema 内已定义的字段，直接写入：
```python
# 示例：填充 important_dates
meta["important_dates"]["submission_deadline"] = "2026-08-15"
meta["important_dates"]["workshop_date"] = "2026-09-09"

# 示例：填充 activities
meta["activities"]["has_challenge"] = True
meta["activities"]["has_keynote"] = True

# 示例：追加 source
meta["sources"].append({
    "type": "official_workshop",
    "url": "https://workshop.example.com/",
    "accessed_at": "2026-06-26",
    "note": "Workshop 官方主页，确认了 challenge、日期、组织者信息。"
})
```

#### Step 2. 更新 `missing_fields` 和 `status`

每填充一个字段，必须同步：
1. 从 `missing_fields` 数组中**移除**对应条目
2. 如果所有 `missing_fields` 都已清空，将 `status` 改为 `"enriched"`
3. 更新 `last_verified_at` 为当前日期

```python
# 填了 submission_deadline 后
if "important_dates.submission_deadline" in meta["missing_fields"]:
    meta["missing_fields"].remove("important_dates.submission_deadline")

# 全部填完后
if len(meta["missing_fields"]) == 0:
    meta["status"] = "enriched"

meta["last_verified_at"] = "2026-06-26"
```

#### Step 3. 生成/更新 `metainfo/research.json`

将 schema 外的扩展字段写入此文件（新增字段不影响 schema 校验）：
```json
{
  "workshop_id": 85,
  "edition_number": 1,
  "challenge_details": [ ... ],
  "previous_editions": [ ... ],
  "keynotes": [ ... ],
  "paper_submission_info": { ... },
  "participation_feasibility": { ... },
  "student_action_items": [ ... ],
  "deadline_urgency": "可参赛",
  "days_until_deadline": 50,
  "last_updated": "2026-06-26"
}
```

#### Step 4. 更新 `metainfo/research.md`

生成/更新人类可读总结，包含研究发现的所有信息。

#### Step 5. 更新 `metainfo/interpretation.md`

用研究到的实际内容替换模板化文字，写入真实的 workshop 解读。

#### Step 6. 更新 `metainfo/README.md`

同步更新"当前缺失信息"列表和"中文概述"。

#### Step 7. 同步 `index.json`

`index.json` 中每个 workshop 条目的以下字段需要同步更新：
```python
index_entry["official_workshop_url"] = meta["official_workshop_url"]
index_entry["summary_zh"] = meta["summary_zh"]
index_entry["topics_zh"] = meta["topics_zh"]
index_entry["status"] = meta["status"]
```

#### Step 8. 校验

更新完后运行验证脚本确认 schema 合规：
```bash
python3 scripts/verify_eccv_workshops.py
```

### 回写示例

以 VOTS2026 (ID 91) 为例，研究后应产生以下文件变更：

```
workshops/091-visual-object-tracking-and-segmentation-challenge-vots2026-workshop/
├── metainfo/
│   ├── metadata.json         ← 更新 important_dates, activities, sources
│   ├── README.md             ← 更新缺失信息列表
│   ├── interpretation.md     ← 更新为真实解读
│   ├── research.json         ← 新增，放 challenge_details, participation_feasibility
│   └── research.md           ← 新增，放人类可读研究总结
index.json                    ← 同步更新对应条目
```

---

## 决策支持输出

研究完成后，应生成以下汇总文件：

### 1. `DEADLINE_OVERVIEW.md` — 截止日期总览
所有 workshop 的 deadline 按时间排序，标注紧急度。

### 2. `CHALLENGE_MATRIX.md` — 比赛决策矩阵
按以下维度对所有有 challenge 的 workshop 进行横向对比：
- 主题方向
- 难度
- 算力需求
- 奖金
- 数据可用性
- baseline 可用性
- deadline

### 3. `TOPIC_RECOMMENDATIONS.md` — 按主题推荐
按研究方向分组（3D vision、embodied AI、medical imaging 等），推荐最相关的 workshop。

---

## 额外说明
- 之前已经清空了所有 workshop 的 `metainfo/papers` 目录内容，但保留了目录本身。
- 后续如需继续整理 workshop 信息，可以直接按本文件的模板往下做。
- 研究过程中发现新的有 challenge 的 workshop，应立即提升其优先级到 P0。
