---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent.html"
source_sha256: 6d2a8fc0079223510477fe71ccd37f90a204948e103908e745c190e1290b626f
---

# TriggerEndEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced when a pair of Shapes, one of which was a trigger, stopped touching.
An end event will be produced anything that destroys contacts happens, prior to the last world simulation step, which include things like setting the body transform, destroying a body or shape or changing a contact filter etc.
The shapes provided may have been destroyed so they should always be validated with [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md).
See [PhysicsWorld.triggerEndEvents](LowLevelPhysics2D.PhysicsWorld-triggerEndEvents.md).

### Properties

| Property | Description |
| --- | --- |
| [triggerShape](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent-triggerShape.md) | The trigger shape involved in the event. |
| [visitorShape](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent-visitorShape.md) | The shape that stopped touching the trigger shape. |
