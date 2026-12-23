---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalRayTracingAccelerationStructure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalRayTracingAccelerationStructure.html"
source_sha256: 38a7aa6215284dd0dde70da60cb1d71813639f5475999852d9b81778ddf0fdee
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalRayTracingAccelerationStructure

## Declaration

```csharp
public void SetGlobalRayTracingAccelerationStructure(string name,
Rendering.RayTracingAccelerationStructure accelerationStructure);
```

## Declaration

```csharp
public void SetGlobalRayTracingAccelerationStructure(int nameID,
Rendering.RayTracingAccelerationStructure accelerationStructure);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the acceleration structure in shader code. |
| nameID | The name ID of the acceleration structure in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this value. |
| accelerationStructure | The acceleration structure to set. |

### Description

Adds a command to bind the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) object to all shader stages.

This command binds a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) object to all shader stages. You can use the structure for inline ray tracing (ray queries) or as an argument in `TraceRay` calls in ray tracing shaders. The [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) object must be built using the [BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md) method before calling this command.  
  
Ray queries can be used to perform acceleration structure traversal and geometry intersection tests. To access this functionality, the HLSL code must be compiled using the `#pragma require inlineraytracing` directive or by using the built-in shader keyword `UNITY_DEVICE_SUPPORTS_INLINE_RAY_TRACING` (for example, #pragma multi\_compile \_ UNITY\_DEVICE\_SUPPORTS\_INLINE\_RAY\_TRACING).  
  
Additional resources: [Shader.SetGlobalRayTracingAccelerationStructure](Shader.SetGlobalRayTracingAccelerationStructure.md), [SystemInfo.supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md), [SystemInfo.supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md).
