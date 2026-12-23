---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.html"
source_sha256: 617044e467218f965fe9586a42b3c8d42d2f084c40181e4f4500eb89d586ffb2
---

# ContactManifold

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A contact manifold describes the contact points between colliding shapes.
Speculative collision is used so some contact points may be separated, a property available per-contact.

### Properties

| Property | Description |
| --- | --- |
| [normal](LowLevelPhysics2D.PhysicsShape.ContactManifold-normal.md) | The unit normal vector in world space, points from shape A to bodyB |
| [pointCount](LowLevelPhysics2D.PhysicsShape.ContactManifold-pointCount.md) | The number of manifold points available, in the range [0, 2]. |
| [points](LowLevelPhysics2D.PhysicsShape.ContactManifold-points.md) | The manifold points, up to two are possible. |
| [rollingImpulse](LowLevelPhysics2D.PhysicsShape.ContactManifold-rollingImpulse.md) | Angular impulse applied for rolling resistance (N " m " s = kg \* m^2 / s). |
| [speculativePointCount](LowLevelPhysics2D.PhysicsShape.ContactManifold-speculativePointCount.md) | The number of manifold points available that are speculative, in the range [0, 2]. |
| [this[int]](LowLevelPhysics2D.PhysicsShape.ContactManifold.Index_operator.md) | Indexer to access the manifold points. |
