---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.ClosestPointOnBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.ClosestPointOnBounds.html"
source_sha256: 815aef6788fbaed6e7af743460207bda0458bf3147205c35b24825e8aff77542
---

# [Collider](Collider.md).ClosestPointOnBounds

## Declaration

```csharp
public Vector3 ClosestPointOnBounds(Vector3 position);
```

### Description

The closest point to the bounding box of the attached collider.

This can be used to calculate hit points when applying explosion damage.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float hitPoints = 100.0F;
    public Collider coll;
    void Start()
    {
        coll = GetComponent<Collider>();
    }

    void ApplyHitPoints(Vector3 explosionPos, float radius)
    {
        // The distance from the explosion position to the surface of the collider.
        Vector3 closestPoint = coll.ClosestPointOnBounds(explosionPos);
        float distance = Vector3.Distance(closestPoint, explosionPos);

        // The damage should decrease with distance from the explosion.
        float damage = 1.0F - Mathf.Clamp01(distance / radius);
        hitPoints -= damage * 10.0F;
    }
}
```
