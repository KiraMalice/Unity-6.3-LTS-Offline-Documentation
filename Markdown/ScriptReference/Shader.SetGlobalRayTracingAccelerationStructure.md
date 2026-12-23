---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalRayTracingAccelerationStructure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalRayTracingAccelerationStructure.html"
source_sha256: 982338f2fca4246fb6895a553dbf6cc7e47e02d73be33e26352801229f686ea7
---

# [Shader](Shader.md).SetGlobalRayTracingAccelerationStructure

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalRayTracingAccelerationStructure(string name,
Rendering.RayTracingAccelerationStructure value);
```

## Declaration

```csharp
public static void SetGlobalRayTracingAccelerationStructure(int nameID,
Rendering.RayTracingAccelerationStructure value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the acceleration structure in shader code. |
| nameID | The name ID of the acceleration structure in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this value. |
| value | The acceleration structure to set. |

### Description

Sets a global [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) property for all shaders.

This command binds a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) object to all shader stages. You can use the acceleration structure for inline ray tracing (ray queries) or as an argument in `TraceRay` calls in ray tracing shaders. The [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) object must be built using the [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) method before calling this command.  
  
Ray queries can be used to perform acceleration structure traversal and geometry intersection tests. To access this functionality, the HLSL code must be compiled using the `#pragma require inlineraytracing` directive or by using the built-in shader keyword `UNITY_DEVICE_SUPPORTS_INLINE_RAY_TRACING` (for example, #pragma multi\_compile \_ UNITY\_DEVICE\_SUPPORTS\_INLINE\_RAY\_TRACING).  
  
Additional resources: [CommandBuffer.SetGlobalRayTracingAccelerationStructure](Rendering.CommandBuffer.SetGlobalRayTracingAccelerationStructure.md), [SystemInfo.supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md), [SystemInfo.supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md).
