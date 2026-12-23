---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingIntParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingIntParams.html"
source_sha256: 225115bed36a4512dcddcc8c07c5094d46b3ba4f0acfdf17ef68f2d70f767fce
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingIntParams

## Declaration

```csharp
public void SetRayTracingIntParams(Rendering.RayTracingShader rayTracingShader,
string name,
params int[] values);
```

## Declaration

```csharp
public void SetRayTracingIntParams(Rendering.RayTracingShader rayTracingShader,
int nameID,
params int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Values to set. |

### Description

Adds a command to set multiple consecutive integer parameters on a [RayTracingShader](Rendering.RayTracingShader.md).

The values specified as argument can be used only by the shaders defined inside the .raytrace file associated with the RayTracingShader.  
  
This function can be used to set an integer vector, integer array or integer vector array
values. For example, `int4 myArray[2]` in the ray tracing shader
can be filled by passing 8 integers.
