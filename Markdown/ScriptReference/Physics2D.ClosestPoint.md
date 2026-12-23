---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.ClosestPoint.html"
source_sha256: ee6f34b43780fdbb0ce84a631ac8141a0de0c8c3770c7fb70123301068eec994
---

# [Physics2D](Physics2D.md).ClosestPoint

## Declaration

```csharp
public static Vector2 ClosestPoint(Vector2 position,
Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position from which to find the closest point on the specified `Collider`. |
| Collider | The Collider on which to find the closest specified `position`. |

### Returns

**Vector2**
A point on the perimeter of the `Collider` that is closest to the specified `position`.

### Description

Returns a point on the perimeter of the `Collider` that is closest to the specified `position`.

This function provides the ability to calculate the closest point of a specified `position` to the perimeter of any [Collider2D](Collider2D.md) type.  
  
 In the case where the `position` is inside the `Collider` or the `Collider` is disabled, then the input `position` is returned instead.

---

## Declaration

```csharp
public static Vector2 ClosestPoint(Vector2 position,
Rigidbody2D rigidbody);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position from which to find the closest point on the specified `rigidbody`. |
| rigidbody | The Rigidbody on which to find the closest specified `position`. |

### Returns

**Vector2**
A point on the perimeter of a Collider attached to the `rigidbody` that is closest to the specified `position`.

### Description

Returns a point on the perimeter of all enabled Colliders attached to the `rigidbody` that is closest to the specified `position`.

This function provides the ability to calculate the closest point of a specified `position` to the perimeter of any enabled [Collider2D](Collider2D.md) type attached to the specified [Rigidbody2D](Rigidbody2D.md).  
  
 In the case where the `position` is inside any of the enabled [Collider2D](Collider2D.md) attached to the `rigidbody`, the input `position` is returned instead.
