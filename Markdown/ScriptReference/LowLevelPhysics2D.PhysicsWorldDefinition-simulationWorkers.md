---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-simulationWorkers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-simulationWorkers.html"
source_sha256: bea34eb711c10839f0b22bb75735c1d5b595bbd38a1cd1eb9c186b331b9fb58d
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).simulationWorkers

## Declaration

```csharp
public int simulationWorkers;
```

### Description

Get/Set the simulation worker count for the world.
A single simulation worker is always used for simulation therefore a worker count of one means single thread simulation only.
The actual quantity of workers used will always be capped to those available on the current device and reading the property will return the number of workers actually being used by the device.
Changing the worker count continuously is not recommend and will impact performance as it requires the task queue be recreated.
See [PhysicsWorld.simulationWorkers](LowLevelPhysics2D.PhysicsWorld-simulationWorkers.md).
