---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.OverlapCollider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.OverlapCollider.html"
source_sha256: ce74fdb3413ddba71574766e501449f18405ddeef78dcee7b441d50ed681cc41
---

# [Physics2D](Physics2D.md).OverlapCollider

## Declaration

```csharp
public static int OverlapCollider(Collider2D collider,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The Collider that defines the area used to query for other Collider overlaps. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Gets a list of all Colliders that overlap the given `Collider`.

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).

---

## Declaration

```csharp
public static int OverlapCollider(Collider2D collider,
ContactFilter2D contactFilter,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The Collider that defines the area used to query for other Collider overlaps. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Gets a list of all Colliders that overlap the given `Collider`.

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).

---

## Declaration

```csharp
public static int OverlapCollider(Collider2D collider,
ContactFilter2D contactFilter,
Collider2D[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The Collider that defines the area used to query for other Collider overlaps. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

Gets a list of all Colliders that overlap the given `Collider`.

The integer return value is the number of Colliders that overlap the `Collider` and which could be stored in the supplied array given its length. The results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved when the check is performed frequently.  
  
Additional resources: [Collider2D.Overlap](Collider2D.Overlap.md) and [Rigidbody2D.Overlap](Rigidbody2D.Overlap.md).
