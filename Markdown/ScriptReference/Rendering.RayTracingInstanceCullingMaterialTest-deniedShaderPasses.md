---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingMaterialTest-deniedShaderPasses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingMaterialTest-deniedShaderPasses.html"
source_sha256: a09d3980e37fbbbb2c693816918d2b697930f8579af7502c8e25ba92abc260f6
---

# [RayTracingInstanceCullingMaterialTest](Rendering.RayTracingInstanceCullingMaterialTest.md).deniedShaderPasses

## Declaration

```csharp
public string[] deniedShaderPasses;
```

### Description

An array of Shader Pass names used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to ignore Renderers or individual sub-meshes.

If a Shader contains a Shader Pass from the list then the acceleration structure will ignore the Renderer or the sub-mesh using the Shader.  
  
[RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
