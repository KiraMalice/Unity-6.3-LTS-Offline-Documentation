---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ShaderWarmupSetup-vdecl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ShaderWarmupSetup-vdecl.html"
source_sha256: c4e87ba409196ea97ed9c3bac0290199c23b9e01b0b75969837098be202b623c
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ShaderWarmupSetup](Experimental.Rendering.ShaderWarmupSetup.md).vdecl

## Declaration

```csharp
public VertexAttributeDescriptor[] vdecl;
```

### Description

The vertex data layout to use when prewarming shader variants.

For information on shader loading and prewarming, including a list of different prewarming techniques, see [Shader loading](../Manual/shader-loading.md).  
  
On modern graphics APIs, such as DX12, Metal, and Vulkan, the graphics driver uses the vertex data layout when it creates shader progams. Use this to correctly prewarm shader variants for these graphics APIs.  
  
Additional resources: [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md), [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md), [Shader loading](../Manual/shader-loading.md)
