---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextGenerationSettings-alignByGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextGenerationSettings-alignByGeometry.html"
source_sha256: 776a4a0f825da203dec56fe0611efa7ce72ff26a97d689ca5d68759ce4c27a97
---

# [TextGenerationSettings](TextGenerationSettings.md).alignByGeometry

## Declaration

```csharp
public bool alignByGeometry;
```

### Description

Use the extents of glyph geometry to perform horizontal alignment rather than glyph metrics.

This can result in better fitting left and right alignment, but may result in incorrect positioning when attempting to overlay multiple fonts (such as a specialized outline font) on top of each other.
