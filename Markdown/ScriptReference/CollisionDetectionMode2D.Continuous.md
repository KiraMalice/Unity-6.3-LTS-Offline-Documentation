---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CollisionDetectionMode2D.Continuous.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CollisionDetectionMode2D.Continuous.html"
source_sha256: 781677861e8d88be493e534039ef65707328e6ecd6886cd374569e673cc50449
---

# [CollisionDetectionMode2D](CollisionDetectionMode2D.md).Continuous

## Declaration

```csharp

```

### Description

Ensures that all collisions are detected when a [Rigidbody2D](Rigidbody2D.md) moves.

When using this mode, the collision detection system will detect all collisions in the path that a [Rigidbody2D](Rigidbody2D.md) moves along therefore preventing colliders attached to the rigidbody passing through other colliders at higher speeds. The physics system will also calculate a time-of-time calculation to ensure that the new position of the [Rigidbody2D](Rigidbody2D.md) is at the correct contact position with no overlaps. This mode however is much more expensive to calculate and should only be used when objects are moving at higher speeds or you are encountering objects overlapping or passing through each other.  
  
Additional resources: [Rigidbody2D.collisionDetectionMode](Rigidbody2D-collisionDetectionMode.md).
