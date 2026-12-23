---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-wrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-wrapMode.html"
source_sha256: 529cae0adcd15903678c2dd1f142466cba2bf46e587d4e9fe14f5cbcc7127efd
---

# [TextureImporterSettings](TextureImporterSettings.md).wrapMode

## Declaration

```csharp
public TextureWrapMode wrapMode;
```

### Description

Texture coordinate wrapping mode.

Using `wrapMode` sets the same wrapping mode on all axes. Different per-axis wrap modes can be set using [wrapModeU](TextureImporterSettings-wrapModeU.md), [wrapModeV](TextureImporterSettings-wrapModeV.md), [wrapModeW](TextureImporterSettings-wrapModeW.md).
Querying the value returns the U axis wrap mode (same as [wrapModeU](TextureImporterSettings-wrapModeU.md) getter).  
  
Additional resources: [Texture.wrapMode](Texture-wrapMode.md), [texture assets](../Manual/class-TextureImporter.md).
