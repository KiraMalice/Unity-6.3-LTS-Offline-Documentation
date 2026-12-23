---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceMask.html"
source_sha256: 7b8ee87788e70d60019314b81ec193d83da88fd391b6a5dc1392bfdf3ff3881e
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).UpdateInstanceMask

## Declaration

```csharp
public void UpdateInstanceMask(Renderer renderer,
uint mask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | The Renderer associated with the ray tracing instance. |
| mask | The new mask. |

### Description

Updates the instance mask of a ray tracing instance.

---

## Declaration

```csharp
public void UpdateInstanceMask(int handle,
uint mask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle associated with an AABB or Mesh ray tracing instance. |
| mask | The new mask. |

### Description

Updates the instance mask of a ray tracing instance.

Pass along a new mask and the handle [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) returns in order to update ray tracing mask associated with an axis-aligned bounding box (AABB) [GraphicsBuffer](GraphicsBuffer.md) or a [Mesh](Mesh.md).  
  
Ray tracing instances in the acceleration structure contain an 8-bit user defined instance mask. The `TraceRay()` HLSL function has an 8-bit input parameter, `InstanceInclusionMask` which gets ANDed with the instance mask from any ray tracing instance that is a candidate for intersection during acceleration structure traversal on the GPU. If the result of the AND operation is zero, the GPU ignores the intersection.  
  
Note that building the acceleration structure on the GPU has to be triggered by calling [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.RemoveInstance](Rendering.RayTracingAccelerationStructure.RemoveInstance.md).
