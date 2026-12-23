---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-time.html"
source_sha256: ce3709404c17b81bf4bbc96560dc2b090f106b4143d52ee875f9c82bb84ced58
---

# [ParticleSystem](ParticleSystem.md).time

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float time;
```

### Description

Playback position in seconds.

Use this to read the current playback time or to seek to a new playback time. For a looping system, this value wraps within the duration. For systems that specify a Start Delay, getting the time ignores the delay.  
  
Additional resources: ParticleSystem.MainModule.totalTime, [ParticleSystem.MainModule.startDelay](ParticleSystem.MainModule-startDelay.md).
