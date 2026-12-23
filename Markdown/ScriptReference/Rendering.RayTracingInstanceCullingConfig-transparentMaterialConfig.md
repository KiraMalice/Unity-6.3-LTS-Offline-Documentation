---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-transparentMaterialConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-transparentMaterialConfig.html"
source_sha256: b715b5c2f7d365c7b3fd867cfc5ceb791e3f4f66f6794a21c09b6c40c4cb4b5d
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).transparentMaterialConfig

## Declaration

```csharp
public Rendering.RayTracingInstanceMaterialConfig transparentMaterialConfig;
```

### Description

A configuration for defining when a Material is considered being transparent.

[RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) can specify a [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md) value associated with transparent Materials to determine the behavior of Meshes or individual sub-meshes that use these Materials when building an acceleration structure, or when performing ray tracing.  
  
For example, Meshes that use transparent Materials can be ignored when building the acceleration structure by using [RayTracingSubMeshFlags.Disabled](Rendering.RayTracingSubMeshFlags.Disabled.md) in [RayTracingInstanceCullingConfig.subMeshFlagsConfig](Rendering.RayTracingInstanceCullingConfig-subMeshFlagsConfig.md) structure.  
  
Additional resources: [RayTracingInstanceCullingConfig.subMeshFlagsConfig](Rendering.RayTracingInstanceCullingConfig-subMeshFlagsConfig.md).
