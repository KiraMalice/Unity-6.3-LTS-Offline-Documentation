---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-cullingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-cullingMode.html"
source_sha256: 77d4b6705e40bf9eb41c18b1c98f084ef900d76cfb9fe0601972342ea9f6daf0
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).cullingMode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemCullingMode cullingMode;
```

### Description

Configure whether the Particle System will still be simulated each frame, when it is offscreen.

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
        main.cullingMode = ParticleSystemCullingMode.AlwaysSimulate;
    }
}
```
