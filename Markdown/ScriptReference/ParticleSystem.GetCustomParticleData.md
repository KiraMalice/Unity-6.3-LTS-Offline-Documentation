---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.GetCustomParticleData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.GetCustomParticleData.html"
source_sha256: 4a39f0c7be0488c7f13f7352486c08b655bbc14c89667e2e47938fc257264c0f
---

# [ParticleSystem](ParticleSystem.md).GetCustomParticleData

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int GetCustomParticleData(List<Vector4> customData,
ParticleSystemCustomData streamIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| customData | The array of per-particle data. |
| streamIndex | Which stream to retrieve the data from. |

### Returns

**int**
The amount of valid per-particle data.

### Description

Get a stream of custom per-particle data.

Additional resources: [ParticleSystem.SetCustomParticleData](ParticleSystem.SetCustomParticleData.md).
