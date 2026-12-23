---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapShapeProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapShapeProxy.html"
source_sha256: 27a87df61fde6e7895028f16f0111a36dbdf733711d4dbb622dd047d33d0c18f
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).OverlapShapeProxy

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapShapeProxy(LowLevelPhysics2D.PhysicsShape.ShapeProxy shapeProxy,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeProxy | The shape proxy to use. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the shape proxy.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md). [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).
