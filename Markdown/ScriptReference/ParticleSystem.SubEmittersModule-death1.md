---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SubEmittersModule-death1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SubEmittersModule-death1.html"
source_sha256: f8d07a16f0050e35eb0f4022af8b51920c3f630141a8761d974f211890dbd56f
---

**Method group is Obsolete**

# [ParticleSystem.SubEmittersModule](ParticleSystem.SubEmittersModule.md).death1

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public ParticleSystem death1;
```

### Description

Sub-Particle System to spawn on death of the parent system's particles.

The sub-Particle System will be emitted using the first emission burst parameters. If the system does not contain burst parameters, then nothing will be emitted; if the system contains more than one burst parameter, then the additional parameters will not be used.
