---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D-adjacentEnd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D-adjacentEnd.html"
source_sha256: 49af46cdbd04ec3bf2ff33900ed1c304d4e621a02e3449b14a3ef5f31c5f779e
---

# [PhysicsShape2D](PhysicsShape2D.md).adjacentEnd

## Declaration

```csharp
public Vector2 adjacentEnd;
```

### Description

Defines the position of a virtual point adjacent to the end vertex of an edge shape.

An edges shape is comprised of multiple edges (line segments) defined by all its vertices. However, when a collision occurs with the end vertex of the shape then this vertex can be used to form a collision normal, and calculate the collision response. This allows for joining of individual edge shapes to produce a continuous collision surface.  
  
This property is identical to [EdgeCollider2D.adjacentEndPoint](EdgeCollider2D-adjacentEndPoint.md). It is only used when the [shapeType](PhysicsShape2D-shapeType.md) is [PhysicsShapeType2D.Edges](PhysicsShapeType2D.Edges.md) and [useAdjacentEnd](PhysicsShape2D-useAdjacentEnd.md) is true.
