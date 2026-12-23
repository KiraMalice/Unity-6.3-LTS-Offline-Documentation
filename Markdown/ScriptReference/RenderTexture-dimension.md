---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-dimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-dimension.html"
source_sha256: 3fcbce2cee7a3d6f6cd32696783bbb4967fa4081fda9e0b81598784e0b55e7ef
---

# [RenderTexture](RenderTexture.md).dimension

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public Rendering.TextureDimension dimension;
```

### Description

Dimensionality (type) of the render texture.

By default render textures are "2D" type, but it is also possible to have
Cubemap or 3D render textures by changing dimension before they are created.  
  
[Cubemap](Cubemap.md) render textures are most often used for dynamic cubemap reflections, see [Camera.RenderToCubemap](Camera.RenderToCubemap.md).
A cubemap render texture must have the same [width](RenderTexture-width.md) and [height](RenderTexture-height.md), and must be power of two size.  
  
3D (volumetric) render textures currently only work on compute shader capable platforms (like [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md)). You can render into them using "random access writes" from a pixel shader or a compute shader. Use [volumeDepth](RenderTexture-volumeDepth.md) to set 3D depth, and [enableRandomWrite](RenderTexture-enableRandomWrite.md) to enable arbitrary writes into it.  
  
Additional resources: [TextureDimension](Rendering.TextureDimension.md).
