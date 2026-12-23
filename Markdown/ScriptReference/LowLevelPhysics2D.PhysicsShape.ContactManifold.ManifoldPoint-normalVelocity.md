---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-normalVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-normalVelocity.html"
source_sha256: 885b8c1cc6fe4262d51058276fdf101154710a0b5d68516afc6f92e166ff7c2e
---

# [PhysicsShape.ContactManifold.ManifoldPoint](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint.md).normalVelocity

## Declaration

```csharp
public float normalVelocity;
```

### Description

Relative normal velocity pre-solve. Used for hit events.
If the normal impulse is zero then there was no hit. Negative means shapes are approaching.
