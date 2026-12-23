---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget-visitorShapeTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget-visitorShapeTarget.html"
source_sha256: b92f5c68966aa7ff245f52435bfc36d86d74a3ad9733c4ebe6456fa3e3e2e40e
---

# [PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget](LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets.TriggerEndTarget.md).visitorShapeTarget

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback visitorShapeTarget;
```

### Description

The callback target ([PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)) associated with [PhysicsEvents.TriggerEndEvent.visitorShape](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent-visitorShape.md).
This returns any implemented [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md) or NULL if not implemented or no target.
