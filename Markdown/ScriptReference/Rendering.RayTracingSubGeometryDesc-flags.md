---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubGeometryDesc-flags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubGeometryDesc-flags.html"
source_sha256: cfef402437ba3777e9484a37317b5f2929e2dd257b533a86c5cd9f7e14a7057d
---

# [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).flags

## Declaration

```csharp
public Rendering.RayTracingSubMeshFlags flags;
```

### Description

Flags that determine the ray-geometry intersection behavior relative to a material used together with this geometry configuration during ray tracing.

The material type can influence the value of this flag. For example if Unity considers the material opaque, you can specify the [RayTracingSubMeshFlags.Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) and [RayTracingSubMeshFlags.ClosestHitOnly](Rendering.RayTracingSubMeshFlags.ClosestHitOnly.md) flags together for maximum ray tracing performance.
