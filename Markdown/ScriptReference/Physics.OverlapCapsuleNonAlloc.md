---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.OverlapCapsuleNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.OverlapCapsuleNonAlloc.html"
source_sha256: 9c00503025ed035f35d91a704b7ecc5716ecf7a0aae5e536b77887b4d8342282
---

# [Physics](Physics.md).OverlapCapsuleNonAlloc

## Declaration

```csharp
public static int OverlapCapsuleNonAlloc(Vector3 point0,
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

Same as [Physics.OverlapCapsule](Physics.OverlapCapsule.md) but does not allocate anything on the managed heap.
