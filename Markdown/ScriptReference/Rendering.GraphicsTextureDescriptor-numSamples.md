---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTextureDescriptor-numSamples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTextureDescriptor-numSamples.html"
source_sha256: eee6aecad208ce70ea3561964d2c8be683738642247f7b106dd025f3f41591e5
---

# [GraphicsTextureDescriptor](Rendering.GraphicsTextureDescriptor.md).numSamples

## Declaration

```csharp
public int numSamples;
```

### Description

The number of samples per pixel in the GraphicsTexture.

Must always be 1 or more. A value greater than 1 indicates that the GraphicsTexture is using multi-sampled anti-aliasing,
which requires [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) to be set. Anti-aliasing is not compatible with [GraphicsTextureDescriptorFlags.RandomWriteTarget](Rendering.GraphicsTextureDescriptorFlags.RandomWriteTarget.md).
