---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.GetShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.GetShape.html"
source_sha256: e78e027cbcd7133e8837539fe0069fa8afb8dfdf72e298eeb0a70b5734d43795
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).GetShape

## Declaration

```csharp
public PhysicsShape2D GetShape(int shapeIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The index of the shape stored the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). The shape index is zero-based with the shape group having a quantity of shapes specified by [shapeCount](PhysicsShapeGroup2D-shapeCount.md). |

### Returns

**PhysicsShape2D**
Returns the shape stored at the specified `shapeIndex`.

### Description

Gets the [PhysicsShape2D](PhysicsShape2D.md) stored at the specified `shapeIndex`.

**NOTE**: Because the [PhysicsShape2D](PhysicsShape2D.md) is a struct, this is a copy of the shape therefore changing the shape afterwards will not change the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).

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

        // Validate the contents.
        Assert.AreEqual(PhysicsShapeType2D.Circle, shapeGroup.GetShape(circleShapeIndex).shapeType);
        Assert.AreEqual(PhysicsShapeType2D.Capsule, shapeGroup.GetShape(capsuleShapeIndex).shapeType);
    }
}
```
