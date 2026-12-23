---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactHitEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactHitEvent.html"
source_sha256: ab61ccd2f34e338eff6713ac37d4d93975f2dab25d44e73c0956213f95633bb3
---

# ContactHitEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced when a pair of [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) come into contact at relative speed exceeding the [PhysicsWorld.contactHitEventThreshold](LowLevelPhysics2D.PhysicsWorld-contactHitEventThreshold.md).  
  
 The shapes provided may have been destroyed so they should always be validated with [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md).
This may be reported for speculative contacts that have a confirmed impulse.
See [PhysicsWorld.contactHitEvents](LowLevelPhysics2D.PhysicsWorld-contactHitEvents.md).

### Properties

| Property | Description |
| --- | --- |
| [approachSpeed](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-approachSpeed.md) | The speed the shapes are approaching, typically in meters per second. This value is always positive. |
| [contactId](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-contactId.md) | The unique Id of the contact. This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with PhysicsShape.ContactId.isValid. |
| [normal](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-normal.md) | Normal vector that always points in the direction from shape A to shape B. |
| [point](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-point.md) | Point where the shapes hit at the beginning of the time step. This is a mid-point between the two surfaces. It could be at speculative point where the two shapes were not touching at the beginning of the time step. |
| [shapeA](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-shapeA.md) | One of the shapes involved in the event. |
| [shapeB](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-shapeB.md) | The other shape involved in the event. |
