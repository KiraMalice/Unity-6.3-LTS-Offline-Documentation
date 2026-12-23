---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-collider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-collider.html"
source_sha256: 087a9da3cd118fc5281f0e6fa7d4125647d3b97c1dd691f37aafabb683f3aa17
---

# [RaycastHit2D](RaycastHit2D.md).collider

## Declaration

```csharp
public Collider2D collider;
```

### Description

The [Collider2D](Collider2D.md) detected by the physics query.

When the [RaycastHit2D](RaycastHit2D.md) result is returned from a physics query, the `collider` refers to the specific [Collider2D](Collider2D.md) that was detected.  
  
**NOTE**: This field will be NULL if nothing was detected however when checking if the result is valid, you should use the less verbose method shown in the code example below.  
  
Additional resources: [RaycastHit2D.rigidbody](RaycastHit2D-rigidbody.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Vector2 direction;

    void Update()
    {
        // Cast a ray in the specified direction.
        RaycastHit2D hit = Physics2D.Raycast(transform.position, direction);

        // If something was hit, delete the specific Collider we hit.
        if (hit)
            Destroy(hit.collider);
    }
}
```
