---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetBuffer.html"
source_sha256: 57361026e31fe7ed7b3a1c6205efa907e9c16e98ca190fd202c86f4b33b55ed0
---

# [ComputeShader](ComputeShader.md).SetBuffer

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetBuffer(int kernelIndex,
string name,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(int kernelIndex,
int nameID,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(int kernelIndex,
string name,
GraphicsBuffer buffer);
```

## Declaration

```csharp
public void SetBuffer(int kernelIndex,
int nameID,
GraphicsBuffer buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kernelIndex | For which kernel the buffer is being set. See [FindKernel](ComputeShader.FindKernel.md). |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Name of the buffer variable in shader code. |
| buffer | Buffer to set. |

### Description

Sets an input or output compute buffer.

Buffers and textures are set per-kernel. Use [FindKernel](ComputeShader.FindKernel.md) to find kernel index by function name.  
  
Setting a compute buffer to a kernel will leave the append/consume counter value unchanged. To set or reset the value, use [ComputeBuffer.SetCounterValue](ComputeBuffer.SetCounterValue.md) or [GraphicsBuffer.SetCounterValue](GraphicsBuffer.SetCounterValue.md).  
  
Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetFloats](ComputeShader.SetFloats.md), [SetInt](ComputeShader.SetInt.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVector](ComputeShader.SetVector.md), [SetVectorArray](ComputeShader.SetVectorArray.md).
