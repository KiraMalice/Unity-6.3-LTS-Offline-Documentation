---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-sizeOverLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-sizeOverLifetime.html"
source_sha256: 9f34598387a6242139902e4c125583716f934dee464a6e30fecc04aee6500cd4
---

# [ParticleSystem](ParticleSystem.md).sizeOverLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.SizeOverLifetimeModule sizeOverLifetime;
```

### Description

Script interface for the SizeOverLifetimeModule of a Particle System.

This module controls the size of particles throughout their lifetime.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var sz = ps.sizeOverLifetime;
        sz.enabled = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 0.1f);
        curve.AddKey(0.75f, 1.0f);

        sz.size = new ParticleSystem.MinMaxCurve(1.5f, curve);
    }
}
```
