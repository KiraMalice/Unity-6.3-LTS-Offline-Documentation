---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureWrapMode.MirrorOnce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureWrapMode.MirrorOnce.html"
source_sha256: f06854a7abd786d2c273d3ef2734532495532ba19e56ece6d4d4708b0fcba249
---

# [TextureWrapMode](TextureWrapMode.md).MirrorOnce

## Declaration

```csharp

```

### Description

Mirrors the texture once, then clamps to edge pixels.

This effectively mirrors the texture around zero UV coordinates, and repeats edge pixel values when outside of [-1..1] range.  
  
This mode is called "mirror and clamp to edge" in graphics APIs like Vulkan, Metal and OpenGL. This feature is not always supported when using OpenGL ES and Vulkan graphics APIs, specifically on ARM and Qualcomm GPUs platforms. Check [SystemInfo.supportsTextureWrapMirrorOnce](SystemInfo-supportsTextureWrapMirrorOnce.md) to figure out whether the system is capable..  
  
Additional resources: [Texture.wrapMode](Texture-wrapMode.md), [texture assets](../Manual/class-TextureImporter.md), [SystemInfo.supportsTextureWrapMirrorOnce](SystemInfo-supportsTextureWrapMirrorOnce.md).
