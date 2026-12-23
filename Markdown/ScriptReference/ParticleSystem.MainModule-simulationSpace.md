---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-simulationSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-simulationSpace.html"
source_sha256: da4e64be755f5a48dc998c761ad02d94dcdda4850f2c5f271d9b0741f87e9713
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).simulationSpace

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemSimulationSpace simulationSpace;
```

### Description

This selects the space in which to simulate particles. It can be either world or local space.

Toggle between local and world space simulation using the following example:

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool useLocal = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
        var main = ps.main;
        useLocal = main.simulationSpace == ParticleSystemSimulationSpace.Local;
    }

    void Update()
    {
        var main = ps.main;
        main.simulationSpace = useLocal ? ParticleSystemSimulationSpace.Local : ParticleSystemSimulationSpace.World;
    }

    void OnGUI()
    {
        useLocal = GUI.Toggle(new Rect(10, 60, 200, 30), useLocal, "Use Local Simulation Space");
    }
}
```

Simulate particles relative to an independent game object using the following example:

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class ParticleSystemScript : MonoBehaviour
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

    void Update()
    {
    }
}
```
