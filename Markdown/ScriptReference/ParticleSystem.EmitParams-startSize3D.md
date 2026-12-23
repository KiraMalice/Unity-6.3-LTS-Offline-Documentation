---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmitParams-startSize3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmitParams-startSize3D.html"
source_sha256: 29d714e89a5b94e20cf9c302201c8f67b1bc2516e939bd683733aad9395b917a
---

# [ParticleSystem.EmitParams](ParticleSystem.EmitParams.md).startSize3D

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 startSize3D;
```

### Description

Override the initial 3D size of particles this system emits.

Additional resources: [ParticleSystem.Particle.startSize3D](ParticleSystem.Particle-startSize3D.md).

```csharp
using UnityEngine;

// In this example we have a Particle System emitting small particles; we then emit and override the size every 2 seconds.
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
        mainModule.startSizeXMultiplier = 0.2f;
        mainModule.startSizeYMultiplier = 0.2f;
        mainModule.startSizeZMultiplier = 0.2f;
        mainModule.startSize3D = true;

        // Every 2 seconds we will emit.
        InvokeRepeating("DoEmit", 2.0f, 2.0f);
    }

    void DoEmit()
    {
        // Any parameters we assign in emitParams will override the current system's when we call Emit.
        // Here we will override the size. All other parameters will use the behavior defined in the Inspector.
        var emitParams = new ParticleSystem.EmitParams();
        emitParams.startSize3D = new Vector3(0.5f, 0.1f, 0.0f);
        system.Emit(emitParams, 10);
    }
}
```
