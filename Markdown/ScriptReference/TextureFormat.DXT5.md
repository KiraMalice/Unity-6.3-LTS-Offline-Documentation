---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.DXT5.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.DXT5.html"
source_sha256: 222a0a5937db6656f3c95216421ed7000d2c3ae547e79ce9c0f9c2c9e58c9e5c
---

# [TextureFormat](TextureFormat.md).DXT5

## Declaration

```csharp

```

### Description

Compressed color with alpha channel texture format.

DXT5 (BC3) format compresses textures to 8 bits per pixel, and is widely supported on PC and console platforms.  
  
It is a good format to compress most of RGBA textures. For RGB (without alpha) textures, [DXT1](TextureFormat.DXT1.md) is better. When targeting DX11-class hardware (modern PC, PS4, XboxOne), using [BC7](TextureFormat.BC7.md) might be useful, since compression quality is often better.  
  
Additional resources: [Texture2D.format](Texture2D-format.md), [texture assets](../Manual/Textures.md).
