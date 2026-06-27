# ECCV 2026 Workshops 中文索引

## 数据说明
- 数据主来源：ECCV 2026 官方 Workshops 页面。
- 官方页面：<https://eccv.ecva.net/Conferences/2026/Workshops>
- 本次核验日期：`2026-06-26`
- 论文补充策略：当前默认每个 workshop 收集 `1` 篇公开可下载的代表性相关论文，用于帮助理解主题；不默认等同于 workshop 官方 accepted papers。

## 统计概览
- Workshop 总数：`93`
- `full-day` 数量：`26`
- `half-day` 数量：`67`
- ECCV Workshop 时间窗口：`2026-09-08` 到 `2026-09-12`

## 目录结构
```text
.
|-- README.md
|-- index.json
|-- schema/workshop-metadata.schema.json
|-- scripts/build_eccv_workshops.py
|-- scripts/verify_eccv_workshops.py
|-- sources/eccv_2026_workshops.html
`-- workshops/
    `-- 001-agent-in-world-living-worlds-with-interactive-agents/
        |-- metainfo/
        |   |-- metadata.json
        |   |-- README.md
        |   |-- interpretation.md
        |   `-- papers/
        |       |-- index.json
        |       |-- README.md
        |       `-- 01-<arxiv-id>/
        |           |-- paper_metadata.json
        |           |-- paper_interpretation.md
        |           `-- <arxiv-id>.pdf
        `-- demo1/
            `-- src/
                `-- README.md
```

## 机器读取建议
- 总入口：`index.json`。
- 单个 workshop 主数据：`workshops/<slug>/metainfo/metadata.json`。
- workshop 内容解读：`workshops/<slug>/metainfo/interpretation.md`。
- 论文索引：`workshops/<slug>/metainfo/papers/index.json`。
- `demo1/src/` 只留给代码，不放资料文件。

## 主要字段说明
- `summary_zh`：workshop 的中文概述。
- `papers`：当前已收集的代表性相关论文列表。
- `workspace_artifacts`：代码可直接消费的路径索引。
- `missing_fields`：仍待补充的官方字段。

## 高频主题标签
- 专题研讨：`11`
- 计算机视觉：`11`
- 三维视觉：`9`
- 多模态学习：`8`
- 世界模型：`7`
- 具身智能：`7`
- 基础模型：`7`
- 推理系统：`6`
- 医学影像：`5`
- 智能体：`5`
- 生成式模型：`4`
- 视频理解：`3`

## Workshop 一览
- `001` Agent in World: Living Worlds with Interactive Agents | 半天 | Zhixiang Wang | 论文数 `1` | `workshops/001-agent-in-world-living-worlds-with-interactive-agents`
- `002` Third Workshop on Audio-Visual Generation and Learning (AVGenL) | 全天 | Rodrigo Mira | 论文数 `1` | `workshops/002-third-workshop-on-audio-visual-generation-and-learning-avgenl`
- `003` 4th LIMIT Workshop | 半天 | Ryousuke Yamada | 论文数 `1` | `workshops/003-4th-limit-workshop`
- `004` Embodied Agent and Dialog | 半天 | Leekyeung Han | 论文数 `1` | `workshops/004-embodied-agent-and-dialog`
- `005` E.T.: Empirical Theory in Representation Learning | 半天 | Jan van Gemert | 论文数 `1` | `workshops/005-e-t-empirical-theory-in-representation-learning`
- `006` Third Workshop on Foundation and Generative Models in Biometrics | 半天 | Hatef Otroshi Shahreza | 论文数 `1` | `workshops/006-third-workshop-on-foundation-and-generative-models-in-biometrics`
- `007` UniWorld: Universal Representations for Perception, Reasoning, and World Modeling | 全天 | Wei-Hong Li | 论文数 `1` | `workshops/007-uniworld-universal-representations-for-perception-reasoning-and-world-modeling`
- `008` CONTEXTUS: Understanding Multi-Actor Scene Interaction in Context | 半天 | Cristina Palmero | 论文数 `1` | `workshops/008-contextus-understanding-multi-actor-scene-interaction-in-context`
- `009` Human-Centered Multimodal Intelligence in the Wild: Foundation Models and Beyond | 半天 | Zhigang Tu | 论文数 `1` | `workshops/009-human-centered-multimodal-intelligence-in-the-wild-foundation-models-and-beyond`
- `010` Data Curation and Augmentation in Medical Imaging | 全天 | Fengyi Jiang | 论文数 `1` | `workshops/010-data-curation-and-augmentation-in-medical-imaging`
- `011` 2nd Workshop on Benchmarking Evidence-Aligned Multimodal Reasoning (BEAM 2) | 半天 | Laszlo A. Jeni | 论文数 `1` | `workshops/011-2nd-workshop-on-benchmarking-evidence-aligned-multimodal-reasoning-beam-2`
- `012` Large-scale Video Object Segmentation | 半天 | Henghui Ding | 论文数 `1` | `workshops/012-large-scale-video-object-segmentation`
- `013` 3rd Workshop on Fairness and Ethics in AI: Facing the ChalLEnge through Model Debiasing (FAILED) | 半天 | Vito Paolo Pastore | 论文数 `1` | `workshops/013-3rd-workshop-on-fairness-and-ethics-in-ai-facing-the-challenge-through-model-debiasing-failed`
- `014` ECCV 2026 Workshop on Visual Persuasion (VisPer) | 半天 | Sina Malakouti | 论文数 `1` | `workshops/014-eccv-2026-workshop-on-visual-persuasion-visper`
- `015` Workshop on Medical Video Understanding (MedVidU) | 半天 | Anwesa Choudhuri | 论文数 `1` | `workshops/015-workshop-on-medical-video-understanding-medvidu`
- `016` Real-World Video Representation Learning | 半天 | Estefania Talavera | 论文数 `1` | `workshops/016-real-world-video-representation-learning`
- `017` Workshop on Neuromorphic Vision (NeVi) | 半天 | Federico Becattini | 论文数 `1` | `workshops/017-workshop-on-neuromorphic-vision-nevi`
- `018` Safe World Models for Trustworthy Embodied AI | 半天 | Dandan Zhang | 论文数 `1` | `workshops/018-safe-world-models-for-trustworthy-embodied-ai`
- `019` Computer Vision for MUltimedia Spatial intelligence through Time (MUSTCV, formerly CV4Metaverse) | 半天 | Gianluca Macrì | 论文数 `1` | `workshops/019-computer-vision-for-multimedia-spatial-intelligence-through-time-mustcv-formerly-cv4metaverse`
- `020` Emerging Behaviors in Embodied AI for Achieving Robust Autonomy | 全天 | Faris Janjos | 论文数 `1` | `workshops/020-emerging-behaviors-in-embodied-ai-for-achieving-robust-autonomy`
- `021` Hyperbolic Deep Learning for Computer Vision: 3rd Beyond Euclidean Workshop | 半天 | Pascal Mettes | 论文数 `1` | `workshops/021-hyperbolic-deep-learning-for-computer-vision-3rd-beyond-euclidean-workshop`
- `022` Biomedical Image and Signal Computing for Unbiasedness, Interpretability, and Trustworthiness | 全天 | Romeo Lanzino | 论文数 `1` | `workshops/022-biomedical-image-and-signal-computing-for-unbiasedness-interpretability-and-trustworthiness`
- `023` CVNH – Computer Vision for Natural Heritage | 半天 | Juan Miguel Valverde | 论文数 `1` | `workshops/023-cvnh-computer-vision-for-natural-heritage`
- `024` The Path to Manufacturing: Evolving 3D Generation to Intelligent Computer-Aided Design | 半天 | Chenyu Wang | 论文数 `1` | `workshops/024-the-path-to-manufacturing-evolving-3d-generation-to-intelligent-computer-aided-design`
- `025` Privacy-Preserving Visual Localization and Mapping | 半天 | Torsten Sattler | 论文数 `1` | `workshops/025-privacy-preserving-visual-localization-and-mapping`
- `026` The 4th AI for Visual Arts Workshop and Challenges (AI4VA) | 半天 | Deblina Bhattacharjee | 论文数 `1` | `workshops/026-the-4th-ai-for-visual-arts-workshop-and-challenges-ai4va`
- `027` The 2nd Workshop on Generative AI for Audio-Visual Content Creation | 半天 | Masato Ishii | 论文数 `1` | `workshops/027-the-2nd-workshop-on-generative-ai-for-audio-visual-content-creation`
- `028` DriveX – Foundation Models for Autonomous Driving | 全天 | Walter Zimmer | 论文数 `1` | `workshops/028-drivex-foundation-models-for-autonomous-driving`
- `029` Safe and Defensive Autonomous Driving | 全天 | Qifeng Chen | 论文数 `1` | `workshops/029-safe-and-defensive-autonomous-driving`
- `030` GAIA 2026: Geospatial AI and Foundation Models | 半天 | Danda Paudel | 论文数 `1` | `workshops/030-gaia-2026-geospatial-ai-and-foundation-models`
- `031` Workshop on Artificial Intelligence for Multimedia Forensics and Disinformation Detection (AI4MFDD) | 全天 | Victor Sanchez | 论文数 `1` | `workshops/031-workshop-on-artificial-intelligence-for-multimedia-forensics-and-disinformation-detection-ai4mfdd`
- `032` Instance-Level Recognition and Generation | 半天 | Giorgos Kordopatis-Zilos | 论文数 `1` | `workshops/032-instance-level-recognition-and-generation`
- `033` RetailVision7 – Revolutionizing the World of Retail | 半天 | Ehud Barnea | 论文数 `1` | `workshops/033-retailvision7-revolutionizing-the-world-of-retail`
- `034` Low-Level Vision Frontiers with Generative AI, Preference Optimization, and Agentic Systems | 全天 | Xin Li | 论文数 `1` | `workshops/034-low-level-vision-frontiers-with-generative-ai-preference-optimization-and-agentic-systems`
- `035` Multimodal Reasoning and Slow Thinking in the Large Model Era: Towards System 2 and Beyond | 半天 | Xinwei Long | 论文数 `1` | `workshops/035-multimodal-reasoning-and-slow-thinking-in-the-large-model-era-towards-system-2-and-beyond`
- `036` 3rd Workshop on Quantum Computer Vision and Machine Learning (QCVML) | 半天 | Frances Yang | 论文数 `1` | `workshops/036-3rd-workshop-on-quantum-computer-vision-and-machine-learning-qcvml`
- `037` Functionality, Articulation, and Interaction for Modeling and Generating 3D Objects | 半天 | Mingrui Zhao | 论文数 `1` | `workshops/037-functionality-articulation-and-interaction-for-modeling-and-generating-3d-objects`
- `038` 14th International Workshop on Assistive Computer Vision and Robotics | 半天 | Marco Leo | 论文数 `1` | `workshops/038-14th-international-workshop-on-assistive-computer-vision-and-robotics`
- `039` LifeGenIP: Life-Cycle Intellectual Property Governance of Visual Generative Models | 半天 | Ziming Hong | 论文数 `1` | `workshops/039-lifegenip-life-cycle-intellectual-property-governance-of-visual-generative-models`
- `040` 3rd International Workshop on Privacy-Preserving Computer Vision | 半天 | Vivek Sharma | 论文数 `1` | `workshops/040-3rd-international-workshop-on-privacy-preserving-computer-vision`
- `041` Privacy, Fairness, Accountability and Transparency in Computer Vision (PFATCV) | 半天 | Fani Deligianni | 论文数 `1` | `workshops/041-privacy-fairness-accountability-and-transparency-in-computer-vision-pfatcv`
- `042` On-device Embodied World Models | 半天 | Püren Güler | 论文数 `1` | `workshops/042-on-device-embodied-world-models`
- `043` World Models in the Loop: Towards Application-Driven World Model Evaluation | 半天 | Olaf Dünkel | 论文数 `1` | `workshops/043-world-models-in-the-loop-towards-application-driven-world-model-evaluation`
- `044` Perception Test: from Tabletop to City Scale | 半天 | Viorica Patraucean | 论文数 `1` | `workshops/044-perception-test-from-tabletop-to-city-scale`
- `045` 11th Workshop in Computer Vision in Plant Phenotyping and Agriculture | 半天 | Ronja Güldenring | 论文数 `1` | `workshops/045-11th-workshop-in-computer-vision-in-plant-phenotyping-and-agriculture`
- `046` 2nd Workshop on Marine Vision | 全天 | Malte Pedersen | 论文数 `1` | `workshops/046-2nd-workshop-on-marine-vision`
- `047` TerraBytes II: Towards Global Datasets and Models for Earth Observation | 全天 | Mikolaj Czerkawski | 论文数 `1` | `workshops/047-terrabytes-ii-towards-global-datasets-and-models-for-earth-observation`
- `048` AI for Climate and Conservation (AICC) | 全天 | Aleksis Pirinen | 论文数 `1` | `workshops/048-ai-for-climate-and-conservation-aicc`
- `049` 3rd Workshop on More Exploration, Less Exploitation (MELEX) | 半天 | Vasileios Belagiannis | 论文数 `1` | `workshops/049-3rd-workshop-on-more-exploration-less-exploitation-melex`
- `050` AI4M3D: Artificial Intelligence for Medical 3D Vision | 半天 | Emanuele Balloni | 论文数 `1` | `workshops/050-ai4m3d-artificial-intelligence-for-medical-3d-vision`
- `051` Observing and Acting as Dexterous Hands | 半天 | Hyung Jin Chang | 论文数 `1` | `workshops/051-observing-and-acting-as-dexterous-hands`
- `052` Structure-from-Motion in the Age of Deep Learning (SfM-ADL) | 半天 | Federica Arrigoni | 论文数 `1` | `workshops/052-structure-from-motion-in-the-age-of-deep-learning-sfm-adl`
- `053` Uncertainty Quantification for Computer Vision (UNCV) | 全天 | Andrea Pilzer | 论文数 `1` | `workshops/053-uncertainty-quantification-for-computer-vision-uncv`
- `054` TwinWorld: Visual Intelligence for Built Environment Digital Twins | 半天 | Olaf Wysocki | 论文数 `1` | `workshops/054-twinworld-visual-intelligence-for-built-environment-digital-twins`
- `055` 11th Workshop and Competition on Affective & Behavior Analysis in-the-wild | 半天 | Dimitrios Kollias | 论文数 `1` | `workshops/055-11th-workshop-and-competition-on-affective-behavior-analysis-in-the-wild`
- `056` Towards Sim2Real Transfer and Unified Reasoning: 10th AI City Challenge | 半天 | Zheng Tang | 论文数 `1` | `workshops/056-towards-sim2real-transfer-and-unified-reasoning-10th-ai-city-challenge`
- `057` BioImage Computing | 全天 | Alexander Krull | 论文数 `1` | `workshops/057-bioimage-computing`
- `058` Efficient Visual Generation (EVG) | 半天 | Shiqi Yang | 论文数 `1` | `workshops/058-efficient-visual-generation-evg`
- `059` The 2nd Workshop on Curated Data for Efficient Learning (CDEL) | 全天 | George Cazenavette | 论文数 `1` | `workshops/059-the-2nd-workshop-on-curated-data-for-efficient-learning-cdel`
- `060` Workshop on Visual Perception and Reasoning in the Interactable World | 全天 | Katie Luo | 论文数 `1` | `workshops/060-workshop-on-visual-perception-and-reasoning-in-the-interactable-world`
- `061` CV4GOOD: Computer Vision for Humanitarian Action | 半天 | Pier Luigi Dovesi | 论文数 `1` | `workshops/061-cv4good-computer-vision-for-humanitarian-action`
- `062` 3rd Neural SLAM Workshop (NeuSLAM) | 半天 | Martin R. Oswald | 论文数 `1` | `workshops/062-3rd-neural-slam-workshop-neuslam`
- `063` 2nd Workshop on MUCG: Multimodal Large Language Models for Unified Comprehension and Generation | 全天 | Shengqiong Wu | 论文数 `1` | `workshops/063-2nd-workshop-on-mucg-multimodal-large-language-models-for-unified-comprehension-and-generation`
- `064` Scalable 3D Scene Generation and 3D Geometric Scene Understanding | 半天 | Miaomiao Liu | 论文数 `1` | `workshops/064-scalable-3d-scene-generation-and-3d-geometric-scene-understanding`
- `065` How to Build Effective World Models for Embodied AI | 全天 | Amir Rasouli | 论文数 `1` | `workshops/065-how-to-build-effective-world-models-for-embodied-ai`
- `066` Women in Computer Vision | 半天 | Supatta Viriyavisuthisakul | 论文数 `1` | `workshops/066-women-in-computer-vision`
- `067` Workshop on Embodied Multimodal Reasoning in Physical Environments | 全天 | Shijie Li | 论文数 `1` | `workshops/067-workshop-on-embodied-multimodal-reasoning-in-physical-environments`
- `068` Wild3D: 3D Modeling, Reconstruction, and Generation in the Wild | 半天 | Wei-Chiu Ma | 论文数 `1` | `workshops/068-wild3d-3d-modeling-reconstruction-and-generation-in-the-wild`
- `069` Recovering 6D Object Pose | 半天 | Tomas Hodan | 论文数 `1` | `workshops/069-recovering-6d-object-pose`
- `070` Vision for Art and Culture (VISART) VIII | 半天 | Stuart James | 论文数 `1` | `workshops/070-vision-for-art-and-culture-visart-viii`
- `071` Interactive Social Avatars with the 4th GENEA Gesture Generation Challenge | 半天 | Joanna Materzyńska | 论文数 `1` | `workshops/071-interactive-social-avatars-with-the-4th-genea-gesture-generation-challenge`
- `072` 3rd Workshop on Explainable CV (eXCV): Challenges and Opportunities in the Era of Foundation Models | 全天 | Amin Parchami-Araghi | 论文数 `1` | `workshops/072-3rd-workshop-on-explainable-cv-excv-challenges-and-opportunities-in-the-era-of-foundation-models`
- `073` 2nd Workshop on Foundation Data for Industrial Tech Transfer | 半天 | Yoshihiro Fukuhara | 论文数 `1` | `workshops/073-2nd-workshop-on-foundation-data-for-industrial-tech-transfer`
- `074` Workshop on Geometric Intelligence: From Vision to Scientific Discovery | 全天 | Lennart Bastian | 论文数 `1` | `workshops/074-workshop-on-geometric-intelligence-from-vision-to-scientific-discovery`
- `075` Wearables AI Workshop: Towards Building Real-time Multimodal Contextual Assistants | 半天 | Seungwhan Moon | 论文数 `1` | `workshops/075-wearables-ai-workshop-towards-building-real-time-multimodal-contextual-assistants`
- `076` 3D in the Era of World Models | 全天 | Hanwen Jiang | 论文数 `1` | `workshops/076-3d-in-the-era-of-world-models`
- `077` OpenSUN3D: Workshop and Challenge on Open-World 3D Scene Understanding and Representations | 半天 | Francis Engelmann | 论文数 `1` | `workshops/077-opensun3d-workshop-and-challenge-on-open-world-3d-scene-understanding-and-representations`
- `078` Physical AI: Understanding and Building the Physical World | 全天 | Yushi Lan | 论文数 `1` | `workshops/078-physical-ai-understanding-and-building-the-physical-world`
- `079` Multimodal Digital Agents Workshop | 全天 | Piper Wolters | 论文数 `1` | `workshops/079-multimodal-digital-agents-workshop`
- `080` 3rd Workshop on Computer Vision for Ecology | 全天 | Julia Chae | 论文数 `1` | `workshops/080-3rd-workshop-on-computer-vision-for-ecology`
- `081` Human–Scene Interaction (HSI): Towards Scene-Aware Motion, Communication, and Embodied Agents | 半天 | Anna Deichler | 论文数 `1` | `workshops/081-humanscene-interaction-hsi-towards-scene-aware-motion-communication-and-embodied-agents`
- `082` Event-Based Multimodal Vision: Imaging, Perception, and Understanding | 全天 | Hanyu Zhou | 论文数 `1` | `workshops/082-event-based-multimodal-vision-imaging-perception-and-understanding`
- `083` Human-inspired Computer Vision | 半天 | Lucia Schiatti | 论文数 `1` | `workshops/083-human-inspired-computer-vision`
- `084` Human Motion-Informed World Models and Socially Intelligent Action | 半天 | Yufei Zhu | 论文数 `1` | `workshops/084-human-motion-informed-world-models-and-socially-intelligent-action`
- `085` Human Motion in Real-World and Clinical Setting – Benchmark and Challenge on Parkinsonian Gait | 半天 | Babak Taati | 论文数 `1` | `workshops/085-human-motion-in-real-world-and-clinical-setting-benchmark-and-challenge-on-parkinsonian-gait`
- `086` 3D Human Understanding (Third Edition) | 半天 | Rawal Khirodkar | 论文数 `1` | `workshops/086-3d-human-understanding-third-edition`
- `087` Medical Foundation Models and Benchmarks | 半天 | Xiangteng He | 论文数 `1` | `workshops/087-medical-foundation-models-and-benchmarks`
- `088` The 3rd Workshop and Challenge on Unlearning and Model Editing (U&ME) | 半天 | Iacopo Masi | 论文数 `1` | `workshops/088-the-3rd-workshop-and-challenge-on-unlearning-and-model-editing-u-me`
- `089` Force-Grounded, Cross-View Articulated Manipulation | 半天 | Zuria Bauer | 论文数 `1` | `workshops/089-force-grounded-cross-view-articulated-manipulation`
- `090` ViLMa – 2nd Workshop on Visual Localization and Mapping: From Optimization to 3D Foundation Models | 半天 | Niclas Zeller | 论文数 `1` | `workshops/090-vilma-2nd-workshop-on-visual-localization-and-mapping-from-optimization-to-3d-foundation-models`
- `091` Visual Object Tracking and Segmentation Challenge VOTS2026 Workshop | 半天 | Matej Kristan | 论文数 `1` | `workshops/091-visual-object-tracking-and-segmentation-challenge-vots2026-workshop`
- `092` SLoMO: Story-Level Movie Understanding and Audio Description | 半天 | Junyu Xie | 论文数 `1` | `workshops/092-slomo-story-level-movie-understanding-and-audio-description`
- `093` Workshop on Human-AI Co-Creation | 半天 | Yiming Wang | 论文数 `1` | `workshops/093-workshop-on-human-ai-co-creation`
