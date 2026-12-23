---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D.GetContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D.GetContacts.html"
source_sha256: dcb56b1b2d594080b41b73ef9d98d9f9f3b7fe6073ed40e2a9c5aa14507d5c2a
---

# [Collision2D](Collision2D.md).GetContacts

## Declaration

```csharp
public int GetContacts(ContactPoint2D[] contacts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contacts | An array of [ContactPoint2D](ContactPoint2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `contacts` array.

### Description

Retrieves all contact points for contacts between [collider](Collision2D-collider.md) and [otherCollider](Collision2D-otherCollider.md).

When retrieving contacts, you should ensure that the provided array is large enough to contain all the contacts you are interested in. The array is usually reused, so it should be large enough to return a reasonable quantity of contacts. This function also means that no allocations occur, which means no work is produced for the garbage collector.  
  
You can check how many contacts are available using [contactCount](Collision2D-contactCount.md).  
  
Additional resources: [Physics2D.GetContacts](Physics2D.GetContacts.md), [Collider2D.GetContacts](Collider2D.GetContacts.md) and [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(List<ContactPoint2D> contacts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contacts | A list of [ContactPoint2D](ContactPoint2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `contacts` list.

### Description

Retrieves all contact points for contacts between [collider](Collision2D-collider.md) and [otherCollider](Collision2D-otherCollider.md).

When retrieving contacts, try to make the provided list large enough to contain all the contacts you need. If the list is not large enough, Unity will automatically increase its size so that it can contain all the contacts. The list is usually reused, so it should be large enough to return a reasonable quantity of contacts. If the list does not have to be increased in size then this function will not allocate any memory, which means no work is produced for the garbage collector.  
  
You can check how many contacts are available using [contactCount](Collision2D-contactCount.md).  
  
Additional resources: [Physics2D.GetContacts](Physics2D.GetContacts.md), [Collider2D.GetContacts](Collider2D.GetContacts.md) and [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md).
