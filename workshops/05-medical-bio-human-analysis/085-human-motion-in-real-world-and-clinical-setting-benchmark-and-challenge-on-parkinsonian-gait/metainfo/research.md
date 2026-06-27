# Human Motion in Real-World and Clinical Setting – Benchmark and Challenge on Parkinsonian Gait — ECCV 2026 Workshop Research

## 快速结论
MoCha 聚焦真实世界与临床场景中的人体运动理解，核心 benchmark/challenge 基于 CARE-PD 多站点匿名 SMPL 步态网格，要求模型从运动序列预测 Parkinsonian gait severity / UPDRS-III，并在额外未见临床站点上泛化。

## 基础信息
- ID：`085`
- Short name：`MoCha`
- Edition：`1`
- 官网：https://mocha.care-pd.ca/
- 投稿入口：https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/MoCha
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-07-08
- Notification：2026-07-25
- Camera-ready：2026-08-03
- Workshop：2026-09-09
- Deadline urgency：<2周（days_until=12）

## Tracks
- Proceedings Track (full paper)
- Non-Proceedings Track
- Parkinsonian Gait Benchmark and Challenge

## Challenge 信息
### Parkinsonian Gait Benchmark and Challenge
- 平台：CodaBench
- 截止：2026-08-15
- 任务：Predict Parkinsonian gait severity score (UPDRS-III) from privacy-preserving 3D gait motion sequences and generalize to unseen clinical sites.
- 输入：CARE-PD anonymized SMPL gait mesh sequences.
- 输出：Parkinsonian gait severity / UPDRS-III prediction or class label.
- 数据：CARE-PD
- 指标：Macro-F1
- Leaderboard/提交：https://mocha.care-pd.ca/leaderboard.html

## 投稿信息
- Format：Proceedings full papers up to 14 pages; non-proceedings extended abstracts 2-4 pages, short papers 4-7 pages, full papers up to 14 pages; ECCV style.
- Review：single-stage double-blind review without rebuttals
- Publication：ECCV workshop proceedings for Track 1; Track 2 non-archival
- Double blind：是
- Supplementary：是
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- Gerard Pons-Moll (University of Tübingen)
- Siyu Tang (ETH Zürich)
- Fabien Baradel (NAVER LABS Europe)
- Javier Romero (Reality Labs Research, Meta)
- R. James Cotton (Northwestern University & Shirley Ryan AbilityLab)
- Ehsan Adeli (Stanford University)

## 往届信息
- 暂无公开确认。

## 参与可行性
- 难度：中等偏高
- 计算资源：单卡到多卡
- 技术栈：3D human motion, clinical gait analysis, sequence modeling, domain generalization
- 数据可用性：CARE-PD released; CodaBench challenge evaluates hidden unseen sites
- Baseline：是
- 建议团队：3-4 人
- 预估投入：4-7 周

## 学生行动清单
- 先下载 CARE-PD 数据卡和 GitHub helper code，确认 SMPL 序列维度与标签形式。
- 重点做跨站点验证和 domain shift 处理；leaderboard 主指标 Macro-F1。

## Gaps
- Challenge team limit、daily submission limit、dataset license 和官方 baseline score 未公开。

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、半天时长与主联系人。
- official_workshop: <https://mocha.care-pd.ca/> — 官网确认日期、奖金、主题、challenge、CFP、schedule、speakers 和 organizers。
- challenge_page: <https://mocha.care-pd.ca/challenge.html> — Challenge instructions 确认 CARE-PD、任务、输入、Macro-F1 和 CodaBench 提交。
- openreview: <https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/MoCha> — OpenReview group 确认投稿入口。
