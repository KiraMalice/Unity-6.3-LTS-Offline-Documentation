---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.FontEngine.TryGetGlyphWithUnicodeValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.FontEngine.TryGetGlyphWithUnicodeValue.html"
source_sha256: 9fc1966c98f30808223066359b7e4e7f34e3a060b0111215d0b750b6746ccca3
---

# [FontEngine](TextCore.LowLevel.FontEngine.md).TryGetGlyphWithUnicodeValue

## Declaration

```csharp
public static bool TryGetGlyphWithUnicodeValue(uint unicode,
TextCore.LowLevel.GlyphLoadFlags flags,
out TextCore.Glyph glyph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The glyph loading flag that should be used to load the glyph. |
| glyph | The glyph using the provided index or the .notdef glyph (index 0) if no glyph was found at that index. |
| unicode | The Unicode value of the character whose glyph should be loaded. |

### Returns

**bool**
Returns true if a glyph exists for the given unicode value. Otherwise returns false.

### Description

Try loading a glyph for the given unicode value. If available, populates the glyph and returns true. Otherwise returns false and populates the glyph with the .notdef / missing glyph data.
