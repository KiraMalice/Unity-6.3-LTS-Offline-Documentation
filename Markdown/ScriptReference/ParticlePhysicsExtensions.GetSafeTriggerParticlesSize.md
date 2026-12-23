---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticlePhysicsExtensions.GetSafeTriggerParticlesSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticlePhysicsExtensions.GetSafeTriggerParticlesSize.html"
source_sha256: 3927cc9a6f9cab389c9bd57b6350e8a4ac142d636fe26513d4d56d1df44711a4
---

# [ParticlePhysicsExtensions](ParticlePhysicsExtensions.md).GetSafeTriggerParticlesSize

## Declaration

```csharp
public static int GetSafeTriggerParticlesSize(ParticleSystem ps,
ParticleSystemTriggerEventType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ps | Particle system. |
| type | Type of trigger to return size for. |

### Returns

**int**
Number of particles with this trigger event type.

### Description

Safe array size for use with ParticleSystem.GetTriggerParticles.

This is guaranteed to be large enough to use with ParticleSystem.GetTriggerParticles for the current frame. GetTriggerParticles may return fewer elements for some GameObjects though.
