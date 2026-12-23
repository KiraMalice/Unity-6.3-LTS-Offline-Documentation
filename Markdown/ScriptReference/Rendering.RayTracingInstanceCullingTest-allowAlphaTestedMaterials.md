---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest-allowAlphaTestedMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest-allowAlphaTestedMaterials.html"
source_sha256: e4374c315c2062aea71ea5dcdad4f7fcda32647b84d934abef48ca5684fcb21f
---

# [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md).allowAlphaTestedMaterials

## Declaration

```csharp
public bool allowAlphaTestedMaterials;
```

### Description

Whether to allow Renderers that use alpha tested Materials.

Use [RayTracingInstanceCullingConfig.alphaTestedMaterialConfig](Rendering.RayTracingInstanceCullingConfig-alphaTestedMaterialConfig.md) to define when a Material is considered alpha tested.  
  
If this value is false and the Mesh used by a Renderer uses alpha tested Materials then the test fails.  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
