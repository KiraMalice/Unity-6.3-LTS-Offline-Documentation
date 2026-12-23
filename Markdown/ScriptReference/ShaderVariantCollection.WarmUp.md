---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderVariantCollection.WarmUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderVariantCollection.WarmUp.html"
source_sha256: 4c65143a83aa754bfad8e633edead83bddee66cba5e2a37f0d86a998965ba51c
---

# [ShaderVariantCollection](ShaderVariantCollection.md).WarmUp

## Declaration

```csharp
public void WarmUp();
```

### Description

Prewarms all shader variants in this shader variant collection.

For information on shader loading and prewarming, including a list of different prewarming techniques, see [Shader loading](../Manual/shader-loading.md).  
  
**Warning:** This method is fully supported on DX11 and OpenGL. On DX12, Vulkan, and Metal, the graphics driver might still need to perform work if the vertex layout and/or the render target setup is different from the data used to prewarm it. This can result in wasted work and GPU memory, and still leave visible stalls in your application. [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md) is supported on all graphics APIs.  
  
Additional resources: [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md), [Shader.WarmupAllShaders](Shader.WarmupAllShaders.md), [Shader loading](../Manual/shader-loading.md)
