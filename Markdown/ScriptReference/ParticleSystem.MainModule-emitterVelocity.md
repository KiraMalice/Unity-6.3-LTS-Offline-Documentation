---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-emitterVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-emitterVelocity.html"
source_sha256: cdf539fd8240a02256f96315fd7fb973c0e60146997f070e34cc33cec08672f1
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).emitterVelocity

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 emitterVelocity;
```

### Description

The current Particle System velocity.

If you set this property to a particular value, the [emitterVelocityMode](ParticleSystem.MainModule-emitterVelocityMode.md) automatically switches to [ParticleSystemEmitterVelocityMode.Custom](ParticleSystemEmitterVelocityMode.Custom.md).

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class Example : MonoBehaviour
{
    ParticleSystem.MainModule mainModule;

    void Start()
    {
        var particleSystem = GetComponent<ParticleSystem>();
        mainModule = particleSystem.main;
    }

    void OnGUI()
    {
        GUILayout.Label("Velocity: " + mainModule.emitterVelocity);
    }
}
```
