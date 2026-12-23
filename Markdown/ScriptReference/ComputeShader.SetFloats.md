---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetFloats.html"
source_sha256: 0cd0583e93e747644447f66b67d525a5929de03ee1fcd8997a1c26638747c2db
---

# [ComputeShader](ComputeShader.md).SetFloats

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetFloats(string name,
params float[] values);
```

## Declaration

```csharp
public void SetFloats(int nameID,
params float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Array variable name in the shader code. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| values | Value array to set. |

### Description

Set multiple consecutive float parameters at once.

This function can be used to set float vector, float array or float vector array values. For example, float4 myArray[4] in the compute shader can be filled by passing 16 floats. See [Compute Shaders](../Manual/class-ComputeShader.md) for information on data layout rules and cross-platform compatibility.  
  
This API feeds raw data to the constant buffer, so the provided data must follow the HLSL constant buffer data layout rules. This means that the the array elements must be aligned on float4; for example, float4 data requires no padding, float3 data needs one float padding for each element, float2 data needs two floats, and so on.  
  
Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in this ComputeShader.  
  
Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetInt](ComputeShader.SetInt.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVector](ComputeShader.SetVector.md), [SetVectorArray](ComputeShader.SetVectorArray.md).
