---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CollisionModule-enableInteriorCollisions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CollisionModule-enableInteriorCollisions.html"
source_sha256: 3a65824765ab6d61b650213e2eafaaf15c21dc9c10492c9529ae8018fb46d4c6
---

**Method group is Obsolete**

# [ParticleSystem.CollisionModule](ParticleSystem.CollisionModule.md).enableInteriorCollisions

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool enableInteriorCollisions;
```

### Description

Allow particles to collide when inside colliders.

This can be particularly useful if you move colliders around in a script, and using particles for pickups, in order to avoid missing any collision events. However, it may be necessary to disable it in other cases, where you could find particles getting trapped inside colliders.
