---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-localToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-localToWorldMatrix.html"
source_sha256: 43253d6b3b8c9a5c72883afddaab40f1ae7c4c97cfec5e543409d641b9577914
---

# [Rigidbody2D](Rigidbody2D.md).localToWorldMatrix

## Declaration

```csharp
public Matrix4x4 localToWorldMatrix;
```

### Description

The transformation matrix used to transform the Rigidbody2D to world space.

The transformation matrix is calculated as the combination of the [Rigidbody2D.position](Rigidbody2D-position.md) and the [Rigidbody2D.rotation](Rigidbody2D-rotation.md).  
  
Additional resources: [Collider2D.localToWorldMatrix](Collider2D-localToWorldMatrix.md) and [Matrix4x4](Matrix4x4.md).
