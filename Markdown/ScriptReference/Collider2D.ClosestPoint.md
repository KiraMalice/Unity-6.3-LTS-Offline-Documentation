---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.ClosestPoint.html"
source_sha256: bd65b858f2de45e7c433f1454aca879d9b1ef79c74ed74175f2d50b200ef1ff7
---

# [Collider2D](Collider2D.md).ClosestPoint

## Declaration

```csharp
public Vector2 ClosestPoint(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position from which to find the closest point on this Collider. |

### Returns

**Vector2**
A point on the perimeter of this Collider that is closest to the specified `position`.

### Description

Returns a point on the perimeter of this Collider that is closest to the specified `position`.

This function provides the ability to calculate the closest point of a specified `position` to the perimeter of any [Collider2D](Collider2D.md) type.  
  
 In the case where the `position` is inside this Collider or this Collider is disabled, then the input `position` is returned instead.  
  
 Additional resources: [Rigidbody2D.ClosestPoint](Rigidbody2D.ClosestPoint.md) & [Physics2D.ClosestPoint](Physics2D.ClosestPoint.md).
