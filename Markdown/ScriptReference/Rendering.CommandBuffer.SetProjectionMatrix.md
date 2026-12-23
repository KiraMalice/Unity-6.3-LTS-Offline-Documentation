---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetProjectionMatrix.html"
source_sha256: 1e63e44278160c6d5400f42168428571063aeeb7f710a3796a85344bc4a52a2b
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetProjectionMatrix

## Declaration

```csharp
public void SetProjectionMatrix(Matrix4x4 proj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| proj | Projection (camera to clip space) matrix. |

### Description

Add a command to set the projection matrix.

The projection matrix is the matrix that transforms from view space into homogeneous clip space.  
  
When you want to set both the view and projection matrices, it's more efficient to use [SetViewProjectionMatrices](Rendering.CommandBuffer.SetViewProjectionMatrices.md) because it sets both in one CommandBuffer command.  
  
Additional resources: [SetViewMatrix](Rendering.CommandBuffer.SetViewMatrix.md), [SetViewProjectionMatrices](Rendering.CommandBuffer.SetViewProjectionMatrices.md), [Camera.projectionMatrix](Camera-projectionMatrix.md), [Matrix4x4.Perspective](Matrix4x4.Perspective.md).
