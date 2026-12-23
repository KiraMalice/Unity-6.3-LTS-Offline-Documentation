---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingMatrixParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingMatrixParam.html"
source_sha256: 8670651955a92ff75c094b80813e5709b12077ead33f8e389577312b9701d03d
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingMatrixParam

## Declaration

```csharp
public void SetRayTracingMatrixParam(Rendering.RayTracingShader rayTracingShader,
string name,
Matrix4x4 val);
```

## Declaration

```csharp
public void SetRayTracingMatrixParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
Matrix4x4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set a matrix parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the matrix you designate as the argument for this method. To make this matrix accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalMatrix](Rendering.CommandBuffer.SetGlobalMatrix.md) method instead.
