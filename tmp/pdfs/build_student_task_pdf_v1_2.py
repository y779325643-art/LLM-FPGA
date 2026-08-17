from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Frame,
    KeepTogether,
    LongTable,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = Path(r"D:\Project\LLM-FPGA\output\pdf\大语言模型推理加速芯片设计_学生任务书_V1.2_系统介绍与分组细化版.pdf")


# Palette
NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#1E5A85")
CYAN = colors.HexColor("#2A91A8")
GOLD = colors.HexColor("#C7952D")
GREEN = colors.HexColor("#327A62")
RED = colors.HexColor("#B54747")
INK = colors.HexColor("#1C2731")
MUTED = colors.HexColor("#5E6B76")
PALE_BLUE = colors.HexColor("#EAF3F8")
PALE_GOLD = colors.HexColor("#FFF5DE")
PALE_GREEN = colors.HexColor("#EAF6F0")
PALE_RED = colors.HexColor("#FCEDED")
PALE_GRAY = colors.HexColor("#F3F5F7")
GRID = colors.HexColor("#C7D0D8")


def register_fonts():
    pdfmetrics.registerFont(
        TTFont("MSYH", r"C:\Windows\Fonts\msyh.ttc", subfontIndex=0)
    )
    pdfmetrics.registerFont(
        TTFont("MSYH-Bold", r"C:\Windows\Fonts\msyhbd.ttc", subfontIndex=0)
    )


register_fonts()


BASE = getSampleStyleSheet()
STYLES = {
    "cover_kicker": ParagraphStyle(
        "cover_kicker",
        fontName="MSYH-Bold",
        fontSize=11,
        leading=16,
        textColor=CYAN,
        spaceAfter=10,
    ),
    "cover_title": ParagraphStyle(
        "cover_title",
        fontName="MSYH-Bold",
        fontSize=27,
        leading=38,
        textColor=NAVY,
        spaceAfter=12,
    ),
    "cover_subtitle": ParagraphStyle(
        "cover_subtitle",
        fontName="MSYH",
        fontSize=13,
        leading=22,
        textColor=BLUE,
        spaceAfter=22,
    ),
    "H1": ParagraphStyle(
        "H1",
        fontName="MSYH-Bold",
        fontSize=17,
        leading=24,
        textColor=NAVY,
        spaceBefore=10,
        spaceAfter=8,
        keepWithNext=True,
    ),
    "H2": ParagraphStyle(
        "H2",
        fontName="MSYH-Bold",
        fontSize=12.5,
        leading=19,
        textColor=BLUE,
        spaceBefore=8,
        spaceAfter=5,
        keepWithNext=True,
    ),
    "H3": ParagraphStyle(
        "H3",
        fontName="MSYH-Bold",
        fontSize=10.5,
        leading=16,
        textColor=INK,
        spaceBefore=6,
        spaceAfter=4,
        keepWithNext=True,
    ),
    "body": ParagraphStyle(
        "body",
        fontName="MSYH",
        fontSize=9.2,
        leading=15.2,
        textColor=INK,
        alignment=TA_LEFT,
        spaceAfter=5,
    ),
    "small": ParagraphStyle(
        "small",
        fontName="MSYH",
        fontSize=7.8,
        leading=12.2,
        textColor=INK,
    ),
    "tiny": ParagraphStyle(
        "tiny",
        fontName="MSYH",
        fontSize=6.8,
        leading=9.8,
        textColor=INK,
    ),
    "table_head": ParagraphStyle(
        "table_head",
        fontName="MSYH-Bold",
        fontSize=7.6,
        leading=11.5,
        textColor=colors.white,
        alignment=TA_CENTER,
    ),
    "table_cell": ParagraphStyle(
        "table_cell",
        fontName="MSYH",
        fontSize=7.5,
        leading=11.7,
        textColor=INK,
    ),
    "table_cell_center": ParagraphStyle(
        "table_cell_center",
        fontName="MSYH",
        fontSize=7.5,
        leading=11.7,
        textColor=INK,
        alignment=TA_CENTER,
    ),
    "cover_label": ParagraphStyle(
        "cover_label",
        fontName="MSYH-Bold",
        fontSize=7.5,
        leading=11.7,
        textColor=colors.white,
    ),
    "callout": ParagraphStyle(
        "callout",
        fontName="MSYH",
        fontSize=9,
        leading=15,
        textColor=INK,
    ),
    "code": ParagraphStyle(
        "code",
        fontName="Courier",
        fontSize=7.2,
        leading=10.6,
        textColor=colors.HexColor("#253849"),
    ),
    "toc_title": ParagraphStyle(
        "toc_title",
        fontName="MSYH-Bold",
        fontSize=20,
        leading=28,
        textColor=NAVY,
        spaceAfter=14,
    ),
}


def P(text, style="body"):
    return Paragraph(text, STYLES[style])


def H1(text):
    return Paragraph(text, STYLES["H1"])


def H2(text):
    return Paragraph(text, STYLES["H2"])


def H3(text):
    return Paragraph(text, STYLES["H3"])


def bullet(text, level=0):
    indent = 4 * mm + level * 5 * mm
    return Paragraph(
        f"<bullet>&bull;</bullet>{text}",
        ParagraphStyle(
            f"bullet_{level}_{abs(hash(text))}",
            parent=STYLES["body"],
            leftIndent=indent,
            firstLineIndent=-3.5 * mm,
            bulletIndent=indent - 3.5 * mm,
            spaceAfter=3,
        ),
    )


def numbered(n, text):
    return Paragraph(
        f"<b>{n}.</b> {text}",
        ParagraphStyle(
            f"numbered_{n}_{abs(hash(text))}",
            parent=STYLES["body"],
            leftIndent=7 * mm,
            firstLineIndent=-7 * mm,
            spaceAfter=4,
        ),
    )


def callout(title, text, tone="blue"):
    palette = {
        "blue": (BLUE, PALE_BLUE),
        "gold": (GOLD, PALE_GOLD),
        "green": (GREEN, PALE_GREEN),
        "red": (RED, PALE_RED),
    }
    accent, bg = palette[tone]
    content = P(f"<b>{title}</b><br/>{text}", "callout")
    tbl = Table([["", content]], colWidths=[3 * mm, 160 * mm])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), accent),
                ("BACKGROUND", (1, 0), (1, 0), bg),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (1, 0), (1, 0), 8),
                ("RIGHTPADDING", (1, 0), (1, 0), 8),
                ("TOPPADDING", (1, 0), (1, 0), 7),
                ("BOTTOMPADDING", (1, 0), (1, 0), 7),
                ("BOX", (0, 0), (-1, -1), 0.4, accent),
            ]
        )
    )
    return tbl


def mk_table(headers, rows, widths, *, small=False, center_cols=None, repeat=True, compact=False):
    center_cols = set(center_cols or [])
    head = [P(h, "table_head") for h in headers]
    data = [head]
    for row in rows:
        cells = []
        for idx, val in enumerate(row):
            style = "table_cell_center" if idx in center_cols else ("tiny" if small else "table_cell")
            cells.append(P(str(val), style))
        data.append(cells)
    tbl = LongTable(data, colWidths=widths, repeatRows=1 if repeat else 0, hAlign="LEFT")
    vertical_padding = 2 if compact else 4
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.35, GRID),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE_GRAY]),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), vertical_padding),
                ("BOTTOMPADDING", (0, 0), (-1, -1), vertical_padding),
            ]
        )
    )
    return tbl


class StudentDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        cover_frame = Frame(
            20 * mm,
            18 * mm,
            A4[0] - 40 * mm,
            A4[1] - 36 * mm,
            id="cover_frame",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        body_frame = Frame(
            18 * mm,
            17 * mm,
            A4[0] - 36 * mm,
            A4[1] - 34 * mm,
            id="body_frame",
            leftPadding=0,
            rightPadding=0,
            topPadding=8 * mm,
            bottomPadding=5 * mm,
        )
        self.addPageTemplates(
            [
                PageTemplate(id="Cover", frames=[cover_frame], onPage=self.cover_page),
                PageTemplate(id="Body", frames=[body_frame], onPage=self.body_page),
            ]
        )
        self._heading_seq = 0

    def beforeDocument(self):
        # multiBuild lays out the same story more than once while resolving the
        # TOC.  Stable bookmark names are required across those passes.
        self._heading_seq = 0
        super().beforeDocument()

    def cover_page(self, canvas, doc):
        canvas.saveState()
        w, h = A4
        canvas.setFillColor(NAVY)
        canvas.rect(0, h - 34 * mm, w, 34 * mm, stroke=0, fill=1)
        canvas.setFillColor(CYAN)
        canvas.rect(0, h - 38 * mm, w, 4 * mm, stroke=0, fill=1)
        canvas.setFillColor(PALE_BLUE)
        canvas.rect(0, 0, w, 16 * mm, stroke=0, fill=1)
        canvas.setStrokeColor(colors.HexColor("#D8E4EC"))
        for offset in range(0, 160, 16):
            canvas.line(w - (offset + 18) * mm, h - 34 * mm, w - offset * mm, h)
        canvas.restoreState()

    def body_page(self, canvas, doc):
        canvas.saveState()
        w, h = A4
        canvas.setStrokeColor(colors.HexColor("#D6DEE5"))
        canvas.setLineWidth(0.5)
        canvas.line(18 * mm, h - 14 * mm, w - 18 * mm, h - 14 * mm)
        canvas.setFont("MSYH", 7.2)
        canvas.setFillColor(MUTED)
        canvas.drawString(18 * mm, h - 10.5 * mm, "大语言模型推理加速芯片设计 | 学生公开版 V1.2")
        canvas.drawRightString(w - 18 * mm, h - 10.5 * mm, "15逻辑节点 + 单板硬件先导")
        canvas.line(18 * mm, 13 * mm, w - 18 * mm, 13 * mm)
        canvas.drawString(18 * mm, 8.5 * mm, "科研训练任务书 | 2026-08-17")
        canvas.drawRightString(w - 18 * mm, 8.5 * mm, f"第 {doc.page} 页")
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        style = flowable.style.name
        if style not in ("H1", "H2"):
            return
        # The cover contains one H2-styled note for visual consistency.  It is
        # intentionally excluded from the document outline and TOC.
        if self.page == 1:
            return
        level = 0 if style == "H1" else 1
        text = flowable.getPlainText()
        key = f"heading_{self._heading_seq}"
        self._heading_seq += 1
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(text, key, level=level, closed=False)
        self.notify("TOCEntry", (level, text, self.page, key))


def build_story():
    S = []

    # Cover
    S.append(Spacer(1, 33 * mm))
    S.append(P("科研训练项目任务书", "cover_kicker"))
    S.append(P("大语言模型推理加速芯片设计", "cover_title"))
    S.append(P("15节点架构仿真与单板 FPGA 硬件先导", "cover_subtitle"))
    S.append(
        callout(
            "本期交付定位",
            "15个逻辑节点的软件闭环 + 1块AC820真实B0节点 + 1个代表性768×768 GEMV硬件样板。"
            "物理三板链和十五板链仅在新增板卡到位后启用，不作为本期学生必达项。",
            "gold",
        )
    )
    S.append(Spacer(1, 12 * mm))
    cover_meta = [
        ["项目性质", "科研训练", "学生规模", "6人，3组，每组2人"],
        ["计划周期", "W1-W24", "主要器件", "AC820 / XC7Z020CLG484-2"],
        ["实现主线", "Verilog + Python Golden", "模型基线", "GPT-2 small，稠密FP16"],
        ["文档状态", "学生公开版 V1.2", "发布日期", "2026-08-17"],
    ]
    meta = Table(
        [
            [P(row[0], "cover_label"), P(row[1], "table_cell"), P(row[2], "cover_label"), P(row[3], "table_cell")]
            for row in cover_meta
        ],
        colWidths=[25 * mm, 48 * mm, 25 * mm, 65 * mm],
    )
    meta.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), NAVY),
                ("BACKGROUND", (2, 0), (2, -1), NAVY),
                ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
                ("TEXTCOLOR", (2, 0), (2, -1), colors.white),
                ("FONTNAME", (0, 0), (0, -1), "MSYH-Bold"),
                ("FONTNAME", (2, 0), (2, -1), "MSYH-Bold"),
                ("BACKGROUND", (1, 0), (1, -1), colors.white),
                ("BACKGROUND", (3, 0), (3, -1), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.45, GRID),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    S.append(meta)
    S.append(Spacer(1, 18 * mm))
    S.append(P("适用范围说明", "H2"))
    S.append(
        P(
            "本任务书依据《15块FPGA开发板实现小型LLM HLD V1.2》制定，并结合当前真实条件重新划定验收边界。"
            "它验证原15板架构的模型分层、公共协议、Golden证据链和关键硬件实现方法，不等同于已经交付15块FPGA并发运行的实体系统。"
        )
    )
    S.append(NextPageTemplate("Body"))
    S.append(PageBreak())

    # TOC
    S.append(P("目录", "toc_title"))
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(
            "TOC1", fontName="MSYH-Bold", fontSize=9.4, leading=16, leftIndent=0, textColor=NAVY
        ),
        ParagraphStyle(
            "TOC2", fontName="MSYH", fontSize=8.2, leading=14, leftIndent=8 * mm, textColor=INK
        ),
    ]
    S.append(toc)
    S.append(PageBreak())

    # 1
    S.append(H1("1. 项目定位、整体系统与边界"))
    S.append(H2("1.1 已确认的事实"))
    facts = [
        ["课程/项目", "大语言模型推理加速芯片设计；科研训练；6名学生，3组，每组2人；相对周期W1-W24。"],
        ["学生基础", "Verilog/SystemVerilog入门；HLS/C++与Python可独立开发；无FPGA上板、DDR和以太网经验。"],
        ["硬件", "1块AC820，Zynq-7000 XC7Z020CLG484-2；两颗512MB DDR3组成32位数据宽度，总标称容量约1GB；无备板。"],
        ["工具", "Windows，Vivado 2024.2；主要实现语言为Verilog；Vitis/HLS版本与许可证在G0核验。"],
        ["仓库", "GitHub仓库 y779325643-art/LLM-FPGA 已建立；当前仅有标题README，无代码、CI或共享工程基线。"],
        ["已有资产", "教师已提供板级工程和约束；DDR封装、MAC/UDP、公共协议、计算算子、Host程序和Testbench均尚未提供。"],
    ]
    S.append(mk_table(["类别", "当前事实"], facts, [34 * mm, 129 * mm]))
    S.append(Spacer(1, 4 * mm))
    S.append(
        callout(
            "不可回避的范围修正",
            "当前只有1块实板，学生无法完成物理三板链或物理15板端到端。任何报告都不得把软件节点、单板复用或预期配置写成15板实测。",
            "red",
        )
    )
    S.append(H2("1.2 本期三级成功标准"))
    tiers = [
        ["必达", "15逻辑节点软件闭环；真实AC820 B0；真实768×768 GEMV样板；协议/数值/错误日志可复现。", "决定项目是否通过"],
        ["目标", "真实GPT-2维度的公共Block完成仿真或单层上板；真实B0替换虚拟B0连续32 token；UDP物理链路可演示。", "决定良好与优秀"],
        ["挑战", "完整Block上板、B13硬件、单板时分复用完整模型、真实三板/十五板链或经过公平基线的性能优化。", "只用于加分，不阻塞主线"],
    ]
    S.append(mk_table(["层级", "交付定义", "评价作用"], tiers, [20 * mm, 111 * mm, 32 * mm], center_cols=[0, 2]))
    S.append(H2("1.3 第一版明确不做"))
    for item in [
        "不做训练、反向传播、在线更新、MoE、多模态和多请求调度。",
        "不在G0通过前引入INT8/INT4、剪枝、低秩、蝶形、Top-k稀疏或流水重叠。",
        "不以token/s、功耗或能效作为通过门槛；性能只要求如实测量。",
        "不让学生从零设计DDR PHY/MIG或千兆以太网PHY/MAC。必须使用教师批准的参考工程、PS路径或厂商IP。",
        "不把大型权重、生成目录和临时波形直接提交到Git仓库。",
    ]:
        S.append(bullet(item))

    S.append(PageBreak())
    S.append(H2("1.4 整体系统介绍：从Prompt到下一Token"))
    S.append(
        callout(
            "先用一句话理解项目",
            "Host把Prompt转成Token；软件B14调度；B0生成768维向量；B1-B12完成12层计算；"
            "B13选出下一Token；软件B14循环，直到EOS、上限、STOP或错误。",
            "blue",
        )
    )

    S.append(H3("1.4.1 本项目做推理，不做训练"))
    S.append(P("GPT-2权重已经由公开预训练得到。本项目不修改权重，而是把一次前向推理拆成模型、协议、存储、控制和验证模块，再将其中的B0与代表性GEMV放到FPGA上验证。"))
    train_infer = [
        ["训练", "反复读取大量语料，计算梯度并更新权重", "本项目不实现"],
        ["推理", "权重只读；根据Prompt逐Token预测后续Token", "本项目实现"],
        ["工程重点", "正确的张量、数值、消息、状态和错误处理", "先正确和可复现，再讨论性能"],
    ]
    S.append(mk_table(["概念", "通俗解释", "本期处理"], train_infer, [25 * mm, 90 * mm, 48 * mm]))
    S.append(
        callout(
            "三个身份必须分开",
            "Host负责用户文本、模型文件和结果展示，逻辑地址为0xFE；B14是逻辑节点14，负责会话、屏障和Token循环；"
            "二者可运行在同一个Python进程，但职责和协议身份不同。B14本期不是FPGA bitstream。",
            "gold",
        )
    )

    S.append(H3("1.4.2 完整推理流水线"))
    pipeline = Table(
        [[
            P("Host前端 + 软件B14<br/><font size='7'>Prompt/Tokenizer<br/>session/控制/日志</font>", "table_cell_center"),
            P("<font size='6'>TOKEN<br/>-&gt;</font>", "table_cell_center"),
            P("B0 Embedding<br/><font size='7'>本期唯一真实AC820角色<br/>wte + wpe</font>", "table_cell_center"),
            P("<font size='6'>FP16[768]<br/>-&gt;</font>", "table_cell_center"),
            P("B1-B12<br/><font size='7'>同一Block实现 x 12层<br/>不同权重与KV-cache</font>", "table_cell_center"),
            P("<font size='6'>FP16[768]<br/>-&gt;</font>", "table_cell_center"),
            P("软件B13<br/><font size='7'>Final LN + LM Head<br/>greedy top-1</font>", "table_cell_center"),
        ]],
        colWidths=[30 * mm, 13 * mm, 29 * mm, 14 * mm, 37 * mm, 14 * mm, 26 * mm],
        hAlign="LEFT",
    )
    pipeline.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), PALE_BLUE),
                ("BACKGROUND", (2, 0), (2, 0), PALE_GOLD),
                ("BACKGROUND", (4, 0), (4, 0), PALE_GRAY),
                ("BACKGROUND", (6, 0), (6, 0), PALE_GREEN),
                ("BOX", (0, 0), (0, 0), 0.8, BLUE),
                ("BOX", (2, 0), (2, 0), 1.1, GOLD),
                ("BOX", (4, 0), (4, 0), 0.8, GRID),
                ("BOX", (6, 0), (6, 0), 0.8, GREEN),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    S.append(pipeline)
    S.append(Spacer(1, 3 * mm))
    S.append(P("B13输出下一Token后，软件B14判断是否停止；若继续，则用下一位置token_pos=p+1把该Token再次送入B0。B0-B14是逻辑角色编号，不表示当前有15块实体板。"))

    S.append(H3("1.4.3 一条Token在系统中的七步旅程"))
    token_journey = [
        ["0", "Host", "Prompt经Tokenizer变为[t0, t1, ..., tN-1]；Tokenizer只在Host执行。", "Token ID序列"],
        ["1", "软件B14", "创建session；选择当前Token和token_pos；发送TOKEN消息。", "token_id + token_pos"],
        ["2", "B0", "读取wte[token_id]和wpe[token_pos]两行768维FP16向量并相加。", "ACTIVATION FP16[768] = 1,536 B"],
        ["3", "B1-B12", "同一Block实现按层依次执行；每层加载不同权重，并读写本层KV-cache。", "逐层更新的768维激活"],
        ["4", "软件B13", "Final LayerNorm后扫描50,257个logit，按greedy和tie-break选出最大项。", "下一Token ID、score、EOS"],
        ["5", "软件B14", "Prefill阶段只采用最后Prompt位置的预测；Decode阶段采用每次预测。", "继续、STOP或ERROR"],
        ["6", "Host", "收集Token、解码文本，并保存报文、数值误差、首错和全部版本hash。", "文本与可复现证据"],
    ]
    S.append(mk_table(["步", "执行者", "发生什么", "输出"], token_journey, [13 * mm, 28 * mm, 87 * mm, 35 * mm], small=True, center_cols=[0]))
    S.append(P("每个768维FP16激活固定为1,536 B，线上分成1,024 B和512 B两片。只有两片Header、CRC、metadata都正确并原子提交后，下游节点才可开始计算并返回ACK。"))

    S.append(H3("1.4.4 Prefill与Decode不是两套模型"))
    prefill_decode = [
        ["输入来源", "Prompt中已经给定的Token", "B13上一轮预测出的Token"],
        ["处理方式", "按token_pos=0..N-1逐个通过完整B0-B13", "每轮只把最新Token通过完整B0-B13"],
        ["B13预测", "前N-1个位置只记录、不选用；最后位置预测成为首个生成Token", "每轮预测都用于下一轮，除非EOS/上限/STOP/ERROR"],
        ["KV-cache", "每个位置都必须在B1-B12各层写入K/V，不能跳过中间Token", "读取历史K/V并追加当前位置K/V"],
        ["位置规则", "Prompt位置为0..N-1", "首个生成Token位置为N，之后连续递增"],
    ]
    S.append(mk_table(["对比项", "Prefill", "Decode"], prefill_decode, [30 * mm, 66 * mm, 67 * mm], small=True))
    timeline = Table(
        [[P("t0@0  ->  t1@1  ->  ...  ->  t(N-1)@(N-1)  ->  g0@N  ->  g1@(N+1)  ->  ...", "code")]],
        colWidths=[163 * mm],
    )
    timeline.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE_GRAY), ("BOX", (0, 0), (-1, -1), 0.5, GRID), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    S.append(timeline)

    S.append(H3("1.4.5 权重、激活、KV-cache和控制状态"))
    data_kinds = [
        ["模型权重", "模型已经学到的只读参数", "加载后跨session保留", "B0 Embedding；B1-B12各层矩阵；B13 tied LM Head"],
        ["激活", "当前Token在当前层的中间结果", "每Token、每层变化，使用后可覆盖", "节点间传输FP16[768]，即1,536 B"],
        ["KV-cache", "每层对当前会话历史Token的K/V记忆", "随token_pos增长；RESET_SESSION后清空", "B1-B12每层独立；单层满1024位置约3 MiB"],
        ["控制状态", "session、sequence、token_pos、状态和首错", "会话内有效；显式RESET后重建", "软件B14与每个逻辑节点的CSR/日志"],
        ["工程证据", "case_id、原始包、误差、bitstream/权重/commit hash", "长期保存，用于复现", "Host results/与reports/"],
    ]
    S.append(mk_table(["对象", "通俗理解", "生命周期", "主要位置/规则"], data_kinds, [25 * mm, 49 * mm, 42 * mm, 47 * mm], small=True))
    S.append(P("可把权重理解为固定教材，激活理解为正在传递的答题纸，KV-cache理解为每一层只为当前会话保存的课堂笔记。"))

    S.append(H3("1.4.6 三种验证形态必须严格区分"))
    verification_modes = [
        ["软件Golden", "0", "单一参考模型或算子函数", "公式、张量、logit和Token期望", "软件参考结果"],
        ["虚拟15逻辑节点", "0", "B0-B14均为软件；消息必须经过同一序列化路径", "层边界、CRC/ACK、FSM、故障和128 Token", "15逻辑节点软件验证"],
        ["单板B0 HIL", "1", "真实B0 + 软件B1-B13（13个）+ 软件B14（1个）；Host在15节点之外", "真实DDR/FP16/链路、逐Token B0证据和32 Token闭环", "单板B0硬件在环"],
        ["未来多板", "3或15", "只有板卡真实同时运行时成立", "真实跨板供电、网络、时延、功耗和稳定性", "条件/挑战，不是本期基线"],
    ]
    S.append(mk_table(["形态", "实板数", "执行载体", "主要验证", "允许使用的结论"], verification_modes, [29 * mm, 17 * mm, 51 * mm, 45 * mm, 21 * mm], small=True, center_cols=[1]))
    S.append(
        callout(
            "真实B0 HIL的判定底线",
            "软件B1必须直接消费AC820实际输出的1,536 B激活；下一轮Token必须再次进入同一真实B0。"
            "若Host旁路硬件后重新计算软件B0，或只在板上做两行向量相加，则不能称为完整B0 HIL。",
            "red",
        )
    )

    S.append(H3("1.4.7 系统从启动到结束的生命周期"))
    lifecycle = [
        ["1 冻结", "读取model/tokenizer lock、tensor manifest、wire schema和numeric contract并核对hash。"],
        ["2 启动", "Host启动软件B14和软件节点；AC820加载记录hash的B0 bitstream及权重。"],
        ["3 发现/配置", "B14核对B0-B13共14个被控逻辑节点、协议版本、角色、邻接和模型身份。"],
        ["4 建立会话", "B14创建非零session_id并RESET_SESSION；B1-B12的KV有效长度清零。"],
        ["5 Prefill", "B14按token_pos=0..N-1输入Prompt Token；每个Token完整经过B0-B13。"],
        ["6 首次生成", "采用Prompt最后位置的B13预测，形成位置N的第一个生成Token。"],
        ["7 Decode", "预测Token再次进入B0；每轮完整执行并产生p+1位置Token。"],
        ["8 停止", "遇到EOS、上下文上限、用户STOP或硬错误后不再发送新Token。"],
        ["9 DRAIN", "处理在途ACK，导出首错、计数器、原始包、数值探针和资源/时序信息。"],
        ["10 复现", "保存case_id及模型/权重/bitstream/commit hash；新运行必须建立新session。"],
    ]
    S.append(mk_table(["阶段", "学生必须理解的行为"], lifecycle, [30 * mm, 133 * mm], small=True, compact=True))

    S.append(H3("1.4.8 三组成果如何汇合"))
    integration = [
        ["第1组", "板级shell、DDR/传输、wire schema、CRC/ACK/CSR、软件B14和日志工具", "给第2/3组稳定接口与行为替身"],
        ["第2组", "G_math/G_exec/G_bit、基础算子、768x768 GEMV和公共Block", "给系统唯一数值判据和可集成计算核"],
        ["第3组", "模型锁、权重manifest、虚拟节点、软件B13、真实B0和HIL runner", "把模型、协议、软件节点和真实板连接成闭环"],
        ["统一Gate", "同一协议版本、model revision、manifest、case_id和日志schema，所有hash匹配", "依次通过Golden、虚拟15节点和真实B0 HIL"],
    ]
    S.append(mk_table(["来源", "交付到集成点的内容", "对其他组的意义"], integration, [25 * mm, 94 * mm, 44 * mm], small=True))
    S.append(P("推荐集成顺序：软件Golden -> 虚拟15逻辑节点 -> 独立RTL算子 -> 真实B0单元板测 -> 真实B0混合HIL。任何后一步都必须保留前一步作为定位基线。"))

    S.append(H3("1.4.9 学生速查术语"))
    glossary = [
        ["逻辑节点", "协议和模型中的固定职责B0-B14，不等于独立实板。"],
        ["物理板", "实际存在并同时运行bitstream的AC820；本期数量为1。"],
        ["软件节点", "在PC上实现某个B角色行为，并遵守同一模型、协议和日志合同的程序。"],
        ["虚拟集群", "B0-B14全部由软件节点组成的端到端验证系统。"],
        ["HIL", "Hardware-in-the-Loop；真实硬件输出被后续软件节点实际消费的混合闭环。"],
        ["Token ID", "GPT-2词表中的整数编号；EOS为50256。"],
        ["token_pos", "Token在Prompt加生成序列中的连续位置，从0开始。"],
        ["sequence", "协议消息序号，用于去重和顺序检查，不表示文本位置。"],
        ["layer_id", "激活所在模型边界；B0输出0，Bn接收n-1并输出n。"],
        ["Activation", "当前Token在一层中的768维中间向量。"],
        ["KV-cache", "B1-B12每层独立保存的历史K/V；随会话和位置增长。"],
        ["Golden", "独立于被测实现的参考结果；不能由RTL输出反向生成。"],
        ["bit-exact", "逐位完全一致，不是误差较小。"],
        ["fail-stop", "硬错误后停止新Token、锁存首错，显式RESET后再继续。"],
    ]
    S.append(mk_table(["术语", "本项目中的准确含义"], glossary, [32 * mm, 131 * mm], small=True, compact=True))
    S.append(
        callout(
            "开始写模块前先回答六个问题",
            "谁调用我？输入是什么、shape多大？输出是什么、何时valid？使用哪份数值合同？状态和错误如何清除？"
            "用哪个case_id和Golden自动判定？这六项答不全，先补接口说明，不要直接写RTL。",
            "green",
        )
    )

    S.append(PageBreak())

    # 2
    S.append(H1("2. 学习目标与工程原则"))
    goals = [
        "解释GPT-2 small从Token、Embedding、12层Transformer到LM Head的推理数据流。",
        "把系统需求转换成可执行的模型、数值、存储、协议和状态机合同。",
        "使用Verilog实现参数化流式模块、控制状态机、错误检测和板级接口。",
        "使用Python/PyTorch建立数学Golden、执行Golden和位精确Golden。",
        "完成至少一个真实模块的综合、实现、时序检查和AC820上板验证。",
        "使用DDR、UART或以太网及其行为替身完成数据搬运和故障定位。",
        "通过自动测试、原始日志、哈希和交叉复现形成工程证据。",
        "使用Issue、短期分支、Pull Request、代码评审和Gate开展协作。",
    ]
    for i, item in enumerate(goals, 1):
        S.append(numbered(i, item))
    S.append(
        callout(
            "工程总原则",
            "先软件闭环，再算子闭环，再单板闭环，再硬件在环。任何依赖都必须提供软件或行为替身，使其他组不因DDR、UDP或计算核延期而停工。",
            "green",
        )
    )

    # 3
    S.append(H1("3. 冻结的模型与15节点架构"))
    S.append(H2("3.1 模型和Tokenizer锁定"))
    model_rows = [
        ["模型ID", "openai-community/gpt2"],
        ["固定revision", "607a30d783dfa663caf39e06633721c8d4cfcd7e；禁止直接使用会漂移的main。"],
        ["结构", "12层，hidden=768，12 heads，head_dim=64，FFN=3072，vocab=50257，context=1024。"],
        ["源权重", "优先使用该revision的model.safetensors；原文件保留并记录SHA-256。"],
        ["推理设置", "model.eval()，dropout关闭，batch=1，do_sample=False，greedy，不使用temperature/top-k/top-p。"],
        ["Tokenizer", "同一revision的GPT-2 byte-level BPE；add_special_tokens=False；编码/解码只在Host。"],
        ["特殊Token", "BOS=50256，EOS=50256，PAD不存在；不得把EOS临时兼作PAD。"],
        ["长度规则", "prompt_len + generated_len <= 1024；禁止静默截断；空prompt拒绝。"],
        ["绑定权重", "B0 transformer.wte.weight与B13 LM Head必须由同一冻结张量派生并交叉哈希。"],
    ]
    S.append(mk_table(["项目", "冻结定义"], model_rows, [35 * mm, 128 * mm]))
    S.append(H2("3.2 15个逻辑节点"))
    nodes = [
        ["B0", "输入/Embedding", "TOKEN -> 词嵌入 + 位置嵌入 -> 768维ACTIVATION", "本期真实上板必达"],
        ["B1-B12", "公共Transformer Block的12个实例", "同一实现，装载不同层权重；每层维护本层KV-cache", "本期软件必达；完整硬件为目标/挑战"],
        ["B13", "Final LN + LM Head + top-1", "最终隐藏向量 -> 下一Token", "本期软件必达；硬件为挑战"],
        ["B14", "Host控制与日志", "发现、加载、RUN/RESET、停止、Token回环、首错", "本期由Windows Host实现"],
    ]
    S.append(mk_table(["节点", "角色", "功能", "本期形态"], nodes, [18 * mm, 38 * mm, 75 * mm, 32 * mm]))
    S.append(H2("3.3 当前硬件在环闭环"))
    flow = Table(
        [[
            P("Windows软件B14<br/><font size='7'>Host前端在外部，职责/身份分离</font>", "table_cell_center"),
            P("TOKEN ->", "table_cell_center"),
            P("真实AC820 B0<br/><font size='7'>DDR查表 + FP16相加</font>", "table_cell_center"),
            P("ACTIVATION ->", "table_cell_center"),
            P("虚拟B1-B12-B13<br/><font size='7'>完整GPT-2后续计算</font>", "table_cell_center"),
        ]],
        colWidths=[34 * mm, 21 * mm, 43 * mm, 27 * mm, 38 * mm],
    )
    flow.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), PALE_BLUE),
                ("BACKGROUND", (2, 0), (2, 0), PALE_GOLD),
                ("BACKGROUND", (4, 0), (4, 0), PALE_GREEN),
                ("BOX", (0, 0), (0, 0), 0.8, BLUE),
                ("BOX", (2, 0), (2, 0), 0.8, GOLD),
                ("BOX", (4, 0), (4, 0), 0.8, GREEN),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
            ]
        )
    )
    S.append(flow)
    S.append(Spacer(1, 4 * mm))
    S.append(P("真实B0发出的每个1,536 B激活必须继续进入虚拟B1-B13，最终Token回到虚拟B14。这样真实硬件不是孤立演示，而是完整推理闭环中的可替换节点。"))
    S.append(H2("3.4 token_pos和Prefill合同"))
    for item in [
        "B14发往B0的TOKEN，其token_pos是该Token实际写入模型/KV的位置，首位置为0。",
        "ACTIVATION继承当前处理位置p；Prompt与Decode连续编号，阶段切换不得清零。",
        "B13返回下一Token，其token_pos=p+1；B14可原样回送B0。",
        "Prefill期间丢弃前N-1个位置的预测，只采用最后一个Prompt位置产生的下一Token。",
        "有效输入位置为0..1023；B13对p=1023可报告下一位置1024，但B14必须停止，不得再发给B0。",
    ]:
        S.append(bullet(item))

    # 4
    S.append(H1("4. 开发环境、板级路线与P0冻结项"))
    S.append(H2("4.1 当前板卡基线"))
    board_rows = [
        ["开发板", "AC820，Zynq-7000版本"],
        ["FPGA/SoC", "XC7Z020CLG484-2"],
        ["DDR3", "F60C1A0004-M79W，两颗，每颗512MB，32位总线；标称总容量约1GB。"],
        ["兼容器件配置", "MT41K256M16 RE-125；实际控制器、频率和有效带宽必须由参考工程与上板报告确认。"],
        ["以太网", "PHY支持10/100/1000；本项目目标为1000BASE-T，具体PS/PL路径在G0冻结。"],
        ["调试", "JTAG、UART、ILA；任何网络路径之前必须先完成UART心跳和可恢复下载。"],
    ]
    S.append(mk_table(["项目", "定义"], board_rows, [35 * mm, 128 * mm]))
    S.append(H2("4.2 学生不得从零实现的底层"))
    S.append(P("DDR PHY/MIG、Zynq PS初始化、时钟PLL/MMCM、千兆PHY/MAC等底层必须基于厂商或教师批准的工程。学生负责wrapper、AXI/stream接口、缓存、协议FSM、错误处理、测量与集成。"))
    S.append(H2("4.3 G0必须冻结的八项"))
    p0_rows = [
        ["DDR路径", "确认DDR接PS还是PL；选定控制器/参考工程；记录容量、时钟、AXI端口、突发与对齐。"],
        ["DDR实测", "完成连续读写、边界、随机地址和至少30秒压力；报告持续带宽和错误数。"],
        ["以太网路径", "在PS GEM/lwIP、PL MAC/UDP或批准IP中选一条；确认许可证、PHY连接和1000M协商。"],
        ["计算数值", "确认FP16加法、FP32或替代累加、舍入树、FTZ、NaN/Inf、非线性近似与许可。"],
        ["工具", "确认Vitis/HLS版本、Vivado器件支持、并发许可证和共享构建机。"],
        ["协议", "冻结wire_schema.yaml、Python codec和llm15_common_pkg.sv；三者由同一schema生成。"],
        ["模型资产", "冻结model_lock.json、tensor_manifest.json、所有源文件和转换结果SHA-256。"],
        ["日历", "导师将W1-W24映射到实际日期，公布每周投入、板卡预约和Gate签署时间。"],
    ]
    S.append(mk_table(["冻结项", "G0证据"], p0_rows, [34 * mm, 129 * mm]))
    S.append(H2("4.4 降级路线"))
    fallback_rows = [
        ["W4前DDR未跑通", "Host发送两行Embedding；板上只做FP16向量加法。只能称B0算子样板，不能称完整B0。"],
        ["W4前Ethernet路线未确定", "硬件在环改用UART/USB/JTAG传输同一Header和payload；最终报告明确未完成物理UDP。"],
        ["浮点IP/许可证不可用", "冻结可综合的替代数值口径并建立位精确Golden；若无法完成，退回教学缩小配置。"],
        ["真实GPT-2 Block资源/时序不收敛", "保留真实B0和GEMV；完整Block只做缩小配置或仿真，不影响必达成绩。"],
        ["唯一板卡故障", "立即停止上板；保护日志和工程；所有组继续软件/仿真任务，硬件Gate顺延。"],
    ]
    S.append(mk_table(["触发条件", "允许的降级与表述边界"], fallback_rows, [48 * mm, 115 * mm]))

    # 5
    S.append(H1("5. 三组分工与依赖"))
    group_rows = [
        ["第1组：平台、协议与B14/Host", "AC820基础工程；DDR/传输封装；Header/CRC/分片/ACK/CSR/错误FSM；Host端B14控制、日志和故障注入。", "公共板壳、协议schema与codec、DDR/传输报告、B14控制程序、平台bitstream和HIL入口。"],
        ["第2组：Golden、算子与公共Block", "G_math/G_exec/G_bit；GEMV/LN/Softmax/GELU/残差/KV-cache；真实768×768 GEMV；B1-B12唯一Block实现。", "数值合同、向量与比较器、算子/Block RTL和Testbench、GEMV bitstream、资源/时序/误差报告。"],
        ["第3组：模型、B0与系统集成", "模型/Tokenizer/权重锁定；权重转换/manifest；虚拟B0-B13、软件B13、真实B0及1真板+14软件节点HIL。", "model_lock、tensor_manifest、B0 RTL/bitstream、虚拟集群、端到端脚本、逐Token证据和复现报告。"],
    ]
    S.append(mk_table(["小组", "主责", "必须交付"], group_rows, [39 * mm, 68 * mm, 56 * mm], small=True))
    S.append(H2("5.1 组间依赖"))
    deps = [
        ["第3组 -> 第2组", "冻结模型、转换规则、真实层权重和端到端测试向量。"],
        ["第2组 -> 第3组", "公共GEMV/数值模块和Block接口；B0/B13不得另写不兼容计算核。"],
        ["第1组 -> 第2/3组", "统一stream/DDR/CSR接口、行为级DDR模型和协议codec。"],
        ["第2/3组 -> 第1组", "最坏数据量、时序和错误需求，用于buffer与watchdog。"],
        ["三组共同", "G0前评审模型、数值、协议、状态机和目录；任何变更必须PR并由其他组复核。"],
    ]
    S.append(mk_table(["方向", "交付关系"], deps, [42 * mm, 121 * mm]))
    S.append(H2("5.2 两人小组内部规则"))
    for item in [
        "每个里程碑指定一名实现者和一名验证者，下一个里程碑交换角色。",
        "作者不得独自批准自己的PR；至少一名非作者复核，公共接口变更必须跨组复核。",
        "最终成绩保留个人差异，依据Issue、Commit、PR评审、日志和个人答辩。",
        "任何组不得等待真实DDR、UDP或计算核；必须使用行为模型、文件队列或虚拟节点继续推进。",
    ]:
        S.append(bullet(item))

    # 6
    S.append(H1("6. 公共协议V1.0"))
    S.append(H2("6.1 40字节Header"))
    header_rows = [
        ["0x00", "magic", "u32", "0x4C313550，ASCII L15P"],
        ["0x04", "header_bytes", "u16", "40"],
        ["0x06", "protocol_major/minor", "u8 + u8", "1.0"],
        ["0x08", "msg_type / flags", "u8 + u8", "消息类型与标志"],
        ["0x0A", "logical_src / logical_dst", "u8 + u8", "B0-B14=0..14，Host=0xFE，广播=0xFF"],
        ["0x0C", "session_id", "u32", "非零；新会话由软件B14产生"],
        ["0x10", "token_pos", "u16", "0..1023；0xFFFF表示不适用"],
        ["0x12", "layer_id / format", "u8 + u8", "边界层号与载荷格式"],
        ["0x14", "sequence", "u32", "按session/src/dst/msg_type单调递增"],
        ["0x18", "segment_index / count", "u16 + u16", "分片编号与总数"],
        ["0x1C", "payload_bytes / element_count", "u16 + u16", "本片字节与完整张量元素数"],
        ["0x20", "reserved", "u32", "固定为0"],
        ["0x24", "crc32", "u32", "CRC字段置0后覆盖Header和本片payload"],
    ]
    S.append(mk_table(["偏移", "字段", "类型", "定义"], header_rows, [18 * mm, 43 * mm, 30 * mm, 72 * mm], small=True, center_cols=[0, 2]))
    S.append(P("所有多字节整数与线上FP16元素使用network byte order。flags：bit0 ACK_REQUIRED、bit1 RESPONSE、bit2 ERROR、bit3 LAST，其余为0。format：0=NONE，1=IEEE_FP16，2=U32，3=STRUCT。"))
    S.append(H2("6.2 消息类型"))
    op_rows = [
        ["0x01-0x06", "DISCOVER / CONFIG / LOAD / RESET_SESSION / RUN / STOP", "控制面"],
        ["0x10", "TOKEN", "Token ID、位置、score/EOS等"],
        ["0x11", "ACTIVATION", "768个FP16元素"],
        ["0x12-0x14", "ACTIVATION_ACK / TOKEN_ACK / CONTROL_ACK", "提交确认"],
        ["0x20-0x22", "STATUS / ERROR / LOG", "状态、首错与日志"],
    ]
    S.append(mk_table(["Opcode", "消息", "用途"], op_rows, [26 * mm, 78 * mm, 59 * mm], center_cols=[0]))
    S.append(H2("6.3 分片、CRC与layer不变量"))
    for item in [
        "ACTIVATION固定为768×FP16=1,536 B，拆成segment 0=1,024 B和segment 1=512 B；两片共享sequence。",
        "CRC-32/ISO-HDLC：reflected poly=0xEDB88320，init/xorout=0xFFFFFFFF。",
        "B0输出layer=0；Bn接收n-1、输出n；B13只接收12；TOKEN和控制消息layer=0xFF。",
        "只有Header、session、token、layer、sequence、分片和CRC全部通过并原子提交后才发ACK。",
    ]:
        S.append(bullet(item))
    S.append(H2("6.4 ACK、重试与会话"))
    for item in [
        "CONTROL_ACK固定回显acked_msg_type、result_code和original_sequence。",
        "控制命令超时可重试2次，总发送最多3次；同session/src/msg_type/sequence且payload相同只重发缓存ACK，不重复执行。",
        "TOKEN和ACTIVATION不自动重发；CRC、缺片、乱序、ACK超时等均fail-stop：锁存首错、STOP、导出证据、显式RESET_SESSION。",
        "session_id为非零u32；旧session包不得写DDR/KV。sequence在同一会话内不允许回绕。",
        "新session清KV有效长度、分片缓存、重复包缓存和首错；模型权重保持。",
    ]:
        S.append(bullet(item))
    S.append(H2("6.5 网络默认值"))
    network_rows = [
        ["实验网段", "10.15.0.0/24，无网关；G0检查与实验室网络是否冲突后冻结。"],
        ["Host", "10.15.0.1"],
        ["未来B0-B14", "10.15.0.10到10.15.0.24；当前单板可使用10.15.0.200并由配置选择逻辑角色。"],
        ["UDP端口", "control=41000；data=41001。STATUS/ERROR/LOG走control；TOKEN/ACTIVATION及ACK走data。"],
        ["速率", "目标协商1000BASE-T；10/100只表示PHY兼容，不算系统目标通过。"],
        ["暂定超时", "仿真/Host暂用500 ms；LOAD完成由STATUS报告；最终watchdog按单板实测冻结。"],
    ]
    S.append(mk_table(["项目", "默认值"], network_rows, [35 * mm, 128 * mm]))

    # 7
    S.append(H1("7. 数值与Golden合同"))
    golden_rows = [
        ["G_math", "PyTorch FP32数学Golden", "原始FP32权重，eval，greedy；输出算子、层、logits和Token探针。"],
        ["G_exec", "FPGA执行口径Golden", "权重/架构边界激活为IEEE FP16；默认FP32归约；算子边界量化FP16；LN epsilon=1e-5，GELU=gelu_new。"],
        ["G_bit", "RTL位精确Golden", "与最终lane、归约树、LUT/多项式、FTZ和舍入完全一致；序列化输出与RTL要求bit-exact。"],
    ]
    S.append(mk_table(["层级", "定位", "要求"], golden_rows, [20 * mm, 43 * mm, 100 * mm]))
    S.append(H2("7.1 固定数值规则"))
    for item in [
        "权重和架构级激活为IEEE binary16；舍入缺省RNE。",
        "LayerNorm epsilon=1e-5；Softmax先减最大值；Attention缩放为1/sqrt(64)；因果mask固定。",
        "GELU采用0.5x[1+tanh(sqrt(2/pi)(x+0.044715x^3))]。",
        "相等logit时选择较小token_id；B13相对G_bit的top-1必须100%。",
        "任何架构边界出现NaN/Inf均锁存NUMERIC并停止会话。",
        "subnormal、overflow和FP32替代累加必须由所选IP/RTL实测后在G0冻结，不允许各组自行决定。",
    ]:
        S.append(bullet(item))
    S.append(H2("7.2 容差冻结方法"))
    S.append(P("协议、打包、地址、CRC、G_bit序列化输出必须bit-exact。G_exec/G_bit相对G_math报告max_abs、max_rel、NRMSE、余弦相似度、logit margin和top-1。最终数值阈值在W4基于固定case标定并由导师签署，签署后不得因端到端失败而临时放宽。"))
    S.append(H2("7.3 权重manifest必填字段"))
    manifest_rows = [
        ["身份", "model ID、revision、源文件SHA-256、tensor_name"],
        ["数学", "原shape/dtype、Q/K/V拼接、Conv1D方向、转置规则、目标shape"],
        ["物理", "board/role、DDR offset、length、alignment、byte order"],
        ["完整性", "每张量SHA-256、传输CRC32、B0-B13 tied-weight交叉证明"],
        ["验证", "golden_case_id、转换脚本版本、生成日期"],
    ]
    S.append(mk_table(["类别", "字段"], manifest_rows, [34 * mm, 129 * mm]))

    # 8
    S.append(H1("8. 各组详细任务书"))
    S.append(
        callout(
            "每个工作包的统一完成定义",
            "必须同时具备：Issue与责任人、冻结输入、实现代码、自动判定测试、机器可读结果、原始日志、README和非作者复现。"
            "只有波形截图、口头演示或手工观察，不算完成。",
            "blue",
        )
    )

    # Group 1
    S.append(H2("8.1 第1组：板级平台、公共协议与B14/Host"))
    S.append(
        callout(
            "本组使命",
            "建立其他两组可以直接调用的AC820工程底座、存储与传输封装、唯一线上协议以及Host端B14控制器。"
            "本期B14固定为Windows Host软件；B14 RTL仅可在全部必达项通过后作为挑战任务。",
            "green",
        )
    )
    S.append(H3("8.1.1 工作包与周次"))
    group1_wp = [
        ["G1-WP0", "W1-W2", "板卡基线：核对原理图/约束；建立可脚本重建的AC820最小工程；实现LED、UART心跳、JTAG/ILA和复位原因输出。", "全新检出可构建；连续下载10次、复位20次；UART记录commit、bitstream hash、时钟和复位原因。"],
        ["G1-WP1", "W2-W4", "协议源文件：冻结wire_schema.yaml；实现Python codec、CRC-32/ISO-HDLC、标准包；由schema生成或校验llm15_common_pkg.sv。", "1,000个随机合法包pack-unpack；123456789 CRC=0xCBF43926；magic/长度/版本/CRC错误均被拒绝；Python与SV字节完全一致。"],
        ["G1-WP2", "W3-W8", "DDR路径：确认PS或PL控制路径；实现统一请求/返回wrapper、行为模型、地址保护、BIST和读写微基准。", "覆盖1 KiB/1 MiB/64 MiB、边界和随机地址；越界不访问存储；报告实际位宽、频率、burst和持续MiB/s。"],
        ["G1-WP3", "W5-W10", "传输适配：先完成UART字节流HIL，再实现批准的PS GEM或PL MAC/UDP路径；两种传输复用同一Header/payload。", "UART回环1,000帧；UDP目标为10,000包无内容错误；记录实际链路速率、包长、丢包和Windows防火墙设置。"],
        ["G1-WP4", "W7-W14", "公共节点外壳：Header解析、两片ACTIVATION原子重组、ACK缓存、session/sequence/layer检查、CSR、FIRST_ERROR和RESET/STOP状态。", "缺片前不提交；重复控制命令不重复执行；旧session/错layer/错token_pos不写DDR；首错在显式清除前不被覆盖。"],
        ["G1-WP5", "W9-W16", "B14/Host：实现manifest加载、DISCOVER/CONFIG/LOAD/RUN/STOP、Prefill/Decode、屏障、EOS、长度限制、JSONL日志和故障注入。", "三Token Prefill只采用最后位置预测；未收齐ACK不发TOKEN；p=1023后停止；任一ERROR后停止发新Token并保留首错。"],
        ["G1-WP6", "W13-W24", "硬件在环与发布：接入真实B0；完成冷启动、超时、坏包和恢复测试；输出统一构建脚本、bitstream、平台报告和复现说明。", "真实B0 + 软件B1-B13（13个）+ 软件B14（1个）连续32 Token；3次冷启动一致；1,000帧无死锁。"],
    ]
    S.append(mk_table(["编号", "周次", "必须完成的实现", "验收证据"], group1_wp, [18 * mm, 18 * mm, 69 * mm, 58 * mm], small=True, center_cols=[0, 1]))
    S.append(H3("8.1.2 本组必须建立的文件"))
    group1_files = [
        ["vivado/ac820_base/；constraints/ac820.xdc；scripts/build_ac820.tcl", "可重复构建的板级工程、约束和非交互构建入口。"],
        ["spec/wire_schema.yaml；rtl/common/llm15_common_pkg.sv", "唯一协议定义和SystemVerilog常量/类型；禁止其他组复制维护。"],
        ["rtl/common/{node_shell,csr_bank,first_error,session_guard}.sv", "角色无关的公共外壳、CSR、首错和会话保护。"],
        ["rtl/platform/ddr/ddr_port.sv；tb/models/ddr_model.sv", "屏蔽PS/PL差异的DDR接口与可替代行为模型。"],
        ["rtl/protocol/{header_crc,fragment_rx,ack_cache,endpoint}.sv", "线上包解析、CRC、分片原子提交、ACK与错误处理。"],
        ["host/protocol/codec.py；host/transport/{uart,udp}.py", "与RTL共用测试向量的协议编解码和可替换传输层。"],
        ["host/b14/{controller,cli,fault_injector,log_decoder}.py", "Host端B14参考实现、非交互命令、故障注入与结构化日志。"],
        ["reports/platform/；results/protocol/", "DDR/网络实测、资源时序、协议回归JSON和原始日志。"],
    ]
    S.append(mk_table(["路径/模块", "具体责任"], group1_files, [76 * mm, 87 * mm], small=True))
    S.append(H3("8.1.3 固定验收用例"))
    group1_cases = [
        ["G1-BRD-001", "连续下载10次、复位20次", "每次均进入IDLE；UART build信息完整。"],
        ["G1-DDR-001", "地址/全0/全1/walking-one/固定seed", "读回一致；越界产生DDR_RANGE且不访问。"],
        ["G1-PKT-001", "两片1024 B + 512 B激活", "仅收齐且CRC正确后提交768个FP16元素并ACK。"],
        ["G1-PKT-F01", "坏CRC、缺片、重复、乱序、metadata冲突", "正式buffer不改变，首错与原始报文字节可追溯。"],
        ["G1-SES-F01", "旧session、sequence重复/回退、错layer", "按合同拒绝或幂等响应，不重复执行。"],
        ["G1-B14-001", "3个prompt Token + 2个decode Token", "token_pos连续；仅末个Prefill预测进入Decode。"],
        ["G1-B14-F01", "ACK丢失、节点ERROR、p=1023", "按重试合同或fail-stop执行；不得发送p=1024。"],
        ["G1-REPRO-001", "另一组从干净检出运行", "可构建、下载并获得同一case_id结果。"],
    ]
    S.append(mk_table(["case_id", "输入/动作", "通过条件"], group1_cases, [31 * mm, 58 * mm, 74 * mm], small=True))
    S.append(H3("8.1.4 两人分工、组间接口与降级"))
    for item in [
        "成员1A主责板级、DDR和RTL外壳；成员1B主责协议codec、B14/Host和自动测试。每4周交换一次主验证角色；两人都必须完成一次构建、一次上板、一个RTL PR和一个Python测试PR。",
        "向第2组交付ready/valid计算流、DDR行为模型、启动/状态/错误接口；向第3组交付wire schema、Python codec、Host传输API、权重加载通道和HIL运行入口。",
        "第2/3组向本组提供元素顺序、实际数据量、DDR访问模式、最大延迟和错误条件；任何breaking change必须同时更新schema、SV package、Python codec和golden packet。",
        "本组不负责Transformer数学、Tokenizer或权重方向；不得从零实现DDR PHY或Ethernet PHY/MAC。DDR未通时交付同接口行为模型；Ethernet未通时用UART/JTAG保持HIL，但必须标注未完成物理UDP。",
    ]:
        S.append(bullet(item))

    S.append(PageBreak())

    # Group 2
    S.append(H2("8.2 第2组：数值Golden、公共算子与Transformer Block"))
    S.append(
        callout(
            "本组使命",
            "建立全项目唯一的数值判定依据，完成可综合的真实768×768 GEMV和基础算子；在此基础上实现B1-B12共用的一份Block。"
            "完整Block为目标任务，长上下文和多层上板为挑战任务。",
            "green",
        )
    )
    S.append(H3("8.2.1 工作包与周次"))
    group2_wp = [
        ["G2-WP0", "W1-W4", "画出单层数据流与尺寸预算；建立G_math、G_exec和G_bit框架；冻结dtype、布局、矩阵方向、归约顺序、近似、异常行为和比较指标。", "numeric_contract.md/json可由测试读取；同一case重复运行一致；与官方FP32参考交叉核对；三组签署后才进入RTL冻结。"],
        ["G2-WP1", "W5-W6", "建立向量格式、生成器、tensor比较器和一键回归；meta记录case_id、shape、dtype、layout、seed、revision及输入/权重/期望hash。", "删除向量后可重建；篡改一个输出后回归必失败；同时输出人读报告和JSON，不得只比较手选元素。"],
        ["G2-WP2", "W7-W10", "实现/封装FP16运算、残差、reduce_sum/max、LayerNorm、GELU和Softmax；统一ready/valid/last与背压规则。", "覆盖常量、随机、极值和平移不变性；Softmax长度1/2/32/128且和接近1；背压时无丢失/重复；每算子对G_bit自动判定。"],
        ["G2-WP3", "W10-W14", "设计参数化GEMV分块、并行lane、累加树和DDR访问；实现layer0 attn.c_proj的完整768输入×768输出。", "ZERO/IDENTITY/ONEHOT/CONST/至少16个真实权重随机case，共不少于20组；可综合、时序可解释、资源不超XC7Z020。"],
        ["G2-WP4", "W13-W17", "复用GEMV完成QKV、Attention Score/O投影和FFN调度；实现KV-cache地址、token_pos和layer_id控制。", "Attention与FFN可分开比较；覆盖p=0/1/31/32/127/128；地址不硬编码板号；DDR未就绪时使用第1组行为模型。"],
        ["G2-WP5", "W17-W20", "集成两次LayerNorm/残差、Attention、FFN和控制FSM；形成唯一transformer_block.sv，以layer_id、权重和KV基址区分12层。", "代码库只有一份Block；同一构建至少仿真layer_id=0/5/11；其余层manifest检查；输出完整768维激活。"],
        ["G2-WP6", "W21-W24", "跨组联调、边界/NaN/Inf/复位/背压测试、资源时序优化和交叉复现；冻结Golden、RTL、向量与manifest版本映射。", "第1组可只凭接口启动模块；第3组可调用逐层Golden；非本组成员完成回归；每项结论可追溯到JSON、日志或工具报告。"],
    ]
    S.append(mk_table(["编号", "周次", "必须完成的实现", "验收证据"], group2_wp, [18 * mm, 18 * mm, 69 * mm, 58 * mm], small=True, center_cols=[0, 1]))
    S.append(H3("8.2.2 本组必须建立的文件"))
    group2_files = [
        ["spec/{numeric_contract.md,numeric_contract.json,tensor_layout.md}", "数值口径的唯一权威；包括FP16边界、累加、FTZ/NaN/Inf、近似和逐算子阈值。"],
        ["python/golden/{g_math,g_exec,g_bit,operators,block}.py", "数学、执行口径和RTL位精确参考；提供run_block(layer_id, token_pos, activation, kv_state)。"],
        ["tools/{gen_group2_vectors,compare_tensor,report_numeric_error}.py", "向量重建、逐元素比较、max_abs/max_rel/NRMSE/cosine与机器可读报告。"],
        ["rtl/compute/{fp16_wrap,vec_add,reduce,gemv_core,layernorm,softmax,gelu}.sv", "经批准IP/HLS的薄封装及学生完成的调度、握手、数据通路和异常处理。"],
        ["rtl/block/{attention,ffn,kv_cache_ctrl,block_ctrl,transformer_block}.sv", "B1-B12唯一公共实现；禁止b1_block至b12_block复制文件。"],
        ["tb/compute/；tb/block/；vectors/group2/<case_id>/", "每个模块的自检Testbench、输入/权重/expected/meta和固定seed。"],
        ["config/layers/layer_00.json ... layer_11.json", "层权重、基址、KV区域和hash；层差异只能以数据配置表达。"],
        ["reports/group2/{numeric,simulation,synthesis,integration}/", "误差、回归、周期、DDR字节、LUT/FF/DSP/BRAM、时序和已知限制。"],
    ]
    S.append(mk_table(["路径/模块", "具体责任"], group2_files, [78 * mm, 85 * mm], small=True))
    S.append(H3("8.2.3 固定验收用例"))
    group2_cases = [
        ["G2-NUM-001", "同一输入分别运行G_math/G_exec/G_bit", "版本、量化边界和误差指标完整；G_bit序列化结果可供RTL bit-exact比较。"],
        ["G2-OP-LN", "常量/随机/平移/缩放768维向量", "无非预期NaN；逐元素与G_bit一致或满足冻结阈值。"],
        ["G2-OP-SM", "长度1/2/32/128，等值及大正负输入", "先减max；输出和满足阈值；背压时数据顺序不变。"],
        ["G2-GEMV-001", "768×768 ZERO/IDENTITY/ONEHOT", "完整768输出；不得用64×64替代；周期和DDR请求可重复。"],
        ["G2-GEMV-020", "layer0 attn.c_proj真实权重不少于20组", "均通过冻结阈值；给出资源、时序、周期和DDR字节。"],
        ["G2-BLOCK-001", "同一RTL运行layer_id=0/5/11", "构建hash相同，仅配置/权重不同；完整768维输出可比较。"],
        ["G2-BLOCK-F01", "少/多元素、非法layer、NaN/Inf、运行中复位", "安全停机，错误可定位；不得产生伪done或残留下游输出。"],
        ["G2-REPRO-001", "另一组重建向量并运行回归", "结果与冻结报告一致，所用Golden/RTL/manifest hash可追溯。"],
    ]
    S.append(mk_table(["case_id", "输入/动作", "通过条件"], group2_cases, [31 * mm, 58 * mm, 74 * mm], small=True))
    S.append(H3("8.2.4 两人分工、组间接口与降级"))
    for item in [
        "成员2A先主责数值合同、Golden、向量和比较器；成员2B先主责RTL、Testbench、综合与时序。每4周交换主责。两人均须独立完成至少一个RTL模块、一个Python测试和一次综合报告。",
        "从第3组接收model_lock、tensor_manifest、真实层权重、固定prompt和层级探针；向第3组交付公共算子/Block Golden、测试向量、误差报告和Block调用接口。",
        "从第1组接收ready/valid流、DDR wrapper/行为模型、CSR启动和错误接口；向第1组交付数据量、访问模式、最大延迟、busy/done/error语义和平台自检向量。",
        "本组不解析UDP、不维护Tokenizer、不改变token_pos。完整Block未完成时，真实768×768 GEMV、基础算子与缩小Block仍必须交付，但不得宣称完整B1；浮点资源不足时可换批准IP/HLS或降低并行度，不得缩小768数学维度冒充完成。",
    ]:
        S.append(bullet(item))

    S.append(PageBreak())

    # Group 3
    S.append(H2("8.3 第3组：模型资产、真实B0与系统集成"))
    S.append(
        callout(
            "本组使命",
            "冻结唯一模型资产和权重流水线，实现虚拟B0、公共虚拟Block（B1-B12）及软件B13，完成15逻辑节点闭环；再用真实AC820 B0替换虚拟B0。"
            "B14控制器由第1组提供，实体15板不属于本期结论。",
            "green",
        )
    )
    S.append(H3("8.3.1 工作包与周次"))
    group3_wp = [
        ["G3-WP0", "W1-W4", "下载/复制冻结revision的模型和Tokenizer；记录配置、特殊Token、生成参数和源文件SHA-256；枚举tensor并证明B0 wte与B13 LM Head绑定。", "两台电脑编码结果及hash一致；修改任一源文件后校验失败；不存在main/latest、未知PAD或未说明字节序。"],
        ["G3-WP1", "W3-W6", "实现FP16导出、Conv1D方向/QKV拼接检查、逐tensor/逐角色manifest、地址/对齐/长度和交叉hash；大型权重放制品存储。", "删除导出物后可重建；每个offset/length可回读；缺失、损坏、错绑定均阻止LOAD/RUN。"],
        ["G3-WP2", "W5-W10", "实现virtual_b0、唯一virtual_block、virtual_b13和cluster_runner；接入第1组B14 API与同一字节codec；完成Prefill/Decode和JSONL日志。", "B1-B12只实例化一份Block类；固定prompt 3次生成32 Token序列一致；每条日志含session/token/layer/sequence/case_id。"],
        ["G3-WP3", "W7-W12", "实现软件B13 Final LN、tied LM Head分块扫描、greedy top-1、tie-break、EOS和上下文限制；生成B0/B13/逐层测试向量。", "B13固定隐藏向量至少100组top-1对G_bit为100%；输出top-10与logit margin；p=1023预测后不得回送p=1024。"],
        ["G3-WP4", "W8-W14", "实现B0 role：token/token_pos检查、wte/wpe地址生成、两行DDR读取、768元素FP16相加、ACTIVATION输出和错误保护；接入第1组shell。", "软件/RTL至少100组B0；覆盖ID 0/50256/非法50257及位置0/1/31/32/127/128/1023/非法1024；错误时不访问DDR。"],
        ["G3-WP5", "W13-W20", "加载完整Embedding权重并记录hash；以真实B0替换virtual_b0；逐Token保存板输出与Golden；执行故障、冷启动、边界和稳定性测试。", "真实B0+virtual B1-B13+Host B14连续32 Token；3个session可RESET/重启；目标为128 Token和1,000次HIL交互。"],
        ["G3-WP6", "W21-W24", "冻结模型/权重/bitstream/结果版本；编写从模型准备到虚拟运行和HIL的一键说明；交叉复现并审查所有成果表述。", "非作者完成虚拟128 Token、真实B0 HIL 32 Token、hash核验与日志定位；报告明确区分软件、HIL、单板板测和未来多板。"],
    ]
    S.append(mk_table(["编号", "周次", "必须完成的实现", "验收证据"], group3_wp, [18 * mm, 18 * mm, 69 * mm, 58 * mm], small=True, center_cols=[0, 1]))
    S.append(H3("8.3.2 本组必须建立的文件"))
    group3_files = [
        ["model/{model_lock.json,tokenizer_lock.json,tensor_manifest.json}", "模型、Tokenizer、生成参数、全部源/导出文件hash、tensor布局和tied-weight证明。"],
        ["scripts/{download_model,convert_weights,verify_manifest}.py", "离线可复现的下载/复制、FP16转换、地址分配、完整性和绑定校验。"],
        ["sim/nodes/{b0,block,b13}.py；sim/cluster.py", "虚拟B0-B13；B1-B12共享同一个block.py，仅加载不同层数据。"],
        ["sim/fault_injector.py；sim/log_schema.json", "CRC/缺片/乱序/旧session/错层/错位置等可重复故障与统一JSONL日志。"],
        ["rtl/roles/b0/{b0_role,b0_fsm,embedding_addr_gen}.sv", "B0控制、DDR地址、范围检查和对第2组公共FP16向量加法模块的实例化。"],
        ["host/{load_b0_weights,run_virtual_cluster,run_hybrid_cluster}.py", "权重加载、纯软件15节点和1真B0+14软件节点HIL入口。"],
        ["tests/{model,b0,b13,virtual_cluster,hil}/", "模型锁、manifest、100组B0、100组B13、32/128 Token和HIL回归。"],
        ["reports/group3/；results/end_to_end/", "逐Token数值证据、原始报文、资源时序、稳定性、已知限制和复现结果。"],
    ]
    S.append(mk_table(["路径/模块", "具体责任"], group3_files, [78 * mm, 85 * mm], small=True))
    S.append(H3("8.3.3 固定验收用例"))
    group3_cases = [
        ["G3-MODEL-001", "两台电脑加载冻结快照", "revision、文件SHA-256、Token ID和decode结果一致。"],
        ["G3-MODEL-F01", "修改一个权重字节或破坏tied weight", "manifest校验失败并阻止LOAD/RUN。"],
        ["G3-B0-001", "不少于100组合法Token/位置", "软件、RTL、板测均按冻结数值合同通过。"],
        ["G3-B0-F01", "token_id=50257、pos=1024、未加载或hash错", "拒绝且不产生DDR读取或ACTIVATION。"],
        ["G3-B13-001", "100组固定768维隐藏向量", "top-1对G_bit为100%；tie选小token_id；保留top-10和margin。"],
        ["G3-V15-001", "固定prompt，虚拟集群32/128 Token", "三次Token序列一致；128 Token无非预期协议错误。"],
        ["G3-V15-F01", "CRC、缺/重/乱序片、旧session、错层", "对应首错锁存，下游无有效输出，RESET后新session可运行。"],
        ["G3-HIL-001", "真实B0 + 软件B1-B13 + 软件B14，32 Token", "每个B0输出均有Golden、报文和bitstream/权重hash证据。"],
        ["G3-REPRO-001", "非作者干净环境复现", "完成虚拟128 Token和真实B0 HIL 32 Token，结果与发布记录一致。"],
    ]
    S.append(mk_table(["case_id", "输入/动作", "通过条件"], group3_cases, [31 * mm, 58 * mm, 74 * mm], small=True))
    S.append(H3("8.3.4 两人分工、组间接口与降级"))
    for item in [
        "成员3A先主责模型锁、Tokenizer、manifest、软件B13和数值分析；成员3B先主责虚拟集群、B0 RTL、权重加载和HIL。每4周交换主验证角色；两人均须独立完成一次模型核验和一次AC820运行。",
        "向第2组交付真实层权重、tensor布局、固定prompt及B0/Block/B13探针；从第2组接收公共Golden、算子/Block接口、G_bit向量和数值合同版本。",
        "向第1组交付B0端口、权重地址需求、最大数据量、HIL case和错误条件；从第1组接收协议codec、DDR/传输wrapper、B14 API、bitstream构建入口和平台证据。",
        "本组不自研DDR PHY、不复制公共GEMV、不实现FPGA B14、不声称15板实测。Ethernet未通可用UART/JTAG做HIL；DDR未通可由Host送入两行Embedding，只能称B0计算核样板，不能称完整B0。",
    ]:
        S.append(bullet(item))

    # 9
    S.append(H1("9. 24周路线与Gate"))
    gate_rows = [
        ["P0", "W1-W4", "工具、Git、板卡自检、模型/协议/数值冻结、DDR/通信选路", "G0：6人可运行基础测试；UART心跳；Python/SV协议字节一致；model_lock、wire_schema、numeric_contract通过导师签署。"],
        ["P1", "W5-W8", "虚拟最小链、DDR测试、协议回环、B0仿真、GEMV软件模型", "G1：虚拟B0-B1-B2单Token；DDR边界；1,000帧协议回环；B0/GEMV仿真。"],
        ["P2", "W9-W12", "完整虚拟15节点、物理B0、GEMV综合", "G2：虚拟集群32 token；B0至少100组Golden；GEMV综合、资源和时序报告。"],
        ["P3", "W13-W16", "真实B0 + 软件B1-B13 + 软件B14、物理故障测试、GEMV板测", "G3：混合集群32 token；每Token保存B0数值证据；CRC、旧session、未加载、越界正确停机。"],
        ["P4", "W17-W20", "稳定性、上下文边界、冷启动、资源/延迟；决定是否尝试完整Block", "G4：虚拟128 token；真实B0位置1023通过且拒绝1024；三次冷启动一致；1,000帧无死锁。"],
        ["P5", "W21-W24", "交叉复现、修复、交付冻结、演示和个人答辩", "G5：非作者组从干净仓库完成构建/上板/固定用例；哈希、日志、bitstream、结果和偏离说明完整。"],
    ]
    S.append(mk_table(["阶段", "周次", "主要工作", "Gate通过条件"], gate_rows, [16 * mm, 19 * mm, 53 * mm, 75 * mm], small=True, center_cols=[0, 1]))
    S.append(Spacer(1, 4 * mm))
    S.append(
        callout(
            "挑战任务开启条件",
            "完整B1、B13硬件、单板全模型或真实多板工作只能在W16后且全部必达项已通过时开启。挑战任务失败不得拖累主线，也不能用来替代协议、Golden和复现证据。",
            "gold",
        )
    )

    # 10
    S.append(H1("10. 验证矩阵"))
    S.append(H2("10.1 固定正常用例"))
    normal_rows = [
        ["SMOKE_001", "Prompt='Hello'，1个生成Token", "全链基本通路"],
        ["GEN_032", "Prompt='The future of artificial intelligence is'，greedy生成32 Token", "必达稳定性"],
        ["GEN_128", "同一Prompt，greedy生成128 Token", "虚拟集群目标Gate"],
        ["CTX_BOUND", "合成Token序列覆盖0/1/31/32/127/128/1023与1024拒绝", "KV/地址边界"],
        ["B0_100", "至少100组Token ID与位置组合", "真实B0数值与协议"],
        ["GEMV_020", "layer0 attn.c_proj真实权重，至少20组输入", "真实GEMV误差与资源"],
    ]
    S.append(mk_table(["case_id", "输入", "目的"], normal_rows, [28 * mm, 91 * mm, 44 * mm]))
    S.append(H2("10.2 B0边界"))
    b0_rows = [
        ["Token ID", "0、1、50256有效；50257非法"],
        ["token_pos", "0、1、31、32、127、128、1023有效；1024非法"],
        ["权重", "未加载、hash不符、DDR地址越界必须拒绝RUN或锁存错误"],
        ["输出", "768个FP16元素；1,024+512 B两片；element_count=768"],
    ]
    S.append(mk_table(["对象", "测试"], b0_rows, [35 * mm, 128 * mm]))
    S.append(H2("10.3 必做故障注入"))
    fault_rows = [
        ["身份/版本", "坏magic、坏version、错src/dst、错layer、错format"],
        ["分片/CRC", "坏CRC、缺片、重复片、乱序片、错误segment_count"],
        ["会话/序号", "旧session、重复sequence、回退/跳号token_pos、ACK丢失/超时"],
        ["模型/存储", "模型hash不一致、WEIGHT_NOT_READY、DDR越界"],
        ["数值", "NaN/Inf、非法Token、context越界"],
        ["恢复", "运行中STOP、RESET_SESSION、冷启动、旧包回流"],
    ]
    S.append(mk_table(["类别", "注入场景"], fault_rows, [35 * mm, 128 * mm]))
    S.append(P("每个故障用例必须记录：注入位置、预期error_e、FIRST_ERROR、是否ACK、buffer/KV是否改变、下游是否有输出、RESET后清除项。截图不能替代机器可读日志。"))

    # 11
    S.append(H1("11. Git仓库与协作规则"))
    S.append(H2("11.1 目录骨架"))
    code = """LLM-FPGA/
  docs/              # HLD、任务书、偏离说明
  spec/              # model_lock、wire_schema、numeric_contract、manifest
  rtl/common/        # 公共package、CRC、CSR、stream/DDR接口
  rtl/b0/            # Embedding角色
  rtl/block/         # 唯一Transformer Block实现
  rtl/b13/           # 可选硬件输出角色
  sim/               # RTL Testbench与行为模型
  golden/            # G_math、G_exec、G_bit
  host/              # B14、虚拟节点、codec、硬件在环工具
  weights/manifests/ # 只存manifest与下载说明，不存大权重
  build/ac820/       # 工程脚本、约束、工具锁定文件
  tests/             # case与故障注入
  results/           # 机器可读摘要；大文件放Release并记录hash
"""
    code_tbl = Table([[P(code.replace("\n", "<br/>"), "code")]], colWidths=[163 * mm])
    code_tbl.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE_GRAY), ("BOX", (0, 0), (-1, -1), 0.5, GRID), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    S.append(code_tbl)
    S.append(H2("11.2 分支与评审"))
    for item in [
        "main：只存导师签署的Gate版本；develop：唯一共享集成分支。",
        "每项任务先建Issue，再建短期分支：feat/g1-*、feat/g2-*、feat/g3-*。不使用六条长期个人develop分支。",
        "禁止直接推送main/develop；PR至少一名非作者评审，公共接口变更必须跨组评审。",
        "PR必须列出测试命令、结果、影响范围、接口变化和回退方法。",
        "每个Gate从develop合入main并创建G0-G5标签。禁止对共享分支强制推送。",
        "大型权重、bitstream和完整波形放GitHub Release或外部存储，仓库保存来源、SHA-256和获取方法。",
    ]:
        S.append(bullet(item))
    S.append(H2("11.3 自动测试"))
    S.append(P("W4前建立最小CI：Python格式/单元测试、model_lock/schema校验、golden packet、Verilog lint与可用的开源仿真。Vivado实现可在实验室Windows机器手动运行，但必须上传命令、工具版本、关键报告和哈希。"))

    # 12
    S.append(H1("12. 统一交付物"))
    deliver_rows = [
        ["规范", "model_lock.json、tensor_manifest.json、wire_schema.yaml、numeric_contract、FSM/时序表、IP/端口表"],
        ["源码", "Verilog、Python、必要的C/HLS辅助代码、Testbench、构建脚本和约束"],
        ["二进制", "bitstream与SHA-256；大型权重和数据的下载位置及hash"],
        ["验证", "固定case、故障注入、机器可读JSON/CSV、原始日志、抓包、误差报告"],
        ["实现", "综合/实现报告、时序、LUT/FF/DSP/BRAM、DDR带宽、周期和温度/功耗（若可测）"],
        ["复现", "README、环境锁定、从空目录到固定用例的命令、已知限制和偏离说明"],
    ]
    S.append(mk_table(["类别", "必须包含"], deliver_rows, [35 * mm, 128 * mm]))
    S.append(P("Gate通过意味着：必测用例100%执行，结果满足冻结合同，有原始日志，并且非作者能够复现。仅提交演示视频、波形截图或最终文本均不算通过。"))

    # 13
    S.append(H1("13. 评分办法"))
    score_rows = [
        ["功能正确性", "30%", "必达模块、端到端闭环、边界行为和Gate完成度"],
        ["验证与可复现性", "25%", "三层Golden、自动测试、原始日志、干净环境复现"],
        ["协议与异常处理", "15%", "Header/CRC/ACK/session/layer、首错和故障注入"],
        ["工程质量与文档", "15%", "结构、可读性、构建脚本、报告、manifest和偏离说明"],
        ["团队协作与汇报", "10%", "Issue/PR/评审、个人贡献、问题定位和答辩"],
        ["性能与资源测量", "5%", "如实报告周期、带宽、资源和时序；不要求特定token/s"],
    ]
    S.append(mk_table(["项目", "权重", "评价重点"], score_rows, [44 * mm, 22 * mm, 97 * mm], center_cols=[1]))
    S.append(H2("13.1 分级上限"))
    level_rows = [
        ["未完成必达", "低于60分", "缺少软件闭环、真实B0/GEMV、公共合同或复现证据之一。"],
        ["完成全部必达", "60-79分", "正确、可复现，但目标任务或工程质量仍有限。"],
        ["完成目标任务", "80-89分", "真实硬件在环、完整协议异常、真实维度计算和交叉复现。"],
        ["完成挑战并有证据", "90-100分", "完整Block/单板全模型/真实多板或公平、可复现的优化。"],
    ]
    S.append(mk_table(["完成度", "分数区间", "条件"], level_rows, [42 * mm, 26 * mm, 95 * mm], center_cols=[1]))
    S.append(P("小组成绩不是个人成绩。个人承担任务、有效PR评审、原始证据和个人答辩用于形成个人差异。因公共前置模块延期造成的等待，不直接扣除被依赖组分数，但其必须展示替身模型下的持续推进证据。"))

    # 14
    S.append(H1("14. 风险控制与表述规范"))
    risk_rows = [
        ["只有1块板且无备板", "建立预约与保护制度；80%以上验证先在仿真完成；保存可恢复基础镜像。"],
        ["DDR/UDP成关键路径", "教师/第1组先验证参考工程；同时提供行为替身；其他组不得空等。"],
        ["Verilog能力与规模不匹配", "前两周训练；底层与浮点可使用批准IP；若坚持纯手写则缩小硬件范围。"],
        ["数值误差后期暴露", "W4冻结逐算子合同；RTL先对G_bit，再看端到端。"],
        ["三组接口漂移", "唯一schema/package/manifest；接口变更走PR与跨组评审。"],
        ["GPT-2全尺寸拖延", "真实B0和GEMV为必达；完整Block/B13为目标/挑战，不反向阻塞。"],
        ["模型资产不可复现", "固定revision、哈希、seed、case_id和软件版本；禁止使用main。"],
        ["一人包办", "实现者/验证者轮换；依据Issue/PR/答辩区分个人成绩。"],
    ]
    S.append(mk_table(["风险", "控制措施"], risk_rows, [48 * mm, 115 * mm], compact=True))
    S.append(H2("14.1 报告必须使用的结论标签"))
    for item in [
        "估算：由形状、公式或理论带宽计算，不能写成实测。",
        "仿真：由Python/RTL仿真得到，不能写成FPGA板测。",
        "单板实测：必须标明AC820、XC7Z020、工具版本、bitstream hash和测量条件。",
        "硬件在环：必须说明哪些节点是真实板卡，哪些是软件节点。",
        "多板实测：只有同时运行的真实板卡达到相应数量时才能使用。",
    ]:
        S.append(bullet(item))

    # 15
    S.append(H1("15. 开工检查单"))
    checklist = [
        ["G0-01", "6人均安装并能启动Vivado 2024.2；Vitis/HLS与许可证状态已记录。"],
        ["G0-02", "GitHub仓库初始化，main/develop保护，Issue/PR模板和目录骨架已建立。"],
        ["G0-03", "AC820可重复下载，LED/UART心跳和JTAG/ILA可用。"],
        ["G0-04", "确认DDR物理连接、控制器和参考工程；完成最小读写。"],
        ["G0-05", "确认Ethernet或UART硬件在环路线；Windows防火墙和实验网段已检查。"],
        ["G0-06", "模型与Tokenizer固定revision下载完成并记录SHA-256。"],
        ["G0-07", "model_lock、tensor_manifest、wire_schema、numeric_contract初版进入PR。"],
        ["G0-08", "Python codec与SV对同一golden packet产生完全相同的40B Header和CRC。"],
        ["G0-09", "三组接口、依赖、替身模型、降级条件和Gate证据已确认。"],
        ["G0-10", "导师签署G0；在此之前不得三组分别定义协议或数值口径。"],
    ]
    S.append(mk_table(["编号", "通过条件"], checklist, [25 * mm, 138 * mm], center_cols=[0], compact=True))

    # 16
    S.append(H1("16. 依据与外部资料"))
    refs = [
        "项目HLD：《LLM 15板 FPGA 第一版实现 HLD V1.2 Cross-check闭环》，54页，2026-08-14。",
        "AC820支持资料：<link href='https://fpga.cn/forum.php?mod=viewthread&amp;tid=29690' color='#1E5A85'>芯路恒AC820用户自助服务手册与FAQ</link>。",
        "AMD器件资料：<link href='https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM/DDR-Memory-Types-Densities-and-Data-Widths' color='#1E5A85'>Zynq-7000 SoC Technical Reference Manual</link>。",
        "GPT-2模型：<link href='https://huggingface.co/openai-community/gpt2/commit/607a30d783dfa663caf39e06633721c8d4cfcd7e' color='#1E5A85'>openai-community/gpt2 固定revision</link>。",
        "GPT-2配置：<link href='https://huggingface.co/openai-community/gpt2/blob/main/config.json' color='#1E5A85'>Hugging Face config.json</link>，用于核对12层、768维、词表、BOS/EOS和LayerNorm参数。",
        "项目仓库：<link href='https://github.com/y779325643-art/LLM-FPGA' color='#1E5A85'>y779325643-art/LLM-FPGA</link>；2026-08-17核对时为空仓库。",
    ]
    for idx, ref in enumerate(refs, 1):
        S.append(numbered(idx, ref))

    return S


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = StudentDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=17 * mm,
        title="大语言模型推理加速芯片设计 - 学生任务书 V1.2",
        author="项目组",
        subject="15节点架构仿真与单板FPGA硬件先导",
        creator="Codex / 项目组",
    )
    doc.multiBuild(build_story())
    print("PDF generated successfully")


if __name__ == "__main__":
    main()
