# 推理与系统性能：完整材料目录

- 整理日期：2026-12-08（Asia/Shanghai）。
- [双线学习总览](goals/学习总览.md)：两课各每周 6 小时，合计约 12 小时；共用实验不重复计算时间。
- 本目录包含两课当前已有的全部教学材料、任务要求、阅读指引、技术案例与代码。后续各周已有课表和作业要求，尚未展开的讲义或实验不冒称已经写成。
- 公开案例经过编辑；个人经历、访谈、原话、成绩与评价、内部资料、设备身份、私人路径和完整原始日志不在公开范围。日期是课程排期或技术版本，不是任何读者的成绩记录。

## 推理引擎

Rust 主机程序；Qualcomm NPU/HTP → Adreno Vulkan / NVIDIA CUDA → ARM CPU。目标模型为 Qwen3-8B-Q4_K_M.gguf；NPU 的制品与兼容路线单独核验。

- [目标与验收边界](goals/Android-Rust-Qwen3推理引擎课程.md)
- [当前 v4：60 周日历与 W01—W76 全部任务](goals/Android推理引擎-周课表.md)，2026-11-30 至 2028-01-23。
- [分阶段阅读路线与停止位置](reading/推理引擎课程/阅读路线.md) · [R0—R15 必读资源与选读](reading/Android推理引擎-必读资源.md)
- [第 01 课](reading/推理引擎课程/第01课-起点与首次提交.md) · [输入怎样变成输出](reading/AI推理入门-输入怎样变成输出.md)
- [从乘加到选词：两层网络与逐步生成](reading/推理引擎课程/从乘加到选词.md)
- [QAIRT/QNN：模型来源与生成链](reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md)
- [W01 评分与工具链](reading/推理引擎课程/作业/W01.md) · [W02 评分函数](reading/推理引擎课程/作业/W02.md) · [W03 切片与点积](reading/推理引擎课程/作业/W03.md) · [W04/W09 矩阵布局与 Android](reading/推理引擎课程/作业/W04.md)
- [W10/W11：QNN 工具来源、HTP 小图与输出核验](reading/推理引擎课程/作业/W10.md)
- [Rust 源码与运行命令](projects/inference-engine/README.md) · [技术输出摘录](assets/inference-course/README.md)
- [提交规范](reading/推理引擎课程/提交规范.md) · [检阅规则](goals/Android推理引擎-作业与检阅.md) · [导师职责](agents/推理学习导师.md)
- 历史完整课表：[v1 / 48 周](goals/Android推理引擎-48周课表.md)、[v2 / 64 周](goals/Android推理引擎-64周课表-v2.md)、[v3 / 76 周](goals/Android推理引擎-76周课表-v3.md)。只作版本比较，不作当前日期查询。

## Android 系统性能

目标是面对运行中的系统，判断哪里值得改、为什么值得改，并证明改动的效果与代价。

- [24 周完整课表 P01—P24](goals/Android系统性能-周课表.md)，2026-12-14 至 2027-05-30。
- [S1—S7 资源与每阶段阅读范围](reading/系统性能课程/资源与阅读范围.md)
- [P01 导学：建立可信的性能基线](reading/系统性能课程/P01-导学.md)
- [提交规范](reading/系统性能课程/提交规范.md) · [检阅规则](goals/Android系统性能-作业与检阅.md) · [导师职责](agents/系统性能学习导师.md)
- P01 复用已有矩阵算子；后续实际产生实验时再创建 `projects/system-performance/`，目前没有虚构已完成的性能实验或作业。

## 提交与使用

[两课统一接收与归档](reading/课程作业接收与归档.md)。直接给导师实际路径或文字，不要求先搬文件；导师保存收到的版本、整理差异并检阅。个人原件和成绩先存已忽略的 `local/progress/`，公开技术案例单独整理。无后台监控或自动交作业。

代码命令从 `courses/materials/` 执行。SDK、模型、设备部署环境需按课程指引另行准备，本仓库不包含这些二进制。W04 历史代码保留并说明了空权重边界问题，不能作为生产实现。

## 逐文件内容索引

以下为已公开文件的正文与用途索引。源码保持原有技术实现；输出摘录经过编辑，完整原始资料不在本仓库。

| 文件 | 内容 / 处理范围 |
| --- | --- |
| [agents/推理学习导师.md](agents/推理学习导师.md) | 通用导师职责；移除个人背景、私人观察内容 |
| [agents/系统性能学习导师.md](agents/系统性能学习导师.md) | 通用导师职责；移除个人背景、私人观察内容 |
| [assets/inference-course/README.md](assets/inference-course/README.md) | 课程正文；整理公开引用与运行路径 |
| [assets/inference-course/W02/r3/main.rs.patch](assets/inference-course/W02/r3/main.rs.patch) | 源码原样保留 |
| [assets/inference-course/W02/r3/run.txt](assets/inference-course/W02/r3/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [assets/inference-course/W02/r4/main.rs.patch](assets/inference-course/W02/r4/main.rs.patch) | 源码原样保留 |
| [assets/inference-course/W02/r4/run.txt](assets/inference-course/W02/r4/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [assets/inference-course/W03/r1/run.txt](assets/inference-course/W03/r1/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [assets/inference-course/W04/r1/run.txt](assets/inference-course/W04/r1/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [assets/inference-course/W04/r2/main.rs](assets/inference-course/W04/r2/main.rs) | 源码原样保留 |
| [assets/inference-course/W04/r2/run.txt](assets/inference-course/W04/r2/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [assets/inference-course/W04/r3/main.rs](assets/inference-course/W04/r3/main.rs) | 源码原样保留 |
| [assets/inference-course/W04/r3/run.txt](assets/inference-course/W04/r3/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [assets/inference-course/W04/r4/main.rs.patch](assets/inference-course/W04/r4/main.rs.patch) | 源码原样保留 |
| [assets/inference-course/W04/r4/run.txt](assets/inference-course/W04/r4/run.txt) | 必要技术输出摘录；身份/路径已移除，原始日志不公开 |
| [goals/Android-Rust-Qwen3推理引擎课程.md](goals/Android-Rust-Qwen3推理引擎课程.md) | 完整目标/数值标准/交付范围；移除个人能力和实际设备库存 |
| [goals/Android推理引擎-48周课表.md](goals/Android推理引擎-48周课表.md) | 历史完整任务与日历；个人制定过程不公开 |
| [goals/Android推理引擎-64周课表-v2.md](goals/Android推理引擎-64周课表-v2.md) | 历史完整任务与日历；个人制定过程不公开 |
| [goals/Android推理引擎-76周课表-v3.md](goals/Android推理引擎-76周课表-v3.md) | 历史完整任务与日历；个人制定过程不公开 |
| [goals/Android推理引擎-作业与检阅.md](goals/Android推理引擎-作业与检阅.md) | 公开检阅流程与技术案例；个人成绩/谈话/能力图谱留在私人记录 |
| [goals/Android推理引擎-周课表.md](goals/Android推理引擎-周课表.md) | 课程正文；整理公开引用与运行路径 |
| [goals/Android系统性能-作业与检阅.md](goals/Android系统性能-作业与检阅.md) | 完整通用检阅要求；不复制个人现状与能力证据 |
| [goals/Android系统性能-周课表.md](goals/Android系统性能-周课表.md) | 课程正文；整理公开引用与运行路径 |
| [goals/学习总览.md](goals/学习总览.md) | 课程正文；整理公开引用与运行路径 |
| [projects/inference-engine/Cargo.lock](projects/inference-engine/Cargo.lock) | 源码原样保留 |
| [projects/inference-engine/Cargo.toml](projects/inference-engine/Cargo.toml) | 源码原样保留 |
| [projects/inference-engine/README.md](projects/inference-engine/README.md) | 课程正文；整理公开引用与运行路径 |
| [projects/inference-engine/examples/next_word.rs](projects/inference-engine/examples/next_word.rs) | 可运行的两层网络、候选打分、softmax、argmax 与逐步生成示例 |
| [projects/inference-engine/examples/w03_dot.rs](projects/inference-engine/examples/w03_dot.rs) | 源码原样保留 |
| [projects/inference-engine/examples/w04_matvec.rs](projects/inference-engine/examples/w04_matvec.rs) | 源码原样保留 |
| [projects/inference-engine/src/main.rs](projects/inference-engine/src/main.rs) | 源码原样保留 |
| [reading/AI推理入门-输入怎样变成输出.md](reading/AI推理入门-输入怎样变成输出.md) | 课程正文；整理公开引用与运行路径 |
| [reading/Android推理引擎-必读资源.md](reading/Android推理引擎-必读资源.md) | 课程正文；整理公开引用与运行路径 |
| [reading/推理引擎课程/作业/README.md](reading/推理引擎课程/作业/README.md) | 课程正文；整理公开引用与运行路径 |
| [reading/推理引擎课程/作业/W01.md](reading/推理引擎课程/作业/W01.md) | 技术案例重写；移除个人原话、阅读进度与成绩 |
| [reading/推理引擎课程/作业/W02.md](reading/推理引擎课程/作业/W02.md) | 保留各轮源码/算式/输出与技术反馈；移除技术内容之外的对话与路径已移除 |
| [reading/推理引擎课程/作业/W03.md](reading/推理引擎课程/作业/W03.md) | 保留教学示范、真实代码与边界结果；移除原话/个人成绩 |
| [reading/推理引擎课程/作业/W04.md](reading/推理引擎课程/作业/W04.md) | 保留 r1—r4 技术问题、解释与数值；实际设备身份和个人对话移除 |
| [reading/推理引擎课程/作业/W10.md](reading/推理引擎课程/作业/W10.md) | 保留工具说明、命令与样例形状；移除具体设备/制品身份，明确环境准备前置 |
| [reading/推理引擎课程/从乘加到选词.md](reading/推理引擎课程/从乘加到选词.md) | 公开桥接讲义；用固定数值连接 ReLU、候选打分、softmax、查表和停止条件 |
| [reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md](reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md) | 公开 QAIRT/QNN example 来源、模型生成链、构图主线和 HTP 证据边界；不包含 SDK 或模型制品 |
| [reading/推理引擎课程/提交规范.md](reading/推理引擎课程/提交规范.md) | 课程正文；整理公开引用与运行路径 |
| [reading/推理引擎课程/第01课-起点与首次提交.md](reading/推理引擎课程/第01课-起点与首次提交.md) | 课程正文；整理公开引用与运行路径 |
| [reading/推理引擎课程/阅读路线.md](reading/推理引擎课程/阅读路线.md) | 课程正文；整理公开引用与运行路径 |
| [reading/系统性能课程/P01-导学.md](reading/系统性能课程/P01-导学.md) | 课程正文；整理公开引用与运行路径 |
| [reading/系统性能课程/提交规范.md](reading/系统性能课程/提交规范.md) | 课程正文；整理公开引用与运行路径 |
| [reading/系统性能课程/资源与阅读范围.md](reading/系统性能课程/资源与阅读范围.md) | 课程正文；整理公开引用与运行路径 |
| [reading/课程作业接收与归档.md](reading/课程作业接收与归档.md) | 课程正文；整理公开引用与运行路径 |
