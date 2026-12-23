---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-transform.html"
source_sha256: a93706f526de292c717d0b0a8b78dd67ecdf1eb5dcce9b21c15b10876b09669f
---

# [RaycastHit2D](RaycastHit2D.md).transform

## Declaration

```csharp
public Transform transform;
```

### Description

The [Transform](Transform.md) on the [GameObject](GameObject.md) that the [Collider2D](Collider2D.md) is attached to.

When the [RaycastHit2D](RaycastHit2D.md) result is returned from a physics query, the `collider` refers to the specific [Collider2D](Collider2D.md) that was detected however `transform` refers to the [Transform](Transform.md) on the [GameObject](GameObject.md) that the [RaycastHit2D.collider](RaycastHit2D-collider.md) is attached to.  
  
**NOTE**: `transform` is equivalent to using Collider2D.transform and is provided for convenience only. This field will be NULL if nothing was detected.   
  
Additional resources: [RaycastHit2D.collider](RaycastHit2D-collider.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Vector2 direction;

    void Update()
    {
        // Cast a ray in the specified direction.
        RaycastHit2D hit = Physics2D.Raycast(transform.position, direction);

        // If something was hit then move the transform to the world origin.
        if (hit)
            hit.transform.position = Vector3.zero;
    }
}
```
