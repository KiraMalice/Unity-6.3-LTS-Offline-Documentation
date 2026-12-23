---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.GetSegments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.GetSegments.html"
source_sha256: 19d7b4a8216ab29d0c73b7a790b116feddd13ff84ce6869dd70d5540da5737c0
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).GetSegments

## Declaration

```csharp
public NativeArray<PhysicsShape> GetSegments(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The chain segments that this chain has created and owns. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get all the Chain segments that this chain has created and owns.
