---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLowLevelSettings2D-concurrentSimulations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLowLevelSettings2D-concurrentSimulations.html"
source_sha256: 44a0d7c556239d194ee9bd5a3e0c808e78e07e351e5366c288470d3307f3ce7a
---

# [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md).concurrentSimulations

## Declaration

```csharp
public int concurrentSimulations;
```

### Description

Controls how many simulations can be started in parallel.
Each one is started on its own worker and acts as its own main-thread.
Workers should ideally be left free for the solver otherwise it may degrade solving performance.
The actual quantity of workers used will always be capped to those available on the current device.  
  
 If the total number of workers available is below 4 then parallel simulation won't occur however parallel solving using workers will.
This should not be confused with the quantity of workers used when solving a simulation.
See [PhysicsWorldDefinition.simulationWorkers](LowLevelPhysics2D.PhysicsWorldDefinition-simulationWorkers.md).
