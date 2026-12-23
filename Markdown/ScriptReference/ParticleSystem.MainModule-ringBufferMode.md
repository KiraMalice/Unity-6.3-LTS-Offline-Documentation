---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-ringBufferMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-ringBufferMode.html"
source_sha256: 22b95c484faee382ee20058da476ff9320722800138222cac477ab207cabcb58
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).ringBufferMode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemRingBufferMode ringBufferMode;
```

### Description

Configure the Particle System to not kill its particles when their lifetimes are exceeded.

Rather than using the particle lifetimes to kill particles, the system replaces particles with new ones when there are more particles than specified in Max Particles.
Additional resources: [ParticleSystem.MainModule.ringBufferLoopRange](ParticleSystem.MainModule-ringBufferLoopRange.md).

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
        main.ringBufferMode = ParticleSystemRingBufferMode.PauseUntilReplaced;
    }
}
```
