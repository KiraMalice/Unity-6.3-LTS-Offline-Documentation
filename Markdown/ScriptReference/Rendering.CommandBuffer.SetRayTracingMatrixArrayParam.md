---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingMatrixArrayParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingMatrixArrayParam.html"
source_sha256: 7a3fa6b06c673bb668920e7cb1d82fd230c9a03acf78279fd3da19f2787cda92
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingMatrixArrayParam

## Declaration

```csharp
public void SetRayTracingMatrixArrayParam(Rendering.RayTracingShader rayTracingShader,
string name,
params Matrix4x4[] values);
```

## Declaration

```csharp
public void SetRayTracingMatrixArrayParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
params Matrix4x4[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Value to set. |

### Description

Adds a command to set a matrix array parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the matrix array you designate as the argument for this method. To make this matrix array accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalMatrixArray](Rendering.CommandBuffer.SetGlobalMatrixArray.md) method instead.
