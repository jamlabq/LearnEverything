# Rust Qwen3 推理引擎：目标、范围与验收

- 课程 v4；每周 6 小时，60 个日历周。
- 目标：Rust 主机程序，Qwen3-8B-Q4_K_M，Qualcomm NPU/HTP → Adreno Vulkan / NVIDIA CUDA → ARM CPU。
- [当前课表](Android推理引擎-周课表.md) · [检阅规则](Android推理引擎-作业与检阅.md)

## 目标与范围

做一个学习者能够解释和维护的 Rust 本地推理程序，按 **Hexagon NPU／HTP → GPU（Adreno Vulkan、NVIDIA CUDA）→ ARM CPU** 的顺序交付。高通目标在SM8850P Android平板，NVIDIA 路径使用独立兼容主机；不把CUDA安排到Adreno，也不默认两张GPU在同一机器。GPU/CPU继续使用锁定的Q4_K_M.gguf；NPU制品单独核验。早期CPU小算子仅作教学与数值参考。

建议路线：NPU以QAIRT/QNN/Genie的Rust接入为主；Adreno使用wgpu＋WGSL/Vulkan；NVIDIA使用Rust调用CUDA C++内核，拟采用第三方cudarc封装Driver API，通过nvcc构建匹配设备的PTX/cubin；CPU使用Rust。Rust管理共同模型、配置与生成接口，平台内核和资源路径分开。CUDA C++内核是Rust工程中的设备代码，不将主工程改成C++。cudarc版本、toolkit与驱动按实际设备兼容性锁定。

CUDA 是本课程的必交项，不用NVIDIA Vulkan运行结果代替。可以复用tokenizer、GGUF读取、数学规则和测试数据，不能假设WGSL源码无需改写就成为CUDA内核。cuBLAS等可作参考/后续优化，不能用整体包装替代本课程核心算子的学习与验证。

可复用 tokenizer、工具链、厂商运行时和基础处理库，必须验证兼容性并说明责任边界。token ID 回放可作中间调试；最终接收文本、使用正确模板、生成并还原文本。NPU 运行时集成可作为本阶段成果，但不能借此宣称自研 NPU 内核或通过自研 GPU/CPU 验收；调用 llama.cpp 的整体 FFI 包装仍只算参考集成。

先支持单请求、batch=1、上下文 512，再按后端实际支持验证 2048；以 greedy 或该运行时可固定的解码配置排错，模板与thinking模式固定。命令行先于界面；shell 与 APK 的库访问/部署条件分别验证。通用多模型框架、训练、MoE、长上下文及追平成熟引擎速度不在本轮验收范围。

## NPU 名称、格式与可行性关卡

高通官方称相关硬件为 Hexagon NPU，QNN 常用 HTP（Hexagon Tensor Processor）后端。高通路径采用 NPU/HTP 名称，不额外定义 TPU 后端。

截至 2026-11-26 的资料核对：

- [Qualcomm AI Engine Direct 官方介绍](https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk)列出 Hexagon NPU、Adreno GPU、Kryo CPU 的开发接口。当前所选 SoC/SDK/固件支持仍需对应版本验证。
- [官方 Genie on-device 教程](https://github.com/qualcomm/ai-hub-apps/blob/main/tutorials/llm_on_genie/README.md)包含 Snapdragon 8 Elite Gen 5 Android 示例，示范模型为 Qwen3-4B，并要求检查模型设备支持及匹配编译/运行 QAIRT 版本。这不是本机 Qwen3-8B 已可运行的证明。
- [官方 Qwen3-8B 模型页](https://aihub.qualcomm.com/models/qwen3_8b)提供部署入口；其具体制品、设备列表和 SDK 版本必须逐一检查，不能把其他设备的成绩直接套给 SM8850P。
- 参考 llama.cpp `47c786924ad1ab7e91da2cdc72fcdb563780c2bd` 的[Hexagon 后端](https://github.com/ggml-org/llama.cpp/blob/47c786924ad1ab7e91da2cdc72fcdb563780c2bd/ggml/src/ggml-hexagon/ggml-hexagon.cpp)中 `ggml_hexagon_supported_mul_mat` 未列 Q4_K/Q6_K；所读支持列表包含 Q4_0/Q4_1/Q8_0/IQ4_NL/MXFP4 等。这是该版本的限制，不能推广为所有未来 Hexagon 实现均不支持，也不能把整个 GGUF 可加载当作其矩阵计算都在 NPU。

QNN/Genie 图/制品路径与 llama.cpp/Hexagon 的 GGUF 路径须分开核验。不能笼统说“高通永远不能读 GGUF”，也不能说“换一个后端开关就可原样运行此 Q4_K_M”。Rust＋SDK 接入先走可支持的小图、小模型，再核验目标 8B。

模型制品路线须在 W22 明确：NPU 使用同源适配制品，或要求所有后端直接使用同一 GGUF。两者是不同目标；路线尚未确定时继续独立小图练习，不能把转换后的制品声称为原 GGUF。

NPU 验收需记录：源模型/量化/编译/制品哈希链、SDK与固件匹配、小图实际 HTP 执行、模型分区与 CPU 辅助/回退、Rust调用与资源管理、连续生成和停止/重置。SDK名、库存在、示例返回文字不能单独通过。量化制品不同时分别检查转换正确性与质量影响，不要求逐位一致，也不将性能差异完全归因硬件。

## 目标模型与内存预算

目标为 Qwen3-8B-Q4_K_M.gguf，实际下载后记录发布来源、文件大小、SHA-256、GGUF 元数据与张量目录；同名文件不能证明是同一份权重。

Qwen3-8B 的结构以官方 config 为准：36 层、隐藏维度 4096、前馈维度 12288、32 个查询头、8 个 KV 头、head_dim=128。一个教学用 Q4_K_M 文件约 4.682 GiB，399 个张量包含 Q4_K、Q6_K 与 F32；实际模型必须自行解析验证，不能硬编码该数量。

Q4_K_M 是混合量化配方，不是每个张量都相同的四位格式。运行还需 KV、激活、工作区和系统余量。按上述结构，KV 数据本体为 `2 × 36 × 8 × 128 × token数 × 每元素字节数`；2048 token 的 FP16 KV 约 288 MiB，FP32 约 576 MiB。文件大小不是峰值内存；避免全部解码为 FP32 常驻，也不要假设一个 GPU buffer 能容纳整个模型。

## NVIDIA 设备与容量核验

在目标主机运行 `nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv`，核对实际型号、可用显存、OS、驱动、compute capability 与 toolkit。`nvidia-smi` 中的 CUDA Version 不是已安装 toolkit 版本证明；旧卡不保证受最新 toolkit 支持。

显存较小时，量化权重之外还需 KV、工作区、上传暂存、驱动和显示占用。分块 buffer 不能减少总驻留容量。全驻留不足时评估保持量化的分层传输或缩短上下文，记录代价；CUDA 计算与 CPU 回退必须分开。小模型/单层成功不能替代目标 8B 验收。

## 时间安排 · v4 的 60 周预算

从 2026-11-30 至 2028-01-23，每周约 6 小时，共 360 小时。v4 合并入门作业、提前 Android 和 HTP 接入，再合并可共用同一份产物的任务。首次设备日志和第 4 周的阶段复查将用于更新估算。原来的 76 周为编课预算，见[历史 v3](Android推理引擎-76周课表-v3.md)。

每周建议 3 次、每次 2 小时：第一次阅读与教师示范；第二次自己计算或实现；第三次验证、提交和检阅。可拆成更短时间。阅读约占 1.5 小时，其余用于计算、代码、反馈和修正。每周只推进一个明确交付，不按打开了多少资料计进度。

每周使用[当前日历](Android推理引擎-周课表.md)定位日期、应交作业和周日截止日。下表左列数字指稳定的作业编号（如 9—12 为 W09—W12）；实际安排以日历为准。

| 阶段与作业编号 | 必读范围 | 学习者交付 | 检阅通过条件 |
| --- | --- | --- | --- |
| P0，1—8：Rust 与数值参考 | R0—R4指定部分 | 手算、Rust数组/借用、点积/矩阵/norm/softmax、微型评分 | 正确解释并独立改小例子；不要求完整CPU后端 |
| P1，9—12：Android 与 HTP 接入 | R7、R10、R11 | 交叉编译、SDK兼容清单、HTP小图、Rust FFI | 真实HTP执行与可解释的资源生命周期 |
| P2，13—21：模型基础与身份 | R3—R6 | 微型解码器、KV、Qwen3结构、tokenizer、GGUF目录 | 形状/缓存/模板与参考一致，知道源模型和格式的区别 |
| P3，22—34：NPU 模型部署与8B验收 | R10—R13按路线 | 制品路线、小模型、Rust生成、量化与放置证据、目标8B | SDK/固件/制品相容；8B实际HTP运行；集成与自研边界清楚 |
| P4，35—38：GGUF量化计算 | R6 | Q4_K/Q6_K块解码与乘加、小参考 | 同一量化数据与独立参考一致，内存受控 |
| P5，39—48：Adreno计算与小模型 | R8及R5/R6 | WGSL算子、量化、attention、KV、小Qwen3 | 数值与小CPU/外部参考对齐，明示Adreno执行 |
| P6，49—56：目标8B Adreno路径 | R5/R6/R8/R9 | 分块内存、真实层、连续生成、上下文测试 | 原GGUF核心计算在Adreno，资源与误差有证据 |
| P7，57—68：NVIDIA CUDA后端 | R14/R15，复用R5/R6/R9 | 实际设备核验、Rust接入CUDA内核、量化/模型实现、显存与8B生成 | CUDA实际执行且独立验证；记录全驻留/分层传输/回退，不冒充支持 |
| P8，69—70：完整ARM CPU后端 | R5—R7 | 在已验证参考算子上完成真实小模型与8B CPU路径 | 文本入口、连续生成、内存与数值验证齐备 |
| P9，71—76：各硬件路径对照与结业 | R9、各后端证据 | 公平比较、一次受控优化、复现和综合答辩 | NPU、Adreno Vulkan、NVIDIA CUDA、ARM CPU分别有证据；差异透明 |

资源编号与准确阅读位置见[必读资源](../reading/Android推理引擎-必读资源.md)。这些阶段是路径图，未到的作业不要求提前做。

固定外部引擎和早期小CPU算子可用于教师示范/对照，不要求先完成整套CPU后端。GPU数值验证不能依赖尚未完成的CPU 8B交付，采用已验证小算子和固定外部参考。NPU实际部署从所选SDK明确支持的小模型开始，之后才核验8B；教学模型不冒充最终目标。

## 大模型 GPU 路径的必要边界

- 默认从 f32 激活/累计开始。f16、subgroup、计时查询和更激进的优化必须检查当前 wgpu 版本与设备能力，不从芯片型号直接推定可用。
- 查询 `max_buffer_size`、`max_storage_buffer_binding_size`、binding/workgroup 限制，并请求实际所需 limits。默认 limits 通常不能容纳大型权重张量；采用多块存储与分批 dispatch，而不是放宽到不存在的能力。
- WGSL 可通过整数打包方式读取低位宽权重；需要按 Q4_K/Q6_K 的真实布局计算，不能把二者当普通 int4/int6 数组。
- 共享物理内存不等于没有复制。记录 mmap/CPU 缓冲/GPU 驻留的同时占用，避免完整 FP32 解压和多份整模型副本。
- 若 wgpu 在目标机出现实测功能阻塞，先定位最小复现，再评估 `ash`/原生 Vulkan；不额外并行开启 OpenCL。QNN/Genie 是先行 NPU 主线，各阶段按顺序执行。
- 如果最终只做到部分 GPU offload，应如实记作部分完成；达到“GPU 引擎”结业要求需有可核验的核心前向计算路径，不能只让 GPU 跑一个演示算子。
- NVIDIA与Adreno独立记录驱动、API、能力、内存/显存及测试结果。一台设备通过不替另一台通过；CUDA内核与WGSL内核都使用固定独立参考。GPU测试不依赖尚未完成的完整自研CPU8B后端。

## 我怎样检阅你的输出

用户可以直接把计算或代码贴进对话，也可以提交本仓库相对路径、项目路径或commit，并说明“提交W01，请检阅”。当前 v4 沿用 W01—W76 作业编号，提及历史作业时标版本；流程见[作业与检阅记录](Android推理引擎-作业与检阅.md)。有实际提交才创建作业文件；资料默认本地保存，不因课程提交而自动push。

固定存放规则见[提交规范](../reading/推理引擎课程/提交规范.md)：新代码在`projects/inference-engine/`持续维护，周Markdown在`reading/推理引擎课程/作业/`，小附件按周/轮次放`assets/inference-course/`，模型、SDK与大型数据放本地`local/inference-course/`。

每次只需以下内容，不要求精美报告：

1. 本次要解决的具体问题，以及运行前的预期。
2. 自己的解释、算式或代码；涉及 AI/参考代码时注明借助范围和仍不理解的位置。
3. 实际结果；有代码时给命令、输入、输出和版本，有性能时给原始数据。
4. 一处仍说不清或与预期不符的地方；没有也可说明已检查什么。

助手检阅时先读取实际提交，再按“结论 → 证据 → 一个关键问题 → 修正任务”回应。结论使用**通过 / 修正后复查 / 证据不足**，不凭表达流畅、运行成功或自称理解就通过。

每个技能至少有两次独立检查，其中一次是在间隔后、不先给答案的回忆或迁移题。老师先示范新概念，不能把未教内容当成意志力测验；变式可以使用提示，但接受提示完成与独立完成分别记录。AI 可以讲解、排错、提供脚手架；核心验收要求用户能解释、预测并做一个小修改。

代码验证只针对当前学习点：例如独立黄金数据、随机小形状、非对齐长度、错误输入。避免写只复述实现的测试。保留作者和许可证；参考库可作教师的独立对照，但不能同一个有问题的实现同时充当被测对象和唯一答案。

数值误差门槛在每个作业发布时依据 dtype、算子、数据范围及固定参考预先写清。初期 FP32 小点积可用 `abs(a-b) <= 1e-6 + 1e-5*abs(b)` 起步；不能把同一门槛套给完整 8B 多层或量化算法，也不能看完结果再放宽门槛掩盖错误。记录 max absolute/relative error、NaN/Inf 和必要的 top-k/logit 差异。

GPU/CPU自研路径不能只靠生成文本相似验收；正确性依据包括tokenizer、量化块、各算子、层内数值与logits。greedy token在极近分数下可能受浮点差异影响，检查原始分数。完整8B输出对照固定外部引擎执行的同一GGUF，小型CPU参考只验证局部算子。

NPU厂商运行时若不开放层内值、logits或token ID，记录实际接口限制与厂商负责部分，事前定义可重复的文本/任务质量检查、配置/制品核对及HTP执行证据，只据此验收集成范围，不宣称验证了不可见内核，也不因为不可观测就编造数据或强制套用自研算子评分。

性能报告固定源模型/各后端制品哈希、可观测prompt token IDs（不可观测则保存准确文本/模板与限制）、上下文、输出长度、版本、线程、构建配置与硬件放置；记录加载、可观测TTFT/prefill/decode、峰值内存及至少3次可比运行。SDK未提供分阶段计时时报告可测端到端值，不能把首文本回调延迟当纯prefill或必然的首token时间。注明热状态、同步与量化差异，不预设硬件速度排名。

我只会在收到作业或你发起复查时检阅，不声称已经安排后台提醒或自动监控。跨会话从本课程和实际提交记录恢复进度。
