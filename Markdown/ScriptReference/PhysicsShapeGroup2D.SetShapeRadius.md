---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.SetShapeRadius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.SetShapeRadius.html"
source_sha256: e43930e5ebc2284e08b6c06700cd4eaa227cbee957320581586414d67e5a4b8b
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).SetShapeRadius

## Declaration

```csharp
public void SetShapeRadius(int shapeIndex,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The index of the shape stored in the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). The shape index is zero-based with the shape group having a quantity of shapes specified by [shapeCount](PhysicsShapeGroup2D-shapeCount.md). |
| radius | The value to set the shape radius to. |

### Description

Sets the radius of a shape.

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
        var shapeIndex = shapeGroup.AddCircle
            (
                center: Vector2.zero,
                radius: 0.5f
            );

        // Fetch the Circle shape and validate the radius.
        var physicsShape = shapeGroup.GetShape(shapeIndex);
        Assert.AreApproximatelyEqual(0.5f, physicsShape.radius);

        // Update the Circle radius.
        shapeGroup.SetShapeRadius(shapeIndex, 2f);

        // Fetch the Circle shape and validate the radius.
        physicsShape = shapeGroup.GetShape(shapeIndex);
        Assert.AreApproximatelyEqual(2f, physicsShape.radius);
    }
}
```
