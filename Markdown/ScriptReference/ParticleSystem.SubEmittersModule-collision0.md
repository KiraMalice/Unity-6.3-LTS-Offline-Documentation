---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SubEmittersModule-collision0.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SubEmittersModule-collision0.html"
source_sha256: 2351a09baa995c79a7b430af411c6f5fadde1a05522a03a708178eb6ad59dae2
---

**Method group is Obsolete**

# [ParticleSystem.SubEmittersModule](ParticleSystem.SubEmittersModule.md).collision0

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public ParticleSystem collision0;
```

### Description

Sub-Particle System which spawns at the locations of the collision of the particles from the parent system.

This module's Particle System uses the first set of emission burst properties to spawn a sub-Particle System. If the system does not contain burst properties, then the system emits nothing; if the system contains more than one set of burst properties, then it ignores the additional properties.
