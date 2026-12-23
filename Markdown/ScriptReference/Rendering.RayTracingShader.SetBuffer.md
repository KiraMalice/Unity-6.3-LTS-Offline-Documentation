---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetBuffer.html"
source_sha256: 70792275f5794f5d159820a57e3d721095c111783535e06d278d708d3f514796
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetBuffer

## Declaration

```csharp
public void SetBuffer(string name,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(int nameID,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(string name,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(int nameID,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(string name,
GraphicsBufferHandle bufferHandle);
```

## Declaration

```csharp
public void SetBuffer(int nameID,
GraphicsBufferHandle bufferHandle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the buffer name in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| name | The name of the buffer in shader code. |
| buffer | The buffer to bind. |
| bufferHandle | The handle of the buffer to bind. |

### Description

Binds an input or output compute buffer.

Only shaders defined in the .raytrace file can access the buffer you designate as the argument for this method. To make this buffer accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalBuffer](Shader.SetGlobalBuffer.md) method instead.
