---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.ClosestPoint.html"
source_sha256: 9533b663ab6a6b42ecf3af7e99fa1299d37415d195c8f6db62e86aa45e2f6361
---

# [Collider](Collider.md).ClosestPoint

## Declaration

```csharp
public Vector3 ClosestPoint(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Location you want to find the closest point to. |

### Returns

**Vector3**
The closest point on the collider, returned in world space coordinates.

### Description

The closest point on the collider given a specified location.

This method computes the point on the Collider that is closest to a 3D location in the world. In the example below `closestPoint` is the point on the Collider and `location` is the point in 3D space. If `location` is in the Collider the `closestPoint` is inside. If the Collider is disabled, the method returns the input `position`.  
  
**Note:** The difference from [Collider.ClosestPointOnBounds](Collider.ClosestPointOnBounds.md) is that the returned point is actually on the collider instead of on the bounds of the collider. ([bounds](Collider-bounds.md) is a box that surrounds the collider.)

```csharp
using UnityEngine;

// Note that closestPoint is based on the surface of the collider
// and location represents a point in 3d space.
// The gizmos work in the editor.
// Note that closestPoint functions correctly regardless of whether the collider is set as a trigger.
//
// Create an origin-based cube and give it a scale of (1, 0.5, 3).
// Change the BoxCollider size to (0.8, 1.2, 0.8).  This means that
// collisions will happen when a GameObject gets close to the BoxCollider.
// The ShowClosestPoint.cs script shows spheres that display the location
// and closestPoint. Try changing the BoxCollider size and the location
// values.

// Attach this to a GameObject that has a Collider component attached
public class ShowClosestPoint : MonoBehaviour
{
    public Vector3 location;

    public void OnDrawGizmos()
    {
        var collider = GetComponent<Collider>();

        if (!collider)
        {
            return; // nothing to do without a collider
        }

        Vector3 closestPoint = collider.ClosestPoint(location);

        Gizmos.DrawSphere(location, 0.1f);
        Gizmos.DrawWireSphere(closestPoint, 0.1f);
    }
}
```

**Note:** Same as [Physics.ClosestPoint](Physics.ClosestPoint.md) but doesn't allow passing a custom position and rotation. Instead, it uses the position of the collider.
