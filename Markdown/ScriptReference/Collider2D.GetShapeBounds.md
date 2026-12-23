---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.GetShapeBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.GetShapeBounds.html"
source_sha256: 8663d8ba1ca81aa6750a30e63274d644c8c21367e73d73a166c85120b78ecc7c
---

# [Collider2D](Collider2D.md).GetShapeBounds

## Declaration

```csharp
public Bounds GetShapeBounds(List<Bounds> bounds,
bool useRadii,
bool useWorldSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bounds | The list used to store the returned [Bounds](Bounds.md). |
| useRadii | Whether the radius of each [PhysicsShape2D](PhysicsShape2D.md) should be used to calculate the [Bounds](Bounds.md) or not. |
| useWorldSpace | Whether to transform all the returned [Bounds](Bounds.md) to world space or leave them in their default local space. |

### Returns

**Bounds**
Returns the combined [Bounds](Bounds.md) of the retrieved list.

### Description

Retrieves a list of [Bounds](Bounds.md) for all [PhysicsShape2D](PhysicsShape2D.md) created by this [Collider2D](Collider2D.md), and returns the combined [Bounds](Bounds.md) of the retrieved list.

Additional resources: [Bounds](Bounds.md), [Collider2D.GetShapes](Collider2D.GetShapes.md) and [Collider2D.GetShapeHash](Collider2D.GetShapeHash.md).
