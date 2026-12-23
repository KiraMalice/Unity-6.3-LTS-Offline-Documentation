---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-concurrentSimulations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-concurrentSimulations.html"
source_sha256: 01d46f9054dbe4ac49d54e20b20a872b1b829afb3735e5175e56a2ee4fdc7dcc
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).concurrentSimulations

## Declaration

```csharp
public static int concurrentSimulations;
```

### Description

Controls how many simulations can be started in parallel.
Whilst running simulations in parallel can improver overall performance, workers should ideally be left free for the simulation solver otherwise it may degrade solving performance.
The actual quantity of workers used will always be capped to those available on the current device.
If the total number of workers available is below 4 then parallel simulation won't occur as generally this would reduce overall performance, however parallel solving of each simulation using workers will still be used.
This should not be confused with the quantity of workers used when solving a simulation.
