---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.GetComposers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.GetComposers.html"
source_sha256: 7984e0f5db8417fe89ff4fd302f1320f58b5d5a9143732d6b63cada5faaa0950
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).GetComposers

## Declaration

```csharp
public static NativeArray<PhysicsComposer> GetComposers(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsComposer>**
All the currently active composers.

### Description

Get all the currently active composers.
