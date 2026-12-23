---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetBodies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetBodies.html"
source_sha256: 7d45ee14508905f3bfcb67897d06b8d4c1e38f1917c4bd229bef39ee2dd9ce1d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetBodies

## Declaration

```csharp
public NativeArray<PhysicsBody> GetBodies(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsBody>**
The active body results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get all the active [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) in the specified world.
