---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect-aliveParticleCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect-aliveParticleCount.html"
source_sha256: 16d6e2f7655ef3f4ec1eb1d9bcfaa3a3f78acd42b9c5c43ae7cf8939ab06f7e2
---

# [VisualEffect](VFX.VisualEffect.md).aliveParticleCount

## Declaration

```csharp
public int aliveParticleCount;
```

### Description

Returns the sum of all alive particles within the visual effect.

If the particle count is only available on the GPU, the actual result can be delayed. This is because the system uses an asynchronous readback to retrieve the result.
