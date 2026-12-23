---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-useSubStepping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-useSubStepping.html"
source_sha256: 4489a91df37beaaa62b456b057f58e9fb0df0545633b8f7131cbfbc42b6611a7
---

# [Physics2D](Physics2D.md).useSubStepping

## Declaration

```csharp
public static bool useSubStepping;
```

### Description

Whether to use simulation sub-stepping during a simulation step.

When the simulation is set to run per-frame by setting the [Physics2D.simulationMode](Physics2D-simulationMode.md) to [Update](SimulationMode2D.Update.md) or [Script](SimulationMode2D.Script.md), this option will control if simulation sub-stepping can be used.  
  
When low frame-rate conditions occur, the simulation will be simulated with large time-steps. This results in a lower accuracy simulation. If the frame-rate becomes too low, the simulation will begin to break down resulting in joints being completely wrong, impulses being very large and rigidbodies moving eratically. This situation is known as "simulation explosion" meaning that the simulation is essentially in a failure condition which often cannot be recovered from without the scene being reloaded, effectively resetting the physics scene state. Obviously this should be avoided.  
  
To avoid this situation, simulation sub-stepping can be used. It achieves this by monitoring if the frame-rate has reduced below a specified threshold controlled by [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md). If it hasn't reduced below this threshold then a normal simulation step will occur. However if it has reduced below this threshold then the physics system will perform sub-stepping. Sub-stepping works by splitting up the current frame-rate [delta-time](Time-deltaTime.md) into multiple sub-steps, each a higher frequency. Doing this ensures that the physics is always simulated using a frequency equal to or higher than the specified [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md). This effectively guarantees a stable simulation.  
  
The penalty of using this feature is that sub-stepping (when the above threshold has been exceeded) has an additional CPU costs due to the fact that the simulation is being run multiple times although this can be reduced by not calculating contacts for all sub-steps as controlled by [Physics2D.useSubStepContacts](Physics2D-useSubStepContacts.md). The cost of this should be monitored with the Unity Profiler using the Physics 2D Module.  
  
The threshold is controlled by [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md) and the maximum number of sub-steps allowed is controlled by [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md).  
  
Additional resources: [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md), [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md), [PhysicsScene2D.subStepCount](PhysicsScene2D-subStepCount.md) and [PhysicsScene2D.subStepLostTime](PhysicsScene2D-subStepLostTime.md).
