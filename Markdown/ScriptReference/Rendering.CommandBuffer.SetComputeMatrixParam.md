---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeMatrixParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeMatrixParam.html"
source_sha256: 6a50a3dc2a1a142df323c77840563afc6846f26f8b69268806797064b929a3f5
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeMatrixParam

## Declaration

```csharp
public void SetComputeMatrixParam(ComputeShader computeShader,
string name,
Matrix4x4 val);
```

## Declaration

```csharp
public void SetComputeMatrixParam(ComputeShader computeShader,
int nameID,
Matrix4x4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set a matrix parameter on a [ComputeShader](ComputeShader.md).

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in the passed ComputeShader.  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md).
