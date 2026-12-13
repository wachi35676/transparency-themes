"""Builds themes/transparency-themes.json: Windows backdrop materials, each in dark and light.

Run from the repository root:  python tools/build.py

Every theme shares one palette (Windows 11 Fluent colours for the UI, one syntax palette per
appearance). Only the window material and the tint painted over it change between themes.
The tints match the desktop apps these materials come from (Glass and Frosted are the exact values).
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "themes" / "transparency-themes.json"

# ---- materials ---------------------------------------------------------------------------------
# appearance: what Zed asks Windows for ("background.appearance").
# tint: painted over the material as the window background (RGBA hex), for dark and light.
#
# Mica and Mica Alt are the real Windows materials. Windows picks their light or dark shade from the
# Windows colour setting, not from the theme, so they get a thin tint that keeps text readable when
# the two disagree.
# Acrylic cannot be requested by a theme, so it is a blur with a tint close to Windows' Acrylic.
MICA = [
    ("Mica", "mica_backdrop", "#20202033", "#f3f3f340"),
    ("Mica Alt", "mica_alt_backdrop", "#20202033", "#f3f3f340"),
]
MATERIALS = [
    ("Acrylic", "blurred", "#2c2c2c8c", "#fcfcfca6"),
    ("Glass", "blurred", "#1c1e2040", "#f3f3f355"),
    ("Frosted", "blurred", "#1c1e20a6", "#f3f3f3b8"),
    ("Solid", "opaque", "#202020", "#f3f3f3"),
]

# Zed reads mica_backdrop and mica_alt_backdrop since September 2026, but the zed-extension tool that
# the extension registry checks themes with is older and rejects them, so a theme file containing
# them cannot be published yet. Turn this on once the registry's tool accepts them.
# Locally, `python tools/build.py --mica` writes all six materials for trying them in Zed.
INCLUDE_MICA = False

CLEAR = "#00000000"

# ---- palettes ----------------------------------------------------------------------------------
DARK = {
    "text": "#ffffff",
    "text.muted": "#ffffffb3",
    "text.placeholder": "#ffffff73",
    "text.disabled": "#ffffff5c",
    "accent": "#60cdff",
    "accent.fill": "#60cdff40",
    "accent.soft": "#60cdff26",
    "hover": "#ffffff0f",
    "active": "#ffffff17",
    "selected": "#ffffff1a",
    "stroke": "#ffffff14",
    "stroke.strong": "#ffffff2e",
    "popup": "#2c2c2c",
    "card": "#ffffff0d",
    "line": "#ffffff08",
    "red": "#ff99a4",
    "green": "#6ccb5f",
    "yellow": "#fce100",
    "orange": "#ffb86b",
    "blue": "#60cdff",
    "magenta": "#f28fad",
    "cyan": "#6fe3c8",
    "red.fill": "#ff99a426",
    "green.fill": "#6ccb5f26",
    "yellow.fill": "#fce10026",
    "orange.fill": "#ffb86b26",
    "blue.fill": "#60cdff26",
    "cursor": "#60cdff",
    "selection": "#60cdff3d",
    "on.color": "#000000e6",
    "players": ["#f28fad", "#6ccb5f", "#ffb86b", "#6fe3c8", "#c4a7ff", "#fce100", "#ff99a4"],
    "accents": ["#60cdff", "#c4a7ff", "#f28fad", "#ffb86b", "#6fe3c8", "#a8e07a"],
    "terminal": {
        "black": "#3b3b3b", "red": "#ff8a8a", "green": "#8fdc72", "yellow": "#f5d76e",
        "blue": "#6cb8ff", "magenta": "#e59ff2", "cyan": "#6fe3c8", "white": "#d6d6d6",
        "bright_black": "#6e6e6e", "bright_red": "#ffadad", "bright_green": "#adeb95",
        "bright_yellow": "#ffe58f", "bright_blue": "#94cdff", "bright_magenta": "#f0bff7",
        "bright_cyan": "#99f0dc", "bright_white": "#ffffff",
    },
    "syntax": {
        "keyword": "#f28fad",
        "function": "#7ccfff",
        "type": "#6fe3c8",
        "string": "#a8e07a",
        "number": "#ffb86b",
        "constant": "#ffb86b",
        "comment": "#8a8f98",
        "variable": "#ffffffe6",
        "property": "#c9d7ff",
        "parameter": "#ffd9b0",
        "attribute": "#c4a7ff",
        "tag": "#f28fad",
        "operator": "#ffffffb3",
        "punctuation": "#ffffff99",
        "escape": "#ffd479",
        "link": "#7ccfff",
    },
}

LIGHT = {
    "text": "#000000e6",
    "text.muted": "#00000099",
    "text.placeholder": "#00000073",
    "text.disabled": "#0000005c",
    "accent": "#005fb8",
    "accent.fill": "#005fb833",
    "accent.soft": "#005fb81f",
    "hover": "#0000000a",
    "active": "#00000012",
    "selected": "#00000012",
    "stroke": "#0000000f",
    "stroke.strong": "#00000029",
    "popup": "#f9f9f9",
    "card": "#ffffff80",
    "line": "#00000008",
    "red": "#c42b1c",
    "green": "#0f7b0f",
    "yellow": "#9d5d00",
    "orange": "#a65400",
    "blue": "#005fb8",
    "magenta": "#b4236b",
    "cyan": "#0e7c6b",
    "red.fill": "#c42b1c1f",
    "green.fill": "#0f7b0f1f",
    "yellow.fill": "#9d5d001f",
    "orange.fill": "#a654001f",
    "blue.fill": "#005fb81f",
    "cursor": "#005fb8",
    "selection": "#005fb833",
    "on.color": "#ffffff",
    "players": ["#b4236b", "#0f7b0f", "#a65400", "#0e7c6b", "#7041c2", "#9d5d00", "#c42b1c"],
    "accents": ["#005fb8", "#7041c2", "#b4236b", "#a65400", "#0e7c6b", "#3b7d16"],
    "terminal": {
        "black": "#1f1f1f", "red": "#c42b1c", "green": "#0f7b0f", "yellow": "#9d5d00",
        "blue": "#005fb8", "magenta": "#9a2b8f", "cyan": "#0e7c6b", "white": "#8a8a8a",
        "bright_black": "#5c5c5c", "bright_red": "#e0453a", "bright_green": "#2a9a2a",
        "bright_yellow": "#b87400", "bright_blue": "#1a7fd9", "bright_magenta": "#b847ac",
        "bright_cyan": "#14998a", "bright_white": "#bdbdbd",
    },
    "syntax": {
        "keyword": "#b4236b",
        "function": "#005fb8",
        "type": "#0e7c6b",
        "string": "#3b7d16",
        "number": "#a65400",
        "constant": "#a65400",
        "comment": "#6b7079",
        "variable": "#000000e6",
        "property": "#2d4aa8",
        "parameter": "#8a4b00",
        "attribute": "#7041c2",
        "tag": "#b4236b",
        "operator": "#000000b3",
        "punctuation": "#00000099",
        "escape": "#9d5d00",
        "link": "#005fb8",
    },
}


def syntax(p):
    s = p["syntax"]

    def c(color, italic=False, weight=None):
        style = {"color": color}
        if italic:
            style["font_style"] = "italic"
        if weight:
            style["font_weight"] = weight
        return style

    return {
        "attribute": c(s["attribute"]),
        "boolean": c(s["constant"]),
        "comment": c(s["comment"]),
        "comment.doc": c(s["comment"]),
        "constant": c(s["constant"]),
        "constructor": c(s["type"]),
        "embedded": c(s["variable"]),
        "emphasis": c(s["variable"], italic=True),
        "emphasis.strong": c(s["variable"], weight=700),
        "enum": c(s["type"]),
        "function": c(s["function"]),
        "function.builtin": c(s["function"]),
        "function.method": c(s["function"]),
        "hint": c(p["text.placeholder"]),
        "keyword": c(s["keyword"]),
        "label": c(s["attribute"]),
        "link_text": c(s["link"]),
        "link_uri": c(s["link"]),
        "number": c(s["number"]),
        "operator": c(s["operator"]),
        "predictive": c(p["text.placeholder"], italic=True),
        "preproc": c(s["keyword"]),
        "primary": c(s["variable"]),
        "property": c(s["property"]),
        "punctuation": c(s["punctuation"]),
        "punctuation.bracket": c(s["punctuation"]),
        "punctuation.delimiter": c(s["punctuation"]),
        "punctuation.list_marker": c(s["keyword"]),
        "punctuation.special": c(s["escape"]),
        "string": c(s["string"]),
        "string.escape": c(s["escape"]),
        "string.regex": c(s["escape"]),
        "string.special": c(s["escape"]),
        "string.special.symbol": c(s["constant"]),
        "tag": c(s["tag"]),
        "text.literal": c(s["string"]),
        "title": c(s["function"], weight=600),
        "type": c(s["type"]),
        "type.builtin": c(s["type"]),
        "variable": c(s["variable"]),
        "variable.parameter": c(s["parameter"]),
        "variable.special": c(s["keyword"]),
        "variant": c(s["type"]),
    }


def style(p, appearance, tint, opaque):
    # In see-through themes, only the window background carries the tint. Everything laid on top
    # stays clear (or a faint fill), so layers don't stack into a darker block.
    surface = tint if opaque else CLEAR
    # Menus, popovers and the command palette float over code, so they are always opaque.
    popup = p["popup"]
    t = p["terminal"]
    s = {
        "background.appearance": appearance,
        "background": tint,
        "surface.background": surface,
        "elevated_surface.background": popup,
        "panel.background": surface,
        "panel.overlay_background": popup,
        "panel.focused_border": p["accent"],
        "panel.indent_guide": p["stroke"],
        "panel.indent_guide_active": p["stroke.strong"],
        "panel.indent_guide_hover": p["accent"],
        "pane.focused_border": CLEAR,
        "pane_group.border": p["stroke"],
        "border": p["stroke"],
        "border.variant": p["stroke"],
        "border.focused": p["accent"],
        "border.selected": p["accent"],
        "border.transparent": CLEAR,
        "border.disabled": p["stroke"],
        "element.background": p["card"],
        "element.hover": p["hover"],
        "element.active": p["active"],
        "element.selected": p["selected"],
        "element.disabled": p["line"],
        "ghost_element.background": CLEAR,
        "ghost_element.hover": p["hover"],
        "ghost_element.active": p["active"],
        "ghost_element.selected": p["selected"],
        "ghost_element.disabled": CLEAR,
        "drop_target.background": p["accent.fill"],
        "text": p["text"],
        "text.muted": p["text.muted"],
        "text.placeholder": p["text.placeholder"],
        "text.disabled": p["text.disabled"],
        "text.accent": p["accent"],
        "icon": p["text"],
        "icon.muted": p["text.muted"],
        "icon.disabled": p["text.disabled"],
        "icon.placeholder": p["text.placeholder"],
        "icon.accent": p["accent"],
        "title_bar.background": surface,
        "title_bar.inactive_background": surface,
        "status_bar.background": surface,
        "toolbar.background": surface,
        "tab_bar.background": surface,
        "tab.inactive_background": surface,
        "tab.active_background": p["selected"],
        "search.match_background": p["accent.fill"],
        "search.active_match_background": p["orange.fill"],
        "scrollbar.thumb.background": p["stroke.strong"],
        "scrollbar.thumb.hover_background": p["text.placeholder"],
        "scrollbar.thumb.border": CLEAR,
        "scrollbar.track.background": CLEAR,
        "scrollbar.track.border": CLEAR,
        "minimap.thumb.background": p["stroke"],
        "minimap.thumb.hover_background": p["stroke.strong"],
        "minimap.thumb.active_background": p["stroke.strong"],
        "editor.foreground": p["text"],
        "editor.background": surface,
        "editor.gutter.background": surface,
        "editor.subheader.background": p["card"],
        "editor.active_line.background": p["line"],
        "editor.highlighted_line.background": p["accent.soft"],
        "editor.line_number": p["text.placeholder"],
        "editor.active_line_number": p["text"],
        "editor.hover_line_number": p["text.muted"],
        "editor.invisible": p["stroke.strong"],
        "editor.wrap_guide": p["stroke"],
        "editor.active_wrap_guide": p["stroke.strong"],
        "editor.indent_guide": p["stroke"],
        "editor.indent_guide_active": p["stroke.strong"],
        "editor.document_highlight.read_background": p["accent.soft"],
        "editor.document_highlight.write_background": p["accent.fill"],
        "editor.document_highlight.bracket_background": p["accent.soft"],
        "editor.debugger_active_line.background": p["yellow.fill"],
        "terminal.background": surface,
        "terminal.ansi.background": surface,
        "terminal.foreground": p["text"],
        "terminal.bright_foreground": p["text"],
        "terminal.dim_foreground": p["text.muted"],
        "link_text.hover": p["accent"],
        "debugger.accent": p["red"],
        # The first player is you; the rest are collaborators.
        "players": [{"cursor": p["cursor"], "background": p["cursor"], "selection": p["selection"]}]
        + [
            {"cursor": c, "background": c, "selection": c + "3d"}
            for c in p["players"]
        ],
        # Rainbow brackets and indent guides, by nesting level.
        "accents": p["accents"],
        "version_control.conflict_marker.ours": p["green.fill"],
        "version_control.conflict_marker.theirs": p["blue.fill"],
        "syntax": syntax(p),
    }
    # Vim and Helix mode badges in the status bar.
    for mode, color in [
        ("normal", "blue"), ("helix_normal", "blue"), ("insert", "green"), ("replace", "red"),
        ("visual", "magenta"), ("visual_line", "magenta"), ("visual_block", "magenta"),
        ("helix_select", "magenta"),
    ]:
        s[f"vim.{mode}.background"] = p[color]
        s[f"vim.{mode}.foreground"] = p["on.color"]
    for name, color in t.items():
        s[f"terminal.ansi.{name}"] = color
        if not name.startswith("bright_"):
            s[f"terminal.ansi.dim_{name}"] = color

    # Status colours: (name, colour key, fill key).
    for name, color, fill in [
        ("conflict", "orange", "orange.fill"),
        ("created", "green", "green.fill"),
        ("deleted", "red", "red.fill"),
        ("error", "red", "red.fill"),
        ("hidden", "text.disabled", "line"),
        ("hint", "text.muted", "card"),
        ("ignored", "text.disabled", "line"),
        ("info", "blue", "blue.fill"),
        ("modified", "yellow", "yellow.fill"),
        ("predictive", "text.placeholder", "line"),
        ("renamed", "blue", "blue.fill"),
        ("success", "green", "green.fill"),
        ("unreachable", "text.muted", "line"),
        ("warning", "yellow", "yellow.fill"),
    ]:
        s[name] = p[color]
        s[f"{name}.background"] = p[fill]
        s[f"{name}.border"] = p[color]
    s["version_control.added"] = p["green"]
    s["version_control.modified"] = p["yellow"]
    s["version_control.deleted"] = p["red"]
    s["version_control.renamed"] = p["blue"]
    s["version_control.conflict"] = p["orange"]
    s["version_control.ignored"] = p["text.disabled"]
    return s


def build(check=False, mica=INCLUDE_MICA):
    themes = []
    for name, appearance, dark_tint, light_tint in (MICA if mica else []) + MATERIALS:
        opaque = appearance == "opaque"
        for mode, palette, tint in [("Dark", DARK, dark_tint), ("Light", LIGHT, light_tint)]:
            themes.append({
                "name": f"Transparency {name} {mode}",
                "appearance": mode.lower(),
                "style": style(palette, appearance, tint, opaque),
            })
    family = {
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": "Transparency Themes",
        "author": "Muhammad Wasif Ali Wasif",
        "themes": themes,
    }
    text = json.dumps(family, indent=2) + "\n"
    if check:
        # CI: the committed theme file must be exactly what this script produces.
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.exit(f"{OUT.relative_to(ROOT)} is out of date: run python tools/build.py and commit it")
        print(f"{OUT.relative_to(ROOT)} is up to date ({len(themes)} themes)")
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(themes)} themes to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    build(check="--check" in sys.argv, mica=INCLUDE_MICA or "--mica" in sys.argv)
