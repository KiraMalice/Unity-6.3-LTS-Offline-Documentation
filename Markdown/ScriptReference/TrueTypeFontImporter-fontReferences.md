---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrueTypeFontImporter-fontReferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrueTypeFontImporter-fontReferences.html"
source_sha256: 602b2e9383cb88a19b299059b8102f5b534b41a1d56ddd7e444219cc522abf8b
---

# [TrueTypeFontImporter](TrueTypeFontImporter.md).fontReferences

## Declaration

```csharp
public Font[] fontReferences;
```

### Description

References to other fonts to be used looking for fallbacks.

This is a list of references to other Font assets in your project, which will be used when looking for the fallback fonts listed in fontNames when trying to render a character which is not available in the font. If you set the fallback font names in the Font importer inspector in the editor, Unity will automatically search your project for matching assets and populate the references automatically - so you should only ever need to set this yourself when importing Font assets programmatically.  
  
Additional resources: [TrueTypeFontImporter.fontNames](TrueTypeFontImporter-fontNames.md).
