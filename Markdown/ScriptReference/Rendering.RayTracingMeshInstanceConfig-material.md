---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-material.html"
source_sha256: d5702ee0a621d72b60d398ec1fa95862f1e86546a8a07299647d0b20e88133bc
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).material

## Declaration

```csharp
public Material material;
```

### Description

The [material](Material.md) the ray tracing instance uses.

This value is optional. If you use ray tracing shaders and don't set a Material, the GPU doesn't execute any code when rays hit an axis-aligned bounding box (AABB) associated with this instance.
