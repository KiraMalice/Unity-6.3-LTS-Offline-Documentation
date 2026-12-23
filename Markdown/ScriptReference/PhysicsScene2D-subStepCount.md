---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D-subStepCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D-subStepCount.html"
source_sha256: 2dcb83b1865293424917a69b2551c425fc06bd70131ea59971fc9499a5adb1f5
---

# [PhysicsScene2D](PhysicsScene2D.md).subStepCount

## Declaration

```csharp
public int subStepCount;
```

### Description

The number of simulation sub-steps that occurred during the last simulation step.

When simulation sub-stepping occurs, the number of sub-steps that run are monitored with the actual count available for analysis here. The cost of sub-stepping should be monitored with the Unity Profiler using the Physics 2D Module.  
  
Additional resources: [Physics2D.useSubStepping](Physics2D-useSubStepping.md), [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md), [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md) and [PhysicsScene2D.subStepLostTime](PhysicsScene2D-subStepLostTime.md).
