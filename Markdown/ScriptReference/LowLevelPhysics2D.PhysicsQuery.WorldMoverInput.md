---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.html"
source_sha256: 060bf9565e4011f7d5ab67afc5241acb1bd51dbe46a590ef5c34cb7907760add
---

# WorldMoverInput

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The world mover arguments used by the world mover.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-defaultInput.md) | Create a default world mover input. |

### Properties

| Property | Description |
| --- | --- |
| [castFilter](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-castFilter.md) | The filter to use for checking casts. The advantage of a separate filter to PhysicsQuery.WorldMoverInput.overlapFilter is that you can check for overlaps in a different way to what you can hit when moving. For instance, you may or may not want to check for other movers in they existing in the world when moving but you want to always check them for overlap initially. |
| [collisionResults](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-collisionResults.md) | Whether to return all the individual MoverCollision results for all iterations or not. All the collisions will be returned in the WorldMoverResult results. |
| [geometry](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-geometry.md) | The mover geometry to use when checking for overlaps and casting. |
| [maxIterations](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-maxIterations.md) | Solving a movement is iterative and will continue until the maximum allowed iterations has been achieve, controlled by this value. The maximum allowed iterations will not always be used and solving will cease if the iteration movement falls below the square of the PhysicsQuery.WorldMoverInput.moveTolerance. |
| [moveTolerance](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-moveTolerance.md) | Solving a movement will cease if the movement falls below the square of this value. By default, this value is extremely small. Too high a value will result in solving ceasing too quickly, too small will result in all allowed PhysicsQuery.WorldMoverInput.maxIterations being used. |
| [overlapFilter](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-overlapFilter.md) | The filter to use for checking overlaps. |
| [targetPosition](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-targetPosition.md) | The position desired for the mover to achieve. This is typically calculated using the current velocity, any gravity required and time-integrated by the simulation time-step (delta-time). |
| [transform](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-transform.md) | The transform used to transform the geometry i.e. the mover starting pose. |
| [velocity](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-velocity.md) | The velocity used to calculate the PhysicsQuery.WorldMoverInput.targetPosition. This is not used for movement but it will be returned, modified by any surfaces hit. This velocity can then be used in subsequent inputs for movement. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsQuery.WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-ctor.md) | Create a default world mover input. |
