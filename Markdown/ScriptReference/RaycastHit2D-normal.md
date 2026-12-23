---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-normal.html"
source_sha256: 4ea07be2d860f5061fdb2407fd14b58beb8efc4e998bf1b164bac058d5984201
---

# [RaycastHit2D](RaycastHit2D.md).normal

## Declaration

```csharp
public Vector2 normal;
```

### Description

The surface normal of the detected [Collider2D](Collider2D.md).

When the physics query detects an intersection of a [Collider2D](Collider2D.md) at a specific [RaycastHit2D.point](RaycastHit2D-point.md) the `normal` is the surface normal of the [Collider2D](Collider2D.md) at that position. A surface normal is a vector perpendicular to the collider surface edge in a direction pointing away from the collider.  
  
Additional resources: [RaycastHit2D.point](RaycastHit2D-point.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Vector2 direction;

    void Update()
    {
        // Cast a ray in the direction specified in the inspector.
        RaycastHit2D hit = Physics2D.Raycast(transform.position, direction);

        // If something was hit, draw a line from the hit position in the direction of the surface normal.
        if (hit)
            Debug.DrawLine(hit.point, hit.point + hit.normal, Color.yellow);
    }
}
```

**Note:** If a hit starts occuring inside a collider, the collision normal is the opposite direction of the line/ray query.
