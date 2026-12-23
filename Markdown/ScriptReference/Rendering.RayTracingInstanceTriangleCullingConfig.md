---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceTriangleCullingConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceTriangleCullingConfig.html"
source_sha256: f4f12482fef5001c1e3cff6e160d5a7f6329ac05c8772c6182c8f41b7def22ea
---

# RayTracingInstanceTriangleCullingConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This structure is used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) function to determine triangle culling and vertex winding order for ray tracing instances.

Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

### Properties

| Property | Description |
| --- | --- |
| [checkDoubleSidedGIMaterial](Rendering.RayTracingInstanceTriangleCullingConfig-checkDoubleSidedGIMaterial.md) | Whether to check Material.doubleSidedGI property for determine if a ray tracing instance is considered having double sided geometry. |
| [forceDoubleSided](Rendering.RayTracingInstanceTriangleCullingConfig-forceDoubleSided.md) | Disables triangle culling when rays encounter geometries during acceleration structure traversal on the GPU. All other options that affect triangle culling are ignored. |
| [frontTriangleCounterClockwise](Rendering.RayTracingInstanceTriangleCullingConfig-frontTriangleCounterClockwise.md) | This property reverses front and back facings triangles, which is useful if for example, the application’s natural winding order differs from the default. |
| [optionalDoubleSidedShaderKeywords](Rendering.RayTracingInstanceTriangleCullingConfig-optionalDoubleSidedShaderKeywords.md) | An array of Shader Keywords for defining double-sided geometries. |
