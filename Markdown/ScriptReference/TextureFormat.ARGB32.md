---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.ARGB32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.ARGB32.html"
source_sha256: c973673a0f1096e44abd8a78fa9ebcc5a01860a7db121dcb3cde6fdded1ae438
---

# [TextureFormat](TextureFormat.md).ARGB32

## Declaration

```csharp

```

### Description

Color with alpha texture format, 8-bits per channel.

Each of RGBA color channels is stored as an 8-bit value in [0..1] range. In memory, the channel data is ordered this way: A, R, G, B bytes one after another.  
  
Note that [RGBA32](TextureFormat.RGBA32.md) format might be slightly more efficient as the data layout in memory more
closely matches what the graphics APIs expect.  
  
Additional resources: [Texture2D](Texture2D.md), [texture assets](../Manual/Textures.md).
