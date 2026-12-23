---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetVector.html"
source_sha256: 01ef1383795d90ee84d3aae94f6503c3203abacb260a4db6b83d9bd23580c27b
---

# [ComputeShader](ComputeShader.md).SetVector

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetVector(string name,
Vector4 val);
```

## Declaration

```csharp
public void SetVector(int nameID,
Vector4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Variable name in shader code. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| val | Value to set. |

### Description

Set a vector parameter.

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in this ComputeShader.  
  
Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetFloats](ComputeShader.SetFloats.md), [SetInt](ComputeShader.SetInt.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVectorArray](ComputeShader.SetVectorArray.md).
