---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.UpdateInstanceGeometry.html"
source_sha256: 0df5befb9240d756c38e460ef5ff750e90d9a5968cd8726da6da7afdb21f4bd1
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).UpdateInstanceGeometry

## Declaration

```csharp
public void UpdateInstanceGeometry(Renderer renderer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | The `Renderer` associated with the ray tracing instance. |

### Description

Marks the geometry of the ray tracing instance as dirty.

---

## Declaration

```csharp
public void UpdateInstanceGeometry(int handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle associated with the ray tracing instance. |

### Description

Only ray tracing instances that use [RayTracingMode.DynamicGeometryManualUpdate](Experimental.Rendering.RayTracingMode.DynamicGeometryManualUpdate.md) can use this function to update their geometry. The function doesn't have any effects on ray tracing instances using procedural geometries (AABBs).

To trigger an acceleration structure build on the GPU, call [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md). After invoking one of these functions, the geometry is not considered dirty anymore.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.AddInstances](Rendering.RayTracingAccelerationStructure.AddInstances.md).
