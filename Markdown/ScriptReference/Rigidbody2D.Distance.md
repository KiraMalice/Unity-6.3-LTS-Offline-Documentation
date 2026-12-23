---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.Distance.html"
source_sha256: cd36d70c610688256f1b462886678da6b37b1b6fb9462eb4eee367277dd9b7d3
---

# [Rigidbody2D](Rigidbody2D.md).Distance

## Declaration

```csharp
public ColliderDistance2D Distance(Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | A collider used to calculate the minimum distance against all colliders attached to this [Rigidbody2D](Rigidbody2D.md). |

### Returns

**ColliderDistance2D**
The minimum distance of `collider` against all colliders attached to this [Rigidbody2D](Rigidbody2D.md).

### Description

Calculates the minimum distance of this `collider` against all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md).

The provided `collider` will be check against all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) and the minimum distance from all attached [Collider2D](Collider2D.md) will be returned.  
  
The provided `collider` and at least one [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) must be valid for the returned [ColliderDistance2D](ColliderDistance2D.md) to be valid i.e. the [Collider2D](Collider2D.md) should not be disabled and must contain collision shapes and the provided `collider` must not be NULL. You can check if the returned value is valid by checking [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).  
  
Additional resources: [Physics2D.Distance](Physics2D.Distance.md) and [Collider2D.Distance](Collider2D.Distance.md).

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
| thisPosition | The position to use for this Rigidbody. |
| thisAngle | The rotation to use for this Rigidbody. |
| collider | A collider used to calculate the minimum separation against this Rigidbody. |
| position | The position to use for the specified `collider`. |
| angle | The rotation to use for the specified `collider`. |

### Returns

**ColliderDistance2D**
The minimum distance of `collider` against all colliders attached to this [Rigidbody2D](Rigidbody2D.md).

### Description

Calculates the minimum distance of this `collider` against all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md).

The provided `collider` will be check against all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) and the minimum distance from all attached [Collider2D](Collider2D.md) will be returned.  
  
The provided `collider` and at least one [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) must be valid for the returned [ColliderDistance2D](ColliderDistance2D.md) to be valid i.e. the [Collider2D](Collider2D.md) should not be disabled and must contain collision shapes and the provided `collider` must not be NULL. You can check if the returned value is valid by checking [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).  
  
**NOTE**: The positions and angles used here represent the position of the [Rigidbody2D](Rigidbody2D.md) the respective [Collider2D](Collider2D.md) is attached to. If the [Collider2D](Collider2D.md) is offset from the center of mass then the [Collider2D](Collider2D.md) will use the same offset. This can be confusing so it is recommened that only [Collider2D](Collider2D.md) that align with the center of mass are used. If not then you must take this into account. If the specified `collider` is not attached to a [Rigidbody2D](Rigidbody2D.md), this call cannot be used and will result in a warning.  
  
Additional resources: [Physics2D.Distance](Physics2D.Distance.md) and [Collider2D.Distance](Collider2D.Distance.md).
