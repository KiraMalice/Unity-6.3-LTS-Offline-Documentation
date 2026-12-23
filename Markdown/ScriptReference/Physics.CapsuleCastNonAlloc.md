---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.CapsuleCastNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.CapsuleCastNonAlloc.html"
source_sha256: 89a0244ec23acb5afd5ff5592acf4b18ec1f0fc16d39a814af3a66cce4776cb8
---

# [Physics](Physics.md).CapsuleCastNonAlloc

## Declaration

```csharp
public static int CapsuleCastNonAlloc(Vector3 point1,
Vector3 point2,
float radius,
Vector3 direction,
RaycastHit[] results,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point1 | The center of the sphere at the `start` of the capsule. |
| point2 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| direction | The direction into which to sweep the capsule. |
| results | The buffer to store the hits into. |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a capsule. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of hits stored into the buffer.

### Description

Casts a capsule against all colliders in the Scene and returns detailed information on what was hit into the buffer.

Like [Physics.CapsuleCastAll](Physics.CapsuleCastAll.md), but generates no garbage.
