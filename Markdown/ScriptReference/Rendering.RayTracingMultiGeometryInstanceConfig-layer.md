---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-layer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-layer.html"
source_sha256: c2ecba3639bd690e8d5b9603a8cfd3687aeacf447774cac51335e7948f87f298
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).layer

## Declaration

```csharp
public int layer;
```

### Description

The [layer](../Manual/Layers.md) used by the ray tracing instances.

When you manually add ray tracing instances to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md), [RayTracingAccelerationStructure.AddInstancesIndirect](Rendering.RayTracingAccelerationStructure.AddInstancesIndirect.md) filters instances based on the acceleration structure's Layer Mask.  
  
Additional resources: [Settings](Rendering.RayTracingAccelerationStructure.Settings.md).
