---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceTransform.html"
source_sha256: 2c181dfb7d855ff269880f142c0cde35007bd1dd6cf51bed668a0fe58b851b23
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).UpdateInstanceTransform

## Declaration

```csharp
public void UpdateInstanceTransform(Renderer renderer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | The Renderer associated with a ray tracing instance. |

### Description

Updates the transformation of a ray tracing instance.

For a ray tracing instance associated with a Renderer component, Unity retrieves the transformation from the Transform component.

---

## Declaration

```csharp
public void UpdateInstanceTransform(int handle,
Matrix4x4 matrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle associated with a AABB or Mesh ray tracing instance. |
| matrix | The new transformation matrix of the ray tracing instance. |

### Description

Updates the transformation of a ray tracing instance.

Pass along a new transformation matrix and the handle [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) returns in order to transform a ray tracing instance associated with a axis-aligned bounding box (AABB) [GraphicsBuffer](GraphicsBuffer.md) or a [Mesh](Mesh.md).  
  
Access the transformation matrix in shader code using `WorldToObject()` or `ObjectToWorld()` HLSL functions.  
  
To trigger an acceleration structure build on the GPU, call [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.RemoveInstance](Rendering.RayTracingAccelerationStructure.RemoveInstance.md).
