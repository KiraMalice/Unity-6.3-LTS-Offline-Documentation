---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-customSimulationSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-customSimulationSpace.html"
source_sha256: 94fbd3394393006df28d634e3aa8dae2faad8a51fe2ed659ef89eef39e685358
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).customSimulationSpace

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Transform customSimulationSpace;
```

### Description

Simulate particles relative to a custom transform component.

Additional resources: [ParticleSystemSimulationSpace.Custom](ParticleSystemSimulationSpace.Custom.md).

```csharp
using System.Collections;
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public Transform relativeTo;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.simulationSpace = ParticleSystemSimulationSpace.Custom;
        main.customSimulationSpace = relativeTo;
    }
}
```
