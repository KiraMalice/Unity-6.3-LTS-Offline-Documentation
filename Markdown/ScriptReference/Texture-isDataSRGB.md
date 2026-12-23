---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-isDataSRGB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-isDataSRGB.html"
source_sha256: da4f26f60a05b4f0e6d58ecf996eceedb58547e5fe79b348b3c9ab0f4f5e3c73
---

# [Texture](Texture.md).isDataSRGB

## Declaration

```csharp
public bool isDataSRGB;
```

### Description

Returns `true` if the texture pixel data is in sRGB color space.

This property describes whether the texture pixel data on disk, CPU memory, and GPU memory is in sRGB color space. Use [GraphicsFormatUtility.IsSRGBFormat](Experimental.Rendering.GraphicsFormatUtility.IsSRGBFormat.md) with [Texture.graphicsFormat](Texture-graphicsFormat.md) to check the GPU texture color space, which determines how Unity samples the pixel data on the GPU.  
  
Additional resources: [Linear and Gamma rendering](../Manual/LinearLighting.md).
