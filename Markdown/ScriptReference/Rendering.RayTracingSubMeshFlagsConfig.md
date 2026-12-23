---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubMeshFlagsConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubMeshFlagsConfig.html"
source_sha256: 982015b7e7c3db6be04cea1e1457572137ccdeab3820584573ba144ca17e9f0f
---

# RayTracingSubMeshFlagsConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A structure used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) that defines the [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md) values for different Material types.

This configuration determines the behavior of Meshes or individual sub-meshes based on their Material type when building an acceleration structure or when performing ray tracing.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

### Properties

| Property | Description |
| --- | --- |
| [alphaTestedMaterials](Rendering.RayTracingSubMeshFlagsConfig-alphaTestedMaterials.md) | The corresponding RayTracingSubMeshFlags value for alpha tested Materials. |
| [opaqueMaterials](Rendering.RayTracingSubMeshFlagsConfig-opaqueMaterials.md) | The corresponding RayTracingSubMeshFlags value for opaque Materials. |
| [transparentMaterials](Rendering.RayTracingSubMeshFlagsConfig-transparentMaterials.md) | The corresponding RayTracingSubMeshFlags value for transparent Materials. |
