---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget-triggerShapeTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget-triggerShapeTarget.html"
source_sha256: 8dfed3dc8269e1a130f224baf3c454cef7f52276e79a003b9cfb81fd03d29b77
---

# [PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget](LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerBeginTarget.md).triggerShapeTarget

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback triggerShapeTarget;
```

### Description

The callback target ([PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)) associated with [PhysicsEvents.TriggerBeginEvent.triggerShape](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent-triggerShape.md).
This returns any implemented [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md) or NULL if not implemented or no target.
