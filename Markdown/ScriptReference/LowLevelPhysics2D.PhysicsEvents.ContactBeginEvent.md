---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent.html"
source_sha256: 62325be701fdedf5f1dc9dc660a93a9f8a0087d9ecbfc8a2bd815b310e6e2665
---

# ContactBeginEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced by a pair of Shapes, neither of which are a trigger, began touching.
The shapes provided may have been destroyed so they should always be validated with [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md).
See [PhysicsWorld.contactBeginEvents](LowLevelPhysics2D.PhysicsWorld-contactBeginEvents.md).

### Properties

| Property | Description |
| --- | --- |
| [contactId](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent-contactId.md) | The unique Id of the contact. This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with PhysicsShape.ContactId.isValid. |
| [shapeA](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent-shapeA.md) | One of the shapes involved in the event. |
| [shapeB](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent-shapeB.md) | The other shape involved in the event. |
