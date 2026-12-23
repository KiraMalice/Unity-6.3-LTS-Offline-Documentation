---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetInt.html"
source_sha256: b97f5455bbc015b2823d240c1cca1dcbade1f5be5ad90a277457c6e214d5ad63
---

# [ComputeShader](ComputeShader.md).SetInt

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetInt(string name,
int val);
```

## Declaration

```csharp
public void SetInt(int nameID,
int val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Variable name in shader code. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| val | Value to set. |

### Description

Set an integer parameter.

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in this ComputeShader.  
  
Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetFloats](ComputeShader.SetFloats.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVector](ComputeShader.SetVector.md), [SetVectorArray](ComputeShader.SetVectorArray.md).
