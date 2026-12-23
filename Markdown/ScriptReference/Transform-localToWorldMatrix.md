---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-localToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-localToWorldMatrix.html"
source_sha256: 74f26f23736279558f195ed5ded874e0084a2563b8be64e52f5a7a29de5ecea4
---

# [Transform](Transform.md).localToWorldMatrix

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Matrix4x4 localToWorldMatrix;
```

### Description

Matrix that transforms a point from local space into world space (Read Only).

You can also use [Transform.TransformPoint](Transform.TransformPoint.md) to transform coordinates instead of this matrix.  
  
Do not use this matrix to set shader parameters or to perform calculations related to rendering. Use [Renderer.localToWorldMatrix](Renderer-localToWorldMatrix.md) instead.
