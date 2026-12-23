---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget-triggerShapeTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget-triggerShapeTarget.html"
source_sha256: 0c4d20b616becb57cd397e4e1d4c0820f15c8fc7ada55218ab4119cd23f2e8ad
---

# [PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget](LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget.md).triggerShapeTarget

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback triggerShapeTarget;
```

### Description

The callback target ([PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)) associated with [PhysicsEvents.TriggerEndEvent.triggerShape](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent-triggerShape.md).
This returns any implemented [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md) or NULL if not implemented or no target.
