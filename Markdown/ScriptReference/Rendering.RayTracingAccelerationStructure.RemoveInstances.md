---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.RemoveInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.RemoveInstances.html"
source_sha256: 77a9058a5a691e33649979baf6fa90aba6d65e09fd37d54cf1be8ca8d0ea1dde
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).RemoveInstances

## Declaration

```csharp
public void RemoveInstances(int layerMask,
Rendering.RayTracingAccelerationStructure.RayTracingModeMask rayTracingModeMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerMask | A 32-bit mask that specifies which layers to remove ray tracing instances from. |
| rayTracingModeMask | A mask that speficies which [RayTracingMode](Experimental.Rendering.RayTracingMode.md)s ray tracing instances must have in order to be removed. |

### Description

Removes ray tracing instances from the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) using filtering based on layer and [RayTracingMode](Experimental.Rendering.RayTracingMode.md).

Additional resources: [RayTracingModeMask](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.md), [AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [AddInstances](Rendering.RayTracingAccelerationStructure.AddInstances.md), [RemoveInstance](Rendering.RayTracingAccelerationStructure.RemoveInstance.md), [ClearInstances](Rendering.RayTracingAccelerationStructure.ClearInstances.md).

```csharp
using UnityEngine.Rendering;
using static UnityEngine.Rendering.RayTracingAccelerationStructure;

RayTracingAccelerationStructure rtas  = new RayTracingAccelerationStructure();

// Add ray tracing instances using AddInstance, AddInstances or CullInstances methods.

// Remove all ray tracing instances using dynamic geometries that are on Layer 1 or Layer 2.
rtas.RemoveInstances((1 << 1) | (1 << 2), RayTracingModeMask.DynamicGeometry | RayTracingModeMask.DynamicGeometryManualUpdate);

// Remove all ray tracing instances.
rtas.RemoveInstances(-1, RayTracingModeMask.Everything);
```
