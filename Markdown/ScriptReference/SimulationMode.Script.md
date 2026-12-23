---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode.Script.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode.Script.html"
source_sha256: 73b6cd2c43e6bcdf5a9fe850c0c90e4a6f3fd76067a651c003cb826de039472e
---

# [SimulationMode](SimulationMode.md).Script

## Declaration

```csharp

```

### Description

Use this enumeration to instruct Unity to execute the physics simulation manually when you call [Physics.Simulate](Physics.Simulate.md).

Executing the physics simulation in a script provides full control over when the simulation runs and the duration of simulation. Use this mode to emulate both [SimulationMode.FixedUpdate](SimulationMode.FixedUpdate.md) and [SimulationMode.Update](SimulationMode.Update.md), and any other custom time interval.  
  
The stability and determinism of the simulation depends on when Unity executes the simulation. If the simulation runs each frame, then it is always synchronized, including contacts between [Collider](Collider.md)s. This means that [Rigidbody](Rigidbody.md) interpolation is not required.  
  
Additional resources: [Physics.simulationMode](Physics-simulationMode.md).
