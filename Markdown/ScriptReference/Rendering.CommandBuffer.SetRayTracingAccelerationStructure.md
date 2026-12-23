---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingAccelerationStructure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingAccelerationStructure.html"
source_sha256: 0b3d70b6a2cf4916a40b4ee086b05a812852c1d6649260cc4a981ee379bf665b
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingAccelerationStructure

## Declaration

```csharp
public void SetRayTracingAccelerationStructure(Rendering.RayTracingShader rayTracingShader,
string name,
Rendering.RayTracingAccelerationStructure rayTracingAccelerationStructure);
```

## Declaration

```csharp
public void SetRayTracingAccelerationStructure(Rendering.RayTracingShader rayTracingShader,
int nameID,
Rendering.RayTracingAccelerationStructure rayTracingAccelerationStructure);
```

## Declaration

```csharp
public void SetRayTracingAccelerationStructure(ComputeShader computeShader,
int kernelIndex,
int nameID,
Rendering.RayTracingAccelerationStructure rayTracingAccelerationStructure);
```

## Declaration

```csharp
public void SetRayTracingAccelerationStructure(ComputeShader computeShader,
int kernelIndex,
string name,
Rendering.RayTracingAccelerationStructure rayTracingAccelerationStructure);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | The [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | The name of the acceleration structure in the shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| rayTracingAccelerationStructure | The [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) object to be set. |
| computeShader | The [ComputeShader](ComputeShader.md) object to set the parameter for. |
| kernelIndex | Which kernel the acceleration structure is being set for. |

### Description

Adds a command to set the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) to be used in a [RayTracingShader](Rendering.RayTracingShader.md) or a [ComputeShader](ComputeShader.md).

When using a [RayTracingShader](Rendering.RayTracingShader.md), the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) specified as argument is visible globally in all ray tracing shader types (e.g. closest hit, any hit, miss, etc.).  
  
When using a [ComputeShader](ComputeShader.md), it binds a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) to a [ComputeShader](ComputeShader.md) kernel to be used for Inline Ray Tracing (Ray Queries). This functionality is available on platforms where this feature is supported. Use [SystemInfo.supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md) to check this.  
  
In compute shaders, ray queries can be used to perform acceleration structure traversal and geometry intersection tests. To access this functionality, the HLSL code needs to be compiled using `#pragma require inlineraytracing`.

```csharp
#include "UnityRayQuery.cginc"

#pragma require inlineraytracing
#pragma kernel CSRayQueryTest

RaytracingAccelerationStructure g_AccelStruct;
RWTexture2D<float> g_Output;

[numthreads(8,4,1)]
void CSRayQueryTest (uint3 id : SV_DispatchThreadID)
{
    const uint rayFlags = RAY_FLAG_ACCEPT_FIRST_HIT_AND_END_SEARCH;
    UnityRayQuery<rayFlags> rayQuery;

    RayDesc ray;
    ray.Origin = float3(0, 0, 0);
    ray.Direction = float3(0, 1, 0);
    ray.TMin = 0;
    ray.TMax = 10000;

    rayQuery.TraceRayInline(g_AccelStruct, rayFlags, 0xff, ray);
    rayQuery.Proceed();

    g_Output[id.xy] = (rayQuery.CommittedStatus() == COMMITTED_TRIANGLE_HIT) ? 1.0 : 0.0;
}
```

This is a simple compute shader that checks if a ray with the origin at (0, 0, 0) and direction (0, 1, 0) intersects any geometry consisting of triangles. The `g_AccelStruct` shader object can be bound using the SetRayTracingAccelerationStructure function. The compute shader can be dispatched if [SystemInfo.supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md) is true.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md), [SystemInfo.supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md), [SystemInfo.supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md).
