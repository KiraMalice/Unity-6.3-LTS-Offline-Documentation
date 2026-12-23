---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision.GetContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision.GetContacts.html"
source_sha256: 64e769f3c253e0539eb5d88979896f32ae66e4571157aa2b95ba693b5a9e16ab
---

# [Collision](Collision.md).GetContacts

## Declaration

```csharp
public int GetContacts(ContactPoint[] contacts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contacts | An array of [ContactPoint](ContactPoint.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `contacts` array.

### Description

Retrieves all contact points for this collision.

When retrieving contacts, you should ensure that the provided array is large enough to contain all the contacts you are interested in. The array is usually reused, so it should be large enough to return a reasonable quantity of contacts. This function also means that no allocations occur, which means no work is produced for the garbage collector.  
  
You can check how many contacts are available using [contactCount](Collision-contactCount.md).  
  
Additional resources: [contactCount](Collision-contactCount.md).

---

## Declaration

```csharp
public int GetContacts(List<ContactPoint> contacts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contacts | A list of [ContactPoint](ContactPoint.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `contacts` list.

### Description

Retrieves all contact points for this collision.

When retrieving contacts, try to make the provided list large enough to contain all the contacts you need. If the list is not large enough, Unity will automatically increase its size so that it can contain all the contacts. The list is usually reused, so it should be large enough to return a reasonable quantity of contacts. If the list does not have to be increased in size then this function will not allocate any memory, which means no work is produced for the garbage collector.  
  
You can check how many contacts are available using [contactCount](Collision-contactCount.md).  
  
Additional resources: [contactCount](Collision-contactCount.md).
