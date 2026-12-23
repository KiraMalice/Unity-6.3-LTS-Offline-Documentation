---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D.GetShapeVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D.GetShapeVertices.html"
source_sha256: aeecd3659f4d4ad275d839939926dc5a7191d0216319659b64668a38226d2da5
---

# [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).GetShapeVertices

## Declaration

```csharp
public void GetShapeVertices(int shapeIndex,
List<Vector2> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The index of the shape stored in the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). The shape index is zero-based with the shape group having a quantity of shapes specified by [shapeCount](PhysicsShapeGroup2D-shapeCount.md). |
| vertices | A list that will be populated with a copy of all the shape vertices in the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). |

### Description

Gets a copy of the shape vertices in the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).

**NOTE**: Because this is a copy, changing the specified shape `vertices` list afterwards will not change the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create a shape group.
        var shapeGroup = new PhysicsShapeGroup2D();

        // Add a Capsule to the shape group.
        var shapeIndex = shapeGroup.AddCapsule
            (
                vertex0: Vector2.down,
                vertex1: Vector2.up,
                radius: 0.5f
            );


        // Fetch the shape vertices from the shape group.
        var vertices = new List<Vector2>();
        shapeGroup.GetShapeVertices(shapeIndex, vertices);

        // validate the Capsule vertices (2).
        Assert.AreEqual(Vector2.down, vertices[0]);
        Assert.AreEqual(Vector2.up, vertices[1]);
    }
}
```
