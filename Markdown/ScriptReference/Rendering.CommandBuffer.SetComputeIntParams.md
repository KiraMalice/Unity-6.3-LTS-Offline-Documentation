---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeIntParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeIntParams.html"
source_sha256: 336eb0394c6db824a8db07db95203d464c75add8509961a92ab1f78a8662078b
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeIntParams

## Declaration

```csharp
public void SetComputeIntParams(ComputeShader computeShader,
string name,
params int[] values);
```

## Declaration

```csharp
public void SetComputeIntParams(ComputeShader computeShader,
int nameID,
params int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Values to set. |

### Description

Adds a command to set multiple consecutive integer parameters on a [ComputeShader](ComputeShader.md).

This function can be used to set an integer vector, integer array or integer vector array
values. For example, `int4 myArray[2]` in the compute shader
can be filled by passing 8 integers. See [Compute Shaders](../Manual/class-ComputeShader.md) for information on data layout rules.  
  
Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in the passed ComputeShader.  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md).
