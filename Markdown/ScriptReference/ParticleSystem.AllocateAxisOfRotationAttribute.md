---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.AllocateAxisOfRotationAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.AllocateAxisOfRotationAttribute.html"
source_sha256: f6c0662b411cf4400c1a4e7d6bed08831252c1de21d7bfd78ef518aa72fdcc94
---

# [ParticleSystem](ParticleSystem.md).AllocateAxisOfRotationAttribute

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void AllocateAxisOfRotationAttribute();
```

### Description

Ensures that the [axisOfRotations](ParticleSystemJobs.ParticleSystemJobData-axisOfRotations.md) particle attribute array is allocated.

This is important if you want to use this attribute in a job, such as [IJobParticleSystem](ParticleSystemJobs.IJobParticleSystem.md).
