---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.BoxCastAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.BoxCastAll.html"
source_sha256: 09fb7044948cb5e4d14438a2bf5e4deecb021976d9f18854fb7c4022a6bb3808
---

# [Physics](Physics.md).BoxCastAll

## Declaration

```csharp
public static RaycastHit[] BoxCastAll(Vector3 center,
Vector3 halfExtents,
Vector3 direction,
Quaternion orientation = Quaternion.identity,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | Center of the box. |
| halfExtents | Half the size of the box in each dimension. |
| direction | The direction in which to cast the box. |
| orientation | Rotation of the box. |
| maxDistance | The max length of the cast. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a box. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**RaycastHit[]**
All colliders that were hit.

### Description

Like [Physics.BoxCast](Physics.BoxCast.md), but returns all hits.

**Notes:** For colliders that overlap the box at the start of the sweep, [RaycastHit.normal](RaycastHit-normal.md) is set opposite to the direction of the sweep, [RaycastHit.distance](RaycastHit-distance.md) is set to zero, and the zero vector gets returned in [RaycastHit.point](RaycastHit-point.md). You might want to check whether this is the case in your particular query and perform additional queries to refine the result.
