---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.BoxCastNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.BoxCastNonAlloc.html"
source_sha256: 09c6e65331e38bf349b0ddaf39e6f50ce7424f03df69a3445c34039d1686f46c
---

# [Physics](Physics.md).BoxCastNonAlloc

## Declaration

```csharp
public static int BoxCastNonAlloc(Vector3 center,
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

Cast the box along the direction, and store hits in the provided buffer.
