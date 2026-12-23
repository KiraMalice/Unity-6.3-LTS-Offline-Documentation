---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetFloat.html"
source_sha256: 6c35c650bfb486e3f4e1e949c519f0567e497b2531808ff1df7913aa366bc7c1
---

# [ComputeShader](ComputeShader.md).SetFloat

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetFloat(string name,
float val);
```

## Declaration

```csharp
public void SetFloat(int nameID,
float val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Variable name in shader code. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| val | Value to set. |

### Description

Set a float parameter.

Constant buffers are shared between all kernels in a single compute shader asset. Therefore this function affects all kernels in this ComputeShader.  
  
Additional resources: [SetFloats](ComputeShader.SetFloats.md), [SetInt](ComputeShader.SetInt.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetTexture](ComputeShader.SetTexture.md), [SetVector](ComputeShader.SetVector.md), [SetVectorArray](ComputeShader.SetVectorArray.md).
