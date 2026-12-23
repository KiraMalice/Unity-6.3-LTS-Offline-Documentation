---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingVectorArrayParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingVectorArrayParam.html"
source_sha256: a30c7126e78cfe8c540e183ad56a8bad7573ebc196ca60f5dbcf20faf484c901
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingVectorArrayParam

## Declaration

```csharp
public void SetRayTracingVectorArrayParam(Rendering.RayTracingShader rayTracingShader,
string name,
params Vector4[] values);
```

## Declaration

```csharp
public void SetRayTracingVectorArrayParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
params Vector4[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | RayTracingShader to set parameter for. |
| name | Property name. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Value to set. |

### Description

Adds a command to set a vector array parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the vector array you designate as the argument for this method. To make this vector array accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalVectorArray](Rendering.CommandBuffer.SetGlobalVectorArray.md) method instead.
