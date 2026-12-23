---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.OnJointThreshold2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.OnJointThreshold2D.html"
source_sha256: 4f65e3a3c76a134b7e5183dda11ff598ae54388663b7b4c345053171b4505edc
---

# [PhysicsCallbacks.IJointThresholdCallback](LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.md).OnJointThreshold2D

## Declaration

```csharp
public void OnJointThreshold2D(LowLevelPhysics2D.PhysicsEvents.JointThresholdEvent thresholdEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| thresholdEvent | The event that occurred. |

### Description

Called when a [JointThresholdEvent](LowLevelPhysics2D.PhysicsEvents.JointThresholdEvent.md) for the object occurs.
This will always be called on the main-thread after the simulation has finished.
