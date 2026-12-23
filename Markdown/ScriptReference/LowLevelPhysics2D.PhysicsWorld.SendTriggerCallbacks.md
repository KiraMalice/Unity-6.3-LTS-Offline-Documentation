---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendTriggerCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendTriggerCallbacks.html"
source_sha256: 855377426e0070c5d329ce5abbf9a2830de9d29f6b4cf0953464d93a8747fcc0
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).SendTriggerCallbacks

## Declaration

```csharp
public void SendTriggerCallbacks();
```

### Description

Send all current [PhysicsWorld.triggerBeginEvents](LowLevelPhysics2D.PhysicsWorld-triggerBeginEvents.md) and [PhysicsWorld.triggerEndEvents](LowLevelPhysics2D.PhysicsWorld-triggerEndEvents.md) where either of the [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) involved are valid (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)) and have a callback target assigned (see [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)).
These events will only be created if one of the shape pairs has [PhysicsShape.triggerEvents](LowLevelPhysics2D.PhysicsShape-triggerEvents.md) set to true.
Only callback targets that implement [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md) will be called.
This will be called automatically if [PhysicsWorld.autoTriggerCallbacks](LowLevelPhysics2D.PhysicsWorld-autoTriggerCallbacks.md) is true.
This must be called on the main thread.
