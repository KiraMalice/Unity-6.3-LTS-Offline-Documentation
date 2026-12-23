---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.IsTouching.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.IsTouching.html"
source_sha256: 7c61787489a6c9ff1040b029cde9eba3d6427c0f8b07dbf1a375718c8287f718
---

# [Rigidbody2D](Rigidbody2D.md).IsTouching

## Declaration

```csharp
public bool IsTouching(Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The collider to check if it is touching any of the collider(s) attached to this rigidbody. |

### Returns

**bool**
Whether the `collider` is touching any of the collider(s) attached to this rigidbody or not.

### Description

Checks whether the `collider` is touching any of the collider(s) attached to this rigidbody or not.

It is important to understand that checking whether colliders are touching or not is performed against the last physics system update; that is the state of touching colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.

---

## Declaration

```csharp
public bool IsTouching(Collider2D collider,
ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The collider to check if it is touching any of the collider(s) attached to this rigidbody. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**bool**
Whether the `collider` is touching any of the collider(s) attached to this rigidbody or not.

### Description

Checks whether the `collider` is touching any of the collider(s) attached to this rigidbody or not with the results filtered by the `ContactFilter2D`.

It is important to understand that checking whether colliders are touching or not is performed against the last physics system update; that is the state of touching colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.

---

## Declaration

```csharp
public bool IsTouching(ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**bool**
Whether any collider is touching any of the collider(s) attached to this rigidbody or not.

### Description

Checks whether any collider is touching any of the collider(s) attached to this rigidbody or not with the results filtered by the `ContactFilter2D`.

It is important to understand that checking whether colliders are touching or not is performed against the last physics system update; that is the state of touching colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.
