---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.JointThresholdCallbackTargets.JointThresholdTarget-jointTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.JointThresholdCallbackTargets.JointThresholdTarget-jointTarget.html"
source_sha256: 98e3c0fa10cd729630f50400f437c3378e547cba44fd9b8cb38ce097665fdcf5
---

# [PhysicsCallbacks.JointThresholdCallbackTargets.JointThresholdTarget](LowLevelPhysics2D.PhysicsCallbacks.JointThresholdCallbackTargets.JointThresholdTarget.md).jointTarget

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback jointTarget;
```

### Description

The [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) target ([PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)) associated with [PhysicsEvents.JointThresholdEvent.joint](LowLevelPhysics2D.PhysicsEvents.JointThresholdEvent-joint.md).
This returns any implemented [IJointThresholdCallback](LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.md) or NULL if not implemented or no target.
