---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationOption.IgnoreEmptyScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationOption.IgnoreEmptyScenes.html"
source_sha256: eb9cee44976026e11c2cc57212d8717a022a799be3a7e0a91ca8cff952d7ff80
---

# [SimulationOption](SimulationOption.md).IgnoreEmptyScenes

## Declaration

```csharp

```

### Description

Define whether or not to skip the simulation if there are no active physics objects in the scene.

Skips the [SimulationStage.RunSimulation](SimulationStage.RunSimulation.md) stage if there are no active Rigidbodies, ArticulationBodies, or Colliders in the scene.
This option has no effect if the [SimulationStage.RunSimulation](SimulationStage.RunSimulation.md) stage is not specified in the [PhysicsScene.RunSimulationStages](PhysicsScene.RunSimulationStages.md) call.
