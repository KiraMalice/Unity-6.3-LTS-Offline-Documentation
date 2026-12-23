---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.Overlap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.Overlap.html"
source_sha256: c63d1748e2a440ad99ac9d5f48279d6fa7e5d9b2f7bfd16515e7fd0851186dcc
---

# [Collider2D](Collider2D.md).Overlap

## Declaration

```csharp
public int Overlap(Vector2 position,
float angle,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to overlap the Collider at. |
| angle | The angle to overlap the Collider at. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Get a list of all Colliders that overlap this Collider.

The integer return value is the number of Colliders that overlap this Collider with the specific Colliders stored in the supplied list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
**NOTE**: The `position` and `angle` used here represent the position of the [Rigidbody2D](Rigidbody2D.md) the [Collider2D](Collider2D.md) is attached to. If the [Collider2D](Collider2D.md) is offset from the center of mass then the [Collider2D](Collider2D.md) will be overlapped at the same offset. This can be confusing so it is recommened that only [Collider2D](Collider2D.md) that align with the center of mass are used. If not then you must take this into account. If the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md), this call cannot be used and will result in a warning.  
  
Additional resources: [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).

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
| position | The position to overlap the Collider at. |
| angle | The angle to overlap the Collider at. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Get a list of all Colliders that overlap this Collider.

The integer return value is the number of Colliders that overlap this Collider with the specific Colliders stored in the supplied list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
**NOTE**: The `position` and `angle` used here represent the position of the [Rigidbody2D](Rigidbody2D.md) the [Collider2D](Collider2D.md) is attached to. If the [Collider2D](Collider2D.md) is offset from the center of mass then the [Collider2D](Collider2D.md) will be overlapped at the same offset. This can be confusing so it is recommened that only [Collider2D](Collider2D.md) that align with the center of mass are used. If not then you must take this into account. If the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md), this call cannot be used and will result in a warning.  
  
Additional resources: [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).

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

Get a list of all Colliders that overlap this Collider.

The integer return value is the number of Colliders that overlap this Collider with the specific Colliders stored in the supplied list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).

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

Get a list of all Colliders that overlap this Collider.

The integer return value is the number of Colliders that overlap this Collider with the specific Colliders stored in the supplied list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).

---

## Declaration

```csharp
public int Overlap(ContactFilter2D contactFilter,
Collider2D[] results);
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

Get a list of all colliders that overlap this collider.

The integer return value is the number of colliders that overlap this Collider and which could be stored in the supplied array given its length. The results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).
