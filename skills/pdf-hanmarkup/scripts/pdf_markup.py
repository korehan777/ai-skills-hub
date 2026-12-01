#!/usr/bin/env python3
"""PDF 해설 표시 도구: 표·밑줄·도형·묶음선·화살표·주석·흐름도를 명세(JSON)대로 그린다.

사용법
  python pdf_markup.py inspect 원본.pdf [--page N]
  python pdf_markup.py render  명세.json [--preview-dpi 110]

좌표 단위는 pt(1/72인치), 원점은 쪽의 왼쪽 위, 쪽 번호는 1부터.
각도는 도(°), 0=오른쪽, 90=위, 180=왼쪽, 270=아래(시계 반대 방향).
명세 형식은 references/spec.md 참조.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys

try:
    import pymupdf
except ImportError:  # 구버전
    import fitz as pymupdf

P = pymupdf.Point
TEAL = "#1b7f9e"
KAPPA = 0.5523

WIN_FONTS = os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts")
FONT_CANDIDATES = {  # 앞에서부터 있는 것을 쓴다(맥 → 윈도우 → 리눅스)
    "body": [
        "/System/Library/Fonts/Supplemental/AppleMyungjo.ttf",
        os.path.join(WIN_FONTS, "batang.ttc"),
        os.path.join(WIN_FONTS, "malgun.ttf"),
        "/usr/share/fonts/truetype/nanum/NanumMyeongjo.ttf",
        "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
    ],
    "note": [
        "/System/Library/Fonts/Supplemental/AppleGothic.ttf",
        os.path.join(WIN_FONTS, "malgun.ttf"),
        os.path.join(WIN_FONTS, "gulim.ttc"),
        "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    ],
}
ASCENT = 0.86  # 글자 윗선에서 기준선까지(글자 크기 대비)

NAMED = {
    "black": "#000000", "white": "#ffffff", "teal": TEAL, "red": "#c8322b",
    "blue": "#2456a6", "gray": "#666666", "green": "#2e7d4f", "purple": "#6a4c9c",
    "orange": "#d9772b", "yellow": "#ffe36e", "pink": "#e58aa5", "navy": "#1f4e6b",
    "lightblue": "#d6e4ee", "lightgray": "#eeeeee", "lightyellow": "#fff6cf",
}
DIRS = {
    "right": 0, "up": 90, "left": 180, "down": 270,
    "up-right": 45, "up-left": 135, "down-left": 225, "down-right": 315,
    "오른쪽": 0, "위": 90, "왼쪽": 180, "아래": 270,
}


class SpecError(Exception):
    pass


def rgb(c, default=TEAL):
    if c is None:
        c = default
    if isinstance(c, (list, tuple)):
        return tuple(float(v) for v in c)
    c = NAMED.get(c, c)
    if isinstance(c, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", c):
        return tuple(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    raise SpecError(f"색을 읽을 수 없음: {c!r} (예: \"#1b7f9e\", \"red\", [0,0,0])")


def fill_of(m, key="fill", default=None):
    """fill: true면 선 색으로, 색 이름이면 그 색으로, 없으면 default."""
    v = m.get(key)
    if v is None or v is False:
        return rgb(default) if default else None
    if v is True:
        return rgb(m.get("color"))
    return rgb(v)


# ---------------------------------------------------------------- 글꼴·글자

class Fonts:
    def __init__(self, spec_fonts):
        self.paths = dict(spec_fonts or {})
        self.cache = {}
        self.fallback = None

    def get(self, name):
        name = name or "note"
        if name in self.cache:
            return self.cache[name]
        font = None
        path = self.paths.get(name)
        if path:
            if not os.path.exists(path):
                raise SpecError(f"글꼴 파일 없음: {name} → {path}")
            font = pymupdf.Font(fontfile=path)
        else:
            for cand in FONT_CANDIDATES.get(name, []):
                if os.path.exists(cand):
                    font = pymupdf.Font(fontfile=cand)
                    break
            if font is None and name not in FONT_CANDIDATES:
                raise SpecError(f"글꼴 이름 {name!r}이 fonts에 없음 (기본: body, note)")
        if font is None:
            font = self.get_fallback()
        self.cache[name] = font
        return font

    def get_fallback(self):
        if self.fallback is None:
            self.fallback = pymupdf.Font("korea")
        return self.fallback

    def runs(self, text, font):
        """글꼴에 없는 글자는 예비 글꼴로 넘겨 (글꼴, 문자열) 묶음으로 나눈다."""
        out = []
        chain = [font] + [f for f in (self.cache.get("note"), self.get_fallback())
                          if f is not None and f is not font]
        for ch in text:
            use = font
            if not ch.isspace():
                for f in chain:
                    if f.has_glyph(ord(ch)):
                        use = f
                        break
            if out and out[-1][0] is use:
                out[-1][1] += ch
            else:
                out.append([use, ch])
        return out

    def width(self, text, font, size):
        return sum(f.text_length(s, fontsize=size) for f, s in self.runs(text, font))

    def draw(self, page, x, top, text, font, size, color, bold=False, rotate=0, pivot=None):
        """글자 윗선 top, 왼쪽 x에서 한 줄을 쓴다. 폭을 돌려준다.
        bold는 살짝 겹쳐 찍는 굵게, rotate는 pivot을 중심으로 한 회전(도, 시계 반대)."""
        if not text:
            return 0.0
        morph = None
        if rotate:
            morph = (P(pivot if pivot else (x, top)), pymupdf.Matrix(float(rotate)))
        end = x
        for off in ((0.0, 0.28) if bold else (0.0,)):
            tw = pymupdf.TextWriter(page.rect, color=color)
            cx = x + off
            for f, s in self.runs(text, font):
                tw.append((cx, top + ASCENT * size), s, font=f, fontsize=size)
                cx += f.text_length(s, fontsize=size)
            tw.write_text(page, morph=morph)
            end = cx
        return end - x


HANG = re.compile(r"^(\s*(?:[\u2460-\u2473\u3260-\u327f\u24d0-\u24e9]|[-\u2022\u00b7\u25b6\u25aa\u203b\u25cb\u25cf\u25a1\u25a0]|\d+[.)]|[가-힣][.)])\s+)")
NO_LINE_START = set(".,!?)]}》〉」』’”·:;")


def wrap(fonts, text, font, size, width, mode="char"):
    """폭에 맞춰 줄을 나눈다. ①·-·1. 같은 머리표가 있으면 둘째 줄부터 내어 쓴다.
    (줄 문자열, 들여쓰기 pt) 목록을 돌려준다."""
    lines = []
    for para in str(text).split("\n"):
        m = HANG.match(para)
        indent = fonts.width(m.group(1), font, size) if m else 0.0
        first = True
        rest = para
        if rest == "":
            lines.append(("", 0.0))
            continue
        while rest:
            avail = max(width - (0.0 if first else indent), size)
            if fonts.width(rest, font, size) <= avail:
                cut = len(rest)
            else:
                cut = 1
                while cut < len(rest) and fonts.width(rest[:cut + 1], font, size) <= avail:
                    cut += 1
                if mode == "word":
                    sp = rest.rfind(" ", 0, cut + 1)
                    if sp > 0:
                        cut = sp
                else:
                    while cut > 1 and cut < len(rest) and rest[cut] in NO_LINE_START:
                        cut -= 1
            lines.append((rest[:cut].rstrip(), 0.0 if first else indent))
            rest = rest[cut:].lstrip(" ")
            first = False
    return lines


# ---------------------------------------------------------------- 위치 찾기

class Locator:
    """표시를 그리기 전의 문서에서 글자를 찾는다(나중에 쓴 주석 글자와 섞이지 않게).
    id를 붙인 표시는 ref로 다시 가리킬 수 있다."""

    def __init__(self, ref_doc):
        self.doc = ref_doc
        self.ids = {}

    def page_of(self, a, default_page):
        n = int(a.get("page", default_page)) if isinstance(a, dict) else default_page
        if not 1 <= n <= len(self.doc):
            raise SpecError(f"쪽 번호 {n}이 범위를 벗어남(전체 {len(self.doc)}쪽)")
        return n

    def rects(self, a, default_page):
        """anchor → (쪽 번호, [Rect…]). 줄이 넘어가면 조각이 여러 개다."""
        if isinstance(a, str):
            a = {"find": a}
        if not isinstance(a, dict):
            raise SpecError(f"위치 지정을 읽을 수 없음: {a!r}")
        if "ref" in a:
            if a["ref"] not in self.ids:
                known = ", ".join(sorted(self.ids)) or "없음"
                raise SpecError(f"ref {a['ref']!r}가 가리키는 id가 앞에 없음(지금까지: {known})")
            n, r = self.ids[a["ref"]]
            return n, [pymupdf.Rect(r)]
        n = self.page_of(a, default_page)
        if "rect" in a:
            return n, [pymupdf.Rect(a["rect"])]
        if "find" not in a:
            raise SpecError(f"위치 지정에 find·rect·ref 중 하나가 필요함: {a!r}")
        page = self.doc[n - 1]
        hits = page.search_for(a["find"])
        if not hits:
            raise SpecError(f"{n}쪽에서 글자를 찾지 못함: {a['find']!r}")
        if a.get("in"):
            ctx = page.search_for(a["in"])
            if not ctx:
                raise SpecError(f"{n}쪽에서 in 문맥을 찾지 못함: {a['in']!r}")
            grown = [pymupdf.Rect(c.x0 - 1, c.y0 - 1, c.x1 + 1, c.y1 + 1) for c in ctx]
            hits = [h for h in hits if any(g.contains(h) for g in grown)]
            if not hits:
                raise SpecError(f"{a['in']!r} 안에서 {a['find']!r}를 찾지 못함")
        if a.get("whole"):
            return n, hits
        if "nth" in a:
            k = int(a["nth"])
            if not 1 <= k <= len(hits):
                raise SpecError(f"{a['find']!r}는 {len(hits)}곳인데 nth={k}")
            return n, [hits[k - 1]]
        if len(hits) > 1:
            where = ", ".join(f"({h.x0:.0f},{h.y0:.0f})" for h in hits[:8])
            raise SpecError(
                f"{n}쪽에서 {a['find']!r}가 {len(hits)}곳({where})에 있음. "
                "nth(몇 번째)나 in(포함하는 줄)으로 하나를 고르거나, "
                "여러 줄에 걸친 한 구절이면 whole: true를 줄 것")
        return n, hits

    def rect(self, a, default_page):
        n, rs = self.rects(a, default_page)
        r = pymupdf.Rect(rs[0])
        for x in rs[1:]:
            r |= x
        return n, r

    @staticmethod
    def is_auto(p):
        """at 없이 구절·ref만 준 점: 상대편을 향한 가장자리를 자동으로 고른다."""
        return (isinstance(p, str) or
                (isinstance(p, dict) and "xy" not in p and "at" not in p))

    def point(self, p, default_page):
        """점 지정 → (쪽 번호, x, y, at)."""
        if isinstance(p, (list, tuple)):
            return default_page, float(p[0]), float(p[1]), "xy"
        if isinstance(p, str):
            p = {"find": p}
        if "xy" in p:
            n = self.page_of(p, default_page)
            return n, float(p["xy"][0]) + p.get("dx", 0), float(p["xy"][1]) + p.get("dy", 0), "xy"
        n, r = self.rect(p, default_page)
        at = p.get("at", "center")
        xs = {"left": r.x0, "center": (r.x0 + r.x1) / 2, "right": r.x1}
        ys = {"top": r.y0, "center": (r.y0 + r.y1) / 2, "bottom": r.y1}
        if at in ("left", "right"):
            hx, vy = at, "center"
        elif at in ("top", "bottom"):
            hx, vy = "center", at
        elif at == "center":
            hx, vy = "center", "center"
        else:
            try:
                vy, hx = at.split("-")
                xs[hx], ys[vy]
            except (ValueError, KeyError):
                raise SpecError(f"at 값을 읽을 수 없음: {at!r} (예: bottom-left, right, top-center)")
        return n, xs[hx] + p.get("dx", 0), ys[vy] + p.get("dy", 0), at

    def edge_toward(self, p, target, default_page, margin=2.5):
        """구절·상자의 가운데에서 target 쪽으로 나가는 가장자리 점."""
        n, r = self.rect(p, default_page)
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        dx, dy = target[0] - cx, target[1] - cy
        if abs(dx) < 1e-6 and abs(dy) < 1e-6:
            return n, cx, cy
        hw, hh = r.width / 2 + margin, r.height / 2 + margin
        t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
        ox = p.get("dx", 0) if isinstance(p, dict) else 0
        oy = p.get("dy", 0) if isinstance(p, dict) else 0
        return n, cx + dx * t + ox, cy + dy * t + oy

    def chars(self, n, r):
        """영역 안 글자 하나하나의 상자(방점용)."""
        out = []
        page = self.doc[n - 1]
        clip = pymupdf.Rect(r.x0 - 0.5, r.y0 - 0.5, r.x1 + 0.5, r.y1 + 0.5)
        for b in page.get_text("rawdict", clip=clip)["blocks"]:
            for ln in b.get("lines", []):
                for sp in ln["spans"]:
                    for ch in sp["chars"]:
                        if ch["c"].strip():
                            bx = pymupdf.Rect(ch["bbox"])
                            if clip.contains(P((bx.x0 + bx.x1) / 2, (bx.y0 + bx.y1) / 2)):
                                out.append(bx)
        return out

    def text_edge(self, n, a0, a1, side):
        """범위에 걸친 본문 줄들의 가장 바깥 좌표(묶음선이 글자와 겹치지 않게)."""
        page = self.doc[n - 1]
        vals = []
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                x0, y0, x1, y1 = ln["bbox"]
                if not "".join(s["text"] for s in ln["spans"]).strip():
                    continue
                if side in ("left", "right") and y1 >= a0 and y0 <= a1:
                    vals.append(x1 if side == "right" else x0)
        if not vals:
            return None
        return max(vals) if side == "right" else min(vals)


# ---------------------------------------------------------------- 그리기 기본

def stroke_opts(m, default_width=0.7, default_color=None):
    o = {"color": rgb(m.get("color"), default_color or TEAL),
         "width": float(m.get("width", default_width))}
    style = m.get("style")
    if m.get("dash") or style in ("dash", "dashed", "점선"):
        o["dashes"] = "[3 2] 0"
    elif style in ("dot", "dotted"):
        o["dashes"] = f"[0 {max(o['width'] * 2.6, 1.8):.2f}] 0"
        o["lineCap"] = 1
        o["width"] = max(o["width"], 0.9)
    return o


def rrect(page, r, radii, color=None, fill=None, width=0.7, dashes=None, lineCap=0,
          fill_opacity=1.0):
    """모서리별 반지름(왼위, 오른위, 오른아래, 왼아래)을 가진 사각형."""
    r = pymupdf.Rect(r)
    lim = min(r.width, r.height) / 2
    tl, tr, br, bl = (max(0.0, min(float(v), lim)) for v in radii)
    x0, y0, x1, y1 = r
    k = KAPPA
    sh = page.new_shape()
    sh.draw_line(P(x0 + tl, y0), P(x1 - tr, y0))
    if tr:
        sh.draw_bezier(P(x1 - tr, y0), P(x1 - tr + k * tr, y0), P(x1, y0 + tr - k * tr), P(x1, y0 + tr))
    sh.draw_line(P(x1, y0 + tr), P(x1, y1 - br))
    if br:
        sh.draw_bezier(P(x1, y1 - br), P(x1, y1 - br + k * br), P(x1 - br + k * br, y1), P(x1 - br, y1))
    sh.draw_line(P(x1 - br, y1), P(x0 + bl, y1))
    if bl:
        sh.draw_bezier(P(x0 + bl, y1), P(x0 + bl - k * bl, y1), P(x0, y1 - bl + k * bl), P(x0, y1 - bl))
    sh.draw_line(P(x0, y1 - bl), P(x0, y0 + tl))
    if tl:
        sh.draw_bezier(P(x0, y0 + tl), P(x0, y0 + tl - k * tl), P(x0 + tl - k * tl, y0), P(x0 + tl, y0))
    sh.finish(color=color, fill=fill, width=width if color else 0, dashes=dashes,
              lineCap=lineCap, closePath=True, fill_opacity=fill_opacity)
    sh.commit()


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy) or 1.0
    return dx / d, dy / d


def arrow_head(page, tip, tail, color, size, style="fill", width=0.7):
    ux, uy = unit(tail, tip)
    bx, by = tip[0] - ux * size, tip[1] - uy * size
    w = size * 0.38
    a, b = (bx - uy * w, by + ux * w), (bx + uy * w, by - ux * w)
    if style == "open":
        page.draw_polyline([a, tip, b], color=color, width=width, lineJoin=1, lineCap=1)
    elif style == "dot":
        page.draw_circle(tip, size * 0.32, color=color, fill=color, width=0.1)
    elif style == "bar":
        page.draw_line((tip[0] - uy * w, tip[1] + ux * w), (tip[0] + uy * w, tip[1] - ux * w),
                       color=color, width=width)
    else:
        page.draw_polyline([tip, a, b], color=color, fill=color, width=0.1, closePath=True)


def draw_note_text(fonts, page, m, x, y, at, default_size=8.5, default_color=None):
    """점 (x,y)의 at 쪽에 붙여 여러 줄 글을 쓴다. 차지한 Rect를 돌려준다."""
    size = float(m.get("size", default_size))
    font = fonts.get(m.get("font", "note"))
    color = rgb(m.get("text_color", m.get("color")), default_color or TEAL)
    pitch = size * float(m.get("leading", 1.45))
    lines = str(m["text"]).split("\n")
    if m.get("max_width"):
        lines = [s for s, _ in wrap(fonts, m["text"], font, size, float(m["max_width"]))]
    mark_w = size * 1.1 if m.get("marker") else 0.0
    widths = [fonts.width(s, font, size) for s in lines]
    w = max(widths + [0]) + mark_w
    h = pitch * (len(lines) - 1) + size
    frame = m.get("frame")
    fpad = float(m.get("frame_pad", 3)) if frame else 0.0
    gap = float(m.get("gap", 3.0)) + fpad
    v, _, hz = at.partition("-")
    if at in ("left", "right"):
        top = y - h / 2
        left = x + gap if at == "right" else x - gap - w
    elif at == "xy":
        top, left = y + fpad, x + fpad
    elif at == "center":
        top, left = y - h / 2, x - w / 2
    else:
        top = y + gap if v == "bottom" else y - gap - h
        left = {"left": x, "center": x - w / 2, "right": x - w}[hz or "center"]
    align = m.get("align")
    if align == "center" and at not in ("left", "right"):
        left = x - w / 2
    elif align == "right" and at not in ("left", "right"):
        left = x - w
    box = pymupdf.Rect(left, top, left + w, top + h)
    rot = float(m.get("rotate", 0))
    pivot = ((box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2)
    if frame:
        fr = pymupdf.Rect(box.x0 - fpad, box.y0 - fpad, box.x1 + fpad, box.y1 + fpad)
        rad = float(m.get("radius", 3))
        rrect(page, fr, (rad,) * 4, color=rgb(m.get("color")), fill=fill_of(m, default="white"),
              width=float(m.get("width", 0.6)))
        box = fr
    if mark_w:
        s = size * 0.62
        cy = top + size * 0.52
        page.draw_polyline([(left, cy - s / 2), (left, cy + s / 2), (left + s * 0.9, cy)],
                           color=color, fill=color, width=0.1, closePath=True)
    inner_align = m.get("line_align", "left")
    for i, s in enumerate(lines):
        lx = left + mark_w
        if inner_align == "center":
            lx += (w - mark_w - widths[i]) / 2
        elif inner_align == "right":
            lx += (w - mark_w - widths[i])
        fonts.draw(page, lx, top + i * pitch, s, font, size, color, bold=bool(m.get("bold")),
                   rotate=rot, pivot=pivot)
    return box


# ---------------------------------------------------------------- 글자에 붙는 표시

def do_underline(ctx, m, page_no):
    n, rs = ctx.loc.rects(m.get("anchor", m), page_no)
    page = ctx.doc[n - 1]
    style = m.get("style", "double" if m.get("double") else "solid")
    gap = float(m.get("gap", 0.8))
    o = stroke_opts(m)
    if style == "thick":
        o["width"] = max(o["width"], 1.8)
    for r in rs:
        y = r.y1 + gap
        if style in ("wave", "wavy", "물결"):
            page.draw_squiggle((r.x0, y + 1.2), (r.x1, y + 1.2), breadth=1.4,
                               color=o["color"], width=o["width"])
        else:
            page.draw_line((r.x0, y), (r.x1, y), **o)
            if style == "double":
                page.draw_line((r.x0, y + 1.6), (r.x1, y + 1.6), **o)
    return n, rs[0] | rs[-1]


def do_strike(ctx, m, page_no):
    n, rs = ctx.loc.rects(m.get("anchor", m), page_no)
    page = ctx.doc[n - 1]
    for r in rs:
        y = (r.y0 + r.y1) / 2 + float(m.get("dy", 0.5))
        page.draw_line((r.x0, y), (r.x1, y), **stroke_opts(m, default_color="red"))
    return n, rs[0] | rs[-1]


def do_highlight(ctx, m, page_no):
    n, rs = ctx.loc.rects(m.get("anchor", m), page_no)
    page = ctx.doc[n - 1]
    c = rgb(m.get("color"), "yellow")
    for r in rs:
        b = pymupdf.Rect(r.x0 - 0.5, r.y0 + r.height * 0.08, r.x1 + 0.5, r.y1 - r.height * 0.02)
        page.draw_rect(b, color=None, fill=c, width=0, fill_opacity=float(m.get("opacity", 0.45)))
    return n, rs[0] | rs[-1]


def do_dots(ctx, m, page_no):
    """방점: 글자마다 위(또는 아래)에 작은 표."""
    n, rs = ctx.loc.rects(m.get("anchor", m), page_no)
    page = ctx.doc[n - 1]
    color = rgb(m.get("color"))
    s = float(m.get("size", 2.4))
    gap = float(m.get("gap", 1.2))
    kind = m.get("mark", "dot")
    out = None
    for r in rs:
        chars = ctx.loc.chars(n, r) or [r]
        for ch in chars:
            cx = (ch.x0 + ch.x1) / 2
            cy = r.y1 + gap + s / 2 if m.get("below") else r.y0 - gap - s / 2
            if kind == "circle":
                page.draw_circle((cx, cy), s / 2, color=color, width=0.5)
            elif kind == "triangle":
                page.draw_polyline([(cx, cy - s / 2), (cx + s / 2, cy + s / 2), (cx - s / 2, cy + s / 2)],
                                   color=color, fill=color, width=0.1, closePath=True)
            else:
                page.draw_circle((cx, cy), s / 2, color=color, fill=color, width=0.1)
            b = pymupdf.Rect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2)
            out = b if out is None else out | b
    return n, out


def do_box(ctx, m, page_no):
    n, rs = ctx.loc.rects(m.get("anchor", m), page_no)
    page = ctx.doc[n - 1]
    pad = float(m.get("pad", 1.5))
    fill = fill_of(m)
    rad = float(m.get("radius", 0))
    o = stroke_opts(m)
    out = None
    for r in rs:
        b = pymupdf.Rect(r.x0 - pad, r.y0 - pad, r.x1 + pad, r.y1 + pad)
        rrect(page, b, (rad,) * 4, color=o["color"], fill=fill, width=o["width"],
              dashes=o.get("dashes"), lineCap=o.get("lineCap", 0),
              fill_opacity=float(m.get("fill_opacity", 0.25)) if fill else 1)
        out = b if out is None else out | b
    return n, out


POLY = {
    "triangle": [(0, -1), (0.866, 0.5), (-0.866, 0.5)],
    "square": [(-0.707, -0.707), (0.707, -0.707), (0.707, 0.707), (-0.707, 0.707)],
    "diamond": [(0, -1), (1, 0), (0, 1), (-1, 0)],
    "star": [(math.sin(i * math.pi / 5) * (1 if i % 2 == 0 else 0.42),
              -math.cos(i * math.pi / 5) * (1 if i % 2 == 0 else 0.42)) for i in range(10)],
    "cross": None, "check": None,
}
SHAPE_ALIAS = {"ellipse": "circle", "rect": "square", "네모": "square", "세모": "triangle",
               "동그라미": "circle", "마름모": "diamond", "별": "star", "x": "cross"}


def do_shape(ctx, m, page_no):
    """동그라미·세모·네모·마름모·별·가위표·체크.
    at(점)+size면 그 자리에 작은 기호로, find(구절)면 그 구절을 둘러싼다."""
    kind = m.get("shape", m.get("type"))
    kind = SHAPE_ALIAS.get(kind, kind)
    if kind not in POLY and kind != "circle":
        raise SpecError(f"알 수 없는 도형 {kind!r} (가능: circle, triangle, square, diamond, star, cross, check)")
    o = stroke_opts(m)
    fill = fill_of(m)
    fop = float(m.get("fill_opacity", 1.0 if m.get("fill") is True else 0.3)) if fill else 1.0
    ang = math.radians(float(m.get("angle", 0)))
    if "at" in m:
        n, cx, cy, _ = ctx.loc.point(m["at"], page_no)
        s = float(m.get("size", 9))
        rx = ry = s / 2
    else:
        n, r = ctx.loc.rect(m.get("anchor", m), page_no)
        pad = float(m.get("pad", 2))
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if kind == "circle":
            rx, ry = r.width / 2 + pad + r.height * 0.22, r.height / 2 * 1.12 + pad
            if m.get("round"):
                rx = ry = max(rx, ry)
        elif kind == "square":
            rx, ry = (r.width / 2 + pad) * 1.414, (r.height / 2 + pad) * 1.414
        elif kind == "triangle":
            rx, ry = r.width * 0.95 + pad * 2, r.height * 1.25 + pad
            cy += r.height * 0.12
        else:
            rx, ry = r.width / 2 * 1.5 + pad * 2, r.height / 2 * 1.9 + pad
    page = ctx.doc[n - 1]

    def tr(px, py):
        x, y = px * rx, py * ry
        return (cx + x * math.cos(ang) + y * math.sin(ang), cy - x * math.sin(ang) + y * math.cos(ang))

    if kind == "circle":
        sh = page.new_shape()
        k = KAPPA
        pts = [(1, 0), (1, k), (k, 1), (0, 1), (-k, 1), (-1, k), (-1, 0),
               (-1, -k), (-k, -1), (0, -1), (k, -1), (1, -k), (1, 0)]
        for i in range(0, 12, 3):
            sh.draw_bezier(P(tr(*pts[i])), P(tr(*pts[i + 1])), P(tr(*pts[i + 2])), P(tr(*pts[i + 3])))
        sh.finish(color=o["color"], fill=fill, width=o["width"], dashes=o.get("dashes"),
                  lineCap=o.get("lineCap", 0), closePath=True, fill_opacity=fop)
        sh.commit()
    elif kind == "cross":
        for a, b in (((-0.75, -0.75), (0.75, 0.75)), ((-0.75, 0.75), (0.75, -0.75))):
            page.draw_line(tr(*a), tr(*b), color=o["color"], width=max(o["width"], 1.0), lineCap=1)
    elif kind == "check":
        page.draw_polyline([tr(-0.8, 0.05), tr(-0.25, 0.7), tr(0.85, -0.75)], color=o["color"],
                           width=max(o["width"], 1.0), lineCap=1, lineJoin=1)
    else:
        page.draw_polyline([tr(*p) for p in POLY[kind]], color=o["color"], fill=fill,
                           width=o["width"], dashes=o.get("dashes"), closePath=True,
                           fill_opacity=fop, lineJoin=1)
    out = pymupdf.Rect(cx - rx, cy - ry, cx + rx, cy + ry)
    if m.get("text"):
        t = dict(m)
        t.pop("rotate", None)
        if m.get("fill") is True and "text_color" not in m:
            t["text_color"] = "white"
        t.setdefault("size", min(rx, ry) * 1.15 if "at" in m else 8.5)
        draw_note_text(ctx.fonts, page, t, cx, cy, "center")
    return n, out


# ---------------------------------------------------------------- 선·화살표

def resolve_ends(ctx, m, page_no):
    """from/to, 또는 from(또는 at=가운데)+angle/dir+length → (쪽, 시작점, 끝점)."""
    loc = ctx.loc
    if "to" in m:
        if "from" not in m:
            raise SpecError("to가 있으면 from도 필요함")
        f, t = m["from"], m["to"]
        fa, ta = loc.is_auto(f), loc.is_auto(t)
        if fa and ta:
            n, fr = loc.rect(f, page_no)
            n2, trc = loc.rect(t, page_no)
            fc = ((fr.x0 + fr.x1) / 2, (fr.y0 + fr.y1) / 2)
            tc = ((trc.x0 + trc.x1) / 2, (trc.y0 + trc.y1) / 2)
            _, x0, y0 = loc.edge_toward(f, tc, page_no)
            _, x1, y1 = loc.edge_toward(t, fc, page_no)
        elif fa:
            n2, x1, y1, _ = loc.point(t, page_no)
            n, x0, y0 = loc.edge_toward(f, (x1, y1), page_no)
        elif ta:
            n, x0, y0, _ = loc.point(f, page_no)
            n2, x1, y1 = loc.edge_toward(t, (x0, y0), page_no)
        else:
            n, x0, y0, _ = loc.point(f, page_no)
            n2, x1, y1, _ = loc.point(t, page_no)
        if n != n2:
            raise SpecError("선의 양 끝이 서로 다른 쪽에 있음")
        return n, (x0, y0), (x1, y1)
    if "angle" in m:
        deg = float(m["angle"])
    elif "dir" in m:
        if m["dir"] not in DIRS:
            raise SpecError(f"dir 값을 읽을 수 없음: {m['dir']!r} (가능: {', '.join(list(DIRS)[:8])})")
        deg = DIRS[m["dir"]]
    else:
        raise SpecError("to, 또는 angle/dir(+length)이 필요함")
    length = float(m.get("length", 20))
    vx, vy = math.cos(math.radians(deg)) * length, -math.sin(math.radians(deg)) * length
    if "at" in m:  # at은 화살표의 가운데
        n, cx, cy, _ = loc.point(m["at"], page_no)
        return n, (cx - vx / 2, cy - vy / 2), (cx + vx / 2, cy + vy / 2)
    if "from" not in m:
        raise SpecError("from(시작점)이나 at(가운데 점)이 필요함")
    f = m["from"]
    if loc.is_auto(f):
        n, r = loc.rect(f, page_no)
        c = ((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        n, x0, y0 = loc.edge_toward(f, (c[0] + vx * 100, c[1] + vy * 100), page_no)
    else:
        n, x0, y0, _ = loc.point(f, page_no)
    return n, (x0, y0), (x0 + vx, y0 + vy)


def draw_connector(ctx, page, p0, p1, m, default_head="none"):
    """두 점 사이의 선/화살표를 그린다. 직선·꺾은선(via)·곡선(curve)·굵은 화살표(block)."""
    o = stroke_opts(m)
    head = m.get("head", default_head)
    hs = float(m.get("head_size", 4.5))
    hstyle = m.get("head_style", "fill")
    sh_ = float(m.get("shorten", 0))
    if sh_:
        ux, uy = unit(p0, p1)
        p0 = (p0[0] + ux * sh_, p0[1] + uy * sh_)
        p1 = (p1[0] - ux * sh_, p1[1] - uy * sh_)
    mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    box = pymupdf.Rect(min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1]))

    if m.get("block"):  # 굵은 화살표(⇨)
        th = float(m.get("thickness", 7))
        ux, uy = unit(p0, p1)
        nx, ny = -uy, ux
        hl = min(th * 1.1, math.hypot(p1[0] - p0[0], p1[1] - p0[1]) * 0.6)
        bx, by = p1[0] - ux * hl, p1[1] - uy * hl
        pts = [(p0[0] + nx * th / 2, p0[1] + ny * th / 2), (bx + nx * th / 2, by + ny * th / 2),
               (bx + nx * th, by + ny * th), p1, (bx - nx * th, by - ny * th),
               (bx - nx * th / 2, by - ny * th / 2), (p0[0] - nx * th / 2, p0[1] - ny * th / 2)]
        fill = fill_of(m, default=None)
        page.draw_polyline(pts, color=o["color"], fill=fill if fill else o["color"],
                           width=o["width"], closePath=True,
                           fill_opacity=float(m.get("fill_opacity", 0.25 if not m.get("fill") else 1.0)),
                           lineJoin=1)
        box = pymupdf.Rect(box.x0 - th, box.y0 - th, box.x1 + th, box.y1 + th)
    elif m.get("curve"):
        c = float(m["curve"])
        ux, uy = unit(p0, p1)
        q = (mid[0] + uy * c, mid[1] - ux * c)  # 진행 방향의 왼쪽으로 볼록
        c1 = (p0[0] + (q[0] - p0[0]) * 2 / 3, p0[1] + (q[1] - p0[1]) * 2 / 3)
        c2 = (p1[0] + (q[0] - p1[0]) * 2 / 3, p1[1] + (q[1] - p1[1]) * 2 / 3)
        page.draw_bezier(p0, c1, c2, p1, **o)
        if head in ("end", "both"):
            arrow_head(page, p1, q, o["color"], hs, hstyle, o["width"])
        if head in ("start", "both"):
            arrow_head(page, p0, q, o["color"], hs, hstyle, o["width"])
        mid = ((p0[0] + 2 * q[0] + p1[0]) / 4, (p0[1] + 2 * q[1] + p1[1]) / 4)
        box |= pymupdf.Rect(q[0] - 1, q[1] - 1, q[0] + 1, q[1] + 1)
    else:
        pts = [p0]
        via = m.get("via")  # 꺾은선: "h"=가로 먼저, "v"=세로 먼저
        if via == "h":
            pts.append((p1[0], p0[1]))
        elif via == "v":
            pts.append((p0[0], p1[1]))
        pts.append(p1)
        page.draw_polyline(pts, **o)
        if m.get("double_line"):
            ux, uy = unit(p0, p1)
            page.draw_line((p0[0] - uy * 2, p0[1] + ux * 2), (p1[0] - uy * 2, p1[1] + ux * 2), **o)
        if head in ("end", "both"):
            arrow_head(page, pts[-1], pts[-2], o["color"], hs, hstyle, o["width"])
        if head in ("start", "both"):
            arrow_head(page, pts[0], pts[1], o["color"], hs, hstyle, o["width"])
    if m.get("text"):
        ux, uy = unit(p0, p1)
        default_at = "top-center" if abs(ux) >= abs(uy) else "right"
        box |= draw_note_text(ctx.fonts, page, m, mid[0], mid[1], m.get("text_at", default_at))
    return box


def do_line(ctx, m, page_no, head="none"):
    n, p0, p1 = resolve_ends(ctx, m, page_no)
    return n, draw_connector(ctx, ctx.doc[n - 1], p0, p1, m, default_head=head)


def do_bracket(ctx, m, page_no):
    """묶음선. side: left/right(여러 줄 묶기), top/bottom(한 줄 안의 구절 묶기).
    shape: square(꺾쇠) / curly(중괄호) / round(둥근 괄호)."""
    n, r1 = ctx.loc.rect(m["from"], page_no)
    n2, r2 = ctx.loc.rect(m.get("to", m["from"]), page_no)
    if n != n2:
        raise SpecError("묶음선의 시작과 끝이 서로 다른 쪽에 있음")
    page = ctx.doc[n - 1]
    side = m.get("side", "right")
    if side not in ("left", "right", "top", "bottom"):
        raise SpecError("bracket의 side는 left, right, top, bottom 중 하나")
    vert = side in ("left", "right")
    sign = 1 if side in ("right", "bottom") else -1
    gap, depth = float(m.get("gap", 6 if vert else 2)), float(m.get("depth", 6 if vert else 4))
    if vert:
        a0, a1 = sorted([(r1.y0 + r1.y1) / 2, (r2.y0 + r2.y1) / 2])
        if m.get("span") == "full" or a0 == a1:
            a0, a1 = min(r1.y0, r2.y0), max(r1.y1, r2.y1)
        if "x" in m:
            inner = float(m["x"]) - sign * depth
        else:
            edge = ctx.loc.text_edge(n, a0, a1, side)
            if edge is None:
                edge = max(r1.x1, r2.x1) if side == "right" else min(r1.x0, r2.x0)
            inner = edge + sign * gap
    else:
        a0, a1 = min(r1.x0, r2.x0), max(r1.x1, r2.x1)
        edge = max(r1.y1, r2.y1) if side == "bottom" else min(r1.y0, r2.y0)
        inner = float(m["y"]) - sign * depth if "y" in m else edge + sign * gap

    def pt(t, off):  # t: 묶는 방향 좌표, off: 본문 쪽 끝에서 바깥으로 나간 거리
        return (inner + sign * off, t) if vert else (t, inner + sign * off)

    o = stroke_opts(m)
    shape = m.get("shape", "square")
    am = (a0 + a1) / 2
    nub = float(m.get("nub", 4))
    if shape == "curly":
        q = min(depth / 2, (a1 - a0) / 4)
        h = depth / 2
        sh = page.new_shape()
        sh.draw_bezier(P(pt(a0, 0)), P(pt(a0, h)), P(pt(a0, h)), P(pt(a0 + q, h)))
        sh.draw_line(P(pt(a0 + q, h)), P(pt(am - q, h)))
        sh.draw_bezier(P(pt(am - q, h)), P(pt(am, h)), P(pt(am, h)), P(pt(am, depth)))
        sh.draw_bezier(P(pt(am, depth)), P(pt(am, h)), P(pt(am, h)), P(pt(am + q, h)))
        sh.draw_line(P(pt(am + q, h)), P(pt(a1 - q, h)))
        sh.draw_bezier(P(pt(a1 - q, h)), P(pt(a1, h)), P(pt(a1, h)), P(pt(a1, 0)))
        sh.finish(color=o["color"], width=o["width"], closePath=False)
        sh.commit()
        nub = 0
    elif shape == "round":
        c = depth / 0.75
        s = (a1 - a0) * 0.12
        page.draw_bezier(pt(a0, 0), pt(a0 + s, c), pt(a1 - s, c), pt(a1, 0), **o)
        nub = 0
    else:
        page.draw_polyline([pt(a0, 0), pt(a0, depth), pt(a1, depth), pt(a1, 0)], **o)
    p_in0, p_out1 = pt(a0, 0), pt(a1, depth)
    out = pymupdf.Rect(min(p_in0[0], p_out1[0]), min(p_in0[1], p_out1[1]),
                       max(p_in0[0], p_out1[0]), max(p_in0[1], p_out1[1]))
    if m.get("text"):
        if nub:
            page.draw_line(pt(am, depth), pt(am, depth + nub), **o)
        tx, ty = pt(am, depth + nub)
        at = side if vert else f"{side}-center"
        out |= draw_note_text(ctx.fonts, page, m, tx, ty, at)
    return n, out


def do_note(ctx, m, page_no):
    n, x, y, at = ctx.loc.point(m["at"], page_no)
    page = ctx.doc[n - 1]
    return n, draw_note_text(ctx.fonts, page, m, x, y, at)


# ---------------------------------------------------------------- 표

def norm_cell(c):
    d = dict(c) if isinstance(c, dict) else {"text": "" if c is None else str(c)}
    d.setdefault("text", "")
    d["colspan"] = int(d.get("colspan", 1))
    d["rowspan"] = int(d.get("rowspan", 1))
    return d


def do_table(ctx, m, page_no):
    n = int(m.get("page", page_no))
    page = ctx.doc[n - 1]
    fonts = ctx.fonts
    occ, cells = set(), []
    for r_i, row in enumerate(m["rows"]):
        c_i = 0
        for raw in row:
            while (r_i, c_i) in occ:
                c_i += 1
            cell = norm_cell(raw)
            for rr in range(r_i, r_i + cell["rowspan"]):
                for cc in range(c_i, c_i + cell["colspan"]):
                    occ.add((rr, cc))
            cells.append((r_i, c_i, cell))
            c_i += cell["colspan"]
    if not occ:
        raise SpecError("표에 칸이 없음")
    nrow = max(r for r, _ in occ) + 1
    ncol = max(c for _, c in occ) + 1
    x, y, width = float(m["x"]), float(m["y"]), float(m["width"])
    ratios = m.get("cols") or ([0.2, 0.8] if ncol == 2 else [1] * ncol)
    if len(ratios) != ncol:
        raise SpecError(f"표의 cols 개수({len(ratios)})와 열 개수({ncol})가 다름")
    total = float(sum(ratios))
    colw = [width * r / total for r in ratios]
    colx = [x]
    for w_ in colw:
        colx.append(colx[-1] + w_)
    size = float(m.get("size", 9.5))
    pad = float(m.get("pad", 5))
    pitch = size * float(m.get("leading", 1.55))
    font = fonts.get(m.get("font", "note"))
    line_c = rgb(m.get("color"), "#3f7f9f")
    text_c = rgb(m.get("text_color"), "#222222")
    head_fill = rgb(m.get("header_fill"), "#d6e4ee")
    header_col = m.get("header_col", ncol == 2)
    header_row = m.get("header_row", False)
    aligns = m.get("aligns") or []
    bw = float(m.get("line_width", m.get("width_line", 0.8)))
    rad = float(m.get("radius", 5))

    top = y
    if m.get("title"):  # 왼쪽 위 꼬리표
        ts = float(m.get("title_size", size))
        tw_ = fonts.width(m["title"], font, ts) + pad * 3
        th = ts + pad * 1.6
        tc = rgb(m.get("title_fill"), "navy")
        rrect(page, (x, y, x + tw_, y + th), (rad, rad, 0, 0), color=tc, fill=tc, width=0.1)
        fonts.draw(page, x + pad * 1.5, y + pad * 0.8, m["title"], font, ts, rgb("white"), bold=True)
        top = y + th

    def is_head(r_i, c_i, cell):
        if "head" in cell:
            return bool(cell["head"])
        return bool((header_col and c_i == 0) or (header_row and r_i == 0))

    laid = []
    rowh = [float(m.get("min_row", size + 2 * pad))] * nrow
    for r_i, c_i, cell in cells:
        w_ = colx[c_i + cell["colspan"]] - colx[c_i]
        csize = float(cell.get("size", size))
        cpitch = pitch * csize / size
        lines = wrap(fonts, cell["text"], font, csize, w_ - 2 * pad, m.get("wrap", "char"))
        need = len(lines) * cpitch - (cpitch - csize) + 2 * pad
        laid.append((r_i, c_i, cell, lines, need, csize, cpitch))
        if cell["rowspan"] == 1:
            rowh[r_i] = max(rowh[r_i], need)
    for r_i, c_i, cell, lines, need, _, _ in laid:
        if cell["rowspan"] > 1:
            have = sum(rowh[r_i:r_i + cell["rowspan"]])
            if need > have:
                rowh[r_i + cell["rowspan"] - 1] += need - have
    rowy = [top]
    for h in rowh:
        rowy.append(rowy[-1] + h)
    bottom = rowy[-1]
    tl_rad = 0 if m.get("title") else rad

    inner = stroke_opts({"style": m.get("inner_style"), "width": bw * 0.6})
    inner["color"] = line_c
    show_rows = m.get("row_lines", m.get("inner", True))
    show_cols = m.get("col_lines", m.get("inner", True))
    for r_i, c_i, cell, lines, need, csize, cpitch in laid:
        r1, c1 = r_i + cell["rowspan"], c_i + cell["colspan"]
        rect = pymupdf.Rect(colx[c_i], rowy[r_i], colx[c1], rowy[r1])
        head = is_head(r_i, c_i, cell)
        fill = rgb(cell["fill"]) if cell.get("fill") else (head_fill if head else None)
        if fill:
            radii = (tl_rad if (r_i == 0 and c_i == 0) else 0,
                     rad if (r_i == 0 and c1 == ncol) else 0,
                     rad if (r1 == nrow and c1 == ncol) else 0,
                     rad if (r1 == nrow and c_i == 0) else 0)
            rrect(page, rect, radii, color=None, fill=fill, width=0)
        align = cell.get("align") or (aligns[c_i] if c_i < len(aligns) and not head else None) \
            or ("center" if head else "left")
        block_h = len(lines) * cpitch - (cpitch - csize)
        valign = cell.get("valign", "center")
        ty = {"top": rect.y0 + pad, "bottom": rect.y1 - pad - block_h}.get(
            valign, rect.y0 + (rect.height - block_h) / 2)
        color = rgb(cell["color"]) if cell.get("color") else text_c
        bold = cell.get("bold", head and m.get("header_bold", True))
        for i, (s, ind) in enumerate(lines):
            lw = fonts.width(s, font, csize)
            if align == "center":
                tx = rect.x0 + (rect.width - lw) / 2
            elif align == "right":
                tx = rect.x1 - pad - lw
            else:
                tx = rect.x0 + pad + ind
            fonts.draw(page, tx, ty + i * cpitch, s, font, csize, color, bold=bool(bold))
        if cell.get("diagonal"):
            page.draw_line(rect.tl, rect.br, color=line_c, width=bw * 0.6)
        if m.get("id"):
            ctx.loc.ids[f"{m['id']}.r{r_i + 1}c{c_i + 1}"] = (n, pymupdf.Rect(rect))
    for r_i, c_i, cell, *_ in laid:
        r1, c1 = r_i + cell["rowspan"], c_i + cell["colspan"]
        if show_cols and c1 < ncol:
            page.draw_line((colx[c1], rowy[r_i]), (colx[c1], rowy[r1]), **inner)
        if show_rows and r1 < nrow:
            page.draw_line((colx[c_i], rowy[r1]), (colx[c1], rowy[r1]), **inner)
    if m.get("border", True):
        ob = stroke_opts({"style": m.get("border_style"), "width": bw})
        rrect(page, (x, top, x + width, bottom), (tl_rad, rad, rad, rad), color=line_c,
              width=ob["width"], dashes=ob.get("dashes"), lineCap=ob.get("lineCap", 0))
    return n, pymupdf.Rect(x, y, x + width, bottom)


# ---------------------------------------------------------------- 글상자·흐름도

def box_layout(fonts, item, width, d):
    font = fonts.get(d.get("font", "note"))
    size, pad = float(d.get("size", 9.5)), float(d.get("pad", 6))
    pitch = size * float(d.get("leading", 1.5))
    title = item.get("title")
    t_lines = wrap(fonts, title, font, size, width - 2 * pad) if title else []
    b_lines = wrap(fonts, item.get("text", ""), font, size, width - 2 * pad, d.get("wrap", "char")) \
        if item.get("text") else []
    th = (len(t_lines) * pitch - (pitch - size) + pad * 1.4) if t_lines else 0.0
    bh = (len(b_lines) * pitch - (pitch - size) + 2 * pad) if b_lines else 0.0
    return {"font": font, "size": size, "pad": pad, "pitch": pitch, "t": t_lines, "b": b_lines,
            "th": th, "bh": bh, "h": max(th + bh, float(item.get("height", d.get("height", 0))))}


def box_draw(ctx, page, rect, lay, item, d):
    fonts = ctx.fonts
    rad = float(item.get("radius", d.get("radius", 5)))
    merged = {**d, **item}
    o = stroke_opts({**merged, "width": merged.get("line_width", 0.7)}, default_color="#3f7f9f")
    fill = fill_of(merged)
    text_c = rgb(merged.get("text_color"), "#222222")
    if fill:
        rrect(page, rect, (rad,) * 4, fill=fill, fill_opacity=float(merged.get("fill_opacity", 1)))
    y = rect.y0
    if lay["t"]:
        hf = rgb(merged.get("header_fill"), "#d6e4ee")
        only_title = not lay["b"]
        hrect = pymupdf.Rect(rect.x0, rect.y0, rect.x1, rect.y1 if only_title else rect.y0 + lay["th"])
        rrect(page, hrect, (rad, rad, rad if only_title else 0, rad if only_title else 0), fill=hf)
        block = len(lay["t"]) * lay["pitch"] - (lay["pitch"] - lay["size"])
        ty = hrect.y0 + (hrect.height - block) / 2
        for i, (s, _) in enumerate(lay["t"]):
            lw = fonts.width(s, lay["font"], lay["size"])
            fonts.draw(page, rect.x0 + (rect.width - lw) / 2, ty + i * lay["pitch"], s,
                       lay["font"], lay["size"], text_c, bold=True)
        if not only_title:
            page.draw_line((rect.x0, hrect.y1), (rect.x1, hrect.y1), color=o["color"], width=o["width"] * 0.7)
        y = hrect.y1
    if lay["b"]:
        align = merged.get("align", "center")
        block = len(lay["b"]) * lay["pitch"] - (lay["pitch"] - lay["size"])
        ty = y + (rect.y1 - y - block) / 2
        for i, (s, ind) in enumerate(lay["b"]):
            lw = fonts.width(s, lay["font"], lay["size"])
            if align == "center":
                tx = rect.x0 + (rect.width - lw) / 2
            elif align == "right":
                tx = rect.x1 - lay["pad"] - lw
            else:
                tx = rect.x0 + lay["pad"] + ind
            fonts.draw(page, tx, ty + i * lay["pitch"], s, lay["font"], lay["size"], text_c,
                       bold=bool(merged.get("bold")))
    if merged.get("border", True):
        rrect(page, rect, (rad,) * 4, color=o["color"], width=o["width"], dashes=o.get("dashes"),
              lineCap=o.get("lineCap", 0))


def do_textbox(ctx, m, page_no):
    n = int(m.get("page", page_no))
    page = ctx.doc[n - 1]
    width = float(m["width"])
    lay = box_layout(ctx.fonts, m, width, m)
    if "at" in m:  # at은 상자의 가운데
        _, cx, cy, _ = ctx.loc.point(m["at"], page_no)
        x, y = cx - width / 2, cy - lay["h"] / 2
    else:
        x, y = float(m["x"]), float(m["y"])
    rect = pymupdf.Rect(x, y, x + width, y + lay["h"])
    box_draw(ctx, page, rect, lay, m, {})
    return n, rect


def do_flow(ctx, m, page_no):
    """상자를 가로(h)나 세로(v)로 늘어놓고 화살표로 잇는다(시상 전개, 구성 단계 등)."""
    n = int(m.get("page", page_no))
    page = ctx.doc[n - 1]
    items = [dict(it) if isinstance(it, dict) else {"text": str(it)} for it in m["items"]]
    if not items:
        raise SpecError("flow의 items가 비어 있음")
    k = len(items)
    x, y, width = float(m["x"]), float(m["y"]), float(m["width"])
    horiz = m.get("direction", "h") in ("h", "가로")
    gap = float(m.get("gap", 20 if horiz else 16))
    kind = m.get("connector", "arrow")
    conn = {kk: v for kk, v in m.items() if kk in ("color", "style", "head_size", "head_style")}
    conn["width"] = m.get("line_width", 0.7)
    conn.update(m.get("connector_style") or {})
    labels = m.get("labels") or []
    rects = []
    if horiz:
        bw = (width - gap * (k - 1)) / k
        lays = [box_layout(ctx.fonts, it, bw, m) for it in items]
        h = max(l["h"] for l in lays)
        for i in range(k):
            rects.append(pymupdf.Rect(x + i * (bw + gap), y, x + i * (bw + gap) + bw, y + h))
    else:
        lays = [box_layout(ctx.fonts, it, width, m) for it in items]
        cy = y
        for l in lays:
            rects.append(pymupdf.Rect(x, cy, x + width, cy + l["h"]))
            cy += l["h"] + gap
    for i, (r, l, it) in enumerate(zip(rects, lays, items)):
        box_draw(ctx, page, r, l, it, m)
        if m.get("id"):
            ctx.loc.ids[f"{m['id']}.{i + 1}"] = (n, pymupdf.Rect(r))
    out = pymupdf.Rect(rects[0])
    for r in rects[1:]:
        out |= r
    if kind != "none":
        for i in range(k - 1):
            a, b = rects[i], rects[i + 1]
            if horiz:
                p0, p1 = (a.x1 + 3, (a.y0 + a.y1) / 2), (b.x0 - 3, (b.y0 + b.y1) / 2)
            else:
                p0, p1 = ((a.x0 + a.x1) / 2, a.y1 + 3), ((b.x0 + b.x1) / 2, b.y0 - 3)
            c = dict(conn)
            if kind == "block":
                c["block"] = True
                c.setdefault("thickness", 6)
            if i < len(labels) and labels[i]:
                c["text"] = labels[i]
                c.setdefault("size", 8)
            head = {"arrow": "end", "both": "both", "line": "none", "block": "end"}.get(kind, "end")
            out |= draw_connector(ctx, page, p0, p1, c, default_head=head)
    return n, out


MARKS = {
    "underline": do_underline,
    "strike": do_strike,
    "highlight": do_highlight,
    "dots": do_dots,
    "box": do_box,
    "line": do_line,
    "arrow": lambda c, m, p: do_line(c, m, p, head="end"),
    "bracket": do_bracket,
    "note": do_note,
    "table": do_table,
    "textbox": do_textbox,
    "flow": do_flow,
    "shape": do_shape,
    "circle": do_shape, "ellipse": do_shape, "triangle": do_shape, "square": do_shape,
    "diamond": do_shape, "star": do_shape, "cross": do_shape, "check": do_shape,
}


# ---------------------------------------------------------------- 본문 쓰기

def do_block(ctx, b):
    """본문 줄 쓰기. 빈 문자열은 연 구분."""
    n = int(b.get("page", 1))
    page = ctx.doc[n - 1]
    fonts = ctx.fonts
    font = fonts.get(b.get("font", "body"))
    size = float(b.get("size", 12))
    pitch = size * float(b.get("leading", 2.4))
    blank = size * float(b.get("blank", 1.0))
    color = rgb(b.get("color"), "#111111")
    x, y = float(b["x"]), float(b["y"])
    for raw in b["lines"]:
        if raw == "":
            y += blank
            continue
        parts = [raw]
        if b.get("width"):
            parts = [s for s, _ in wrap(fonts, raw, font, size, float(b["width"]), b.get("wrap", "word"))]
        for s in parts:
            fonts.draw(page, x, y, s, font, size, color, bold=bool(b.get("bold")))
            y += pitch
    return n, y


class Ctx:
    pass


def render(spec, spec_dir, preview_dpi):
    def path(p):
        return p if os.path.isabs(p) else os.path.join(spec_dir, p)

    out = spec.get("output")
    if not out:
        raise SpecError("output(저장할 PDF 경로)이 필요함")
    out = path(out)
    ctx = Ctx()
    ctx.fonts = Fonts({k: path(v) for k, v in (spec.get("fonts") or {}).items()})
    if spec.get("source"):
        src = path(spec["source"])
        if os.path.abspath(src) == os.path.abspath(out):
            raise SpecError("output이 source와 같음: 원본을 덮어쓰지 않도록 다른 이름을 줄 것")
        ctx.doc = pymupdf.open(src)
    else:
        new = spec.get("new") or {}
        ctx.doc = pymupdf.open()
        for _ in range(int(new.get("pages", 1))):
            ctx.doc.new_page(width=float(new.get("width", 595)), height=float(new.get("height", 842)))

    report = []
    for i, b in enumerate(spec.get("blocks", [])):
        try:
            n, end_y = do_block(ctx, b)
        except SpecError as e:
            raise SpecError(f"blocks[{i}]: {e}")
        except KeyError as e:
            raise SpecError(f"blocks[{i}]: 필요한 항목 {e} 없음")
        report.append({"block": i, "page": n, "next_y": round(end_y, 1)})

    ctx.loc = Locator(pymupdf.open("pdf", ctx.doc.tobytes()))
    for i, m in enumerate(spec.get("marks", [])):
        kind = m.get("type")
        if kind not in MARKS:
            raise SpecError(f"marks[{i}]: 알 수 없는 type {kind!r} (가능: {', '.join(MARKS)})")
        try:
            n, r = MARKS[kind](ctx, m, int(m.get("page", 1)))
        except SpecError as e:
            raise SpecError(f"marks[{i}] ({kind}): {e}")
        except KeyError as e:
            raise SpecError(f"marks[{i}] ({kind}): 필요한 항목 {e} 없음")
        if m.get("id"):
            ctx.loc.ids[m["id"]] = (n, pymupdf.Rect(r))
        pr = ctx.doc[n - 1].rect
        item = {"mark": i, "type": kind, "page": n, "rect": [round(v, 1) for v in r]}
        if m.get("id"):
            item["id"] = m["id"]
        if r.x0 < 0 or r.y0 < 0 or r.x1 > pr.width or r.y1 > pr.height:
            item["warning"] = "쪽 밖으로 나감"
        report.append(item)

    try:
        ctx.doc.subset_fonts()
    except Exception as e:  # fontTools 없으면 글꼴 전체가 들어가 파일이 커질 뿐
        report.append({"note": f"글꼴 부분 포함 생략({type(e).__name__})"})
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    ctx.doc.save(out, garbage=3, deflate=True)
    previews = []
    if preview_dpi:
        base = os.path.splitext(out)[0]
        touched = sorted({it["page"] for it in report if "page" in it}) or [1]
        for n in touched:
            p = f"{base}_p{n}.png"
            ctx.doc[n - 1].get_pixmap(dpi=preview_dpi).save(p)
            previews.append(p)
    return {"output": out, "previews": previews, "items": report}


def inspect(pdf, only_page):
    doc = pymupdf.open(pdf)
    for n, page in enumerate(doc, 1):
        if only_page and n != only_page:
            continue
        print(f"== {n}쪽 ({page.rect.width:.0f} x {page.rect.height:.0f} pt)")
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                t = "".join(s["text"] for s in ln["spans"])
                if t.strip():
                    x0, y0, x1, y1 = ln["bbox"]
                    sz = ln["spans"][0]["size"]
                    print(f"[{x0:6.1f},{y0:6.1f},{x1:6.1f},{y1:6.1f}] {sz:4.1f}pt  {t}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("inspect", help="PDF의 줄별 글자와 좌표를 보여 준다")
    a.add_argument("pdf")
    a.add_argument("--page", type=int)
    r = sub.add_parser("render", help="명세대로 그려 PDF와 확인용 그림을 만든다")
    r.add_argument("spec")
    r.add_argument("--preview-dpi", type=int, default=110, help="0이면 확인용 그림 생략")
    args = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):  # 윈도우 콘솔(cp949)에서도 한글·기호가 깨지지 않게
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    try:
        if args.cmd == "inspect":
            inspect(args.pdf, args.page)
        else:
            with open(args.spec, encoding="utf-8") as f:
                spec = json.load(f)
            res = render(spec, os.path.dirname(os.path.abspath(args.spec)), args.preview_dpi)
            print(json.dumps(res, ensure_ascii=False, indent=1))
    except SpecError as e:
        print(f"명세 오류: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
