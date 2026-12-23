---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-collider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-collider.html"
source_sha256: a4007eeb0303fb102d7c15864dd685850c29a1c682ab3526ce3a9dc01575b9b5
---

# [Collision2D](Collision2D.md).collider

## Declaration

```csharp
public Collider2D collider;
```

### Description

The incoming [Collider2D](Collider2D.md) involved in the collision with the [otherCollider](Collision2D-otherCollider.md).

This collider is attached to the [Collision2D.rigidbody](Collision2D-rigidbody.md).  
  
Additional resources: [Collider2D](Collider2D.md) and [Rigidbody2D](Rigidbody2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnCollisionEnter2D(Collision2D coll)
    {
        // If the Collider2D component is enabled on the collided object
        if (coll.collider == true)
        {
            // Disables the Collider2D component
            coll.collider.enabled = false;
        }
    }
}
```
