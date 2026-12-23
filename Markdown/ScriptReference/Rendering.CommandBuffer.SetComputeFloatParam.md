---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeFloatParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeFloatParam.html"
source_sha256: 768196d4d0e160ee8ddd3795a5fcebf44faa6813c2fa76ab4a6e2323a61f82a0
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeFloatParam

## Declaration

```csharp
public void SetComputeFloatParam(ComputeShader computeShader,
string name,
float val);
```

## Declaration

```csharp
public void SetComputeFloatParam(ComputeShader computeShader,
int nameID,
float val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set a float parameter on a [ComputeShader](ComputeShader.md).

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in the passed ComputeShader.  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md).
