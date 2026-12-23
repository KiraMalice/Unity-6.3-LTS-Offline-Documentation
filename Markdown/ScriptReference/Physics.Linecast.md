---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.Linecast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.Linecast.html"
source_sha256: 625274ebd7750aeb57a66015a4ecc7b0dffc0ff4bc268ed2cf8a2a978f0cb311
---

# [Physics](Physics.md).Linecast

## Declaration

```csharp
public static bool Linecast(Vector3 start,
Vector3 end,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | Start point. |
| end | End point. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Description

Returns true if there is any collider intersecting the line between `start` and `end`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform target;
    void Update()
    {
        if (Physics.Linecast(transform.position, target.position))
        {
            Debug.Log("blocked");
        }
    }
}
```

---

## Declaration

```csharp
public static bool Linecast(Vector3 start,
Vector3 end,
out RaycastHit hitInfo,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | Start point. |
| end | End point. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |
| hitInfo | If true is returned, `hitInfo` will contain more information about where the collider was hit. (Additional resources: [RaycastHit](RaycastHit.md)). |

### Description

Returns true if there is any collider intersecting the line between `start` and `end`.

If true is returned, `hitInfo` will contain more information about where the collider was hit. (Additional resources: [RaycastHit](RaycastHit.md)).
[Layer mask](../Manual/Layers.md) is used to selectively ignore colliders when casting a ray.
