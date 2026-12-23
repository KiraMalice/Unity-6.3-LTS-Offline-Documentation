---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-worldToLocalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-worldToLocalMatrix.html"
source_sha256: fdda5815e23710e4d97ae7e7c9ad54c4fce578c9b1bee838d1617cf204f0012d
---

# [TransformHandle](TransformHandle.md).worldToLocalMatrix

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Matrix4x4 worldToLocalMatrix;
```

### Description

Matrix that transforms a point from world space into local space (Read Only).

You can also use [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md) to transform coordinates instead of this matrix.  
  
Do not use this matrix to set shader parameters or to perform calculations related to rendering. Use [Renderer.worldToLocalMatrix](Renderer-worldToLocalMatrix.md) instead.
