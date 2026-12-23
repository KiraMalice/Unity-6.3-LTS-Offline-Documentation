---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-worldToLocalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-worldToLocalMatrix.html"
source_sha256: 1935f276b037d1cb01a72202ba877bcac9add685418c4df0a3ec2567814a9a13
---

# [Renderer](Renderer.md).worldToLocalMatrix

## Declaration

```csharp
public Matrix4x4 worldToLocalMatrix;
```

### Description

Matrix that transforms a point from world space into local space (Read Only).

Use this matrix for shader parameters and calculations related to rendering instead of [Transform.worldToLocalMatrix](Transform-worldToLocalMatrix.md).
The matrix from the Transform component does not take into account features such as static batching which modify a mesh's vertex coordinates.
