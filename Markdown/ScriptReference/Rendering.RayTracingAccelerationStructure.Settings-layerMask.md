---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.Settings-layerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.Settings-layerMask.html"
source_sha256: b5bb962cf1f90605d4ded2afae6324e2c9d511b41a11281e642bf26caff9e4c0
---

# [RayTracingAccelerationStructure.Settings](Rendering.RayTracingAccelerationStructure.Settings.md).layerMask

## Declaration

```csharp
public int layerMask;
```

### Description

A 32-bit mask that specifies which layers a ray tracing instance must be on in order to be added to the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

Unity interprets the mask as binary. So a mask value of -1 allows you to add objects from all layers to the structure, a value of 1 only allows objects on layer 0, and a value of 2 only allows objects on layer 1, for example.
