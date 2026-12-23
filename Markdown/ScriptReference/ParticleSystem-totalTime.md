---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-totalTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-totalTime.html"
source_sha256: 202bc5d2289f42035b0037a81bd9a7ce718e37df1c5098dc595eb8e7bc90f73a
---

# [ParticleSystem](ParticleSystem.md).totalTime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float totalTime;
```

### Description

Total playback time in seconds, including the Start Delay setting.

Use this to read the current playback time. For looping systems, the returned value is not wrapped within the duration, unlike [ParticleSystem.time](ParticleSystem-time.md).  
  
Additional resources: [ParticleSystem.MainModule.startDelay](ParticleSystem.MainModule-startDelay.md).
