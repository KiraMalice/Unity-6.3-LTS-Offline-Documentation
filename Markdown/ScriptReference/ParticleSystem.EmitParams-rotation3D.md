---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmitParams-rotation3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmitParams-rotation3D.html"
source_sha256: 9d587eb48170296b7799a9d89c8689ca3b0b730f7defaba525de7fb4fe96b80d
---

# [ParticleSystem.EmitParams](ParticleSystem.EmitParams.md).rotation3D

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 rotation3D;
```

### Description

Override the 3D rotation of particles this system emits.

Note that the values are Euler angles.
Additional resources: [ParticleSystem.Particle.rotation3D](ParticleSystem.Particle-rotation3D.md).

```csharp
using UnityEngine;

// In this example we have a Particle System emitting aligned particles; we then emit and override the rotation every 2 seconds.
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
        mainModule.startRotation3D = true;

        // Every 2 seconds we will emit.
        InvokeRepeating("DoEmit", 2.0f, 2.0f);
    }

    void DoEmit()
    {
        // Any parameters we assign in emitParams will override the current system's when we call Emit.
        // Here we will override the rotation. All other parameters will use the behavior defined in the Inspector.
        var emitParams = new ParticleSystem.EmitParams();
        emitParams.rotation3D = new Vector3(45.0f, 20.0f, 35.0f);
        system.Emit(emitParams, 10);
    }
}
```
