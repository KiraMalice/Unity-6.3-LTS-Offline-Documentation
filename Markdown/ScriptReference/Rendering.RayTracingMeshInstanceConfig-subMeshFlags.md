---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-subMeshFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-subMeshFlags.html"
source_sha256: c7bc8f3e004a6b77e2c1cd8e0df2459f1fd7930cfd5bb231cf456c8b0936c427
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).subMeshFlags

## Declaration

```csharp
public Rendering.RayTracingSubMeshFlags subMeshFlags;
```

### Description

Flags that determine how rays intersect the geometry for each sub-mesh relative to material type during ray tracing.

The material type can influence the value of this flag. For example if Unity considers the material opaque, you can specify the [RayTracingSubMeshFlags.Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) and [RayTracingSubMeshFlags.ClosestHitOnly](Rendering.RayTracingSubMeshFlags.ClosestHitOnly.md) flags together for maximum ray tracing performance.
