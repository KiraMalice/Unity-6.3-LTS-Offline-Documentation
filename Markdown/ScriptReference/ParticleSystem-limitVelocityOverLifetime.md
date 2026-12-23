---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-limitVelocityOverLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-limitVelocityOverLifetime.html"
source_sha256: 96a8b6f032c88f88f02cf34e9eb2eb0d005b46a19b408f0b2279a10cd07703e0
---

# [ParticleSystem](ParticleSystem.md).limitVelocityOverLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.LimitVelocityOverLifetimeModule limitVelocityOverLifetime;
```

### Description

Script interface for the LimitVelocityOverLifetimeModule of a Particle System. .

This module reduces particle velocities by either applying drag or simply reducing velocity over time.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var lv = ps.limitVelocityOverLifetime;
        lv.enabled = true;
        lv.dampen = 0.5f;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 1.0f);
        curve.AddKey(1.0f, 0.0f);
        lv.limit = new ParticleSystem.MinMaxCurve(10.0f, curve);
    }
}
```
