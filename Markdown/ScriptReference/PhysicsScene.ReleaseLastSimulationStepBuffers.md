---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.ReleaseLastSimulationStepBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.ReleaseLastSimulationStepBuffers.html"
source_sha256: 37a51f335f6953ca156144401299c97b70fbe1a1a67b548ce462e4a4f8b18cb0
---

# [PhysicsScene](PhysicsScene.md).ReleaseLastSimulationStepBuffers

## Declaration

```csharp
public void ReleaseLastSimulationStepBuffers();
```

### Description

Clear and deallocate the simulation results.

Calling this method will result in all simulation result buffers used by this PhysicsScene to be deallocated. The method offers a manual alternative to the result clearing options present in the physics settings pane.
