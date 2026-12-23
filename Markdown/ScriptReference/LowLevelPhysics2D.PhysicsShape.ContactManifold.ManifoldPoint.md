---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint.html"
source_sha256: 6009a860ca65fe3725dbf8d2dbe0bb64ffa9e96d0d964516375362d2e33d8259
---

# ManifoldPoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Contains all the detail related to the geometry and dynamics of the contact.
You may use the ManifoldPoint.totalNormalImpulse to determine if there was an interaction during the time step.

### Properties

| Property | Description |
| --- | --- |
| [anchorA](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-anchorA.md) | Location of the contact point relative to shapeA's origin in world space. |
| [anchorB](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-anchorB.md) | Location of the contact point relative to shapeB's origin in world space. |
| [id](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-id.md) | Uniquely identifies a contact point between two shapes. This should not be confused with PhysicsShape.ContactId. |
| [normalImpulse](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-normalImpulse.md) | The impulse along the manifold normal vector. |
| [normalVelocity](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-normalVelocity.md) | Relative normal velocity pre-solve. Used for hit events. If the normal impulse is zero then there was no hit. Negative means shapes are approaching. |
| [persisted](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-persisted.md) | Did this contact point exist the previous step? |
| [point](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-point.md) | Location of the contact point in world space. Subject to precision loss at large coordinates. This point lags behind when contact recycling is used. Preference should be to use anchorA and/or anchorB for game logic. This is also known as the "clip" point. |
| [separation](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-separation.md) | The separation of the contact point, negative if penetrating. |
| [speculative](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-speculative.md) | Is the contact point speculative i.e. not currently interacting? |
| [tangentImpulse](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-tangentImpulse.md) | The friction impulse. |
| [totalNormalImpulse](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-totalNormalImpulse.md) | The total normal impulse applied across sub-stepping and restitution. This includes the warm starting impulse, the sub-step delta impulse, and the restitution impulse. This can be used to identify speculative contact points that had an interaction during the simulation step. |
