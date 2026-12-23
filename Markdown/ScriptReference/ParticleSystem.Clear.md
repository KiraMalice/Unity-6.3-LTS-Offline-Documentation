---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Clear.html"
source_sha256: 1f23f40fae56666e9b3ce7d345ed42ff689c0c5c658c56030b5d6f1dc07bbe93
---

# [ParticleSystem](ParticleSystem.md).Clear

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void Clear();
```

## Declaration

```csharp
public void Clear(bool withChildren = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| withChildren | Clear all child Particle Systems as well. |

### Description

Remove all particles in the Particle System.

This method also removes the particles from any linked sub-emitters. Use the withChildren parameter to remove particles from child Particle Systems that are not sub-emitters of the system.
