---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-alphaTestedMaterialConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-alphaTestedMaterialConfig.html"
source_sha256: c717556470d885bdd8483b8742774fc18c7af77a4fe659d9ae402a2253e1177d
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).alphaTestedMaterialConfig

## Declaration

```csharp
public Rendering.RayTracingInstanceMaterialConfig alphaTestedMaterialConfig;
```

### Description

A configuration for defining when a Material is considered being alpha tested.

[RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) can specify a [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md) value associated with alpha tested Materials to determine the behavior of Meshes or individual sub-meshes that use these Materials when building an acceleration structure, or when performing ray tracing.  
  
For example, Meshes that use alpha tested Materials can simply use [RayTracingSubMeshFlags.Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) flag in [RayTracingInstanceCullingConfig.subMeshFlagsConfig](Rendering.RayTracingInstanceCullingConfig-subMeshFlagsConfig.md) structure for alpha tested Materials which will allow the GPU to invoke an user-defined *any hit shader* when a ray intersects the geometry. The *any hit shader* can perform an alpha test and decide whether there was a valid ray-geometry intersection or not.  
  
Additional resources: [RayTracingInstanceCullingConfig.subMeshFlagsConfig](Rendering.RayTracingInstanceCullingConfig-subMeshFlagsConfig.md).
