---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle.html"
source_sha256: 9c4f5b11d5fc8bd8fca1a362cc74aac1bf712be2e20857a546e08e92c2dc4940
---

# GUIStyle

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp

```

### Description

Styling information for GUI elements.

Most GUI functions accept an optional GUIStyle parameter to override the default style. This allows coloring, fonts and other details to be changed and switched for different states (eg, when the mouse is hovering over the control). Where a consistent look-and-feel is required over a whole GUI design, the GUISkin class is a useful way to collect a set of GUIStyle settings and apply them all at once.

### Static Properties

| Property | Description |
| --- | --- |
| [none](GUIStyle-none.md) | Shortcut for an empty GUIStyle. |

### Properties

| Property | Description |
| --- | --- |
| [active](GUIStyle-active.md) | Rendering settings for when the control is pressed down. |
| [alignment](GUIStyle-alignment.md) | Text alignment. |
| [border](GUIStyle-border.md) | The borders of all background images. |
| [clipping](GUIStyle-clipping.md) | What to do when the contents to be rendered is too large to fit within the area given. |
| [contentOffset](GUIStyle-contentOffset.md) | Pixel offset to apply to the content of this GUIstyle. |
| [fixedHeight](GUIStyle-fixedHeight.md) | If non-0, any GUI elements rendered with this style will have the height specified here. |
| [fixedWidth](GUIStyle-fixedWidth.md) | If non-0, any GUI elements rendered with this style will have the width specified here. |
| [focused](GUIStyle-focused.md) | Rendering settings for when the element has keyboard focus. |
| [font](GUIStyle-font.md) | The font to use for rendering. If null, the default font for the current GUISkin is used instead. |
| [fontSize](GUIStyle-fontSize.md) | The font size to use (for dynamic fonts). |
| [fontStyle](GUIStyle-fontStyle.md) | The font style to use (for dynamic fonts). |
| [hover](GUIStyle-hover.md) | Rendering settings for when the mouse is hovering over the control. |
| [imagePosition](GUIStyle-imagePosition.md) | How image and text of the GUIContent is combined. |
| [lineHeight](GUIStyle-lineHeight.md) | The height of one line of text with this style, measured in pixels. (Read Only) |
| [margin](GUIStyle-margin.md) | The margins between elements rendered in this style and any other GUI elements. |
| [name](GUIStyle-name.md) | The name of this GUIStyle. Used for getting them based on name. |
| [normal](GUIStyle-normal.md) | Rendering settings for when the component is displayed normally. |
| [onActive](GUIStyle-onActive.md) | Rendering settings for when the element is turned on and pressed down. |
| [onFocused](GUIStyle-onFocused.md) | Rendering settings for when the element has keyboard and is turned on. |
| [onHover](GUIStyle-onHover.md) | Rendering settings for when the control is turned on and the mouse is hovering it. |
| [onNormal](GUIStyle-onNormal.md) | Rendering settings for when the control is turned on. |
| [overflow](GUIStyle-overflow.md) | Extra space to be added to the background image. |
| [padding](GUIStyle-padding.md) | Space from the edge of GUIStyle to the start of the contents. |
| [richText](GUIStyle-richText.md) | Enable HTML-style tags for Text Formatting Markup. |
| [stretchHeight](GUIStyle-stretchHeight.md) | Can GUI elements of this style be stretched vertically for better layout? |
| [stretchWidth](GUIStyle-stretchWidth.md) | Can GUI elements of this style be stretched horizontally for better layouting? |
| [wordWrap](GUIStyle-wordWrap.md) | Should the text be wordwrapped? |

### Constructors

| Constructor | Description |
| --- | --- |
| [GUIStyle](GUIStyle-ctor.md) | Constructor for empty GUIStyle. |

### Public Methods

| Method | Description |
| --- | --- |
| [CalcHeight](GUIStyle.CalcHeight.md) | How tall this element will be when rendered with content and a specific width. |
| [CalcMinMaxWidth](GUIStyle.CalcMinMaxWidth.md) | Calculate the minimum and maximum widths for this style rendered with content. |
| [CalcScreenSize](GUIStyle.CalcScreenSize.md) | Calculate the size of an element formatted with this style, and a given space to content. |
| [CalcSize](GUIStyle.CalcSize.md) | Calculate the size of some content if it is rendered with this style. |
| [Draw](GUIStyle.Draw.md) | Draw this GUIStyle on to the screen, internal version. |
| [DrawCursor](GUIStyle.DrawCursor.md) | Draw this GUIStyle with selected content. |
| [DrawWithTextSelection](GUIStyle.DrawWithTextSelection.md) | Draw this GUIStyle with selected content. |
| [GetCursorPixelPosition](GUIStyle.GetCursorPixelPosition.md) | Get the pixel position of a given string index. |
| [GetCursorStringIndex](GUIStyle.GetCursorStringIndex.md) | Get the cursor position (indexing into contents.text) when the user clicked at cursorPixelPosition. |

### Operators

| Operator | Description |
| --- | --- |
| [GUIStyle](GUIStyle-operator_string.md) | Get a named GUI style from the current skin. |
