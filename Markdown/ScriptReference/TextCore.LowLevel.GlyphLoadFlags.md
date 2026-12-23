---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.GlyphLoadFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.GlyphLoadFlags.html"
source_sha256: ff770ca9faa5593b6b7b93828a099cdcce9ce95246be56c5939a06984175a125
---

# GlyphLoadFlags

enumeration

## Declaration

```csharp

```

### Description

The various options (flags) used by the FontEngine when loading glyphs from a font face.

### Properties

| Property | Description |
| --- | --- |
| [LOAD\_DEFAULT](TextCore.LowLevel.GlyphLoadFlags.LOAD_DEFAULT.md) | Load glyph metrics and bitmap representation if available for the current face size. |
| [LOAD\_NO\_SCALE](TextCore.LowLevel.GlyphLoadFlags.LOAD_NO_SCALE.md) | Load glyphs at default font units without scaling. This flag implies LOAD\_NO\_HINTING and LOAD\_NO\_BITMAP and unsets LOAD\_RENDER. |
| [LOAD\_NO\_HINTING](TextCore.LowLevel.GlyphLoadFlags.LOAD_NO_HINTING.md) | Load glyphs without hinting. |
| [LOAD\_RENDER](TextCore.LowLevel.GlyphLoadFlags.LOAD_RENDER.md) | Load glyph metrics and render outline using 8-bit or antialiased image of the glyph. |
| [LOAD\_NO\_BITMAP](TextCore.LowLevel.GlyphLoadFlags.LOAD_NO_BITMAP.md) | Load glyphs and ignore embedded bitmap strikes. |
| [LOAD\_FORCE\_AUTOHINT](TextCore.LowLevel.GlyphLoadFlags.LOAD_FORCE_AUTOHINT.md) | Load glyphs using the auto hinter instead of the font's native hinter. |
| [LOAD\_MONOCHROME](TextCore.LowLevel.GlyphLoadFlags.LOAD_MONOCHROME.md) | Load glyph metrics and render outline using 1-bit monochrome. |
| [LOAD\_NO\_AUTOHINT](TextCore.LowLevel.GlyphLoadFlags.LOAD_NO_AUTOHINT.md) | Load glyphs using the font's native hinter. |
| [LOAD\_COLOR](TextCore.LowLevel.GlyphLoadFlags.LOAD_COLOR.md) | Load glyph metrics and render using color bitmaps. |
| [LOAD\_COMPUTE\_METRICS](TextCore.LowLevel.GlyphLoadFlags.LOAD_COMPUTE_METRICS.md) | Load glyph metrics without using the 'hdmx' table. This flag is mostly used to validate font data. |
| [LOAD\_BITMAP\_METRICS\_ONLY](TextCore.LowLevel.GlyphLoadFlags.LOAD_BITMAP_METRICS_ONLY.md) | Load glyph metrics without allocating and loading the bitmap data. |
