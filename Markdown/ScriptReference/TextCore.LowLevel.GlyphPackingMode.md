---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.GlyphPackingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.GlyphPackingMode.html"
source_sha256: db5412c4da70c3e69ab41f43b5d6f6bc3121a21ed5c70d441412180a5f31d844
---

# GlyphPackingMode

enumeration

## Declaration

```csharp

```

### Description

The modes available when packing glyphs into an atlas texture.

### Properties

| Property | Description |
| --- | --- |
| [BestShortSideFit](TextCore.LowLevel.GlyphPackingMode.BestShortSideFit.md) | Place the glyph against the short side of a free space to minimize the length of the shorter leftover side. |
| [BestLongSideFit](TextCore.LowLevel.GlyphPackingMode.BestLongSideFit.md) | Place the glyph against the longer side of a free space to minimize the length of the longer leftover side. |
| [BestAreaFit](TextCore.LowLevel.GlyphPackingMode.BestAreaFit.md) | Place the glyph into the smallest free space available in which it can fit. |
| [BottomLeftRule](TextCore.LowLevel.GlyphPackingMode.BottomLeftRule.md) | Place the glyph into available free space in a Tetris like fashion. |
| [ContactPointRule](TextCore.LowLevel.GlyphPackingMode.ContactPointRule.md) | Place the glyph into the available free space by trying to maximize the contact point between it and other glyphs. |
