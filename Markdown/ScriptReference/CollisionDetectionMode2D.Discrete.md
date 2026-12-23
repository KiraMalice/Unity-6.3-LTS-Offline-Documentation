---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CollisionDetectionMode2D.Discrete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CollisionDetectionMode2D.Discrete.html"
source_sha256: ca68c4a9ed387d55b4015a5e8a5c236cd6a4265735a932ed89247b3868cd6c44
---

# [CollisionDetectionMode2D](CollisionDetectionMode2D.md).Discrete

## Declaration

```csharp

```

### Description

When a [Rigidbody2D](Rigidbody2D.md) moves, only collisions at the new position are detected.

When using this mode, [Rigidbody2D](Rigidbody2D.md) that are moving fast can overlap or even pass through other colliders. This mode however is much faster to calculate and should only be used when objects are moving at relatively slow or moderate speeds and you are not encountering objects overlapping or passing through each other.  
  
Additional resources: [Rigidbody2D.collisionDetectionMode](Rigidbody2D-collisionDetectionMode.md).
