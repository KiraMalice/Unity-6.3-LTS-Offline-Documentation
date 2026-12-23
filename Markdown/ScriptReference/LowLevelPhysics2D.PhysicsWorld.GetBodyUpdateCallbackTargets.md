---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetBodyUpdateCallbackTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetBodyUpdateCallbackTargets.html"
source_sha256: 8ad0cfad2e38982d5b3dcb5e5feb705df1ed666d47e1a65c5b1b425d9312d423
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetBodyUpdateCallbackTargets

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.BodyUpdateCallbackTargets GetBodyUpdateCallbackTargets(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**BodyUpdateCallbackTargets**
The contact callback target results. This must be disposed of after use otherwise leaks will occur. The exception to this is if there are no targets returned.

### Description

Get all current [PhysicsWorld.bodyUpdateEvents](LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.md) where either of the [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) involved are valid (see [PhysicsBody.isValid](LowLevelPhysics2D.PhysicsBody-isValid.md)) and have a callback target assigned (see [PhysicsBody.callbackTarget](LowLevelPhysics2D.PhysicsBody-callbackTarget.md)).
