---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-rigidbody.html"
source_sha256: 95d0cd323abfc42ace800b3734482712873453c26ea34dc32f2ecf56f2b40c89
---

# [RaycastHit2D](RaycastHit2D.md).rigidbody

## Declaration

```csharp
public Rigidbody2D rigidbody;
```

### Description

The [Rigidbody2D](Rigidbody2D.md) that the [Collider2D](Collider2D.md) detected by the physics query is attached to.

When the [RaycastHit2D](RaycastHit2D.md) result is returned from a physics query, the `collider` refers to the specific [Collider2D](Collider2D.md) that was detected however `rigidbody` refers to the [Rigidbody2D](Rigidbody2D.md) the [Collider2D](Collider2D.md) is attached to.  
  
In the case where the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md) then `rigidbody` will be NULL.  
  
**NOTE**: `rigidbody` is equivalent to using [Collider2D.attachedRigidbody](Collider2D-attachedRigidbody.md) and is provided for convenience only.  
  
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

        // If something was hit and it was attached to a rigidbody then move the rigidbody to the world origin.
        if (hit && hit.rigidbody)
            hit.rigidbody.position = Vector2.zero;
    }
}
```

Additional resources: [Rigidbody2D](Rigidbody2D.md) class.
