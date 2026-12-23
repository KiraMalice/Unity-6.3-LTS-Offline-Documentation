---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemJobs.ParticleSystemJobData-inverseStartLifetimes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemJobs.ParticleSystemJobData-inverseStartLifetimes.html"
source_sha256: 9d357dca6b4470750d48c5504a2154cd844a9a0394b62601298eb09e763dc707
---

# [ParticleSystemJobData](ParticleSystemJobs.ParticleSystemJobData.md).inverseStartLifetimes

## Declaration

```csharp
public NativeArray<float> inverseStartLifetimes;
```

### Description

The lifetime of each particle, stored as 1.0f / lifetime.

There are more cases in the native code where we wish to divide by lifetime, rather than multiply by it. Therefore, storing the reciprocal allows us to perform efficent multiplies, rather than slow divides, in the majority of use-cases.
