---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubMeshFlagsConfig-opaqueMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubMeshFlagsConfig-opaqueMaterials.html"
source_sha256: a6c5fc91679954d6136a669154b918b771b270fa83b9ee413bb88d3002a9e7f0
---

# [RayTracingSubMeshFlagsConfig](Rendering.RayTracingSubMeshFlagsConfig.md).opaqueMaterials

## Declaration

```csharp
public Rendering.RayTracingSubMeshFlags opaqueMaterials;
```

### Description

The corresponding [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md) value for opaque Materials.

To maximize ray tracing performance on the GPU, [RayTracingSubMeshFlags.Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) combined with [RayTracingSubMeshFlags.ClosestHitOnly](Rendering.RayTracingSubMeshFlags.ClosestHitOnly.md) is recommended. This flags combination will ensure that *any hit shaders* are not invoked during acceleration structure traversal when rays hit opaque geometries.  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
