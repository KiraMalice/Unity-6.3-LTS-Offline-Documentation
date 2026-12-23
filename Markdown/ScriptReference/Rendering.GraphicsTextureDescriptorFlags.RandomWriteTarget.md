---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTextureDescriptorFlags.RandomWriteTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTextureDescriptorFlags.RandomWriteTarget.html"
source_sha256: 89c853f698f9514070f883e7a2a3bfb7a4bff19e504aea01a1dc70b6bd13c874
---

# [GraphicsTextureDescriptorFlags](Rendering.GraphicsTextureDescriptorFlags.md).RandomWriteTarget

## Declaration

```csharp

```

### Description

Allows random write access into this [GraphicsTexture](Rendering.GraphicsTexture.md) on Shader Model 5.0 level shaders.

Allows Shader Model 5.0 level pixel or compute shaders to write into arbitrary locations on this texture, called "unordered access views" in [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md).
Note that this flag does nothing if [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) is not also set.
[GraphicsTextureDescriptor.numSamples](Rendering.GraphicsTextureDescriptor-numSamples.md) must be 1, as random write access is not compatible with anti-aliasing.  
  
Additional resources: [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md).
