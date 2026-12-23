---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrueTypeFontImporter-fontNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrueTypeFontImporter-fontNames.html"
source_sha256: 92e8cb9701ea4900a63ed5e77108a54a5e0b47462ed123687856e02c170423f5
---

# [TrueTypeFontImporter](TrueTypeFontImporter.md).fontNames

## Declaration

```csharp
public string[] fontNames;
```

### Description

An array of font names, to be used when includeFontData is set to false.

If you a trying to render a glyph which is not available in this font, Unity will walk through the list of font names given to find another font which has that glyph. For each name on the list, it will first search the supplied fontReferences for matching fonts in your project and then it will search fonts installed in the OS for matching fonts.  
  
Additional resources: [TrueTypeFontImporter.fontReferences](TrueTypeFontImporter-fontReferences.md).
