---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactEndEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactEndEvent.html"
source_sha256: d1667926cdbc40a9548c8c865fc500468d429a7a1d10b2ab68db3a663f10685c
---

# ContactEndEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced by a pair of Shapes, neither of which are a trigger, stopped touching.
You will get an end event if you do anything that destroys contacts prior to the last world simulation step which include things like setting the body transform, destroying a body etc.
The shapes provided may have been destroyed so they should always be validated with [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md).
See [PhysicsWorld.contactEndEvents](LowLevelPhysics2D.PhysicsWorld-contactEndEvents.md).

### Properties

| Property | Description |
| --- | --- |
| [contactId](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent-contactId.md) | The unique Id of the contact. This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with PhysicsShape.ContactId.isValid. |
| [shapeA](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent-shapeA.md) | One of the shapes involved in the event. |
| [shapeB](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent-shapeB.md) | The other shape involved in the event. |
