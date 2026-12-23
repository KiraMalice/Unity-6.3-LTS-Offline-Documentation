---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.BodyUpdateCallbackTargets.BodyUpdateTarget-bodyTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.BodyUpdateCallbackTargets.BodyUpdateTarget-bodyTarget.html"
source_sha256: 857a327c960c900f85000597c339e7e54de7780bd578bd882f0b3f7b01474bfb
---

# [PhysicsCallbacks.BodyUpdateCallbackTargets.BodyUpdateTarget](LowLevelPhysics2D.PhysicsCallbacks.BodyUpdateCallbackTargets.BodyUpdateTarget.md).bodyTarget

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback bodyTarget;
```

### Description

The callback target ([PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)) associated with [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md).
This returns any implemented [IBodyUpdateCallback](LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.md) or NULL if not implemented or no target.
