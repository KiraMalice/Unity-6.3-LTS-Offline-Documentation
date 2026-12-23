---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.FontEngine.TryGetGlyphIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.FontEngine.TryGetGlyphIndex.html"
source_sha256: caafb64656a60984e1384b8b9775de237ca06d6fdc417afe89308aafc4f95f1f
---

# [FontEngine](TextCore.LowLevel.FontEngine.md).TryGetGlyphIndex

## Declaration

```csharp
public static bool TryGetGlyphIndex(uint unicode,
out uint glyphIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unicode | The unicode value of the character for which to lookup the glyph index. |
| glyphIndex | The index of the glyph for the given unicode character or the .notdef glyph (index 0) if no glyph is available for the given Unicode value. |

### Returns

**bool**
Returns true if the given unicode has a glyph index.

### Description

Try to get the glyph index for the character at the given Unicode value.
