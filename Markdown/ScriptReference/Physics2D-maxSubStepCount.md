---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-maxSubStepCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-maxSubStepCount.html"
source_sha256: 64b9ce4268c40938e7f09bae5a43a7dbf7c53dcf1b8e616766821cdbca0afa8b
---

# [Physics2D](Physics2D.md).maxSubStepCount

## Declaration

```csharp
public static int maxSubStepCount;
```

### Description

The maximum number of simulation sub-steps allowed per-frame when simulation sub-stepping is enabled.

When simulation sub-stepping is enabled with [Physics2D.useSubStepping](Physics2D-useSubStepping.md), this property is used to control the maximum number of simulation sub-steps that will occur.  
  
When sub-stepping occurs, multiple simulation sub-steps will happen. Running too many simulation sub-steps will result in poor performance. Indeed, the reason that sub-stepping is used is because of a low frame-rate situation so care needs to be taken to ensure that the situation is not made worse by running too many simulation sub-steps.  
  
If the required number of simulation sub-steps exceed the allowed [maximum](Physics2D-maxSubStepCount.md) and the frame-rate cannot be divided into updates at or higher than the [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md) then only the maximum number of sub-steps are used. This results in time being "lost" in the simulation with the benefit that the cost of sub-stepping is restrained. The total amount of "lost" time can be read from [PhysicsScene2D.subStepLostTime](PhysicsScene2D-subStepLostTime.md). The number of simulation sub-steps taken in the last simulation step can be read from [PhysicsScene2D.subStepCount](PhysicsScene2D-subStepCount.md). The cost of this should be monitored with the Unity Profiler using the Physics 2D Module.  
  
Additional resources: [Physics2D.useSubStepping](Physics2D-useSubStepping.md), [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md), [PhysicsScene2D.subStepCount](PhysicsScene2D-subStepCount.md) and [PhysicsScene2D.subStepLostTime](PhysicsScene2D-subStepLostTime.md).
