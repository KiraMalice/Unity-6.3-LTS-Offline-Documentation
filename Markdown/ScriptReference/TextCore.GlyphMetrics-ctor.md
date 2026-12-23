---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.GlyphMetrics-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.GlyphMetrics-ctor.html"
source_sha256: 75e7d3133c868f0cd73d65d4b4061aaffe2fea4362ed11343f610724fd96067c
---

# GlyphMetrics Constructor

## Declaration

```csharp
public GlyphMetrics(float width,
float height,
float bearingX,
float bearingY,
float advance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width of the glyph. |
| height | The height of the glyph. |
| bearingX | The horizontal bearingX. |
| bearingY | The horizontal bearingY. |
| advance | The horizontal advance. |

### Description

Constructs a new GlyphMetrics structure.

The horizontal bearingX represents the distance from the current drawing position (origin) relative to the element's left bounding box edge (bbox).  
  
The horizontal bearingY represents the distance from the current drawing position (origin) relative to the element's top bounding box edge (bbox). This represents the top of the text element.  
  
The horizontal advance represents the distance to increase (left to right) or decrease (right to left) the drawing position relative to the origin of the text element. This represents the origin of the next text element.
