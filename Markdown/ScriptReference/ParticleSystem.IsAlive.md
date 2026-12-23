---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.IsAlive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.IsAlive.html"
source_sha256: cb46d6738619cca66d742e115baa2b8d69595200589d368bc34865acc40984ed
---

# [ParticleSystem](ParticleSystem.md).IsAlive

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool IsAlive();
```

## Declaration

```csharp
public bool IsAlive(bool withChildren = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| withChildren | Check all child Particle Systems as well. |

### Returns

**bool**
True if the Particle System contains live particles or is still creating new particles. False if the Particle System has stopped emitting particles and all particles are dead.

### Description

Does the Particle System contain any live particles, or will it produce more?
