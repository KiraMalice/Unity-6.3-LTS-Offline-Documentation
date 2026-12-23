---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderVariantCollection.WarmUpProgressively.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderVariantCollection.WarmUpProgressively.html"
source_sha256: 1321c32abf8b19df7c5b8762166a73406d6b6d637b31315d4771239cc0a57d85
---

# [ShaderVariantCollection](ShaderVariantCollection.md).WarmUpProgressively

## Declaration

```csharp
public bool WarmUpProgressively(int variantCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| variantCount | The maximum number of variants to warm up. |

### Returns

**bool**
True if all variants in this shader variant collection have been warmed up, false otherwise.

### Description

Prewarms the given number of shader variants in this shader variant collection.

For information on shader loading and prewarming, including a list of different prewarming techniques, see [Shader loading](../Manual/shader-loading.md).  
  
**Warning:** This method is fully supported on DX11 and OpenGL. On DX12, Vulkan, and Metal, the graphics driver might still perform work if the vertex layout or the render target setup is different from the data used to prewarm it. This can result in wasted work and GPU memory, and leave visible stalls in your application. [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md) is supported on all graphics APIs.  
  
Additional resources: [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md), [Shader.WarmupAllShaders](Shader.WarmupAllShaders.md), [Shader loading](../Manual/shader-loading.md)
