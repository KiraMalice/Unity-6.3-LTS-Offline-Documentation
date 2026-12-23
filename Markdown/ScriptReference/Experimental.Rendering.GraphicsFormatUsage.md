---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUsage.html"
source_sha256: 26f0457874f3357c302b680091e014c484b77b9d45b6069ef1e21b336efce413
---

# GraphicsFormatUsage

enumeration

## Declaration

```csharp

```

### Description

Use this format usages to figure out the capabilities of specific [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md)

Each graphics card may not support all usages across formats. Use [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) to check which usages the graphics card supports.  
  
Additional resources: [Texture2D](Texture2D.md), [texture assets](../Manual/Textures.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Experimental.Rendering.GraphicsFormatUsage.None.md) | No flags are set. |
| [Sample](Experimental.Rendering.GraphicsFormatUsage.Sample.md) | Use this to create and sample textures. |
| [Linear](Experimental.Rendering.GraphicsFormatUsage.Linear.md) | Use this to sample textures with a linear filter. This is for regular texture sampling (non-shadow compare). Rentertextures created using ShadowSamplingMode.CompareDepths always support linear filtering on the comparison result. |
| [Sparse](Experimental.Rendering.GraphicsFormatUsage.Sparse.md) | Use this to create sparse textures |
| [Render](Experimental.Rendering.GraphicsFormatUsage.Render.md) | Use this to create and render to a rendertexture. |
| [Blend](Experimental.Rendering.GraphicsFormatUsage.Blend.md) | Use this to blend on a rendertexture. |
| [GetPixels](Experimental.Rendering.GraphicsFormatUsage.GetPixels.md) | Use this to get pixel data from a texture. |
| [SetPixels](Experimental.Rendering.GraphicsFormatUsage.SetPixels.md) | Use this to set pixel data to a texture. |
| [SetPixels32](Experimental.Rendering.GraphicsFormatUsage.SetPixels32.md) | Use this to set pixel data to a texture using `SetPixels32`. |
| [ReadPixels](Experimental.Rendering.GraphicsFormatUsage.ReadPixels.md) | Use this to read back pixels data from a rendertexture. |
| [LoadStore](Experimental.Rendering.GraphicsFormatUsage.LoadStore.md) | Use this to perform resource load and store on a texture |
| [MSAA2x](Experimental.Rendering.GraphicsFormatUsage.MSAA2x.md) | Use this to create and render to a MSAA 2X rendertexture. |
| [MSAA4x](Experimental.Rendering.GraphicsFormatUsage.MSAA4x.md) | Use this to create and render to a MSAA 4X rendertexture. |
| [MSAA8x](Experimental.Rendering.GraphicsFormatUsage.MSAA8x.md) | Use this to create and render to a MSAA 8X rendertexture. |
| [StencilSampling](Experimental.Rendering.GraphicsFormatUsage.StencilSampling.md) | Use this to create and render to the Stencil sub element of a RenderTexture. |
