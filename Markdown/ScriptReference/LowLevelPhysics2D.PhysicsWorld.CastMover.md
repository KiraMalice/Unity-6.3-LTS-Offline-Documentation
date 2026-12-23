---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastMover.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastMover.html"
source_sha256: f90fc7b484da3e3fb846ab4b352358585e3cce3e0d8aa2cb216603c267375588
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).CastMover

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.WorldMoverResult CastMover(LowLevelPhysics2D.PhysicsQuery.WorldMoverInput input);
```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The configuration of the mover to cast. |

### Returns

**WorldMoverResult**
The solved mover results.

### Description

Cast a "Mover" which is geometry designed to collide with the world and solve its movement.
Everything is specified via the [WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.md) with results returned in [WorldMoverResult](LowLevelPhysics2D.PhysicsQuery.WorldMoverResult.md).
