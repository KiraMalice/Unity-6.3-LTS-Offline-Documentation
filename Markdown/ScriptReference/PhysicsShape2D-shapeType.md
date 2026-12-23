---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D-shapeType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D-shapeType.html"
source_sha256: 8d93dceffd62be75fa58b77dff866952c7e6ee803e0aa765cbc48147769b2393
---

# [PhysicsShape2D](PhysicsShape2D.md).shapeType

## Declaration

```csharp
public PhysicsShapeType2D shapeType;
```

### Description

The shape type determines how the vertices and radius are used by this [PhysicsShape2D](PhysicsShape2D.md).

Refer to the [PhysicsShapeType2D](PhysicsShapeType2D.md) documentation for more information about the different shape types.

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

        // Validate the shape types.
        Assert.AreEqual(PhysicsShapeType2D.Circle, circleShape.shapeType);
        Assert.AreEqual(PhysicsShapeType2D.Capsule, capsuleShape.shapeType);
    }
}
```
