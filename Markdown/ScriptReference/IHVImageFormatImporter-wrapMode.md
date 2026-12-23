---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IHVImageFormatImporter-wrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IHVImageFormatImporter-wrapMode.html"
source_sha256: f14e757da8ae0a7db67536f78cb408293fac089ee43a3b75b1ea68d3b2473a02
---

# [IHVImageFormatImporter](IHVImageFormatImporter.md).wrapMode

## Declaration

```csharp
public TextureWrapMode wrapMode;
```

### Description

Texture coordinate wrapping mode.

Using `wrapMode` sets the same wrapping mode on all axes. Different per-axis wrap modes can be set using [wrapModeU](IHVImageFormatImporter-wrapModeU.md), [wrapModeV](IHVImageFormatImporter-wrapModeV.md), [wrapModeW](IHVImageFormatImporter-wrapModeW.md).
Querying the value returns the U axis wrap mode (same as [wrapModeU](IHVImageFormatImporter-wrapModeU.md) getter).  
  
Additional resources: [Texture.wrapMode](Texture-wrapMode.md), [texture assets](../Manual/class-TextureImporter.md).
