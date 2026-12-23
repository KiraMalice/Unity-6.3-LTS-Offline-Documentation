---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.OverlapCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.OverlapCapsule.html"
source_sha256: 7282b38dbf23f1a31fe848fbc57660fcaccb4a24adbf712f5cbe22eee065cb52
---

# [Physics](Physics.md).OverlapCapsule

## Declaration

```csharp
public static Collider[] OverlapCapsule(Vector3 point0,
Vector3 point1,
float radius,
int layerMask = AllLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point0 | The center of the sphere at the `start` of the capsule. |
| point1 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a capsule. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**Collider[]**
Colliders touching or inside the capsule.

### Description

Check the given capsule against the physics world and return all overlapping colliders.
