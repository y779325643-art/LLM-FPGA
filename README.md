# LLM-FPGA：15 板分布式 LLM 推理 FPGA 设计包

本仓库描述一个面向 **GPT-2 Small 同构模型**的 15 块 FPGA 流水式推理系统：B0 负责 Embedding，B1–B12 各承载一个 Transformer Layer，B13 负责 Final LayerNorm 与 LM Head，B14 负责会话和全局控制。板间使用 IPv4/UDP 传输 token、激活值和控制消息。

> 当前版本是 **V1.1 接口闭环后的设计与代码生成契约包**，不是可直接综合、部署或运行推理的完整 RTL 工程。现有 SystemVerilog 包含公共协议定义、板级常量和顶层端口骨架；计算单元、协议状态机、测试平台、约束文件及板卡工程尚待实现。

## 当前完成度

| 内容 | 状态 | 说明 |
| --- | --- | --- |
| 全系统 HLD 与 15 板实施规划 | 已提供 | `master/` 中包含 DOCX/PDF 版本 |
| B0–B14 板级 SDS | 已提供 | 每块板在 `boards/B*/` 下各有 DOCX/PDF |
| 公共协议与数值契约 | 已定义 | 消息类型、线格式、错误码、CSR、CRC 和数值常量已集中定义 |
| 板级代码生成契约 | 已提供 | 15 份 manifest、package 和 top-level 端口骨架 |
| 功能 RTL | 未实现 | 各 `*_board_top.sv` 当前只有接口与约束性注释 |
| 自检 testbench / assertions / golden model | 未提供 | 各板 manifest 已列为必需交付物 |
| 综合、时序、功耗和板测结果 | 未提供 | `results/` 为空，不应据此声称资源或性能指标 |

## 系统划分

```text
Host
  │ TOKEN / result
  ▼
B14 Control & Session
  │ RUN barrier：等待 B0–B13 共 14 个 CONTROL_ACK
  ▼
B0 Embedding ─▶ B1 Layer 0 ─▶ ... ─▶ B12 Layer 11 ─▶ B13 FinalLN + LM Head
      activation       activation                         │
      + ACK            + ACK                              └─ TOKEN ─▶ B14
```

| 逻辑板 | 物理编号 | 职责 | 输入边界 `layer_id` | 输出边界 `layer_id` |
| --- | ---: | --- | ---: | ---: |
| B0 | 1 | Embedding | N/A | 0 |
| B1–B12 | 2–13 | Transformer Layer 0–11 | 0–11 | 1–12 |
| B13 | 14 | Final LayerNorm + LM Head | 12 | N/A |
| B14 | 15 | Control + Session | N/A | N/A |

`layer_id` 表示“下一消费者边界”，不是当前发送板编号。线上地址使用逻辑 ID B0–B14（0–14）；物理编号 1–15 只用于文档和布线。

## 冻结的系统契约

- 模型：12 层、隐藏维度 768、12 个 attention heads、FFN 维度 3072、最大上下文 1024、词表 50257。
- 数值：权重/激活存储与传输为 FP16，乘加与归约为 FP32，RNE 舍入，固定升序归约。
- 执行：batch size 为 1，单会话、单 token 在途，仅推理；不支持训练、运行时权重更新或未经批准的压缩。
- 传输：每个 `FP16[768]` 激活共 1536 bytes，固定拆成 1024 + 512 bytes 两段。
- 完整性：使用 CRC-32/ISO-HDLC；接收方完成全部分片校验并原子提交后才发送 `ACTIVATION_ACK`。
- 同步：B14 向 B0–B13 下发 `RUN`，收齐 14 个 `CONTROL_ACK` 后才向 B0 发送 token。
- 容量风险：B0 Embedding 权重约 75.12 MiB，B13 LM Head 权重约 73.62 MiB，均需外部存储及额外缓冲空间。
- 性能边界：attention 计算量与 KV 流量随 token position 增长，后续评估必须覆盖不同上下文长度。

## 仓库结构

```text
.
├── master/                    # 全系统 HLD、设计与实施规划（DOCX/PDF）
├── boards/B0 ... B14/         # 15 块板的 SDS 与代码生成契约
│   └── codegen_contract/
│       ├── README.md          # 本板实现约束与阅读顺序
│       ├── *_manifest.yaml    # 板号、角色、profile、策略和必需产物
│       ├── *_pkg.sv           # 板级常量与状态类型
│       └── *_board_top.sv     # 顶层接口骨架（尚无功能实现）
├── common/
│   ├── llm15_system_manifest.yaml  # 模型、数值、执行及传输契约
│   ├── llm15_board_map.yaml        # 板级职责、拓扑和存储规模
│   ├── llm15_common_pkg.sv         # 公共 SystemVerilog 单一事实源
│   └── README.md
├── results/                   # 未来放置可复现验证、综合和板测结果
├── CROSS_CHECK_CLOSURE.md     # V1.1 cross-check 闭环记录
└── DELIVERY_MANIFEST.sha256   # 交付文件 SHA-256 清单
```

## 建议阅读顺序

1. 阅读 [`CROSS_CHECK_CLOSURE.md`](CROSS_CHECK_CLOSURE.md)，了解 V1.1 已冻结的接口决策。
2. 阅读 [`common/README.md`](common/README.md) 和两个公共 manifest，掌握系统级约束与板间映射。
3. 阅读 `master/` 中的 HLD 和全系统实施规划。
4. 进入目标板的 `boards/B*/`，先读该板 SDS，再读 `codegen_contract/`。
5. 实现时先使用 `unit_test` profile，再进入 production profile；production 参数能够 elaboration 不代表已满足资源、时序或性能目标。

## 契约检查

这些 `.yaml` 文件当前使用 JSON 语法，可以在 PowerShell 中直接解析：

```powershell
Get-Content common/llm15_system_manifest.yaml -Raw | ConvertFrom-Json
Get-Content common/llm15_board_map.yaml -Raw | ConvertFrom-Json
Get-ChildItem boards/*/codegen_contract/*_manifest.yaml |
  ForEach-Object { Get-Content $_.FullName -Raw | ConvertFrom-Json } |
  Select-Object board_id, logical_board_id, physical_board_number, role
```

实现单板 RTL 后，建议至少按以下顺序交付并记录结果：

1. 公共 package 与板级 package/top 的 lint 和 elaboration；
2. `unit_test` profile 的自检 testbench、assertions、golden 对比和 coverage；
3. production profile 的综合、资源、时序与功耗报告；
4. 多板 RESET/RUN barrier、分片、CRC、sequence、ACK 与错误注入验证；
5. 不同 token position 下的端到端吞吐、时延和板上功耗测量；
6. 将工具版本、Git hash、profile、seed、结果 JSON 和偏差记录归档到 `results/`。

## 已知问题

- `common/llm15_common_pkg.sv` 的 `wire_header_t.sequence` 使用了 SystemVerilog 保留字；当前 Icarus Verilog 与 Verilator 均无法通过语法检查。进入 RTL 实现前需统一重命名，并同步所有协议文档与生成代码。
- 交付包中的 34 个 DOCX/PDF 文件名在当前工作树中出现编码乱码。100 项清单所列内容的 SHA-256 均能找到匹配文件，但按 `DELIVERY_MANIFEST.sha256` 中的原始路径直接校验会报告 34 项缺失。应先恢复文件名，再重新生成并验证清单。
- 除根 `README.md` 外，当前设计包目录在 Git 中仍显示为未跟踪文件；正式协作或发布前应审查后纳入版本控制。
- 尚未指定并验证具体 FPGA 开发板、器件、DDR/Ethernet/时钟及浮点 IP 实现；不得从本设计包推导 Fmax、资源、功耗或吞吐结论。

## 下一步优先级

1. 修复文档文件名编码及 `sequence` 保留字问题，恢复可重复的完整性与 lint 基线。
2. 固定目标 FPGA 板卡、器件和工具链，明确 vendor IP 边界与约束文件。
3. 先完成公共 UDP/分片/CRC/ACK/CSR 基础设施和 B14 控制 barrier。
4. 以 `unit_test` profile 实现并验证 B0、单个 Transformer 板和 B13，再扩展到 B1–B12。
5. 建立端到端仿真、综合和多板硬件验证流水线，并只从 `results/` 中发布可复现指标。

## 版本与依据

本文依据仓库当前的 V1.1 common contract、V1.2 HLD cross-check 闭环材料和 B0–B14 codegen contracts 编写。若文档与代码生成契约冲突，应按 `common/llm15_common_pkg.sv`、公共 manifests、板级 SDS、板级 package/top 的顺序处理；已知的 SystemVerilog 语法问题除外。
