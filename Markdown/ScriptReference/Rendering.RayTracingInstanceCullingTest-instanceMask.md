---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest-instanceMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest-instanceMask.html"
source_sha256: 8e305c332a096984d554a20c4f3bac3d689cd27dbfdabf66301ed7fc92f3baa0
---

# [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md).instanceMask

## Declaration

```csharp
public uint instanceMask;
```

### Description

An instance mask which affects ray-instance masking during ray tracing on the GPU.

Typically, each ray tracing effect can use a dedicated [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md) configuration and different instanceMask value.  
  
If the test passes, the instanceMask value will be ORed into a final 8-bit ray tracing instance mask. When casting rays on the GPU using *TraceRay* HLSL function, the *instanceInclusionMask* argument of *TraceRay* is ANDed with the final 8-bit instance mask to include or reject ray tracing instances during acceleration structure traversal.
