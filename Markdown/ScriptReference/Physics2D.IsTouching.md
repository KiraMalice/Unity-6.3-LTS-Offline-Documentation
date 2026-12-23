---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.IsTouching.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.IsTouching.html"
source_sha256: 1547c8c81275f06d1b3aab222960c0076db7a1b27fcd9037b6b3b91df3311b92
---

# [Physics2D](Physics2D.md).IsTouching

## Declaration

```csharp
public static bool IsTouching(Collider2D collider1,
Collider2D collider2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider1 | The Collider to check if it is touching `collider2`. |
| collider2 | The Collider to check if it is touching `collider1`. |

### Returns

**bool**
Whether `collider1` is touching `collider2` or not.

### Description

Checks whether the passed Colliders are in contact or not.

It is important to understand that checking whether Colliders are touching or not is performed against the last physics engine update; that is the state of touching Colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the Colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.

---

## Declaration

```csharp
public static bool IsTouching(Collider2D collider,
ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| Collider | The Collider to check if it is touching any other Collider filtered by the `contactFilter`. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**bool**
Whether the `Collider` is touching any other Collider filtered by the `contactFilter` or not.

### Description

Checks whether the passed Colliders are in contact or not.

It is important to understand that checking whether Colliders are touching or not is performed against the last physics engine update; that is the state of touching Colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the Colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.

---

## Declaration

```csharp
public static bool IsTouching(Collider2D collider1,
Collider2D collider2,
ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider1 | The Collider to check if it is touching `collider2`. |
| collider2 | The Collider to check if it is touching `collider1`. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**bool**
Whether `collider1` is touching `collider2` or not.

### Description

Checks whether the passed Colliders are in contact or not.

It is important to understand that checking whether Colliders are touching or not is performed against the last physics engine update; that is the state of touching Colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the Colliders will not be shown as touching. This function returns the same collision results as the physics collision or trigger callbacks.
