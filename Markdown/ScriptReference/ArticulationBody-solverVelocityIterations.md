---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-solverVelocityIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-solverVelocityIterations.html"
source_sha256: 8332c875923b2f9aac5b0d0bcebac0000a1c90c3e99f47c435ef59b60bd66feb
---

# [ArticulationBody](ArticulationBody.md).solverVelocityIterations

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int solverVelocityIterations;
```

### Description

The solverVelocityIterations affects how accurately articulation body joints and collision contacts are resolved during bounce.

Increasing this value will result in higher accuracy of the resulting exit velocity after an articulation body bounce.
You can try to increase this value if you are experiencing issues with jointed articulation bodies moving too much after collisions.
Overrides [Physics.defaultSolverVelocityIterations](Physics-defaultSolverVelocityIterations.md). Must be positive.  
  
 Additional resources: [ArticulationBody.solverIterations](ArticulationBody-solverIterations.md).
