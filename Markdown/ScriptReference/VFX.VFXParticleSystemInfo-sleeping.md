---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXParticleSystemInfo-sleeping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXParticleSystemInfo-sleeping.html"
source_sha256: 760bc059fd2b4f7e3da63f642bf63592061a83e419c894b1df3fa64aa60b3b53
---

# [VFXParticleSystemInfo](VFX.VFXParticleSystemInfo.md).sleeping

## Declaration

```csharp
public bool sleeping;
```

### Description

The sleep state of the particle system.

Unity skips render and dispatch commands while a particle system sleeps. The particle system wakes up if a spawn context triggers new hits.
