---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.BC7.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.BC7.html"
source_sha256: 30b3ccdac0d0b0a222ae060b33559f04486c9678d36b90f10cd5566193f30790
---

# [TextureFormat](TextureFormat.md).BC7

## Declaration

```csharp

```

### Description

High quality compressed color texture format.

BC7 format compresses textures to 8 bits per pixel, and is supported on DX11-class PC hardware, as well as PS4 and XboxOne.  
  
Generally it produces better quality than the more widely available [DXT5](TextureFormat.DXT5.md) format, however it requires a modern GPU, and texture compression during import time is often slower too. Note that BC7 is not available on Mac when using OpenGL.  
  
When loading BC7 textures on a platform that does not support it, the texture will be decompressed into [RGBA32](TextureFormat.RGBA32.md) format (32 bits per pixel) at load time.  
  
Additional resources: [Texture2D.format](Texture2D-format.md), [texture assets](../Manual/Textures.md).
