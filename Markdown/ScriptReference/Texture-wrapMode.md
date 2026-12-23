---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-wrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-wrapMode.html"
source_sha256: 6ba184cd5711f7131a9544da6e42d7166fc303d02769f6c193b585b43f6f58a4
---

# [Texture](Texture.md).wrapMode

## Declaration

```csharp
public TextureWrapMode wrapMode;
```

### Description

Options for sampling a texture if a texture coordinate is outside the [0, 1] range.

Using `wrapMode` sets the same wrapping mode on all axes. Different per-axis wrap modes can be set using [wrapModeU](Texture-wrapModeU.md), [wrapModeV](Texture-wrapModeV.md), [wrapModeW](Texture-wrapModeW.md).
Querying the value returns the U axis wrap mode (same as [wrapModeU](Texture-wrapModeU.md) getter).  
  
Additional resources: [TextureWrapMode](TextureWrapMode.md), [Texture assets](../Manual/class-TextureImporter.md).
