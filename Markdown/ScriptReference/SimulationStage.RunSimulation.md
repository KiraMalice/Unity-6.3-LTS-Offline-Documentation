---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationStage.RunSimulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationStage.RunSimulation.html"
source_sha256: 9cb06939191a88a09498f0f37a75a5a5faf7ec8ec347cf0ce2d35f8be31a044e
---

# [SimulationStage](SimulationStage.md).RunSimulation

## Declaration

```csharp

```

### Description

This stage advances the scene in time.

Specifically, this stage:

- Clears stored contact, trigger, and joint break events.
- Updates all vehicles forward in time.
- Advances the physics scene forward in time.
- Invokes the [Physics.ContactModifyEvent](Physics.ContactModifyEvent.md).
- Reads and stores contact, trigger, and joint break events.
