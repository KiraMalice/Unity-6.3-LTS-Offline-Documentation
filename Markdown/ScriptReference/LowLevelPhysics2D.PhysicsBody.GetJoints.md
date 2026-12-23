---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.GetJoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.GetJoints.html"
source_sha256: 2a5ec9a05c4638bd98a2becd9518db0f6f2c0f26cc139a37b15eefe3f38c1678
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).GetJoints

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
The joints attached to this body. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get the joints attached to this body.
