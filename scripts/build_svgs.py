#!/usr/bin/env python3
import base64
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "assets" / "icons"
OUT = ROOT / "assets" / "sections"

SANS = "'Be Vietnam Pro', Inter, 'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": {
        "ink": "#141414",
        "accent": "#e8702a",
        "muted": "#5c5c5c",
        "faint": "#9a9a9a",
        "card_top": "#f3f3f1",
        "card_bottom": "#e6e6e3",
        "card_stroke": "#e0e0dc",
        "screen": "#1b1b1b",
        "screen_stroke": "#1b1b1b",
        "code": ["#f2f2f2", "#b8b8b8", "#7c7c7c", "#5a5a5a"],
        "dark_icons": False,
    },
    "dark": {
        "ink": "#f0f6fc",
        "accent": "#f0883e",
        "muted": "#9198a1",
        "faint": "#6e7681",
        "card_top": "#1c2129",
        "card_bottom": "#151a21",
        "card_stroke": "#2a313c",
        "screen": "#0b0e13",
        "screen_stroke": "#2a313c",
        "code": ["#f0f6fc", "#b1bac4", "#7d8590", "#545d68"],
        "dark_icons": True,
    },
}

DARK_VARIANTS = {"rust", "kafka", "aws", "langchain", "bash"}

CARDS = [
    {
        "title": "Backend development",
        "desc": ["Production services and APIs", "built with Node.js, Go and Rust."],
        "icons": ["nodejs", "go", "rust", "typescript"],
        "code": [
            [(2, "func "), (0, "(s *Server) Get() {")],
            [(1, "  u, err := s.repo.Find(id)")],
            [(2, "  if "), (1, "err != nil {")],
            [(2, "    return "), (0, "ErrNotFound")],
            [(1, "  }")],
            [(2, "  return "), (0, "JSON(u)")],
            [(1, "}")],
        ],
    },
    {
        "title": "Architecture & APIs",
        "desc": ["Microservices and event-driven", "systems that scale cleanly."],
        "icons": ["microservices-v2", "event-driven-v2", "distributed-systems-v2", "api-design-v2", "graphql", "websockets-v2"],
        "code": [
            [(2, "type "), (0, "Query {")],
            [(1, "  orders(status: Status)")],
            [(1, "    : [Order!]!")],
            [(1, "}")],
            [(2, "type "), (0, "Subscription {")],
            [(1, "  orderUpdated: Order")],
            [(1, "}")],
        ],
    },
    {
        "title": "Data & messaging",
        "desc": ["Relational, document and search", "stores, connected by queues."],
        "icons": ["postgresql", "sqlserver", "mysql", "mongodb", "redis", "elasticsearch", "meilisearch", "kafka", "rabbitmq", "bull"],
        "code": [
            [(2, "SELECT "), (0, "id, total")],
            [(2, "FROM "), (0, "orders")],
            [(2, "WHERE "), (1, "status = 'paid'")],
            [(2, "ORDER BY "), (1, "created_at")],
            [(2, "LIMIT "), (0, "20;")],
            [(3, "-- 20 rows, 3.1 ms")],
        ],
    },
    {
        "title": "Cloud & DevOps",
        "desc": ["Containerized deploys on AWS", "with automated CI/CD pipelines."],
        "icons": ["docker", "kubernetes", "aws", "cicd"],
        "code": [
            [(3, "$ "), (0, "kubectl get pods")],
            [(2, "NAME        STATUS")],
            [(1, "api-7d9f    Running")],
            [(1, "worker-5c   Running")],
            [(1, "search-2b   Running")],
            [(3, "$ "), (0, "git push origin")],
            [(2, "deploy: "), (0, "passed")],
        ],
    },
    {
        "title": "AI integrations",
        "desc": ["LLM features wired into real", "products and workflows."],
        "icons": ["ai-integration-v2", "langchain", "sharepoint"],
        "code": [
            [(2, "const "), (0, "chain = prompt")],
            [(1, "  .pipe(model)")],
            [(1, "  .pipe(parser);")],
            [],
            [(2, "const "), (0, "answer = await")],
            [(1, "  chain.invoke({ q });")],
        ],
    },
    {
        "title": "Frontend & CMS",
        "desc": ["Web apps and content platforms", "with Angular, React and Vue."],
        "icons": ["angular", "angularjs", "react", "vue", "strapi", "html", "css"],
        "code": [
            [(2, "function "), (0, "Card({ item }) {")],
            [(2, "  return "), (1, "(")],
            [(1, "    <"), (0, "article"), (1, ">")],
            [(1, "      <h3>{item.title}</h3>")],
            [(1, "    </"), (0, "article"), (1, ">")],
            [(1, "  );")],
            [(1, "}")],
        ],
    },
]

TOOLS = ["linux", "windows", "vmware", "bash", "git"]

_uid = 0


def icon(name, x, y, size, dark):
    global _uid
    _uid += 1
    if name == "vmware":
        data = base64.b64encode((ICONS / "vmware.png").read_bytes()).decode()
        return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/png;base64,{data}" />'
    file = ICONS / (f"{name}-dark.svg" if dark and name in DARK_VARIANTS else f"{name}.svg")
    src = file.read_text()
    view_box = re.search(r'viewBox="([^"]+)"', src).group(1)
    inner = re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S)
    inner = inner.rsplit("</svg>", 1)[0]
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    prefix = f"i{_uid}-"
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}{m.group(1)}"', inner)
    inner = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{prefix}{m.group(1)})", inner)
    inner = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{prefix}{m.group(1)}"', inner)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view_box}">{inner}</svg>'


def text(x, y, value, size, fill, weight=400, family=SANS, spacing=0, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'letter-spacing="{spacing}" fill="{fill}" text-anchor="{anchor}">{escape(value)}</text>'
    )


def code_block(x, y, lines, t, size=13, step=20):
    out = []
    for i, line in enumerate(lines):
        if not line:
            continue
        spans = "".join(f'<tspan fill="{t["code"][tone]}">{escape(chunk)}</tspan>' for tone, chunk in line)
        out.append(
            f'<text x="{x}" y="{y + i * step}" font-family="{MONO}" font-size="{size}" '
            f'xml:space="preserve">{spans}</text>'
        )
    return "\n".join(out)


def cut_shape(left, top, right, bottom, cut, radius):
    return (
        f"M{left} {top + cut} L{left + cut} {top} L{right} {top} L{right} {bottom - radius} "
        f"Q{right} {bottom} {right - radius} {bottom} L{left} {bottom} Z"
    )


def arrow_circle(cx, cy, r, t, direction="right"):
    sign = 1 if direction == "right" else -1
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["ink"]}" stroke-width="1.5" />'
        f'<path d="M{cx - 8 * sign} {cy} H{cx + 8 * sign} M{cx + 3 * sign} {cy - 5} L{cx + 8 * sign} {cy} L{cx + 3 * sign} {cy + 5}" '
        f'fill="none" stroke="{t["ink"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" />'
    )


def svg_doc(width, height, title, body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">\n'
        f"<title>{escape(title)}</title>\n<defs>{defs}</defs>\n{body}\n</svg>\n"
    )


def gray_filter(t):
    lift = (
        '<feComponentTransfer><feFuncR type="linear" slope="0.55" intercept="0.42" />'
        '<feFuncG type="linear" slope="0.55" intercept="0.42" /><feFuncB type="linear" slope="0.55" intercept="0.42" /></feComponentTransfer>'
        if t["dark_icons"]
        else ""
    )
    return f'<filter id="gray"><feColorMatrix type="saturate" values="0" />{lift}</filter>'


def card_gradient(t):
    return (
        f'<linearGradient id="card" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{t["card_top"]}" /><stop offset="1" stop-color="{t["card_bottom"]}" /></linearGradient>'
    )


def hero(t):
    w, h = 1200, 360
    body = [
        text(0, 34, "~/luongwnv $ whoami", 18, t["faint"], family=MONO),
        text(-3, 118, "LUONG NGUYEN", 72, t["ink"], weight=500, spacing=-3),
        text(-3, 198, "SOFTWARE ENGINEER", 72, t["accent"], weight=500, spacing=-3),
        text(0, 270, "Building reliable applications with Node.js, Go, Rust", 23, t["muted"]),
        text(0, 304, "and TypeScript, from API design to production.", 23, t["muted"]),
    ]
    left, top, right, bottom = 850, 110, 1200, 360
    body.append(f'<path d="{cut_shape(left, top, right, bottom, 70, 14)}" fill="{t["screen"]}" stroke="{t["screen_stroke"]}" />')
    profile = [
        [(2, "export const "), (0, "me = {")],
        [(1, "  role: "), (0, '"engineer"'), (1, ",")],
        [(1, "  focus: "), (0, '"backend"'), (1, ",")],
        [(1, "  stack: ["), (0, '"node"'), (1, ", "), (0, '"go"'), (1, ",")],
        [(0, '    "rust"'), (1, ", "), (0, '"ts"'), (1, "],")],
        [(1, "};")],
    ]
    body.append(code_block(left + 32, top + 88, profile, t, size=17, step=26))
    return svg_doc(w, h, "Luong Nguyen - Software Engineer", "\n".join(body))


def card(x, y, w, h, index, data, t):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="url(#card)" stroke="{t["card_stroke"]}" />']
    out.append(text(x + 28, y + 64, str(index), 30, t["ink"], weight=700))
    px, py = x + w - 44, y + 54
    out.append(f'<path d="M{px - 11} {py} H{px + 11} M{px} {py - 11} V{py + 11}" stroke="{t["ink"]}" stroke-width="1.8" stroke-linecap="round" />')
    out.append(text(x + 28, y + 128, data["title"], 33, t["ink"], weight=500, spacing=-0.5))
    for i, line in enumerate(data["desc"]):
        out.append(text(x + 28, y + 172 + i * 31, line, 21, t["muted"]))
    size, gap, per_row = 34, 10, 7
    icons = []
    for i, name in enumerate(data["icons"]):
        ix = x + 28 + (i % per_row) * (size + gap)
        iy = y + 226 + (i // per_row) * (size + 8)
        icons.append(icon(name, ix, iy, size, t["dark_icons"]))
    out.append(f'<g filter="url(#gray)" opacity="0.9">{"".join(icons)}</g>')
    left, top, right, bottom = x + 112, y + 312, x + w, y + h
    clip_id = f"clip{index}"
    shape = cut_shape(left, top, right, bottom, 84, 14)
    out.append(f'<clipPath id="{clip_id}"><path d="{shape}" /></clipPath>')
    out.append(f'<path d="{shape}" fill="{t["screen"]}" stroke="{t["screen_stroke"]}" />')
    out.append(f'<g clip-path="url(#{clip_id})">{code_block(left + 24, top + 82, data["code"], t, size=14.5, step=22)}</g>')
    out.append(arrow_circle(x + 56, y + h - 56, 28, t))
    return "\n".join(out)


def expertise(t):
    w = 1200
    gap = 20
    cw = (w - 2 * gap) / 3
    ch = 560
    head = 230
    rows = 2
    tools_y = head + rows * (ch + gap) + 20
    h = tools_y + 84
    body = [
        text(-3, 70, "CORE", 72, t["ink"], weight=500, spacing=-3),
        text(-3, 148, "EXPERTISE", 72, t["accent"], weight=500, spacing=-3),
        text(0, 198, "End-to-end delivery, from API design to deployment.", 23, t["muted"]),
    ]
    for i, data in enumerate(CARDS):
        cx = (i % 3) * (cw + gap)
        cy = head + (i // 3) * (ch + gap)
        body.append(card(round(cx), cy, round(cw), ch, i + 1, data, t))
    body.append(text(0, tools_y + 46, "DAILY TOOLS", 24, t["muted"], weight=600, family=MONO, spacing=3))
    tools = [icon(name, 250 + i * 62, tools_y + 16, 42, t["dark_icons"]) for i, name in enumerate(TOOLS)]
    body.append(f'<g filter="url(#gray)" opacity="0.9">{"".join(tools)}</g>')
    body.append(f'<path d="M590 {tools_y + 38} H1200" stroke="{t["card_stroke"]}" stroke-width="1.5" />')
    return svg_doc(w, h, "Core expertise", "\n".join(body), defs=gray_filter(t) + card_gradient(t))


def button(label, t):
    w, h = 300, 64
    body = [
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{t["ink"]}" stroke-width="2" />',
        text(32, 41, label, 22, t["ink"], weight=500),
        f'<path d="M{w - 50} {h / 2 + 6} L{w - 38} {h / 2 - 6} M{w - 47} {h / 2 - 6} H{w - 38} V{h / 2 + 3}" fill="none" '
        f'stroke="{t["ink"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />',
    ]
    return svg_doc(w, h, label, "\n".join(body))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(hero(t))
        (OUT / f"expertise-{name}.svg").write_text(expertise(t))
        (OUT / f"btn-portfolio-{name}.svg").write_text(button("View portfolio", t))
        (OUT / f"btn-repos-{name}.svg").write_text(button("Browse repositories", t))


if __name__ == "__main__":
    main()
