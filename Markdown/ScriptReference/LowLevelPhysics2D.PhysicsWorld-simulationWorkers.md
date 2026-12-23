---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-simulationWorkers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-simulationWorkers.html"
source_sha256: eb948016cd04ca4a62c25a12710e817a5eb070e1551d7b711de9b37338b7c20b
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).simulationWorkers

## Declaration

```csharp
public int simulationWorkers;
```

### Description

Get/Set the simulation worker count for the world.
A single simulation worker is always used for simulation therefore a worker count of one means single thread simulation only.
The actual quantity of workers used will always be capped to those available on the current device and reading the property will return the number of workers actually being used by the device.
Changing the worker count continuously is not recommend and will impact performance as it requires the task queue be recreated.
See [PhysicsWorldDefinition.simulationWorkers](LowLevelPhysics2D.PhysicsWorldDefinition-simulationWorkers.md).
