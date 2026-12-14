#!/usr/bin/env python3
"""Checks the design system and writes the files that are made from it.

    python3 tools/build.py

The JSON files in tokens/ and components/components.json are the source:
change those by hand. This writes tokens/tokens.css, components/README.md
and icons/index.json from them, and stops with a list if anything is out of
step: a colour that is not a colour, a name used twice, a component that
cites a token, a style, a picture or an identifier icon that is not here.
"""

import json
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
FIGMA_NODE = "https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id={node}"
HEX = re.compile(r"#[0-9a-f]{6}([0-9a-f]{2})?")


def main():
    faults = []
    tokens = REPO / "tokens"

    colours = read(tokens / "colours.json")
    for colour in colours:
        for mode in ("light", "dark"):
            if not HEX.fullmatch(colour.get(mode, "")):
                faults.append(f"{colour['name']}: {mode} is not a colour like #1a2b3c or #1a2b3c4d")

    numbers = {group: read(tokens / f"{group}.json") for group in ("sizes", "radii", "spacing")}
    for group, rows in numbers.items():
        for row in rows:
            if not isinstance(row.get("value"), (int, float)):
                faults.append(f"{row['name']}: its value is not a number")

    type_ = read(tokens / "type.json")
    effects = read(tokens / "effects.json")

    names = [row["name"] for row in colours] + [row["name"] for rows in numbers.values() for row in rows]
    faults += [f"{name}: named twice" for name in sorted({n for n in names if names.count(n) > 1})]
    styles = {row["name"] for row in type_["styles"]} | {row["name"] for row in effects}
    for effect in effects:
        if effect["colour"] not in names:
            faults.append(f"{effect['name']}: its colour {effect['colour']} is not a token")

    parts = read(REPO / "components/components.json")
    for part in parts:
        for token in part["tokens"]:
            if token not in names:
                faults.append(f"{part['name']}: uses {token}, which is not a token")
        for style in part["styles"]:
            if style not in styles:
                faults.append(f"{part['name']}: uses the style {style}, which is not here")
        if "picture" in part and not (REPO / "components" / part["picture"]).exists():
            faults.append(f"{part['name']}: no picture at components/{part['picture']}")
        for identifier in part.get("identifiers", []):
            icon, says = identifier.get("icon"), identifier.get("says", "")
            if icon and not list((REPO / "icons").glob(f"*/{icon}.svg")):
                faults.append(f"{part['name']}: the identifier {identifier['name']} uses the icon {icon}, which is not here")
            if not icon and not 1 <= len(says) <= 2:
                faults.append(f"{part['name']}: the identifier {identifier['name']} must be an icon or one or two letters")
            if not 1 <= len(identifier["name"].split()) <= 2:
                faults.append(f"{part['name']}: the identifier {identifier['name']} must be named in one or two words")

    if faults:
        sys.exit("Out of step:\n  " + "\n  ".join(faults))

    write_css(tokens / "tokens.css", colours, numbers)
    write_parts(REPO / "components/README.md", parts)

    groups = {}
    for file in sorted((REPO / "icons").rglob("*.svg")):
        groups.setdefault(file.parent.name, []).append(file.stem)
    (REPO / "icons/index.json").write_text(json.dumps(groups, indent=2, ensure_ascii=False) + "\n")

    print(f"{len(colours)} colours, {sum(len(rows) for rows in numbers.values())} sizes, radii and gaps, "
          f"{len(type_['styles'])} type styles, {len(effects)} shadows, {len(parts)} components, "
          f"{sum(len(v) for v in groups.values())} icons, {len(list((REPO / 'cursors').glob('*.svg')))} cursors")


def read(path):
    return json.loads(path.read_text())


def css_name(name):
    return "--" + name.replace("/", "-")


def write_css(path, colours, numbers):
    lines = ["/* Thread Design System. Made by tools/build.py from the JSON files beside it: change those, not this. */",
             "", ":root {"]
    lines += [f"  {css_name(c['name'])}: {c['light']};" for c in colours]
    lines.append("")
    for group in ("sizes", "radii", "spacing"):
        lines += [f"  {css_name(t['name'])}: {t['value']}px;" for t in numbers[group]]
    lines += ["", '  --font-interface: -apple-system, "SF Pro Text", system-ui, sans-serif;',
              '  --font-display: "AA Bridge Slab", "Roboto Slab", serif;', "}", ""]
    dark = [f"    {css_name(c['name'])}: {c['dark']};" for c in colours if c["dark"] != c["light"]]
    lines += ["@media (prefers-color-scheme: dark) {", '  :root:not([data-theme="light"]) {'] + dark + ["  }", "}", ""]
    lines += ['[data-theme="dark"] {'] + [line[2:] for line in dark] + ["}", ""]
    lines += ["@font-face {", '  font-family: "AA Bridge Slab";', '  src: url("../fonts/AABridgeSlab.ttf");',
              "  font-weight: 100 700;", "}", ""]
    path.write_text("\n".join(lines))


def write_parts(path, parts):
    lines = ["# Components", "",
             "Every part of the system. `components.json` holds the same as data, and is the one to change: "
             "this page is made from it.", ""]
    group = None
    for part in parts:
        if part["group"] != group:
            group = part["group"]
            lines += [f"## {group}", ""]
        lines += [f"### {part['name']}", ""]
        if "picture" in part:
            # Drawn at double size, shown at its own.
            width = int.from_bytes((path.parent / part["picture"]).read_bytes()[16:20], "big") // 2
            lines += [f'<img src="{part["picture"]}" width="{width}" alt="{part["name"]}">', ""]
        lines += [part["note"], ""]
        for name, choices in part["variants"].items():
            lines.append(f"- {name}: " + ", ".join(choices))
        if part["tokens"]:
            lines.append("- Tokens: " + ", ".join(f"`{t}`" for t in part["tokens"]))
        if part["styles"]:
            lines.append("- Styles: " + ", ".join(part["styles"]))
        if part.get("identifiers"):
            lines.append("- Identifiers: " + ", ".join(
                f"{i['name']} " + (f"`{i['icon']}`" if i.get("icon") else f"**{i['says']}**") for i in part["identifiers"]))
        lines += [f"- [In Figma]({FIGMA_NODE.format(node=part['node'].replace(':', '-'))})", ""]
    path.write_text("\n".join(lines))


if __name__ == "__main__":
    main()
