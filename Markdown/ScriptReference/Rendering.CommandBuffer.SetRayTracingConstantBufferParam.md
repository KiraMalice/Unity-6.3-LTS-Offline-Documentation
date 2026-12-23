---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingConstantBufferParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingConstantBufferParam.html"
source_sha256: fb5bc9b50215bf2c000a1f616172f4b59742f984ecc276abff42136f7237148c
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingConstantBufferParam

## Declaration

```csharp
public void SetRayTracingConstantBufferParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
ComputeBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetRayTracingConstantBufferParam(Rendering.RayTracingShader rayTracingShader,
string name,
ComputeBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetRayTracingConstantBufferParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
GraphicsBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetRayTracingConstantBufferParam(Rendering.RayTracingShader rayTracingShader,
string name,
GraphicsBuffer buffer,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | The [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| nameID | The ID of the property name for the constant buffer in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| name | The name of the constant buffer in shader code. |
| buffer | The buffer to bind as constant buffer. |
| offset | The offset in bytes from the beginning of the buffer to bind. Must be a multiple of [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md), or 0 if that value is 0. |
| size | The number of bytes to bind. |

### Description

Adds a command to set a constant buffer on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the constant buffer you designate as the argument for this method. To make this constant buffer accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalConstantBuffer](Rendering.CommandBuffer.SetGlobalConstantBuffer.md) method instead.  
  
See [RayTracingShader.SetConstantBuffer](Rendering.RayTracingShader.SetConstantBuffer.md) for usage.
