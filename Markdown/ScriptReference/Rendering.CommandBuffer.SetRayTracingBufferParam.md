---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingBufferParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingBufferParam.html"
source_sha256: 5f66bad6fef39af94db4c7ce6b8aa0ea91e78ca0dc095900626679163345da35
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingBufferParam

## Declaration

```csharp
public void SetRayTracingBufferParam(Rendering.RayTracingShader rayTracingShader,
string name,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetRayTracingBufferParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetRayTracingBufferParam(Rendering.RayTracingShader rayTracingShader,
string name,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetRayTracingBufferParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetRayTracingBufferParam(Rendering.RayTracingShader rayTracingShader,
string name,
GraphicsBufferHandle bufferHandle);
```

## Declaration

```csharp
public void SetRayTracingBufferParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
GraphicsBufferHandle bufferHandle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | The [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| name | The name of the buffer in shader code. |
| nameID | The ID of the property name for the buffer in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| buffer | The buffer to set. |
| bufferHandle | The handle of the buffer to set. |

### Description

Adds a command to set an input or output buffer parameter on a RayTracingShader.

Only shaders defined in the .raytrace file can access the buffer you designate as the argument for this method. To make this buffer accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalBuffer](Rendering.CommandBuffer.SetGlobalBuffer.md) or [Shader.SetGlobalBuffer](Shader.SetGlobalBuffer.md) method instead.  
  
Additional resources: [DispatchRays](Rendering.CommandBuffer.DispatchRays.md).
