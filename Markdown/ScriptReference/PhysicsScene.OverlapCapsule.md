---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.OverlapCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.OverlapCapsule.html"
source_sha256: d51751c8c491969cff5f00e0aa082f99550aff5a9a73fc8f4d14b4b766b404a3
---

# [PhysicsScene](PhysicsScene.md).OverlapCapsule

## Declaration

```csharp
public int OverlapCapsule(Vector3 point0,
Vector3 point1,
float radius,
Collider[] results,
int layerMask = AllLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point0 | The center of the sphere at the `start` of the capsule. |
| point1 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| results | The buffer to store the results into. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a capsule. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of entries written to the buffer.

### Description

Check the given capsule against the physics world and return all overlapping colliders in the user-provided buffer.

Additional resources: Physics.OverlapCapsuleNonAllloc.
