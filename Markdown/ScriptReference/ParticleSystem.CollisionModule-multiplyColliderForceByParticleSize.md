---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CollisionModule-multiplyColliderForceByParticleSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CollisionModule-multiplyColliderForceByParticleSize.html"
source_sha256: 69502bd87522bd39cee08472a4ffb4c4b9c76bf6b24cb9f3ce4dba112f1c6b19
---

# [ParticleSystem.CollisionModule](ParticleSystem.CollisionModule.md).multiplyColliderForceByParticleSize

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool multiplyColliderForceByParticleSize;
```

### Description

Specifies whether the physics system considers particle sizes when it applies forces to Colliders.

If enabled, the force applied to a collider is proportional to the area (2D) or volume (3D) of the particle hitting the collider.
Additional resources: [ParticleSystem.CollisionModule.colliderForce](ParticleSystem.CollisionModule-colliderForce.md), [ParticleSystem.collision](ParticleSystem-collision.md).
