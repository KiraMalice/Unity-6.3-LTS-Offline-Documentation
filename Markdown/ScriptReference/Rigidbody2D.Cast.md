---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.Cast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.Cast.html"
source_sha256: 80c6f0cfe628776ea7ddca622c6c79e5a7eed259c24446e14228fe7914a7b213
---

# [Rigidbody2D](Rigidbody2D.md).Cast

## Declaration

```csharp
public int Cast(Vector2 direction,
List<RaycastHit2D> results,
float distance = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | Vector representing the direction to cast each [Collider2D](Collider2D.md) shape. |
| results | List to receive results. |
| distance | Maximum distance over which to cast the Collider(s). |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

All the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) are cast into the Scene starting at each Collider position ignoring the Colliders attached to the same [Rigidbody2D](Rigidbody2D.md).

This function will take all the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) and cast them into the Scene starting at the Collider position in the specified `direction` for an optional `distance` and return the results in the provided `results` list.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additionally, this will also detect other Collider(s) overlapping the collider start position. In this case the cast shape will be starting inside the Collider and may not intersect the Collider surface. This means that the collision normal cannot be calculated in which case the collision normal returned is set to the inverse of the `direction` vector being tested.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.

---

## Declaration

```csharp
public int Cast(Vector2 direction,
ContactFilter2D contactFilter,
List<RaycastHit2D> results,
float distance = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | Vector representing the direction to cast each [Collider2D](Collider2D.md) shape. |
| contactFilter | Filter results defined by the contact filter. |
| results | List to receive results. |
| distance | Maximum distance over which to cast the Collider(s). |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

All the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) are cast into the Scene starting at each Collider position ignoring the Colliders attached to the same [Rigidbody2D](Rigidbody2D.md).

This function will take all the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) and cast them into the Scene starting at the Collider position in the specified `direction` for an optional `distance` and return the results in the provided `results` list.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
The `contactFilter` parameter can filter the returned results by the options in [ContactFilter2D](ContactFilter2D.md).  
  
Additionally, this will also detect other Collider(s) overlapping the collider start position. In this case the cast shape will be starting inside the Collider and may not intersect the Collider surface. This means that the collision normal cannot be calculated in which case the collision normal returned is set to the inverse of the `direction` vector being tested.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.

---

## Declaration

```csharp
public int Cast(Vector2 direction,
RaycastHit2D[] results,
float distance = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | Vector representing the direction to cast each [Collider2D](Collider2D.md) shape. |
| results | Array to receive results. |
| distance | Maximum distance over which to cast the Collider(s). |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

All the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) are cast into the Scene starting at each Collider position ignoring the Colliders attached to the same [Rigidbody2D](Rigidbody2D.md).

This function will take all the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) and cast them into the Scene starting at the Collider position in the specified `direction` for an optional `distance` and return the results in the provided `results` array.  
  
The integer return value is the number of results written into the `results` array. The results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved when casts are performed frequently.  
  
Additionally, this will also detect other Collider(s) overlapping the collider start position. In this case the cast shape will be starting inside the Collider and may not intersect the Collider surface. This means that the collision normal cannot be calculated in which case the collision normal returned is set to the inverse of the `direction` vector being tested.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.

---

## Declaration

```csharp
public int Cast(Vector2 direction,
ContactFilter2D contactFilter,
RaycastHit2D[] results,
float distance = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | Vector representing the direction to cast each [Collider2D](Collider2D.md) shape. |
| contactFilter | Filter results defined by the contact filter. |
| results | Array to receive results. |
| distance | Maximum distance over which to cast the Collider(s). |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

All the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) are cast into the Scene starting at each Collider position ignoring the Colliders attached to the same [Rigidbody2D](Rigidbody2D.md).

This function will take all the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) and cast them into the Scene starting at the Collider position in the specified `direction` for an optional `distance` and return the results in the provided `results` array.  
  
The integer return value is the number of results written into the `results` array. The results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved when casts are performed frequently.  
  
The `contactFilter` parameter can filter the returned results by the options in [ContactFilter2D](ContactFilter2D.md).  
  
Additionally, this will also detect other Collider(s) overlapping the collider start position. In this case the cast shape will be starting inside the Collider and may not intersect the Collider surface. This means that the collision normal cannot be calculated in which case the collision normal returned is set to the inverse of the `direction` vector being tested.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.

---

## Declaration

```csharp
public int Cast(Vector2 position,
float angle,
Vector2 direction,
List<RaycastHit2D> results,
float distance = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to start casting the rigidbody from. |
| angle | The rotation of the rigidbody. |
| direction | Vector representing the direction to cast each [Collider2D](Collider2D.md) shape. |
| results | List to receive results. |
| distance | Maximum distance over which to cast the Collider(s). |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

The [Rigidbody2D](Rigidbody2D.md) is cast into the Scene starting at the specified position and rotation. All the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) are cast along with it ignoring the Colliders attached to the same [Rigidbody2D](Rigidbody2D.md).

This function, unlike [Rigidbody2D.Cast](Rigidbody2D.Cast.md) allows you to cast the [Rigidbody2D](Rigidbody2D.md) and all its attached [Collider2D](Collider2D.md) through the scene but also allows the starting `position` and `angle` of the [Rigidbody2D](Rigidbody2D.md) to be specified.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
**NOTE**: Additionally, this will also detect other Collider(s) overlapping the start position. In this case the cast shape will be starting inside another Collider and may not intersect the Collider surface. This means that the collision normal cannot be calculated in which case the collision normal returned is set to the inverse of the `direction` vector being tested.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.  
  
Additional resources: [Rigidbody2D.Cast](Rigidbody2D.Cast.md) and [ContactFilter2D](ContactFilter2D.md).

---

## Declaration

```csharp
public int Cast(Vector2 position,
float angle,
Vector2 direction,
ContactFilter2D contactFilter,
List<RaycastHit2D> results,
float distance = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to start casting the rigidbody from. |
| angle | The rotation of the rigidbody. |
| direction | Vector representing the direction to cast each [Collider2D](Collider2D.md) shape. |
| contactFilter | Filter results defined by the contact filter. |
| results | List to receive results. |
| distance | Maximum distance over which to cast the Collider(s). |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

The [Rigidbody2D](Rigidbody2D.md) is cast into the Scene starting at the specified position and rotation. All the [Collider2D](Collider2D.md) shapes attached to the [Rigidbody2D](Rigidbody2D.md) are cast along with it ignoring the Colliders attached to the same [Rigidbody2D](Rigidbody2D.md).

This function, unlike [Rigidbody2D.Cast](Rigidbody2D.Cast.md) allows you to cast the [Rigidbody2D](Rigidbody2D.md) and all its attached [Collider2D](Collider2D.md) through the scene but also allows the starting `position` and `angle` of the [Rigidbody2D](Rigidbody2D.md) to be specified.  
  
This function also uses the specified `contactFilter` therefore the specific [LayerMask](LayerMask.md) of each [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) is not used to detect contacts. If this isn't desired then the CastFrom overload without the [ContactFilter2D](ContactFilter2D.md) argument should be used.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.  
  
**NOTE**: Additionally, this will also detect other Collider(s) overlapping the start position. In this case the cast shape will be starting inside another Collider and may not intersect the Collider surface. This means that the collision normal cannot be calculated in which case the collision normal returned is set to the inverse of the `direction` vector being tested.  
  
Additional resources: [Rigidbody2D.Cast](Rigidbody2D.Cast.md) and [ContactFilter2D](ContactFilter2D.md).
