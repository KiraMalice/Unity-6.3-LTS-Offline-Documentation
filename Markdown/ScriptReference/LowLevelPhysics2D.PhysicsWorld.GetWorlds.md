---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetWorlds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetWorlds.html"
source_sha256: a0dfca3cb89e599ebc509e4ea43714408ad601bdf62add0e416f274190bd565d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetWorlds

## Declaration

```csharp
public static NativeArray<PhysicsWorld> GetWorlds(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsWorld>**
The active world results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get all the active [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).
This includes the [PhysicsWorld.defaultWorld](LowLevelPhysics2D.PhysicsWorld-defaultWorld.md) so will always contain at least a single world.
