---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-loop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-loop.html"
source_sha256: ef233b444c852b39025be987530973a998d800692ffc60e2a34e09fd2ede14a4
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).loop

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool loop;
```

### Description

Specifies whether the Particle System is looping.

If you disable looping on a playing Particle System, it stops at the end of the current loop.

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

        var main = ps.main;
        main.loop = true;
    }
}
```
