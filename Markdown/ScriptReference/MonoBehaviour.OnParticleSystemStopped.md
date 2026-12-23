---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnParticleSystemStopped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnParticleSystemStopped.html"
source_sha256: 76848675acf010bed7b133b3034fe4551d2a3aa4a56661c0c10fde8611998c78
---

# [MonoBehaviour](MonoBehaviour.md).OnParticleSystemStopped()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

OnParticleSystemStopped is called when all particles in the system have died, and no new particles will be born. New particles cease to be created either after Stop is called, or when the duration property of a non-looping system has been exceeded.

This can be used to notify a script of when a Particle System has finished.
In order to receive the callback, you must set the [ParticleSystem.MainModule.stopAction](ParticleSystem.MainModule-stopAction.md) property to Callback.

```csharp
using UnityEngine;
using System.Collections;
using System.Collections.Generic;

public class StoppedScript : MonoBehaviour
{
    void Start()
    {
        var main = GetComponent<ParticleSystem>().main;
        main.stopAction = ParticleSystemStopAction.Callback;
    }

    void OnParticleSystemStopped()
    {
        Debug.Log("System has stopped!");
    }
}
```

In order to retrieve detailed information about all the collisions caused by the [ParticleSystem](ParticleSystem.md), you must use [ParticlePhysicsExtensions.GetTriggerParticles](ParticlePhysicsExtensions.GetTriggerParticles.md) to retrieve the array of [Particle](ParticleSystem.Particle.md).
