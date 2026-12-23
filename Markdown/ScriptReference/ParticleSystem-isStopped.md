---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-isStopped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-isStopped.html"
source_sha256: 536a1f4c1f87c0526a48ad06043bb472606ec09e8c33ef0df72d1ce60247ecbc
---

# [ParticleSystem](ParticleSystem.md).isStopped

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool isStopped;
```

### Description

Determines whether the Particle System is in the stopped state.

This property is true after a call to [ParticleSystem.Stop](ParticleSystem.Stop.md) stops the system, if a non-looping system finishes playing and all its particles die, or if the system has not yet played.  
  
[ParticleSystem.IsAlive](ParticleSystem.IsAlive.md) is also false when the system is in the stopped state.
