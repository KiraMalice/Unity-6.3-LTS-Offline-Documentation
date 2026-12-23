---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SetTrails.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SetTrails.html"
source_sha256: 56db9ff330221a9d2ac88aea1ae2815d50f7269ff2473f70d4ef062c4f30af77
---

**Method group is Obsolete**

# [ParticleSystem](ParticleSystem.md).SetTrails

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 


public void SetTrails(ParticleSystem.Trails trailData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trailData | The Trails to apply to the Particle System. |

### Description

Use this method with the results of an earlier call to [ParticleSystem.GetTrails](ParticleSystem.GetTrails.md), in order to restore the Particle System to the state stored in the Trails object.

To fully restore a Particle System to a previous state, use this method along with [ParticleSystem.SetParticles](ParticleSystem.SetParticles.md) and [ParticleSystem.SetPlaybackState](ParticleSystem.SetPlaybackState.md).  
  
Additional resources: [GetTrails](ParticleSystem.GetTrails.md), [SetParticles](ParticleSystem.SetParticles.md), [SetPlaybackState](ParticleSystem.SetPlaybackState.md).
