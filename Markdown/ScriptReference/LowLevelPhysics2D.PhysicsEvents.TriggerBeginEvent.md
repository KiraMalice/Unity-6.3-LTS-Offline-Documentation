---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent.html"
source_sha256: 4af38fdb9f2b4b6d5667a55a0699dee8f38e18227c5031965069a1a8c725cc1b
---

# TriggerBeginEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced when a pair of Shapes, one of which was a trigger, began touching.
The shapes provided may have been destroyed so they should always be validated with [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md).
See [PhysicsWorld.triggerBeginEvents](LowLevelPhysics2D.PhysicsWorld-triggerBeginEvents.md).

### Properties

| Property | Description |
| --- | --- |
| [triggerShape](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent-triggerShape.md) | The trigger shape involved in the event. |
| [visitorShape](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent-visitorShape.md) | The shape that began touching the trigger shape. |
