---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.FontEngine.TryGetGlyphWithIndexValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.FontEngine.TryGetGlyphWithIndexValue.html"
source_sha256: fdfed17a02cca02dab0895d0c97f8970bfcac0f4acdc40cd879b48a04b809888
---

# [FontEngine](TextCore.LowLevel.FontEngine.md).TryGetGlyphWithIndexValue

## Declaration

```csharp
public static bool TryGetGlyphWithIndexValue(uint glyphIndex,
TextCore.LowLevel.GlyphLoadFlags flags,
out TextCore.Glyph glyph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| glyphIndex | The index of the glyph that should be loaded. |
| flags | The glyph loading flag that should be used to load the glyph. |
| glyph | The glyph using the provided index or the .notdef glyph (index 0) if no glyph was found at that index. |

### Returns

**bool**
Returns true if a glyph exists at the given index. Otherwise returns false.

### Description

Try loading the glyph for the given index value and if available populate the glyph.
