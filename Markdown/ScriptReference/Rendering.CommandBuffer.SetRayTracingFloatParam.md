---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingFloatParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingFloatParam.html"
source_sha256: 6269b2f8e988eb5c31e33ae3d4220f6fc0cfa12ab4f6dc0eb72e877eb0e10871
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingFloatParam

## Declaration

```csharp
public void SetRayTracingFloatParam(Rendering.RayTracingShader rayTracingShader,
string name,
float val);
```

## Declaration

```csharp
public void SetRayTracingFloatParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
float val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set a float parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the float value you designate as the argument for this method. To make this float value accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalFloat](Rendering.CommandBuffer.SetGlobalFloat.md) method instead.
