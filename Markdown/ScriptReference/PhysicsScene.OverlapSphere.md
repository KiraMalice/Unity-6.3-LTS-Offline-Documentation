---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.OverlapSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.OverlapSphere.html"
source_sha256: 28474d480251c89989e940650583594d02f024343236514963d0c053c14a37c0
---

# [PhysicsScene](PhysicsScene.md).OverlapSphere

## Declaration

```csharp
public int OverlapSphere(Vector3 position,
float radius,
Collider[] results,
int layerMask = AllLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Center of the sphere. |
| radius | Radius of the sphere. |
| results | The buffer to store the results into. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a sphere. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The number of colliders detected that overlap with the sphere and were stored in the `results` array. The return value cannot exceed the size of the `results` array.

### Description

Computes and stores colliders touching or inside the sphere into the provided buffer.

Additional resources: [Physics.OverlapSphereNonAlloc](Physics.OverlapSphereNonAlloc.md).
