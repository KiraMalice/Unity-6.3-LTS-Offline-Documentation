---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-subMeshFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-subMeshFlags.html"
source_sha256: af2337fa7a902047775aff02c58764dc4f0560dc4fd6ece7a7aa96a9d857841d
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).subMeshFlags

## Declaration

```csharp
public Rendering.RayTracingSubMeshFlags subMeshFlags;
```

### Description

Flags that determine the ray-geometry intersection behavior relative to material type during ray tracing.

The material type can influence the value of this flag. For example if Unity considers the material opaque, you can specify the [RayTracingSubMeshFlags.Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) and [RayTracingSubMeshFlags.ClosestHitOnly](Rendering.RayTracingSubMeshFlags.ClosestHitOnly.md) flags together for maximum ray tracing performance.
