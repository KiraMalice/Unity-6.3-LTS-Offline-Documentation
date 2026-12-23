---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-layer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-layer.html"
source_sha256: a079f55e2a93294a3ad725f064276dc1a006847f924e2577b331a9b398a8d276
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).layer

## Declaration

```csharp
public int layer;
```

### Description

The [Layer](../Manual/Layers.md) used by the ray tracing instance.

When you manually add ray tracing instances to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md), [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) filters instances based on the acceleration structure's Layer Mask.  
  
Additional resources: [RayTracingAccelerationStructure.Settings](Rendering.RayTracingAccelerationStructure.Settings.md)
