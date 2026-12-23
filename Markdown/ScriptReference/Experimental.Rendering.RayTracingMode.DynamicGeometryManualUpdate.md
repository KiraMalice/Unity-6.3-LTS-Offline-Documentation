---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.RayTracingMode.DynamicGeometryManualUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.RayTracingMode.DynamicGeometryManualUpdate.html"
source_sha256: 5666e9029b7ebb7d8448dc21176b3d89eadebf840561acefc5a42c0693044b75
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [RayTracingMode](Experimental.Rendering.RayTracingMode.md).DynamicGeometryManualUpdate

## Declaration

```csharp

```

### Description

Use this mode when the associated geometry or transformation can change. Call [RayTracingAccelerationStructure.UpdateInstanceGeometry](Rendering.RayTracingAccelerationStructure.UpdateInstanceGeometry.md) to mark the geometry as dirty.

If you add a ray tracing instance that uses this mode to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) and its geometry is dirty, Unity updates the associated geometry acceleration structure (BLAS) when [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md) is invoked. After invoking one of these functions, the geometry isn't considered dirty anymore.  
  
Additional resources: [RayTracingAccelerationStructure.UpdateInstanceGeometry](Rendering.RayTracingAccelerationStructure.UpdateInstanceGeometry.md), [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
