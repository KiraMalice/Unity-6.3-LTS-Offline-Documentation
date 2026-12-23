---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-centroid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-centroid.html"
source_sha256: ae8fa107e07f0531765fd7d666486757251bb0fd19c6b4428f570cc7b6819faf
---

# [RaycastHit2D](RaycastHit2D.md).centroid

## Declaration

```csharp
public Vector2 centroid;
```

### Description

The world space centroid (center) of the physics query shape when it intersects.

When the [RaycastHit2D](RaycastHit2D.md) result is returned from a linecast or raycast query, the `centroid` is identical to the returned [point](RaycastHit2D-point.md) property because a line or ray uses a very small point with no area, so its position is the same as the position it intersects a [Collider2D](Collider2D.md).  
  
However, when using other physics queries that cast shapes that do have an area such as circles, capsules or boxes, the `centroid` is the center of the respective shape used when it is in contact with the returned [point](RaycastHit2D-point.md). For example, a circle will always have its `centroid` be its radius away from the returned [point](RaycastHit2D-point.md).  
  
The `centroid` helps identify the position the shape would be at for it to come into contact at the returned [RaycastHit2D.point](RaycastHit2D-point.md).  
  
Additional resources: [RaycastHit2D.point](RaycastHit2D-point.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // A stationary planet
    public Transform planet;

    // A satellite moving around the planet
    public Transform satellite;

    void Update()
    {
        // Cast a circle with a radius of 10 in from the satellite position to the planet position.
        RaycastHit2D hit = Physics2D.CircleCast(satellite.position, 10.0f, planet.position);

        // If something was hit, draw a line from the planet to the position the satellite would be if it were to hit the planet.
        if (hit)
            Debug.DrawLine(planet.position, hit.centroid, Color.yellow);
    }
}
```

Additional resources: [RaycastHit2D.point](RaycastHit2D-point.md).
