---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetTriggerCallbackTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetTriggerCallbackTargets.html"
source_sha256: 97d63d4149ac61968e3fba6ee723d9e157c308331d0e4e80d4ecdc37882d246f
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetTriggerCallbackTargets

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.TriggerCallbackTargets GetTriggerCallbackTargets(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**TriggerCallbackTargets**
The trigger callback target results. This must be disposed of after use otherwise leaks will occur. The exception to this is if there are no targets returned.

### Description

Get all current [PhysicsWorld.triggerBeginEvents](LowLevelPhysics2D.PhysicsWorld-triggerBeginEvents.md) and [PhysicsWorld.triggerEndEvents](LowLevelPhysics2D.PhysicsWorld-triggerEndEvents.md) where either of the [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) involved are valid (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)) and have a callback target assigned (see [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md)).
