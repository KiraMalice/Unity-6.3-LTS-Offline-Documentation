---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomCollider2D-customVertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomCollider2D-customVertexCount.html"
source_sha256: 2f98468d4e27046f250a69a5070d431149f6b5418de8f0fd10ce898f6b28db1f
---

# [CustomCollider2D](CustomCollider2D.md).customVertexCount

## Declaration

```csharp
public int customVertexCount;
```

### Description

The total number of [vertices](Vector2.md) used by the Collider. (Read Only)

All the Collider shapes with a total shape count of [customShapeCount](CustomCollider2D-customShapeCount.md) use all the vertices represented here.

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

        // Validate the custom shape vertices.
        Assert.AreApproximatelyEqual(shapeGroup.vertexCount, customCollider.customVertexCount);
    }
}
```
