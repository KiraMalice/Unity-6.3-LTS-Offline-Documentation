---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetInts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetInts.html"
source_sha256: d595daca1146100acf5eb9f31af41303c20fcf9306179728bda4efdcaf53aeac
---

# [ComputeShader](ComputeShader.md).SetInts

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetInts(string name,
params int[] values);
```

## Declaration

```csharp
public void SetInts(int nameID,
params int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Array variable name in the shader code. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| values | Value array to set. |

### Description

Set multiple consecutive integer parameters at once.

This function can be used to set int vector, int array or int vector array values. For example, int4 myArray[4] in the compute shader can be filled by passing 16 integers. See [Compute Shaders](../Manual/class-ComputeShader.md) for information on data layout rules and cross-platform compatibility.  
  
This API feeds raw data to the constant buffer, so the provided data must follow the HLSL constant buffer data layout rules. This means that the the array elements must be aligned on float4; for example, float4 data requires no padding, float3 data needs one float padding for each element, float2 data needs two floats, and so on.  
  
Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in this ComputeShader.  
  
Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetFloats](ComputeShader.SetFloats.md), [SetInt](ComputeShader.SetInt.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVector](ComputeShader.SetVector.md), [SetVectorArray](ComputeShader.SetVectorArray.md).
