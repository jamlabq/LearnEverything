# 推理课程桥接与 QNN 示例公开材料 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将两层网络到选词的桥接课与 Qualcomm QAIRT/QNN 官方示例来源链整理为一条公开、可运行、可核对的 LearnEverything 推理课程路径，并推送到 GitHub。

**Architecture:** 以 Markdown 作为课程正文唯一来源，使用 `courses/manifest.json` 控制公开白名单，再由现有课程构建脚本生成 HTML。桥接课保留固定数值和 Rust 示例；QNN 内容使用独立技术材料解释 `qnn_model_float.cpp/.bin`、构图节点、模型库生成和 `qnn-net-run`，由 W10 导学、阅读路线、材料目录和 inference 首页链接进入。

**Tech Stack:** Markdown, HTML, JSON, Rust/Cargo, Python 课程构建与检查脚本, Git/GitHub。

---

### Task 1: 检查并划定当前公开课程修改

**Files:**
- Inspect: `courses/manifest.json`
- Inspect: `courses/materials/README.md`
- Inspect: `inference/index.html`
- Inspect: `courses/materials/reading/推理引擎课程/作业/W10.md`
- Inspect: `courses/materials/reading/推理引擎课程/阅读路线.md`
- Inspect: all current `git diff` and untracked files under `courses/materials/` and `inference/`

- [ ] **Step 1: Confirm existing changes belong to the approved public course scope**

  Run:

  ```bash
  git status --short --untracked-files=all
  git diff --name-only
  git diff --check
  ```

  Keep the existing bridge lecture, `next_word.rs`, W10 graph explanation, navigation, manifest and README changes. Exclude any file containing private progress, device identity, personal paths, raw logs or unrelated work.

- [ ] **Step 2: Record the public link structure before adding the QNN page**

  Verify that the existing links resolve to these source paths:

  ```text
  courses/materials/reading/推理引擎课程/从乘加到选词.md
  courses/materials/projects/inference-engine/examples/next_word.rs
  courses/materials/reading/推理引擎课程/作业/W10.md
  courses/materials/reading/推理引擎课程/阅读路线.md
  inference/index.html
  ```

### Task 2: Add the public QAIRT/QNN source and generation guide

**Files:**
- Create: `courses/materials/reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md`
- Modify: `courses/materials/reading/推理引擎课程/作业/W10.md`

- [ ] **Step 1: Write the official example inventory**

  Explain the roles of these SDK files without copying SDK binaries:

  ```text
  examples/QNN/converter/models/qnn_model_float.cpp
  examples/QNN/converter/models/qnn_model_float.bin
  examples/QNN/converter/models/input_list_float.txt
  docs/QAIRT-Docs/QNN/general/converters.html
  docs/QAIRT-Docs/QNN/general/tutorial1.html
  docs/QAIRT-Docs/QNN/general/sample_app.html
  ```

  State that the exact local SDK root depends on the reader's installed QAIRT version and use `<QAIRT_ROOT>` in public commands.

- [ ] **Step 2: Explain the model generation chain**

  Include this flow and define each boundary:

  ```text
  原始框架模型
  → qairt-converter
  → model.cpp/model.bin
  → qnn-model-lib-generator
  → lib<model>.so
  → qnn-net-run + libQnnHtp.so
  → compose/finalize/execute
  → output
  ```

  Make clear that `model.cpp/model.bin` is an intermediate model representation, the generated `.so` supplies model construction code/data, `qnn-net-run` is the host-side test tool, and the HTP backend is a separate runtime component.

- [ ] **Step 3: Give a focused `qnn_model_float.cpp` reading path**

  Describe the following order and connect it to the earlier `matvec → ReLU` example:

  ```text
  QnnModel_composeGraphs
  → input tensor
  → static weight and bias tensors
  → Conv2d node
  → Relu node
  → output tensor
  → QnnModel_freeGraphsInfo
  ```

  Include a table with object, type, shape source, fixed/runtime data, and upstream/downstream relationship. Explain convolution as repeated local dot products with bias and ReLU, without requiring a full CNN derivation.

- [ ] **Step 4: Separate proof levels and source uncertainty**

  Explain the difference between:

  ```text
  qnn-net-run starts on ARM
  graph composition/finalization succeeds
  output file is produced
  HTP backend/accelerator evidence is present
  ```

  State that a file named `libminimal.so` cannot be called an official SDK example unless its source, generation command and artifact hash are available. Do not include a private device path, device model, PID, raw profile or personal run result.

- [ ] **Step 5: Link the guide from W10**

  Add the new guide near the existing `qnn-net-run`/model source explanation, and point readers from the graph basics section to the official example reading path. Preserve the existing distinction between conceptual pseudocode and real QNN APIs.

### Task 3: Connect the learning path and public navigation

**Files:**
- Modify: `courses/materials/reading/推理引擎课程/阅读路线.md`
- Modify: `courses/materials/README.md`
- Modify: `inference/index.html`
- Modify: `courses/manifest.json`
- Modify: `courses/materials/projects/inference-engine/README.md` if the example command or link needs correction

- [ ] **Step 1: Add the QNN guide to the reading route**

  Place the sequence after the bridge lesson:

  ```text
  从乘加到选词：理解输出分数、选择和停止
  → W10 graph basics：理解运算关系和张量依赖
  → QAIRT/QNN source guide：理解 example、模型生成和 .so
  → W10/W11 execution evidence：区分工具成功和 HTP 执行
  ```

  Give a stopping point so the reader does not treat the entire SDK as required reading.

- [ ] **Step 2: Update the materials directory and inference landing page**

  Add the new guide to the inference materials list and add one visible link in the HTP/model card or the existing technical case list. Keep the page language general and avoid personal schedule or progress claims.

- [ ] **Step 3: Update the manifest**

  Add the exact new Markdown path to `courses/manifest.json`. Do not add SDK files, generated binaries, `target/`, raw traces or local progress directories.

### Task 4: Validate content, links and the runnable example

**Files:**
- Test: `courses/materials/projects/inference-engine/examples/next_word.rs`
- Validate: all modified public Markdown/HTML/JSON files

- [ ] **Step 1: Check public privacy boundaries**

  Run:

  ```bash
  rg -n '/home/|/work/|/data/local/tmp|PID|ro\.product|ro\.soc|personal|个人成绩|用户原话|私人' \
    courses/materials/reading/推理引擎课程 \
    courses/materials/projects/inference-engine \
    courses/materials/README.md inference/index.html
  ```

  Review every hit. Public generic command examples may use `<QAIRT_ROOT>` and `/data/local/tmp/qnn` only when clearly marked as a generic deployment example; remove private host paths and personal identifiers.

- [ ] **Step 2: Run the Rust example checks**

  From `courses/materials/` run:

  ```bash
  cargo test --manifest-path projects/inference-engine/Cargo.toml --example next_word
  cargo run --manifest-path projects/inference-engine/Cargo.toml --example next_word
  rustfmt --check projects/inference-engine/examples/next_word.rs
  ```

  Expected: the example tests pass, the run prints the three worked score rows and ends at the `结束` token, and rustfmt reports no changes.

- [ ] **Step 3: Build and check the course export**

  From the repository root run:

  ```bash
  python3 scripts/build_courses.py
  python3 scripts/check_courses.py
  python3 scripts/check_wikis.py
  git diff --check
  ```

  Expected: course pages build, course and wiki checks exit successfully, and no whitespace errors are reported. Confirm that the generated page for `QAIRT-QNN-模型来源与生成链.md` is reachable from the inference landing page or the materials index.

### Task 5: Commit and push the public course update

**Files:**
- Commit: only the approved public course files, the design document and the implementation plan

- [ ] **Step 1: Review the final diff and staged file list**

  Run:

  ```bash
  git status --short --untracked-files=all
  git diff --stat
  git diff --name-only
  git diff --check
  ```

  Confirm that every staged file belongs to the bridge/QNN public course update and that no SDK, model, raw trace, generated `target/` file or private record is staged.

- [ ] **Step 2: Commit the course update**

  Use:

  ```bash
  git add courses/manifest.json courses/materials/README.md \
    courses/materials/agents/推理学习导师.md \
    courses/materials/projects/inference-engine/README.md \
    courses/materials/projects/inference-engine/examples/next_word.rs \
    courses/materials/reading/推理引擎课程/作业/W10.md \
    courses/materials/reading/推理引擎课程/阅读路线.md \
    courses/materials/reading/推理引擎课程/从乘加到选词.md \
    courses/materials/reading/推理引擎课程/QAIRT-QNN-模型来源与生成链.md \
    inference/index.html \
    docs/superpowers/specs/2026-12-22-inference-qnn-public-materials-design.md \
    docs/superpowers/plans/2026-12-22-inference-qnn-public-materials.md
  git commit -m "docs: connect inference bridge to public QNN examples"
  ```

- [ ] **Step 3: Push and verify the remote branch**

  Run:

  ```bash
  git push origin main
  git status --short --branch
  git log -2 --oneline --decorate
  ```

  Expected: `origin/main` points to the new commit and the intended public course files are clean after the push. Report the actual commit hash and any pre-existing uncommitted files separately.
