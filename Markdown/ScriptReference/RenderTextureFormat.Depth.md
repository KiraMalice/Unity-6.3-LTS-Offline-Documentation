---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureFormat.Depth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureFormat.Depth.html"
source_sha256: e3ed4e35d59dcbd6e723982d1aaead4a86f9457aecea91e6bf35e3f847200339
---

# [RenderTextureFormat](RenderTextureFormat.md).Depth

## Declaration

```csharp

```

### Description

A depth render texture format.

Depth format is used to render high precision "depth" value into a render texture. Which format
is actually used depends on platform support and on the number of depth bits you request through the constructor.  
  
You can also set an exact depth-stencil format with [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md) or a
[RenderTexture](RenderTexture.md) constructor that takes [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md). Use [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) to check your platform supports this.  
  
When writing
shaders that use or render into a depth texture, care must be taken to ensure that they work both
on OpenGL and on Direct3D, see [depth textures documentation](../Manual/SL-CameraDepthTexture.md).  
  
Note that not all graphics cards support depth textures. Use [SystemInfo.SupportsRenderTextureFormat](SystemInfo.SupportsRenderTextureFormat.md)
to check for support.  
  
Additional resources: [RenderTexture](RenderTexture.md) class, [SystemInfo.SupportsRenderTextureFormat](SystemInfo.SupportsRenderTextureFormat.md).
