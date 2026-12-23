---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.GetPlaybackState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.GetPlaybackState.html"
source_sha256: e5dd5a6a966e4430a3f8ec13776f67359b6c2b1a7db32cf6d5a2ced6c81d5fda
---

# [ParticleSystem](ParticleSystem.md).GetPlaybackState

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.PlaybackState GetPlaybackState();
```

### Returns

**PlaybackState**
The current internal state of the Particle System.

### Description

Returns all the data that relates to the current internal state of the Particle System.

If you want to restore the Particle System to its current state in the future, store the PlaybackState this function returns along with [ParticleSystem.GetParticles](ParticleSystem.GetParticles.md) and [ParticleSystem.GetTrails](ParticleSystem.GetTrails.md).  
  
Additional resources: [PlaybackState](ParticleSystem.PlaybackState.md), [SetPlaybackState](ParticleSystem.SetPlaybackState.md), [GetTrails](ParticleSystem.GetTrails.md).
