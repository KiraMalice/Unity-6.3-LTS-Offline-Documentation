---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.SetShapeVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.SetShapeVertex.html"
source_sha256: 7eeff9f5128c617c6493ed0a6a3dc9460ef631549f254cd9daaa97fdf6da8d25
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).SetShapeVertex

## Declaration

```csharp
public void SetShapeVertex(int shapeIndex,
int vertexIndex,
Vector2 vertex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The index of the shape stored in the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). The shape index is zero-based with the shape group having a quantity of shapes specified by [shapeCount](PhysicsShapeGroup2D-shapeCount.md). |
| vertexIndex | The index of the shape vertex stored in the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). The vertex index is zero-based with the shape having a quantity of vertex specified by [PhysicsShape2D.vertexCount](PhysicsShape2D-vertexCount.md). |
| vertex | The value to set the shape vertex to. |

### Description

Sets a single vertex of a shape.

**NOTE**: When accessing multiple vertices, it is more efficient to do one of the following:

- Get all the shape vertices using [GetShapeVertices](PhysicsShapeGroup2D.GetShapeVertices.md)
- Get all the shape group vertices using [GetShapeData](PhysicsShapeGroup2D.GetShapeData.md)
- Create the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) with explicit shapes and vertices lists using the shape group [Constructor](PhysicsShapeGroup2D-ctor.md)

Additional resources: [GetShapeVertex](PhysicsShapeGroup2D.GetShapeVertex.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create a shape group.
        var shapeGroup = new PhysicsShapeGroup2D();

        // Add a Capsule to the shape group.
        var shapeIndex = shapeGroup.AddCapsule
            (
                vertex0: Vector2.down,
                vertex1: Vector2.up,
                radius: 0.5f
            );

        // Fetch the shape vertices from the shape group.
        var vertex0 = shapeGroup.GetShapeVertex(shapeIndex, vertexIndex: 0);
        var vertex1 = shapeGroup.GetShapeVertex(shapeIndex, vertexIndex: 1);

        // Validate the Capsule vertices.
        Assert.AreEqual(Vector2.down, vertex0);
        Assert.AreEqual(Vector2.up, vertex1);

        // Set the shape vertices in the shape group.
        shapeGroup.SetShapeVertex(shapeIndex, vertexIndex: 0, vertex: Vector2.left);
        shapeGroup.SetShapeVertex(shapeIndex, vertexIndex: 1, vertex: Vector2.right);

        // Fetch the shape vertices from the shape group.
        vertex0 = shapeGroup.GetShapeVertex(shapeIndex, vertexIndex: 0);
        vertex1 = shapeGroup.GetShapeVertex(shapeIndex, vertexIndex: 1);

        // Validate the Capsule vertices.
        Assert.AreEqual(Vector2.left, vertex0);
        Assert.AreEqual(Vector2.right, vertex1);
    }
}
```
