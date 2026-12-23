---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.WarmupAllShaders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.WarmupAllShaders.html"
source_sha256: 34f55c22fb2c050ed7695e86511d3040302d9700bdefbb665b3662bc4aa3035b
---

# [Shader](Shader.md).WarmupAllShaders

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void WarmupAllShaders();
```

### Description

Prewarms all shader variants of all Shaders currently in memory.

For information on shader loading and prewarming, including a list of different prewarming techniques, see [Shader loading](../Manual/shader-loading.md).  
  
While this method can be convenient, prewarming a large number of shader variants can result in long load times and high memory usage. If this is a problem, consider placing shader variants in a [ShaderVariantCollection](ShaderVariantCollection.md) instead.  
  
**Warning:** This method is fully supported on DX11 and OpenGL. On DX12, Vulkan, and Metal, the graphics driver might still need to perform work if the vertex layout and/or the render target setup is different from the data used to prewarm it. This can result in wasted work and GPU memory, and still leave visible stalls in your application. [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md) is supported on all graphics APIs.  
  
Additional resources: [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md), [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md), [Shader loading](../Manual/shader-loading.md)
