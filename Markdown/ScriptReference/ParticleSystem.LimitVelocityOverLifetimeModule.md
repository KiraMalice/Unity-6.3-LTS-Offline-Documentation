---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LimitVelocityOverLifetimeModule.html"
source_sha256: 514a7c2c489f2d15f7429f660fe828a38cc6d61489a20511b347896f4ce8e96c
---

# LimitVelocityOverLifetimeModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the Limit Velocity Over Lifetime module.

Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.limitVelocityOverLifetime](ParticleSystem-limitVelocityOverLifetime.md).

### Properties

| Property | Description |
| --- | --- |
| [dampen](ParticleSystem.LimitVelocityOverLifetimeModule-dampen.md) | Controls how much this module dampens particle velocities that exceed the velocity limit. |
| [drag](ParticleSystem.LimitVelocityOverLifetimeModule-drag.md) | Controls the amount of drag that this modules applies to the particle velocities. |
| [dragMultiplier](ParticleSystem.LimitVelocityOverLifetimeModule-dragMultiplier.md) | Specifies the drag multiplier. |
| [enabled](ParticleSystem.LimitVelocityOverLifetimeModule-enabled.md) | Specifies whether the LimitForceOverLifetimeModule is enabled or disabled. |
| [limit](ParticleSystem.LimitVelocityOverLifetimeModule-limit.md) | Maximum velocity curve, when not using one curve per axis. |
| [limitMultiplier](ParticleSystem.LimitVelocityOverLifetimeModule-limitMultiplier.md) | Change the limit multiplier. |
| [limitX](ParticleSystem.LimitVelocityOverLifetimeModule-limitX.md) | Maximum velocity curve for the x-axis. |
| [limitXMultiplier](ParticleSystem.LimitVelocityOverLifetimeModule-limitXMultiplier.md) | Change the limit multiplier on the x-axis. |
| [limitY](ParticleSystem.LimitVelocityOverLifetimeModule-limitY.md) | Maximum velocity curve for the y-axis. |
| [limitYMultiplier](ParticleSystem.LimitVelocityOverLifetimeModule-limitYMultiplier.md) | Change the limit multiplier on the y-axis. |
| [limitZ](ParticleSystem.LimitVelocityOverLifetimeModule-limitZ.md) | Maximum velocity curve for the z-axis. |
| [limitZMultiplier](ParticleSystem.LimitVelocityOverLifetimeModule-limitZMultiplier.md) | Change the limit multiplier on the z-axis. |
| [multiplyDragByParticleSize](ParticleSystem.LimitVelocityOverLifetimeModule-multiplyDragByParticleSize.md) | Adjust the amount of drag this module applies to particles, based on their sizes. |
| [multiplyDragByParticleVelocity](ParticleSystem.LimitVelocityOverLifetimeModule-multiplyDragByParticleVelocity.md) | Adjust the amount of drag this module applies to particles, based on their speeds. |
| [separateAxes](ParticleSystem.LimitVelocityOverLifetimeModule-separateAxes.md) | Set the velocity limit on each axis separately. This module uses ParticleSystem.LimitVelocityOverLifetimeModule.drag to dampen a particle's velocity if the velocity exceeds this value. |
| [space](ParticleSystem.LimitVelocityOverLifetimeModule-space.md) | Specifies if the velocity limits are in local space (rotated with the transform) or world space. |
