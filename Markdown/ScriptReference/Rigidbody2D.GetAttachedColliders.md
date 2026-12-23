---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.GetAttachedColliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.GetAttachedColliders.html"
source_sha256: 8af8a7e59b335ae3d2a77e30c56bedfe2165bf3d824c76929bfc8ddba7bbdc72
---

# [Rigidbody2D](Rigidbody2D.md).GetAttachedColliders

## Declaration

```csharp
public int GetAttachedColliders(out Collider2D[] results,
bool findTriggers = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| results | An array of [Collider2D](Collider2D.md) used to receive the results. |
| findTriggers | Whether [Collider2D](Collider2D.md) that are triggers should be returned or not. |

### Returns

**int**
Returns the number of [Collider2D](Collider2D.md) placed in the `results` array.

### Description

Returns all [Collider2D](Collider2D.md) that are attached to this [Rigidbody2D](Rigidbody2D.md).

Calculates all [Collider2D](Collider2D.md) that are attached to this [Rigidbody2D](Rigidbody2D.md) and returns them in the `results` array.  
  
When retrieving colliders, you should ensure that the provided array is large enough to contain all the colliders you are interested in. Typically the array would be reused therefore it would be a size to return a reasonable quantity of colliders. This function also means that no allocations occur which means no work is produced for the garbage collector.  
  
Additional resources: [Rigidbody2D.attachedColliderCount](Rigidbody2D-attachedColliderCount.md).

---

## Declaration

```csharp
public int GetAttachedColliders(List<Collider2D> results,
bool findTriggers = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| results | A list of [Collider2D](Collider2D.md) used to receive the results. |
| findTriggers | Whether [Collider2D](Collider2D.md) that are triggers should be returned or not. |

### Returns

**int**
Returns the number of [Collider2D](Collider2D.md) placed in the `results` list.

### Description

Returns all [Collider2D](Collider2D.md) that are attached to this [Rigidbody2D](Rigidbody2D.md).

Calculates all [Collider2D](Collider2D.md) that are attached to this [Rigidbody2D](Rigidbody2D.md) and returns them in the `results` list.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.attachedColliderCount](Rigidbody2D-attachedColliderCount.md).
