---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain-callbackTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain-callbackTarget.html"
source_sha256: 5ddab9ee299f9857bc2eaff302b70792991feaa8a00d75b519f0fd87031db853
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).callbackTarget

## Declaration

```csharp
public object callbackTarget;
```

### Description

Get/Set the System.Object that callbacks for the shapes owned by this chain will be sent to.
Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected.
To avoid this, you should have at least a single reference to the object in your code.
This includes the following events:

- A [ContactFilterEvent](LowLevelPhysics2D.PhysicsEvents.ContactFilterEvent.md) with call [IContactFilterCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactFilterCallback.md).
- A [PreSolveEvent](LowLevelPhysics2D.PhysicsEvents.PreSolveEvent.md) with call [IPreSolveCallback](LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.md).
- A [TriggerBeginEvent](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent.md) with call [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md).
- A [TriggerEndEvent](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent.md) with call [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md).
- A [ContactBeginEvent](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent.md) with call [IContactCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.md).
- A [ContactEndEvent](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent.md) with call [IContactCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.md).
