---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstancePropertyBlock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstancePropertyBlock.html"
source_sha256: 3f052d9a40d6cd0e3f9f0d195ceda5b22d6196926a11a02827ee3bc45110f611
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).UpdateInstancePropertyBlock

## Declaration

```csharp
public void UpdateInstancePropertyBlock(int handle,
MaterialPropertyBlock properties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle associated with a AABB or Mesh ray tracing instance. |
| properties | The additional material properties to apply onto the Material used by the ray tracing instance. |

### Description

Updates per ray tracing instance Material properties.

A ray tracing instance associated with an axis-aligned bounding box (AABBs) [GraphicsBuffer](GraphicsBuffer.md) or a [Mesh](Mesh.md) can use a [Material](Material.md) shared with other similar ray tracing instances.  
  
Additional per ray tracing instance Material properties can be specified using the [MaterialPropertyBlock](MaterialPropertyBlock.md) argument. The properties are copied into the ray tracing instance when this function is called.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.RemoveInstance](Rendering.RayTracingAccelerationStructure.RemoveInstance.md).
