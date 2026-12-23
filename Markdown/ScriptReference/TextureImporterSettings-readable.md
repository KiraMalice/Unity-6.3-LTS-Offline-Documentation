---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-readable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-readable.html"
source_sha256: 7235116ce80ef49482ab4138a5ccbaa0ee4fae4287ff108e942f604a3817796e
---

# [TextureImporterSettings](TextureImporterSettings.md).readable

## Declaration

```csharp
public bool readable;
```

### Description

Is texture data readable from scripts.

Texture has to be set as "readable" in order for [Texture2D.GetPixel](Texture2D.GetPixel.md), [Texture2D.GetPixels](Texture2D.GetPixels.md) and similar functions
to work. Textures are **not** set as readable by default.  
  
When texture is not readable, it consumes much less memory, because a system-memory copy does not have
to be kept around after texture is uploaded to the graphics API.
