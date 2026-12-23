---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeVectorParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeVectorParam.html"
source_sha256: 351b1d0fc7a24060870f24328b7aa1a12dcd1bec27abec28a1fb0cfc76340a25
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeVectorParam

## Declaration

```csharp
public void SetComputeVectorParam(ComputeShader computeShader,
string name,
Vector4 val);
```

## Declaration

```csharp
public void SetComputeVectorParam(ComputeShader computeShader,
int nameID,
Vector4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set a vector parameter on a [ComputeShader](ComputeShader.md).

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in the passed ComputeShader.  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md).
