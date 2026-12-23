---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationStage.PublishSimulationResults.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationStage.PublishSimulationResults.html"
source_sha256: c8cd9c9cc0d5a900cd0c424aedaf6e3a035a27ca57fe5ce62397a225e69198d1
---

# [SimulationStage](SimulationStage.md).PublishSimulationResults

## Declaration

```csharp

```

### Description

This stage publishes simulation results.

Specifically, the stage:

- Applies latest [Rigidbody](Rigidbody.md) poses to corresponding [Transform](Transform.md) components.
- Applies latest [ArticulationBody](ArticulationBody.md) poses to corresponding [Transform](Transform.md) components.
- Invokes OnCollision, OnTrigger, OnJointBreak, and [Physics.ContactEvent](Physics.ContactEvent.md) events.
