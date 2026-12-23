---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.PreSolveEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.PreSolveEvent.html"
source_sha256: 35b19017bbc64cdc5f88d7a15d09425c9a35fc437d19bf0f2fc0e56f0e463cc2
---

# PreSolveEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced when a contact between a pair of [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) is updated, used to provide the ability to decide if the contact should be disabled or not.

### Properties

| Property | Description |
| --- | --- |
| [normal](LowLevelPhysics2D.PhysicsEvents.PreSolveEvent-normal.md) | The surface normal at the point of contact. |
| [physicsWorld](LowLevelPhysics2D.PhysicsEvents.PreSolveEvent-physicsWorld.md) | The physics world both shapes are within. |
| [point](LowLevelPhysics2D.PhysicsEvents.PreSolveEvent-point.md) | The point of contact. |
| [shapeA](LowLevelPhysics2D.PhysicsEvents.PreSolveEvent-shapeA.md) | One of the shapes involved in the event. |
| [shapeB](LowLevelPhysics2D.PhysicsEvents.PreSolveEvent-shapeB.md) | The other shape involved in the event. |
