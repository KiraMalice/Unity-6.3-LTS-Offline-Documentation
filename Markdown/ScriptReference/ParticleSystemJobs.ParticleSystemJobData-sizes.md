---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemJobs.ParticleSystemJobData-sizes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemJobs.ParticleSystemJobData-sizes.html"
source_sha256: 4d778dca34847cfd90d7123c2ba22751f44ed9e8dc2a7d25983a73cb1cd6f1ba
---

# [ParticleSystemJobData](ParticleSystemJobs.ParticleSystemJobData.md).sizes

## Declaration

```csharp
public ParticleSystemJobs.ParticleSystemNativeArray3 sizes;
```

### Description

The size of each particle.

When using 3D sizes, all three axes contain data, otherwise only the x-axis contains size data, and Unity applies it uniformly to each axis.
