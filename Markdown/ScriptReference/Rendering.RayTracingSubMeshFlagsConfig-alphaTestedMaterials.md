---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubMeshFlagsConfig-alphaTestedMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubMeshFlagsConfig-alphaTestedMaterials.html"
source_sha256: 6f9b83fc44c227e5f5ebbb3cf382495693a6e7cab7b86e2a165e7697e8399ce6
---

# [RayTracingSubMeshFlagsConfig](Rendering.RayTracingSubMeshFlagsConfig.md).alphaTestedMaterials

## Declaration

```csharp
public Rendering.RayTracingSubMeshFlags alphaTestedMaterials;
```

### Description

The corresponding [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md) value for alpha tested Materials.

Using [RayTracingSubMeshFlags.Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) alone will allow the GPU to execute *any hit shaders* where a ray-geometry hit can be reported based on an alpha test.  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
