---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingIntParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingIntParam.html"
source_sha256: fe542e57ebff703e7275a64d0cb8bc060e65be9699bcc8fabbc505264b36b666
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingIntParam

## Declaration

```csharp
public void SetRayTracingIntParam(Rendering.RayTracingShader rayTracingShader,
string name,
int val);
```

## Declaration

```csharp
public void SetRayTracingIntParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
int val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set an integer parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the int value you designate as the argument for this method. To make this int value accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalInt](Rendering.CommandBuffer.SetGlobalInt.md) method instead.
