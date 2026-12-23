---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeConstantBufferParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeConstantBufferParam.html"
source_sha256: 15f4150cc4c02ad33e432bcb695fa2b91c9d90dd3f34ccbb9ee9a86164e79edf
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeConstantBufferParam

## Declaration

```csharp
public void SetComputeConstantBufferParam(ComputeShader computeShader,
int nameID,
ComputeBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetComputeConstantBufferParam(ComputeShader computeShader,
string name,
ComputeBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetComputeConstantBufferParam(ComputeShader computeShader,
int nameID,
GraphicsBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetComputeConstantBufferParam(ComputeShader computeShader,
string name,
GraphicsBuffer buffer,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | The [ComputeShader](ComputeShader.md) to set parameter for. |
| nameID | The ID of the property name for the constant buffer in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| name | The name of the constant buffer in shaders code. |
| buffer | The buffer to bind as constant buffer. |
| offset | The offset in bytes from the beginning of the buffer to bind. Must be a multiple of [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md), or 0 if that value is 0. |
| size | The number of bytes to bind. |

### Description

Adds a command to set a constant buffer on a [ComputeShader](ComputeShader.md).

See [ComputeShader.SetConstantBuffer](ComputeShader.SetConstantBuffer.md) for usage.
