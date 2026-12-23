---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.IsTouchingLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.IsTouchingLayers.html"
source_sha256: e625833f480ecf31b16a85cb4cd82dd29749d3b7922a60663930b87eb787e121
---

# [Physics2D](Physics2D.md).IsTouchingLayers

## Declaration

```csharp
public static bool IsTouchingLayers(Collider2D collider,
int layerMask = Physics2D.AllLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| Collider | The Collider to check if it is touching Colliders on the `layerMask`. |
| layerMask | Any Colliders on any of these layers count as touching. |

### Returns

**bool**
Whether the `Collider` is touching any Colliders on the specified `layerMask` or not.

### Description

Checks whether the `Collider` is touching any Colliders on the specified `layerMask` or not.

It is important to understand that checking if Colliders are touching or not is performed against the last physics engine update i.e. the state of touching Colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the Colliders will not be shown as touching. The touching state is identical to that indicated by the physics collision or trigger callbacks.
