---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.SetShapeAdjacentVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.SetShapeAdjacentVertices.html"
source_sha256: 3bbbb1b665fcea2da5941db76dcd2b42c02d360800f8f64e1eb73b95d081bd6d
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).SetShapeAdjacentVertices

## Declaration

```csharp
public void SetShapeAdjacentVertices(int shapeIndex,
bool useAdjacentStart,
bool useAdjacentEnd,
Vector2 adjacentStart,
Vector2 adjacentEnd);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The index of the shape to be modified that is stored the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). |
| useAdjacentStart | Sets the [PhysicsShape2D.useAdjacentStart](PhysicsShape2D-useAdjacentStart.md) property of the selected shape. |
| useAdjacentEnd | Sets the [PhysicsShape2D.useAdjacentEnd](PhysicsShape2D-useAdjacentEnd.md) property of the selected shape. |
| adjacentStart | Sets the [PhysicsShape2D.adjacentStart](PhysicsShape2D-adjacentStart.md) property of the selected shape. |
| adjacentEnd | Sets the [PhysicsShape2D.adjacentEnd](PhysicsShape2D-adjacentEnd.md) property of the selected shape. |

### Description

Sets the adjacent vertices of a shape.

**NOTE**: Calling this on a [PhysicsShape2D](PhysicsShape2D.md) that does not have a [shapeType](PhysicsShape2D-shapeType.md) of [PhysicsShapeType2D.Edges](PhysicsShapeType2D.Edges.md) will result in an exception being thrown.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create a shape group.
        var shapeGroup = new PhysicsShapeGroup2D();

        // Add a list of Edges.
        var shapeIndex = shapeGroup.AddEdges
            (
                vertices: new List<Vector2>
                {
                    new Vector2(-4f, 0f),
                    new Vector2(-2f, -0.5f),
                    new Vector2(0f, 0f),
                    new Vector2(2f, -0.5f),
                    new Vector2(4f, 0f),
                },

                edgeRadius: 0.5f,

                useAdjacentStart: true,
                useAdjacentEnd: true,
                adjacentStart: new Vector2(-5f, -1f),
                adjacentEnd: new Vector2(6f, 2f)
            );

        // Fetch the actual shape created.
        var physicsShape = shapeGroup.GetShape(shapeIndex);

        // Validate what we created.
        Assert.AreEqual(PhysicsShapeType2D.Edges, physicsShape.shapeType);
        Assert.AreApproximatelyEqual(0.5f, physicsShape.radius);
        Assert.AreEqual(5, physicsShape.vertexCount);
        Assert.IsTrue(physicsShape.useAdjacentStart);
        Assert.IsTrue(physicsShape.useAdjacentEnd);
        Assert.AreEqual(new Vector2(-5f, -1f), physicsShape.adjacentStart);
        Assert.AreEqual(new Vector2(6f, 2f), physicsShape.adjacentEnd);

        // Set the adjacent vertices.
        shapeGroup.SetShapeAdjacentVertices(
            shapeIndex,
            useAdjacentStart: true,
            useAdjacentEnd: true,
            adjacentStart: new Vector2(-10f, -5f),
            adjacentEnd: new Vector2(12f, 3f));

        // Fetch the updated shape.
        physicsShape = shapeGroup.GetShape(shapeIndex);

        // Validate what we updated.
        Assert.IsTrue(physicsShape.useAdjacentStart);
        Assert.IsTrue(physicsShape.useAdjacentEnd);
        Assert.AreEqual(new Vector2(-10f, -5f), physicsShape.adjacentStart);
        Assert.AreEqual(new Vector2(12f, 3f), physicsShape.adjacentEnd);
    }
}
```
