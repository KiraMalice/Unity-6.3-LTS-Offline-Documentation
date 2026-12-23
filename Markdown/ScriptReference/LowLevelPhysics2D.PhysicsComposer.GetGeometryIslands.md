---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.GetGeometryIslands.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.GetGeometryIslands.html"
source_sha256: 2e4bc02e325aca12ec07ee49dd852b4a3fbc26c37c1dd6cf5b18750ba0ad96cd
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).GetGeometryIslands

## Declaration

```csharp
public NativeArray<RangeInt> GetGeometryIslands(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<RangeInt>**
A NativeArray containing a series of ranges where each range is uniquely connected island where the range indicates both the start and end indices of the original polygon indices.

### Description

Get the geometry islands from a previous polygon geometry composition i.e. a call to [PhysicsComposer.CreatePolygonGeometry](LowLevelPhysics2D.PhysicsComposer.CreatePolygonGeometry.md) or [PhysicsComposer.CreateConvexHulls](LowLevelPhysics2D.PhysicsComposer.CreateConvexHulls.md).
Each generated polygon or convex-hull belongs to a unique island defining a set of polygons that are connected together as they share edges.
The array returned contains a series of ranges where each range is a unique connected island where the range indicates both the start index and length of the original polygon indices.
The number of discovered unique islands is defined by the size of the returned array.
