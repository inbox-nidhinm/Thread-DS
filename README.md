# Thread Design System

The look of Twine as it ships, in light and dark, as plain files for people and agents to read.

The app is the source of truth. When this repo, the Figma file and the app differ, the app wins.

- Figma: [Thread DS](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS)
- App: [Twine](https://github.com/inbox-nidhinm/Twine), where the values live in `Packages/MotionKit/Sources/Theme/Theme.swift`

## What is here

| Folder | What it holds |
|---|---|
| `tokens/colours.json` | Every colour, with its light and dark value |
| `tokens/sizes.json` | Heights, widths and line weights |
| `tokens/radii.json` | Corner radii |
| `tokens/spacing.json` | The spacing scale and the named gaps |
| `tokens/type.json` | The two fonts and every text style |
| `tokens/effects.json` | The four shadows |
| `tokens/app-only.json` | Values the app has that Figma has no variable for |
| `tokens/tokens.css` | The colours, sizes, radii and gaps as CSS variables, for web pages |
| `components/` | Every component: a picture, its states, the tokens it uses and its Swift view. Start at its `README.md` |
| `icons/` | The app's icons as SVGs, in the app's groups, listed in `index.json` |
| `cursors/` | The app's pointers as SVGs, with their hot spots in `cursors.json` |
| `fonts/` | AA Bridge Slab, the display face, with its licence |
| `textures/` | The grain |
| `app-icon/` | The app icon's artwork |

## Names

A token is named role/name, as its variable is in Figma: `fill/highlight`.

Each carries its Swift name: `Theme.fillHighlight`. In CSS it is `--fill-highlight`.

Text styles are `Thread/Name`, with the app's name beside them: `ThemeFont.label`.

## Rules

1. Every colour has a light and a dark value. Nothing picks one by hand.
2. Lines are half a point, never one. Focus is a one point ring in `ink/accent`.
3. Fields and menu items are 28 high and 8 round. Buttons are pills, 32 high. List rows are 32.
4. Interface type is SF Pro at the sizes in `type.json`. Titles and the wordmark are AA Bridge Slab Light on 130% leading.
5. Icons are Hugeicons, stroke rounded, drawn on a 24 grid and shown at 16 with a 1.3 line.
6. Nothing writes a bare value. A value that is missing becomes a token first.

## Using it

On a web page, link `tokens/tokens.css`. It follows the Mac's appearance; set `data-theme="light"` or `data-theme="dark"` on the page to hold one.

Anywhere else, read the JSON files. Each token is one entry with its name, its Swift name, its value and a short note.

## Keeping it current

Everything here is made from Twine by one script. After the look changes in the app:

```bash
python3 tools/build.py "/path/to/Twine" origin/main
```

It takes every value from the app, and prints any token where Figma holds another value or a name the app does not have. `tools/figma.json` is the list of Figma's variables: when one is added or renamed in Figma, change it there too.

`tools/built-from.json` says which Twine commit the files came from.

The components' names, states and notes are in `tools/figma-components.json`, kept by hand like the variables. Their pictures are cut from the Figma boards: export each component page's board as a PNG, then

```bash
swift tools/crop-pictures.swift "/folder/of/boards"
```

## Credits

Icons are from [Hugeicons](https://hugeicons.com), the free set, under the MIT licence. AA Bridge Slab is under the SIL Open Font Licence, in `fonts/`.
