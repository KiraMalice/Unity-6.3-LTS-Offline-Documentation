---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D-vertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D-vertexCount.html"
source_sha256: f23721eff9cb882d06b9df1527e62cd1ccda5ff0a5e7e168fe6df32bbbcbe97d
---

# [PhysicsShape2D](PhysicsShape2D.md).vertexCount

## Declaration

```csharp
public int vertexCount;
```

### Description

The total number of vertices used to represent the [shape type](PhysicsShape2D-shapeType.md).

See [PhysicsShapeType2D](PhysicsShapeType2D.md) for details on how each type uses different quantities of vertices to represent itself.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create a shape group.
        var shapeGroup = new PhysicsShapeGroup2D();

        // Add a Circle to the shape group.
        var circleShapeIndex = shapeGroup.AddCircle
            (
                center: new Vector2(-2f, 3f),
                radius: 1f
            );

        // Add a Capsule to the shape group.
        var capsuleShapeIndex = shapeGroup.AddCapsule
            (
                vertex0: Vector2.down,
                vertex1: Vector2.up,
                radius: 0.5f
            );

        // Fetch the shapes.
        var circleShape = shapeGroup.GetShape(circleShapeIndex);
        var capsuleShape = shapeGroup.GetShape(capsuleShapeIndex);

        // Validate the shape vertex count.
        Assert.AreEqual(1, circleShape.vertexCount);
        Assert.AreEqual(2, capsuleShape.vertexCount);
    }
}
```
