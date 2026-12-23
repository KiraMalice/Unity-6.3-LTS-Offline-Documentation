---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-instanceTests.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-instanceTests.html"
source_sha256: d0178e574c7427e7f365f854cb9ff32e1829218b56123fd50b987516be2a07c5
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).instanceTests

## Declaration

```csharp
public RayTracingInstanceCullingTest[] instanceTests;
```

### Description

An array of [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md) objects used add Renderers to the acceleration structure based on their layer, [ShadowCastingMode](Rendering.ShadowCastingMode.md) and Material type.

Typically, each ray tracing effect can use a dedicated [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md) configuration. If the array is empty then [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) doesn't have any effect.  
  
For each test that passes, its instanceMask value will be ORed into a final 8-bit ray tracing instance mask. When casting rays on the GPU using *TraceRay* HLSL function, the *instanceInclusionMask* argument of *TraceRay* is ANDed with the final 8-bit instance mask to include or reject ray tracing instances during acceleration structure traversal. This way, an acceleration structure can be used by multiple ray tracing effects, each effect potentially affecting different Materials types or layers.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
