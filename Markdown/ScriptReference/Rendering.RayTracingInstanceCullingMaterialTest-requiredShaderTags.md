---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingMaterialTest-requiredShaderTags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingMaterialTest-requiredShaderTags.html"
source_sha256: 8cb2a66fdb6d3da3ca627ffd1e419108cbb7cb5a5130789236d762b69336464b
---

# [RayTracingInstanceCullingMaterialTest](Rendering.RayTracingInstanceCullingMaterialTest.md).requiredShaderTags

## Declaration

```csharp
public RayTracingInstanceCullingShaderTagConfig[] requiredShaderTags;
```

### Description

An array of Shader Tags used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to ignore Renderers or individual sub-meshes.

If a Shader contains a Shader Tag from the list then the acceleration structure will ignore the Renderer or the sub-mesh using the Shader.  
  
[RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
