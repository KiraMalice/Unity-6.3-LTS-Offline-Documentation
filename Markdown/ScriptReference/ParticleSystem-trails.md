---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-trails.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-trails.html"
source_sha256: 047d7252d45e9dd9ef7de9bb1ded6451fdc3df4e18f4c284c5a069c45d5345de
---

# [ParticleSystem](ParticleSystem.md).trails

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.TrailModule trails;
```

### Description

Script interface for the TrailsModule of a Particle System.

This module adds trails to your particles. Trails can either be left in the wake of particles as they move, or can connect each particle in the system together.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {

    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var trails = ps.trails;
        trails.enabled = true;
        trails.ratio = 0.5f;
    }
}
```
