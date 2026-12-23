---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-minSubStepFPS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-minSubStepFPS.html"
source_sha256: f54e1708a8490f9dd113bdab7057a50031d22ffef2af63a2ae6dfe749d640b8b
---

# [Physics2D](Physics2D.md).minSubStepFPS

## Declaration

```csharp
public static float minSubStepFPS;
```

### Description

The minimum FPS allowed for a simulation step before sub-stepping will be used.

When simulation sub-stepping is enabled with [Physics2D.useSubStepping](Physics2D-useSubStepping.md), this property is used as a FPS threshold below which simulation sub-stepping will occur. Specifically, when the current frame-rate is lower than this value, simulation sub-stepping will occur.  
  
This value should be set to the frame-rate you expect your simulation to start performing poorly. Unfortunately this has to be determined on a project-by-project basis because it depends on the complexity of the simulation components used and their configuration. A good rule of thumb here though is that as frame-rates reduce to less than 30 FPS, any simulation would be extremely approximate but some projects are still fine even at these low frequencies. The cost of this should be monitored with the Unity Profiler using the Physics 2D Module.  
  
Additional resources: [Physics2D.useSubStepping](Physics2D-useSubStepping.md), [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md), [PhysicsScene2D.subStepCount](PhysicsScene2D-subStepCount.md) and [PhysicsScene2D.subStepLostTime](PhysicsScene2D-subStepLostTime.md).
