---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-layer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-layer.html"
source_sha256: 694e3749d6d5ba1447b73b5ae2f291d9138130be217f6850e07e0a14a4bdc894
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).layer

## Declaration

```csharp
public int layer;
```

### Description

The [Layer](../Manual/Layers.md) used by the ray tracing instance.

When you manually add ray tracing instances to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) using [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), Unity filters instances based on the acceleration structure's layer mask. You specify the layer mask when you create the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.Settings](Rendering.RayTracingAccelerationStructure.Settings.md)
