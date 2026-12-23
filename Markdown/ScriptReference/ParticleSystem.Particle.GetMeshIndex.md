---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle.GetMeshIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle.GetMeshIndex.html"
source_sha256: ae286755c97732a3b1e8935a101265e1b575eaaff3a3bc419a78dd7074e670c7
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).GetMeshIndex

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int GetMeshIndex(ParticleSystem system);
```

### Parameters

| Parameter | Description |
| --- | --- |
| system | The Particle System from which this particle was emitted. |

### Returns

**int**
The index of the mesh used for rendering the particle.

### Description

Calculate the Mesh index of the particle, used for choosing which Mesh a particle is rendered with.
