#!/usr/bin/env python3
"""Generate the self-contained SVG assets for the GitHub profile README."""

from __future__ import annotations

import math
import os
import re
import unicodedata


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)

CN_FONT = "PingFang SC, Microsoft YaHei, Noto Sans SC, Source Han Sans SC, sans-serif"
MONO_FONT = "SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def text_width(text: str, size: float) -> float:
    """Rough advance width: CJK = 1em, ASCII = 0.56em."""
    total = 0.0
    for ch in text:
        if unicodedata.east_asian_width(ch) in ("W", "F"):
            total += size
        elif ch == " ":
            total += size * 0.30
        else:
            total += size * 0.56
    return total


def wrap(text: str, size: float, max_width: float) -> list[str]:
    """Wrap by Latin words / single CJK chars so ASCII terms never split."""
    tokens = re.findall(r"[A-Za-z0-9_:/.\-+]+|.", text)
    lines: list[str] = []
    current = ""
    for token in tokens:
        candidate = current + token
        if text_width(candidate, size) <= max_width:
            current = candidate
            continue
        if current.strip():
            lines.append(current.rstrip())
        if text_width(token, size) > max_width:
            # Extremely long token: fall back to per-character splitting.
            chunk = ""
            for ch in token:
                if text_width(chunk + ch, size) > max_width and chunk:
                    lines.append(chunk)
                    chunk = ch
                else:
                    chunk += ch
            current = chunk
        else:
            current = "" if token == " " else token
    if current.strip():
        lines.append(current.rstrip())
    return lines


def write(name: str, content: str) -> None:
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    print("wrote", os.path.relpath(path, ROOT), len(content))


# ---------------------------------------------------------------------------
# Hero banner
# ---------------------------------------------------------------------------

def banner() -> None:
    name = "Bit0620"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" role="img" aria-label="{esc(name)} GitHub profile">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0B1220"/>
      <stop offset="0.48" stop-color="#171A4A"/>
      <stop offset="1" stop-color="#0E4F63"/>
    </linearGradient>
    <radialGradient id="glowA" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#22D3EE" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#22D3EE" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#A78BFA" stop-opacity="0.32"/>
      <stop offset="1" stop-color="#A78BFA" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#22D3EE"/>
      <stop offset="1" stop-color="#A78BFA"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="#E2E8F0" fill-opacity="0.10"/>
    </pattern>
  </defs>

  <rect width="1200" height="340" fill="url(#bg)"/>
  <rect width="1200" height="340" fill="url(#dots)"/>
  <circle cx="1030" cy="160" r="290" fill="url(#glowA)"/>
  <circle cx="860" cy="310" r="240" fill="url(#glowB)"/>

  <!-- right-side abstract rings -->
  <g fill="none">
    <circle cx="1018" cy="168" r="150" stroke="#67E8F9" stroke-opacity="0.18" stroke-width="1.2"/>
    <circle cx="1018" cy="168" r="112" stroke="#A78BFA" stroke-opacity="0.26" stroke-width="1.2"/>
    <circle cx="1018" cy="168" r="74" stroke="#FFFFFF" stroke-opacity="0.10" stroke-width="1.2"/>
    <circle cx="1018" cy="168" r="38" stroke="url(#accent)" stroke-opacity="0.55" stroke-width="1.4"/>
  </g>
  <circle cx="1018" cy="30" r="4" fill="#67E8F9" fill-opacity="0.75"/>
  <circle cx="1168" cy="168" r="4" fill="#A78BFA" fill-opacity="0.8"/>
  <circle cx="1018" cy="306" r="4" fill="#FFFFFF" fill-opacity="0.35"/>
  <text x="930" y="238" font-family="{MONO_FONT}" font-size="196" fill="#FFFFFF" fill-opacity="0.035" font-weight="700">{{ }}</text>

  <!-- left content -->
  <rect x="80" y="56" width="430" height="38" rx="19" fill="#22D3EE" fill-opacity="0.09" stroke="#22D3EE" stroke-opacity="0.45"/>
  <circle cx="102" cy="75" r="4.5" fill="#22D3EE"/>
  <text x="118" y="81" font-family="{CN_FONT}" font-size="14" letter-spacing="1.2" fill="#A5F3FC">OPEN TO WORK · 2027 暑期实习 / 日常实习</text>

  <text x="80" y="176" font-family="{CN_FONT}" font-size="54" font-weight="700" fill="#F8FAFC">{esc(name)}</text>
  <rect x="82" y="198" width="96" height="5" rx="2.5" fill="url(#accent)"/>

  <text x="80" y="244" font-family="{CN_FONT}" font-size="21" fill="#C7D2FE">大数据技术与工程 · 研二在读 @ 西安邮电大学</text>
  <text x="80" y="282" font-family="{CN_FONT}" font-size="17" letter-spacing="0.6" fill="#67E8F9">Agent 应用  /  LLM 评测</text>

  <text x="80" y="318" font-family="{MONO_FONT}" font-size="13.5" fill="#94A3B8">github.com/bit0620</text>
  <text x="1120" y="318" text-anchor="end" font-family="{CN_FONT}" font-size="13.5" fill="#94A3B8">Xi'an, China</text>
</svg>
"""
    write("banner.svg", svg)


# ---------------------------------------------------------------------------
# Small pills / badges
# ---------------------------------------------------------------------------

def badge(name: str, text: str, fill: str, fg: str = "#FFFFFF") -> None:
    size = 13.0
    width = round(text_width(text, size) + 34)
    height = 30
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(text)}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="15" fill="{fill}"/>
  <text x="{width / 2:.1f}" y="19.6" text-anchor="middle" font-family="{CN_FONT}" font-size="{size}" font-weight="600" fill="{fg}">{esc(text)}</text>
</svg>
"""
    write(f"badge-{name}.svg", svg)


def badges() -> None:
    items = [
        # contact row
        ("email", "lizhenhui@stu.xupt.edu.cn", "#4F46E5"),
        ("github", "GitHub · @bit0620", "#0F172A"),
        ("location", "Xi'an · 西安", "#0E7490"),
        ("cohort", "2028 届 · 硕士在读", "#7C3AED"),
        # languages / engineering
        ("python", "Python", "#3776AB"),
        ("sql", "SQL", "#336791"),
        ("javascript", "JavaScript", "#F7DF1E", "#111827"),
        ("nodejs", "Node.js", "#3C873A"),
        ("bash", "Bash", "#4EAA25"),
        ("git", "Git", "#F05032"),
        ("linux", "Linux", "#FCC624", "#111827"),
        ("actions", "GitHub Actions", "#2088FF"),
        # data / AI
        ("pandas", "Pandas", "#150458"),
        ("numpy", "NumPy", "#4D77CF"),
        ("sklearn", "scikit-learn", "#F7931E", "#111827"),
        ("llm", "LLM 评测", "#6366F1"),
        ("sft", "SFT / RM / Function Call", "#8B5CF6"),
        # evaluation / quality
        ("benchmark", "Benchmark 设计", "#0EA5E9"),
        ("deterministic", "确定性检查", "#14B8A6"),
        ("baseline", "baseline 门禁", "#F59E0B", "#111827"),
        ("flaky", "repeat / flaky 分析", "#EF4444"),
        ("report", "HTML / JUnit 报告", "#64748B"),
    ]
    for item in items:
        badge(*item)


# ---------------------------------------------------------------------------
# Project cards
# ---------------------------------------------------------------------------

def project_card(
    filename: str,
    title: str,
    tag: str,
    desc: str,
    chips: list[str],
    link: str,
    accent: str,
) -> None:
    width, height = 560, 240
    desc_lines = wrap(desc, 14.5, 492)
    desc_lines = desc_lines[:3]
    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">',
        "  <defs>",
        f'    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0.25"/></linearGradient>',
        "  </defs>",
        f'  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>',
        f'  <path d="M17 1 H543 A16 16 0 0 1 559 17 V7 H1 V17 A16 16 0 0 1 17 1 Z" fill="url(#bar)"/>',
        f'  <text x="32" y="52" font-family="{CN_FONT}" font-size="23" font-weight="700" fill="#0F172A">{esc(title)}</text>',
        f'  <text x="528" y="50" text-anchor="end" font-family="{CN_FONT}" font-size="12.5" font-weight="600" fill="{accent}">{esc(tag)}</text>',
    ]
    y = 88
    for line in desc_lines:
        svg_lines.append(
            f'  <text x="32" y="{y}" font-family="{CN_FONT}" font-size="14.5" fill="#475569">{esc(line)}</text>'
        )
        y += 24

    chip_x = 32
    chip_y = 172
    for chip in chips:
        cw = round(text_width(chip, 12.2) + 22)
        svg_lines.append(
            f'  <rect x="{chip_x}" y="{chip_y}" width="{cw}" height="25" rx="12.5" fill="{accent}" fill-opacity="0.09"/>'
        )
        svg_lines.append(
            f'  <text x="{chip_x + cw / 2:.1f}" y="{chip_y + 17}" text-anchor="middle" font-family="{CN_FONT}" font-size="12.2" font-weight="600" fill="{accent}">{esc(chip)}</text>'
        )
        chip_x += cw + 8

    svg_lines.append(
        f'  <text x="32" y="220" font-family="{MONO_FONT}" font-size="12.5" fill="#64748B">{esc(link)}</text>'
    )
    svg_lines.append("</svg>\n")
    write(filename, "\n".join(svg_lines))


def cards() -> None:
    project_card(
        "card-reading-inbox.svg",
        "dsh-reading-inbox",
        "旗舰项目 · npm 0.151.0",
        "本地优先的阅读收件箱：网页 / PDF / RSS 剪藏、不可变原文、全文检索、批注、AI 摘要与 Agent 工具。",
        ["322 项测试", "四矩阵 CI", "Agent 工具"],
        "github.com/bit0620/dsh-reading-inbox",
        "#4F46E5",
    )
    project_card(
        "card-benchmark.svg",
        "dsh-benchmark",
        "旗舰项目 · npm 0.4.0",
        "面向 DeepSeek Harness 的可复现 Agent benchmark：15 个任务、62 项确定性检查、baseline 门禁与 CLI / 插件双入口。",
        ["15 个任务", "62 项检查", "Headless 运行"],
        "github.com/bit0620/dsh-benchmark",
        "#0891B2",
    )
    project_card(
        "card-regress.svg",
        "dsh-regress",
        "支撑工具 · npm 0.1.14",
        "DSH Agent 的 pytest：YAML 测试套件、确定性检查、baseline 门禁、HTML / JUnit 报告，被 benchmark 直接复用。",
        ["25+ 项测试", "CI 就绪", "可复用 Skill"],
        "github.com/bit0620/dsh-regress",
        "#7C3AED",
    )
    project_card(
        "card-worldquant.svg",
        "dsh-worldquant",
        "延伸项目 · npm 0.1.5",
        "把 WorldQuant BRAIN MCP 接进 DeepSeek Harness：只读桥、brain_status 配置自检与参数脱敏，安全优先的 alpha 研究工作流。",
        ["只读 MCP 桥", "配置自检", "参数脱敏"],
        "github.com/bit0620/dsh-worldquant",
        "#059669",
    )


# ---------------------------------------------------------------------------
# Metrics strip
# ---------------------------------------------------------------------------

def metrics() -> None:
    width, height = 1200, 148
    cells = [
        ("322", "项自动化测试", "dsh-reading-inbox"),
        ("62", "项确定性检查", "覆盖 15 个评测任务"),
        ("3", "个上游 PR 已合并", "Qdrant · Ray · Opik"),
        ("800+", "近一年贡献", "GitHub Contributions"),
    ]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="项目数据概览">',
        "  <defs>",
        '    <linearGradient id="mbg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#EEF2FF"/><stop offset="0.5" stop-color="#ECFEFF"/><stop offset="1" stop-color="#F5F3FF"/></linearGradient>',
        "  </defs>",
        f'  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="url(#mbg)" stroke="#E2E8F0"/>',
    ]
    cell_w = (width - 40) / 4
    for idx, (num, label, sub) in enumerate(cells):
        cx = 20 + cell_w * idx + cell_w / 2
        if idx:
            x = 20 + cell_w * idx
            parts.append(f'  <line x1="{x:.1f}" y1="30" x2="{x:.1f}" y2="118" stroke="#CBD5E1" stroke-opacity="0.55"/>')
        parts.append(
            f'  <text x="{cx:.1f}" y="66" text-anchor="middle" font-family="{CN_FONT}" font-size="38" font-weight="800" fill="#312E81">{num}</text>'
        )
        parts.append(
            f'  <text x="{cx:.1f}" y="95" text-anchor="middle" font-family="{CN_FONT}" font-size="14.5" font-weight="600" fill="#334155">{esc(label)}</text>'
        )
        parts.append(
            f'  <text x="{cx:.1f}" y="117" text-anchor="middle" font-family="{CN_FONT}" font-size="11.8" fill="#64748B">{esc(sub)}</text>'
        )
    parts.append("</svg>\n")
    write("metrics.svg", "\n".join(parts))


# ---------------------------------------------------------------------------
# Footer banner
# ---------------------------------------------------------------------------

def footer() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="132" viewBox="0 0 1200 132" role="img" aria-label="Contact">
  <defs>
    <linearGradient id="fbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0B1220"/>
      <stop offset="0.55" stop-color="#1E1B4B"/>
      <stop offset="1" stop-color="#0E4F63"/>
    </linearGradient>
    <pattern id="fdots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#E2E8F0" fill-opacity="0.08"/>
    </pattern>
  </defs>
  <rect width="1200" height="132" rx="20" fill="url(#fbg)"/>
  <rect width="1200" height="132" rx="20" fill="url(#fdots)"/>
  <text x="600" y="50" text-anchor="middle" font-family="PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif" font-size="25" font-weight="700" fill="#F8FAFC">一起做点有意思的事</text>
  <text x="600" y="81" text-anchor="middle" font-family="SFMono-Regular, Consolas, monospace" font-size="15.5" font-weight="600" fill="#67E8F9">lizhenhui@stu.xupt.edu.cn</text>
  <text x="600" y="108" text-anchor="middle" font-family="PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif" font-size="13" fill="#C7D2FE">欢迎实习机会、内推与开源交流 · Let's build something together</text>
</svg>
"""
    write("footer.svg", svg)


if __name__ == "__main__":
    banner()
    badges()
    cards()
    metrics()
    footer()
    print("done")
