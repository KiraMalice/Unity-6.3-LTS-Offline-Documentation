---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SubEmittersModule-death0.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SubEmittersModule-death0.html"
source_sha256: cac7d8b8164e0cff04063df8eb0d2e818f638c21de57d0292299da794ccfcf5a
---

**Method group is Obsolete**

# [ParticleSystem.SubEmittersModule](ParticleSystem.SubEmittersModule.md).death0

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public ParticleSystem death0;
```

### Description

Sub-Particle System which spawns at the locations of the death of the particles from the parent system.

This module's Particle System uses the first set of emission burst properties to spawn a sub-Particle System. If the system does not contain burst properties, then the system emits nothing; if the system contains more than one set of burst properties, then it ignores the additional properties.
