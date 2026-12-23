---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.IsAffectedBy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.IsAffectedBy.html"
source_sha256: 67b57eb1d17385f1928613e2e1d38fc4456562c0e82a61742c8170b8b3453e1c
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).IsAffectedBy

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool IsAffectedBy(ParticleSystemForceField field);
```

### Parameters

| Parameter | Description |
| --- | --- |
| field | The Force Field to test. |

### Returns

**bool**
Whether the Force Field affects the Particle System.

### Description

Determines whether any particles are inside the influence of a Force Field.
