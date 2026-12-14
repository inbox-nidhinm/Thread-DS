# Thread Design System

A design system for apps, in light and dark: colours, type, sizes, components, icons and cursors, as plain files.

It stands on its own. Any app can take it up, and none is its source.

The same system is drawn in Figma, in the Thread DS file. The names and values there match the ones here; change the two together.

## What is here

| Folder | What it holds |
|---|---|
| `tokens/colours.json` | Every colour, with its light and dark value |
| `tokens/sizes.json` | Heights, widths and line weights |
| `tokens/radii.json` | Corner radii |
| `tokens/spacing.json` | The spacing scale and the named gaps |
| `tokens/type.json` | The two fonts and every text style |
| `tokens/effects.json` | The four shadows |
| `tokens/tokens.css` | The colours, sizes, radii and gaps as CSS variables, for web pages |
| `components/` | Every component: a picture, its states and the tokens it uses. Start at its `README.md` |
| `icons/` | The icons as SVGs, in groups, listed in `index.json` |
| `cursors/` | The pointers as SVGs, with their hot spots in `cursors.json` |
| `fonts/` | AA Bridge Slab, the display face, with its licence |
| `textures/` | The grain |

## Names

A token is named role/name, as its variable is in Figma: `fill/highlight`. In CSS it is `--fill-highlight`.

Text and shadow styles are `Thread/Name`. Components are `Thread / Name` in Figma, and plain names here.

## Rules

1. Every colour has a light and a dark value. Nothing picks one by hand.
2. Lines are half a point, never one. Focus is a one point ring in `ink/accent`.
3. Fields and menu items are 28 high and 8 round. Buttons are pills, 32 high. List rows are 32.
4. A field says what it is with an icon or at most two letters, never a word, in a square at its start, so every value in a column starts at the same point. Its tooltip is its name, in one or two words, never an explanation.
5. Interface type is SF Pro at the sizes in `type.json`. Titles are AA Bridge Slab Light on 130% leading.
6. Icons are Hugeicons, stroke rounded, drawn on a 24 grid and shown at 16 with a 1.3 line.
7. Nothing writes a bare value. A value that is missing becomes a token first.

## Using it

On a web page, link `tokens/tokens.css`. It follows the device's appearance; set `data-theme="light"` or `data-theme="dark"` on the page to hold one.

Anywhere else, read the JSON files. Each token is one entry with its name, its value and a short note.

## Changing it

The JSON files in `tokens/` and `components/components.json` are the source. Change them by hand, then run

```bash
python3 tools/build.py
```

It checks that everything agrees (every component cites tokens and styles that exist) and makes `tokens/tokens.css`, `components/README.md` and `icons/index.json` again.

The components' pictures are cut from the Figma boards. Export each component page's board as a PNG, named as the page is in small letters with hyphens, then

```bash
swift tools/crop-pictures.swift "/folder/of/boards"
```

## Credits

Icons are from [Hugeicons](https://hugeicons.com), the free set, under the MIT licence. AA Bridge Slab is under the SIL Open Font Licence, in `fonts/`.
