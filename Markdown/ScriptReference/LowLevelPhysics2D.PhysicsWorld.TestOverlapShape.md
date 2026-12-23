---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapShape.html"
source_sha256: a54be89593ba29bf348dcfb6a587ec24048b329faff8f8b09d26fd79a1bbc846
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).TestOverlapShape

## Declaration

```csharp
public bool TestOverlapShape(LowLevelPhysics2D.PhysicsShape shape,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shape | The shape used to check overlap. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided shape overlaps any shapes.
The selected shape is excluded from any results and must be in this world otherwise a warning will be produced.
