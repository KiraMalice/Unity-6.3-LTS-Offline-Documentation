---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetJoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetJoints.html"
source_sha256: c46bc834b8a63805b83aa832dd4bc38a2524e129eadac208261f4070e5af26e0
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetJoints

## Declaration

```csharp
public NativeArray<PhysicsJoint> GetJoints(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsJoint>**
The active joints results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get all the active [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md) in the specified world.
