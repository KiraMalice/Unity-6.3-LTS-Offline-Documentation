---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-ringBufferLoopRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-ringBufferLoopRange.html"
source_sha256: 3c3572da0b7d6d2b01f4dbee631079c5e1b633d77aef2b681afdac6d6d01b046
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).ringBufferLoopRange

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector2 ringBufferLoopRange;
```

### Description

When [ParticleSystem.MainModule.ringBufferMode](ParticleSystem.MainModule-ringBufferMode.md) is set to loop, this value defines the proportion of the particle life that loops.

This enables you to use other particle properties that are applied over the particle lifetimes, such as SizeOverLifetime. When the system must replace a particle, it plays the particle from its current age to its full lifetime. Then, removes it.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var main = ps.main;
        main.ringBufferLoopRange = new Vector2(0.1f, 0.6f);
    }
}
```
