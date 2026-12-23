---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-material.html"
source_sha256: 97a5bb511dc9833bcb6ba38ea36b7c1212e6e7e38e73249311366ed225acbead
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).material

## Declaration

```csharp
public Material material;
```

### Description

The [Material](Material.md) the ray tracing instance uses.

This value is optional. If you use ray tracing shaders and don't set a Material, the GPU doesn't execute any code when rays hit an axis-aligned bounding box (AABB) associated with this instance.
