---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverResult.html"
source_sha256: f0e565aa6e41daceaf9cdebbb1df000a9f2a3fb93fbe8f7f52d7ec7f65e4cd0b
---

# WorldMoverResult

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The world mover result used by the world mover.

### Properties

| Property | Description |
| --- | --- |
| [collisionResults](LowLevelPhysics2D.PhysicsQuery.WorldMoverResult-collisionResults.md) | All the individual MoverCollision results for all iterations. Multiple non-unique contacts for the same PhysicsShape may be returned due to iterations, overlapping and casting. This is only populated if PhysicsQuery.WorldMoverInput.collisionResults is true. |
| [transform](LowLevelPhysics2D.PhysicsQuery.WorldMoverResult-transform.md) | The final transform the mover finished at. The transform rotation is always the same as the PhysicsQuery.WorldMoverInput.transform provided. |
| [velocity](LowLevelPhysics2D.PhysicsQuery.WorldMoverResult-velocity.md) | The final velocity the mover finished at. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](LowLevelPhysics2D.PhysicsQuery.WorldMoverResult.Dispose.md) | Dispose of any allocated memory for the collision results. |
