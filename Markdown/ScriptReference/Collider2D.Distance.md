---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.Distance.html"
source_sha256: dfe502c34c180fcb9e11271110d12593c834ebf96878959dec17b838f89d3a97
---

# [Collider2D](Collider2D.md).Distance

## Declaration

```csharp
public ColliderDistance2D Distance(Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | A collider used to calculate the minimum separation against this collider. |

### Returns

**ColliderDistance2D**
The minimum separation of `collider` and this collider.

### Description

Calculates the minimum separation of this collider against another collider.

A valid `collider` must be provided for the [ColliderDistance2D](ColliderDistance2D.md) to be valid. If there are any problems with `collider` or this [Collider2D](Collider2D.md) such as they are disabled or do not contain any collision shapes then the separation will be invalid as indicated by [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).  
  
Additional resources: [Physics2D.Distance](Physics2D.Distance.md) and [Rigidbody2D.Distance](Rigidbody2D.Distance.md).

---

## Declaration

```csharp
public ColliderDistance2D Distance(Vector2 thisPosition,
float thisAngle,
Collider2D collider,
Vector2 position,
float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| thisPosition | The position to use for this Collider. |
| thisAngle | The rotation to use for this Collider. |
| collider | A collider used to calculate the minimum separation against this Collider. |
| position | The position to use for the specified `collider`. |
| angle | The rotation to use for the specified `collider`. |

### Returns

**ColliderDistance2D**
The minimum separation of `collider` and this collider.

### Description

A valid `collider` must be provided for the [ColliderDistance2D](ColliderDistance2D.md) to be valid. If there are any problems with `collider` or this [Collider2D](Collider2D.md) such as they are disabled or do not contain any collision shapes then the separation will be invalid as indicated by [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).

A valid `collider` must be provided for the [ColliderDistance2D](ColliderDistance2D.md) to be valid. If there are any problems with `collider` or this [Collider2D](Collider2D.md) such as they are disabled or do not contain any collision shapes then the separation will be invalid as indicated by [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).  
  
**NOTE**: The positions and angles used here represent the position of the [Rigidbody2D](Rigidbody2D.md) the respective [Collider2D](Collider2D.md) is attached to. If the [Collider2D](Collider2D.md) is offset from the center of mass then the [Collider2D](Collider2D.md) will use the same offset. This can be confusing so it is recommened that only [Collider2D](Collider2D.md) that align with the center of mass are used. If not then you must take this into account. If the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md), this call cannot be used and will result in a warning.  
  
Additional resources: [Physics2D.Distance](Physics2D.Distance.md) and [Rigidbody2D.Distance](Rigidbody2D.Distance.md).
