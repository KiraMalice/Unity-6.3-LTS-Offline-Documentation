---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceTriangleCullingConfig-optionalDoubleSidedShaderKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceTriangleCullingConfig-optionalDoubleSidedShaderKeywords.html"
source_sha256: feceecc7c3d000efd2a63eb98925cdf9fefcffbb09d73faf308d95cbcec4b5ff
---

# [RayTracingInstanceTriangleCullingConfig](Rendering.RayTracingInstanceTriangleCullingConfig.md).optionalDoubleSidedShaderKeywords

## Declaration

```csharp
public string[] optionalDoubleSidedShaderKeywords;
```

### Description

An array of Shader Keywords for defining double-sided geometries.

If a Shader Keyword from the list is enabled at the time when [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) is called, then the geometry that uses that Shader will be considered double-sided when rays encounter the geometry during acceleration structure traversal on the GPU.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
