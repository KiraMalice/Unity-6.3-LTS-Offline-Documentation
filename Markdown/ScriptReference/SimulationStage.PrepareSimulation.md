---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationStage.PrepareSimulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationStage.PrepareSimulation.html"
source_sha256: e3f59e4508d675c6e993a2fb750a694ee68bdf3f3046d49bf4498ad38c0cbc77
---

# [SimulationStage](SimulationStage.md).PrepareSimulation

## Declaration

```csharp

```

### Description

This stage prepares the physics scene for simulation.

Specifically, this stage:

- Displays any pending errors from the physics system.
- Calls [Physics.SyncTransforms](Physics.SyncTransforms.md) to apply any pending [Transform](Transform.md) changes to the physics system.
- Stores interpolation poses.
