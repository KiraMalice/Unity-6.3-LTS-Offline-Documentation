---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-isVolume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-isVolume.html"
source_sha256: 61dfa363a3512e7f5655f27c8a315e2b0fca66d9c8d0f6e27e360bd1b38ba17b
---

**Method group is Obsolete**

# [RenderTexture](RenderTexture.md).isVolume

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool isVolume;
```

### Description

If enabled, this Render Texture will be used as a [Texture3D](Texture3D.md).

Volumetric render textures currently only work on [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md). You can render into them using "random access writes" from
a pixel shader or a compute shader.  
  
Additional resources: [volumeDepth](RenderTexture-volumeDepth.md), [enableRandomWrite](RenderTexture-enableRandomWrite.md).
