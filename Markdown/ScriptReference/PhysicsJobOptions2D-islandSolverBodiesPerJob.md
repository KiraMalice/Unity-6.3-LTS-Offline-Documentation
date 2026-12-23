---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-islandSolverBodiesPerJob.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-islandSolverBodiesPerJob.html"
source_sha256: 161e2d115495391db2905b4e6a945ba164724c00b220057b758a5bbf3904c853
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).islandSolverBodiesPerJob

## Declaration

```csharp
public int islandSolverBodiesPerJob;
```

### Description

Controls the minimum number of bodies to solve in each simulation job when performing island solving.

For an overview of these properties and advice on how to use them, see [PhysicsJobOptions2D](PhysicsJobOptions2D.md).  
  
The following job profiler names are affected by this property:  
  
• Physics2D.SolveDiscreteIslandSyncBodiesJob  
• Physics2D.SolveDiscreteIslandVelocitiesJob  
• Physics2D.SolveContinuousIslandIntegratePositionsJob.
