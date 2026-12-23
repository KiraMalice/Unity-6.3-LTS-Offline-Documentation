---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CollisionModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CollisionModule.html"
source_sha256: 22d3b9e6b64d629387dcf21afe406508b87572bcb1cfb3feb8aec5b6395628ad
---

# CollisionModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the CollisionModule of a Particle System.

Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.collision](ParticleSystem-collision.md).

### Properties

| Property | Description |
| --- | --- |
| [bounce](ParticleSystem.CollisionModule-bounce.md) | How much force is applied to each particle after a collision. |
| [bounceMultiplier](ParticleSystem.CollisionModule-bounceMultiplier.md) | A multiplier for ParticleSystem.CollisionModule.bounce. |
| [colliderForce](ParticleSystem.CollisionModule-colliderForce.md) | How much force is applied to a Collider when hit by particles from this Particle System. |
| [collidesWith](ParticleSystem.CollisionModule-collidesWith.md) | Control which Layers this Particle System collides with. |
| [dampen](ParticleSystem.CollisionModule-dampen.md) | How much speed does each particle lose after a collision. |
| [dampenMultiplier](ParticleSystem.CollisionModule-dampenMultiplier.md) | Change the dampen multiplier. |
| [enabled](ParticleSystem.CollisionModule-enabled.md) | Specifies whether the CollisionModule is enabled or disabled. |
| [enableDynamicColliders](ParticleSystem.CollisionModule-enableDynamicColliders.md) | Allow particles to collide with dynamic colliders when using world collision mode. |
| [lifetimeLoss](ParticleSystem.CollisionModule-lifetimeLoss.md) | How much a collision reduces a particle's lifetime. |
| [lifetimeLossMultiplier](ParticleSystem.CollisionModule-lifetimeLossMultiplier.md) | Change the lifetime loss multiplier. |
| [maxCollisionShapes](ParticleSystem.CollisionModule-maxCollisionShapes.md) | The maximum number of collision shapes Unity considers for particle collisions. It ignores excess shapes. Terrains take priority. |
| [maxKillSpeed](ParticleSystem.CollisionModule-maxKillSpeed.md) | Kill particles whose speed goes above this threshold, after a collision. |
| [minKillSpeed](ParticleSystem.CollisionModule-minKillSpeed.md) | Kill particles whose speed falls below this threshold, after a collision. |
| [mode](ParticleSystem.CollisionModule-mode.md) | Choose between 2D and 3D world collisions. |
| [multiplyColliderForceByCollisionAngle](ParticleSystem.CollisionModule-multiplyColliderForceByCollisionAngle.md) | Specifies whether the physics system considers the collision angle when it applies forces from particles to Colliders. |
| [multiplyColliderForceByParticleSize](ParticleSystem.CollisionModule-multiplyColliderForceByParticleSize.md) | Specifies whether the physics system considers particle sizes when it applies forces to Colliders. |
| [multiplyColliderForceByParticleSpeed](ParticleSystem.CollisionModule-multiplyColliderForceByParticleSpeed.md) | Specifies whether the physics system considers particle speeds when it applies forces to Colliders. |
| [planeCount](ParticleSystem.CollisionModule-planeCount.md) | Shows the number of planes currently set as Colliders. |
| [quality](ParticleSystem.CollisionModule-quality.md) | Specifies the accuracy of particle collisions against colliders in the Scene. |
| [radiusScale](ParticleSystem.CollisionModule-radiusScale.md) | A multiplier that Unity applies to the size of each particle before collisions are processed. |
| [sendCollisionMessages](ParticleSystem.CollisionModule-sendCollisionMessages.md) | Send collision callback messages. |
| [type](ParticleSystem.CollisionModule-type.md) | The type of particle collision to perform. |
| [voxelSize](ParticleSystem.CollisionModule-voxelSize.md) | Size of voxels in the collision cache. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddPlane](ParticleSystem.CollisionModule.AddPlane.md) | Adds a collision plane to use with this Particle System. |
| [GetPlane](ParticleSystem.CollisionModule.GetPlane.md) | Get a collision plane associated with this Particle System. |
| [RemovePlane](ParticleSystem.CollisionModule.RemovePlane.md) | Removes a collision plane associated with this Particle System. |
| [SetPlane](ParticleSystem.CollisionModule.SetPlane.md) | Set a collision plane to use with this Particle System. |
