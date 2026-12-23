---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-simulationSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-simulationSpace.html"
source_sha256: 3ff5a474a661df433870e2e74281144acc2f812e2be0ccef04ba62f31f0992db
---

**Method group is Obsolete**

# [ParticleSystem](ParticleSystem.md).simulationSpace

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
Obsolete 

public ParticleSystemSimulationSpace simulationSpace;
```

### Description

This selects the space in which to simulate particles. It can be either world or local space.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    ParticleSystem part;
    bool useLocal = true;

    void Start()
    {
        part = GetComponent<ParticleSystem> ();
        useLocal = (part.simulationSpace == ParticleSystemSimulationSpace.Local);
    }

    void Update()
    {
        part.simulationSpace = (useLocal ? ParticleSystemSimulationSpace.Local : ParticleSystemSimulationSpace.World);
    }

    void OnGUI()
    {
        useLocal = GUI.Toggle(new Rect(10, 60, 200, 30), useLocal, " Use Local Simulation Space");
    }
}
```
