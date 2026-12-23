---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-emission.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-emission.html"
source_sha256: f395d57d90ff106e1a27343ab9d64cbf6abe9808ec42f7f74c35719c613ae791
---

# [ParticleSystem](ParticleSystem.md).emission

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.EmissionModule emission;
```

### Description

Script interface for the EmissionModule of a Particle System.

This module provides control over how many particles are emitted.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
// Create a Particle System
// At 2 and 4 secs the number of particles are changed to 100, then 200
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var em = ps.emission;
        em.enabled = true;

        em.rateOverTime = 20.0f;

        em.SetBursts(
            new ParticleSystem.Burst[]{
                new ParticleSystem.Burst(2.0f, 100),
                new ParticleSystem.Burst(4.0f, 100)
            });
    }
}
```
