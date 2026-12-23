---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CollisionModule-quality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CollisionModule-quality.html"
source_sha256: a044d81f6ce5bd5022d770fa264f1922092b58b1aef887b13f717428854b4b30
---

# [ParticleSystem.CollisionModule](ParticleSystem.CollisionModule.md).quality

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemCollisionQuality quality;
```

### Description

Specifies the accuracy of particle collisions against colliders in the Scene.

The high quality setting is the least likely to exhibit any leaked particles through colliders, but comes with the highest CPU load. Medium and low quality use simpler approximations and may leak particles, but offer faster performance.
