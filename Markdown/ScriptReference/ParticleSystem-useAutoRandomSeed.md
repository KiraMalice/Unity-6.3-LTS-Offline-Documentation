---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-useAutoRandomSeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-useAutoRandomSeed.html"
source_sha256: 1f0180088f96630642831d990eed09b14a0d615c61f022e050f9b4081d6eebed
---

# [ParticleSystem](ParticleSystem.md).useAutoRandomSeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool useAutoRandomSeed;
```

### Description

Controls whether the Particle System uses an automatically-generated random number to seed the random number generator.

If set to true, the Particle System will generate a new random seed each time it is played. If set to false, [ParticleSystem.randomSeed](ParticleSystem-randomSeed.md) will be used instead, allowing for a constant seed (useful if you want your particles to play in exactly the same way each time) or user-defined random value (for example, you may want to cycle through an array of seeds).
