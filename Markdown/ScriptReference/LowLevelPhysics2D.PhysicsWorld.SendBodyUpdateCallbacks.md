---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendBodyUpdateCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendBodyUpdateCallbacks.html"
source_sha256: 273c198dc60f10b4c6857da97b6bb2aedcc52dfeb96ae2ee8f7d80f4177e79d1
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).SendBodyUpdateCallbacks

## Declaration

```csharp
public void SendBodyUpdateCallbacks();
```

### Description

Send all current [PhysicsWorld.bodyUpdateEvents](LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.md) where the [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) involved are valid (see [PhysicsBody.isValid](LowLevelPhysics2D.PhysicsBody-isValid.md)) and have a callback target assigned (see [PhysicsBody.callbackTarget](LowLevelPhysics2D.PhysicsBody-callbackTarget.md)).
Only callback targets that implement [IBodyUpdateCallback](LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.md) will be called.
This will be called automatically if [PhysicsWorld.autoBodyUpdateCallbacks](LowLevelPhysics2D.PhysicsWorld-autoBodyUpdateCallbacks.md) is true.
This must be called on the main thread.
