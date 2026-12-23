---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.Overlap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.Overlap.html"
source_sha256: f4bdc6340655a0952c5ce28180d6217edae0af51fb5817f56d3db2fb1d84f6e4
---

# [Rigidbody2D](Rigidbody2D.md).Overlap

## Declaration

```csharp
public int Overlap(Vector2 position,
float angle,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to overlap the Rigidbody at. |
| angle | The angle to overlap the Rigidbody at. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Get a list of all Colliders that overlap all Colliders attached to this [Rigidbody2D](Rigidbody2D.md).

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Physics2D.OverlapCollider](Physics2D.OverlapCollider.md), [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.GetAttachedColliders](Rigidbody2D.GetAttachedColliders.md).

---

## Declaration

```csharp
public int Overlap(Vector2 position,
float angle,
ContactFilter2D contactFilter,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to overlapping the Rigidbody at. |
| angle | The angle to overlap the Rigidbody at. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Get a list of all Colliders that overlap all Colliders attached to this [Rigidbody2D](Rigidbody2D.md).

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Physics2D.OverlapCollider](Physics2D.OverlapCollider.md), [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.GetAttachedColliders](Rigidbody2D.GetAttachedColliders.md).

---

## Declaration

```csharp
public int Overlap(List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Get a list of all Colliders that overlap all Colliders attached to this [Rigidbody2D](Rigidbody2D.md).

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Physics2D.OverlapCollider](Physics2D.OverlapCollider.md), [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.GetAttachedColliders](Rigidbody2D.GetAttachedColliders.md).

---

## Declaration

```csharp
public int Overlap(ContactFilter2D contactFilter,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Get a list of all Colliders that overlap all Colliders attached to this [Rigidbody2D](Rigidbody2D.md) filtered by the `contactFilter`.

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Physics2D.OverlapCollider](Physics2D.OverlapCollider.md), [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.GetAttachedColliders](Rigidbody2D.GetAttachedColliders.md).

---

## Declaration

```csharp
public int Overlap(ContactFilter2D contactFilter,
out Collider2D[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

Get a list of all Colliders that overlap all Colliders attached to this [Rigidbody2D](Rigidbody2D.md) filtered by the `contactFilter`.

The integer return value is the number of Colliders that overlap the `collider` and which could be stored in the supplied array given its length. The results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved when the check is performed frequently.  
  
Additional resources: [Physics2D.OverlapCollider](Physics2D.OverlapCollider.md), [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.GetAttachedColliders](Rigidbody2D.GetAttachedColliders.md).
