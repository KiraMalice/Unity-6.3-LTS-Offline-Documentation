---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D-useAdjacentStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D-useAdjacentStart.html"
source_sha256: 700abfbcea884c3716b1c5911683d0f746ebf35c736d735adbcfc9038c5def60
---

# [PhysicsShape2D](PhysicsShape2D.md).useAdjacentStart

## Declaration

```csharp
public bool useAdjacentStart;
```

### Description

When the value is true, then the shape will use the [adjacentStart](PhysicsShape2D-adjacentStart.md) feature. When the value is false, then the shape will not use the [adjacentStart](PhysicsShape2D-adjacentEnd.md) feature.

This property is identical to [EdgeCollider2D.useAdjacentStartPoint](EdgeCollider2D-useAdjacentStartPoint.md).  
  
**NOTE**: This property is only used when the [shapeType](PhysicsShape2D-shapeType.md) is [PhysicsShapeType2D.Edges](PhysicsShapeType2D.Edges.md).
