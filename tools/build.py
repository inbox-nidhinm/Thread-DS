#!/usr/bin/env python3
"""Rebuilds this repo from the app.

    python3 tools/build.py "/path/to/Twine"
    python3 tools/build.py "/path/to/Twine" origin/main

With a branch or commit after the folder, the files are read from there
and not from whatever the folder holds now. Reads Twine's Theme.swift (the values the app ships) and tools/figma.json
(the names and notes of the variables in the Thread DS Figma file) and
tools/figma-components.json (its components), and writes tokens/,
components/, icons/, cursors/, fonts/, textures/ and app-icon/.

The components' pictures come from Figma, not from the app: see
tools/crop-pictures.swift.

The app wins: every value written is the app's. Where Figma holds another
value, or a name the app does not have, it is printed at the end so one of
the two can be put right.
"""

import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parent.parent
THEME = "Packages/MotionKit/Sources/Theme"


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    twine = pathlib.Path(sys.argv[1]).expanduser()
    ref = sys.argv[2] if len(sys.argv) == 3 else "HEAD"
    version = version_of(twine, ref)
    checkout = twine
    if len(sys.argv) == 3:
        twine = checked_out(twine, ref)
    theme_file = twine / THEME / "Theme.swift"
    if not theme_file.exists():
        sys.exit(f"No Theme.swift under {twine}")

    figma = json.loads((REPO / "tools/figma.json").read_text())
    app = read_theme(theme_file.read_text())
    fonts = read_fonts(theme_file.read_text())
    notices = []
    used = set()

    tokens = REPO / "tokens"
    tokens.mkdir(exist_ok=True)

    # Colours: light and dark.
    colours = []
    for row in figma["colours"]:
        token = {"name": row["name"], "swift": row["swift"], "light": row["light"], "dark": row["dark"], "note": row["note"]}
        mine = app.get(row["swift"])
        if mine is None or mine["kind"] != "colour":
            notices.append(f"{row['name']}: the app has no colour called {row['swift']}")
        else:
            used.add(row["swift"])
            if (mine["light"], mine["dark"]) != (row["light"], row["dark"]):
                notices.append(f"{row['name']}: app {mine['light']} / {mine['dark']}, Figma {row['light']} / {row['dark']}")
            token["light"], token["dark"] = mine["light"], mine["dark"]
        colours.append(token)
    write(tokens / "colours.json", colours)

    # Sizes, radii and spacing: one number each.
    numbers = {}
    for group in ("sizes", "radii", "spacing"):
        out = []
        for row in figma[group]:
            token = {"name": row["name"], "swift": row["swift"], "value": row["value"], "note": row["note"]}
            if row["swift"]:
                mine = app.get(row["swift"])
                if mine is None or mine["kind"] != "number":
                    notices.append(f"{row['name']}: the app has no number called {row['swift']}")
                else:
                    used.add(row["swift"])
                    if abs(mine["value"] - row["value"]) > 0.001:
                        notices.append(f"{row['name']}: app {mine['value']}, Figma {row['value']}")
                    token["value"] = mine["value"]
            if not token["swift"]:
                del token["swift"]
            if not token["note"]:
                del token["note"]
            out.append(token)
        numbers[group] = out
        write(tokens / f"{group}.json", out)

    # Type: the app's sizes and weights.
    styles = []
    for row in figma["type"]:
        style = {"name": row["name"], "family": row["family"], "weight": row["weight"], "size": row["size"],
                 "swift": row["swift"], "note": row["note"]}
        for name in re.findall(r"ThemeFont\.(\w+)(?!\()\b", row["swift"]):
            mine = fonts.get(name)
            if mine is None:
                if name != "display":
                    notices.append(f"{row['name']}: the app has no ThemeFont.{name}")
            elif (mine["size"], mine["weight"]) != (row["size"], row["weight"]):
                notices.append(f"{row['name']}: app {mine['size']} {mine['weight']}, Figma {row['size']} {row['weight']}")
                style["size"], style["weight"] = mine["size"], mine["weight"]
        if not style["swift"]:
            del style["swift"]
        styles.append(style)
    write(tokens / "type.json", {
        "fonts": [
            {"name": "font/interface", "family": "SF Pro", "note": "Every interface word. The Mac's own, so nothing to install."},
            {"name": "font/display", "family": "AA Bridge Slab", "file": "fonts/AABridgeSlab.ttf",
             "note": "Titles and the wordmark, Light, on 130% leading."},
        ],
        "styles": styles,
    })

    # Shadows.
    write(tokens / "effects.json", figma["effects"])

    # What the app has and Figma does not.
    rest = []
    for name, mine in app.items():
        if name in used:
            continue
        token = {"swift": name}
        token.update({k: v for k, v in mine.items() if k not in ("kind", "note")})
        if mine.get("note"):
            token["note"] = mine["note"]
        rest.append(token)
    write(tokens / "app-only.json", rest)

    write_css(tokens / "tokens.css", colours, numbers)

    copy_tree(twine / "Icons", REPO / "icons", "*.svg")
    groups = {}
    for file in sorted((REPO / "icons").rglob("*.svg")):
        groups.setdefault(file.parent.name, []).append(file.stem)
    write(REPO / "icons/index.json", groups)

    copy_tree(twine / "Twine/Resources/Cursors", REPO / "cursors", "*.svg")
    write(REPO / "cursors/cursors.json", read_cursors((twine / "Twine/Components/Cursors.swift").read_text()))

    copy_tree(twine / THEME / "Resources/Fonts", REPO / "fonts", "*")
    copy_tree(twine / THEME / "Resources/Textures", REPO / "textures", "*")
    (REPO / "app-icon").mkdir(exist_ok=True)
    shutil.copy2(twine / "Artwork/AppIcon.png", REPO / "app-icon/AppIcon.png")

    parts = write_components(figma, checkout, ref, notices)

    write(REPO / "tools/built-from.json", {"twine": version})

    icons = sum(len(v) for v in groups.values())
    print(f"{len(colours)} colours, {sum(len(v) for v in numbers.values())} sizes, radii and gaps, "
          f"{len(styles)} type styles, {len(rest)} app-only, {parts} components, {icons} icons, "
          f"{len(list((REPO / 'cursors').glob('*.svg')))} cursors")
    if notices:
        print("\nThe app and Figma differ:")
        for line in notices:
            print("  " + line)
    else:
        print("The app and Figma agree.")


# Components

FIGMA_NODE = "https://www.figma.com/design/{file}/Thread-DS?node-id={node}"


def slug(name):
    return name.replace("Thread / ", "").lower().replace(" ", "-")


def write_components(figma, checkout, ref, notices):
    """components/components.json and its README, from tools/figma-components.json."""
    known = {row["name"] for group in ("colours", "sizes", "radii", "spacing") for row in figma[group]}
    styles = {row["name"] for row in figma["type"]} | {row["name"] for row in figma["effects"]}
    folder = REPO / "components"
    folder.mkdir(exist_ok=True)
    out = []
    for row in json.loads((REPO / "tools/figma-components.json").read_text()):
        for token in row["tokens"]:
            if token not in known:
                notices.append(f"{row['name']}: uses {token}, which is not a token here")
        for style in row["styles"]:
            if style not in styles:
                notices.append(f"{row['name']}: uses the style {style}, which is not here")
        swift = []
        for name in row["swift"]:
            file = where(checkout, ref, name)
            if not file:
                notices.append(f"{row['name']}: the app has nothing called {name}")
            swift.append({"name": name, "file": file} if file else {"name": name})
        part = {"name": row["name"].replace("Thread / ", ""), "group": row["group"], "figma": row["name"],
                "node": row["node"], "size": row["size"], "swift": swift, "variants": row["variants"],
                "properties": row["properties"], "tokens": row["tokens"], "styles": row["styles"], "note": row["note"]}
        picture = folder / "pictures" / (slug(row["name"]) + ".png")
        if row["crop"] and picture.exists():
            part["picture"] = "pictures/" + picture.name
        elif row["crop"]:
            notices.append(f"{row['name']}: no picture at components/{picture.relative_to(folder)}")
        out.append(part)
    write(folder / "components.json", out)

    lines = ["# Components", "",
             "Every part of the interface, as it is drawn in the Thread DS Figma file and built in Twine. "
             "`components.json` holds the same as data.", ""]
    group = None
    for part in out:
        if part["group"] != group:
            group = part["group"]
            lines += [f"## {group}", ""]
        lines += [f"### {part['name']}", ""]
        if "picture" in part:
            # Drawn at double size, shown at its own.
            width = int.from_bytes((folder / part["picture"]).read_bytes()[16:20], "big") // 2
            lines += [f'<img src="{part["picture"]}" width="{width}" alt="{part["name"]}">', ""]
        lines += [part["note"], ""]
        if part["swift"]:
            lines.append("- In the app: " + ", ".join(f"`{s['name']}`" for s in part["swift"]))
        for name, choices in part["variants"].items():
            lines.append(f"- {name}: " + ", ".join(choices))
        if part["tokens"]:
            lines.append("- Tokens: " + ", ".join(f"`{t}`" for t in part["tokens"]))
        if part["styles"]:
            lines.append("- Styles: " + ", ".join(part["styles"]))
        link = FIGMA_NODE.format(file=figma["file"], node=part["node"].replace(":", "-"))
        lines += [f"- [In Figma]({link})", ""]
    (folder / "README.md").write_text("\n".join(lines))
    return len(out)


def where(checkout, ref, name):
    """The Swift file that declares `name` in Twine, or nothing."""
    pattern = rf"(struct|class|enum|func|var|extension) {name}([^A-Za-z0-9_]|$)"
    found = subprocess.run(["git", "-C", str(checkout), "grep", "-l", "-E", pattern, ref, "--", "*.swift"],
                           capture_output=True, text=True).stdout.split()
    return found[0].split(":", 1)[1] if found else ""


# Reading Theme.swift

LET = re.compile(r"^\s*public static let (\w+)(?::\s*[\w\[\]]+)?\s*=\s*(.+?)\s*$")
HEX = r'"(#[0-9a-fA-F]{6,8})"'


def read_theme(source):
    """Every `public static let` of the Theme enum: its value and its comment."""
    body = source.split("public enum ThemeFont")[0]
    found = {}       # name -> right-hand side, in order
    notes = {}
    comment = []
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("///"):
            comment.append(stripped[3:].strip())
            continue
        match = LET.match(line)
        if match:
            name, rhs = match.groups()
            found[name], notes[name] = rhs, first_sentence(" ".join(comment)) if comment else ""
            comment = []
            continue
        comment = []

    out = {}
    pending = dict(found)
    # Some values are written from others declared further down, so keep
    # going round until nothing more resolves.
    while pending:
        progress = False
        for name, rhs in list(pending.items()):
            value = resolve(rhs, out)
            if value is not None:
                value["note"] = notes[name]
                out[name] = value
                del pending[name]
                progress = True
        if not progress:
            sys.exit("Could not read: " + ", ".join(f"{n} = {r}" for n, r in pending.items()))
    return {name: out[name] for name in found}


def resolve(rhs, known):
    match = re.fullmatch(rf"pair\({HEX},\s*{HEX}\)", rhs)
    if match:
        return {"kind": "colour", "light": match[1].lower(), "dark": match[2].lower()}
    match = re.fullmatch(r"Color\(red:\s*(.+?),\s*green:\s*(.+?),\s*blue:\s*(.+?)\)", rhs)
    if match:
        return same(hex_of(*(number(part, known) for part in match.groups())))
    match = re.fullmatch(r"Color\(white:\s*([\d.]+)\)", rhs)
    if match:
        white = float(match[1])
        return same(hex_of(white, white, white))
    match = re.fullmatch(r"Color\.(black|white)(?:\.opacity\(([\d.]+)\))?", rhs)
    if match:
        level = 0 if match[1] == "black" else 1
        return same(hex_of(level, level, level, float(match[2]) if match[2] else 1))
    match = re.fullmatch(r"CGSize\(width:\s*(.+?),\s*height:\s*(.+?)\)", rhs)
    if match:
        return {"kind": "size", "width": number(match[1], known), "height": number(match[2], known)}
    match = re.fullmatch(r"\[([\d., ]+)\]", rhs)
    if match:
        return {"kind": "list", "value": [tidy(float(part)) for part in match[1].split(",")]}
    match = re.fullmatch(r"Animation\.timingCurve\((.+?),\s*duration:\s*(.+?)\)", rhs)
    if match:
        length = number(match[2], known)
        if length is None:
            return None
        return {"kind": "curve", "curve": [float(part) for part in match[1].split(",")], "seconds": length}
    if rhs in known and known[rhs]["kind"] == "colour":
        return {k: v for k, v in known[rhs].items() if k != "note"}
    value = number(rhs, known)
    if value is not None:
        return {"kind": "number", "value": value}
    return None


def number(expression, known):
    """A plain sum of numbers and other tokens, or None if it is not one yet."""
    if not re.fullmatch(r"[\w\s.+\-*/()]+", expression):
        return None
    names = {name: token["value"] for name, token in known.items() if token["kind"] == "number"}
    for word in re.findall(r"[A-Za-z_]\w*", expression):
        if word not in names and not re.fullmatch(r"x[0-9A-Fa-f]+", word):
            return None
    try:
        return tidy(eval(expression, {"__builtins__": {}}, names))
    except Exception:
        return None


def tidy(value):
    value = round(float(value), 4)
    return int(value) if value == int(value) else value


def hex_of(red, green, blue, alpha=1):
    text = "#" + "".join(f"{byte(part):02x}" for part in (red, green, blue))
    return text if alpha >= 1 else text + f"{byte(alpha):02x}"


def byte(part):
    """0 to 1 as 0 to 255, halves rounded up as Figma does (0.3 is 4d, not 4c)."""
    return int(part * 255 + 0.5 + 1e-9)


def same(colour):
    return {"kind": "colour", "light": colour, "dark": colour}


def first_sentence(text):
    text = text.replace("`", "")
    text = re.sub(r"\s*\([^()]*\)", "", text)
    match = re.match(r"(.*?\.)(\s+[A-Z]|$)", text)
    return (match[1] if match else text).strip()


WEIGHTS = {None: "Regular", "medium": "Medium", "semibold": "Semibold", "bold": "Bold", "light": "Light"}


def read_fonts(source):
    body = source.split("public enum ThemeFont")[1]
    out = {}
    for name, size, weight in re.findall(
            r"public static let (\w+) = Font\.system\(size: ([\d.]+)(?:, weight: \.(\w+))?\)", body):
        out[name] = {"size": tidy(float(size)), "weight": WEIGHTS[weight or None]}
    return out


def read_cursors(source):
    scale = re.search(r"static let scale: CGFloat = ([\d.]+)", source)
    points = dict(re.findall(r"static let (\w+) = (CGPoint\(x: [\d.]+, y: [\d.]+\))", source))
    out = []
    for name, file, spot in re.findall(r'static let (\w+) = make\("([\w-]+)"(?:, hotSpot: (.+?))?, fallback:', source):
        spot = points.get(spot, spot)
        match = re.fullmatch(r"CGPoint\(x: ([\d.]+), y: ([\d.]+)\)", spot or "")
        out.append({"file": file + ".svg", "swift": "Cursors." + name,
                    "hotSpot": [tidy(float(match[1])), tidy(float(match[2]))] if match else [16, 16]})
    return {"drawn": 32, "shownAt": float(scale[1]) if scale else 1, "cursors": out}


# Writing

def write(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def css_name(name):
    return "--" + name.replace("/", "-")


def write_css(path, colours, numbers):
    lines = ["/* Thread Design System. Made by tools/build.py: change the app, not this file. */", "", ":root {"]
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


def copy_tree(source, target, pattern):
    """Makes `target` hold exactly the files of `source` that match."""
    keep = {"index.json", "cursors.json"}
    wanted = {file.relative_to(source) for file in source.rglob(pattern) if file.is_file() and file.name != ".DS_Store"}
    if target.exists():
        for file in target.rglob("*"):
            if file.is_file() and file.name not in keep and file.relative_to(target) not in wanted:
                file.unlink()
    for relative in sorted(wanted):
        (target / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / relative, target / relative)


def checked_out(twine, ref):
    """The parts of Twine this reads, as they are at `ref`, in a folder of their own."""
    folder = pathlib.Path(tempfile.mkdtemp(prefix="thread-ds-"))
    paths = ["Icons", "Artwork/AppIcon.png", "Twine/Resources/Cursors", "Twine/Components/Cursors.swift", THEME]
    archive = subprocess.run(["git", "-C", str(twine), "archive", ref, *paths], capture_output=True, check=True)
    subprocess.run(["tar", "-x", "-C", str(folder)], input=archive.stdout, check=True)
    return folder


def version_of(twine, ref):
    """The Twine commit the files came from, for the record."""
    try:
        return subprocess.run(["git", "-C", str(twine), "log", "-1", "--format=%h %s", ref],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ""


if __name__ == "__main__":
    main()
