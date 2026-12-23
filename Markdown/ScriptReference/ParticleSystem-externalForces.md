---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-externalForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-externalForces.html"
source_sha256: 662428b2b47fb734c95ba62ddc19eb1e5cd6199e66b922a4edff37b134c7ccc6
---

# [ParticleSystem](ParticleSystem.md).externalForces

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.ExternalForcesModule externalForces;
```

### Description

Script interface for the ExternalForcesModule of a Particle System.

This module enables [ParticleSystemForceField](ParticleSystemForceField.md) and [WindZone](WindZone.md) components to affect the Particle System.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {
    void Start() {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var ex = ps.externalForces;
        ex.enabled = true;
        ex.multiplier = 0.1f;
    }
}
```
