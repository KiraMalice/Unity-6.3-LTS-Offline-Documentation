---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.GetContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.GetContacts.html"
source_sha256: 6918a3da473b52af3eaf334f7b2cf0a76ea473216acef31d3e5290e2fa02caca
---

# [Collider2D](Collider2D.md).GetContacts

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

Retrieves all contact points for this Collider.

Contacts involving a [Collider2D](Collider2D.md) set to be a trigger will never be returned here because trigger Colliders do not have contact points.  
  
You should pass an array that is large enough to contain all the contacts you want returned. This array would typically be reused so it should be of a size that can return a reasonable quantity of contacts. No allocations occur in this function which means no work is produced for the garbage collector.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(Collider2D[] colliders);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colliders | An array of [Collider2D](Collider2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `colliders` array.

### Description

Retrieves all colliders in contact with this Collider.

You should pass an array that is large enough to contain all the contacts you want returned. This array would typically be reused so it should be of a size that can return a reasonable quantity of contacts. No allocations occur in this function which means no work is produced for the garbage collector.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(ContactFilter2D contactFilter,
ContactPoint2D[] contacts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |
| contacts | An array of [ContactPoint2D](ContactPoint2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `contacts` array.

### Description

Retrieves all contact points for this Collider, with the results filtered by the `contactFilter`.

Contacts involving a [Collider2D](Collider2D.md) set to be a trigger will never be returned here because trigger Colliders do not have contact points. This is true even if the `contactFilter` has its [ContactFilter2D.useTriggers](ContactFilter2D-useTriggers.md) set to true.  
  
You should pass an array that is large enough to contain all the contacts you want returned. This array would typically be reused so it should be of a size that can return a reasonable quantity of contacts. No allocations occur in this function which means no work is produced for the garbage collector.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(ContactFilter2D contactFilter,
Collider2D[] colliders);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |
| colliders | An array of [Collider2D](Collider2D.md) used to receive the results. |

### Returns

**int**
Returns the number of colliders placed in the `colliders` array.

### Description

Retrieves all colliders in contact with this Collider, with the results filtered by the `contactFilter`.

You should pass an array that is large enough to contain all the contacts you want returned. This array would typically be reused so it should be of a size that can return a reasonable quantity of contacts. No allocations occur in this function which means no work is produced for the garbage collector.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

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

Retrieves all contact points for this Collider.

Contacts involving a [Collider2D](Collider2D.md) set to be a trigger will never be returned here because trigger Colliders do not have contact points.  
  
The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(List<Collider2D> colliders);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colliders | A list of [Collider2D](Collider2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `colliders` list.

### Description

Retrieves all colliders in contact with this Collider.

The results list will be resized if it doesn't contain enough elements to report all the results.This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(ContactFilter2D contactFilter,
List<ContactPoint2D> contacts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |
| contacts | A list of [ContactPoint2D](ContactPoint2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `contacts` list.

### Description

Retrieves all contact points for this Collider, with the results filtered by the `contactFilter`.

Contacts involving a [Collider2D](Collider2D.md) set to be a trigger will never be returned here because trigger Colliders do not have contact points.  
  
The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).

---

## Declaration

```csharp
public int GetContacts(ContactFilter2D contactFilter,
List<Collider2D> colliders);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |
| colliders | A list of [Collider2D](Collider2D.md) used to receive the results. |

### Returns

**int**
Returns the number of contacts placed in the `colliders` list.

### Description

Retrieves all colliders in contact with this Collider, with the results filtered by the `contactFilter`.

The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
Additional resources: [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md) and [Physics2D.GetContacts](Physics2D.GetContacts.md).
