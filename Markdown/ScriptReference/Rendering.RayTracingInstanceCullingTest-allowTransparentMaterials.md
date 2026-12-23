---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest-allowTransparentMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest-allowTransparentMaterials.html"
source_sha256: c24e4d9beb999beb91fc3c107e49a15add78bb3168d8f39c33c6ceff06696a9f
---

# [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md).allowTransparentMaterials

## Declaration

```csharp
public bool allowTransparentMaterials;
```

### Description

Whether to allow Renderers that use transparent Materials.

Use [RayTracingInstanceCullingConfig.transparentMaterialConfig](Rendering.RayTracingInstanceCullingConfig-transparentMaterialConfig.md) to define when a Material is considered alpha tested.  
  
If this value is false and the Mesh used by a Renderer uses transparent Materials then the test fails.  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
