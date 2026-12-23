---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTextureDescriptor-mipCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTextureDescriptor-mipCount.html"
source_sha256: d953da37ae26261bfbd734e2223c5c223e23f9a58e457570206ae4c220436bad
---

# [GraphicsTextureDescriptor](Rendering.GraphicsTextureDescriptor.md).mipCount

## Declaration

```csharp
public int mipCount;
```

### Description

The number of mipmap levels in this GraphicsTexture.

The value includes the base level, so it must always be 1 or more.
Note that a GraphicsTexture represents what is uploaded to the GPU, so this value may differ from [Texture.mipmapCount](Texture-mipmapCount.md) depending on the values of [Texture2D.activeMipmapLimit](Texture2D-activeMipmapLimit.md) and [Texture2D.streamingMipmaps](Texture2D-streamingMipmaps.md).  
  
 If the [GraphicsTextureDescriptor.format](Rendering.GraphicsTextureDescriptor-format.md) is a depth-only format, then mipCount is ignored.
