---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.BoxCast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.BoxCast.html"
source_sha256: cb8a810e94f9e2f289979ae033868925ca4bcc3ceca979cde78cad4952f97494
---

# [PhysicsScene](PhysicsScene.md).BoxCast

## Declaration

```csharp
public bool BoxCast(Vector3 center,
Vector3 halfExtents,
Vector3 direction,
out RaycastHit hitInfo,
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
| hitInfo | If true is returned, `hitInfo` will contain more information about where the collider was hit. (Additional resources: [RaycastHit](RaycastHit.md)). |
| orientation | Rotation of the box. |
| maxDistance | The max length of the cast. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a box. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
True, if any intersections were found.

### Description

Casts the box along a ray and returns detailed information on what was hit.

Additional resources: [Physics.BoxCast](Physics.BoxCast.md).

---

## Declaration

```csharp
public int BoxCast(Vector3 center,
Vector3 halfExtents,
Vector3 direction,
RaycastHit[] results,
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
| results | The buffer to store the results in. |
| orientation | Rotation of the box. |
| maxDistance | The max length of the cast. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a box. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of hits stored to the `results` buffer.

### Description

Casts the box along a ray and returns detailed information on what was hit.

Additional resources: [Physics.BoxCastNonAlloc](Physics.BoxCastNonAlloc.md).
