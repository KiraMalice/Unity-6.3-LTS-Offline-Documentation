---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-wrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-wrapMode.html"
source_sha256: b874614f4141ceaa7fd3d08bca658ac585da6b73080e80b8f8e348a897acd293
---

# [TextureImporter](TextureImporter.md).wrapMode

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public TextureWrapMode wrapMode;
```

### Description

Texture coordinate wrapping mode.

Using `wrapMode` sets the same wrapping mode on all axes. Different per-axis wrap modes can be set using [wrapModeU](TextureImporter-wrapModeU.md), [wrapModeV](TextureImporter-wrapModeV.md), [wrapModeW](TextureImporter-wrapModeW.md).
Querying the value returns the U axis wrap mode (same as [wrapModeU](TextureImporter-wrapModeU.md) getter).  
  
Additional resources: [Texture.wrapMode](Texture-wrapMode.md), [texture assets](../Manual/class-TextureImporter.md).
