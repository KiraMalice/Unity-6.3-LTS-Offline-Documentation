---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SetPlaybackState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SetPlaybackState.html"
source_sha256: 1136308dde6ead3dcae9d429cc0a253ea5633fee5210f3d61e2a3e3d9b32281a
---

# [ParticleSystem](ParticleSystem.md).SetPlaybackState

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetPlaybackState(ParticleSystem.PlaybackState playbackState);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playbackState | The PlaybackState to apply to the Particle System. |

### Description

Use this method with the results of an earlier call to [ParticleSystem.GetPlaybackState](ParticleSystem.GetPlaybackState.md), in order to restore the Particle System to the state stored in the playbackState object.

To fully restore a Particle System to a previous state, use this method along with [ParticleSystem.SetParticles](ParticleSystem.SetParticles.md) and ParticleSystem.SetTrails.  
  
Additional resources: [GetPlaybackState](ParticleSystem.GetPlaybackState.md), [SetParticles](ParticleSystem.SetParticles.md), [SetTrails](ParticleSystem.SetTrails.md).
