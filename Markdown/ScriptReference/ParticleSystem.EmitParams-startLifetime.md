---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmitParams-startLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmitParams-startLifetime.html"
source_sha256: 68484ab7682367bd3ff4676ae21f99833df3c026e19e1ccd02591e5488e26dec
---

# [ParticleSystem.EmitParams](ParticleSystem.EmitParams.md).startLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float startLifetime;
```

### Description

Override the lifetime of particles this system emits.

Additional resources: [ParticleSystem.Particle.startLifetime](ParticleSystem.Particle-startLifetime.md).

```csharp
using UnityEngine;

// In this example we have a Particle System emitting aligned particles; we then emit and override the lifetime every 2 seconds.
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem system;

    void Start()
    {
        // A simple particle material with no texture.
        Material particleMaterial = new Material(Shader.Find("Particles/Standard Unlit"));

        // Create a Particle System.
        var go = new GameObject("Particle System");
        go.transform.Rotate(-90, 0, 0); // Rotate so the system emits upwards.
        system = go.AddComponent<ParticleSystem>();
        go.GetComponent<ParticleSystemRenderer>().material = particleMaterial;
        var mainModule = system.main;
        mainModule.startLifetimeMultiplier = 0.1f;

        // Every 2 seconds we will emit.
        InvokeRepeating("DoEmit", 2.0f, 2.0f);
    }

    void DoEmit()
    {
        // Any parameters we assign in emitParams will override the current system's when we call Emit.
        // Here we will override the lifetime. All other parameters will use the behavior defined in the Inspector.
        var emitParams = new ParticleSystem.EmitParams();
        emitParams.startLifetime = 5.0f;
        system.Emit(emitParams, 10);
    }
}
```
