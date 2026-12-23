---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureWrapMode.Clamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureWrapMode.Clamp.html"
source_sha256: 1663fe7469b79e0f50f08d349b34ac61714cca15deb7c967e3708077c427802c
---

# [TextureWrapMode](TextureWrapMode.md).Clamp

## Declaration

```csharp

```

### Description

Clamps the texture to the last pixel at the edge.

This is useful for preventing wrapping artifacts when mapping an image onto an object and you don't want the texture to tile.
UV coordinates will be clamped to the range 0...1. When UVs are larger than 1 or smaller than 0, the last pixel at the border will be used.  
  
This mode is called "clamp to edge" in graphics APIs like Vulkan, Metal and OpenGL.  
  
Additional resources: [Texture.wrapMode](Texture-wrapMode.md), [texture assets](../Manual/class-TextureImporter.md).
