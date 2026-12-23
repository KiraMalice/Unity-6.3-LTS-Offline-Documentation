---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.RemoveInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.RemoveInstance.html"
source_sha256: 4929ac810ef0a1ec48c3e23cdf21f0b5eb14ddf640e2f6ef9a9f352d0232a7e3
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).RemoveInstance

## Declaration

```csharp
public void RemoveInstance(Renderer targetRenderer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetRenderer | The Renderer associated with the ray tracing instance. |

### Description

Removes a ray tracing instance associated with a Renderer from this RayTracingAccelerationStructure.

---

## Declaration

```csharp
public void RemoveInstance(int handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle associated with an AABB or Mesh ray tracing instance. |

### Description

Removes a ray tracing instance associated with an axis-aligned bounding box (AABBs) [GraphicsBuffer](GraphicsBuffer.md) or a [Mesh](Mesh.md) instance from this RayTracingAccelerationStructure.

Note that to build the acceleration structure on the GPU, you must call [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.ClearInstances](Rendering.RayTracingAccelerationStructure.ClearInstances.md).
