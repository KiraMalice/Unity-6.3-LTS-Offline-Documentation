---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget-visitorShapeTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget-visitorShapeTarget.html"
source_sha256: dda2a5b0dfd3db9d3d2a216013454b1ef18a4fcbf5da06d7f2e158fbf4315ac3
---

# [PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget](LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget.md).visitorShapeTarget

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback visitorShapeTarget;
```

### Description

The callback target ([PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)) associated with [PhysicsEvents.TriggerBeginEvent.visitorShape](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent-visitorShape.md).
This returns any implemented [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md) or NULL if not implemented or no target.
