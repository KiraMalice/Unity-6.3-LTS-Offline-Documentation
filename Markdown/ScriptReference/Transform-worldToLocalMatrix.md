---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-worldToLocalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-worldToLocalMatrix.html"
source_sha256: 2d4f7947c894c28163ac2646fdb2c4c638aac6698b0d65d48082b75b4d86f4cc
---

# [Transform](Transform.md).worldToLocalMatrix

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Matrix4x4 worldToLocalMatrix;
```

### Description

Matrix that transforms a point from world space into local space (Read Only).

You can also use [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md) to transform coordinates instead of this matrix.  
  
Do not use this matrix to set shader parameters or to perform calculations related to rendering. Use [Renderer.worldToLocalMatrix](Renderer-worldToLocalMatrix.md) instead.
