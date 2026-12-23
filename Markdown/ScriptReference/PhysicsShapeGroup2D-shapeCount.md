---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D-shapeCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D-shapeCount.html"
source_sha256: 9c628add030cdeb8f0e8b09e6564a93713d7ee8dcbc4f0252caa71af19327bcb
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).shapeCount

## Declaration

```csharp
public int shapeCount;
```

### Description

The total number of [PhysicsShape2D](PhysicsShape2D.md) in the shape group. (Read Only)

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
