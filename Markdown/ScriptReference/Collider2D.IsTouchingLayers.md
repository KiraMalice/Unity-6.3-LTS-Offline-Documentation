---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.IsTouchingLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.IsTouchingLayers.html"
source_sha256: cdd558bbd7d556e0df69bff3c6af093810fef42fee50efeacd14f3baa6cd1303
---

# [Collider2D](Collider2D.md).IsTouchingLayers

## Declaration

```csharp
public bool IsTouchingLayers(int layerMask = Physics2D.AllLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerMask | Any colliders on any of these layers count as touching. |

### Returns

**bool**
Whether this collider is touching any collider on the specified `layerMask` or not.

### Description

Checks whether this collider is touching any colliders on the specified `layerMask` or not.

It is important to understand that checking if colliders are touching or not is performed against the last physics system update i.e. the state of touching colliders at that time. If you have just added a new [Collider2D](Collider2D.md) or have moved a [Collider2D](Collider2D.md) but a physics update has not yet taken place then the colliders will not be shown as touching. The touching state is identical to that indicated by the physics collision or trigger callbacks.
