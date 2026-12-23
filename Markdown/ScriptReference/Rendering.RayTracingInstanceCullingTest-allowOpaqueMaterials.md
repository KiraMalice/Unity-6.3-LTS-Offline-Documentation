---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest-allowOpaqueMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest-allowOpaqueMaterials.html"
source_sha256: c884cd5abd32a47915df403584acb47bc5d3cabc02ce4b617ccd5966040bed57
---

# [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md).allowOpaqueMaterials

## Declaration

```csharp
public bool allowOpaqueMaterials;
```

### Description

Whether to allow Renderers that use opaque Materials.

If this value is false and the Mesh used by a Renderer uses opaque Materials then the test fails. A Material is considered opaque if it's not alpha tested or transparent.  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
