---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetLateLatchProjectionMatrices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetLateLatchProjectionMatrices.html"
source_sha256: 49219b692e1250d6659614afd271bcfed6d0ac0faa7c50d68e1764c9849496c6
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetLateLatchProjectionMatrices

## Declaration

```csharp
public void SetLateLatchProjectionMatrices(Matrix4x4[] projectionMat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| projectionMat | Stereo projection matrices. |

### Description

Set the current stereo projection matrices for late latching. Stereo matrices is passed in as an array of two matrices.

This function is intended for the Universal Render Pipeline (URP) for late latching.
