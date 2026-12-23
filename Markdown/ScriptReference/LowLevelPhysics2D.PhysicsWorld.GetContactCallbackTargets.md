---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetContactCallbackTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetContactCallbackTargets.html"
source_sha256: 1a07ad06f688bfa66395cca7fa8a435127a79c385734ec15b1f09d0934b31551
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetContactCallbackTargets

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.ContactCallbackTargets GetContactCallbackTargets(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**ContactCallbackTargets**
The contact callback target results. This must be disposed of after use otherwise leaks will occur. The exception to this is if there are no targets returned.

### Description

Get all current [PhysicsWorld.contactBeginEvents](LowLevelPhysics2D.PhysicsWorld-contactBeginEvents.md) and [PhysicsWorld.contactEndEvents](LowLevelPhysics2D.PhysicsWorld-contactEndEvents.md) where either of the [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) involved are valid (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)) and have a callback target assigned (see [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)).
