---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-materialTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-materialTest.html"
source_sha256: d3db9cd078a419b35601115a1261f4f9afcd80c83d3afb74882ea82544d833c3
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).materialTest

## Declaration

```csharp
public Rendering.RayTracingInstanceCullingMaterialTest materialTest;
```

### Description

A Material-based test used in [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).

This test can be used to ignore Materials that don't support ray tracing. If the test fails, the Renderer or the sub-mesh that uses the Material will be ignored when building the acceleration structure.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
