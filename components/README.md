# Components

Every part of the system. `components.json` holds the same as data, and is the one to change: this page is made from it.

## Buttons

### Button

<img src="pictures/button.png" width="494" alt="Button">

Pill button. 32 high, 14 in at each end, icon 16 and words 6 apart. Primary, Accent and Danger words in Label Strong; Outline, Soft and Ghost in Label. Outline: a 0.5 border/control line. Hover: Primary fill/primary-hover, Outline fill/highlight, Soft fill/highlight-strong, Ghost words ink/primary, Accent fill/accent-hover, Danger fill/danger-hover. In a panel a button stretches to the panel’s width.

- Kind: Primary, Outline, Soft, Ghost, Accent, Danger
- State: Default, Hover
- Tokens: `border/control`, `fill/accent`, `fill/accent-hover`, `fill/danger`, `fill/danger-hover`, `fill/highlight`, `fill/highlight-strong`, `fill/primary`, `fill/primary-hover`, `ink/on-accent`, `ink/primary`, `ink/primary-inverse`, `ink/secondary`
- Styles: Thread/Label, Thread/Label Strong
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1496)

### Icon button

<img src="pictures/icon-button.png" width="136" alt="Icon button">

24 square, 8 round, its icon 16. Rest ink/secondary; hover fill/highlight and ink/primary; disabled ink/tertiary. A section’s add, a row’s eye and remove, a pop-up’s close. Swap the icon instance.

- State: Default, Hover, Disabled
- Tokens: `fill/highlight`, `ink/primary`, `ink/secondary`, `ink/tertiary`
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1580)

### Round button

<img src="pictures/round-button.png" width="56" alt="Round button">

A 32 circle with a 0.5 border/control line, its icon 16 in ink/secondary; under the pointer fill/highlight and ink/primary. Opens a menu whose tick names the choice in force.

- Tokens: `border/control`, `ink/secondary`
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1554)

### Create new

<img src="pictures/create-new.png" width="165" alt="Create new">

One primary pill in two parts: its words do the main thing, its chevron opens a menu of the others. 32 high; plus and words 6 apart, 12 in and 10 before the divider: a 1 point fill/highlight-strong-inverse line 16 tall; the chevron 8 after it and 10 from the end. Words in Label Strong, ink/primary-inverse. Each part takes fill/highlight-strong-inverse under the pointer.

- Tokens: `fill/highlight-strong-inverse`, `fill/primary`, `ink/primary-inverse`
- Styles: Thread/Label Strong
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1556)

## Tabs

### Tab

<img src="pictures/tab.png" width="207" alt="Tab">

One side of a segment switch. The track is surface/sunken, a pill with a 0.5 border/control line and no padding. Every side is the same width, so nothing moves when the choice changes. Chosen: a full-height pill filled and outlined in border/control, its words and icon ink/primary. Others: ink/secondary, ink/primary under the pointer. Words in Label, icons 16. 28 high in panels, 32 in headers.

- State: Selected, Default
- Tokens: `border/control`, `ink/primary`, `ink/secondary`, `surface/sunken`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1546)

### View switch

<img src="pictures/view-switch.png" width="177" alt="View switch">

A switch between two views, such as cards or a list: a surface/sunken pill track with a 0.5 border/control line, two equal halves 76 wide and 32 high, both with icon and name; the chosen one filled and outlined in border/control, its words ink/primary.

- Tokens: `border/control`, `ink/primary`, `ink/secondary`, `surface/sunken`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1598)

### Card tab

<img src="pictures/card-tab.png" width="230" alt="Card tab">

A page button inside a card. Small buttons, not a switch: 28 high, 8 in, 8 round. Current: fill/highlight-strong, Label Strong, ink/primary. Others: Label, ink/secondary; hover fill/highlight and ink/primary.

- State: On, Off, Hover
- Tokens: `fill/highlight`, `fill/highlight-strong`, `ink/primary`, `ink/secondary`
- Styles: Thread/Label, Thread/Label Strong
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1565)

### Tab bar tab

<img src="pictures/tab-bar-tab.png" width="274" alt="Tab bar tab">

A document’s tab in the window’s tab bar: the full 40 height, parted by 0.5 border/hairline lines, its name in Label up to 180 wide, 14 in, room after it for an 18 close button that shows on hover. Showing: surface/ground, ink/primary. Others: no fill on the surface/sunken bar, ink/secondary, fill/highlight under the pointer. A tagged document has a 6 point dot before its name (fill/accent showing, ink/tertiary otherwise). Home, the plus and search are 40 square cells.

- State: Showing, Background
- Tokens: `border/hairline`, `fill/accent`, `ink/primary`, `ink/secondary`, `ink/tertiary`, `surface/ground`, `surface/sunken`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1660)

## Switches and sliders

### Switch

<img src="pictures/switch.png" width="116" alt="Switch">

32 by 20, a 16 knob 2 in, Thread/Knob shadow. Off: fill/neutral. On: fill/accent (fill/accent-hover under the pointer). In a row the label is Label, ink/secondary, the row 28 high.

- On: No, Yes
- Tokens: `fill/accent`, `fill/knob`, `fill/neutral`
- Styles: Thread/Knob
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1488)

### Checkbox

<img src="pictures/checkbox.png" width="226" alt="Checkbox">

A 14 box, 4 round: on, fill/accent with a tick in ink/on-accent; off, surface/elevated with a 0.5 border/control line (ink/tertiary under the pointer). Its label 8 after, Label in ink/secondary (ink/primary under the pointer). Row 28 high.

- On: Yes, No
- Tokens: `border/control`, `fill/accent`, `ink/on-accent`, `ink/secondary`, `surface/elevated`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1572)

### Slider

<img src="pictures/slider.png" width="232" alt="Slider">

A 26 track, a pill on surface/sunken with a 0.5 border/control line; the value is a fill/knob pill 2 in, with a 2 by 10 grip (control/grip) near its end and the Thread/Knob shadow. The readout sits 10 from the end in Label, ink/secondary, and control/text-on-fill once the fill reaches it.

- Tokens: `border/control`, `control/grip`, `fill/knob`, `ink/secondary`, `surface/sunken`
- Styles: Thread/Knob, Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1594)

## Fields

### Field

<img src="pictures/field.png" width="608" alt="Field">

A number field: 28 high, 8 round, surface/elevated with a 0.5 border/field line. What it is, is said at its start by an identifier: an icon or at most two letters, never a word, centred in a square as wide as the field is high and flush with its start. The value starts 2 after the square, so the values in a column of fields start at the same point whatever stands before them. Identifier, value and unit are all Label: identifier and unit in ink/tertiary, value in ink/primary. An identifier icon is 12 with a 1 line. A field with no identifier starts 10 in, and every field ends 8 from its end. A field that has its name beside it in the row needs no identifier. A field's tooltip is its name: what it is, in one or two words, never an explanation (Width, Rotation, X position), shown as a Small tooltip. Hover on the square: ink/secondary. Focus: a 1 point ink/accent ring. Empty or mixed: the value in ink/tertiary. The square is part of the field: a press on it types, a drag on it changes the number. Joined fields share one box, only the first with an identifier, parted by a line 1 wide and 14 high in border/hairline.

- Identifier: Letters, Icon, None
- State: Rest, Hover, Focus, Empty
- Tokens: `border/field`, `border/hairline`, `ink/accent`, `ink/primary`, `ink/secondary`, `ink/tertiary`, `radius/control`, `size/control`, `size/field-divider`, `size/field-icon`, `space/2`, `space/8`, `space/10`, `surface/elevated`
- Styles: Thread/Label
- Identifiers: X position **X**, Y position **Y**, Z position **Z**, Width **W**, Height **H**, Horizontal scale **SX**, Vertical scale **SY**, Hex colour **#**, Rotation `angle`, Corner radius `corner-top-left`, Top right `corner-top-right`, Bottom left `corner-bottom-left`, Bottom right `corner-bottom-right`, Top `side-top`, Right `side-right`, Bottom `side-bottom`, Left `side-left`, Stroke width `stroke`, Blur `layer-blur`, Spread `spread`, Dash `dash`, Gap `gap`, Start `span-start`, Duration `stopwatch`, End `span-end`, Frame rate `frame-rate`, Arc start `arc`, Sweep `sweep`, Inner radius `inner-radius`, Sides `polygon`, Points `star`, Grain size `grain`, Scale `scale`, Camera distance `camera`, Depth `depth`, Opacity `opacity`, Backs `flip-horizontal`
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=36-64)

### Small tooltip

<img src="pictures/small-tooltip.png" width="140" alt="Small tooltip">

Says what a control is, half a second after the pointer comes onto it: one or two words, never an explanation, with the shortcut after them where there is one. A control with its name beside it has no tooltip. Once one has shown, the next control's shows at once, with no wait, when the pointer reaches it within half a second of leaving the last. It goes at a press, a key or a scroll, and the wait starts over. surface/tooltip in light and dark, 6 round, 8 in at the sides and 5 above and below, words in Label, ink/on-accent, with a 0.5 border/hairline line round the body and pointer as one shape. The pointer is 10 wide and 5 high with a rounded tip, in a slot as wide as a field's identifier square, so Start puts it over the square when the tooltip starts where the field does, and Centre centres it on the tooltip. On a field a short name is centred on the square and a longer one starts where the field does; on anything else the tooltip is centred under the control. It sits 2 from the control: below it, or above when there is no room below.

- Side: Below, Above
- Align: Centre, Start
- Tokens: `border/hairline`, `ink/on-accent`, `radius/bar`, `size/control`, `space/5`, `space/8`, `surface/tooltip`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=44-614)

### Menu field

<img src="pictures/menu-field.png" width="332" alt="Menu field">

A field that opens a menu. 28 high, 10 in at the start and 8 at the end; its value in Label, ink/primary (ink/secondary when quiet, ink/tertiary disabled), a chevron 16 in ink/secondary. Field style: surface/elevated, 8 round, 0.5 border/field. Pill style: no fill, a 0.5 border/control line. Hover: fill/highlight.

- Style: Field, Pill
- Tokens: `border/control`, `border/field`, `ink/primary`, `ink/secondary`, `surface/elevated`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1587)

## Menus

### Menu

A menu: surface/elevated, 12 round, 4 of padding, at least 168 wide, 0.5 border/hairline, Thread/Floating; built of Menu item, Menu label and Menu separator. The example is a menu of shapes: each shape’s icon before its name, its key on a Key cap at the right, the one in hand lit (Current).

- Tokens: `border/hairline`, `effect/shadow`, `fill/highlight`, `fill/highlight-strong`, `ink/primary`, `ink/secondary`, `ink/secondary-strong`, `surface/elevated`
- Styles: Thread/Caption, Thread/Floating, Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1607)

### Menu item

<img src="pictures/menu-item.png" width="244" alt="Menu item">

28 high, 8 round, 8 in at each side, parts 8 apart: an optional icon 16, the words in Label and ink/primary, then at the end the tick (ink/secondary; ticks go at the end, never at the start), and the shortcut on a Key cap (Caption, ink/primary, fill/highlight-strong; one cap holds the whole shortcut), or a submenu chevron. At least 20 between the words and what follows. Highlighted: fill/highlight. Current: fill/highlight-strong. Danger: ink/danger, highlighted on fill/danger-highlight. Disabled: ink/tertiary.

- State: Default, Highlighted, Danger, Danger highlighted, Disabled, Current
- Tokens: `border/hairline`, `fill/danger-highlight`, `fill/highlight`, `fill/highlight-strong`, `ink/danger`, `ink/primary`, `ink/secondary-strong`, `ink/tertiary`
- Styles: Thread/Caption, Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1435)

### Menu label

<img src="pictures/menu-label.png" width="244" alt="Menu label">

A menu’s group label: 26 high, the words at its foot (2 up), 8 in, Caption in ink/tertiary.

- Tokens: `ink/tertiary`
- Styles: Thread/Caption
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1486)

### Menu separator

<img src="pictures/menu-separator.png" width="244" alt="Menu separator">

A separator: a 0.5 border/hairline line, 8 in at the sides, 4 above and below.

- Tokens: `border/hairline`
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1484)

### Key cap

<img src="pictures/key-cap.png" width="96" alt="Key cap">

A key, muted: in menus beside every item that has a shortcut, and in lists of shortcuts. 22 high, at least 22 wide, 6 in, 6 round, fill/highlight with a 0.5 border/hairline line; the key in Caption (SF Pro 10), ink/secondary-strong. A whole shortcut sits on one cap (⌥⌘]). Gesture: a word for what the mouse does (click, drag), no cap, Caption in ink/tertiary.

- Kind: Key, Gesture
- Tokens: `border/hairline`, `fill/highlight`, `ink/secondary-strong`, `ink/tertiary`, `radius/key`, `size/key-cap`
- Styles: Thread/Caption
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1669)

### Tooltip

<img src="pictures/tooltip.png" width="119" alt="Tooltip">

surface/tooltip, 8 round, words in ink/on-accent, shortcut in ink/tertiary.

- Tokens: `border/hairline`, `ink/on-accent`, `ink/tertiary`, `surface/tooltip`
- Styles: Thread/Label
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1493)

## Rows

### Sidebar row

<img src="pictures/sidebar-row.png" width="240" alt="Sidebar row">

A sidebar’s row. 32 high, 8 round, 8 in from the sidebar, icon and words 10 further in, 8 apart. Rest: ink/secondary-strong, Label. Hover: fill/highlight. Active: fill/highlight, ink/primary, Label Medium.

- State: Default, Active, Hover
- Tokens: `fill/highlight`, `ink/primary`, `ink/secondary`, `ink/secondary-strong`
- Styles: Thread/Label, Thread/Label Medium
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1400)

### Layer row

<img src="pictures/layer-row.png" width="240" alt="Layer row">

A row in a list of layers. 32 high, 8 round, 2 in at the start and 4 at the end, parts 4 apart: chevron (13 in a 16 box), the layer’s icon 16, its name, a 5 point dot that it shows. Each level of nesting indents 12. Rest: ink/secondary-strong. Hover and Selected: fill/highlight; selected name ink/primary in Label Medium, icon ink/primary. Eye and lock buttons (24 wide) show on hover.

- State: Default, Selected
- Tokens: `fill/highlight`, `ink/primary`, `ink/secondary`, `ink/secondary-strong`, `ink/tertiary`
- Styles: Thread/Label, Thread/Label Medium
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1418)

### Section heading

<img src="pictures/section-heading.png" width="232" alt="Section heading">

32 high, Label Strong in ink/primary, 12 in from the panel’s side. An add button (24 square, 8 round) or a fold chevron (16, ink/secondary) at the end.

- Tokens: `ink/primary`, `ink/secondary`
- Styles: Thread/Label Strong
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1533)

## Cards and dialogs

### Project card

<img src="pictures/project-card.png" width="398" alt="Project card">

A document’s card, at least 306 wide. surface/elevated, 12 round, 0.5 border/hairline, Thread/Card shadow. Picture inset 6 in a 16 by 9 box, 8 round, on fill/highlight with a hairline, the whole picture fitted inside. 14 below it, 10 further in: the name in Label Medium with a tag at the right end of its line, then a line of detail in Caption, ink/secondary. 16 of foot. Under the pointer fill/highlight lies over the card.

- Tokens: `border/hairline`, `fill/highlight`, `fill/highlight-strong`, `ink/primary`, `ink/secondary`, `ink/secondary-strong`, `surface/elevated`
- Styles: Thread/Caption, Thread/Card, Thread/Label Medium, Thread/Tag
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1410)

### Pop-up

<img src="pictures/pop-up.png" width="280" alt="Pop-up">

A pop-up card for a control’s settings. 232 wide, 12 round, surface/sunken, 0.5 border/hairline, Thread/Floating. Header 34: the title in Label Strong 12 in, a close Icon button 6 from the right, a hairline under it. Body padded 12, 14 at the foot, parts 10 apart.

- Tokens: `border/hairline`, `effect/shadow`, `fill/highlight`, `ink/primary`, `ink/secondary`, `surface/sunken`
- Styles: Thread/Floating, Thread/Label Strong
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1601)

### Dialog

<img src="pictures/dialog.png" width="448" alt="Dialog">

The system’s own dialog, never the operating system’s alert. 384 wide, 16 round, 16 of padding, surface/ground over overlay/dialog-scrim, Thread/Dialog. Title in Title, what follows in Label ink/secondary, buttons at the bottom right 8 apart: a destructive one Danger, the main one Primary, Cancel Outline. Return picks the default, Escape the cancel.

- Tokens: `border/control`, `border/hairline`, `effect/shadow`, `fill/danger`, `ink/on-accent`, `ink/primary`, `ink/secondary`, `surface/ground`
- Styles: Thread/Dialog, Thread/Label, Thread/Label Strong, Thread/Title
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1613)

### Comment card

<img src="pictures/comment-card.png" width="306" alt="Comment card">

A comment’s card: 258 wide, 12 round, surface/elevated, 0.5 border/hairline, Thread/Floating. Header 34: its title in Title, then resolve, delete and close Icon buttons, 6 from the right. Body padded 12: the words in Body (13, ink/primary), 6 below them how long ago in Label, ink/tertiary.

- Tokens: `border/hairline`, `effect/shadow`, `ink/primary`, `ink/secondary`, `ink/tertiary`, `surface/elevated`
- Styles: Thread/Body, Thread/Floating, Thread/Label, Thread/Title
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1644)

### Comment pin

<img src="pictures/comment-pin.png" width="131" alt="Comment pin">

A comment’s pin on a canvas: 33.75 by 25, round at its top-left and right end, a 3.125 corner at its bottom-left that points at the spot; surface/elevated with a 0.5 comment/pin-border line, three 5.5 dots (comment/pin-dots) 7.8 apart, Thread/Floating. Open: a canvas/selection line. Under the pointer it grows into its Comment card. Brush lines are comment/accent, 4 points at any zoom.

- State: Rest, Open
- Tokens: `canvas/selection`, `comment/pin-border`, `comment/pin-dots`, `effect/shadow`, `surface/elevated`
- Styles: Thread/Floating
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1635)

### Prod tag

<img src="pictures/prod-tag.png" width="56" alt="Prod tag">

A small tag, here marking the production version: its word in Tag (SF Pro Medium 8.5), ink/secondary-strong, on a fill/highlight-strong pill 15 high, 6 in. At the right end of a card’s name line.

- Tokens: `fill/highlight-strong`, `ink/secondary-strong`
- Styles: Thread/Tag
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1563)

## Timeline and tools

### Tool bar

<img src="pictures/tool-bar.png" width="275" alt="Tool bar">

A tool bar floating over the foot of a canvas. Tools 32 square, 2 apart, icons 16 in ink/secondary; the tool in hand ink/primary on fill/highlight, 8 round; a highlight glides to the tool under the pointer. A tool with choices has a chevron after it (16 wide, a 13 chevron in ink/tertiary) that opens their menu. 4 of padding, 12 round, surface/elevated, Thread/Floating.

- Tokens: `border/hairline`, `effect/shadow`, `fill/highlight`, `ink/primary`, `ink/secondary`, `ink/tertiary`, `surface/elevated`
- Styles: Thread/Floating
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1619)

### Timeline bar

<img src="pictures/timeline-bar.png" width="384" alt="Timeline bar">

An action’s bar in a timeline: 24 high in a 34 row, 6 round. Rest: timeline/bar. Selected: timeline/bar-selected, its row timeline/row-selected-faint and its label timeline/row-selected. An instant action is a small square. A scene’s span is timeline/scene with each action’s run in timeline/scene-run.

- State: Default, Selected
- Tokens: `timeline/bar`, `timeline/bar-selected`
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1653)

### Track label

<img src="pictures/track-label.png" width="256" alt="Track label">

A timeline row’s label. 34 high, the layer’s name in Track Layer (SF Pro Medium 12, ink/primary), a dot, the action in Track Action (12, ink/secondary). Rows are parted by a 0.5 border/hairline across the full width. A row whose action is selected: timeline/row-selected under its label, timeline/row-selected-faint across its track.

- Tokens: `ink/primary`, `ink/secondary`, `ink/tertiary`
- Styles: Thread/Track Action, Thread/Track Layer
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1429)

### Playhead

<img src="pictures/playhead.png" width="52" alt="Playhead">

A fill/accent pill with the frame or time in Playhead (SF Pro Semibold 11, tabular), ink/on-accent; its line ink/accent, 1 point, down the tracks. Ruler numbers are Ruler (10, ink/tertiary) with dots between; a comment is a 7 point comment/ruler-dot on the ruler, 10 under the pointer.

- Tokens: `fill/accent`, `ink/accent`, `ink/on-accent`
- Styles: Thread/Playhead
- [In Figma](https://www.figma.com/design/52APW41jucO8Thka27x6E8/Thread-DS?node-id=4-1656)
