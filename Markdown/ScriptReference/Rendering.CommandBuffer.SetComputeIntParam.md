---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeIntParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeIntParam.html"
source_sha256: ada8441a4f7e80c120ea747b2b94dc936ac3b7b9176655f939bcb70790026399
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeIntParam

## Declaration

```csharp
public void SetComputeIntParam(ComputeShader computeShader,
string name,
int val);
```

## Declaration

```csharp
public void SetComputeIntParam(ComputeShader computeShader,
int nameID,
int val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| val | Value to set. |

### Description

Adds a command to set an integer parameter on a [ComputeShader](ComputeShader.md).

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in the passed ComputeShader.  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md).
