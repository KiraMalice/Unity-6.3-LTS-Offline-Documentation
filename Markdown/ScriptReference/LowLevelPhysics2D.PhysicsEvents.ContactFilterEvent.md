---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactFilterEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactFilterEvent.html"
source_sha256: 64a6b58cab480af8bb8c4f2157d92af1649ae632687ddfa541d59997c32ac422
---

# ContactFilterEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced when a pair of [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) come into contact.
This can be used to decide if a contact between the two shapes should be created or not.

### Properties

| Property | Description |
| --- | --- |
| [physicsWorld](LowLevelPhysics2D.PhysicsEvents.ContactFilterEvent-physicsWorld.md) | The physics world both shapes are within. |
| [shapeA](LowLevelPhysics2D.PhysicsEvents.ContactFilterEvent-shapeA.md) | One of the shapes involved in the event. |
| [shapeB](LowLevelPhysics2D.PhysicsEvents.ContactFilterEvent-shapeB.md) | The other shape involved in the event. |
