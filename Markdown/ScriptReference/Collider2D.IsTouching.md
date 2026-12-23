---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.IsTouching.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.IsTouching.html"
source_sha256: ce55ebbca7062537696e351a1c10c7cb7dd0ceb6d9e7775e61d677bec0fc4ff8
---

# [Collider2D](Collider2D.md).IsTouching

## Declaration

```csharp
public bool IsTouching(Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The collider to check if it is touching this collider. |

### Returns

**bool**
Whether this collider is touching the `collider` or not.

### Description

Check whether this collider is touching the `collider` or not.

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
| collider | The collider to check if it is touching this collider. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**bool**
Whether this collider is touching the `collider` or not.

### Description

Check whether this collider is touching the `collider` or not with the results filtered by the `contactFilter`.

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
Whether this collider is touching the `collider` or not.

### Description

Check whether this collider is touching other colliders or not with the results filtered by the `contactFilter`.

It is important to understand that checking whether colliders are touching or not is performed against the last physics system update; that is the state of touching colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.
