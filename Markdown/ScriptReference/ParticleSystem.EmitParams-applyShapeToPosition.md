---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.EmitParams-applyShapeToPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.EmitParams-applyShapeToPosition.html"
source_sha256: 908beff1aee3fdd4baf76b653e15b3e37798ef98a02eb8eff19f92a31d2b4619
---

# [ParticleSystem.EmitParams](ParticleSystem.EmitParams.md).applyShapeToPosition

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool applyShapeToPosition;
```

### Description

When overriding the position of particles, setting this flag to true allows you to retain the influence of the shape module.

With this flag set to false, the position specified is the exact position where particles spawn from, and the shape module is ignored.
If true, the Particle System moves the shape module to the position specified in the EmitParams, then spawns new particles using the shape.
Additional resources: [ParticleSystem.EmitParams.position](ParticleSystem.EmitParams-position.md).

```csharp
using UnityEngine;

// In this example we have a Particle System emitting aligned particles; we then emit and override the position every 2 seconds.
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

        // Every 2 seconds we will emit.
        InvokeRepeating("DoEmit", 2.0f, 2.0f);
    }

    void DoEmit()
    {
        // Any parameters we assign in emitParams will override the current system's when we call Emit.
        // Here we will override the position. All other parameters will use the behavior defined in the Inspector.
        var emitParams = new ParticleSystem.EmitParams();
        emitParams.position = new Vector3(-5.0f, 0.0f, 0.0f);
        emitParams.applyShapeToPosition = true;
        system.Emit(emitParams, 10);
    }
}
```
