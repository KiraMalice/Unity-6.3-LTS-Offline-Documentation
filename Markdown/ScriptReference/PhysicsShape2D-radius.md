---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShape2D-radius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShape2D-radius.html"
source_sha256: 52eeaaca1c0b3c792cc6961bc0f6f8f6d94e75809e747c99f3e3920f9bb23dea
---

# [PhysicsShape2D](PhysicsShape2D.md).radius

## Declaration

```csharp
public float radius;
```

### Description

The radius of the shape.

All [PhysicsShapeType2D](PhysicsShapeType2D.md) use this radius with the exception of the [Polygon](PhysicsShapeType2D.Polygon.md) type. Refer to the individual shape types for details on how the radius is used for the respective shape.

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

        // Validate the shape radius.
        Assert.AreApproximatelyEqual(1f, circleShape.radius);
        Assert.AreApproximatelyEqual(0.5f, capsuleShape.radius);
    }
}
```
