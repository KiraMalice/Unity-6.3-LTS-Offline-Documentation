---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendContactCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendContactCallbacks.html"
source_sha256: 00346a82f0a7b40b5b3f83abd07eb097ac0d52f018254f04ffb107e6ae0fec74
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).SendContactCallbacks

## Declaration

```csharp
public void SendContactCallbacks();
```

### Description

Send all current [PhysicsWorld.contactBeginEvents](LowLevelPhysics2D.PhysicsWorld-contactBeginEvents.md) and [PhysicsWorld.contactEndEvents](LowLevelPhysics2D.PhysicsWorld-contactEndEvents.md) where either of the [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) involved are valid (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)) and have a callback target assigned (see [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)).
These events will only be created if both of the shape pairs has [PhysicsShape.contactEvents](LowLevelPhysics2D.PhysicsShape-contactEvents.md) set to true.
Only callback targets that implement [IContactCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.md) will be called.
This will be called automatically if [PhysicsWorld.autoContactCallbacks](LowLevelPhysics2D.PhysicsWorld-autoContactCallbacks.md) is true.
This must be called on the main thread.
