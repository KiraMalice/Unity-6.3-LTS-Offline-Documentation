---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.RunSimulationStages.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.RunSimulationStages.html"
source_sha256: d664cd2129720bd4800c5036f79aa1faed4b663e8b245a3fba161e84108173c2
---

# [PhysicsScene](PhysicsScene.md).RunSimulationStages

## Declaration

```csharp
public void RunSimulationStages(float step,
SimulationStage stages,
SimulationOption options = SimulationOption.All);
```

### Parameters

| Parameter | Description |
| --- | --- |
| step | The time to advance physics by. |
| stages | An enum to specify which stages to run. |
| options | A flag enum to specify any additional simulation options. |

### Description

Runs specified physics simulation stages on this physics scene.

Stages are processed in this order:

1. [SimulationStage.PrepareSimulation](SimulationStage.PrepareSimulation.md)
2. [SimulationStage.RunSimulation](SimulationStage.RunSimulation.md)
3. [SimulationStage.PublishSimulationResults](SimulationStage.PublishSimulationResults.md)

`step` argument can be any number if [SimulationStage.RunSimulation](SimulationStage.RunSimulation.md) stage is not specified.  
  
Additional resources: [PhysicsScene.Simulate](PhysicsScene.Simulate.md), [Physics.Simulate](Physics.Simulate.md).
