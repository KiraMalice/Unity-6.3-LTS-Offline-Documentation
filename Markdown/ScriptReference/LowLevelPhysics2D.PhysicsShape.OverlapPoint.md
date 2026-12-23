---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.OverlapPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.OverlapPoint.html"
source_sha256: 88541f454b475587f60cc004996c44cf50dc9aa296f6ccf7226d16d6fcfb24d1
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).OverlapPoint

## Declaration

```csharp
public bool OverlapPoint(Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The world point to check. |

### Returns

**bool**
Whether an intersection was found or not.

### Description

Check if a point intersects the shape.
This will only work on "closed" shapes.
See[ShapeType](LowLevelPhysics2D.PhysicsShape.ShapeType.md).
