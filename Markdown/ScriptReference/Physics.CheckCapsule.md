---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.CheckCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.CheckCapsule.html"
source_sha256: e12fede23977ab84afe3dd124a496ef2016fdac0167a03d2045492e108c97281
---

# [Physics](Physics.md).CheckCapsule

## Declaration

```csharp
public static bool CheckCapsule(Vector3 start,
Vector3 end,
float radius,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | The center of the sphere at the `start` of the capsule. |
| end | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a capsule. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Description

Checks if any colliders overlap a capsule-shaped volume in world space.

The capsule is defined by the two spheres with `radius` around `point1` and `point2`, which form the two ends of the capsule.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Given the start and end waypoints of a corridor, check if there is enough
    // room for an object of a certain width to pass through.
    bool CorridorIsWideEnough(Vector3 startPt, Vector3 endPt, float width)
    {
        return Physics.CheckCapsule(startPt, endPt, width);
    }
}
```
