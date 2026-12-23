---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-enableRandomWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-enableRandomWrite.html"
source_sha256: 115b2aa7dfe55a345271652dfed9e18242e6e993528a663107c95a3111322835
---

# [RenderTexture](RenderTexture.md).enableRandomWrite

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool enableRandomWrite;
```

### Description

Enable random access write into this render texture on Shader Model 5.0 level shaders.

Shader Model 5.0 level pixel or compute shaders can write into arbitrary locations of some textures, called "unordered access views" in [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md). Set this flag before creating your render texture to enable this capability.  
  
When a texture has this flag set, it can be written into as one RWTexture\* resources in HLSL or image resources in GLSL. It can also be set as random access write target for pixel shaders using [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).  
  
Use [SystemInfo.SupportsRandomWriteOnRenderTextureFormat](SystemInfo.SupportsRandomWriteOnRenderTextureFormat.md) to validate if a given format can be used as this depends on the graphics API/hardware/driver.  
  
Additional resources: [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md), [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md) [SystemInfo.SupportsRandomWriteOnRenderTextureFormat](SystemInfo.SupportsRandomWriteOnRenderTextureFormat.md).
