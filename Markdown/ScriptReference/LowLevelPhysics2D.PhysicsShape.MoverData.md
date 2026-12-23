---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.MoverData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.MoverData.html"
source_sha256: 30952ba0c3915b93cc206816623aaa681a9a61ae342aa3ea367291fe656fc5ae
---

# MoverData

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The mover data assigned to a [PhysicsShape.moverData](LowLevelPhysics2D.PhysicsShape-moverData.md).
This is used when [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) are encountered when using [PhysicsWorld.CastMover](LowLevelPhysics2D.PhysicsWorld.CastMover.md).

### Properties

| Property | Description |
| --- | --- |
| [clipVelocity](LowLevelPhysics2D.PhysicsShape.MoverData-clipVelocity.md) | Controls if this shape can clip the mover velocity. |
| [pushLimit](LowLevelPhysics2D.PhysicsShape.MoverData-pushLimit.md) | Controls the amount this shape can push against a mover. To effectively set no limit, use System.Single.MaxValue. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsShape.MoverData](LowLevelPhysics2D.PhysicsShape.MoverData-ctor.md) | Create a default mover data. |
