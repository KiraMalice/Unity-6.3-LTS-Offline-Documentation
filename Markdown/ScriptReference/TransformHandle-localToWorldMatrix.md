---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-localToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-localToWorldMatrix.html"
source_sha256: 22c63b73a1f59534d57ac84904f2ee604efc042bd8b852b97103469b4fcedbce
---

# [TransformHandle](TransformHandle.md).localToWorldMatrix

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Matrix4x4 localToWorldMatrix;
```

### Description

Matrix that transforms a point from local space into world space (Read Only).

You can also use [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md) to transform coordinates instead of this matrix.  
  
Do not use this matrix to set shader parameters or to perform calculations related to rendering. Use [Renderer.localToWorldMatrix](Renderer-localToWorldMatrix.md) instead.
