---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-point.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-point.html"
source_sha256: be33a95925f88d07d6e73777b51e771eebeba3a47692ae97a1ee8c2c2244fd30
---

# [RaycastHit2D](RaycastHit2D.md).point

## Declaration

```csharp
public Vector2 point;
```

### Description

The world space position where the physics query shape intersected with the detected [Collider2D](Collider2D.md) surface.

Additional resources: [RaycastHit2D.normal](RaycastHit2D-normal.md) and [RaycastHit2D.fraction](RaycastHit2D-fraction.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Vector2 direction;

    void Update()
    {
        // Cast a ray in the direction specified in the inspector.
        RaycastHit2D hit = Physics2D.Raycast(transform.position, direction);

        // If something was hit, draw a line from the start position to the point we intersected.
        if (hit)
            Debug.DrawLine(transform.position, hit.point, Color.yellow);
    }
}
```
