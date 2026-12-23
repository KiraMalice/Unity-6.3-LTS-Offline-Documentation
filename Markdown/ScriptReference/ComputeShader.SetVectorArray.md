---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetVectorArray.html"
source_sha256: e9592355b76d7c997dfdffe8fa42af4971ebbaea828aa1a716b0fc9b81f3a6ee
---

# [ComputeShader](ComputeShader.md).SetVectorArray

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetVectorArray(string name,
Vector4[] values);
```

## Declaration

```csharp
public void SetVectorArray(int nameID,
Vector4[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Variable name in shader code. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| values | Value to set. |

### Description

Set a vector array parameter.

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in this ComputeShader.  
  
Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetFloats](ComputeShader.SetFloats.md), [SetInt](ComputeShader.SetInt.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVector](ComputeShader.SetVector.md).
