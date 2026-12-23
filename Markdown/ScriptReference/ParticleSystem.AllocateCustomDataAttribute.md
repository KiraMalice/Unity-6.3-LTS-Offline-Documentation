---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.AllocateCustomDataAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.AllocateCustomDataAttribute.html"
source_sha256: 763dd4ae371f330ae05de6e889b313f8b26b30195e041673ed6d6df0c5197f7d
---

# [ParticleSystem](ParticleSystem.md).AllocateCustomDataAttribute

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void AllocateCustomDataAttribute(ParticleSystemCustomData stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The custom data stream to allocate. |

### Description

Ensures that the [customData1](ParticleSystemJobs.ParticleSystemJobData-customData1.md) and [customData2](ParticleSystemJobs.ParticleSystemJobData-customData1.md) particle attribute arrays are allocated.

This is important if you want to use either of these attributes in a job, such as [IJobParticleSystem](ParticleSystemJobs.IJobParticleSystem.md).
