---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.OverlapSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.OverlapSphere.html"
source_sha256: 54b84722d62e09e5280344de361cf5305f6315e83f5fa19fb06f8e9bde7e6d59
---

# [Physics](Physics.md).OverlapSphere

## Declaration

```csharp
public static Collider[] OverlapSphere(Vector3 position,
float radius,
int layerMask = AllLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Center of the sphere. |
| radius | Radius of the sphere. |
| layerMask | A [Layer mask](../Manual/Layers.md) defines which layers of colliders to include in the query. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**Collider[]**
Returns an array with all colliders touching or inside the sphere.

### Description

Computes and stores colliders touching or inside the sphere.

Additional resources: [Physics.AllLayers](Physics.AllLayers.md).
Allocates memory. Consider using [Physics.OverlapSphereNonAlloc](Physics.OverlapSphereNonAlloc.md) instead.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void ExplosionDamage(Vector3 center, float radius)
    {
        Collider[] hitColliders = Physics.OverlapSphere(center, radius);
        foreach (var hitCollider in hitColliders)
        {
            hitCollider.SendMessage("AddDamage");
        }
    }
}
```

Additional resources: Ray cast with layers section of  [Use of layers in Unity](../Manual/use-layers.md).
