---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-startLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-startLifetime.html"
source_sha256: bb424b4acf0d94995ff78bb9dc8a28aac0c811768b8598f4566f380a40ff4a0e
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).startLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float startLifetime;
```

### Description

The starting lifetime of the particle.

This is the total lifetime of this particle in seconds. The Particle System sets this value when it first spawns the particle.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        ParticleSystem.Particle particle = new ParticleSystem.Particle();

        // Calculate how long the particle has been alive.
        float timeAlive = particle.startLifetime - particle.lifetime;
    }
}
```
