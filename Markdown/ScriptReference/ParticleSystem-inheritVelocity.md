---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-inheritVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-inheritVelocity.html"
source_sha256: 5d5d7b13a03c895bee75dba926c4e4234736e3a449c8fb371aa749a471cbdad4
---

# [ParticleSystem](ParticleSystem.md).inheritVelocity

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.InheritVelocityModule inheritVelocity;
```

### Description

Script interface for the InheritVelocityModule of a Particle System.

This module applies velocities to particles based on the velocity of the object that spawned them. For most Particle Systems, this is the GameObject velocity, but for sub-emitters, the velocity comes from the parent particle that the sub-emitter particle originated from.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var iv = ps.inheritVelocity;
        iv.enabled = true;

        AnimationCurve curve = new AnimationCurve();
        curve.AddKey(0.0f, 1.0f);
        curve.AddKey(1.0f, 0.0f);
        iv.curve = new ParticleSystem.MinMaxCurve(1.0f, curve);
    }
}
```
