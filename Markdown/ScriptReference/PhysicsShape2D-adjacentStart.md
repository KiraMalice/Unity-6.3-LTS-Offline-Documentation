---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D-adjacentStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D-adjacentStart.html"
source_sha256: 6b49373626ae0b161aaa1c028fbc137e8449de5838eab0db01c953eceba0cc13
---

# [PhysicsShape2D](PhysicsShape2D.md).adjacentStart

## Declaration

```csharp
public Vector2 adjacentStart;
```

### Description

Defines the position of a virtual point adjacent to the start vertex of an edge shape.

An edge shape is comprised of multiple edge (line segments) defined by all its vertices. However, when a collision occurs with the start vertex of the shape then this vertex can be used to form a collision normal, and calculate the collision response. This allows for joining of individual edge shapes to produce a continuous collision surface.  
  
This property is identical to [EdgeCollider2D.adjacentStartPoint](EdgeCollider2D-adjacentStartPoint.md). It is only used when the [shapeType](PhysicsShape2D-shapeType.md) is [PhysicsShapeType2D.Edges](PhysicsShapeType2D.Edges.md) and [useAdjacentStart](PhysicsShape2D-useAdjacentStart.md) is true.
