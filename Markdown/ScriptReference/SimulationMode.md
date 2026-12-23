---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode.html"
source_sha256: b3ebb8225ef8887a7ccf7270d4e5b43ea09443ce0d4400a88c1633d23ba3b9a5
---

# SimulationMode

enumeration

## Declaration

```csharp

```

### Description

A selection of modes that control when Unity executes the physics simulation.

Additional resources: [Physics.simulationMode](Physics-simulationMode.md).

```csharp
// SimulationMode.FixedUpdate is the default setting in Unity.
// Attach this script to a gameObject and enter runtime mode.

using UnityEngine;

public class ManualPhysicsSimulation : MonoBehaviour
{
    void Start()
    {
        Debug.Log("Current Physics.simulationMode: " + Physics.simulationMode);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [FixedUpdate](SimulationMode.FixedUpdate.md) | Use this enumeration to instruct Unity to execute the physics simulation immediately after the MonoBehaviour.FixedUpdate. |
| [Update](SimulationMode.Update.md) | Use this enumeration to instruct Unity to execute the physics simulation immediately after MonoBehaviour.Update. |
| [Script](SimulationMode.Script.md) | Use this enumeration to instruct Unity to execute the physics simulation manually when you call Physics.Simulate. |
