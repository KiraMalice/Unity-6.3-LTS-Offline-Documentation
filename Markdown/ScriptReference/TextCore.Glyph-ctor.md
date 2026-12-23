---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.Glyph-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.Glyph-ctor.html"
source_sha256: 8a67d8d0099e48b5a5e9ba34f46022bd8dad10a6d3fc8524cf12f475d36efc7b
---

# Glyph Constructor

## Declaration

```csharp
public Glyph();
```

## Declaration

```csharp
public Glyph(TextCore.Glyph glyph);
```

## Declaration

```csharp
public Glyph(uint index,
TextCore.GlyphMetrics metrics,
TextCore.GlyphRect glyphRect);
```

## Declaration

```csharp
public Glyph(uint index,
TextCore.GlyphMetrics metrics,
TextCore.GlyphRect glyphRect,
float scale,
int atlasIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| glyph | Glyph used as a reference for the new glyph. |
| index | The index of the glyph in the font file. |
| metrics | The metrics of the glyph. |
| glyphRect | The GlyphRect defining the position of the glyph in the atlas texture. |
| scale | The relative scale of the glyph. |
| atlasIndex | The index of the atlas texture that contains the glyph. |

### Description

Constructor for a new glyph.
