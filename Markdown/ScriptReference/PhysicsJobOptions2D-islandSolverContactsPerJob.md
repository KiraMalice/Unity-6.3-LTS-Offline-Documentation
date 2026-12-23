---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-islandSolverContactsPerJob.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-islandSolverContactsPerJob.html"
source_sha256: 08519b941d4ce69838d3b52a5297a3e13a2078b7ad2700041f7f2ad2d66b68cb
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).islandSolverContactsPerJob

## Declaration

```csharp
public int islandSolverContactsPerJob;
```

### Description

Controls the minimum number of contacts to solve in each simulation job when performing island solving.

For an overview of these properties and advice on how to use them, see [PhysicsJobOptions2D](PhysicsJobOptions2D.md).  
  
The following job profiler names are affected by this property:  
  
• Physics2D.InitializeContactSolverJob  
• Physics2D.WarmStartContactSolverJob.  
• Physics2D.InitializeVelocityConstraintsJob  
• Physics2D.SolvePositionConstraintsJob  
• Physics2D.SolveVelocityConstraintsJob  
• Physics2D.StoreConstraintImpulsesJob  
• Physics2D.SolveContinuousPositionConstraintsJob.
