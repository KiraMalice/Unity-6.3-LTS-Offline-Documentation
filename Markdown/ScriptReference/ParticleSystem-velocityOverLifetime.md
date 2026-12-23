---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-velocityOverLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-velocityOverLifetime.html"
source_sha256: 49153df029a98769451235dbfd2fb427650b4eb8685d74e9332ee624c7d8e969
---

# [ParticleSystem](ParticleSystem.md).velocityOverLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.VelocityOverLifetimeModule velocityOverLifetime;
```

### Description

Script interface for the VelocityOverLifetimeModule of a Particle System.

This module sets the velocity of particles during their lifetime.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var vel = ps.velocityOverLifetime;
        vel.enabled = true;
        vel.space = ParticleSystemSimulationSpace.Local;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 1.0f);
        curve.AddKey(1.0f, 0.0f);
        vel.x = new ParticleSystem.MinMaxCurve(10.0f, curve);
    }
}
```
