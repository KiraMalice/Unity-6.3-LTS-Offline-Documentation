---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.Distance.html"
source_sha256: 8feb4fa41348a1d96f681770f1c633d97260ccba8f10333c8f184da09056ae28
---

# [Physics2D](Physics2D.md).Distance

## Declaration

```csharp
public static ColliderDistance2D Distance(Collider2D colliderA,
Collider2D colliderB);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colliderA | A Collider used to calculate the minimum distance against `colliderB`. |
| colliderB | A Collider used to calculate the minimum distance against `colliderA`. |

### Returns

**ColliderDistance2D**
The minimum distance between `colliderA` and `colliderB`.

### Description

Calculates the minimum distance between two Colliders.

A valid `colliderA` and `colliderB` must be provided for the returned [ColliderDistance2D](ColliderDistance2D.md) to be valid i.e. both `colliderA` or `colliderB` should not be NULL, should not be disabled and must contain collision shapes. You can check if the returned value is valid by checking [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).  
  
Additional resources: [Collider2D.Distance](Collider2D.Distance.md) and [Rigidbody2D.Distance](Rigidbody2D.Distance.md).

---

## Declaration

```csharp
public static ColliderDistance2D Distance(Collider2D colliderA,
Vector2 positionA,
float angleA,
Collider2D colliderB,
Vector2 positionB,
float angleB);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colliderA | A Collider used to calculate the minimum distance against `colliderB`. |
| positionA | The position to use for `colliderA`. |
| angleA | The rotation to use for `colliderA`. |
| colliderB | A Collider used to calculate the minimum distance against `colliderA`. |
| positionB | The position to use for `colliderB`. |
| angleB | The rotation to use for `colliderB`. |

### Returns

**ColliderDistance2D**
The minimum distance between `colliderA` and `colliderB`.

### Description

Calculates the minimum distance between two Colliders.

A valid `colliderA` and `colliderB` must be provided for the returned [ColliderDistance2D](ColliderDistance2D.md) to be valid i.e. both `colliderA` or `colliderB` should not be NULL, should not be disabled and must contain collision shapes. You can check if the returned value is valid by checking [ColliderDistance2D.isValid](ColliderDistance2D-isValid.md).  
  
**NOTE**: The positions and angles used here represent the position of the [Rigidbody2D](Rigidbody2D.md) the respective [Collider2D](Collider2D.md) is attached to. If the [Collider2D](Collider2D.md) is offset from the center of mass then the [Collider2D](Collider2D.md) will use the same offset. This can be confusing so it is recommened that only [Collider2D](Collider2D.md) that align with the center of mass are used. If not then you must take this into account. If the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md), this call cannot be used and will result in a warning.  
  
Additional resources: [Collider2D.Distance](Collider2D.Distance.md) and [Rigidbody2D.Distance](Rigidbody2D.Distance.md).
