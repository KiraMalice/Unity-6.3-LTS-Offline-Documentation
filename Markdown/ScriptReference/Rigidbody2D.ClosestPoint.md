---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.ClosestPoint.html"
source_sha256: 249baad29c7d2896f60117d385263483d1a805ae00998d5611940eb634f9fe0e
---

# [Rigidbody2D](Rigidbody2D.md).ClosestPoint

## Declaration

```csharp
public Vector2 ClosestPoint(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position from which to find the closest point on this Rigidbody. |

### Returns

**Vector2**
A point on the perimeter of a Collider attached to this rigidbody that is closest to the specified `position`.

### Description

Returns a point on the perimeter of all enabled Colliders attached to this Rigidbody that is closest to the specified `position`.

This function provides the ability to calculate the closest point of a specified `position` to the perimeter of any enabled [Collider2D](Collider2D.md) type attached to this Rigidbody.  
  
 In the case where the `position` is inside any of the enabled [Collider2D](Collider2D.md) attached to this Rigidbody, the input `position` is returned instead.
