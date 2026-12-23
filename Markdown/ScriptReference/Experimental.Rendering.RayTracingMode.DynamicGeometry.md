---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.RayTracingMode.DynamicGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.RayTracingMode.DynamicGeometry.html"
source_sha256: c6cb175cdeb8fb33817454e7c90b40a83954d94fc8dbfda9ff6e130117928882
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [RayTracingMode](Experimental.Rendering.RayTracingMode.md).DynamicGeometry

## Declaration

```csharp

```

### Description

Use this mode when the associated geometry or transformation can change.

If you add a ray tracing instance that uses this mode to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md), Unity updates the associated geometry acceleration structure (BLAS) every time [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md) is invoked.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
