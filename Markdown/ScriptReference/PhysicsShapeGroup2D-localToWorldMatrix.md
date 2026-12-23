---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D-localToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D-localToWorldMatrix.html"
source_sha256: 1fe0243b77efc16d06b2c3b5553415794a1aa3713c94f28c6ab81104186a8c13
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).localToWorldMatrix

## Declaration

```csharp
public Matrix4x4 localToWorldMatrix;
```

### Description

Gets or sets a matrix that transforms the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) vertices from local space into world space.

When retrieving a [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) via [Rigidbody2D.GetShapes](Rigidbody2D.GetShapes.md) or [Collider2D.GetShapes](Collider2D.GetShapes.md), this matrix will be set to the pose of the [Rigidbody2D](Rigidbody2D.md) unless a [Rigidbody2D](Rigidbody2D.md) is not available in which case the matrix it set to [Matrix4x4.identity](Matrix4x4-identity.md).
