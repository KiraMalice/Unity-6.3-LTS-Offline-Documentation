---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingVectorParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingVectorParam.html"
source_sha256: 99be4b7c08a3b5b9a4667bea77288cf7eddbf05373f5b8eb08aff0a445ff18a9
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingVectorParam

## Declaration

```csharp
public void SetRayTracingVectorParam(Rendering.RayTracingShader rayTracingShader,
string name,
Vector4 val);
```

## Declaration

```csharp
public void SetRayTracingVectorParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
Vector4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set a vector parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the vector you designate as the argument for this method. To make this vector accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalVector](Rendering.CommandBuffer.SetGlobalVector.md) method instead.
