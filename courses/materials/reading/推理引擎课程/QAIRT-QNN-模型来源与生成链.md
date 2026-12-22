# QAIRT / QNN：模型来源与生成链

这篇材料回答一个具体问题：看到 `qnn-net-run`、模型 `.so` 和 HTP backend `.so` 时，怎样追到模型代码从哪里来，以及哪一步真正把图交给后端执行。

本文只使用匹配版本 QAIRT 安装包中的文件名和公开文档来讲解。仓库不分发 SDK、模型、厂商共享库或设备运行日志。命令中的 SDK 根目录统一写成 `<QAIRT_ROOT>`；不同版本的工具路径、参数和目标架构以该版本随附文档为准。

## 先看官方 example 里有哪些文件

在本地 QAIRT 安装包中，先定位下面这些入口。它们属于同一条学习路径，但职责不同：

| 文件 | 先看什么 | 它在链路中的位置 |
| --- | --- | --- |
| `examples/QNN/converter/models/qnn_model_float.cpp` | `QnnModel_composeGraphs`、张量、`Conv2d`、`Relu` 和 `QnnModel_freeGraphsInfo` | 模型图的构建代码示例；文件头说明它用于模拟转换器生成的模型文件 |
| `examples/QNN/converter/models/qnn_model_float.bin` | 与静态张量配套的数据 | 保存模型代码引用的外置静态数据，例如权重和 bias |
| `examples/QNN/converter/models/input_list_float.txt` | 每行输入文件的列表格式 | 告诉运行工具本次从哪里读取输入数据 |
| `docs/QAIRT-Docs/QNN/general/converters.html` | converter 的输入、转换阶段和输出形式 | 说明原始框架模型怎样进入 QNN 模型表示 |
| `docs/QAIRT-Docs/QNN/general/tutorial1.html` | 模型库生成和 `qnn-net-run` 的示例 | 说明 `model.cpp/.bin` 怎样变成可加载的模型库 |
| `docs/QAIRT-Docs/QNN/general/sample_app.html` | 加载库、初始化 backend、compose、finalize、execute 和释放 | 从调用方角度说明一次 QNN 运行的生命周期 |

`qnn_model_float.cpp` 是一个很适合阅读的构图样例，但它的存在不能证明某个设备上的 `libminimal.so` 就由它生成。要确认一个具体 `.so` 的来源，还需要对应的源码、生成命令和制品哈希。

## 模型从哪里变成可运行的 `.so`

先把不同文件的边界放在一条线上：

```text
原始框架模型
  → QAIRT/QNN converter（常见入口为 qairt-converter）
  → model.cpp + model.bin（某些流程还会保留或经过 DLC 中间产物）
  → qnn-model-lib-generator
  → lib<model>.so
  → qnn-net-run + libQnnHtp.so
  → compose → finalize → execute
  → output / profiling
```

每个箭头代表一个不同的边界：

1. **原始框架模型**包含原始算子图、权重、输入输出名称和形状。输入可能来自 ONNX、TensorFlow、TFLite 或 PyTorch，具体支持范围以当前版本文档为准。
2. **converter**把框架模型翻译到 QNN 使用的模型表示。转换流程可能包含前端翻译、公共中间表示、可选量化和 QNN backend lowering。对本课要读的输出，重点是 `model.cpp` 中的构图调用和 `model.bin` 中的静态数据。
3. **`model.cpp/model.bin`**是中间模型制品。`model.cpp` 记录怎样创建张量和节点，`.bin` 承载代码引用的外置静态数据。它们还不是 Android 上最终加载的模型共享库。
4. **`qnn-model-lib-generator`**把模型构建代码、静态数据和目标平台的 wrapper/编译环境组合起来，生成目标目录下的 `lib<model>.so`。同一份模型代码要面向不同目标时，目标编译配置也必须匹配。
5. **`qnn-net-run`**是主机侧测试工具。它加载模型库和 backend，读取输入列表，调用模型的构图入口，准备图，执行图并写出结果。
6. **`libQnnHtp.so`**是 HTP backend，负责把后端支持的图操作接到高通 HTP 运行路径。它和模型库是两种不同的共享库，不能互相替代。
7. **output / profiling**分别回答“产生了什么输出”和“这次运行暴露了哪些执行证据”。输出文件本身不自动证明计算发生在 HTP 上，profiling 名称也不自动证明数值正确。

### 只读工具帮助，不猜 converter 参数

不同 QAIRT 版本的 converter 参数和中间产物选项可能不同。先初始化匹配版本的环境，再从帮助和同版本文档确认参数：

```bash
source <QAIRT_ROOT>/bin/envsetup.sh
<QAIRT_ROOT>/bin/x86_64-linux-clang/qairt-converter --help
<QAIRT_ROOT>/bin/x86_64-linux-clang/qnn-model-lib-generator --help
```

课程示例只固定 `qnn-model-lib-generator` 的职责和 `-c`、`-b`、`-o` 这类边界；原始模型的 converter 命令应照当前 SDK 文档填写，不把某一版本的参数当成所有版本的固定接口。

官方 tutorial 展示的模型库生成形式可以先这样读：

```bash
<QAIRT_ROOT>/bin/x86_64-linux-clang/qnn-model-lib-generator \
  -c <MODEL_DIR>/model.cpp \
  -b <MODEL_DIR>/model.bin \
  -o <OUTPUT_DIR>
```

生成器的输出目录和 target 名称以帮助文本为准。生成成功只说明模型库这一步完成；还需要在目标环境加载匹配的 backend，并通过一次实际执行核对输出和后端证据。

## 逐段阅读 `qnn_model_float.cpp`

把源码压缩成下面这条主线：

```text
QnnModel_composeGraphs
  → input tensor
  → static weight / bias tensors
  → Conv2d node
  → Relu node
  → output tensor
  → QnnModel_freeGraphsInfo
```

这个顺序和“从乘加到选词”中的桥接关系是连续的。前一篇讲义先用矩阵向量乘法和 ReLU 得到中间数组；这里把输入、固定参数和算子依赖登记成 QNN 图节点，再由运行时用某次输入求值。

### 1. `QnnModel_composeGraphs` 先创建图对象

`QnnModel_composeGraphs` 是模型库向 QNN 提供的构图入口。源码先创建一个模型对象并初始化图配置，之后通过 `addTensor` 和 `addNode` 逐项登记模型内容。此时主要是在描述计算关系，尚未绑定某次输入后得到最终数值。

### 2. 输入、权重和 bias 是三类不同数据

示例源码中可以看到这些关系：

| 对象 | 类型 | 形状从哪里来 | 数据何时固定 | 上游 / 下游 |
| --- | --- | --- | --- | --- |
| `input_0` | 应用写入的运行时输入 | 源码中的维度数组 | 每次执行由输入文件或调用方提供 | 进入 `Conv2d` |
| `...Conv2D_weight` | 静态 tensor | 源码中的权重维度 | 构图时引用 `model.bin` 中的固定数据 | 与输入一起进入 `Conv2d` |
| `...Conv2D_bias` | 静态 tensor | 源码中的 bias 维度 | 构图时引用 `model.bin` 中的固定数据 | 与输入、权重一起进入 `Conv2d` |
| `Conv2d` 输出 | native tensor | 源码中的输出维度 | 每次执行重新计算 | 作为 `Relu` 的输入 |
| `Relu` 输出 | 应用读取的输出 | 源码中的输出维度 | 每次执行重新计算 | 写入最终输出 |

示例的 `input_0` 是四维 float32 张量，源码给出了输入形状；权重和 bias 的数组也在源码中声明。阅读时先关注“谁是 runtime input、谁是 static tensor”，再看形状和 dtype，最后追踪名字怎样被节点的输入输出数组引用。

### 3. `Conv2d` 怎样接回 `matvec`

卷积没有脱离乘加。对一个输出空间位置和一个输出通道，可以先把它写成：

```text
输出 = 输入局部区域与卷积核逐项相乘后求和 + bias
输出 = relu(输出)
```

这就是一个局部点积。卷积和 W04 的矩阵向量乘法的差别在于：

- 输入带有 batch、高度、宽度和通道等空间维度；
- 卷积核会在多个空间位置重复使用；
- 每个输出通道有一组对应权重；
- 得到的是新的张量，而不是单个向量元素。

因此，阅读 `Conv2d` 节点时，先找输入、weight、bias 和输出，再看 stride、padding、dilation、group 等参数。不要只根据节点名推断完整公式，也不要把卷积样例说成已经把 W04 的 Rust 函数自动搬到了 NPU。

### 4. `Relu` 把上一节点的输出接成下一节点的输入

源码中的 `Relu` 节点输入名就是 `Conv2d` 的输出名，输出 tensor 则成为应用读取的结果。它做的数值变换可以写成：

```text
relu(v) = max(0, v)
```

这条名字连接就是计算图中的数据依赖：`Conv2d` 先产生中间 tensor，`Relu` 再读取同一个 tensor。`Relu` 节点的声明描述了规则和连接；具体数组值仍要到 execute 阶段结合本次输入计算。

### 5. `QnnModel_freeGraphsInfo` 是生命周期的另一端

`composeGraphs` 返回图信息后，调用方会在图不再使用时调用 `QnnModel_freeGraphsInfo` 释放图信息。它说明模型库还有资源生命周期责任；它不是一个算子，也不产生推理输出。把构图、执行和释放分开，后面阅读 QNN sample app 或 Rust FFI 时才不会把所有函数都理解成“计算函数”。

## 四个成功层级要分开

阅读日志或运行结果时，按下面的顺序判断：

| 看到的证据 | 能说明什么 | 还不能说明什么 |
| --- | --- | --- |
| `qnn-net-run` 启动 | ARM 侧测试工具能够开始运行 | 模型库加载成功、图已执行或执行在 HTP 上 |
| `Composing Graphs` / `Finalizing Graphs` 完成 | 模型图被登记，后端完成了执行前准备 | 本次输入已经产生正确输出，或每个节点都在 HTP 上执行 |
| `Executing Graphs` 完成并产生 output 文件 | 这次调用写出了输出制品 | 输出的数学正确性，或没有发生 CPU 回退 |
| 匹配版本的 HTP backend 证据与实际 profiling | 本次运行有后端/加速器执行线索 | 仅凭静态名称证明数值正确；还需结合命令、完成次数、输出和解析后的计数 |

`strings` 只能从二进制或 profile 中提取可打印名称。看到 `QnnHtp`、`conv` 或 `relu` 的字符串，不能单独证明这些节点在本次 execute 中运行。需要使用匹配版本的 profile 工具读取数值，并和本次命令、完成记录及输出放在一起解释。

## `libminimal.so` 的来源边界

`libminimal.so` 是一个文件名和模型库名。若只有一条运行命令，无法据此推出它来自 QAIRT 官方 example，也无法推出它是由哪一个源模型、哪一条 converter 命令或哪一版 SDK 生成的。

要把一个具体模型称为可复现的官方示例，至少要能追到：

1. 模型源码或原始框架模型；
2. converter 或手写模型库的命令；
3. `model.cpp`、`model.bin`、模型 JSON 或等价的构图描述；
4. `qnn-model-lib-generator` 命令和目标平台；
5. 生成 `.so` 前后的哈希及匹配的 SDK/backend 版本。

这些材料缺一部分时，只能说“运行了一个名为 `minimal` 的模型库”。课程中的可追溯阅读对象改用 SDK 内的 `qnn_model_float.cpp/.bin` 和官方文档；它们能解释模型生成链，但不会替代对某个未知 `.so` 的来源核验。

## 本节停止位置

读到下面四点就停，不需要通读整个 SDK：

1. 能在 `qnn_model_float.cpp` 中指出 runtime input、static weight/bias、`Conv2d`、`Relu` 和最终输出；
2. 能用“局部点积 + bias + ReLU”把卷积接回 W04 的乘加；
3. 能画出或写出 `model.cpp/.bin → lib<model>.so → qnn-net-run + backend` 的文件关系；
4. 能区分工具启动、graph compose/finalize、output 产生和 HTP profiling 证据。

完成这四点后，再进入 W10/W11 的真实设备运行。若设备上已有一个来源未知的模型库，先把它当作运行对象，不能把它当作官方 example 的复现结果。
