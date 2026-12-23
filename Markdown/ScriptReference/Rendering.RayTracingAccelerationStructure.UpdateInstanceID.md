---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceID.html"
source_sha256: a6f14e9884a0ff0c0a6bdba547ca74ce998bb8a7afdb47fad652c5798243bf15
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).UpdateInstanceID

## Declaration

```csharp
public void UpdateInstanceID(Renderer renderer,
uint instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | The Renderer associated with the ray tracing instance. |
| instanceID | The new instance ID. |

### Description

Updates the instance ID of a ray tracing instance.

---

## Declaration

```csharp
public void UpdateInstanceID(int handle,
uint instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle associated with an AABB or Mesh ray tracing instance. |
| instanceID | The new instance ID. |

### Description

Updates the instance ID of a ray tracing instance.

Pass along a new instance ID and the handle [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) returns in order to update the ray tracing instance ID associated with an axis-aligned bounding box (AABB) [GraphicsBuffer](GraphicsBuffer.md) or a [Mesh](Mesh.md).  
  
Ray tracing instances in the acceleration structure contain an user-defined instance ID. You can access this instance ID in HLSL using `InstanceID()` intrinsic which provides a way to access additional per-instance custom data. Note that this function is available only in closest hit, any hit, and intersection shaders.  
  
By default, if an instance ID is not specified when calling [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) function, Unity will assign a instance ID lower than the value returned by the [RayTracingAccelerationStructure.GetInstanceCount](Rendering.RayTracingAccelerationStructure.GetInstanceCount.md) function.  
  
Note that building the acceleration structure on the GPU has to be triggered by calling [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.RemoveInstance](Rendering.RayTracingAccelerationStructure.RemoveInstance.md).
