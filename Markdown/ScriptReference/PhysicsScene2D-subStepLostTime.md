---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D-subStepLostTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D-subStepLostTime.html"
source_sha256: 070e5a6320041667cfd821514c670a38cd3921b591c32b86995b932530d42f57
---

# [PhysicsScene2D](PhysicsScene2D.md).subStepLostTime

## Declaration

```csharp
public float subStepLostTime;
```

### Description

The amount of simulation time that has been "lost" due to simulation sub-stepping hitting the maximum number of allowed sub-steps.

When simulation sub-stepping occurs, the number of sub-steps that run are limited to [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md). This can result is "lost" simulation time which is monitored and is available for analysis here. The cost of sub-stepping should be monitored with the Unity Profiler using the Physics 2D Module.  
  
Additional resources: [Physics2D.useSubStepping](Physics2D-useSubStepping.md), [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md), [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md) and [PhysicsScene2D.subStepCount](PhysicsScene2D-subStepCount.md).
