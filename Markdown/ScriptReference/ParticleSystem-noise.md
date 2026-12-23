---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-noise.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-noise.html"
source_sha256: 6b6372b1dea931da429f149468258cf03d3f22490e07db9c5824c2ec85b53764
---

# [ParticleSystem](ParticleSystem.md).noise

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.NoiseModule noise;
```

### Description

Script interface for the NoiseModule of a Particle System.

The Noise Module allows you to apply turbulence to the movement of your particles. Use the low quality settings to create computationally efficient Noise, or simulate smoother, richer Noise with the higher quality settings. You can also choose to define the behavior of the Noise individually for each axis.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var no = ps.noise;
        no.enabled = true;
        no.strength = 1.0f;
        no.quality = ParticleSystemNoiseQuality.High;
    }
}
```
