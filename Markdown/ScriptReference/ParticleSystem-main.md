---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-main.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-main.html"
source_sha256: bf82b3ac0053ababcfccb9d8386dd9ab2c54526223907e4e492e6d379da0ccc8
---

# [ParticleSystem](ParticleSystem.md).main

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MainModule main;
```

### Description

Access the main Particle System settings.

This module provides access to the general settings that are displayed above all of the other module settings in the Particle System's Inspector window.  
  
Particle System modules do not need to be reassigned back to the system; they are interfaces and not independent objects.

```csharp
// Create a Particle System
// Set a 5 second start delay for the system, and a 2 second lifetime for each particle
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var main = ps.main;

        main.startDelay = 5.0f;
        main.startLifetime = 2.0f;
    }
}
```
