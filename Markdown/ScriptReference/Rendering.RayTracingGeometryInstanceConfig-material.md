---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-material.html"
source_sha256: 8e0a7526e23a3c9da69647aef48bfc8ea5a0df12fa4c2ae77faa9e4c2a74944e
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).material

## Declaration

```csharp
public Material material;
```

### Description

The [material](Material.md) the ray tracing instance uses.

This value is optional. If you use ray tracing shaders and don't set a Material, the GPU doesn't execute any code when rays hit the geometry associated with this ray tracing instance.
