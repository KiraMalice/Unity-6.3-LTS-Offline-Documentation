---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.html"
source_sha256: 839518fad3b5bfd69d0e230d17c1d3e42d3112e82ff4bfcc6a9ded3025362da7
---

# PhysicsShapeGroup2D

class in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents a group of [PhysicsShape2D](PhysicsShape2D.md) and their geometry.

A shape group represents multiple [PhysicsShape2D](PhysicsShape2D.md) of the same or mixed [PhysicsShapeType2D](PhysicsShapeType2D.md) along with their geometry. It is comprised of a single list of vertices ([GetShapeVertices](PhysicsShapegroup2D.GetShapeVertices.md)) along with a list of [PhysicsShape2D](PhysicsShape2D.md) which refer to specific ranges of those vertices i.e. they index into the list of vertices. Some shape types ([PhysicsShapeType2D](PhysicsShapeType2D.md)) use a fixed number of vertices and some use a variable number of vertices therefore this single vertices list is a compact and efficient representation for multiple [PhysicsShape2D](PhysicsShape2D.md) in a group.  
  
The shape group can be created by using the following methods:

- Calling [Collider2D.GetShapes](Collider2D.GetShapes.md) where it would then represent all the shapes produced by that [Collider2D](Collider2D.md)
- Calling [Rigidbody2D.GetShapes](Rigidbody2D.GetShapes.md) where it would then represent all the shapes produced by all the[Collider2D](Collider2D.md) attached to that [Rigidbody2D](Rigidbody2D.md)
- Manually populating with custom shapes by calling [AddCircle](PhysicsShapeGroup2D.AddCircle.md), [AddCapsule](PhysicsShapeGroup2D.AddCapsule.md), [AddPolygon](PhysicsShapeGroup2D.AddPolygon.md), [AddBox](PhysicsShapeGroup2D.AddBox.md) or [AddEdges](PhysicsShapeGroup2D.AddEdges.md).

### Properties

| Property | Description |
| --- | --- |
| [localToWorldMatrix](PhysicsShapeGroup2D-localToWorldMatrix.md) | Gets or sets a matrix that transforms the PhysicsShapeGroup2D vertices from local space into world space. |
| [shapeCount](PhysicsShapeGroup2D-shapeCount.md) | The total number of PhysicsShape2D in the shape group. (Read Only) |
| [vertexCount](PhysicsShapeGroup2D-vertexCount.md) | The total number of vertices in the shape group used to represent all PhysicsShape2D within it. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsShapeGroup2D](PhysicsShapeGroup2D-ctor.md) | Initializes and returns an instance of PhysicsShapeGroup2D. The shape group will be empty and ready for use by Collider2D.GetShapes, Rigidbody2D.GetShapes or manually adding shapes. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](PhysicsShapeGroup2D.Add.md) | Adds a copy of all the PhysicsShape2D and their geometry from the specified physicsShapeGroup into this shape group. The specified physicsShapeGroup is not modified. |
| [AddBox](PhysicsShapeGroup2D.AddBox.md) | Adds a box shape (PhysicsShapeType2D.Polygon) to the shape group. |
| [AddCapsule](PhysicsShapeGroup2D.AddCapsule.md) | Adds a capsule shape (PhysicsShapeType2D.Capsule) to the shape group. |
| [AddCircle](PhysicsShapeGroup2D.AddCircle.md) | Adds a circle shape (PhysicsShapeType2D.Circle) to the shape group. |
| [AddEdges](PhysicsShapeGroup2D.AddEdges.md) | Adds an edges shape (PhysicsShapeType2D.Edges) to the shape group. |
| [AddPolygon](PhysicsShapeGroup2D.AddPolygon.md) | Adds a polygon shape (PhysicsShapeType2D.Polygon) to the shape group. |
| [Clear](PhysicsShapeGroup2D.Clear.md) | Clears all the vertices and shapes from the PhysicsShapeGroup. |
| [DeleteShape](PhysicsShapeGroup2D.DeleteShape.md) | When destroying a shape at the specified shapeIndex, all other shapes that exist above the specified shapeIndex will have their shape indices updated appropriately. |
| [GetShape](PhysicsShapeGroup2D.GetShape.md) | Gets the PhysicsShape2D stored at the specified shapeIndex. |
| [GetShapeData](PhysicsShapeGroup2D.GetShapeData.md) | Gets a copy of both the shapes and vertices in the PhysicsShapeGroup2D. |
| [GetShapeVertex](PhysicsShapeGroup2D.GetShapeVertex.md) | Gets a single vertex of a shape. The vertex index is zero-based with the shape having a quantity of vertex specified by PhysicsShape2D.vertexCount. |
| [GetShapeVertices](PhysicsShapeGroup2D.GetShapeVertices.md) | Gets a copy of the shape vertices in the PhysicsShapeGroup2D. |
| [SetShapeAdjacentVertices](PhysicsShapeGroup2D.SetShapeAdjacentVertices.md) | Sets the adjacent vertices of a shape. |
| [SetShapeRadius](PhysicsShapeGroup2D.SetShapeRadius.md) | Sets the radius of a shape. |
| [SetShapeVertex](PhysicsShapeGroup2D.SetShapeVertex.md) | Sets a single vertex of a shape. |
