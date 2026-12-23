---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-localToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-localToWorldMatrix.html"
source_sha256: 7bdda9129909edcfcbb17b62d872d9e19b433e8bdc79d80c30182c982b25db29
---

# [Collider2D](Collider2D.md).localToWorldMatrix

## Declaration

```csharp
public Matrix4x4 localToWorldMatrix;
```

### Description

The transformation matrix used to transform the Collider physics shapes to world space.

The [Collider2D](Collider2D.md) creates [PhysicsShape2D](PhysicsShape2D.md) in the space of any attached [Rigidbody2D](Rigidbody2D.md). The transformation matrix returned here transforms these shapes from the [Rigidbody2D](Rigidbody2D.md)'s local space to world space.  
  
If the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md) then [Matrix4x4.identity](Matrix4x4-identity.md) is returned because the [Collider2D](Collider2D.md) is Static and the subsequently created [PhysicsShape2D](PhysicsShape2D.md) will already be in world space.  
  
Additional resources: [Rigidbody2D.localToWorldMatrix](Rigidbody2D-localToWorldMatrix.md) and [Matrix4x4](Matrix4x4.md).
