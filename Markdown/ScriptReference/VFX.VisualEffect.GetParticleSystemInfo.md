---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetParticleSystemInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetParticleSystemInfo.html"
source_sha256: fc644d58f3b36525cf13fdc27fd80571357453afb23f7b1f23dc33cb253e867a
---

# [VisualEffect](VFX.VisualEffect.md).GetParticleSystemInfo

## Declaration

```csharp
public VFX.VFXParticleSystemInfo GetParticleSystemInfo(string name);
```

## Declaration

```csharp
public VFX.VFXParticleSystemInfo GetParticleSystemInfo(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The system ID. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the particle system. |

### Returns

**VFXParticleSystemInfo**
A VFXSystemInfo instance.

### Description

Gets information on a particle system.
