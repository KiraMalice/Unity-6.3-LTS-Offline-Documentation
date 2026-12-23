---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.CapsuleCast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.CapsuleCast.html"
source_sha256: f3f5837315bece6382314e0ca0b3e30805b04c2ef49646377c4de7fba033274c
---

# [PhysicsScene](PhysicsScene.md).CapsuleCast

## Declaration

```csharp
public bool CapsuleCast(Vector3 point1,
Vector3 point2,
float radius,
Vector3 direction,
out RaycastHit hitInfo,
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
| hitInfo | If true is returned, `hitInfo` will contain more information about where the collider was hit. (Additional resources: [RaycastHit](RaycastHit.md)). |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a capsule. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
True when the capsule sweep intersects any collider, otherwise false.

### Description

Casts a capsule against all colliders in this physics scene and returns detailed information on what was hit.

Additional resources: [Physics.CapsuleCast](Physics.CapsuleCast.md).

---

## Declaration

```csharp
public int CapsuleCast(Vector3 point1,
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
| results | The buffer to store the results in. |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a capsule. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of hits stored to the `results` buffer.

### Description

Casts a capsule against all colliders in this physics scene and returns detailed information on what was hit.

Additional resources: [Physics.CapsuleCastNonAlloc](Physics.CapsuleCastNonAlloc.md).
