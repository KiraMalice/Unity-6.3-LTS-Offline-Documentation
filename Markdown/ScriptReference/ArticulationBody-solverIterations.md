---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-solverIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-solverIterations.html"
source_sha256: ee25e01cae41331bb0132cc567effbd1b6ce56d5e95da86b63703395a3e1f18b
---

# [ArticulationBody](ArticulationBody.md).solverIterations

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int solverIterations;
```

### Description

The solverIterations determines how accurately articulation body joints and collision contacts are resolved.

If you are having trouble with connected articulation bodies oscillating and behaving erratically, setting
a higher solver iteration count may improve their stability, but is slower to compute.
Overrides [Physics.defaultSolverIterations](Physics-defaultSolverIterations.md). Must be positive.  
  
 Additional resources: [ArticulationBody.solverVelocityIterations](ArticulationBody-solverVelocityIterations.md).
