---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode2D.Script.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode2D.Script.html"
source_sha256: cd8d2aaa111d665a5a540da43633c50a016a407594d7b1518d272e5882172173
---

# [SimulationMode2D](SimulationMode2D.md).Script

## Declaration

```csharp

```

### Description

Use this enumeration to specify to Unity that it should execute the physics simulation manually when you call [Physics2D.Simulate](Physics2D.Simulate.md).

Executing the physics simulation in a script provides full control over when the simulation runs and the time over which it runs. Using this mode, you can emulate both [SimulationMode2D.FixedUpdate](SimulationMode2D.FixedUpdate.md) and [SimulationMode2D.Update](SimulationMode2D.Update.md) along with any other custom time interval.  
  
The stability and determinism of the simulation depends on when Unity executes the simulation. If the simulation runs each frame, then it is always synchronized, including contacts between [Collider2D](Collider2D.md)s. This means that [Rigidbody2D](Rigidbody2D.md) interpolation is not required.  
  
Additional resources: [Physics2D.simulationMode](Physics2D-simulationMode.md).
