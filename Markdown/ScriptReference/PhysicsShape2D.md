---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D.html"
source_sha256: 0390ced99f0db8aaffd5f72810089ff44fe34edc0b2ef90b227ebe65e46e3813
---

# PhysicsShape2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents an efficient low-level physics shape used by the physics engine.

A [Collider2D](Collider2D.md) is a high-level representation of physics geometry that produces low-level [PhysicsShape2D](PhysicsShape2D.md) geometry that the physics engine understands. A [PhysicsShape2D](PhysicsShape2D.md) can represent any shape type as defined by [PhysicsShapeType2D](PhysicsShapeType2D.md).  
  
Additional resources: [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).

### Properties

| Property | Description |
| --- | --- |
| [adjacentEnd](PhysicsShape2D-adjacentEnd.md) | Defines the position of a virtual point adjacent to the end vertex of an edge shape. |
| [adjacentStart](PhysicsShape2D-adjacentStart.md) | Defines the position of a virtual point adjacent to the start vertex of an edge shape. |
| [radius](PhysicsShape2D-radius.md) | The radius of the shape. |
| [shapeType](PhysicsShape2D-shapeType.md) | The shape type determines how the vertices and radius are used by this PhysicsShape2D. |
| [useAdjacentEnd](PhysicsShape2D-useAdjacentEnd.md) | When the value is true, then the shape will use the adjacentEnd feature. When the value is false, then the shape will not use the adjacentEnd feature. |
| [useAdjacentStart](PhysicsShape2D-useAdjacentStart.md) | When the value is true, then the shape will use the adjacentStart feature. When the value is false, then the shape will not use the adjacentStart feature. |
| [vertexCount](PhysicsShape2D-vertexCount.md) | The total number of vertices used to represent the shape type. |
| [vertexStartIndex](PhysicsShape2D-vertexStartIndex.md) | The start index for the geometry of this shape within the PhysicsShapeGroup2D. |
