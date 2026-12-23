---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeFloatParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeFloatParams.html"
source_sha256: f143e1d54155a63efb97b9528481fb9116165cb570f9abdc14aef2151ff2aa3a
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeFloatParams

## Declaration

```csharp
public void SetComputeFloatParams(ComputeShader computeShader,
string name,
params float[] values);
```

## Declaration

```csharp
public void SetComputeFloatParams(ComputeShader computeShader,
int nameID,
params float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| name | Name of the variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Values to set. |

### Description

Adds a command to set multiple consecutive float parameters on a [ComputeShader](ComputeShader.md).

This function can be used to set float vector, float array or float vector array
values. For example, `float4 myArray[4]` in the compute shader
can be filled by passing 16 floats. See [Compute Shaders](../Manual/class-ComputeShader.md) for information on data layout rules.  
  
Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in the passed ComputeShader.  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md).
