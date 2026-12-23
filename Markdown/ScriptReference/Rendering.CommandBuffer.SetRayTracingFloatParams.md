---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingFloatParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingFloatParams.html"
source_sha256: 7eab7f895751263633191b39a771a48a86f6f1bb927b946972169c5153200ede
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingFloatParams

## Declaration

```csharp
public void SetRayTracingFloatParams(Rendering.RayTracingShader rayTracingShader,
string name,
params float[] values);
```

## Declaration

```csharp
public void SetRayTracingFloatParams(Rendering.RayTracingShader rayTracingShader,
int nameID,
params float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Values to set. |

### Description

Adds a command to set multiple consecutive float parameters on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the float array values you designate as the argument for this method. To make these float array values accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalFloatArray](Rendering.CommandBuffer.SetGlobalFloatArray.md) method instead.  
  
This function can be used to set float vector, float array or float vector array
values. For example, `float4 myArray[4]` in the ray tracing shader
can be filled by passing 16 floats.
