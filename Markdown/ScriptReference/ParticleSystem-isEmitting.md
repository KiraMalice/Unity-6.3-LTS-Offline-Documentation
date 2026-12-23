---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-isEmitting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-isEmitting.html"
source_sha256: a1742152ca639d9901efef8fdc42debf9228354b77ebeec364d2fb21d2b51b5a
---

# [ParticleSystem](ParticleSystem.md).isEmitting

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool isEmitting;
```

### Description

Determines whether the Particle System is emitting particles. A Particle System may stop emitting when its emission module has finished, it has been paused or if the system has been stopped using [Stop](ParticleSystem.Stop.md) with the [StopEmitting](ParticleSystemStopBehavior.StopEmitting.md) flag. Resume emitting by calling [Play](ParticleSystem.Play.md).
