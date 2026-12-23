---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.AllocateMeshIndexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.AllocateMeshIndexAttribute.html"
source_sha256: 68bf91c4c60906ea98961c679cb8b71b17d9088534db1a487edd4e32e3b54ccf
---

# [ParticleSystem](ParticleSystem.md).AllocateMeshIndexAttribute

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void AllocateMeshIndexAttribute();
```

### Description

Ensures that the [meshIndices](ParticleSystemJobs.ParticleSystemJobData-meshIndices.md) particle attribute array is allocated.

This is important if you want to use this attribute in a job, such as [IJobParticleSystem](ParticleSystemJobs.IJobParticleSystem.md).
