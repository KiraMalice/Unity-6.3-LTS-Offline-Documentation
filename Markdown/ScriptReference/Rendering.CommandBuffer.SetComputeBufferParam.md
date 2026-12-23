---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeBufferParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeBufferParam.html"
source_sha256: 0da20fdc1186b6907b7c767a75380ce05439cf678aa7a22d55b76978172b7efb
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeBufferParam

## Declaration

```csharp
public void SetComputeBufferParam(ComputeShader computeShader,
int kernelIndex,
string name,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetComputeBufferParam(ComputeShader computeShader,
int kernelIndex,
int nameID,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetComputeBufferParam(ComputeShader computeShader,
int kernelIndex,
string name,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetComputeBufferParam(ComputeShader computeShader,
int kernelIndex,
int nameID,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetComputeBufferParam(ComputeShader computeShader,
int kernelIndex,
int nameID,
GraphicsBufferHandle bufferHandle);
```

## Declaration

```csharp
public void SetComputeBufferParam(ComputeShader computeShader,
int kernelIndex,
string name,
GraphicsBufferHandle bufferHandle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| kernelIndex | Which kernel the buffer is being set for. See [ComputeShader.FindKernel](ComputeShader.FindKernel.md). |
| name | Name of the buffer variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| buffer | Buffer to set. |
| bufferHandle | The handle of the buffer to set. |

### Description

Adds a command to set an input or output buffer parameter on a [ComputeShader](ComputeShader.md).

Buffers and textures are set per-kernel. Use [ComputeShader.FindKernel](ComputeShader.FindKernel.md) to find kernel index by function name.  
  
Setting a compute buffer to a kernel will leave the append/consume counter value unchanged. To set or reset the value, use [ComputeBuffer.SetCounterValue](ComputeBuffer.SetCounterValue.md) or [GraphicsBuffer.SetCounterValue](GraphicsBuffer.SetCounterValue.md).  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md).
