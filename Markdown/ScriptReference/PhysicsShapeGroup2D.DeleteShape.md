---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.DeleteShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.DeleteShape.html"
source_sha256: e884428af28660fa82449b028d8610f183723c7ed9eb7608b576d52b8edb07e5
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).DeleteShape

## Declaration

```csharp
public void DeleteShape(int shapeIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The index of the shape stored the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). |

### Description

When destroying a shape at the specified `shapeIndex`, all other shapes that exist above the specified `shapeIndex` will have their shape indices updated appropriately.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create a shape group.
        var shapeGroup = new PhysicsShapeGroup2D();

        // Add two Circles to the shape group.
        shapeGroup.AddCircle
            (
                center: Vector2.left,
                radius: 1f
            );
        var shapeIndex = shapeGroup.AddCircle
            (
                center: Vector2.right,
                radius: 1f
            );

        // Add a Box to the shape group.
        shapeGroup.AddBox
            (
                center: new Vector2(3f, 2f),
                size: new Vector2(1f, 1f)
            );

        // Validate the contents.
        Assert.AreEqual(1 + 1 + 1, shapeGroup.shapeCount);
        Assert.AreEqual(1 + 1 + 4, shapeGroup.vertexCount);
        Assert.AreEqual(PhysicsShapeType2D.Circle, shapeGroup.GetShape(0).shapeType);
        Assert.AreEqual(PhysicsShapeType2D.Circle, shapeGroup.GetShape(1).shapeType);
        Assert.AreEqual(PhysicsShapeType2D.Polygon, shapeGroup.GetShape(2).shapeType);

        // Delete the second Circle shape.
        shapeGroup.DeleteShape(shapeIndex);

        // Validate the contents.
        Assert.AreEqual(1 + 1, shapeGroup.shapeCount);
        Assert.AreEqual(1 + 4, shapeGroup.vertexCount);
        Assert.AreEqual(PhysicsShapeType2D.Circle, shapeGroup.GetShape(0).shapeType);
        Assert.AreEqual(PhysicsShapeType2D.Polygon, shapeGroup.GetShape(1).shapeType);
    }
}
```
