---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-distance.html"
source_sha256: 1aa000569103ee005a382f509114b360f5078999f1f84003c83b4bca23f6e9a8
---

# [RaycastHit2D](RaycastHit2D.md).distance

## Declaration

```csharp
public float distance;
```

### Description

The distance the physics query traversed before it detected a [Collider2D](Collider2D.md).

When the [RaycastHit2D](RaycastHit2D.md) result is returned from a physics query, the `distance` refers to the distance from the physics query start position to the position the physics query shape intersected as indicated by [RaycastHit2D.centroid](RaycastHit2D-centroid.md). For simple linecast or raycast queries, [RaycastHit2D.point](RaycastHit2D-point.md) is used to calculate the distance.  
  
Additional resources: [RaycastHit2D.fraction](RaycastHit2D-fraction.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Vector2 direction;

    void Update()
    {
        // Cast a ray in the specified direction.
        RaycastHit2D hit = Physics2D.Raycast(transform.position, direction);

        // If we hit something that was less than 6 world units away then write a message.
        if (hit && hit.distance < 6f)
            Debug.Log("Hit something within range!");
    }
}
```
