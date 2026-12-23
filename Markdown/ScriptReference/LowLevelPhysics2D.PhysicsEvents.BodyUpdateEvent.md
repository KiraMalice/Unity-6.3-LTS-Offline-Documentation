---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.html"
source_sha256: b98a1199a493dfc44144dd7c397558cf17ca10f7ad7b50d1cd0980087d9092e5
---

# BodyUpdateEvent

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

An event produced by a [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) that indicates the simulation changed the body in one of the following ways:
- The body transform was changed.
- The body fell asleep.
See [PhysicsWorld.bodyUpdateEvents](LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.md).

### Properties

| Property | Description |
| --- | --- |
| [body](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent-body.md) | The body this event relates to. |
| [fellAsleep](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent-fellAsleep.md) | Whether the body fell asleep or not. |
| [transform](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent-transform.md) | The current transform of the body. |
