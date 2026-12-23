---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D-vertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D-vertexCount.html"
source_sha256: 14bab9e3895eaf6ad076fcec1f7e3a077b884e1e2dfc352ac34dd023ebee7e91
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).vertexCount

## Declaration

```csharp
public int vertexCount;
```

### Description

The total number of vertices in the shape group used to represent all [PhysicsShape2D](PhysicsShape2D.md) within it. (Read Only)

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    private const int ShapeCount = 10;

    void Start()
    {
        // Create a shape group.
        // NOTE: We can hint to the shape group the capacity for shapes so that it's quicker when adding them.
        var shapeGroup = new PhysicsShapeGroup2D(shapeCapacity: ShapeCount);

        // Add Boxes to the shape group.
        for (var n = 0; n < ShapeCount; ++n)
        {
            shapeGroup.AddBox
                (
                    center: new Vector2(n, 0f),
                    size: new Vector2(0.25f, 0.25f)
                );
        }

        // Validate that we created the specified number of shapes.
        Assert.AreEqual(ShapeCount, shapeGroup.shapeCount);

        // Validate that we created the correct number of vertices.
        // NOTE: Each Box has 4 vertices so we multiply this constant by the number of shapes.
        Assert.AreEqual(ShapeCount * 4, shapeGroup.vertexCount);

        // Validate each shape.
        for (var n = 0; n < ShapeCount; ++n)
        {
            // Fetch the actual shape created.
            var physicsShape = shapeGroup.GetShape(n);

            // Validate the shape.
            Assert.AreEqual(PhysicsShapeType2D.Polygon, physicsShape.shapeType);
            Assert.AreEqual(4, physicsShape.vertexCount);
        }
    }
}
```
