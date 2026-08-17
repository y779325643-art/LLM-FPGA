from __future__ import annotations

import hashlib
from pathlib import Path

from pypdf import PdfReader


PDF = Path(
    r"D:\Project\LLM-FPGA\output\pdf\大语言模型推理加速芯片设计_学生任务书_V1.2_系统介绍与分组细化版.pdf"
)

reader = PdfReader(PDF)
texts = [(page.extract_text() or "").strip() for page in reader.pages]
all_text = "\n".join(texts)

required = [
    "整体系统介绍：从Prompt到下一Token",
    "三个身份必须分开",
    "完整推理流水线",
    "Prefill与Decode不是两套模型",
    "三种验证形态必须严格区分",
    "真实B0 HIL的判定底线",
    "系统从启动到结束的生命周期",
    "三组成果如何汇合",
    "学生速查术语",
    "B14固定为Windows Host软件",
    "第1组：板级平台、公共协议与B14/Host",
    "第2组：数值Golden、公共算子与Transformer Block",
    "第3组：模型资产、真实B0与系统集成",
]

missing = [phrase for phrase in required if phrase not in all_text]
short_pages = [(i + 1, len(text)) for i, text in enumerate(texts) if len(text) < 80]

uri_links = 0
for page in reader.pages:
    for annot_ref in page.get("/Annots", []):
        annot = annot_ref.get_object()
        action = annot.get("/A")
        if action and action.get("/URI"):
            uri_links += 1

metadata_title = (reader.metadata.title or "") if reader.metadata else ""
assert len(reader.pages) == 23, f"unexpected page count: {len(reader.pages)}"
assert not missing, f"missing required phrases: {missing}"
assert not short_pages, f"possibly blank pages: {short_pages}"
assert metadata_title.endswith("V1.2"), f"unexpected title: {metadata_title}"
assert uri_links >= 5, f"unexpected URI link count: {uri_links}"

digest = hashlib.sha256(PDF.read_bytes()).hexdigest()
print(f"pages={len(reader.pages)}")
print(f"uri_links={uri_links}")
print(f"size_bytes={PDF.stat().st_size}")
print(f"sha256={digest}")
print("required_phrases=PASS")
print("blank_page_check=PASS")
print("metadata=PASS")
