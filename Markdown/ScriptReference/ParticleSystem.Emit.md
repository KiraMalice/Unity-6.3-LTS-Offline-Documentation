---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Emit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Emit.html"
source_sha256: 0ed4fb06ab564bd1701f5414cfea7585b7038bc0acdc1a12a4dde8fde123e652
---

# [ParticleSystem](ParticleSystem.md).Emit

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void Emit(int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | Number of particles to emit. |

### Description

Emit `count` particles immediately.

---

## Declaration

```csharp
public void Emit(ParticleSystem.EmitParams emitParams,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| emitParams | Overidden particle properties. |
| count | Number of particles to emit. |

### Description

Emit a number of particles from script.

Setting properties in the emitParams will override those properties in the emitted particles. Any properties not modified will inherit the behavior specified in the inspector.

```csharp
using UnityEngine;

// In this example, we have a Particle System emitting green particles; we then emit and override some properties every 2 seconds.
public class EmitExample : MonoBehaviour
{
    public ParticleSystem system;

    void Start()
    {
        // A simple particle material with no texture.
        Material particleMaterial = new Material(Shader.Find("Particles/Standard Unlit"));

        // Create a green Particle System.
        var go = new GameObject("Particle System");
        go.transform.Rotate(-90, 0, 0); // Rotate so the system emits upwards.
        system = go.AddComponent<ParticleSystem>();
        go.GetComponent<ParticleSystemRenderer>().material = particleMaterial;
        var mainModule = system.main;
        mainModule.startColor = Color.green;
        mainModule.startSize = 0.5f;

        // Every 2 secs we will emit.
        InvokeRepeating("DoEmit", 2.0f, 2.0f);
    }

    void DoEmit()
    {
        // Any parameters we assign in emitParams will override the current system's when we call Emit.
        // Here we will override the start color and size.
        var emitParams = new ParticleSystem.EmitParams();
        emitParams.startColor = Color.red;
        emitParams.startSize = 0.2f;
        system.Emit(emitParams, 10);
        system.Play(); // Continue normal emissions
    }
}
```
