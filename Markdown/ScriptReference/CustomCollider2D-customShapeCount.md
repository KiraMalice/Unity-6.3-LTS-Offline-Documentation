---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomCollider2D-customShapeCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomCollider2D-customShapeCount.html"
source_sha256: 3a0e3af54c06e61f597d7bf1795c7de6142abcf8587c34772f51b50ce89724f1
---

# [CustomCollider2D](CustomCollider2D.md).customShapeCount

## Declaration

```csharp
public int customShapeCount;
```

### Description

The total number of custom [PhysicsShape2D](PhysicsShape2D.md) assigned to the Collider. (Read Only)

All the shapes represented here contain a total vertex count of [customVertexCount](CustomCollider2D-customVertexCount.md).  
  
**NOTE**: This property should not be confused with [Collider2D.shapeCount](Collider2D-shapeCount.md) which is a count of active shapes on the [Collider2D](Collider2D.md). The [CustomCollider2D](CustomCollider2D.md) has this property too. If a [Collider2D](Collider2D.md) is disabled, inactive or in [error](Collider2D-errorState.md) then the [Collider2D.shapeCount](Collider2D-shapeCount.md) will be zero whereas the [customShapeCount](CustomCollider2D-customShapeCount.md) will always be a count of assigned custom [PhysicsShape2D](PhysicsShape2D.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Fetch the custom collider.
        var customCollider = GetComponent<CustomCollider2D>();

        // Create a shape group.
        var shapeGroup = new PhysicsShapeGroup2D();

        // Add a Circle to the shape group.
        shapeGroup.AddCircle
            (
                center: new Vector2(-1f, 0f),
                radius: 0.5f
            );

        // Add a box to the shape group.
        shapeGroup.AddBox
            (
                center: new Vector2(1f, 0f),
                size: new Vector2(1f, 1f)
            );

        // Assign our shapes.
        customCollider.SetCustomShapes(shapeGroup);

        // Validate the custom shape count.
        Assert.AreApproximatelyEqual(shapeGroup.shapeCount, customCollider.customShapeCount);
    }
}
```
